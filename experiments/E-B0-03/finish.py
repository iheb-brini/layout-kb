"""Shared post-processing for every engine's output, so counts compare with E-B0-01's.

    python finish.py WORK_DIR PAGES_DIR [--methods a,b]

For each WORK_DIR/<method>/<page>.json written by an engine runner:
- computes the page's scale h with E-B0-01's code (Sauvola binarisation, sqrt(area)-weighted median component
  height; `raw` setting, the original image as the engines saw it);
- drops regions whose longer side is under 0.5 h (E-B0-01's MIN_REGION_SIDE_H) and re-points lines, keeping the
  number dropped; lines themselves are not filtered (E-B0-01 does not filter Docstrum's lines either);
- writes PAGE XML 2019 next to the JSON: Tesseract's block types map to PAGE region types, all other engines'
  regions are TextRegions as in E-B0-01; lines become TextLines inside their region, or inside one TextRegion
  per line when the engine has no blocks (OCRopus/kraken).
Then writes WORK_DIR/summary.csv (one row per page and method). Idempotent: the raw region list is kept in the
JSON under `regions_unfiltered` the first time.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "E-B0-01"))
import common as C  # noqa: E402  (E-B0-01)
from run_all import MIN_REGION_SIDE_H  # noqa: E402

PAGE_TYPE = {"flowing_text": ("TextRegion", "paragraph"), "heading_text": ("TextRegion", "heading"),
             "pullout_text": ("TextRegion", "floating"), "caption_text": ("TextRegion", "caption"),
             "vertical_text": ("TextRegion", "other"), "equation": ("MathsRegion", None),
             "inline_equation": ("MathsRegion", None), "table": ("TableRegion", None),
             "flowing_image": ("ImageRegion", None), "heading_image": ("ImageRegion", None),
             "pullout_image": ("ImageRegion", None), "horz_line": ("SeparatorRegion", None),
             "vert_line": ("SeparatorRegion", None), "noise": ("NoiseRegion", None), "unknown": ("UnknownRegion", None)}


def pts(poly):
    return " ".join(f"{x},{y}" for x, y in poly)


def page_xml(doc, image_name):
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<PcGts xmlns="http://schema.primaresearch.org/PAGE/gts/pagecontent/2019-07-15">',
           f'  <Metadata><Creator>layout-kb E-B0-03 {escape(doc["method"])}</Creator>'
           '<Created>1970-01-01T00:00:00</Created><LastChange>1970-01-01T00:00:00</LastChange></Metadata>',
           f'  <Page imageFilename="{escape(image_name)}" imageWidth="{doc["width"]}" imageHeight="{doc["height"]}">']
    lines = doc["lines"]
    for i, r in enumerate(doc["regions"]):
        el, sub = PAGE_TYPE.get(r.get("kind"), ("TextRegion", None))
        mine = [ln for ln in lines if ln.get("region") == i]
        if mine and el != "TextRegion":       # e.g. a Tesseract table block with text lines: TextLines need a TextRegion
            el, sub = "TextRegion", "other"
        attr = f' type="{sub}"' if el == "TextRegion" and sub else ""
        if "kind" in r and r["kind"] != "block":
            attr += f' custom="engineType {{{escape(r["kind"])};}}"'
        out.append(f'    <{el} id="r{i}"{attr}><Coords points="{pts(r["polygon"])}"/>')
        for j, ln in enumerate(mine):
            out.append(f'      <TextLine id="r{i}l{j}"><Coords points="{pts(ln["polygon"])}"/></TextLine>')
        out.append(f'    </{el}>')
    if not doc["regions"]:
        for j, ln in enumerate(lines):
            out.append(f'    <TextRegion id="l{j}"><Coords points="{pts(ln["polygon"])}"/>'
                       f'<TextLine id="l{j}l0"><Coords points="{pts(ln["polygon"])}"/></TextLine></TextRegion>')
    out += ['  </Page>', '</PcGts>']
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("work")
    ap.add_argument("pages")
    ap.add_argument("--methods", default="")
    a = ap.parse_args()
    work, pages = Path(a.work), Path(a.pages)
    methods = a.methods.split(",") if a.methods else sorted(
        d.name for d in work.iterdir() if d.is_dir() and d.name not in ("overlays",) and any(d.glob("*.json")))
    hcache = {}
    rows = []
    for m in methods:
        for js in sorted((work / m).glob("*.json")):
            doc = json.loads(js.read_text())
            name = doc["page"]
            if name not in hcache:
                hcache[name] = C.load_page(pages / f"{name}.jpg").h
            h = hcache[name]
            regs = doc.setdefault("regions_unfiltered", doc["regions"])
            kept, old2new = [], {}
            for i, r in enumerate(regs):
                x0, y0, x1, y1 = r["bbox"]
                if max(x1 - x0, y1 - y0) >= MIN_REGION_SIDE_H * h:
                    old2new[i] = len(kept)
                    kept.append(r)
            if "lines_unfiltered" not in doc:
                doc["lines_unfiltered"] = doc["lines"]
            lines = [{**ln, "region": old2new.get(ln.get("region")) if ln.get("region") is not None else None}
                     for ln in doc["lines_unfiltered"]]
            doc.update(regions=kept, lines=lines, h=round(h, 2), dropped_small_regions=len(regs) - len(kept),
                       min_region_side_h=MIN_REGION_SIDE_H)
            js.write_text(json.dumps(doc, separators=(",", ":")))
            js.with_suffix(".xml").write_text(page_xml(doc, f"{name}.jpg"))
            ex = doc.get("extra", {})
            text_regions = sum(1 for r in kept if r.get("text", True))
            rows.append({"page": name, "method": m, "status": ex.get("status", "ok"), "regions": len(kept),
                         "text_regions": text_regions, "lines": len(lines), "dropped_small": len(regs) - len(kept),
                         "seconds": doc["seconds"], "binarise_seconds": ex.get("binarise_seconds", ""),
                         "recognise_seconds": ex.get("recognise_seconds", ""),
                         "tsv_paragraphs": ex.get("tsv_paragraphs", ""), "tsv_lines": ex.get("tsv_lines", ""),
                         "h": round(h, 2)})
        errs = sorted((work / m).glob("*.error.txt"))
        for e in errs:
            rows.append({"page": e.name[:-len(".error.txt")], "method": m, "status": "error",
                         "regions": 0, "text_regions": 0, "lines": 0, "dropped_small": 0, "seconds": "",
                         "binarise_seconds": "", "recognise_seconds": "", "tsv_paragraphs": "", "tsv_lines": "",
                         "h": ""})
    with (work / "summary.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"finished {len(rows)} page x method outputs for {methods}")


if __name__ == "__main__":
    main()
