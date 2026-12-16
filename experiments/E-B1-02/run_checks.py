#!/usr/bin/env python3
"""Score every condition of perturb.py with pycocotools COCOeval (the E-B2-02 protocol). CPU only.

One JSON per condition goes to --out; finished files are reused. --dump writes the
predictions of the named conditions as COCO result files, for eval_coco.py.
"""
import argparse
import contextlib
import io
import json
import multiprocessing as mp
import os
import time

import numpy as np
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval

import perturb

STATS = ["AP", "AP50", "AP75", "AP_small", "AP_medium", "AP_large", "AR1", "AR10", "AR100", "AR_small", "AR_medium", "AR_large"]
GT = {}


def load(path, limit=0):
    d = json.load(open(path))
    ims = [i["id"] for i in d["images"]]
    ims = ims[:limit] if limit else ims
    keep = set(ims)
    a = [x for x in d["annotations"] if x["image_id"] in keep]
    GT.update(img=np.array([x["image_id"] for x in a]), cat=np.array([x["category_id"] for x in a]),
              box=np.array([x["bbox"] for x in a], float), images=ims)


def score(gt, pred, images):
    g = COCO()
    area = gt["box"][:, 2] * gt["box"][:, 3]
    g.dataset = {"images": [{"id": i} for i in images], "categories": [{"id": k, "name": v} for k, v in perturb.NAMES.items()],
                 "annotations": [{"id": k + 1, "image_id": int(i), "category_id": int(c), "bbox": b.tolist(), "area": float(s), "iscrowd": 0}
                                 for k, (i, c, b, s) in enumerate(zip(gt["img"], gt["cat"], gt["box"], area))]}
    with contextlib.redirect_stdout(io.StringIO()):
        g.createIndex()
        ev = COCOeval(g, g.loadRes(np.c_[pred["img"], pred["box"], pred["score"], pred["cat"]]), "bbox")
        ev.evaluate()
        ev.accumulate()
        ev.summarize()
    prec = ev.eval["precision"]  # [T, R, K, A, M]
    per = {}
    for k, c in enumerate(ev.params.catIds):
        row = {}
        for name, t in (("AP", slice(None)), ("AP50", slice(0, 1)), ("AP75", slice(5, 6))):
            q = prec[t, :, k, 0, -1]
            q = q[q > -1]
            row[name] = round(float(q.mean()) * 100, 2) if q.size else None
        per[perturb.NAMES[int(c)]] = row
    edges = [(0, 32 ** 2), (32 ** 2, 96 ** 2), (96 ** 2, np.inf)]
    return {"stats": {n: round(float(v) * 100, 2) if v > -1 else None for n, v in zip(STATS, ev.stats)}, "per_class": per,
            "n_gt": len(area), "n_pred": len(pred["img"]), "n_gt_small_medium_large": [int(((area >= a) & (area < b)).sum()) for a, b in edges]}


def work(job):
    name, out, dump = job
    path = f"{out}/{name}.json"
    if os.path.exists(path) and not dump:
        return name, 0.0
    t = time.time()
    g, p = perturb.build(name, GT)
    if dump:
        json.dump([{"image_id": int(i), "category_id": int(c), "bbox": b.tolist(), "score": float(s)}
                   for i, c, b, s in zip(p["img"], p["cat"], p["box"], p["score"])], open(f"{out}/pred-{name}.json", "w"))
    d = {"condition": name} | score(g, p, GT["images"])
    if len(p["img"]) == len(GT["img"]) and name.startswith(("jitter", "pad", "identity")):
        iou = perturb.pair_iou(p["box"], GT["box"])
        d["iou"] = {"mean": round(float(iou.mean()), 4), "share_ge_50": round(float((iou >= .5).mean()), 4),
                    "median_per_class": {v: round(float(np.median(iou[GT["cat"] == k])), 4) for k, v in perturb.NAMES.items()}}
    with open(path + ".tmp", "w") as f:
        json.dump(d, f, indent=1)
    os.replace(path + ".tmp", path)
    return name, time.time() - t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--limit", type=int, default=0, help="first N pages only, for a smoke test")
    ap.add_argument("--conditions", nargs="*", default=perturb.CONDITIONS)
    ap.add_argument("--dump", nargs="*", default=[])
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    load(a.gt, a.limit)
    print(f"{len(GT['images'])} pages, {len(GT['img'])} boxes, {len(a.conditions)} conditions", flush=True)
    with mp.get_context("fork").Pool(a.jobs) as pool:
        for name, s in pool.imap_unordered(work, [(c, a.out, c in a.dump) for c in a.conditions]):
            print(f"{name}  {s:.0f} s", flush=True)


if __name__ == "__main__":
    main()
