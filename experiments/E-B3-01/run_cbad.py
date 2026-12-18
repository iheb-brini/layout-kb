#!/usr/bin/env python3
"""Run the classical line finders of lines.py over the pages of one cBAD 2017 work folder.

The work folder is made by experiments/E-B3-02/cbad_eval.py `prepare` (manifest.tsv, gt_txt/).
For each page: read grey, shrink so the longer side is at most MAX_SIDE px, binarise and label
(E-B0-01 common.page_from_gray, page frames dropped), then for each setting (zone layout) and each
variant (method + parameters) write the baselines, scaled back to the original image, as evaluator
txt (one baseline per line, x1,y1;x2,y2;...) to <out>/<setting>/<variant>/<key>.txt.

Settings: `page` = the whole page is one zone; `regions` = each ground-truth TextRegion of the page is
one zone and components whose centroid is in no region are ignored (cBAD 2017 Track A gives the
text regions to the participants).

usage: run_cbad.py --work W --out O [--settings page regions] [--variants V.json] [--jobs 8] [--limit N] [--every K]
"""
import argparse
import json
import os
import sys
import time
import traceback
import xml.etree.ElementTree as ET
from multiprocessing import Pool
from pathlib import Path

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")

import cv2  # noqa: E402
import numpy as np  # noqa: E402

cv2.setNumThreads(1)
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lines as L  # noqa: E402

MAX_SIDE = 3000
DEFAULT_VARIANTS = {"pp": ["pp", {}], "docstrum": ["docstrum", {}], "rlsa": ["rlsa", {}]}


def local(tag):
    return tag.rsplit("}", 1)[-1]


def text_regions(xml_path):
    """Polygons of all TextRegion elements (any nesting), from Coords/@points."""
    out = []
    for el in ET.parse(xml_path).getroot().iter():
        if local(el.tag) != "TextRegion":
            continue
        for ch in el:
            if local(ch.tag) == "Coords" and ch.get("points"):
                pts = [tuple(float(v) for v in t.split(",")[:2]) for t in ch.get("points").split() if "," in t]
                if len(pts) >= 3:
                    out.append(np.array(pts))
    return out


def write_txt(path, baselines):
    with open(path, "w") as fp:
        for bl in baselines:
            fp.write(";".join(f"{int(round(x))},{int(round(y))}" for x, y in bl) + "\n")


def do_page(job):
    row, out, settings, variants = job
    key = row["key"]
    rec_path = Path(out) / "_pages" / f"{key}.json"
    if rec_path.is_file():
        return json.loads(rec_path.read_text())
    rec = {"key": key, "ok": True}
    try:
        t0 = time.perf_counter()
        gray = cv2.imread(row["image"], cv2.IMREAD_GRAYSCALE)
        H, W = gray.shape
        s = min(1.0, MAX_SIDE / max(H, W))
        if s < 1.0:
            gray = cv2.resize(gray, (int(round(W * s)), int(round(H * s))), interpolation=cv2.INTER_AREA)
        page = L.C.page_from_gray(key, gray, drop_frames=True)
        rec.update({"width": W, "height": H, "scale": round(s, 4), "h": round(page.h, 2),
                    "components": int(len(page.areas)), "prep_seconds": round(time.perf_counter() - t0, 3)})
        allidx = np.arange(len(page.areas))
        zones = {}
        if "page" in settings:
            zones["page"] = [allidx]
        if "regions" in settings:
            zl = []
            cx = np.clip(np.round(page.centroids[:, 0]).astype(int), 0, gray.shape[1] - 1)
            cy = np.clip(np.round(page.centroids[:, 1]).astype(int), 0, gray.shape[0] - 1)
            for poly in text_regions(row["gt"]):
                m = np.zeros(gray.shape, np.uint8)
                cv2.fillPoly(m, [np.round(poly * s).astype(np.int32)], 1)
                zl.append(allidx[m[cy, cx] > 0])
            zones["regions"] = zl
            rec["regions"] = len(zl)
        rec["methods"] = {}
        for st in settings:
            for vname, (meth, params) in variants.items():
                t1 = time.perf_counter()
                bls = []
                for idx in zones[st]:
                    if len(idx) == 0:
                        continue
                    found, _ = L.METHODS[meth](L.Zone(page, idx), params)
                    bls += [[(x / s, y / s) for x, y in ln["baseline"]] for ln in found]
                d = Path(out) / st / vname
                d.mkdir(parents=True, exist_ok=True)
                write_txt(d / f"{key}.txt", bls)
                rec["methods"][f"{st}/{vname}"] = {"lines": len(bls), "seconds": round(time.perf_counter() - t1, 3)}
    except Exception as e:  # a failing page is scored as empty and listed
        rec = {"key": key, "ok": False, "error": f"{type(e).__name__}: {e}", "trace": traceback.format_exc()[-2000:]}
        for st in settings:
            for vname in variants:
                d = Path(out) / st / vname
                d.mkdir(parents=True, exist_ok=True)
                if not (d / f"{key}.txt").exists():
                    write_txt(d / f"{key}.txt", [])
    rec_path.parent.mkdir(parents=True, exist_ok=True)
    rec_path.write_text(json.dumps(rec))
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--settings", nargs="+", default=["page"], choices=["page", "regions"])
    ap.add_argument("--variants", help="JSON file {name: [method, params]}; default pp, docstrum, rlsa")
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--every", type=int, default=1, help="take every k-th page of the manifest")
    a = ap.parse_args()
    variants = json.loads(Path(a.variants).read_text()) if a.variants else DEFAULT_VARIANTS
    rows = []
    with open(Path(a.work) / "manifest.tsv") as fp:
        next(fp)
        for line in fp:
            k, img, gt, n = line.rstrip("\n").split("\t")
            rows.append({"key": k, "image": img, "gt": gt})
    rows = rows[:: a.every]
    if a.limit:
        rows = rows[: a.limit]
    Path(a.out).mkdir(parents=True, exist_ok=True)
    (Path(a.out) / "keys.txt").write_text("".join(r["key"] + "\n" for r in rows))
    t0 = time.time()
    recs = []
    with Pool(a.jobs, maxtasksperchild=50) as pool:
        for i, r in enumerate(pool.imap_unordered(do_page, [(r, a.out, a.settings, variants) for r in rows], chunksize=1)):
            recs.append(r)
            if (i + 1) % 50 == 0 or i + 1 == len(rows):
                print(f"[{time.strftime('%H:%M:%S')}] {i + 1}/{len(rows)} pages, {time.time() - t0:.0f} s", flush=True)
    bad = [r for r in recs if not r.get("ok")]
    summ = {"pages": len(recs), "failed": len(bad), "failed_keys": [r["key"] for r in bad],
            "wall_seconds": round(time.time() - t0, 1), "max_side": MAX_SIDE, "settings": a.settings,
            "variants": variants}
    (Path(a.out) / "run_summary.json").write_text(json.dumps(summ, indent=1))
    print(json.dumps({k: v for k, v in summ.items() if k != "variants"}))
    for r in bad[:5]:
        print(r["key"], r["error"], file=sys.stderr)


if __name__ == "__main__":
    main()
