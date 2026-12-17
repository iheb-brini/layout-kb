#!/usr/bin/env python3
"""E-B3-04, DIVA-HisDB regions: pixel view and object view of the same E-B7-04 predictions.

    python3 diva_regions.py --index <diva-hisdb/index.json> --data-prefix <dir the index paths are rebased to>
        --runs-dir <.../diva-hisdb/work/runs> --out <csv> [--split test] [--workers 8]

For every test page and every E-B7-04 region run (kraken and U-Net, all sizes and seeds) it writes one
CSV row per (run, page, class) with:

  pixel view   confusion counts of E-B7-04's numpy port of the DIVA LayoutAnalysisEvaluator
               (experiments/E-B7-04/diva_metric.py, boundary rule included): tp, fp, fn per class,
               plus the page's port Mean IU (all 4 classes, background included) for the cross-check
               against the official tool value E-B7-04 stored.
  object view  regions = 8-connected components of one class bit (blue channel) with area >= MIN_AREA
               px, in the GT (bit set incl. boundary pixels = the filled GT polygons, as E-B7-04's
               trace_regions reads them) and in the prediction PNG. Pairs are matched one-to-one,
               greedily by IoU; a match needs IoU >= 0.5 (also counted at 0.75). Counts: n_gt, n_pred,
               tp50, tp75, merges (a pred region covering >= 50 % of each of >= 2 GT regions),
               splits (a GT region containing >= 50 % of each of >= 2 pred regions; same rule as
               experiments/shared/arabic_lines/score.py).
The aggregation (pooling over pages, macro over classes) is done in compare.py.
"""
import argparse
import csv
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "E-B7-04"))
import diva_metric as DM  # noqa: E402

Image.MAX_IMAGE_PIXELS = None
CLASSES = {"comment": 0x02, "decoration": 0x04, "maintext": 0x08}
MIN_AREA = 400          # px at full resolution; E-B7-04 trace_regions drops GT components under 400 px
EIGHT = np.ones((3, 3), dtype=bool)


def rgb(path):
    with Image.open(path) as im:
        return np.asarray(im.convert("RGB"))


def components(mask):
    lab, n = ndimage.label(mask, structure=EIGHT)
    if n == 0:
        return lab, np.zeros(1, np.int64)
    area = np.bincount(lab.ravel(), minlength=n + 1)
    small = np.nonzero(area < MIN_AREA)[0]
    small = small[small > 0]
    if len(small):
        keep = np.ones(n + 1, bool)
        keep[small] = False
        keep[0] = False
        remap = np.zeros(n + 1, np.int32)
        remap[keep] = np.arange(1, keep.sum() + 1)
        lab = remap[lab].astype(np.int32, copy=False)
        area = np.bincount(lab.ravel(), minlength=int(keep.sum()) + 1)
    return lab, area


def greedy(iou, thr):
    idx = np.argwhere(iou >= thr)
    if len(idx) == 0:
        return 0
    order = np.argsort(-iou[iou >= thr], kind="stable")
    up, ug, n = set(), set(), 0
    for k in order:
        i, j = idx[k]
        if i in up or j in ug:
            continue
        up.add(i); ug.add(j); n += 1
    return n


def object_counts(glab, garea, plab, parea):
    ng, npd = len(garea) - 1, len(parea) - 1
    out = {"n_gt": ng, "n_pred": npd, "tp50": 0, "tp75": 0, "merges": 0, "merged_gt": 0, "splits": 0}
    if ng == 0 or npd == 0:
        return out
    m = (glab > 0) & (plab > 0)
    key = glab[m].astype(np.int64) * (npd + 1) + plab[m]
    u, c = np.unique(key, return_counts=True)
    gi, pi = u // (npd + 1), u % (npd + 1)
    inter = np.zeros((npd, ng), np.int64)
    inter[pi - 1, gi - 1] = c
    ga, pa = garea[1:][None, :], parea[1:][:, None]
    iou = inter / np.maximum(ga + pa - inter, 1)
    out["tp50"] = greedy(iou, 0.5)
    out["tp75"] = greedy(iou, 0.75)
    cov_g = inter >= 0.5 * ga
    mg = cov_g.sum(1) >= 2
    out["merges"] = int(mg.sum())
    out["merged_gt"] = int(cov_g[mg].any(0).sum())
    cov_p = inter >= 0.5 * pa
    out["splits"] = int((cov_p.sum(0) >= 2).sum())
    return out


def one_page(task):
    page, runs = task
    g = rgb(page["pixel_gt"])
    nb = DM.n_classes_from_gt(g)
    gl = {c: components((g[..., 2] & b) != 0) for c, b in CLASSES.items()}
    rows = []
    for run_name, pred_path in runs:
        if not Path(pred_path).is_file():
            rows.append({"run": run_name, "page": page["key"], "cls": "_missing"})
            continue
        p = rgb(pred_path)
        if p.shape != g.shape:
            rows.append({"run": run_name, "page": page["key"], "cls": "_size_mismatch"})
            continue
        cm = DM.confusion(g, p, nb)
        sc = DM.scores(cm)
        for ci, (c, b) in enumerate(CLASSES.items(), start=1):
            plab, parea = components((p[..., 2] & b) != 0)
            oc = object_counts(*gl[c], plab, parea)
            rows.append({"run": run_name, "page": page["key"], "cls": c,
                         "pix_tp": int(cm["tp"][ci]) if ci < nb else 0,
                         "pix_fp": int(cm["fp"][ci]) if ci < nb else 0,
                         "pix_fn": int(cm["fn"][ci]) if ci < nb else 0,
                         "port_mean_iu_page": sc["mean_iu"], **oc})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", required=True)
    ap.add_argument("--old-prefix", default="/home/ihebri/data/layout-kb/")
    ap.add_argument("--data-prefix", required=True)
    ap.add_argument("--runs-dir", required=True)
    ap.add_argument("--split", default="test")
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    idx = json.loads(Path(a.index).read_text())
    pages = [p for p in idx["pages"] if p["split"] == a.split]
    for p in pages:
        p["pixel_gt"] = p["pixel_gt"].replace(a.old_prefix, a.data_prefix.rstrip("/") + "/")
    runs_dir = Path(a.runs_dir)
    run_dirs = sorted(d for d in runs_dir.iterdir()
                      if d.is_dir() and (d / "pred_png" / a.split).is_dir() and not d.name.endswith("-smoke")
                      and "-kraken0-" not in d.name)
    tasks = []
    for p in pages:
        ms = p["manuscript"].lower()
        runs = [(d.name, str(d / "pred_png" / a.split / f"{p['key']}.png")) for d in run_dirs if f"-{ms}-" in d.name]
        tasks.append((p, runs))
    print(f"{len(pages)} pages, {len(run_dirs)} runs", flush=True)
    fields = ["run", "page", "cls", "pix_tp", "pix_fp", "pix_fn", "port_mean_iu_page", "n_gt", "n_pred",
              "tp50", "tp75", "merges", "merged_gt", "splits"]
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", newline="") as f, ProcessPoolExecutor(a.workers) as ex:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for i, rows in enumerate(ex.map(one_page, tasks), 1):
            w.writerows(rows)
            f.flush()
            print(f"  page {i}/{len(tasks)} done", flush=True)


if __name__ == "__main__":
    main()
