"""Tables, metrics.json and example overlays for the E-B0-04 run folder.

    python summarize.py PROBE_DIR VECTOR_DIR CLASSICAL_DIR COMPARE_DIR RUN_DIR [--examples p1,p2,...]

Reads compare.py's CSVs; writes RUN_DIR/metrics.json, table.md, the three per-page CSVs and
RUN_DIR/examples/<page>.jpg (vector layer next to the Voronoi regions, at most about 300 KB each).
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "E-B0-01"))
sys.path.insert(0, str(HERE.parent / "E-B0-02"))
from common import load_page  # noqa: E402
import regionscore as S  # noqa: E402

METHODS = ["xycut", "rlsa", "docstrum", "voronoi", "whitespace", "docstrum-lines"]
SETTINGS = ["raw", "noframe"]
EXAMPLES = "paper-02-astro-figure-table,report-03-usgs-factsheet,report-05-eia-charts,report-07-fed-tables"


def f(x):
    return float(x) if x not in ("", None) else float("nan")


def med(v):
    v = [x for x in v if x == x]
    return round(float(np.median(v)), 3) if v else None


def has_table(r):
    return "table" in r["features"] or "table" in r["page"]


def multicol(r):
    return bool(re.search(r"[2-9] columns", r["features"]))   # "2 columns", "abstract across 2 columns"; not "number columns"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("probe")
    ap.add_argument("vector")
    ap.add_argument("classical")
    ap.add_argument("compare")
    ap.add_argument("run")
    ap.add_argument("--examples", default=EXAMPLES)
    a = ap.parse_args()
    probe, vdir, cdir, cmp_, run = Path(a.probe), Path(a.vector), Path(a.classical), Path(a.compare), Path(a.run)
    run.mkdir(parents=True, exist_ok=True)
    pv = list(csv.DictReader((cmp_ / "per-page-vector.csv").open()))
    pm = list(csv.DictReader((cmp_ / "per-page-methods.csv").open()))
    tb = list(csv.DictReader((cmp_ / "tables.csv").open()))
    for fn in ("per-page-vector.csv", "per-page-methods.csv", "tables.csv"):
        shutil.copy(cmp_ / fn, run / fn)
    M = {"pages": len(pv), "pages_by_category": {c: sum(r["category"] == c for r in pv) for c in sorted({r["category"] for r in pv})}}
    # alignment
    M["alignment"] = {
        "scale_px_per_pt": sorted({r["scale"] for r in pv}), "scale_expected": 200 / 72,
        "scale_x_equals_y": all(abs(f(r["scale"]) - f(r["scale_y"])) < 1e-3 for r in pv),
        "rotation_nonzero": sum(r["rotation"] != "0" for r in pv),
        "render_same_size": sum(r["render_size_ok"] == "1" for r in pv),
        "render_shift_max_px": max(max(abs(f(r["render_shift_x"])), abs(f(r["render_shift_y"]))) for r in pv),
        "render_mean_abs_diff_grey": {"median": med([f(r["render_mean_abs_diff"]) for r in pv]), "max": max(f(r["render_mean_abs_diff"]) for r in pv)},
        "ink_margin_left_median_px": med([f(r["ink_margin_left_median"]) for r in pv]),
        "ink_margin_right_median_px": med([f(r["ink_margin_right_median"]) for r in pv]),
        "pages_left_right_margin_within_1px": sum(abs(f(r["ink_margin_left_median"])) <= 1 and abs(f(r["ink_margin_right_median"])) <= 1 for r in pv),
        "words_ink_inside_2px_median": med([f(r["words_ink_inside_2px"]) for r in pv]),
    }
    # extraction
    M["extraction"] = {k: int(sum(f(r[k]) for r in pv)) for k in (
        "chars_mupdf", "chars_plumber", "chars_invisible", "chars_stroked", "chars_opacity0", "chars_fffd",
        "words_mupdf", "words_plumber", "lines_mupdf", "lines_plumber", "lines_wide_mupdf", "lines_wide_plumber", "blocks_mupdf", "image_blocks", "tables_mupdf", "tables_plumber",
        "words_without_ink")}
    M["extraction"]["wide_lines_on_multicolumn_pages"] = {r["page"]: {"mupdf": int(r["lines_wide_mupdf"]), "plumber": int(r["lines_wide_plumber"])}
                                                          for r in pv if multicol(r)}
    M["extraction"]["fffd_by_page"] = {r["page"]: int(r["chars_fffd"]) for r in pv if f(r["chars_fffd"]) > 0}
    M["extraction"]["pages_without_text_layer"] = sum(f(r["chars_mupdf"]) == 0 for r in pv)
    M["extraction"]["words_mupdf_in_plumber_median"] = med([f(r["words_mupdf_in_plumber"]) for r in pv])
    M["extraction"]["pages_words_mupdf_in_plumber_below_0.9"] = [r["page"] for r in pv if f(r["words_mupdf_in_plumber"]) < 0.9]
    # coverage
    M["coverage"] = {
        "textlike_ink_in_words": {"median": med([f(r["cov_textlike_ink"]) for r in pv]), "min": min(f(r["cov_textlike_ink"]) for r in pv),
                                  "pooled": round(sum(f(r["cov_textlike_ink"]) * f(r["textlike_ink_px"]) for r in pv) / sum(f(r["textlike_ink_px"]) for r in pv), 4)},
        "textlike_ink_outside_image_blocks_in_words": {"median": med([f(r["cov_textlike_ink_outside_images"]) for r in pv]),
                                                       "min": min(f(r["cov_textlike_ink_outside_images"]) for r in pv),
                                                       "pages_below_0.95": {r["page"]: f(r["cov_textlike_ink_outside_images"]) for r in pv if f(r["cov_textlike_ink_outside_images"]) < 0.95}},
        "all_ink_in_words": {"median": med([f(r["cov_all_ink"]) for r in pv]), "min": min(f(r["cov_all_ink"]) for r in pv)},
        "pages_textlike_below_0.95": {r["page"]: {"cov": f(r["cov_textlike_ink"]), "uncovered_in_image_blocks": f(r["uncovered_textlike_in_images"])}
                                      for r in pv if f(r["cov_textlike_ink"]) < 0.95},
    }
    # methods vs PyMuPDF blocks
    M["methods_vs_mupdf_blocks"] = {}
    for s in SETTINGS:
        for m in METHODS:
            rr = [r for r in pm if r["setting"] == s and r["method"] == m]
            ag = S.aggregate(rr)
            ratio = np.array([f(r["n_regions"]) / max(f(r["n_ref_blocks"]), 1) for r in rr])
            ag.update({"count_ratio_median": round(float(np.median(ratio)), 3),
                       "pages_count_within_1.5x": int(((ratio >= 1 / 1.5) & (ratio <= 1.5)).sum()),
                       "count_spearman": round(float(_spearman([f(r["n_regions"]) for r in rr], [f(r["n_ref_blocks"]) for r in rr])), 3)})
            for sub, sel in (("multicolumn", lambda r: r["multicolumn"] == "1"), ("single", lambda r: r["multicolumn"] == "0")):
                q = S.aggregate([r for r in rr if sel(r)])
                ag[f"{sub}_pages"] = q["pages"]
                ag[f"{sub}_side_merges_per_page"] = q["side_merges_per_page"]
                ag[f"{sub}_obj_F1_fg"] = q["obj_F1_fg"]
            M["methods_vs_mupdf_blocks"][f"{s}/{m}"] = ag
    # reading order
    M["reading_order"] = {
        "up_left_jumps_total": int(sum(f(r["ro_up_left_jumps"]) for r in pv)),
        "pages_with_up_left_jumps": {r["page"]: int(r["ro_up_left_jumps"]) for r in pv if f(r["ro_up_left_jumps"]) > 0},
        "tau_stream_vs_yx_median": med([f(r["ro_tau_yx"]) for r in pv]),
        "tau_stream_vs_xycut_median": med([f(r["ro_tau_xycut"]) for r in pv]),
        "pages_xycut_one_region": [r["page"] for r in pv if r["ro_tau_xycut"] == ""],
        "pages_tau_xycut_below_0.5": {r["page"]: f(r["ro_tau_xycut"]) for r in pv if r["ro_tau_xycut"] != "" and f(r["ro_tau_xycut"]) < 0.5},
    }
    # tables
    one = [r for r in tb if r["setting"] == "noframe" and r["method"] == "xycut"]
    pages_t = {r["page"] for r in pv if has_table(r)}
    found = {src: {r["page"] for r in one if r["source"] == src} for src in ("pymupdf", "pdfplumber")}
    M["tables"] = {
        "pages_with_table_in_manifest": sorted(pages_t),
        **{f"{src}_tables": sum(r["source"] == src for r in one) for src in ("pymupdf", "pdfplumber")},
        **{f"{src}_pages_with_table_found": sorted(found[src]) for src in found},
        **{f"{src}_manifest_table_pages_found": len(pages_t & found[src]) for src in found},
        **{f"{src}_tables_matched_by_other": sum(r["source"] == src and r["other_source_match"] == "1" for r in one) for src in found},
        "regions_inside_table_median": {m: med([f(r["regions_inside"]) for r in tb if r["setting"] == "noframe" and r["method"] == m and r["source"] == "pymupdf"])
                                        for m in METHODS[:5]},
        "tables_with_region_straddling": {m: sum(f(r["regions_straddling"]) > 0 for r in tb if r["setting"] == "noframe" and r["method"] == m and r["source"] == "pymupdf")
                                          for m in METHODS[:5]},
    }
    (run / "metrics.json").write_text(json.dumps(M, indent=1, default=float))
    write_table(run, M, pv)
    examples(probe, vdir, cdir, run, a.examples.split(","))


def _spearman(x, y):
    from scipy.stats import spearmanr
    return spearmanr(x, y).statistic


def write_table(run, M, pv):
    L = ["# E-B0-04 tables", "",
         "26 born-digital probe pages (10 papers, 10 reports, 6 blank forms). The PDF text layer (PyMuPDF, pdfplumber) against image-based layout (the E-B0-01 methods) on the probe images, which are the same pages rendered at 200 dpi. **PyMuPDF's text blocks are a reference, not ground truth**: they are whatever the PDF producer and PyMuPDF's grouping give.", "",
         "## Per page", "",
         "| Page | Words (PyMuPDF / pdfplumber) | Agree | Lines | Blocks | Image blocks | Tables (PyMuPDF / pdfplumber) | Text-like ink in words (outside image blocks) | Up-left jumps | tau(stream, y-x) | tau(stream, XY-cut) |",
         "| --- | --- | ---: | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |"]
    for r in pv:
        L.append(f"| {r['page']} | {r['words_mupdf']} / {r['words_plumber']} | {f(r['words_mupdf_in_plumber']):.2f} | {r['lines_mupdf']} / {r['lines_plumber']} | "
                 f"{r['blocks_mupdf']} | {r['image_blocks']} | {r['tables_mupdf']} / {r['tables_plumber']} | {f(r['cov_textlike_ink']):.3f} ({f(r['cov_textlike_ink_outside_images']):.3f}) | "
                 f"{r['ro_up_left_jumps']} | {r['ro_tau_yx']} | {r['ro_tau_xycut'] or '- (1 region)'} |")
    L += ["", "`Agree`: share of PyMuPDF words whose box and a pdfplumber word's box hold each other's centre. `Text-like ink in words`: share of the page's ink in components no taller than 3 h and no wider than 15 h that lies inside a PyMuPDF word box (+2 px). `Up-left jumps`: consecutive text lines in content order where the next starts more than 2 line heights higher and further left. tau: Kendall tau-b between content order of text blocks and a top-to-bottom sort, or the XY-cut (`noframe`) order of the region holding each block.", "",
          "## Image-based methods against the PyMuPDF text blocks", "",
          "E-B0-02's measures (`regionscore.py`), foreground = the page's Sauvola ink; references = PyMuPDF text blocks; a region with half or more of its ink outside every text block is ignored. `docstrum-lines` scores Docstrum's text lines against PyMuPDF's lines.", ""]
    for s in SETTINGS:
        L += [f"### Setting `{s}`", "",
              "| Method | Regions / blocks (median ratio) | Pages within 1.5x | Spearman | Pixel P | Pixel R | Pixel F1 | Obj. F1 @0.5 | Split blocks | Merged blocks | Side-by-side merges / page (multi-col / other) | Ignored |",
              "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |"]
        for m in METHODS:
            g = M["methods_vs_mupdf_blocks"][f"{s}/{m}"]
            L.append(f"| {m} | {g['count_ratio_median']:.2f} | {g['pages_count_within_1.5x']} | {g['count_spearman']:.2f} | {g['pix_P']:.3f} | {g['pix_R']:.3f} | {g['pix_F1']:.3f} | "
                     f"{g['obj_F1_fg']:.3f} | {g['split_ref_share']:.1%} | {g['merged_ref_share']:.1%} | {g['multicolumn_side_merges_per_page']:.1f} / {g['single_side_merges_per_page']:.1f} | {g['n_pred_ignored']} |")
        L.append("")
    t = M["tables"]
    L += ["## Tables", "",
          f"Pages whose manifest features (or name) mention a table: {len(t['pages_with_table_in_manifest'])} ({', '.join(t['pages_with_table_in_manifest'])}).", "",
          "| Library | Tables found | On pages | Manifest table pages found | Matched by the other library (IoU >= 0.5) |", "| --- | ---: | ---: | ---: | ---: |"]
    for src in ("pymupdf", "pdfplumber"):
        L.append(f"| {src} | {t[f'{src}_tables']} | {len(t[f'{src}_pages_with_table_found'])} | {t[f'{src}_manifest_table_pages_found']} of {len(t['pages_with_table_in_manifest'])} | {t[f'{src}_tables_matched_by_other']} |")
    L += ["", "Regions per PyMuPDF table (`noframe`, median, regions with half their box inside): " +
          ", ".join(f"{m} {v}" for m, v in t["regions_inside_table_median"].items()) + ". Tables with a region straddling the edge: " +
          ", ".join(f"{m} {v}" for m, v in t["tables_with_region_straddling"].items()) + f" (of {t['pymupdf_tables']}).", ""]
    (run / "table.md").write_text("\n".join(L) + "\n")


PALETTE = [(0x2b, 0x6c, 0xc4), (0xd9, 0x48, 0x2b), (0x1e, 0x9e, 0x5a), (0x9b, 0x4d, 0xca), (0xe0, 0x9b, 0x10),
           (0x18, 0xa0, 0xb8), (0xc2, 0x3b, 0x80), (0x6b, 0x8e, 0x23)]


def examples(probe, vdir, cdir, run, pages, height=1100):
    ex = run / "examples"
    ex.mkdir(exist_ok=True)
    man = {Path(r["file"]).stem: r for r in csv.DictReader((probe / "manifest.csv").open())}
    credits = ["# E-B0-04 examples", "",
               "Left: the PDF's vector text layer on the probe image: PyMuPDF word boxes (light blue), text blocks (green, numbered in content-stream order), image blocks (grey dashed outline), tables found by PyMuPDF (magenta) and pdfplumber (orange), and text-like ink that no word box covers (red). Right: Voronoi regions (`noframe`), each in its own colour, with XY-cut's reading order of its blocks for comparison in the top-left corner of each XY-cut block (black numbers).", "",
               "| File | Page | Source | Licence | Credit |", "| --- | --- | --- | --- | --- |"]
    for name in pages:
        r = man[name]
        v = json.loads((vdir / f"{name}.json").read_text())
        page = load_page(probe / r["file"], False)
        img = cv2.imread(str(probe / r["file"]))
        H, W = page.ink.shape
        s = height / H
        base = cv2.resize(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), (int(round(W * s)), height), interpolation=cv2.INTER_AREA)
        base = cv2.cvtColor((140 + base.astype(np.float32) * (115 / 255)).astype(np.uint8), cv2.COLOR_GRAY2BGR)
        left, right = base.copy(), base.copy()
        P = lambda b: (int(b[0] * s), int(b[1] * s), int(np.ceil(b[2] * s)), int(np.ceil(b[3] * s)))  # noqa: E731
        fill = left.copy()
        for w in v["mupdf"]["words"]:
            x0, y0, x1, y1 = P(w)
            cv2.rectangle(fill, (x0, y0), (x1, y1), (235, 190, 120), -1)
        left = cv2.addWeighted(fill, 0.45, left, 0.55, 0)
        h = page.h
        big = (page.boxes[:, 3] - page.boxes[:, 1] > 3 * h) | (page.boxes[:, 2] - page.boxes[:, 0] > 15 * h)
        tl = page.ink.astype(bool) & ~np.isin(page.labels, np.flatnonzero(big) + 1)
        wm = np.zeros((H, W), bool)
        for w in v["mupdf"]["words"]:
            wm[max(int(w[1]) - 2, 0):int(np.ceil(w[3])) + 2, max(int(w[0]) - 2, 0):int(np.ceil(w[2])) + 2] = True
        unc = cv2.resize((tl & ~wm).astype(np.uint8) * 255, (left.shape[1], height), interpolation=cv2.INTER_AREA) > 40
        left[unc] = (40, 40, 220)
        for b in v["mupdf"]["image_blocks"]:
            x0, y0, x1, y1 = P(b["bbox"])
            for x in range(x0, x1, 8):
                cv2.line(left, (x, y0), (min(x + 4, x1), y0), (110, 110, 110), 1)
                cv2.line(left, (x, y1), (min(x + 4, x1), y1), (110, 110, 110), 1)
            for y in range(y0, y1, 8):
                cv2.line(left, (x0, y), (x0, min(y + 4, y1)), (110, 110, 110), 1)
                cv2.line(left, (x1, y), (x1, min(y + 4, y1)), (110, 110, 110), 1)
        for k, b in enumerate(bb for bb in v["mupdf"]["blocks"] if bb["words"] > 0):
            x0, y0, x1, y1 = P(b["bbox"])
            cv2.rectangle(left, (x0, y0), (x1, y1), (60, 150, 30), 2)
            cv2.putText(left, str(k), (x0 + 2, y0 + 13), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (30, 100, 10), 1, cv2.LINE_AA)
        for src, col in (("mupdf", (180, 40, 200)), ("plumber", (20, 140, 240))):
            for t in v[src]["tables"]:
                if "bbox" in t:
                    x0, y0, x1, y1 = P(t["bbox"])
                    cv2.rectangle(left, (x0, y0), (x1, y1), col, 2)
        doc = json.loads((cdir / "noframe" / "voronoi" / f"{name}.json").read_text())
        fill = right.copy()
        for i, q in enumerate(doc["regions"]):
            c = PALETTE[i % len(PALETTE)][::-1]
            poly = (np.asarray(q["polygon"], np.float64) * s).astype(np.int32).reshape(-1, 1, 2)
            cv2.fillPoly(fill, [poly], c)
            cv2.polylines(right, [poly], True, c, 2)
        right = cv2.addWeighted(fill, 0.25, right, 0.75, 0)
        xy = json.loads((cdir / "noframe" / "xycut" / f"{name}.json").read_text())
        for q in xy["regions"]:
            x0, y0, x1, y1 = P(q["bbox"])
            cv2.rectangle(right, (x0, y0), (x1, y1), (40, 40, 40), 1)
            cv2.putText(right, str(q.get("order", "")), (x0 + 3, y0 + 15), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
        sheet = np.concatenate([left, np.full((height, 12, 3), 255, np.uint8), right], 1)
        out = run / "examples" / f"{name}.jpg"
        for q in (80, 70, 60, 50):
            cv2.imwrite(str(out), sheet, [cv2.IMWRITE_JPEG_QUALITY, q])
            if out.stat().st_size <= 300_000:
                break
        credits.append(f"| `{name}.jpg` | p. {r['source_page']} of \"{r['title']}\" | {r['source_url']} | {r['licence']} ({r['licence_url']}) | {r['attribution']} |")
        print(name, out.stat().st_size, "bytes")
    credits += ["", "Overlays drawn by E-B0-04 (`experiments/E-B0-04/summarize.py`) on the probe page images; the page content belongs to its authors, under the licence given."]
    (ex / "README.md").write_text("\n".join(credits) + "\n")


if __name__ == "__main__":
    main()
