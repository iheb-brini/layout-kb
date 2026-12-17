"""Tables and examples for the run folder.

    python summarize.py WORK_DIR PROBE_DIR RUN_DIR

WORK_DIR holds raw/ and noframe/ from run_all.py and draw.py. Writes to RUN_DIR: table.md,
metrics.json, per-page-<setting>.csv, and examples/ (side-by-side overlays of a few pages, with
the attribution the pages' licences ask for). There is no ground truth, so nothing here is a
score: only counts, times and what the methods returned.
"""
from __future__ import annotations

import csv
import json
import shutil
import sys
from collections import defaultdict
from pathlib import Path
from statistics import median

import cv2

METHODS = ["xycut", "rlsa", "docstrum", "voronoi", "whitespace"]
SETTINGS = ["raw", "noframe"]
EXAMPLES = ["paper-02-astro-figure-table", "report-07-fed-tables", "form-05-gsa-sf1449",
            "print-06-gartenlaube", "handwriting-03-quran-folio", "drawing-07-lock-gates"]


def main():
    work, probe, run = map(Path, sys.argv[1:4])
    manifest = {Path(r["file"]).stem: r for r in csv.DictReader((probe / "manifest.csv").open())}
    cats = sorted({r["category"] for r in manifest.values()})
    metrics, md = {}, ["# E-B0-01 tables", "",
                       "No ground truth: these are counts and times, not scores. `collapsed` = pages where the method "
                       "returned a single region. Times are wall-clock seconds per page on the loaded DGX CPUs "
                       "(one process per page, 8 at a time), excluding image loading and binarisation.", ""]
    for s in SETTINGS:
        rows = list(csv.DictReader((work / s / "summary.csv").open()))
        shutil.copy(work / s / "summary.csv", run / f"per-page-{s}.csv")
        md += [f"## Setting `{s}`", "",
               "| Method | Pages ok | Failed | Regions (median) | Min | Max | Collapsed | Lines (median) | s / page (median) | s / page (max) |",
               "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
        for m in METHODS:
            r = [x for x in rows if x["method"] == m]
            ok = [x for x in r if x["status"] == "ok"]
            reg = [int(x["regions"]) for x in ok]
            sec = [float(x["seconds"]) for x in ok]
            lines = [int(x["lines"]) for x in ok]
            fail = len(r) - len(ok)
            collapsed = sorted(x["page"] for x in ok if int(x["regions"]) <= 1)
            by_cat = {c: median([int(x["regions"]) for x in ok if manifest[x["page"]]["category"] == c] or [0]) for c in cats}
            metrics[f"{s}/{m}"] = {"pages_ok": len(ok), "pages_failed": fail,
                                   "failed": sorted(f'{x["page"]}: {x["status"]}' for x in r if x["status"] != "ok"),
                                   "regions_median": median(reg) if reg else None, "regions_min": min(reg, default=None),
                                   "regions_max": max(reg, default=None), "collapsed_pages": collapsed,
                                   "lines_median": median(lines) if lines else None,
                                   "seconds_median": round(median(sec), 2) if sec else None,
                                   "seconds_max": round(max(sec), 2) if sec else None,
                                   "seconds_total": round(sum(sec), 1),
                                   "regions_median_by_category": by_cat}
            md.append(f"| {m} | {len(ok)} | {fail} | {median(reg) if reg else '-'} | {min(reg, default='-')} | "
                      f"{max(reg, default='-')} | {len(collapsed)} | {median(lines) if m == 'docstrum' and lines else '-'} | "
                      f"{median(sec):.2f} | {max(sec):.1f} |" if sec else f"| {m} | 0 | {fail} | - | - | - | - | - | - | - |")
        md += ["", f"Median regions per page by category (`{s}`):", "",
               "| Method | " + " | ".join(cats) + " |", "| --- |" + " ---: |" * len(cats)]
        for m in METHODS:
            bc = metrics[f"{s}/{m}"]["regions_median_by_category"]
            md.append(f"| {m} | " + " | ".join(f"{bc[c]:g}" for c in cats) + " |")
        md += ["", f"Collapsed pages (`{s}`):", ""]
        for m in METHODS:
            cp = metrics[f"{s}/{m}"]["collapsed_pages"]
            md.append(f"- {m} ({len(cp)}): {', '.join(cp) if cp else 'none'}")
        md.append("")
    frames = {x["page"]: int(x["frames_removed"]) for x in csv.DictReader((work / "noframe" / "summary.csv").open())
              if x["method"] == "xycut"}
    framed = sorted(p for p, n in frames.items() if n)
    metrics["noframe_pages_with_frames"] = framed
    md += ["## Pages where the `noframe` filter removed something", "",
           ", ".join(f"{p} ({frames[p]})" for p in framed) or "none", ""]
    (run / "table.md").write_text("\n".join(md))
    (run / "metrics.json").write_text(json.dumps(metrics, indent=1))

    ex = run / "examples"
    ex.mkdir(exist_ok=True)
    credits = ["# Examples", "", "Overlays of the five methods, setting `noframe`, side by side. Page credits "
               "(from probe/manifest.csv):", ""]
    for p in EXAMPLES:
        src = work / "noframe" / "overlays" / f"sheet-{p}.jpg"
        if not src.exists():
            continue
        img = cv2.imread(str(src))
        s = min(1.0, 2600 / img.shape[1])
        img = cv2.resize(img, (int(img.shape[1] * s), int(img.shape[0] * s)), interpolation=cv2.INTER_AREA)
        cv2.imwrite(str(ex / f"{p}.jpg"), img, [cv2.IMWRITE_JPEG_QUALITY, 80])
        r = manifest[p]
        credits.append(f"- `{p}.jpg`: {r['title']}, {r['attribution']}, {r['date']}. {r['licence']} "
                       f"({r['licence_url'] or 'no URL'}), {r['source_url']}")
    (ex / "README.md").write_text("\n".join(credits) + "\n")
    print((run / "table.md").read_text())


if __name__ == "__main__":
    main()
