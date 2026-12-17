"""Run the classical methods on a folder of page images.

    python run_all.py PAGES_DIR OUT_DIR [--methods xycut,rlsa,...] [--pages-only prefix,...] [--jobs 8]
                      [--timeout 900] [--drop-frames]

Writes OUT_DIR/<method>/<page>.json and .xml (PAGE 2019) and OUT_DIR/summary.csv (one row per
page and method: regions, lines, seconds, status). A method that raises or passes the time limit
gets status "error: ..." or "timeout" and no output file; the other methods still run.
Pages that already have a JSON for a method are skipped, so the run can be restarted.
"""
from __future__ import annotations

import argparse
import csv
import importlib
import signal
import time
import traceback
from multiprocessing import Pool
from pathlib import Path

from common import MIN_AREA, load_page, write_json, write_page_xml

METHODS = ["xycut", "rlsa", "docstrum", "voronoi", "whitespace"]
MIN_REGION_SIDE_H = 0.5   # regions whose longer side is under 0.5 h are dropped, for every method alike


class Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise Timeout()


def run_page(task):
    path, out, methods, timeout, drop_frames = task
    rows = []
    t0 = time.time()
    page = load_page(path, drop_frames)
    load_s = time.time() - t0
    signal.signal(signal.SIGALRM, _alarm)
    for m in methods:
        js = out / m / f"{page.name}.json"
        if js.exists():
            continue
        mod = importlib.import_module(m)
        t = time.time()
        status, regions, lines, extra = "ok", [], [], {}
        try:
            signal.alarm(timeout)
            regions, lines, extra = mod.segment(page)
            signal.alarm(0)
        except Timeout:
            status = "timeout"
        except Exception as e:  # noqa: BLE001 - recorded, the run goes on
            signal.alarm(0)
            status = f"error: {type(e).__name__}: {e}"
            (out / m / f"{page.name}.error.txt").write_text(traceback.format_exc())
        secs = time.time() - t
        lines = lines or []
        kept, small = [], 0
        for r in regions:
            x0, y0, x1, y1 = r["bbox"]
            if max(x1 - x0, y1 - y0) < MIN_REGION_SIDE_H * page.h:
                small += 1
            else:
                kept.append(r)
        if small and lines:   # lines point at regions by index; re-point after the filter
            idx = {id(r): i for i, r in enumerate(kept)}
            old = {i: idx.get(id(r)) for i, r in enumerate(regions)}
            lines = [{**ln, "region": old.get(ln.get("region"))} for ln in lines if old.get(ln.get("region")) is not None]
        if status == "ok":
            extra = {**extra, "dropped_small_regions": small, "load_seconds": round(load_s, 3)}
            params = {**getattr(mod, "PARAMS", {}), "min_region_side_h": MIN_REGION_SIDE_H, "min_area": MIN_AREA}
            write_json(js, page, m, kept, lines, params, secs, {"extra": extra})
            write_page_xml(out / m / f"{page.name}.xml", page, m, kept, lines, Path(path).name)
        rows.append({"page": page.name, "method": m, "status": status, "regions": len(kept),
                     "lines": len(lines), "dropped_small": small, "seconds": round(secs, 3),
                     "h": round(page.h, 2), "components": len(page.areas),
                     "frames_removed": page.info["frames_removed"]})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pages")
    ap.add_argument("out")
    ap.add_argument("--methods", default=",".join(METHODS))
    ap.add_argument("--pages-only", default="")
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--drop-frames", action="store_true", help="the noframe setting")
    a = ap.parse_args()
    out = Path(a.out)
    methods = a.methods.split(",")
    for m in methods:
        (out / m).mkdir(parents=True, exist_ok=True)
    files = sorted(Path(a.pages).glob("*.jpg"))
    if a.pages_only:
        files = [f for f in files if any(f.stem.startswith(q) for q in a.pages_only.split(","))]
    tasks = [(f, out, methods, a.timeout, a.drop_frames) for f in files]
    summary = out / "summary.csv"
    old = list(csv.DictReader(summary.open())) if summary.exists() else []
    done = {(r["page"], r["method"]) for r in old if r["status"] == "ok"}
    rows = [r for r in old if (r["page"], r["method"]) in done]
    t0 = time.time()
    with Pool(a.jobs, maxtasksperchild=1) as pool:
        for got in pool.imap_unordered(run_page, tasks):
            for r in got:
                rows = [x for x in rows if (x["page"], x["method"]) != (r["page"], r["method"])] + [r]
                print(f"{r['page']:40s} {r['method']:11s} {r['status'][:60]:12s} regions {r['regions']:5d} "
                      f"lines {r['lines']:5d} {r['seconds']:8.2f} s", flush=True)
    rows.sort(key=lambda r: (r["method"], r["page"]))
    with summary.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["page"])
        w.writeheader()
        w.writerows(rows)
    print(f"done {len(files)} pages x {len(methods)} methods in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
