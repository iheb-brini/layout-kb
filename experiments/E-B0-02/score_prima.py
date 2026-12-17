"""Score the E-B0-01 methods' regions on PRImA against its PAGE XML ground truth.

    python score_prima.py PRIMA_DIR PRED_DIR OUT_CSV [--jobs 8] [--gt-stats GT_JSON]

PRIMA_DIR holds Images/*.tif and XML/*.xml (PAGE 2010-03-19; file names are N.xml or pc-N.xml for
image N.tif, or N.png after to_png.py). PRED_DIR/<setting>/<method>/<page>.json come from
run_methods.py. Writes one row per page, setting, method and view to OUT_CSV (regionscore's counts),
and with --gt-stats a JSON of ground-truth region counts.

Views (decided before scoring; README section "Ground truth classes"):
  text  references = every TextRegion, whatever its @type; dontcare = all other regions except
        those (Image, Graphic, LineDrawing, Chart, Table, Maths, Separator, Noise, Frame, ...),
        minus the text regions. A prediction with half or more of its ink in dontcare is ignored.
  all   references = every region except Separator, Noise and Frame regions (class-agnostic);
        dontcare = Separator, Noise and Frame regions minus the references.
Foreground = E-B0-01's Sauvola ink of the page (raw setting, specks under 4 px dropped), the same
mask for every method and both settings.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "E-B0-01"))
from common import page_from_gray  # noqa: E402
import regionscore as S  # noqa: E402

METHODS = ["xycut", "rlsa", "docstrum", "voronoi", "whitespace"]
SETTINGS = ["raw", "noframe"]
NOT_CONTENT = {"SeparatorRegion", "NoiseRegion", "FrameRegion"}


def parse_gt(path: Path):
    root = ET.parse(path).getroot()
    ns = root.tag.split("}")[0] + "}" if root.tag.startswith("{") else ""
    page = root.find(f"{ns}Page")
    regs = []
    for el in page.iter():
        tag = el.tag.replace(ns, "")
        if not tag.endswith("Region"):
            continue
        co = el.find(f"{ns}Coords")
        if co is None:
            continue
        pts = [[int(float(p.get("x"))), int(float(p.get("y")))] for p in co.findall(f"{ns}Point")]
        if not pts and co.get("points"):
            pts = [[int(float(v)) for v in q.split(",")] for q in co.get("points").split()]
        if len(pts) < 3:
            continue
        regs.append({"tag": tag, "type": el.get("type", ""), "polygon": pts})
    return page.get("imageFilename"), int(page.get("imageWidth")), int(page.get("imageHeight")), regs


def gt_index(prima: Path):
    idx = {}
    for x in sorted((prima / "XML").glob("*.xml")):
        img, W, H, regs = parse_gt(x)
        # pair by file name (N.xml or pc-N.xml -> Images/N.tif): on 30 pages @imageFilename names an
        # older scan file (mp00145c.tif ...); sizes agree on 473 pages and differ by <= 10 px on 5 (gt_size_ok)
        idx[x.stem.removeprefix("pc-")] = {"xml": str(x), "image_in_xml": img, "W": W, "H": H, "regions": regs}
    return idx


def union(polys, H, W):
    m = np.zeros((H, W), np.uint8)
    for p in polys:
        cv2.fillPoly(m, [np.asarray(p, np.int32).reshape(-1, 1, 2)], 1)
    return m.astype(bool)


def score_one(task):
    name, img, gt, pred_dir = task
    gray = cv2.imread(img, cv2.IMREAD_GRAYSCALE)
    H, W = gray.shape
    fg = page_from_gray(name, gray, False).ink.astype(bool)
    regs = gt["regions"]
    text = [r["polygon"] for r in regs if r["tag"] == "TextRegion"]
    other = [r["polygon"] for r in regs if r["tag"] != "TextRegion"]
    content = [r["polygon"] for r in regs if r["tag"] not in NOT_CONTENT]
    notcontent = [r["polygon"] for r in regs if r["tag"] in NOT_CONTENT]
    views = {"text": (text, union(other, H, W) & ~union(text, H, W)),
             "all": (content, union(notcontent, H, W) & ~union(content, H, W))}
    rows = []
    for s in SETTINGS:
        for m in METHODS:
            js = Path(pred_dir) / s / m / f"{name}.json"
            if not js.exists():
                rows.append({"page": name, "setting": s, "method": m, "view": "-", "status": "missing"})
                continue
            doc = json.loads(js.read_text())
            assert (doc["width"], doc["height"]) == (W, H), (name, m)
            preds = [r["polygon"] for r in doc["regions"]]
            for v, (refs, dc) in views.items():
                r = S.score_page(fg, refs, preds, dc)
                rows.append({"page": name, "setting": s, "method": m, "view": v, "status": "ok",
                             "W": W, "H": H, "gt_size_ok": int((gt["W"], gt["H"]) == (W, H)), "fg_px": int(fg.sum()), **r})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prima")
    ap.add_argument("preds")
    ap.add_argument("out_csv")
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--gt-stats", default="")
    a = ap.parse_args()
    prima = Path(a.prima)
    idx = gt_index(prima)
    imgs = {p.stem: str(p) for p in sorted((prima / "Images").glob("*")) if p.suffix in (".tif", ".png")}
    names = sorted(set(idx) & set(imgs))
    print(f"{len(imgs)} images, {len(idx)} XML, {len(names)} pairs", flush=True)
    if a.gt_stats:
        tags, types, per_page = Counter(), Counter(), []
        for n in names:
            rs = idx[n]["regions"]
            tags.update(r["tag"] for r in rs)
            types.update(r["type"] or "-" for r in rs if r["tag"] == "TextRegion")
            per_page.append(sum(r["tag"] == "TextRegion" for r in rs))
        Path(a.gt_stats).write_text(json.dumps({
            "images": len(imgs), "xml": len(idx), "pairs": len(names),
            "unpaired_images": sorted(set(imgs) - set(idx)), "unpaired_xml": sorted(set(idx) - set(imgs)),
            "region_tags": dict(tags.most_common()), "text_region_types": dict(types.most_common()),
            "text_regions_per_page": {"median": float(np.median(per_page)), "min": int(min(per_page)),
                                      "max": int(max(per_page)), "total": int(sum(per_page))},
            "pages_without_text_region": int(sum(p == 0 for p in per_page))}, indent=1))
    if a.limit:
        names = names[: a.limit]
    tasks = [(n, imgs[n], idx[n], a.preds) for n in names]
    out = []
    with Pool(a.jobs, maxtasksperchild=8) as pool:
        for k, rows in enumerate(pool.imap_unordered(score_one, tasks), 1):
            out += rows
            if k % 25 == 0:
                print(f"scored {k}/{len(tasks)} pages", flush=True)
    keys = []
    for r in out:
        keys += [k for k in r if k not in keys]
    out.sort(key=lambda r: (r["setting"], r["method"], r["view"], r["page"]))
    with open(a.out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, restval="")
        w.writeheader()
        w.writerows(out)
    print(f"wrote {len(out)} rows to {a.out_csv}")


if __name__ == "__main__":
    main()
