#!/usr/bin/env python3
"""E-B3-04, DIVA-HisDB text lines: turn E-B7-04's kraken line predictions into PAGE XML and score them with
the shared line scorer (experiments/shared/arabic_lines/score.py), so that the DIVA lines get exactly the
same pixel and object metrics as the Arabic pages of E-B3-07.

    python3 diva_lines.py prepare --index <index.json> --data-prefix <dir> --runs-dir <work/runs> --out <dir>
    -> <out>/gt/<key>.xml          GT line XML of the test pages (Page imageWidth/Height set from the index)
       <out>/<MS>/splits.json      {"test": [keys of that manuscript]}
       <out>/pred/<run>/<variant>/<key>.xml   variant = region (pred lines whose baseline midpoint lies in
                                   a GT TextRegion, E-B7-04's `region_filtered` rule) or all
       <out>/prepare.json          counts

Then run.sh calls score.py once per (run, variant).
"""
import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from shapely.geometry import LineString, Polygon
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "shared" / "arabic_lines"))
import alines as A  # noqa: E402


def gt_regions(path):
    root = ET.parse(path).getroot()
    regs = []
    for el in root.iter():
        if A.local(el.tag) == "TextRegion":
            for ch in el:
                if A.local(ch.tag) == "Coords":
                    pts = A.parse_points(ch.get("points"))
                    if len(pts) >= 3:
                        regs.append(pts)
    return regs


def set_dims(src, dst, width, height):
    tree = ET.parse(src)
    root = tree.getroot()
    ns = root.tag.split("}")[0].strip("{")
    ET.register_namespace("", ns)
    page = next(e for e in root.iter() if A.local(e.tag) == "Page")
    old = (page.get("imageWidth"), page.get("imageHeight"))
    page.set("imageWidth", str(width))
    page.set("imageHeight", str(height))
    tree.write(dst, encoding="utf-8", xml_declaration=True)
    return old


def cmd_prepare(a):
    idx = json.loads(Path(a.index).read_text())
    pages = [p for p in idx["pages"] if p["split"] == a.split]
    out = Path(a.out)
    (out / "gt").mkdir(parents=True, exist_ok=True)
    info = {"pages": len(pages), "gt_dims_changed": [], "runs": {}}
    by_ms = {}
    regions = {}
    for p in pages:
        src = Path(p["line_xml"].replace(a.old_prefix, a.data_prefix.rstrip("/") + "/"))
        old = set_dims(src, out / "gt" / f"{p['key']}.xml", p["width"], p["height"])
        if old != (str(p["width"]), str(p["height"])):
            info["gt_dims_changed"].append({"page": p["key"], "xml": old, "index": [p["width"], p["height"]]})
        by_ms.setdefault(p["manuscript"], []).append(p["key"])
        regs = gt_regions(src)
        regions[p["key"]] = unary_union([Polygon(r).buffer(0) for r in regs]) if regs else None
    for ms, keys in by_ms.items():
        (out / ms).mkdir(exist_ok=True)
        (out / ms / "splits.json").write_text(json.dumps({"test": sorted(keys)}, indent=1))
    runs_dir = Path(a.runs_dir)
    for d in sorted(runs_dir.iterdir()):
        if not d.is_dir() or d.name.endswith("-smoke") or not (d / "pred_json" / a.split).is_dir():
            continue
        st = {"pages": 0, "pred_lines": 0, "kept_region": 0, "no_boundary": 0, "missing": []}
        for p in pages:
            if f"-{p['manuscript'].lower()}-" not in d.name:
                continue
            js = d / "pred_json" / a.split / f"{p['key']}.json"
            if not js.is_file():
                st["missing"].append(p["key"])
                continue
            dd = json.loads(js.read_text())
            lines = []
            for ln in dd.get("lines") or []:
                bl = [(float(q[0]), float(q[1])) for q in (ln.get("baseline") or [])]
                bd = [(float(q[0]), float(q[1])) for q in (ln.get("boundary") or [])]
                if len(bl) >= 2:
                    lines.append({"polygon": bd, "baseline": bl})
            spacing = A.page_line_spacing([l["baseline"] for l in lines], p["height"])
            for l in lines:
                if len(l["polygon"]) < 3:   # same fallback as score.py pred_lines, marked as derived
                    l["polygon"] = A.polygon_from_baseline(l["baseline"], spacing)
                    l["derived"] = {"polygon": A.RULES["polygon_from_baseline"]}
                    st["no_boundary"] += 1
            area = regions[p["key"]]
            kept = [l for l in lines if area is None
                    or area.contains(LineString(l["baseline"]).interpolate(0.5, normalized=True))]
            for variant, ls in (("all", lines), ("region", kept)):
                A.write_page(out / "pred" / d.name / variant / f"{p['key']}.xml", f"{p['key']}.jpg",
                             p["width"], p["height"], ls, creator="E-B3-04 diva_lines.py from kraken JSON")
            st["pages"] += 1
            st["pred_lines"] += len(lines)
            st["kept_region"] += len(kept)
        info["runs"][d.name] = st
    (out / "prepare.json").write_text(json.dumps(info, indent=1))
    print(json.dumps({k: v for k, v in info.items() if k != "runs"}))
    print(f"{len(info['runs'])} runs prepared")


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("prepare")
    p.add_argument("--index", required=True)
    p.add_argument("--old-prefix", default="/home/ihebri/data/layout-kb/")
    p.add_argument("--data-prefix", required=True)
    p.add_argument("--runs-dir", required=True)
    p.add_argument("--split", default="test")
    p.add_argument("--out", required=True)
    a = ap.parse_args()
    cmd_prepare(a)


if __name__ == "__main__":
    main()
