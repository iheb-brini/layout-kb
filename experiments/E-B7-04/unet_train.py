#!/usr/bin/env python3
"""Small U-Net pixel segmenter for DIVA-HisDB (E-B7-04), segmentation_models_pytorch.

Runs in $DATA_ROOT/_envs/e-b7-04-unet. Recipe (the pack's own, fixed for every run; see
README "Pixel segmenter recipe"):
  * model    smp.Unet(encoder_name="resnet34", encoder_weights=None, classes=3); the encoder
             is loaded from a local ImageNet file only when one is given (--encoder-weights),
             otherwise it starts from random init
  * target   3 independent sigmoid outputs = the comment, decoration and main-text bits of
             the blue channel of the pixel GT. Boundary pixels keep their class bit, so the
             target is the filled GT polygon; the evaluator accepts either the class or
             background on boundary pixels (LayoutAnalysisEvaluator.evaluateImages)
  * input    page scaled by --scale (default 0.5), ImageNet mean/std; GT scaled with NEAREST
  * train    random crops --crop (768) px, batch --batch (8), AdamW lr --lr (3e-4),
             weight decay 1e-4, 100 warm-up steps then cosine to 0, --steps (3000) steps
             independent of the number of training pages, bf16 autocast, loss = BCE + Dice
             (smp.losses.DiceLoss mode "multilabel"), light brightness/contrast jitter, no flips
  * select   every --val-every steps the whole validation split is predicted at --scale and
             scored with the numpy port of the DIVA metric (pooled mean IU); best kept
  * predict  full page at --scale, logits upsampled (bilinear) to full resolution, bit set
             where logit > 0, background (0x01) where no bit is set; PNG with classes in blue
"""
import argparse
import json
import math
import random
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import diva_metric as dm  # noqa: E402

Image.MAX_IMAGE_PIXELS = None
BITS = [0x02, 0x04, 0x08]          # output channel c -> class bit (comment, decoration, maintext)
MEAN = np.array([0.485, 0.456, 0.406], dtype=np.float32)
STD = np.array([0.229, 0.224, 0.225], dtype=np.float32)


def _nan(v):
    return float("nan") if v is None else float(v)


def load_page(p, scale):
    with Image.open(p["image"]) as im:
        im = im.convert("RGB")
        W, H = im.size
        w, h = max(1, round(W * scale)), max(1, round(H * scale))
        img = np.asarray(im.resize((w, h), Image.BILINEAR), dtype=np.float32) / 255.0
    with Image.open(p["pixel_gt"]) as g:
        g = g.convert("RGB")
        gs = np.asarray(g.resize((w, h), Image.NEAREST))
    tgt = np.stack([(gs[..., 2] & b) != 0 for b in BITS], axis=0).astype(np.float32)
    return {"key": p["key"], "img": (img - MEAN) / STD, "tgt": tgt, "gt_small": gs, "full": (W, H), "page": p}


def build_model(weights):
    import segmentation_models_pytorch as smp
    model = smp.Unet(encoder_name="resnet34", encoder_weights=None, classes=3)
    if weights:
        from safetensors.torch import load_file
        model.encoder.load_state_dict(load_file(weights, device="cpu"))  # ResNetEncoder drops fc.*
        print(f"encoder initialised from {weights}")
    else:
        print("encoder initialised randomly (no ImageNet weights accepted)")
    return model


def crop_batch(pages, crop, batch, rng):
    xs, ys = [], []
    for _ in range(batch):
        pg = pages[rng.randrange(len(pages))]
        _, h, w = pg["tgt"].shape
        img = np.transpose(pg["img"], (2, 0, 1))
        ph, pw = max(0, crop - h), max(0, crop - w)
        if ph or pw:
            img = np.pad(img, ((0, 0), (0, ph), (0, pw)))
            tgt = np.pad(pg["tgt"], ((0, 0), (0, ph), (0, pw)))
        else:
            tgt = pg["tgt"]
        H, W = img.shape[1:]
        y0, x0 = rng.randrange(H - crop + 1), rng.randrange(W - crop + 1)
        x = img[:, y0:y0 + crop, x0:x0 + crop].copy()
        a, b = 1.0 + rng.uniform(-0.1, 0.1), rng.uniform(-0.1, 0.1)
        xs.append(x * a + b)
        ys.append(tgt[:, y0:y0 + crop, x0:x0 + crop])
    return torch.from_numpy(np.stack(xs)), torch.from_numpy(np.stack(ys))


@torch.no_grad()
def logits_page(model, img, dev):
    x = torch.from_numpy(np.transpose(img, (2, 0, 1))[None]).to(dev)
    h, w = x.shape[2:]
    H, W = math.ceil(h / 32) * 32, math.ceil(w / 32) * 32
    x = F.pad(x, (0, W - w, 0, H - h))
    with torch.autocast("cuda", dtype=torch.bfloat16, enabled=dev.type == "cuda"):
        y = model(x)
    return y[..., :h, :w].float()


def bits_from_logits(y):
    b = torch.zeros(y.shape[-2:], dtype=torch.uint8, device=y.device)
    for c, bit in enumerate(BITS):
        b |= (y[0, c] > 0).to(torch.uint8) * bit
    return b.cpu().numpy()


@torch.no_grad()
def validate(model, pages, dev):
    model.eval()
    pooled = None
    for pg in pages:
        bits = bits_from_logits(logits_page(model, pg["img"], dev))
        pooled = dm.add(pooled, dm.confusion(pg["gt_small"], dm.bits_to_rgb(bits), n_classes=4))
    model.train()
    return dm.scores(pooled)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", required=True)
    ap.add_argument("--ms", required=True)
    ap.add_argument("--train-keys", required=True, help="file with one training page key per line")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--pred-root", required=True, help="predictions go to <pred-root>/<split>/<key>.png")
    ap.add_argument("--predict-splits", nargs="+", default=["test", "public_test"])
    ap.add_argument("--encoder-weights", default="")
    ap.add_argument("--steps", type=int, default=3000)
    ap.add_argument("--val-every", type=int, default=250)
    ap.add_argument("--warmup", type=int, default=100)
    ap.add_argument("--scale", type=float, default=0.5)
    ap.add_argument("--crop", type=int, default=768)
    ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--lr", type=float, default=3e-4)
    ap.add_argument("--weight-decay", type=float, default=1e-4)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--val-limit", type=int, default=0)
    ap.add_argument("--test-limit", type=int, default=0)
    a = ap.parse_args()

    random.seed(a.seed); np.random.seed(a.seed); torch.manual_seed(a.seed)
    rng = random.Random(a.seed)
    dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    out = Path(a.out_dir); out.mkdir(parents=True, exist_ok=True)
    pages = json.loads(Path(a.index).read_text())["pages"]
    keys = [k.strip() for k in Path(a.train_keys).read_text().splitlines() if k.strip()]
    by = {(p["manuscript"], p["split"], p["key"]): p for p in pages}
    train = [load_page(by[(a.ms, "train", k)], a.scale) for k in keys]
    val_p = sorted([p for p in pages if p["manuscript"] == a.ms and p["split"] == "val"], key=lambda p: p["key"])
    if a.val_limit:
        val_p = val_p[:a.val_limit]
    val = [load_page(p, a.scale) for p in val_p]
    print(f"{a.ms}: {len(train)} training pages {keys}, {len(val)} validation pages, device {dev}")

    model = build_model(a.encoder_weights).to(dev)
    import segmentation_models_pytorch as smp
    dice = smp.losses.DiceLoss(mode="multilabel", from_logits=True)
    bce = torch.nn.BCEWithLogitsLoss()
    opt = torch.optim.AdamW(model.parameters(), lr=a.lr, weight_decay=a.weight_decay)
    def lr_at(s):
        if s < a.warmup:
            return (s + 1) / a.warmup
        t = (s - a.warmup) / max(1, a.steps - a.warmup)
        return 0.5 * (1 + math.cos(math.pi * min(1.0, t)))
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lr_at)

    log = open(out / "train_log.csv", "w")
    log.write("step,loss,lr,val_mean_iu,val_iu_background,val_iu_comment,val_iu_decoration,val_iu_maintext,seconds\n")
    best, best_step = -1.0, -1
    t0 = time.time()
    if dev.type == "cuda":
        torch.cuda.reset_peak_memory_stats()
    model.train()
    for step in range(1, a.steps + 1):
        x, y = crop_batch(train, a.crop, a.batch, rng)
        x, y = x.to(dev, non_blocking=True), y.to(dev, non_blocking=True)
        with torch.autocast("cuda", dtype=torch.bfloat16, enabled=dev.type == "cuda"):
            z = model(x)
        z = z.float()
        loss = bce(z, y) + dice(z, y)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step(); sched.step()
        if step % a.val_every == 0 or step == a.steps:
            sc = validate(model, val, dev) if val else {"mean_iu": None, "per_class": {}}
            pc = sc["per_class"]
            miu = sc["mean_iu"] if sc["mean_iu"] is not None else float("nan")
            log.write(f"{step},{loss.item():.5f},{sched.get_last_lr()[0]:.3e},{miu:.5f},"
                      + ",".join(f"{_nan((pc.get(n) or {}).get('iu')):.5f}" for n in dm.CLASS_NAMES)
                      + f",{time.time() - t0:.1f}\n")
            log.flush()
            print(f"step {step} loss {loss.item():.4f} val mean IU (port, scale {a.scale}) {miu:.4f}")
            if not val or (not math.isnan(miu) and miu > best):
                best, best_step = miu, step
                torch.save(model.state_dict(), out / "best.pt")
        elif step % 50 == 0:
            print(f"step {step} loss {loss.item():.4f}")
    train_s = time.time() - t0
    peak = torch.cuda.max_memory_allocated() / 2**20 if dev.type == "cuda" else None
    log.close()

    model.load_state_dict(torch.load(out / "best.pt", map_location=dev))
    model.eval()
    t1 = time.time()
    n_pred = 0
    for split in a.predict_splits:
        sp = sorted([p for p in pages if p["manuscript"] == a.ms and p["split"] == split], key=lambda p: p["key"])
        if a.test_limit:
            sp = sp[:a.test_limit]
        od = Path(a.pred_root) / split; od.mkdir(parents=True, exist_ok=True)
        for p in sp:
            pg = load_page(p, a.scale)
            y = logits_page(model, pg["img"], dev)
            W, H = pg["full"]
            y = F.interpolate(y, size=(H, W), mode="bilinear", align_corners=False)
            Image.fromarray(dm.bits_to_rgb(bits_from_logits(y))).save(od / f"{p['key']}.png")
            n_pred += 1
            del y
    info = {"best_val_mean_iu_port_lowres": best, "best_step": best_step, "train_seconds": train_s,
            "predict_seconds": time.time() - t1, "pages_predicted": n_pred,
            "peak_torch_memory_mib": peak, "train_keys": keys, "args": vars(a)}
    (out / "unet_summary.json").write_text(json.dumps(info, indent=1))
    print(json.dumps({k: info[k] for k in ("best_val_mean_iu_port_lowres", "best_step", "train_seconds", "peak_torch_memory_mib")}))


if __name__ == "__main__":
    main()
