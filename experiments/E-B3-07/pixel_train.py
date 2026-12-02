#!/usr/bin/env python3
"""Pixel line segmenters for E-B3-07: train on k pages, write line-probability maps for test pages.

Runs with the E-B7-04 interpreter ($DATA_ROOT/_envs/e-b7-04-unet: torch, torchvision,
segmentation-models-pytorch 0.5.0, numpy, Pillow). Nothing is installed into that venv.

Shared by both methods
  * page scaled so its longer side is --max-side (2048) px (never enlarged); the same working
    scale for both methods. ImageNet mean/std normalisation.
  * target = union of the GT TextLine polygons (PAGE XML `Coords`), with pixels covered by two or
    more polygons and a (2 * edge_px + 1) px outline of every polygon set to background, so that
    touching or overlapping lines stay separate components. A line without `Coords` gets a band
    above its baseline (0.6 of the median baseline spacing above, 0.15 below; counted as
    `fallback_lines`).
  * encoder: ResNet-34, ImageNet weights from --encoder-weights (the file E-B7-04 fetched)
  * selection on the validation pages by pooled foreground IoU (prediction >= 0.5 vs target) at
    the working scale
  * output per test page: <prob-dir>/<id>.png (uint8 probability) + <id>.json (scale, size, image)
    which postprocess.py turns into PAGE XML

--arch unet   (E-B7-04 recipe, `experiments/E-B7-04/unet_train.py`, adapted to one class)
  smp.Unet(resnet34, classes=1); random 768 px crops, batch 8, AdamW lr 3e-4, weight decay 1e-4,
  100 warm-up steps then cosine, --unet-steps (3000) steps, bf16 autocast, BCE + Dice
  (smp DiceLoss mode "binary"), brightness/contrast jitter, no flips; validation every 250 steps;
  prediction on the whole page.

--arch unetpp (Sterzinger et al. 2025, arXiv 2508.19162v1; reimplemented, see README)
  smp.UnetPlusPlus(resnet34, classes=1); 448 px patches with random rotation [-5, 5] deg and
  x/y shear [-3, 3] deg (Sec. 3.1); epoch = 256 patches, batch 8 (Sec. 5.2; patches per epoch from
  the authors' repository, data/text_icdar.py); AdamW lr 3e-4 (Sec. 5.2), weight decay 0.01 and
  gradient-norm clip 1.0 (repository main.py); fp32.
  Stage 1: Dice loss, up to 100 epochs, stop after 10 epochs without validation gain.
  Stage 2: from the best stage-1 model, Dice + 10 * connectivity loss (alpha 1, beta 0; Sec. 3.2,
  Eq. 3), up to 100 epochs, patience 30 (Sec. 5.2). The best stage-2 model is the final model.
  Prediction: 448 px patches, stride 112, each patch weighted by exp(-4 (x^2 + y^2)) on [-1, 1]^2
  (Sec. 3.1 "2D Gaussian"; stride and weight from the repository, main.py). Validation uses stride
  224 to save time (pack's choice).
"""
import argparse
import json
import math
import multiprocessing as mp
import random
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cc_loss  # noqa: E402
import pagexml  # noqa: E402

Image.MAX_IMAGE_PIXELS = None
MEAN = np.array([0.485, 0.456, 0.406], dtype=np.float32)
STD = np.array([0.229, 0.224, 0.225], dtype=np.float32)


def log(msg):
    print(f"[pixel_train {time.strftime('%H:%M:%S')}] {msg}", flush=True)


# ---------------------------------------------------------------- data
def _fallback_bands(lines):
    ys = sorted(np.mean([p[1] for p in ln["baseline"]]) for ln in lines if len(ln["baseline"]) >= 2)
    gaps = [b - a for a, b in zip(ys, ys[1:]) if b - a > 2]
    return float(np.median(gaps)) if gaps else None


def rasterize(lines, s, size, edge_px):
    w, h = size
    count = np.zeros((h, w), np.uint8)
    edge = Image.new("L", (w, h), 0)
    de = ImageDraw.Draw(edge)
    spacing = _fallback_bands(lines)
    fallback = 0
    for ln in lines:
        poly = ln["polygon"]
        if len(poly) < 3:
            if len(ln["baseline"]) < 2:
                continue
            d = spacing if spacing else 0.02 * h / max(s, 1e-9)
            b = ln["baseline"]
            poly = [(x, y - 0.6 * d) for x, y in b] + [(x, y + 0.15 * d) for x, y in b[::-1]]
            fallback += 1
        pts = [(x * s, y * s) for x, y in poly]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        x0, y0 = max(0, int(math.floor(min(xs)))), max(0, int(math.floor(min(ys))))
        x1, y1 = min(w, int(math.ceil(max(xs))) + 1), min(h, int(math.ceil(max(ys))) + 1)
        if x1 <= x0 or y1 <= y0:
            continue
        m = Image.new("L", (x1 - x0, y1 - y0), 0)
        ImageDraw.Draw(m).polygon([(x - x0, y - y0) for x, y in pts], fill=1)
        sub = count[y0:y1, x0:x1]
        np.minimum(sub + np.asarray(m, np.uint8), 2, out=sub)
        if edge_px > 0:
            de.line(pts + pts[:1], fill=1, width=2 * edge_px + 1)
    tgt = (count == 1) & (np.asarray(edge) == 0)
    return tgt.astype(np.float32), fallback


def load_page(images_dir, gt_dir, pid, max_side, edge_px, with_gt=True):
    path = pagexml.find_image(images_dir, pid)
    if path is None:
        raise FileNotFoundError(f"no image for page {pid} in {images_dir}")
    with Image.open(path) as im:
        im = im.convert("RGB")
        W, H = im.size
        s = min(1.0, max_side / max(W, H))
        w, h = max(1, round(W * s)), max(1, round(H * s))
        img = np.asarray(im.resize((w, h), Image.BILINEAR), dtype=np.float32) / 255.0
    pg = {"id": pid, "img": (img - MEAN) / STD, "scale": w / W, "full": (W, H), "image": str(path.resolve()),
          "tgt": None, "fallback_lines": 0}
    if with_gt:
        lines = pagexml.read_page(Path(gt_dir) / f"{pid}.xml")["lines"]
        pg["tgt"], pg["fallback_lines"] = rasterize(lines, pg["scale"], (w, h), edge_px)
    return pg


# ---------------------------------------------------------------- models
def build_model(arch, weights):
    import segmentation_models_pytorch as smp
    cls = smp.Unet if arch == "unet" else smp.UnetPlusPlus
    model = cls(encoder_name="resnet34", encoder_weights=None, classes=1)
    if weights:
        from safetensors.torch import load_file
        model.encoder.load_state_dict(load_file(weights, device="cpu"))   # as E-B7-04 unet_train.py
        log(f"encoder initialised from {weights}")
    else:
        log("encoder initialised randomly (no --encoder-weights)")
    return model


@torch.no_grad()
def predict_whole(model, img, dev, bf16=True):
    x = torch.from_numpy(np.transpose(img, (2, 0, 1))[None]).to(dev)
    h, w = x.shape[2:]
    H, W = math.ceil(h / 32) * 32, math.ceil(w / 32) * 32
    x = F.pad(x, (0, W - w, 0, H - h))
    with torch.autocast("cuda", dtype=torch.bfloat16, enabled=bf16 and dev.type == "cuda"):
        y = model(x)
    return torch.sigmoid(y[0, 0, :h, :w].float()).cpu().numpy()


@torch.no_grad()
def predict_patches(model, img, dev, patch=448, stride=112, bs=32):
    h, w = img.shape[:2]
    H = patch + math.ceil(max(0, h - patch) / stride) * stride
    W = patch + math.ceil(max(0, w - patch) / stride) * stride
    pad_val = torch.from_numpy(-MEAN / STD).view(3, 1, 1)
    x = pad_val.expand(3, H, W).clone()
    x[:, :h, :w] = torch.from_numpy(np.transpose(img, (2, 0, 1)))
    x = x.to(dev)
    g = torch.linspace(-1, 1, patch, device=dev)
    gy, gx = torch.meshgrid(g, g, indexing="ij")
    gw = torch.exp(-4 * (gx ** 2 + gy ** 2))
    acc = torch.zeros(H, W, device=dev); wacc = torch.zeros(H, W, device=dev)
    pos = [(y, xx) for y in range(0, H - patch + 1, stride) for xx in range(0, W - patch + 1, stride)]
    for i in range(0, len(pos), bs):
        chunk = pos[i:i + bs]
        xb = torch.stack([x[:, y:y + patch, xx:xx + patch] for y, xx in chunk])
        pb = torch.sigmoid(model(xb)[:, 0].float())
        for (y, xx), p in zip(chunk, pb):
            acc[y:y + patch, xx:xx + patch] += p * gw
            wacc[y:y + patch, xx:xx + patch] += gw
    return (acc / wacc.clamp_min(1e-8))[:h, :w].cpu().numpy()


def predict(model, arch, img, dev, stride):
    if arch == "unet":
        return predict_whole(model, img, dev)
    return predict_patches(model, img, dev, stride=stride)


def pooled_iou(model, arch, pages, dev, stride):
    model.eval()
    inter = union = 0
    for pg in pages:
        p = predict(model, arch, pg["img"], dev, stride) >= 0.5
        t = pg["tgt"] > 0.5
        inter += int((p & t).sum()); union += int((p | t).sum())
    model.train()
    return inter / union if union else float("nan")


# ---------------------------------------------------------------- sampling
def crop_batch_unet(pages, crop, batch, rng):
    """E-B7-04 unet_train.py crop_batch, one target channel."""
    xs, ys = [], []
    for _ in range(batch):
        pg = pages[rng.randrange(len(pages))]
        img = np.transpose(pg["img"], (2, 0, 1)); tgt = pg["tgt"][None]
        h, w = tgt.shape[1:]
        ph, pw = max(0, crop - h), max(0, crop - w)
        if ph or pw:
            img = np.pad(img, ((0, 0), (0, ph), (0, pw))); tgt = np.pad(tgt, ((0, 0), (0, ph), (0, pw)))
        H, W = img.shape[1:]
        y0, x0 = rng.randrange(H - crop + 1), rng.randrange(W - crop + 1)
        a, b = 1.0 + rng.uniform(-0.1, 0.1), rng.uniform(-0.1, 0.1)
        xs.append(img[:, y0:y0 + crop, x0:x0 + crop] * a + b)
        ys.append(tgt[:, y0:y0 + crop, x0:x0 + crop])
    return torch.from_numpy(np.stack(xs)), torch.from_numpy(np.stack(ys))


def patch_batch_unetpp(pages, patch, batch, rng, dev):
    """Random 448 px patch after random rotation [-5, 5] deg and shear [-3, 3] deg (x and y).
    The affine is applied to a 1.5x window around the patch (same local effect as transforming
    the whole page, as the repository does, at a fraction of the cost)."""
    import torchvision.transforms.functional as TF
    from torchvision.transforms import InterpolationMode
    win = int(math.ceil(patch * 1.5))
    xs, ys = [], []
    for _ in range(batch):
        pg = pages[rng.randrange(len(pages))]
        img = np.transpose(pg["img"], (2, 0, 1)); tgt = pg["tgt"][None]
        h, w = tgt.shape[1:]
        ph, pw = max(0, win - h), max(0, win - w)
        if ph or pw:
            fill = (-MEAN / STD).reshape(3, 1, 1)
            img = np.concatenate([np.pad(img[c:c + 1], ((0, 0), (0, ph), (0, pw)), constant_values=float(fill[c, 0, 0]))
                                  for c in range(3)])
            tgt = np.pad(tgt, ((0, 0), (0, ph), (0, pw)))
        H, W = img.shape[1:]
        y0, x0 = rng.randrange(H - win + 1), rng.randrange(W - win + 1)
        xi = torch.from_numpy(np.ascontiguousarray(img[:, y0:y0 + win, x0:x0 + win])).to(dev)
        ti = torch.from_numpy(np.ascontiguousarray(tgt[:, y0:y0 + win, x0:x0 + win])).to(dev)
        ang = rng.uniform(-5, 5); sh = [rng.uniform(-3, 3), rng.uniform(-3, 3)]
        xi = TF.affine(xi, angle=ang, translate=[0, 0], scale=1.0, shear=sh,
                       interpolation=InterpolationMode.BILINEAR, fill=[float(v) for v in (-MEAN / STD)])
        ti = TF.affine(ti, angle=ang, translate=[0, 0], scale=1.0, shear=sh,
                       interpolation=InterpolationMode.NEAREST, fill=[0.0])
        o = (win - patch) // 2
        xs.append(xi[:, o:o + patch, o:o + patch]); ys.append(ti[:, o:o + patch, o:o + patch])
    return torch.stack(xs), torch.stack(ys)


# ---------------------------------------------------------------- training recipes
def train_unet(model, train, val, a, dev, out, rng):
    import segmentation_models_pytorch as smp
    dice = smp.losses.DiceLoss(mode="binary", from_logits=True)
    bce = torch.nn.BCEWithLogitsLoss()
    opt = torch.optim.AdamW(model.parameters(), lr=a.lr, weight_decay=1e-4)
    warm = 100

    def lr_at(s):
        if s < warm:
            return (s + 1) / warm
        return 0.5 * (1 + math.cos(math.pi * min(1.0, (s - warm) / max(1, a.unet_steps - warm))))
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lr_at)
    best, best_step, hist = -1.0, -1, []
    model.train()
    for step in range(1, a.unet_steps + 1):
        x, y = crop_batch_unet(train, 768, a.batch, rng)
        x, y = x.to(dev, non_blocking=True), y.to(dev, non_blocking=True)
        with torch.autocast("cuda", dtype=torch.bfloat16, enabled=dev.type == "cuda"):
            z = model(x)
        z = z.float()
        loss = bce(z, y) + dice(z, y)
        opt.zero_grad(set_to_none=True); loss.backward(); opt.step(); sched.step()
        if step % a.unet_val_every == 0 or step == a.unet_steps:
            v = pooled_iou(model, "unet", val, dev, 0) if val else float("nan")
            hist.append({"step": step, "loss": round(loss.item(), 5), "val_iou": v})
            log(f"step {step} loss {loss.item():.4f} val IoU {v:.4f}")
            if not val or (not math.isnan(v) and v > best):
                best, best_step = v, step
                torch.save(model.state_dict(), out / "final.pt")
    return {"best_val_iou": best, "best_step": best_step, "history": hist, "steps": a.unet_steps}


def train_unetpp(model, train, val, a, dev, out, rng, pool):
    per_epoch = max(1, a.epoch_patches // a.batch)
    res = {}
    for stage, epochs, patience in (("stage1", a.epochs1, a.patience1), ("stage2", a.epochs2, a.patience2)):
        done = out / f"{stage}_done.json"
        if done.is_file() and (out / f"{stage}_best.pt").is_file():
            res[stage] = json.loads(done.read_text())
            model.load_state_dict(torch.load(out / f"{stage}_best.pt", map_location=dev))
            log(f"{stage}: reusing finished stage ({res[stage]['best_val_iou']:.4f})")
            continue
        if stage == "stage2":
            model.load_state_dict(torch.load(out / "stage1_best.pt", map_location=dev))
        opt = torch.optim.AdamW(model.parameters(), lr=a.lr, betas=(0.9, 0.999), weight_decay=0.01)
        best, best_ep, bad, hist, t0 = -math.inf, -1, 0, [], time.time()
        cc_seconds = 0.0
        for ep in range(epochs + 1):
            v = pooled_iou(model, "unetpp", val, dev, a.val_stride) if val else float("nan")
            improved = (not val) or (not math.isnan(v) and v > best)
            if improved:
                best, best_ep, bad = (v if val else 0.0), ep, 0
                torch.save(model.state_dict(), out / f"{stage}_best.pt")
            else:
                bad += 1
            hist.append({"epoch": ep, "val_iou": v})
            log(f"{stage} epoch {ep} val IoU {v:.4f} best {best:.4f} (epoch {best_ep})")
            if ep == epochs or bad >= patience:
                break
            model.train()
            tot = 0.0
            for _ in range(per_epoch):
                x, y = patch_batch_unetpp(train, 448, a.batch, rng, dev)
                logits = model(x)
                prob = torch.sigmoid(logits)
                loss = cc_loss.dice_loss(prob, y)
                if stage == "stage2":
                    t1 = time.time()
                    crit = cc_loss.critical_batch((logits[:, 0] > 0).detach().cpu().numpy(),
                                                  (y[:, 0] > 0.5).cpu().numpy(), a.cc_beta, pool)
                    cc_seconds += time.time() - t1
                    crit = torch.from_numpy(crit[:, None]).to(dev)
                    loss = loss + a.cc_weight * cc_loss.connectivity_loss(logits, y, crit, a.cc_alpha)
                opt.zero_grad(set_to_none=True); loss.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
                opt.step()
                tot += loss.item()
            hist[-1]["train_loss"] = tot / per_epoch
        res[stage] = {"best_val_iou": best, "best_epoch": best_ep, "epochs_run": ep, "history": hist,
                      "seconds": time.time() - t0, "cc_seconds": cc_seconds, "steps_per_epoch": per_epoch}
        done.write_text(json.dumps(res[stage], indent=1))
    model.load_state_dict(torch.load(out / "stage2_best.pt", map_location=dev))
    torch.save(model.state_dict(), out / "final.pt")
    return res


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arch", choices=["unet", "unetpp"], required=True)
    ap.add_argument("--images-dir", required=True); ap.add_argument("--gt-dir", required=True)
    ap.add_argument("--train-ids", required=True); ap.add_argument("--val-ids", required=True)
    ap.add_argument("--test-ids", required=True)
    ap.add_argument("--work-dir", required=True, help="checkpoints and train_summary.json")
    ap.add_argument("--prob-dir", required=True, help="test probability maps")
    ap.add_argument("--encoder-weights", default="")
    ap.add_argument("--max-side", type=int, default=2048)
    ap.add_argument("--edge-px", type=int, default=1)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--lr", type=float, default=3e-4)
    ap.add_argument("--unet-steps", type=int, default=3000)
    ap.add_argument("--unet-val-every", type=int, default=250)
    ap.add_argument("--epochs1", type=int, default=100); ap.add_argument("--patience1", type=int, default=10)
    ap.add_argument("--epochs2", type=int, default=100); ap.add_argument("--patience2", type=int, default=30)
    ap.add_argument("--epoch-patches", type=int, default=256)
    ap.add_argument("--cc-weight", type=float, default=10.0)
    ap.add_argument("--cc-alpha", type=float, default=1.0)
    ap.add_argument("--cc-beta", type=float, default=0.0)
    ap.add_argument("--cc-workers", type=int, default=4)
    ap.add_argument("--val-stride", type=int, default=224)
    ap.add_argument("--test-stride", type=int, default=112)
    a = ap.parse_args()

    random.seed(a.seed); np.random.seed(a.seed); torch.manual_seed(a.seed)
    rng = random.Random(a.seed)
    dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    out = Path(a.work_dir); out.mkdir(parents=True, exist_ok=True)
    probd = Path(a.prob_dir); probd.mkdir(parents=True, exist_ok=True)
    ids = {k: pagexml.read_ids(getattr(a, f"{k}_ids")) for k in ("train", "val", "test")}
    if set(ids["train"]) & set(ids["test"]):
        sys.exit("training pages overlap the test pages; check splits.json")
    model = build_model(a.arch, a.encoder_weights).to(dev)
    summary_path = out / "train_summary.json"
    if (out / "final.pt").is_file() and summary_path.is_file():
        log("training already finished; reusing final.pt")
        summary = json.loads(summary_path.read_text())
    else:
        train = [load_page(a.images_dir, a.gt_dir, p, a.max_side, a.edge_px) for p in ids["train"]]
        val = [load_page(a.images_dir, a.gt_dir, p, a.max_side, a.edge_px) for p in ids["val"]]
        log(f"{a.arch}: {len(train)} training pages {ids['train']}, {len(val)} validation pages, device {dev}")
        if dev.type == "cuda":
            torch.cuda.reset_peak_memory_stats()
        t0 = time.time()
        if a.arch == "unet":
            res = train_unet(model, train, val, a, dev, out, rng)
        else:
            ctx = mp.get_context("fork")
            with ctx.Pool(a.cc_workers) if a.cc_workers > 1 else _NullPool() as pool:
                res = train_unetpp(model, train, val, a, dev, out, rng, pool if a.cc_workers > 1 else None)
        summary = {"arch": a.arch, "train_ids": ids["train"], "val_pages": len(val), "result": res,
                   "train_seconds": time.time() - t0,
                   "peak_torch_memory_mib": torch.cuda.max_memory_allocated() / 2 ** 20 if dev.type == "cuda" else None,
                   "fallback_lines_train": sum(p["fallback_lines"] for p in train),
                   "target_fg_fraction_train": float(np.mean([p["tgt"].mean() for p in train])),
                   "args": vars(a)}
        summary_path.write_text(json.dumps(summary, indent=1))
    model.load_state_dict(torch.load(out / "final.pt", map_location=dev))
    model.eval()
    t1, n_new = time.time(), 0
    for pid in ids["test"]:
        png, side = probd / f"{pid}.png", probd / f"{pid}.json"
        if png.is_file() and side.is_file():
            continue
        pg = load_page(a.images_dir, a.gt_dir, pid, a.max_side, a.edge_px, with_gt=False)
        prob = predict(model, a.arch, pg["img"], dev, a.test_stride)
        Image.fromarray(np.clip(np.round(prob * 255), 0, 255).astype(np.uint8)).save(png)
        side.write_text(json.dumps({"scale": pg["scale"], "width": pg["full"][0], "height": pg["full"][1],
                                    "image": pg["image"]}))
        n_new += 1
    pred = {"pages_predicted_now": n_new, "predict_seconds_now": time.time() - t1}
    (out / "predict_summary.json").write_text(json.dumps(pred))
    log(json.dumps(pred))


class _NullPool:
    def __enter__(self):
        return None

    def __exit__(self, *exc):
        return False


if __name__ == "__main__":
    main()
