"""Tesseract's layout stage on a folder of pages, through tesserocr (libtesseract 5.5.4 bundled in the wheel).

    python tess_layout.py PAGES_DIR OUT_DIR --psm 3 [--tessdata DIR] [--lang eng] [--jobs 8] [--pages-only a,b]

Per page, two passes on one TessBaseAPI:
  1. AnalyseLayout(): the layout stage alone (page segmentation: blocks with their PolyBlockType, text
     lines). Timed as `seconds`. Paragraphs are not found here: Tesseract finds them after recognition.
  2. Recognize() and GetTSVText(): the usual `tesseract IMG out tsv` output. Blocks, paragraphs and lines
     are counted from it; paragraph boxes are kept. Timed as `recognise_seconds`. The TSV is saved.
Writes OUT_DIR/tesseract-psm<N>/<page>.json (+ .tsv). Regions are the layout-stage blocks; `kind` is the
PolyBlockType name. finish.py later applies the shared small-region filter and writes PAGE XML.
"""
from __future__ import annotations

import argparse
import json
import os
import time
import traceback
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("OMP_THREAD_LIMIT", "1")

# tesserocr.PT values (publictypes.h PolyBlockType)
PT_NAMES = ["unknown", "flowing_text", "heading_text", "pullout_text", "equation", "inline_equation", "table",
            "vertical_text", "caption_text", "flowing_image", "heading_image", "pullout_image", "horz_line",
            "vert_line", "noise"]
TEXT_TYPES = set(range(1, 9))


def box_poly(b):
    x0, y0, x1, y1 = (int(v) for v in b)
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


def run_page(task):
    path, out, psm, tessdata, lang = task
    from PIL import Image
    from tesserocr import PSM, RIL, PyTessBaseAPI, iterate_level
    name = Path(path).stem
    js = out / f"{name}.json"
    if js.exists():
        return {"page": name, "status": "cached"}
    try:
        img = Image.open(path).convert("RGB")
        W, H = img.size
        with PyTessBaseAPI(path=str(tessdata), lang=lang, psm={1: PSM.AUTO_OSD, 3: PSM.AUTO}[psm]) as api:
            api.SetImage(img)
            t = time.time()
            it = api.AnalyseLayout()
            layout_s = time.time() - t
            regions, lines, bi = [], [], -1
            if it is not None:
                for r in iterate_level(it, RIL.TEXTLINE):
                    bt = int(r.BlockType())
                    if r.IsAtBeginningOf(RIL.BLOCK) or bi < 0:
                        bb = r.BoundingBox(RIL.BLOCK)
                        if bb is None:
                            continue
                        poly = r.BlockPolygon()
                        poly = [[int(round(x)), int(round(y))] for x, y in poly] if poly and len(poly) >= 3 else box_poly(bb)
                        regions.append({"kind": PT_NAMES[bt] if bt < len(PT_NAMES) else str(bt),
                                        "bbox": [int(v) for v in bb], "polygon": poly, "text": bt in TEXT_TYPES})
                        bi += 1
                    if bt in TEXT_TYPES:
                        lb = r.BoundingBox(RIL.TEXTLINE)
                        if lb is not None:
                            lines.append({"polygon": box_poly(lb), "bbox": [int(v) for v in lb], "region": bi})
            t = time.time()
            api.Recognize()
            rec_s = time.time() - t
            tsv = api.GetTSVText(0)
        (out / f"{name}.tsv").write_text(tsv)
        lvl = {2: 0, 3: 0, 4: 0, 5: 0}
        paras = []
        for row in tsv.splitlines():
            f = row.split("\t")
            if len(f) < 10 or not f[0].isdigit():
                continue
            k = int(f[0])
            if k in lvl:
                lvl[k] += 1
            if k == 3:
                x, y, w, h = map(int, f[6:10])
                paras.append({"bbox": [x, y, x + w, y + h]})
        doc = {"page": name, "method": out.name, "width": W, "height": H, "seconds": round(layout_s, 3),
               "params": {"engine": "tesseract", "psm": psm, "lang": lang, "api": "tesserocr AnalyseLayout + TSV"},
               "regions": regions, "lines": lines,
               "extra": {"recognise_seconds": round(rec_s, 3), "tsv_blocks": lvl[2], "tsv_paragraphs": lvl[3],
                         "tsv_lines": lvl[4], "tsv_words": lvl[5], "paragraphs": paras,
                         "layout_text_blocks": sum(r["text"] for r in regions)}}
        js.write_text(json.dumps(doc, separators=(",", ":")))
        return {"page": name, "status": "ok", "regions": len(regions), "lines": len(lines), "seconds": layout_s,
                "rec": rec_s}
    except Exception as e:  # noqa: BLE001 - recorded, the run goes on
        (out / f"{name}.error.txt").write_text(traceback.format_exc())
        return {"page": name, "status": f"error: {type(e).__name__}: {e}"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pages")
    ap.add_argument("out")
    ap.add_argument("--psm", type=int, choices=[1, 3], required=True)
    ap.add_argument("--tessdata", required=True)
    ap.add_argument("--lang", default="eng")
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--pages-only", default="")
    a = ap.parse_args()
    out = Path(a.out) / f"tesseract-psm{a.psm}"
    out.mkdir(parents=True, exist_ok=True)
    files = sorted(Path(a.pages).glob("*.jpg"))
    if a.pages_only:
        files = [f for f in files if any(f.stem.startswith(q) for q in a.pages_only.split(","))]
    t0 = time.time()
    with Pool(a.jobs, maxtasksperchild=4) as pool:
        for r in pool.imap_unordered(run_page, [(f, out, a.psm, a.tessdata, a.lang) for f in files]):
            print(f"{out.name:16s} {r['page']:40s} {r['status'][:70]:8s} regions {r.get('regions', '-'):>4} "
                  f"lines {r.get('lines', '-'):>5} layout {r.get('seconds', 0):6.2f} s recog {r.get('rec', 0):6.1f} s",
                  flush=True)
    print(f"done {out.name}: {len(files)} pages in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
