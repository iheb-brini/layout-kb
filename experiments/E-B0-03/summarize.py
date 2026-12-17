"""Tables, metrics.json and example sheets for the run folder, with E-B0-01's classical methods alongside.

    python summarize.py WORK_DIR PROBE_DIR RUN_DIR E_B0_01_RUN_DIR

WORK_DIR holds summary.csv from finish.py and, for the example sheets, e-b0-01-raw/<method>/<page>.json (E-B0-01's
code re-run on the six example pages). E_B0_01_RUN_DIR is E-B0-01's run folder (per-page-raw.csv and
per-page-noframe.csv). There is no ground truth: counts, times and agreement between methods, no scores.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from statistics import median

import cv2
import numpy as np
from scipy.stats import spearmanr

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "E-B0-01"))
from draw import label, overlay  # noqa: E402  (E-B0-01)

ENGINES = ["tesseract-psm1", "tesseract-psm3", "ocropy-default", "ocropy-nocheck", "kraken-legacy",
           "gamera-xycut", "gamera-rlsa", "gamera-bbox", "gamera-kise"]
SWALLOW = 0.8   # a region whose box covers at least 80 % of the page "swallows" it
LINE_ONLY = {"ocropy-default", "ocropy-nocheck", "kraken-legacy"}
CLASSICAL = ["xycut", "rlsa", "docstrum", "voronoi", "whitespace"]
EXAMPLES = ["paper-02-astro-figure-table", "report-07-fed-tables", "form-05-gsa-sf1449",
            "print-06-gartenlaube", "handwriting-03-quran-folio", "drawing-07-lock-gates"]
SHEET = ["tesseract-psm3", "ocropy-nocheck", "gamera-xycut", "gamera-kise", "e-b0-01/xycut", "e-b0-01/voronoi"]
NO_LINES = {"gamera-xycut", "gamera-rlsa", "gamera-bbox", "gamera-kise"}
# (first, its count, second, its count); E-B0-01 methods are compared in their `raw` setting
PAIRS = [("gamera-xycut", "regions", "xycut", "regions"), ("gamera-rlsa", "regions", "rlsa", "regions"),
         ("gamera-kise", "regions", "voronoi", "regions"), ("tesseract-psm3", "regions", "voronoi", "regions"),
         ("tesseract-psm3", "text_regions", "voronoi", "regions"),
         ("tesseract-psm3", "text_regions", "whitespace", "regions"),
         ("tesseract-psm1", "regions", "tesseract-psm3", "regions"), ("tesseract-psm3", "lines", "docstrum", "lines"),
         ("ocropy-nocheck", "lines", "docstrum", "lines"), ("ocropy-nocheck", "lines", "tesseract-psm3", "lines"),
         ("ocropy-nocheck", "lines", "kraken-legacy", "lines"), ("gamera-rlsa", "regions", "ocropy-nocheck", "lines")]


def fnum(x, d=2):
    if x is None or x == "":
        return "-"
    if isinstance(x, float):
        return str(int(x)) if x.is_integer() else f"{x:.{d}f}".rstrip("0")
    return str(x)


def med(v):
    return median(v) if v else None


def refusal_kind(js: Path) -> str:
    d = json.loads(js.read_text())
    r = " ".join(d.get("extra", {}).get("refusal", []))
    if "connnected components" in r or "connected components" in r:
        return "too many components"
    if "minscale" in r:
        return "scale under 12"
    if "too many lines" in r:
        return "over 300 lines"
    if "Too many connected" in " ".join(d.get("extra", {}).get("warnings", [])):
        return "too many components"
    return r[:60] or "other"


def stats(rows, line_only=False):
    ok = [r for r in rows if r["status"] in ("ok", "refused")]
    ran = [r for r in rows if r["status"] == "ok"]
    reg = [int(r["regions"]) for r in ran]
    lines = [int(r["lines"]) for r in ran]
    sec = [float(r["seconds"]) for r in ok if r["seconds"] not in ("", None)]
    out = {"pages": len(rows), "pages_ok": len(ran), "refused": sorted(r["page"] for r in rows if r["status"] == "refused"),
           "failed": sorted(r["page"] for r in rows if r["status"] not in ("ok", "refused")),
           "regions_median": None if line_only else med(reg), "regions_min": None if line_only else min(reg, default=None),
           "regions_max": None if line_only else max(reg, default=None),
           "collapsed_pages": None if line_only else sorted(r["page"] for r in ran if int(r["regions"]) <= 1),
           "lines_median": med(lines), "lines_min": min(lines, default=None), "lines_max": max(lines, default=None),
           "zero_line_pages": sorted(r["page"] for r in ran if int(r["lines"]) == 0),
           "seconds_median": round(med(sec), 2) if sec else None, "seconds_max": round(max(sec), 2) if sec else None,
           "seconds_total": round(sum(sec), 1)}
    for k in ("binarise_seconds", "recognise_seconds"):
        v = [float(r[k]) for r in ok if r.get(k) not in ("", None)]
        if v:
            out[k + "_median"] = round(med(v), 2)
    if rows and "text_regions" in rows[0] and rows[0]["method"].startswith("tesseract"):
        tr = [int(r["text_regions"]) for r in ran]
        out["text_regions_median"] = med(tr)
        out["text_regions_min"], out["text_regions_max"] = min(tr), max(tr)
        out["text_collapsed_pages"] = sorted(r["page"] for r in ran if int(r["text_regions"]) <= 1)
        out["tsv_paragraphs_median"] = med([int(r["tsv_paragraphs"]) for r in ran])
        out["kinds"] = {}
    return out


def save_small_jpeg(img, path, max_bytes=300_000, width=2600):
    s = min(1.0, width / img.shape[1])
    img = cv2.resize(img, (int(img.shape[1] * s), int(img.shape[0] * s)), interpolation=cv2.INTER_AREA)
    for q in (82, 75, 68, 60, 52, 45, 38):
        ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, q])
        if len(buf) <= max_bytes:
            path.write_bytes(buf.tobytes())
            return q
    img = cv2.resize(img, (img.shape[1] * 3 // 4, img.shape[0] * 3 // 4), interpolation=cv2.INTER_AREA)
    return save_small_jpeg(img, path, max_bytes, width)


def main():
    work, probe, run, b01 = map(Path, sys.argv[1:5])
    manifest = {Path(r["file"]).stem: r for r in csv.DictReader((probe / "manifest.csv").open())}
    cats = sorted({r["category"] for r in manifest.values()})
    rows = list(csv.DictReader((work / "summary.csv").open()))
    by = {m: [r for r in rows if r["method"] == m] for m in ENGINES}
    cl = {s: list(csv.DictReader((b01 / f"per-page-{s}.csv").open())) for s in ("raw", "noframe")}
    metrics = {"engines": {}, "e_b0_01": {}, "agreement": {}}
    for m in ENGINES:
        metrics["engines"][m] = stats(by[m], m in LINE_ONLY)
    for m in ("tesseract-psm1", "tesseract-psm3"):
        kinds = {}
        for js in (work / m).glob("*.json"):
            for r in json.loads(js.read_text())["regions"]:
                kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
        metrics["engines"][m]["kinds"] = dict(sorted(kinds.items(), key=lambda kv: -kv[1]))
    # pages where one region's box covers most of the page (the region count can stay high when the engine
    # also returns smaller regions inside it, as Gamera's and Tesseract's do)
    for m in [e for e in ENGINES if e not in LINE_ONLY]:
        sw = {}
        for js in sorted((work / m).glob("*.json")):
            d = json.loads(js.read_text())
            area = d["width"] * d["height"]
            best = max(d["regions"], key=lambda r: (r["bbox"][2] - r["bbox"][0]) * (r["bbox"][3] - r["bbox"][1]),
                       default=None)
            if best is None:
                continue
            frac = (best["bbox"][2] - best["bbox"][0]) * (best["bbox"][3] - best["bbox"][1]) / area
            if frac >= SWALLOW:
                sw[d["page"]] = best.get("kind", "block")
        metrics["engines"][m]["swallowed_pages"] = sw
    for m in ("ocropy-default", "kraken-legacy"):
        why = {}
        for p in metrics["engines"][m]["refused"]:
            k = refusal_kind(work / m / f"{p}.json")
            why[k] = why.get(k, 0) + 1
        metrics["engines"][m]["refusal_reasons"] = why
    for s in ("raw", "noframe"):
        for m in CLASSICAL:
            metrics["e_b0_01"][f"{s}/{m}"] = stats([r for r in cl[s] if r["method"] == m], False)

    # per-page values for agreement
    def per_page(m, field):
        if m not in ENGINES and field == "text_regions":
            field = "regions"
        src = [r for r in rows if r["method"] == m and r["status"] == "ok"] if m in ENGINES else \
              [r for r in cl["raw"] if r["method"] == m and r["status"] == "ok"]
        return {r["page"]: int(r[field]) for r in src}

    md = ["# E-B0-03 tables", "",
          "Layout stage of open OCR engines on the 60 probe pages, next to E-B0-01's classical methods. **No ground "
          "truth**: counts, times and agreement, not scores. Regions whose longer side is under 0.5 h are dropped for "
          "every engine, as in E-B0-01 (h from E-B0-01's code on the same page). `collapsed` = pages with one region "
          "or none. OCRopus (ocropy, kraken) finds text lines only, so it has no region count. Seconds are wall-clock "
          "per page on the loaded DGX CPUs, 7 processes, one thread each: the segmentation call alone for Tesseract "
          "(AnalyseLayout), kraken and Gamera; the whole `ocropus-gpageseg` process for ocropy (interpreter start and "
          "line-image writing included). Binarisation is separate, except for Tesseract, which binarises inside "
          "AnalyseLayout.", "",
          "## Engines", "",
          "| Engine | Pages run | Refused / failed | Regions, median (min to max) | Collapsed | Lines, median (min to max) | Pages with 0 lines | s / page, median (max) | Binarise s, median |",
          "| --- | ---: | ---: | --- | ---: | --- | ---: | --- | ---: |"]
    for m in ENGINES:
        s = metrics["engines"][m]
        reg = "-" if m in LINE_ONLY else f"{fnum(s['regions_median'])} ({s['regions_min']} to {s['regions_max']})"
        col = "-" if m in LINE_ONLY else str(len(s["collapsed_pages"]))
        ln = "-" if m in NO_LINES else f"{fnum(s['lines_median'])} ({s['lines_min']} to {s['lines_max']})"
        zl = "-" if m in NO_LINES else str(len(s["zero_line_pages"]))
        md.append(f"| {m} | {s['pages_ok']} | {len(s['refused'])} / {len(s['failed'])} | {reg} | {col} | "
                  f"{ln} | {zl} | "
                  f"{fnum(s['seconds_median'])} ({fnum(s['seconds_max'])}) | {fnum(s.get('binarise_seconds_median'))} |")
    md += ["", f"Pages where one region's box covers at least {SWALLOW:.0%} of the page (whatever else is returned "
           "inside it), engines with regions:", ""]
    for m in [e for e in ENGINES if e not in LINE_ONLY]:
        sw = metrics["engines"][m]["swallowed_pages"]
        kinds = {}
        for k in sw.values():
            kinds[k] = kinds.get(k, 0) + 1
        md.append(f"- {m}: {len(sw)}" + (f" ({', '.join(f'{k} {v}' for k, v in kinds.items())})" if m.startswith("tesseract") and sw else "")
                  + (f": {', '.join(sorted(sw))}" if sw else ""))
    md += ["", "Tesseract extras (median per page): "
           + "; ".join(f"`{m}`: {fnum(metrics['engines'][m]['text_regions_median'])} text blocks of "
                       f"{fnum(metrics['engines'][m]['regions_median'])}, {fnum(metrics['engines'][m]['tsv_paragraphs_median'])} "
                       f"TSV paragraphs, recognition {fnum(metrics['engines'][m].get('recognise_seconds_median'))} s"
                       for m in ("tesseract-psm1", "tesseract-psm3")), ""]
    for m in ("tesseract-psm1", "tesseract-psm3"):
        s = metrics["engines"][m]
        md.append(f"- `{m}` text blocks only (block types 1 to 8, separators and images left out): median "
                  f"{fnum(s['text_regions_median'])} ({s['text_regions_min']} to {s['text_regions_max']}); "
                  f"{len(s['text_collapsed_pages'])} pages with at most one text block: {', '.join(s['text_collapsed_pages'])}")
    t1 = {r["page"]: (r["regions"], r["lines"]) for r in by["tesseract-psm1"] if r["status"] == "ok"}
    t3 = {r["page"]: (r["regions"], r["lines"]) for r in by["tesseract-psm3"] if r["status"] == "ok"}
    diff = sorted(p for p in t1 if p in t3 and t1[p] != t3[p])
    metrics["tesseract_psm1_vs_psm3_pages_differing"] = diff
    md.append(f"- PSM 1 and PSM 3 give different region or line counts on {len(diff)} pages: {', '.join(diff)}")
    for m in ("tesseract-psm1", "tesseract-psm3"):
        k = metrics["engines"][m]["kinds"]
        md.append(f"- `{m}` block types over all pages (after the size filter): " + ", ".join(f"{a} {b}" for a, b in k.items()))
    for m in ("ocropy-default", "kraken-legacy"):
        md.append(f"- `{m}` refusals: " + (", ".join(f"{a} {b}" for a, b in metrics['engines'][m]['refusal_reasons'].items()) or "none"))
    md += ["", "## E-B0-01 classical methods (from its run folder, same pages)", "",
           "| Method (setting) | Regions, median (min to max) | Collapsed | Lines, median | s / page, median (max) |",
           "| --- | --- | ---: | --- | --- |"]
    for s in ("raw", "noframe"):
        for m in CLASSICAL:
            x = metrics["e_b0_01"][f"{s}/{m}"]
            md.append(f"| {m} ({s}) | {fnum(x['regions_median'])} ({x['regions_min']} to {x['regions_max']}) | "
                      f"{len(x['collapsed_pages'])} | {fnum(x['lines_median']) if m == 'docstrum' else '-'} | "
                      f"{fnum(x['seconds_median'])} ({fnum(x['seconds_max'])}) |")
    md += ["", "E-B0-01 times exclude its loading and Sauvola binarisation (0.1 to 1 s per page).", "",
           "## Median regions per page by category", "", "| Method | " + " | ".join(cats) + " |",
           "| --- |" + " ---: |" * len(cats)]
    for m in [e for e in ENGINES if e not in LINE_ONLY] + CLASSICAL:
        pp = per_page(m, "regions")
        md.append(f"| {m if m in ENGINES else m + ' (E-B0-01 raw)'} | " + " | ".join(
            fnum(med([v for p, v in pp.items() if manifest[p]['category'] == c])) for c in cats) + " |")
    md += ["", "## Median text lines per page by category", "", "| Method | " + " | ".join(cats) + " |",
           "| --- |" + " ---: |" * len(cats)]
    for m in ["tesseract-psm1", "tesseract-psm3", "ocropy-nocheck", "kraken-legacy", "docstrum"]:
        pp = per_page(m, "lines")
        md.append(f"| {m if m in ENGINES else m + ' (E-B0-01 raw)'} | " + " | ".join(
            fnum(med([v for p, v in pp.items() if manifest[p]['category'] == c])) for c in cats) + " |")
    md += ["", "## Agreement between methods, page by page", "",
           "Spearman rank correlation of the per-page counts over the pages both ran (E-B0-01 `raw`), and the median "
           "ratio first / second. Collapse overlap: pages where both return one region.", "",
           "| First (count) | Second (count) | Pages | Spearman | Median ratio | Both collapsed / first / second |",
           "| --- | --- | ---: | ---: | ---: | --- |"]
    for a, f, b, fb in PAIRS:
        pa, pb = per_page(a, f), per_page(b, fb)
        common = sorted(set(pa) & set(pb))
        if len(common) < 5:
            continue
        va, vb = np.array([pa[p] for p in common]), np.array([pb[p] for p in common])
        rho = float(spearmanr(va, vb).statistic)
        ratio = float(np.median(va / np.maximum(vb, 1)))
        coll = "-"
        if f != "lines" and fb != "lines":
            ca, cb = {p for p in common if pa[p] <= 1}, {p for p in common if pb[p] <= 1}
            coll = f"{len(ca & cb)} / {len(ca)} / {len(cb)}"
        metrics["agreement"][f"{a} {f} vs {b} {fb}"] = {"pages": len(common), "spearman": round(rho, 3),
                                                      "median_ratio": round(ratio, 3), "collapse_overlap": coll}
        md.append(f"| {a} ({f}) | {b}{'' if b in ENGINES else ' (E-B0-01)'} ({fb}) | {len(common)} | {rho:.2f} | {ratio:.2f} | {coll} |")
    md += ["", "## Collapsed pages", ""]
    for m in [e for e in ENGINES if e not in LINE_ONLY]:
        cp = metrics["engines"][m]["collapsed_pages"]
        md.append(f"- {m} ({len(cp)}): {', '.join(cp) if cp else 'none'}")
    md += ["", "## Pages with no text line", ""]
    for m in ["tesseract-psm1", "tesseract-psm3", "ocropy-default", "ocropy-nocheck", "kraken-legacy"]:
        z = metrics["engines"][m]["zero_line_pages"]
        r = metrics["engines"][m]["refused"]
        md.append(f"- {m}: {len(z)} with no line{': ' + ', '.join(z) if z else ''}"
                  + (f"; refused {len(r)}: {', '.join(r)}" if r else ""))
    md.append("")
    (run / "table.md").write_text("\n".join(md))
    (run / "metrics.json").write_text(json.dumps(metrics, indent=1))

    # example sheets
    ex = run / "examples"
    ex.mkdir(exist_ok=True)
    credits = ["# Examples", "", "Side by side, left to right: " + ", ".join(f"`{m}`" for m in SHEET)
               + " (E-B0-01 code re-run on these pages, `raw` setting). Coloured areas: regions; thin dark-blue boxes: "
               "text lines. OCRopus has lines only. Page credits (from probe/manifest.csv):", ""]
    for p in EXAMPLES:
        img = cv2.imread(str(probe / "pages" / f"{p}.jpg"))
        tiles = []
        for m in SHEET:
            f = work / ("e-b0-01-raw/" + m.split("/")[1] if m.startswith("e-b0-01/") else m) / f"{p}.json"
            if not f.exists():
                continue
            doc = json.loads(f.read_text())
            what = f"{len(doc['lines'])} lines" if m in LINE_ONLY else f"{len(doc['regions'])} reg"
            if m.startswith("tesseract") or m.startswith("gamera") or m.endswith("docstrum"):
                what += f", {len(doc['lines'])} lines" if doc["lines"] else ""
            tiles.append(label(overlay(img, doc, 900), f"{m}: {what}"))
        if not tiles:
            continue
        q = save_small_jpeg(np.hstack(tiles), ex / f"{p}.jpg")
        r = manifest[p]
        credits.append(f"- `{p}.jpg` (JPEG quality {q}): {r['title']}, {r['attribution']}, {r['date']}. {r['licence']} "
                       f"({r['licence_url'] or 'no URL'}), {r['source_url']}")
    (ex / "README.md").write_text("\n".join(credits) + "\n")
    print((run / "table.md").read_text())


if __name__ == "__main__":
    main()
