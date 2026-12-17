"""E-B1-01 step 2: audit the common page/box files written by extract.py.

Per dataset: pages, boxes, classes with counts, boxes per page, box-size distribution, empty pages,
degenerate and out-of-page boxes, duplicate boxes (same class, IoU > 0.95) and overlaps between boxes of
different classes. Definitions (also in README.md):
  degenerate      w < 1 px or h < 1 px (includes zero and negative sizes)
  out of page     any edge more than 1 px outside [0, W] x [0, H]
  duplicate       pair of boxes on one page, same class, IoU > 0.95
  overlap (diff. class), counted per pair of boxes on one page with different classes:
    touch         intersection > 10 % of the smaller box
    conflict      IoU > 0.5
    contained     intersection > 90 % of the smaller box (one box inside the other)
Usage: python -I audit.py --work DIR [datasets...]  -> DIR/audit/<dataset>.json
"""
import argparse
import json
import os
from collections import Counter

import numpy as np

AREA_BINS = [0, 1e-4, 1e-3, 1e-2, 1e-1, 0.5, np.inf]       # fraction of page area
AREA_LABELS = ["<0.01%", "0.01-0.1%", "0.1-1%", "1-10%", "10-50%", ">50%"]


def pair_stats(b, cls):
    """b: (n,4) xyxy, cls: (n,). Returns dict of pair index arrays."""
    n = len(b)
    if n < 2:
        return None
    x1 = np.maximum(b[:, None, 0], b[None, :, 0]); y1 = np.maximum(b[:, None, 1], b[None, :, 1])
    x2 = np.minimum(b[:, None, 2], b[None, :, 2]); y2 = np.minimum(b[:, None, 3], b[None, :, 3])
    inter = np.clip(x2 - x1, 0, None) * np.clip(y2 - y1, 0, None)
    area = np.clip(b[:, 2] - b[:, 0], 0, None) * np.clip(b[:, 3] - b[:, 1], 0, None)
    union = area[:, None] + area[None, :] - inter
    iou = np.where(union > 0, inter / np.where(union > 0, union, 1), 0)
    amin = np.minimum(area[:, None], area[None, :])
    iomin = np.where(amin > 0, inter / np.where(amin > 0, amin, 1), 0)
    iu = np.triu_indices(n, 1)
    same = cls[:, None] == cls[None, :]
    return {"i": iu[0], "j": iu[1], "iou": iou[iu], "iomin": iomin[iu], "same": same[iu]}


def audit(d):
    classes = d["classes"]
    C = len(classes)
    cnt = np.zeros(C, int); pages_with = np.zeros(C, int)
    per_page, rel_area, minside = [], [], []
    degenerate = np.zeros(C, int); oop = np.zeros(C, int); oop_pages = set(); deg_pages = set()
    dup_pairs = 0; dup_exact = 0; dup_boxes = 0; dup_pages = 0; dup_by_cls = Counter()
    ov = {"touch": 0, "conflict": 0, "contained": 0}; ov_pages = {k: 0 for k in ov}
    ov_cls = {k: Counter() for k in ov}
    bad_page_size = 0; empty_ids = []
    examples = {"degenerate": [], "out_of_page": [], "duplicate": [], "conflict": []}
    for p in d["pages"]:
        W, H = p["w"], p["h"]
        bx = p["boxes"]
        per_page.append(len(bx))
        if not bx:
            empty_ids.append(p["id"]); continue
        if not (W and H and W > 0 and H > 0):
            bad_page_size += 1; W = H = None
        a = np.asarray([x[:4] for x in bx], float)
        c = np.asarray([x[4] for x in bx], int)
        np.add.at(cnt, c, 1)
        pages_with[np.unique(c)] += 1
        w, h = a[:, 2], a[:, 3]
        minside.append(np.minimum(w, h))
        if W:
            rel_area.append(np.clip(w, 0, None) * np.clip(h, 0, None) / (W * H))
        deg = (w < 1) | (h < 1)
        np.add.at(degenerate, c[deg], 1)
        if deg.any():
            deg_pages.add(p["id"])
            if len(examples["degenerate"]) < 10:
                examples["degenerate"].append([p["id"], p["file"], bx[int(np.argmax(deg))]])
        if W:
            o = (a[:, 0] < -1) | (a[:, 1] < -1) | (a[:, 0] + w > W + 1) | (a[:, 1] + h > H + 1)
            np.add.at(oop, c[o], 1)
            if o.any():
                oop_pages.add(p["id"])
                if len(examples["out_of_page"]) < 10:
                    examples["out_of_page"].append([p["id"], p["file"], W, H, bx[int(np.argmax(o))]])
        xyxy = np.stack([a[:, 0], a[:, 1], a[:, 0] + w, a[:, 1] + h], 1)
        ps = pair_stats(xyxy, c)
        if ps is None:
            continue
        dup = ps["same"] & (ps["iou"] > 0.95)
        if dup.any():
            dup_pairs += int(dup.sum()); dup_pages += 1
            dup_exact += int((dup & (ps["iou"] >= 0.9999)).sum())
            idx = np.unique(np.concatenate([ps["i"][dup], ps["j"][dup]])); dup_boxes += len(idx)
            for k in np.nonzero(dup)[0]:
                dup_by_cls[classes[c[ps["i"][k]]]] += 1
            if len(examples["duplicate"]) < 10:
                k = np.nonzero(dup)[0][0]
                examples["duplicate"].append([p["id"], p["file"], bx[ps["i"][k]], bx[ps["j"][k]]])
        diff = ~ps["same"]
        for name, m in (("touch", diff & (ps["iomin"] > 0.1)), ("conflict", diff & (ps["iou"] > 0.5)),
                        ("contained", diff & (ps["iomin"] > 0.9))):
            if m.any():
                ov[name] += int(m.sum()); ov_pages[name] += 1
                for k in np.nonzero(m)[0]:
                    pair = tuple(sorted((classes[c[ps["i"][k]]], classes[c[ps["j"][k]]])))
                    ov_cls[name][" / ".join(pair)] += 1
                if name == "conflict" and len(examples["conflict"]) < 10:
                    k = np.nonzero(m)[0][0]
                    examples["conflict"].append([p["id"], p["file"], bx[ps["i"][k]], bx[ps["j"][k]]])
    per_page = np.asarray(per_page)
    ra = np.concatenate(rel_area) if rel_area else np.zeros(0)
    ms = np.concatenate(minside) if minside else np.zeros(0)
    nb = int(cnt.sum())
    q = lambda v, qs: {f"p{x:g}": float(np.percentile(v, x)) for x in qs} if len(v) else {}
    hist = np.histogram(ra, AREA_BINS)[0]
    return {
        "dataset": d["dataset"], "split": d["split"], "source": d["source"],
        "pages": len(d["pages"]), "boxes": nb, "classes_declared": d["n_categories_declared"],
        "classes_used": int((cnt > 0).sum()),
        "class_counts": {classes[i]: int(cnt[i]) for i in range(C)},
        "class_pages": {classes[i]: int(pages_with[i]) for i in range(C)},
        "unused_classes": [classes[i] for i in range(C) if cnt[i] == 0],
        "boxes_per_page": {"mean": float(per_page.mean()), "median": float(np.median(per_page)),
                           "p95": float(np.percentile(per_page, 95)), "max": int(per_page.max())},
        "box_rel_area": {**q(ra, [1, 5, 50, 95, 99]), "hist": dict(zip(AREA_LABELS, map(int, hist))),
                         "hist_frac": dict(zip(AREA_LABELS, [float(x) / max(1, nb) for x in hist]))},
        "box_min_side_px": q(ms, [1, 5, 50]),
        "empty_pages": len(empty_ids), "empty_page_examples": empty_ids[:10],
        "pages_bad_size": bad_page_size, "orphan_annotations": d.get("orphan_annotations", 0),
        "degenerate": int(degenerate.sum()), "degenerate_pages": len(deg_pages),
        "degenerate_by_class": {classes[i]: int(degenerate[i]) for i in range(C) if degenerate[i]},
        "out_of_page": int(oop.sum()), "out_of_page_pages": len(oop_pages),
        "out_of_page_by_class": {classes[i]: int(oop[i]) for i in range(C) if oop[i]},
        "duplicates": {"pairs": dup_pairs, "exact_pairs": dup_exact, "boxes": dup_boxes, "pages": dup_pages,
                       "by_class": dict(dup_by_cls.most_common())},
        "overlap_diff_class": {k: {"pairs": ov[k], "pages": ov_pages[k], "top": ov_cls[k].most_common(8)} for k in ov},
        "examples": examples,
        "member_sha256": d.get("member_sha256"), "coco_licenses": d.get("coco_licenses"),
        "other_splits": d.get("other_splits"),
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("datasets", nargs="*", default=["publaynet", "docbank", "doclaynet", "m6doc", "d4la"])
    A = ap.parse_args()
    os.makedirs(os.path.join(A.work, "audit"), exist_ok=True)
    for ds in A.datasets:
        d = json.load(open(os.path.join(A.work, "pages", f"{ds}.json")))
        r = audit(d)
        json.dump(r, open(os.path.join(A.work, "audit", f"{ds}.json"), "w"), indent=1, default=int)
        print(f"[audit] {ds}: {r['pages']} pages, {r['boxes']} boxes, empty {r['empty_pages']}, degenerate {r['degenerate']}, "
              f"out-of-page {r['out_of_page']}, dup pairs {r['duplicates']['pairs']}, "
              f"conflict pairs {r['overlap_diff_class']['conflict']['pairs']}", flush=True)
