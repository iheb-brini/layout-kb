"""Original OCRopus (ocropy, Python 2.7) page segmentation, driven from Python 3.

    python ocropy_layout.py PAGES_DIR OUT_DIR --py27 PY27 --ocropy OCROPY_DIR [--jobs 8] [--pages-only a,b]

Per page: `ocropus-nlbin` (defaults) once, then `ocropus-gpageseg` twice on the same binary image:
  ocropy-default   as shipped: page checks on (refuses pages with more ink components than area / 900,
                   scale under --minscale 12, more than --maxlines 300 lines)
  ocropy-nocheck   -n --minscale 1 --maxlines 100000: the same segmentation with the refusals switched off
Lines are read back from gpageseg's <page>.pseg.png (RGB-coded labels, 0x01LLLL = line LLLL in reading order).
gpageseg finds text lines and column separators only: no blocks, so `regions: []`.
`seconds` is the wall time of the gpageseg process (interpreter start, image reading and writing the line
images included: the CLI is the only interface); `binarise_seconds` the same for nlbin. Scratch files go to
OUT_DIR/_ocropy-scratch/ and can be deleted afterwards.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image

SETTINGS = {"ocropy-default": [], "ocropy-nocheck": ["-n", "--minscale", "1", "--maxlines", "100000"]}


def lines_from_pseg(path: Path):
    a = np.asarray(Image.open(path).convert("RGB")).astype(np.int64)
    v = (a[..., 0] << 16) | (a[..., 1] << 8) | a[..., 2]
    out = []
    ids = np.unique(v[(v >> 16) == 1])
    for k in ids:
        ys, xs = np.nonzero(v == k)
        x0, y0, x1, y1 = int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1
        out.append((int(k & 0xFFFF), [x0, y0, x1, y1]))
    out.sort()
    return [{"bbox": b, "polygon": [[b[0], b[1]], [b[2], b[1]], [b[2], b[3]], [b[0], b[3]]], "region": None,
             "order": i} for i, b in out]


def run_page(task):
    path, out, py27, ocropy = task
    name = Path(path).stem
    env = {**os.environ, "PYTHONPATH": ocropy, "MPLBACKEND": "Agg", "OMP_NUM_THREADS": "1",
           "OPENBLAS_NUM_THREADS": "1"}
    scratch = out / "_ocropy-scratch" / name
    res = []
    todo = [s for s in SETTINGS if not (out / s / f"{name}.json").exists()]
    if not todo:
        return res
    binp = scratch / "bin" / "0001.bin.png"
    bin_s = None
    if not binp.exists():
        scratch.mkdir(parents=True, exist_ok=True)
        t = time.time()
        p = subprocess.run([py27, f"{ocropy}/ocropus-nlbin", "-Q", "1", str(path), "-o", str(scratch / "bin")],
                           env=env, capture_output=True, text=True)
        bin_s = time.time() - t
        (scratch / "nlbin.log").write_text(p.stdout + p.stderr)
        if not binp.exists():
            for s in todo:
                (out / s / f"{name}.error.txt").write_text("ocropus-nlbin wrote no output\n" + p.stderr[-2000:])
                res.append({"page": name, "method": s, "status": "error: nlbin"})
            return res
    for s in todo:
        d = scratch / s
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)
        shutil.copy(binp, d / "0001.bin.png")
        t = time.time()
        p = subprocess.run([py27, f"{ocropy}/ocropus-gpageseg", "-Q", "1", *SETTINGS[s], str(d / "0001.bin.png")],
                           env=env, capture_output=True, text=True)
        secs = time.time() - t
        log = p.stdout + p.stderr
        pseg = d / "0001.pseg.png"
        refusal = [ln.strip() for ln in log.splitlines() if "ERROR" in ln]
        lines = lines_from_pseg(pseg) if pseg.exists() else []
        status = "ok" if pseg.exists() else ("refused" if refusal else "error")
        if status == "error":
            (out / s / f"{name}.error.txt").write_text(log[-3000:])
            res.append({"page": name, "method": s, "status": "error"})
            continue
        W, H = Image.open(path).size
        doc = {"page": name, "method": s, "width": W, "height": H, "seconds": round(secs, 3),
               "params": {"engine": "ocropy (Python 2.7) ocropus-gpageseg", "args": SETTINGS[s] or "defaults",
                          "binarisation": "ocropus-nlbin defaults"},
               "regions": [], "lines": lines,
               "extra": {"binarise_seconds": round(bin_s, 3) if bin_s is not None else None, "status": status,
                         "refusal": refusal[:3]}}
        (out / s / f"{name}.json").write_text(json.dumps(doc, separators=(",", ":")))
        res.append({"page": name, "method": s, "status": status, "lines": len(lines), "seconds": secs,
                    "why": refusal[0][:90] if refusal else ""})
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pages")
    ap.add_argument("out")
    ap.add_argument("--py27", required=True)
    ap.add_argument("--ocropy", required=True)
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--pages-only", default="")
    a = ap.parse_args()
    out = Path(a.out)
    for s in SETTINGS:
        (out / s).mkdir(parents=True, exist_ok=True)
    files = sorted(Path(a.pages).glob("*.jpg"))
    if a.pages_only:
        files = [f for f in files if any(f.stem.startswith(q) for q in a.pages_only.split(","))]
    t0 = time.time()
    with Pool(a.jobs) as pool:
        for rows in pool.imap_unordered(run_page, [(f, out, a.py27, a.ocropy) for f in files]):
            for r in rows:
                print(f"{r['method']:15s} {r['page']:40s} {r['status'][:40]:8s} lines {r.get('lines', '-'):>5} "
                      f"{r.get('seconds', 0):7.2f} s {r.get('why', '')}", flush=True)
    print(f"done ocropy: {len(files)} pages in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
