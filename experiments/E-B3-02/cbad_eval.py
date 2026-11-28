#!/usr/bin/env python3
"""Helpers for E-B3-02 (kraken default baseline segmenter on cBAD 2017).

Subcommands
  prepare   build a work folder for one track: image symlinks, GT baselines as
            txt (format of the Transkribus evaluator), namespace-fixed GT XML
            copies for the optional region-filtered (-r) evaluation, manifest.tsv
  convert   kraken output (native JSON or PAGE XML) -> evaluator txt, plus
            truth.lst / reco.lst (and truth_xml.lst for -r)
  parse     evaluator stdout -> JSON (P, R, F, page and line counts)
  overlay   draw GT (blue) and prediction (red) baselines on a downscaled copy
  metrics   assemble metrics.json from the parsed evaluations

Uses only the standard library plus Pillow (a kraken dependency) for overlay.
Evaluator txt format, from the tool's own help text (Metric_BL_run.java, help()):
one baseline per line, "x1,y1;x2,y2;...;xn,yn".
"""
import argparse
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

IMG_EXT = {".jpg", ".jpeg", ".png", ".tif", ".tiff"}
TRACK_DIRS = {
    "simple": "Test-Baseline Competition - Simple Documents",
    "complex": "Test-Baseline Competition - Complex Documents",
}


def die(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def local(tag):
    return tag.rsplit("}", 1)[-1]


def parse_points(s):
    pts = []
    for tok in s.replace(";", " ").split():
        if "," not in tok:
            continue
        x, y = tok.split(",")[:2]
        pts.append((int(round(float(x))), int(round(float(y)))))
    return pts


def page_baselines(xml_path):
    """All Baseline polylines inside TextLine elements, namespace-agnostic."""
    root = ET.parse(xml_path).getroot()
    out = []
    for el in root.iter():
        if local(el.tag) != "TextLine":
            continue
        for ch in el:
            if local(ch.tag) == "Baseline" and ch.get("points"):
                pts = parse_points(ch.get("points"))
                if pts:
                    out.append(pts)
    return out


def json_baselines(json_path):
    d = json.loads(Path(json_path).read_text(encoding="utf-8"))
    out = []
    for ln in d.get("lines") or []:
        bl = ln.get("baseline")
        if bl:
            out.append([(int(round(p[0])), int(round(p[1]))) for p in bl])
    return out


def write_txt(path, lines):
    with open(path, "w", encoding="utf-8") as fp:
        for pts in lines:
            fp.write(";".join(f"{x},{y}" for x, y in pts) + "\n")


def cmd_prepare(a):
    raw = Path(a.raw)
    tdir = raw / TRACK_DIRS[a.track]
    if not tdir.is_dir():
        # the zip may extract into a top-level folder; look one level down
        cand = list(raw.glob(f"*/{TRACK_DIRS[a.track]}"))
        if len(cand) != 1:
            die(f"track folder '{TRACK_DIRS[a.track]}' not found under {raw}")
        tdir = cand[0]
    work = Path(a.work)
    for sub in ("img", "gt_txt", "gt_xml"):
        (work / sub).mkdir(parents=True, exist_ok=True)
    rows = []
    for coll in sorted(p for p in tdir.iterdir() if p.is_dir()):
        for img in sorted(coll.iterdir()):
            if img.suffix.lower() not in IMG_EXT:
                continue
            gt = coll / "page" / (img.stem + ".xml")
            if not gt.is_file():
                die(f"no ground truth for {img}")
            rows.append((f"{coll.name}__{img.stem}", img, gt))
    if not rows:
        die(f"no images found in {tdir}")
    if a.limit and a.limit > 0:
        rows = rows[: a.limit]
    with open(work / "manifest.tsv", "w", encoding="utf-8") as man:
        man.write("key\timage\tgt_xml\tgt_lines\n")
        for key, img, gt in rows:
            link = work / "img" / (key + img.suffix)
            if link.is_symlink() or link.exists():
                link.unlink()
            link.symlink_to(img.resolve())
            bls = page_baselines(gt)
            write_txt(work / "gt_txt" / f"{key}.txt", bls)
            # The v4 GT files declare the PAGE namespace with https:// (seen in
            # the archive); the evaluator's PRImA reader knows the http:// form.
            # This copy is used only by the optional -r evaluation.
            txt = gt.read_text(encoding="utf-8")
            txt = txt.replace("https://schema.primaresearch.org/", "http://schema.primaresearch.org/")
            txt = txt.replace("https://www.w3.org/2001/XMLSchema-instance", "http://www.w3.org/2001/XMLSchema-instance")
            (work / "gt_xml" / f"{key}.xml").write_text(txt, encoding="utf-8")
            man.write(f"{key}\t{img}\t{gt}\t{len(bls)}\n")
    print(f"prepared {len(rows)} pages for track {a.track} in {work}")


def read_manifest(work):
    rows = []
    with open(Path(work) / "manifest.tsv", encoding="utf-8") as fp:
        next(fp)
        for line in fp:
            key, img, gt, n = line.rstrip("\n").split("\t")
            rows.append({"key": key, "image": img, "gt": gt, "gt_lines": int(n)})
    return rows


def cmd_convert(a):
    work = Path(a.work)
    pred = Path(a.pred)
    reco = work / "reco_txt"
    reco.mkdir(exist_ok=True)
    rows = read_manifest(work)
    missing, bad, nlines = [], [], 0
    with open(work / "truth.lst", "w") as t, open(work / "reco.lst", "w") as r, \
            open(work / "truth_xml.lst", "w") as tx:
        for row in rows:
            k = row["key"]
            lines = []
            pj, px = pred / f"{k}.json", pred / f"{k}.xml"
            try:
                if pj.is_file():
                    lines = json_baselines(pj)
                elif px.is_file():
                    lines = page_baselines(px)
                else:
                    missing.append(k)
            except Exception as e:  # unreadable prediction counts as empty
                bad.append(f"{k}: {e}")
            nlines += len(lines)
            out = reco / f"{k}.txt"
            write_txt(out, lines)
            t.write(str((work / "gt_txt" / f"{k}.txt").resolve()) + "\n")
            tx.write(str((work / "gt_xml" / f"{k}.xml").resolve()) + "\n")
            r.write(str(out.resolve()) + "\n")
    summary = {"pages": len(rows), "missing_predictions": len(missing),
               "unreadable_predictions": len(bad), "hypothesis_lines": nlines,
               "missing_keys": missing[:50], "unreadable": bad[:50]}
    (work / "convert_summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps({k: v for k, v in summary.items() if not isinstance(v, list)}))


def cmd_parse(a):
    txt = Path(a.eval_out).read_text(encoding="utf-8", errors="replace")

    def num(pattern, cast=float):
        m = re.search(pattern, txt)
        return cast(m.group(1)) if m else None

    res = {
        "P": num(r"Avg \(over pages\) P value:\s*([0-9.]+)"),
        "R": num(r"Avg \(over pages\) R value:\s*([0-9.]+)"),
        "F": num(r"Resulting F_1 value:\s*([0-9.]+)"),
        "pages_total": num(r"Number of pages:\s*(\d+)", int),
        "pages_loaded": num(r"(\d+) out of \d+ GT-HYPO pairs loaded", int),
        "gt_lines": num(r"Number of groundtruth lines:\s*(\d+)", int),
        "hypo_lines": num(r"Number of hypothesis lines:\s*(\d+)", int),
        "load_errors": len(re.findall(r"Error loading:", txt)),
    }
    Path(a.out).write_text(json.dumps(res, indent=2))
    print(json.dumps(res))
    if res["F"] is None:
        die(f"could not find the final F value in {a.eval_out}")


def cmd_overlay(a):
    from PIL import Image, ImageDraw
    im = Image.open(a.image).convert("RGB")
    dr = ImageDraw.Draw(im)
    w = max(2, im.width // 400)
    for src, col in ((a.gt, (0, 90, 255)), (a.pred, (230, 0, 0))):
        if not src:
            continue
        if src.endswith(".json"):
            lines = json_baselines(src)
        elif src.endswith(".xml"):
            lines = page_baselines(src)
        else:
            lines = [parse_points(l) for l in Path(src).read_text().splitlines() if l.strip()]
        for pts in lines:
            if len(pts) > 1:
                dr.line(pts, fill=col, width=w)
    im.thumbnail((a.max_side, a.max_side))
    im.save(a.out, quality=80)


def cmd_metrics(a):
    out = {"experiment": "E-B3-02",
           "unit": "fraction",
           "metric_slugs_provisional": True,
           "metric_note": ("metric/cbad-baseline-{p,r,f} are provisional slugs; cards/metrics/ "
                           "had no card when this pack was written. Values are the Transkribus "
                           "BaseLineEvaluationScheme v0.1.3 'Avg (over pages) P/R' and "
                           "'Resulting F_1' (F from the page-averaged P and R)."),
           "results": {}}
    for item in a.eval:
        name, path = item.split("=", 1)
        if not os.path.isfile(path):
            out["results"][name] = {"status": "not run"}
            continue
        d = json.loads(Path(path).read_text())
        out["results"][name] = {
            "metric/cbad-baseline-p": d["P"],
            "metric/cbad-baseline-r": d["R"],
            "metric/cbad-baseline-f": d["F"],
            "pages_total": d["pages_total"], "pages_loaded": d["pages_loaded"],
            "load_errors": d["load_errors"], "gt_lines": d["gt_lines"],
            "hypo_lines": d["hypo_lines"],
        }
    for item in a.extra or []:
        k, v = item.split("=", 1)
        try:
            v = json.loads(v)
        except ValueError:
            pass
        out[k] = v
    Path(a.out).write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("prepare"); p.add_argument("--raw", required=True)
    p.add_argument("--track", choices=TRACK_DIRS, required=True)
    p.add_argument("--work", required=True); p.add_argument("--limit", type=int, default=0)
    p = sp.add_parser("convert"); p.add_argument("--work", required=True); p.add_argument("--pred", required=True)
    p = sp.add_parser("parse"); p.add_argument("--eval-out", required=True); p.add_argument("--out", required=True)
    p = sp.add_parser("overlay"); p.add_argument("--image", required=True); p.add_argument("--gt")
    p.add_argument("--pred"); p.add_argument("--out", required=True); p.add_argument("--max-side", type=int, default=1400)
    p = sp.add_parser("metrics"); p.add_argument("--eval", nargs="+", required=True)
    p.add_argument("--extra", nargs="*"); p.add_argument("--out", required=True)
    a = ap.parse_args()
    {"prepare": cmd_prepare, "convert": cmd_convert, "parse": cmd_parse,
     "overlay": cmd_overlay, "metrics": cmd_metrics}[a.cmd](a)


if __name__ == "__main__":
    main()
