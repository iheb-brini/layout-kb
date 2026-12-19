#!/usr/bin/env python3
"""Page-bootstrap 95% intervals for COCO mAP@[.5:.95] (CPU only).

    python bootstrap_ci.py --out ci.json --n 1000 --seed 0 \
        --run clean GT_CLEAN PRED_CLEAN --run skew-3 GT_SKEW3 PRED_SKEW3 ...

The first --run is the reference (normally clean). COCOeval.evaluate() runs once per condition (pycocotools, default
bbox parameters, the same as experiments/E-B2-02/eval_coco.py). Each resample draws the 500 pages with replacement;
a page drawn c times counts c times, done by weighting its detections and ground truth by c in COCOeval's accumulate
step (area "all", maxDets 100, 101 recall points), so no re-matching is needed. The same resamples are used for every
condition (same --seed), so the drop from the reference also gets a paired interval. With all weights 1 the code
gives COCOeval's own mAP; the script checks this before resampling.
"""
import argparse
import contextlib
import io
import json

import numpy as np
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval


def prepare(gt_path, pred_path):
    with contextlib.redirect_stdout(io.StringIO()):
        gt = COCO(gt_path)
        dt = gt.loadRes(json.load(open(pred_path)))
        ev = COCOeval(gt, dt, iouType="bbox")
        ev.evaluate()
        ev.accumulate()
        ev.summarize()
    p = ev.params
    n_img, n_area = len(p.imgIds), len(p.areaRng)
    a0, max_det = p.areaRngLbl.index("all"), p.maxDets[-1]
    cats = []
    for k in range(len(p.catIds)):
        es = [(i, ev.evalImgs[k * n_area * n_img + a0 * n_img + i]) for i in range(n_img)]
        es = [(i, e) for i, e in es if e is not None]
        n_gt = np.zeros(n_img)
        for i, e in es:
            n_gt[i] = np.count_nonzero(np.asarray(e["gtIgnore"]) == 0)
        if not es:
            cats.append(None)
            continue
        scores = np.concatenate([e["dtScores"][:max_det] for _, e in es])
        img = np.concatenate([np.full(len(e["dtScores"][:max_det]), i) for i, e in es]).astype(int)
        order = np.argsort(-scores, kind="mergesort")
        dtm = np.concatenate([e["dtMatches"][:, :max_det] for _, e in es], axis=1)[:, order]
        dtig = np.concatenate([e["dtIgnore"][:, :max_det] for _, e in es], axis=1)[:, order]
        cats.append({"n_gt": n_gt, "img": img[order],
                     "tp": np.logical_and(dtm, np.logical_not(dtig)).astype(np.float64),
                     "fp": np.logical_and(np.logical_not(dtm), np.logical_not(dtig)).astype(np.float64)})
    return {"img_ids": list(p.imgIds), "rec": np.asarray(p.recThrs), "n_iou": len(p.iouThrs), "cats": cats,
            "coco_map": float(ev.stats[0])}


def weighted_map(prep, w):
    rec, aps = prep["rec"], []
    for c in prep["cats"]:
        if c is None:
            continue
        npig = float(np.dot(w, c["n_gt"]))
        if npig == 0:
            continue                                  # class absent from this resample: COCOeval leaves -1, skipped
        nd = c["tp"].shape[1]
        if nd == 0:
            aps.append(0.0)
            continue
        wd = w[c["img"]]
        tp = np.cumsum(c["tp"] * wd, axis=1)
        fp = np.cumsum(c["fp"] * wd, axis=1)
        rc = tp / npig
        pr = tp / (fp + tp + np.spacing(1))
        pr = np.maximum.accumulate(pr[:, ::-1], axis=1)[:, ::-1]
        q = np.zeros((prep["n_iou"], len(rec)))
        for t in range(prep["n_iou"]):
            inds = np.searchsorted(rc[t], rec, side="left")
            ok = inds < nd
            q[t, ok] = pr[t, inds[ok]]
        aps.append(q.mean())
    return float(np.mean(aps)) if aps else -1.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs=3, action="append", metavar=("NAME", "GT", "PRED"), required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--n", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    preps = {}
    for name, gt, pred in a.run:
        preps[name] = prepare(gt, pred)
        one = weighted_map(preps[name], np.ones(len(preps[name]["img_ids"])))
        assert abs(one - preps[name]["coco_map"]) < 1e-9, (name, one, preps[name]["coco_map"])
        print(f"{name}: mAP {100 * one:.2f} (= COCOeval)", flush=True)
    ref = a.run[0][0]
    ids = preps[ref]["img_ids"]
    assert all(p["img_ids"] == ids for p in preps.values()), "conditions must cover the same pages"
    rng = np.random.default_rng(a.seed)
    n_img = len(ids)
    boot = {k: np.empty(a.n) for k in preps}
    for b in range(a.n):
        w = np.bincount(rng.integers(0, n_img, n_img), minlength=n_img).astype(np.float64)
        for k, p in preps.items():
            boot[k][b] = weighted_map(p, w)
    out = {"n_resamples": a.n, "seed": a.seed, "n_pages": n_img, "reference": ref, "unit": "pct",
           "method": "page bootstrap, percentile 2.5/97.5", "conditions": {}}
    for k, p in preps.items():
        m, d = 100 * boot[k], 100 * (boot[ref] - boot[k])
        out["conditions"][k] = {
            "coco-map": round(100 * p["coco_map"], 2),
            "ci95": [round(float(np.percentile(m, 2.5)), 2), round(float(np.percentile(m, 97.5)), 2)],
            "boot_sd": round(float(m.std(ddof=1)), 2),
            "drop": round(100 * (preps[ref]["coco_map"] - p["coco_map"]), 2),
            "drop_ci95": [round(float(np.percentile(d, 2.5)), 2), round(float(np.percentile(d, 97.5)), 2)]}
        print(k, out["conditions"][k], flush=True)
    json.dump(out, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
