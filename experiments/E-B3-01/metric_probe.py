#!/usr/bin/env python3
"""How the cBAD metric reacts to the two errors the classical finders make most: fragmented lines and
baselines drawn a little too high. Makes two fake predictions from the GT of the pages in <keys>:
  split3/s/gt   every GT baseline cut into three equal pieces (resampled to 31 points first)
  shift15/s/gt  every GT baseline moved 15 px up
then score them with score.py (same jar and options as the real runs).

usage: metric_probe.py --work W --keys KEYS --out O   (then score.py --pairs s/gt on O/split3 and O/shift15)
"""
import argparse
from pathlib import Path

import numpy as np


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--keys", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    keys = Path(a.keys).read_text().split()
    O = Path(a.out)
    for v in ("split3", "shift15"):
        (O / v / "s" / "gt").mkdir(parents=True, exist_ok=True)
        (O / v / "keys.txt").write_text("".join(k + "\n" for k in keys))
    for k in keys:
        split, shift = [], []
        for line in Path(a.work, "gt_txt", f"{k}.txt").read_text().splitlines():
            if not line.strip():
                continue
            pts = np.array([[float(v) for v in p.split(",")] for p in line.split(";")])
            shift.append(";".join(f"{int(x)},{int(y - 15)}" for x, y in pts))
            if len(pts) < 2:
                continue
            d = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
            if d[-1] == 0:
                continue
            t = np.linspace(0, d[-1], 31)
            P = np.c_[np.interp(t, d, pts[:, 0]), np.interp(t, d, pts[:, 1])]
            for s, e in ((0, 10), (11, 20), (21, 30)):
                split.append(";".join(f"{int(x)},{int(y)}" for x, y in P[s:e + 1]))
        (O / "split3" / "s" / "gt" / f"{k}.txt").write_text("\n".join(split) + "\n")
        (O / "shift15" / "s" / "gt" / f"{k}.txt").write_text("\n".join(shift) + "\n")


if __name__ == "__main__":
    main()
