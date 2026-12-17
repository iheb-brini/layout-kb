"""OCRopus page segmentation as ported to Python 3 in kraken (kraken.binarization.nlbin + kraken.pageseg.segment,
the "legacy" box segmenter: Breuel's ocropus-nlbin and ocropus-gpageseg). Run with the kraken venv's python.

    python kraken_layout.py PAGES_DIR OUT_DIR [--jobs 8] [--pages-only a,b]

Per page: nlbin() with its defaults, then segment() with its defaults (horizontal-lr, maxcolseps 2, white
column separators, small horizontal lines removed). The method finds text lines only: no blocks. Writes
OUT_DIR/kraken-legacy/<page>.json with `regions: []` and the lines. `seconds` is segment() alone;
`binarise_seconds` is nlbin(). A page the segmenter refuses (its own check: more connected components
than page area / 900) gets status `refused` and zero lines, as kraken returns.
"""
from __future__ import annotations

import argparse
import json
import logging
import os
import time
import traceback
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")


class Catch(logging.Handler):
    def __init__(self):
        super().__init__(logging.WARNING)
        self.msgs = []

    def emit(self, record):
        self.msgs.append(record.getMessage())


def run_page(task):
    path, out = task
    import torch
    torch.set_num_threads(1)
    from PIL import Image
    from kraken import binarization, pageseg
    name = Path(path).stem
    js = out / f"{name}.json"
    if js.exists():
        return {"page": name, "status": "cached"}
    catch = Catch()
    logging.getLogger("kraken").addHandler(catch)
    try:
        im = Image.open(path)
        W, H = im.size
        t = time.time()
        b = binarization.nlbin(im)
        bin_s = time.time() - t
        t = time.time()
        seg = pageseg.segment(b)
        seg_s = time.time() - t
        lines = []
        for ln in seg.lines:
            x0, y0, x1, y1 = (int(v) for v in ln.bbox)
            lines.append({"bbox": [x0, y0, x1, y1], "polygon": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]],
                          "region": None})
        refused = [m for m in catch.msgs if "Too many connected components" in m]
        status = "refused" if refused and not lines else "ok"
        doc = {"page": name, "method": out.name, "width": W, "height": H, "seconds": round(seg_s, 3),
               "params": {"engine": "kraken 7.3 legacy (ocropus gpageseg port)", "binarisation": "nlbin defaults",
                          "segment": "defaults"},
               "regions": [], "lines": lines,
               "extra": {"binarise_seconds": round(bin_s, 3), "status": status, "warnings": catch.msgs[:5]}}
        js.write_text(json.dumps(doc, separators=(",", ":")))
        return {"page": name, "status": status, "lines": len(lines), "seconds": seg_s, "bin": bin_s}
    except Exception as e:  # noqa: BLE001 - recorded, the run goes on
        (out / f"{name}.error.txt").write_text(traceback.format_exc())
        return {"page": name, "status": f"error: {type(e).__name__}: {e}"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pages")
    ap.add_argument("out")
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--pages-only", default="")
    a = ap.parse_args()
    out = Path(a.out) / "kraken-legacy"
    out.mkdir(parents=True, exist_ok=True)
    files = sorted(Path(a.pages).glob("*.jpg"))
    if a.pages_only:
        files = [f for f in files if any(f.stem.startswith(q) for q in a.pages_only.split(","))]
    t0 = time.time()
    with Pool(a.jobs, maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(run_page, [(f, out) for f in files]):
            print(f"kraken-legacy  {r['page']:40s} {r['status'][:70]:8s} lines {r.get('lines', '-'):>5} "
                  f"seg {r.get('seconds', 0):7.2f} s nlbin {r.get('bin', 0):6.2f} s", flush=True)
    print(f"done kraken-legacy: {len(files)} pages in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
