"""Gamera 4.1.0's page segmentation plugins on a folder of pages (run with the Gamera venv's python).

    python gamera_layout.py PAGES_DIR OUT_DIR [--jobs 8] [--pages-only a,b] [--timeout 900]

Per page: greyscale image -> Gamera's default to_onebit() (Otsu threshold) -> each of
  gamera-xycut  projection_cutting()       (recursive X-Y cut, Tx = Ty = 0: thresholds from the median CC size)
  gamera-rlsa   runlength_smearing()       (RLSA, Cx = Cy = Csm = -1: from the median CC size)
  gamera-bbox   bbox_merging()             (iterative merging of CC boxes, Ex = Ey = -1, 2 iterations)
  gamera-kise   kise_block_extraction()    (Kise area-Voronoi, Ta = 40, fr = 0.34)
all with their documented defaults. Each call relabels the image it is given, so every method gets its own
fresh binary image. Gamera has no separate text-line finder in its page segmentation module (sub_cc_analysis
returns the glyph components of each segment, not lines), so `lines` is empty; its segments are "typically a
line of text" (Gamera's own docs) for RLSA and bbox merging and blocks for the X-Y cut and Kise methods.
`seconds` is the segmentation call alone; `binarise_seconds` is to_onebit().
Gamera 4.1.0 cannot read JPEG here (built without libpng/libtiff/libjpeg), so pages go in through
numpy_io.from_numpy. setup.sh patches one Python 2 leftover in kise_block_extraction (`/` to `//`).
"""
from __future__ import annotations

import argparse
import json
import os
import signal
import time
import traceback
from multiprocessing import Pool
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

METHODS = {"gamera-xycut": "projection_cutting", "gamera-rlsa": "runlength_smearing",
           "gamera-bbox": "bbox_merging", "gamera-kise": "kise_block_extraction"}


class Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise Timeout()


def box(cc):
    return [int(cc.ul_x), int(cc.ul_y), int(cc.lr_x) + 1, int(cc.lr_y) + 1]


def poly(b):
    x0, y0, x1, y1 = b
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


def run_page(task):
    path, out, methods, timeout = task
    import numpy as np
    import PIL.Image as PImage
    import gamera.core as gc
    gc.init_gamera()
    from gamera.plugins import numpy_io
    name = Path(path).stem
    rows = []
    todo = [m for m in methods if not (out / m / f"{name}.json").exists()]
    if not todo:
        return rows
    a = np.ascontiguousarray(np.asarray(PImage.open(path).convert("L")))
    H, W = a.shape
    grey = numpy_io.from_numpy(a)
    signal.signal(signal.SIGALRM, _alarm)
    for m in todo:
        fn = METHODS[m]
        t = time.time()
        ob = grey.to_onebit()
        bin_s = time.time() - t
        t = time.time()
        try:
            signal.alarm(timeout)
            segs = getattr(ob, fn)()
            seg_s = time.time() - t
            signal.alarm(0)
        except Timeout:
            rows.append({"page": name, "method": m, "status": "timeout"})
            continue
        except Exception as e:  # noqa: BLE001 - recorded, the run goes on
            signal.alarm(0)
            (out / m / f"{name}.error.txt").write_text(traceback.format_exc())
            rows.append({"page": name, "method": m, "status": f"error: {type(e).__name__}: {e}"})
            continue
        regions = [{"kind": "block", "bbox": box(c), "polygon": poly(box(c))} for c in segs]
        doc = {"page": name, "method": m, "width": W, "height": H, "seconds": round(seg_s, 3),
               "params": {"engine": "gamera 4.1.0", "function": fn, "args": "defaults",
                          "binarisation": "to_onebit() (otsu_threshold)"},
               "regions": regions, "lines": [],
               "extra": {"binarise_seconds": round(bin_s, 3)}}
        (out / m / f"{name}.json").write_text(json.dumps(doc, separators=(",", ":")))
        rows.append({"page": name, "method": m, "status": "ok", "regions": len(regions), "seconds": seg_s})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pages")
    ap.add_argument("out")
    ap.add_argument("--methods", default=",".join(METHODS))
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--pages-only", default="")
    a = ap.parse_args()
    out = Path(a.out)
    methods = a.methods.split(",")
    for m in methods:
        (out / m).mkdir(parents=True, exist_ok=True)
    files = sorted(Path(a.pages).glob("*.jpg"))
    if a.pages_only:
        files = [f for f in files if any(f.stem.startswith(q) for q in a.pages_only.split(","))]
    t0 = time.time()
    with Pool(a.jobs, maxtasksperchild=1) as pool:
        for rows in pool.imap_unordered(run_page, [(f, out, methods, a.timeout) for f in files]):
            for r in rows:
                print(f"{r['method']:14s} {r['page']:40s} {r['status'][:70]:8s} regions {r.get('regions', '-'):>5} "
                      f"{r.get('seconds', 0):7.2f} s", flush=True)
    print(f"done gamera: {len(files)} pages in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
