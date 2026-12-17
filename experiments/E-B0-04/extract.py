"""Extract the vector text layer and structure of each probe PDF with PyMuPDF and pdfplumber.

    python extract.py PROBE_DIR OUT_DIR

For every probe page with a PDF (probe/manifest.csv column `pdf`), writes OUT_DIR/<page>.json with
boxes in PROBE IMAGE PIXELS (x0, y0, x1, y1, top-left origin):

  scale           image px per PDF point, from the image width / page width (expected 200/72)
  mupdf.words     page.get_text("words"): [x0, y0, x1, y1, text, block, line, word] in content order
  mupdf.lines     from page.get_text("dict"): text lines, with their block number
  mupdf.blocks    text blocks (type 0) in PyMuPDF's order (content stream order, sort=False), with
                  line and word counts; image blocks (type 1) separately
  mupdf.tables    page.find_tables() (default strategy "lines"): bbox, rows, columns
  mupdf.trace     page.get_texttrace(): characters by render type (0 fill, 1 stroke, 3 invisible ...)
                  and characters with opacity 0, U+FFFD or no unicode
  mupdf.drawings  number of vector drawing paths (page.get_drawings())
  plumber.words   pdfplumber extract_words(): [x0, top, x1, bottom, text]
  plumber.lines   pdfplumber extract_text_lines(): [x0, top, x1, bottom]
  plumber.tables  pdfplumber find_tables() (default settings, "lines" strategy): bbox, rows, columns
  plumber.objects counts of chars, rects, lines, curves, images
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

import pdfplumber
import pymupdf


def sc(b, s):
    return [round(float(v) * s, 2) for v in b]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("probe")
    ap.add_argument("out")
    a = ap.parse_args()
    probe, out = Path(a.probe), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows = [r for r in csv.DictReader((probe / "manifest.csv").open()) if r["pdf"]]
    for r in rows:
        name = Path(r["file"]).stem
        W, H = int(r["width"]), int(r["height"])
        doc = pymupdf.open(probe / r["pdf"])
        pg = doc[0]
        rect = pg.rect
        s = W / rect.width
        info = {"page": name, "image_w": W, "image_h": H, "pdf_w_pt": rect.width, "pdf_h_pt": rect.height,
                "rotation": pg.rotation, "mediabox": list(pg.mediabox), "cropbox": list(pg.cropbox),
                "scale": s, "scale_y": H / rect.height, "scale_expected": 200 / 72}
        # ---- PyMuPDF
        words = [sc(w[:4], s) + [w[4], w[5], w[6], w[7]] for w in pg.get_text("words", sort=False)]
        d = pg.get_text("dict", sort=False)
        blocks, iblocks, lines = [], [], []
        for b in d["blocks"]:
            if b["type"] == 0:
                nw = sum(len("".join(sp["text"] for sp in ln["spans"]).split()) for ln in b["lines"])
                blocks.append({"bbox": sc(b["bbox"], s), "number": b["number"], "lines": len(b["lines"]), "words": nw})
                for ln in b["lines"]:
                    t = "".join(sp["text"] for sp in ln["spans"])
                    if t.strip():
                        lines.append({"bbox": sc(ln["bbox"], s), "block": b["number"], "dir": ln["dir"],
                                      "size": max(sp["size"] for sp in ln["spans"]) * s})
            else:
                iblocks.append({"bbox": sc(b["bbox"], s), "number": b["number"]})
        tabs = []
        try:
            for t in pg.find_tables().tables:
                tabs.append({"bbox": sc(t.bbox, s), "rows": t.row_count, "cols": t.col_count})
        except Exception as e:  # noqa: BLE001
            tabs = [{"error": f"{type(e).__name__}: {e}"}]
        kinds, opa0, bad, nouni = Counter(), 0, 0, 0
        for sp in pg.get_texttrace():
            n = len(sp["chars"])
            kinds[str(sp["type"])] += n
            if sp.get("opacity", 1) == 0:
                opa0 += n
            for c in sp["chars"]:
                if c[0] == 0xFFFD:
                    bad += 1
                elif c[0] < 0:
                    nouni += 1
        info["mupdf"] = {"version": pymupdf.__version__, "words": words, "lines": lines, "blocks": blocks,
                         "image_blocks": iblocks, "tables": tabs,
                         "trace": {"chars_by_type": dict(kinds), "opacity0": opa0, "fffd": bad, "no_unicode": nouni},
                         "drawings": len(pg.get_drawings())}
        # ---- pdfplumber
        with pdfplumber.open(probe / r["pdf"]) as pdf:
            p = pdf.pages[0]
            ps = W / float(p.width)
            pw = [sc([w["x0"], w["top"], w["x1"], w["bottom"]], ps) + [w["text"]] for w in p.extract_words()]
            pl = [sc([ln["x0"], ln["top"], ln["x1"], ln["bottom"]], ps) for ln in p.extract_text_lines()]
            pt = [{"bbox": sc(t.bbox, ps), "rows": len(t.rows), "cols": max((len(rw.cells) for rw in t.rows), default=0)}
                  for t in p.find_tables()]
            info["plumber"] = {"version": pdfplumber.__version__, "scale": ps, "words": pw, "lines": pl, "tables": pt,
                               "objects": {k: len(getattr(p, k)) for k in ("chars", "rects", "lines", "curves", "images")}}
        (out / f"{name}.json").write_text(json.dumps(info, separators=(",", ":")))
        m = info["mupdf"]
        print(f"{name:34s} scale {s:.4f} words {len(words):5d}/{len(pw):5d} lines {len(lines):4d}/{len(pl):4d} "
              f"blocks {len(blocks):3d} img {len(iblocks)} tables {len(tabs)}/{len(pt)} "
              f"chars {dict(m['trace']['chars_by_type'])}", flush=True)


if __name__ == "__main__":
    main()
