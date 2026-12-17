#!/usr/bin/env python3
"""E-B8-02: EigenCAM for DocLayout-YOLO and RT-DETRv2, plus RT-DETRv2 decoder sampling attention (README, Method).

  python attribution.py --model yolo --weights W.pt --pages DIR --out OUT [--device 2]
  python attribution.py --model detr --rtdetr-dir .../rtdetrv2_pytorch --config C.yml --ckpt best.pth --pages DIR --out OUT

Writes OUT/<page>.npz (maps at page resolution, float16, plus kept boxes) and OUT/measures.csv.
Run the YOLO model with CUDA_VISIBLE_DEVICES unset and --device <physical index> (see E-B2-03/common.sh).
"""
import argparse
import csv
import os
import sys

import cv2
import numpy as np
import torch
import torch.nn.functional as F

CONF = 0.3


def eigencam(feats, in_hw):
    """feats: list of [C,H,W] tensors. Returns [Hin,Win] numpy map in [0,1] averaged over levels."""
    acc = None
    for f in feats:
        c, h, w = f.shape
        a = f.float().reshape(c, h * w).T  # HW x C
        _, _, vt = torch.linalg.svd(a, full_matrices=False)
        p = a @ vt[0]
        if p.sum() < 0:
            p = -p
        p = torch.relu(p).reshape(1, 1, h, w)
        p = F.interpolate(p, size=in_hw, mode="bilinear", align_corners=False)[0, 0]
        p = p / (p.max() + 1e-12)
        acc = p if acc is None else acc + p
    return (acc / len(feats)).cpu().numpy()


def measures(m, boxes, shape):
    h, w = shape
    mask = np.zeros((h, w), bool)
    for x0, y0, x1, y1 in boxes:
        mask[max(0, int(y0)):min(h, int(np.ceil(y1))), max(0, int(x0)):min(w, int(np.ceil(x1)))] = True
    tot = float(m.sum()) + 1e-12
    mass = float(m[mask].sum()) / tot
    area = float(mask.mean())
    iy, ix = np.unravel_index(int(np.argmax(m)), m.shape)
    return mass, area, (mass / area if area > 0 else float("nan")), int(mask[iy, ix])


def run_yolo(a, pages):
    from doclayout_yolo import YOLOv10
    model = YOLOv10(a.weights)
    cap = {}
    det = model.model.model[-1]
    det.register_forward_pre_hook(lambda mod, inp: cap.__setitem__("feats", [t.detach()[0] for t in inp[0]]))
    model.model.register_forward_pre_hook(lambda mod, inp: cap.__setitem__("in", tuple(inp[0].shape[-2:])))
    for name, path in pages:
        img = cv2.imread(path)
        h, w = img.shape[:2]
        r = model.predict(path, imgsz=a.imgsz, conf=CONF, iou=0.7, device=a.device, verbose=False)[0]
        hp, wp = cap["in"]
        cam = eigencam(cap["feats"], (hp, wp))
        s = min(a.imgsz / h, a.imgsz / w)
        nh, nw = int(round(h * s)), int(round(w * s))
        top, left = int(round((hp - nh) / 2 - 0.1)), int(round((wp - nw) / 2 - 0.1))  # Ultralytics LetterBox centring
        cam = cv2.resize(cam[top:top + nh, left:left + nw], (w, h), interpolation=cv2.INTER_LINEAR)
        boxes = r.boxes.xyxy.cpu().numpy() if len(r.boxes) else np.zeros((0, 4))
        yield name, {"eigencam": cam}, boxes, r.boxes.conf.cpu().numpy() if len(r.boxes) else np.zeros(0), (h, w)


def run_detr(a, pages):
    sys.path.insert(0, os.path.abspath(a.rtdetr_dir))
    from src.core import YAMLConfig
    cfg = YAMLConfig(a.config, resume=a.ckpt)
    ck = torch.load(a.ckpt, map_location="cpu")
    cfg.model.load_state_dict(ck["ema"]["module"] if "ema" in ck else ck["model"])
    model = cfg.model.deploy().to("cuda:0").eval()
    cap = {}
    model.encoder.register_forward_hook(lambda mod, inp, out: cap.__setitem__("feats", [t.detach()[0] for t in out]))
    attn = model.decoder.decoder.layers[-1].cross_attn
    core = attn.ms_deformable_attn_core

    def wrapped(value, shapes, loc, weights, *rest, **kw):
        cap["loc"], cap["w"] = loc.detach(), weights.detach()
        return core(value, shapes, loc, weights, *rest, **kw)
    attn.ms_deformable_attn_core = wrapped
    S = a.size
    for name, path in pages:
        img = cv2.imread(path)
        h, w = img.shape[:2]
        x = cv2.resize(cv2.cvtColor(img, cv2.COLOR_BGR2RGB), (S, S), interpolation=cv2.INTER_LINEAR)  # as T.Resize((640,640))
        x = torch.from_numpy(x).permute(2, 0, 1).float().div(255)[None].to("cuda:0")
        with torch.no_grad():
            out = model(x)
        prob = out["pred_logits"][0].sigmoid()
        sc, _ = prob.max(-1)
        keep = torch.nonzero(sc >= CONF).flatten()
        cx, cy, bw, bh = out["pred_boxes"][0][keep].unbind(-1)
        boxes = torch.stack([(cx - bw / 2) * w, (cy - bh / 2) * h, (cx + bw / 2) * w, (cy + bh / 2) * h], -1).cpu().numpy()
        cam = cv2.resize(eigencam(cap["feats"], (S, S)), (w, h), interpolation=cv2.INTER_LINEAR)
        lq = out["pred_logits"].shape[1]
        loc = cap["loc"][0].reshape(lq, -1, 2)[keep].float().cpu().numpy()   # normalised x, y in [0,1]
        wt = cap["w"][0].reshape(lq, -1)[keep].float().cpu().numpy()
        assert loc.shape[:2] == wt.shape, (loc.shape, wt.shape)
        sigma = 0.01 * float(np.hypot(h, w))
        att = np.zeros((h, w), np.float32)
        own = []
        for k in range(len(keep)):
            one = np.zeros((h, w), np.float32)
            px = np.clip((loc[k, :, 0] * w).astype(int), 0, w - 1); py = np.clip((loc[k, :, 1] * h).astype(int), 0, h - 1)
            np.add.at(one, (py, px), wt[k])
            one = cv2.GaussianBlur(one, (0, 0), sigma)
            x0, y0, x1, y1 = boxes[k]
            own.append(float(one[max(0, int(y0)):int(np.ceil(y1)), max(0, int(x0)):int(np.ceil(x1))].sum()) / (float(one.sum()) + 1e-12))
            att += float(sc[keep[k]]) * one
        yield name, {"eigencam": cam, "decoder_attention": att, "own_box_mass": np.array(own)}, boxes, sc[keep].cpu().numpy(), (h, w)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", choices=["yolo", "detr"], required=True)
    ap.add_argument("--weights"); ap.add_argument("--imgsz", type=int, default=1120); ap.add_argument("--device", default="0")
    ap.add_argument("--rtdetr-dir"); ap.add_argument("--config"); ap.add_argument("--ckpt"); ap.add_argument("--size", type=int, default=640)
    ap.add_argument("--pages", required=True); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    pages = sorted((os.path.splitext(n)[0], os.path.join(a.pages, n)) for n in os.listdir(a.pages) if n.lower().endswith((".jpg", ".png")))
    rows = []
    gen = run_yolo(a, pages) if a.model == "yolo" else run_detr(a, pages)
    for name, maps, boxes, scores, shape in gen:
        np.savez_compressed(os.path.join(a.out, name + ".npz"), boxes=boxes, scores=scores,
                            **{k: (v.astype(np.float16) if v.ndim == 2 else v) for k, v in maps.items()})
        for k, m in maps.items():
            if m.ndim != 2:
                continue
            row = {"page": name, "type": name.split("-")[0], "model": a.model, "map": k, "kept_boxes": len(boxes)}
            if len(boxes):
                mass, area, lift, hit = measures(m.astype(np.float64), boxes, shape)
                row.update(mass_in_boxes=round(mass, 4), area_in_boxes=round(area, 4), lift=round(lift, 3), pointing=hit)
            if k == "decoder_attention" and len(maps.get("own_box_mass", [])):
                row["own_box_mass_median"] = round(float(np.median(maps["own_box_mass"])), 4)
            rows.append(row)
        print(name, len(boxes), "boxes", flush=True)
    keys = ["page", "type", "model", "map", "kept_boxes", "mass_in_boxes", "area_in_boxes", "lift", "pointing", "own_box_mass_median"]
    with open(os.path.join(a.out, "measures.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)


if __name__ == "__main__":
    main()
