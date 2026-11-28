#!/usr/bin/env python3
"""Shared COCO box scorer for E-B2-02. The same file scores every method.

Input
  --gt    COCO ground truth (DocLayNet COCO/<split>.json, category ids 1..11)
  --pred  COCO results list: [{"image_id", "category_id", "bbox":[x,y,w,h], "score"}, ...]
          image_id and category_id must be the GT's own ids.
  --out   metrics.json to write

Protocol: pycocotools COCOeval, iouType="bbox", default parameters
(IoU .50:.05:.95, area all, maxDets 100). Per-class AP = mean of
precision[:, :, k, area=all, maxDets=100] over entries > -1, the same
quantity COCOeval averages for the overall mAP.
Values are written in percent (0-100), rounded to 2 decimals.
"""
import argparse
import contextlib
import io
import json
import sys

import numpy as np
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--method", default="")
    ap.add_argument("--split", default="test")
    a = ap.parse_args()

    gt = COCO(a.gt)
    preds = json.load(open(a.pred))
    if not preds:
        sys.exit("no predictions: refusing to score an empty file")
    gt_img = set(gt.getImgIds())
    gt_cat = set(gt.getCatIds())
    bad_img = sum(1 for p in preds if p["image_id"] not in gt_img)
    bad_cat = sum(1 for p in preds if p["category_id"] not in gt_cat)
    if bad_img or bad_cat:
        sys.exit(f"{bad_img} predictions with unknown image_id, {bad_cat} with unknown category_id")

    dt = gt.loadRes(preds)
    ev = COCOeval(gt, dt, iouType="bbox")
    ev.evaluate()
    ev.accumulate()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ev.summarize()
    summary = buf.getvalue()
    print(summary)

    s = ev.stats
    names = ["AP", "AP50", "AP75", "AP_small", "AP_medium", "AP_large",
             "AR1", "AR10", "AR100", "AR_small", "AR_medium", "AR_large"]
    prec = ev.eval["precision"]  # [T, R, K, A, M]
    a_all = ev.params.areaRngLbl.index("all")
    m_100 = ev.params.maxDets.index(100)
    per_class = {}
    for k, cid in enumerate(ev.params.catIds):
        p = prec[:, :, k, a_all, m_100]
        p = p[p > -1]
        per_class[gt.cats[int(cid)]["name"]] = round(float(np.mean(p)) * 100, 2) if p.size else None

    images_with_preds = len({p["image_id"] for p in preds})
    metrics = {
        "method": a.method,
        "split": a.split,
        "unit": "pct",
        "scorer": "pycocotools COCOeval bbox, default params (IoU .50:.95, maxDets 100)",
        "coco-map": round(float(s[0]) * 100, 2),
        "coco-map-50": round(float(s[1]) * 100, 2),
        "coco-map-75": round(float(s[2]) * 100, 2),
        "per_class_ap": per_class,
        "all_stats": {n: round(float(v) * 100, 2) for n, v in zip(names, s)},
        "n_gt_images": len(gt_img),
        "n_gt_boxes": len(gt.getAnnIds()),
        "n_pred_boxes": len(preds),
        "n_images_with_preds": images_with_preds,
    }
    with open(a.out, "w") as f:
        json.dump(metrics, f, indent=2)
    print(f"mAP@[.5:.95] {metrics['coco-map']:.2f}  mAP@.5 {metrics['coco-map-50']:.2f}")
    for n, v in per_class.items():
        print(f"  {n:15s} {v}")
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
