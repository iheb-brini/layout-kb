"""Compare the PDF vector text layer with image-based layout (E-B0-01 methods) on the 26 born-digital probe pages.

    python compare.py PROBE_DIR VECTOR_DIR CLASSICAL_DIR OUT_DIR

VECTOR_DIR/<page>.json from extract.py; CLASSICAL_DIR/<setting>/<method>/<page>.json from E-B0-01's
run_all.py. Needs PyMuPDF (alignment check renders the PDF) and E-B0-01's common.py, E-B0-02's
regionscore.py. Writes to OUT_DIR:
  per-page-vector.csv    one row per page: alignment, extraction counts, ink coverage, reading order
  per-page-methods.csv   one row per page, setting and method: block counts and E-B0-02's measures
                         with the PyMuPDF text blocks (or lines, for Docstrum's lines) as reference
  tables.csv             one row per table found by PyMuPDF or pdfplumber, with what each method did there
"""
from __future__ import annotations

import argparse
import csv
import errno
import json
import re
import sys
import time
from pathlib import Path

import cv2
import numpy as np
import pymupdf
from scipy.stats import kendalltau

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "E-B0-01"))
sys.path.insert(0, str(HERE.parent / "E-B0-02"))
from common import load_page  # noqa: E402
import regionscore as S  # noqa: E402

METHODS = ["xycut", "rlsa", "docstrum", "voronoi", "whitespace"]
SETTINGS = ["raw", "noframe"]
PAD = 2            # px added around each word box before testing ink against it (anti-aliased edges)
GROW = 6           # alignment check: px added around a word box when looking for its ink


def box_poly(b):
    x0, y0, x1, y1 = (int(round(v)) for v in b[:4])
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


def box_mask(boxes, H, W, pad=0):
    m = np.zeros((H, W), bool)
    for b in boxes:
        x0, y0 = max(int(np.floor(b[0])) - pad, 0), max(int(np.floor(b[1])) - pad, 0)
        x1, y1 = min(int(np.ceil(b[2])) + pad, W), min(int(np.ceil(b[3])) + pad, H)
        if x1 > x0 and y1 > y0:
            m[y0:y1, x0:x1] = True
    return m


def iou(a, b):
    ix = max(0.0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    i = ix * iy
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i
    return i / u if u > 0 else 0.0


def alignment(pdf, img_gray, ink, words):
    """ink: the text-like ink (components no taller than 3 h and no wider than 15 h)."""
    """(1) render the PDF page at 200 dpi as build_probe.py did and compare with the JPEG;
    (2) look at the ink around each word box (below)."""
    d = pymupdf.open(pdf)
    px = d[0].get_pixmap(dpi=200, alpha=False, colorspace=pymupdf.csRGB, annots=False)
    rend = cv2.cvtColor(np.frombuffer(px.samples, np.uint8).reshape(px.height, px.width, 3), cv2.COLOR_RGB2GRAY)
    out = {"render_w": px.width, "render_h": px.height, "render_size_ok": int(rend.shape == img_gray.shape)}
    if rend.shape == img_gray.shape:
        out["render_mean_abs_diff"] = round(float(np.abs(rend.astype(np.int16) - img_gray).mean()), 3)
        (dx, dy), _ = cv2.phaseCorrelate(rend.astype(np.float64), img_gray.astype(np.float64))
        out["render_shift_x"], out["render_shift_y"] = round(dx, 2), round(dy, 2)
    # (2) per word: the ink found in the word box grown by GROW px, compared with the box. Margins are
    # positive when the ink lies inside the box; a wrong scale or offset shows as a large signed median.
    H, W = ink.shape
    mg, inside = [], 0
    for w in words:
        x0, y0 = max(int(np.floor(w[0])) - GROW, 0), max(int(np.floor(w[1])) - GROW, 0)
        x1, y1 = min(int(np.ceil(w[2])) + GROW, W), min(int(np.ceil(w[3])) + GROW, H)
        sub = ink[y0:y1, x0:x1]
        if not sub.any():
            continue
        ys, xs = np.nonzero(sub)
        e = (x0 + xs.min() - w[0], y0 + ys.min() - w[1], w[2] - (x0 + xs.max() + 1), w[3] - (y0 + ys.max() + 1))
        mg.append(e)
        inside += all(v >= -2 for v in e)
    mg = np.array(mg) if mg else np.zeros((0, 4))
    for k, nm in enumerate(("left", "top", "right", "bottom")):
        out[f"ink_margin_{nm}_median"] = round(float(np.median(mg[:, k])), 2) if len(mg) else ""
    out["words_ink_inside_2px"] = round(inside / max(len(mg), 1), 4)
    return out


def reading_order(v, xy_regions, H):
    """Sanity of the PDF's content order. Text lines in PyMuPDF's order (no sorting):
    - up_left_jumps: next line starts more than 2 line heights above and to the left of the previous one
      (a column change goes up and right; up-left means the stream jumps back);
    - tau_yx: Kendall tau between content order of text blocks and a plain top-to-bottom, left-to-right sort;
    - tau_xycut: Kendall tau between content order of text blocks and the XY-cut reading order of the
      region holding most of each block (tau-b, ties allowed)."""
    lines = v["mupdf"]["lines"]
    jumps = 0
    for a, b in zip(lines, lines[1:]):
        hgt = max(a["bbox"][3] - a["bbox"][1], 1)
        if b["bbox"][1] < a["bbox"][1] - 2 * hgt and b["bbox"][0] < a["bbox"][0] - hgt:
            jumps += 1
    blocks = [b for b in v["mupdf"]["blocks"] if b["words"] > 0]
    out = {"ro_lines": len(lines), "ro_up_left_jumps": jumps, "ro_blocks": len(blocks)}
    if len(blocks) >= 3:
        stream = np.arange(len(blocks))
        yx = np.array([(round(b["bbox"][1] / 10), b["bbox"][0]) for b in blocks], dtype=[("y", float), ("x", float)])
        rank = np.argsort(np.argsort(yx, order=("y", "x"), kind="stable"), kind="stable")
        out["ro_tau_yx"] = round(float(kendalltau(stream, rank).statistic), 3)
        if xy_regions:
            keys = []
            for b in blocks:
                ov = [iou_area(b["bbox"], r["bbox"]) for r in xy_regions]
                keys.append(xy_regions[int(np.argmax(ov))].get("order", 0) if max(ov) > 0 else -1)
            t = kendalltau(stream, keys).statistic
            out["ro_tau_xycut"] = round(float(t), 3) if t == t else ""
            out["ro_xycut_regions_used"] = len(set(keys))
    return out


def iou_area(a, r):
    """Share of box a inside box r."""
    ix = max(0.0, min(a[2], r[2]) - max(a[0], r[0]))
    iy = max(0.0, min(a[3], r[3]) - max(a[1], r[1]))
    return ix * iy / max((a[2] - a[0]) * (a[3] - a[1]), 1e-9)


def write_retry(path, keys, rows):
    """Write a CSV; wait and retry while the shared disk quota is full."""
    for attempt in range(60):
        try:
            with path.open("w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=keys, restval="")
                w.writeheader()
                w.writerows(rows)
            return
        except OSError as e:
            if e.errno != errno.EDQUOT:
                raise
            print(f"{path.name}: disk quota full, retry in 60 s", flush=True)
            time.sleep(60)
    raise OSError(errno.EDQUOT, "disk quota full for an hour")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("probe")
    ap.add_argument("vector")
    ap.add_argument("classical")
    ap.add_argument("out")
    a = ap.parse_args()
    probe, vdir, cdir, out = Path(a.probe), Path(a.vector), Path(a.classical), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    man = {Path(r["file"]).stem: r for r in csv.DictReader((probe / "manifest.csv").open()) if r["pdf"]}
    prow, mrow, trow = [], [], []
    for name, r in sorted(man.items()):
        v = json.loads((vdir / f"{name}.json").read_text())
        page = load_page(probe / r["file"], False)
        gray, ink = page.gray, page.ink.astype(bool)
        H, W = ink.shape
        h = page.h
        mu, pl = v["mupdf"], v["plumber"]
        words = [w[:4] for w in mu["words"]]
        row = {"page": name, "category": r["category"], "features": r["features"], "h": round(h, 2),
               "scale": round(v["scale"], 5), "scale_y": round(v["scale_y"], 5), "scale_expected": round(200 / 72, 5),
               "rotation": v["rotation"]}
        big = (page.boxes[:, 3] - page.boxes[:, 1] > 3 * h) | (page.boxes[:, 2] - page.boxes[:, 0] > 15 * h)
        textlike = ink & ~np.isin(page.labels, np.flatnonzero(big) + 1)   # rules, frames, pictures left out
        row.update(alignment(probe / r["pdf"], gray, textlike, words))
        # extraction counts and agreement of the two libraries
        tr = mu["trace"]
        row.update({"chars_mupdf": sum(tr["chars_by_type"].values()), "chars_plumber": pl["objects"]["chars"],
                    "chars_invisible": tr["chars_by_type"].get("3", 0), "chars_stroked": tr["chars_by_type"].get("1", 0),
                    "chars_opacity0": tr["opacity0"], "chars_fffd": tr["fffd"],
                    "words_mupdf": len(words), "words_plumber": len(pl["words"]),
                    "lines_mupdf": len(mu["lines"]), "lines_plumber": len(pl["lines"]),
                    # lines wider than 60 % of the page: on a multi-column page, a line joined across the gutter
                    "lines_wide_mupdf": sum(ln["bbox"][2] - ln["bbox"][0] > 0.6 * W for ln in mu["lines"]),
                    "lines_wide_plumber": sum(ln[2] - ln[0] > 0.6 * W for ln in pl["lines"]),
                    "blocks_mupdf": sum(1 for b in mu["blocks"] if b["words"] > 0),
                    "image_blocks": len(mu["image_blocks"]), "drawings": mu["drawings"],
                    "tables_mupdf": len([t for t in mu["tables"] if "bbox" in t]), "tables_plumber": len(pl["tables"])})
        pw = [w[:4] for w in pl["words"]]
        match = 0
        # a PyMuPDF word agrees with a pdfplumber word when each box holds the other's centre (the two
        # libraries draw different word heights: PyMuPDF from the font's ascender and descender)
        def cin(a, b):
            cx, cy = (a[0] + a[2]) / 2, (a[1] + a[3]) / 2
            return b[0] <= cx <= b[2] and b[1] <= cy <= b[3]
        for w in words:
            if any(cin(w, q) and cin(q, w) for q in pw if q[0] < w[2] and q[2] > w[0] and q[1] < w[3] and q[3] > w[1]):
                match += 1
        row["words_mupdf_in_plumber"] = round(match / max(len(words), 1), 4)
        # ink coverage
        wm = box_mask(words, H, W, PAD)
        im = box_mask([b["bbox"] for b in mu["image_blocks"]], H, W, 0)
        n_ink, n_tl = int(ink.sum()), int(textlike.sum())
        unc = textlike & ~wm
        row.update({"ink_px": n_ink, "textlike_ink_px": n_tl,
                    "cov_all_ink": round(float((ink & wm).sum()) / max(n_ink, 1), 4),
                    "cov_textlike_ink": round(float((textlike & wm).sum()) / max(n_tl, 1), 4),
                    "cov_textlike_ink_outside_images": round(float((textlike & wm & ~im).sum()) / max(int((textlike & ~im).sum()), 1), 4),
                    "uncovered_textlike_in_images": round(float((unc & im).sum()) / max(int(unc.sum()), 1), 4),
                    "words_without_ink": sum(1 for w in words if not ink[int(w[1]):int(np.ceil(w[3])), int(w[0]):int(np.ceil(w[2]))].any()),
                    "word_area_share": round(float(box_mask(words, H, W, 0).sum()) / (H * W), 4)})
        # reading order
        xy = json.loads((cdir / "noframe" / "xycut" / f"{name}.json").read_text())["regions"]
        row.update(reading_order(v, xy, H))
        prow.append(row)
        # methods against the text blocks
        tb = [b["bbox"] for b in mu["blocks"] if b["words"] > 0]
        tl = [ln["bbox"] for ln in mu["lines"]]
        notext = ~box_mask(tb, H, W, PAD)
        tabs = [("pymupdf", t) for t in mu["tables"] if "bbox" in t] + [("pdfplumber", t) for t in pl["tables"]]
        for s in SETTINGS:
            for m in METHODS:
                doc = json.loads((cdir / s / m / f"{name}.json").read_text())
                regs = doc["regions"]
                preds = [q["polygon"] for q in regs]
                sc = S.score_page(ink, [box_poly(b) for b in tb], preds, notext)
                mrow.append({"page": name, "category": r["category"], "multicolumn": int(bool(re.search(r"[2-9] columns", r["features"]))),
                             "setting": s, "method": m, "reference": "mupdf-blocks", "n_regions": len(regs),
                             "n_ref_blocks": len(tb), **sc})
                if m == "docstrum":
                    lp = [q["polygon"] for q in doc["lines"]]
                    sc = S.score_page(ink, [box_poly(b) for b in tl], lp, notext)
                    mrow.append({"page": name, "category": r["category"], "multicolumn": mrow[-1]["multicolumn"],
                                 "setting": s, "method": "docstrum-lines", "reference": "mupdf-lines",
                                 "n_regions": len(lp), "n_ref_blocks": len(tl), **sc})
                # tables: regions with most of their box inside the table, and regions straddling its edge
                for src, t in tabs:
                    tb_ = t["bbox"]
                    inside = sum(1 for q in regs if iou_area(q["bbox"], tb_) >= 0.5)
                    spill = sum(1 for q in regs if 0.05 < iou_area(tb_, q["bbox"]) and iou_area(q["bbox"], tb_) < 0.5)
                    trow.append({"page": name, "source": src, "bbox": [round(x) for x in tb_], "rows": t["rows"], "cols": t["cols"],
                                 "setting": s, "method": m, "regions_inside": inside, "regions_straddling": spill,
                                 "other_source_match": int(any(iou(tb_, u["bbox"]) >= 0.5 for s2, u in tabs if s2 != src))})
        print(f"{name:34s} cov_textlike {row['cov_textlike_ink']:.3f} margins {row['ink_margin_left_median']},{row['ink_margin_top_median']},"
              f"{row['ink_margin_right_median']},{row['ink_margin_bottom_median']} inside {row['words_ink_inside_2px']} "
              f"mad {row.get('render_mean_abs_diff')} jumps {row['ro_up_left_jumps']} tau_xy {row.get('ro_tau_yx')} "
              f"tau_xycut {row.get('ro_tau_xycut')}", flush=True)
    for fn, rows in (("per-page-vector.csv", prow), ("per-page-methods.csv", mrow), ("tables.csv", trow)):
        keys = []
        for x in rows:
            keys += [k for k in x if k not in keys]
        write_retry(out / fn, keys, rows)
    print("done")


if __name__ == "__main__":
    main()
