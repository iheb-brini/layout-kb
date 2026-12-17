"""Run the five E-B0-01 methods, unchanged, on a folder of TIFF (or other) page images.

    python run_methods.py PAGES_DIR OUT_DIR [--glob '*.tif'] [--jobs 8] [--timeout 900] [--drop-frames]

E-B0-01's run_all.py only looks for *.jpg; this wrapper reuses its per-page worker (`run_page`), so
preprocessing, methods, the small-region filter and the outputs (JSON + PAGE XML per page and
method, summary.csv) are exactly E-B0-01's. Restartable: finished page x method outputs are skipped.
"""
from __future__ import annotations

import argparse
import csv
import errno
import sys
import time
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "E-B0-01"))
from run_all import METHODS, run_page  # noqa: E402


def run_page_retry(task):
    """run_page, but wait and retry when the disk quota is full (the DGX home quota is shared and
    other jobs fill it for minutes at a time). A method whose PAGE XML is missing may have a cut-off
    JSON, so its JSON is removed before the retry and the method runs again."""
    path, out, methods = task[0], task[1], task[2]
    for attempt in range(60):
        try:
            return run_page(task)
        except OSError as e:
            if e.errno != errno.EDQUOT:
                raise
            for m in methods:
                js, xml = out / m / f"{Path(path).stem}.json", out / m / f"{Path(path).stem}.xml"
                if js.exists() and not xml.exists():
                    js.unlink()
            print(f"{Path(path).stem}: disk quota full, retry {attempt + 1} in 60 s", flush=True)
            time.sleep(60)
    return run_page(task)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pages")
    ap.add_argument("out")
    ap.add_argument("--glob", default="*.tif")
    ap.add_argument("--methods", default=",".join(METHODS))
    ap.add_argument("--limit", type=int, default=0, help="first N pages only (smoke test)")
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--drop-frames", action="store_true", help="the noframe setting")
    a = ap.parse_args()
    out = Path(a.out)
    methods = a.methods.split(",")
    for m in methods:
        (out / m).mkdir(parents=True, exist_ok=True)
    files = sorted(Path(a.pages).glob(a.glob))
    if a.limit:
        files = files[: a.limit]
    for f in files:   # a stopped run can leave a JSON without its PAGE XML (written second): redo those
        for m in methods:
            if (out / m / f"{f.stem}.json").exists() and not (out / m / f"{f.stem}.xml").exists():
                (out / m / f"{f.stem}.json").unlink()
    todo = [f for f in files if not all((out / m / f"{f.stem}.json").exists() for m in methods)]
    tasks = [(f, out, methods, a.timeout, a.drop_frames) for f in todo]
    summary = out / "summary.csv"
    old = list(csv.DictReader(summary.open())) if summary.exists() else []
    rows = {(r["page"], r["method"]): r for r in old}
    t0 = time.time()
    print(f"{len(files)} pages, {len(todo)} to do", flush=True)
    with Pool(a.jobs, maxtasksperchild=4) as pool:
        for k, got in enumerate(pool.imap_unordered(run_page_retry, tasks), 1):
            for r in got:
                rows[(r["page"], r["method"])] = r
                print(f"{r['page']:12s} {r['method']:11s} {r['status'][:60]:12s} regions {r['regions']:5d} "
                      f"lines {r['lines']:5d} {r['seconds']:8.2f} s", flush=True)
            if k % 20 == 0:   # keep the summary current so a stopped run loses little
                _write(summary, rows)
                print(f"-- {k}/{len(tasks)} pages, {time.time() - t0:.0f} s", flush=True)
    _write(summary, rows)
    print(f"done {len(files)} pages x {len(methods)} methods in {time.time() - t0:.0f} s")


def _write(summary: Path, rows: dict):
    rs = sorted(rows.values(), key=lambda r: (r["method"], r["page"]))
    for attempt in range(60):
        try:
            with summary.open("w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(rs[0].keys()) if rs else ["page"])
                w.writeheader()
                w.writerows(rs)
            return
        except OSError as e:
            if e.errno != errno.EDQUOT:
                raise
            time.sleep(60)


if __name__ == "__main__":
    main()
