"""Replace each PRImA TIFF by a grayscale PNG holding exactly the pixels the methods and the scorer read.

    python to_png.py IMAGES_DIR [--jobs 8]

Both run_methods.py (through E-B0-01's load_page) and score_prima.py read pages with
cv2.imread(..., IMREAD_GRAYSCALE). The PNG stores that grayscale array losslessly; it is read back
and compared with the TIFF's grayscale read, and the TIFF is deleted only if they are identical.
Saves about three quarters of the disk space (the home quota on the DGX is tight); the original
TIFFs stay in the zip on Drive.
"""
import argparse
import sys
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np


def one(tif: Path):
    png = tif.with_suffix(".png")
    g = cv2.imread(str(tif), cv2.IMREAD_GRAYSCALE)
    if g is None:
        return tif.name, "unreadable"
    cv2.imwrite(str(png), g, [cv2.IMWRITE_PNG_COMPRESSION, 6])
    back = cv2.imread(str(png), cv2.IMREAD_GRAYSCALE)
    if back is None or back.shape != g.shape or not np.array_equal(back, g):
        png.unlink(missing_ok=True)
        return tif.name, "MISMATCH"
    tif.unlink()
    return tif.name, "ok"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("images")
    ap.add_argument("--jobs", type=int, default=8)
    a = ap.parse_args()
    tifs = sorted(Path(a.images).glob("*.tif"))
    bad = 0
    with Pool(a.jobs) as pool:
        for name, st in pool.imap_unordered(one, tifs):
            if st != "ok":
                bad += 1
                print(name, st, flush=True)
    print(f"{len(tifs)} TIFF, {len(tifs) - bad} replaced by identical grayscale PNG, {bad} problems")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
