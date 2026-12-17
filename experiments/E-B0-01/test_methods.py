#!/usr/bin/env python3
"""Checks with known answers: helper functions, and every method on a made-up two-column page.

The page: white, two columns of 'words' (dark rectangles 14 px high, like characters at 200 dpi),
3 paragraphs per column, a wide gutter between the columns, and a title across both columns.
Every method must keep the two columns apart: no region may hold words from both columns.
"""
import numpy as np

import common as C
import docstrum
import rlsa
import voronoi
import whitespace
import xycut

# ---------- helpers ----------
img = np.zeros((3, 12), np.uint8)
img[0, [1, 3, 9]] = 1          # gaps of 1 and 5
img[1, [0, 11]] = 1            # gap of 10
out = rlsa.smear_rows(img, 5)
assert out[0].tolist() == [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0], out[0]
assert out[1].tolist() == img[1].tolist()                       # 10 > 5: not filled
assert out[2].sum() == 0                                        # empty row stays empty
assert rlsa.smear_rows(np.array([[0, 0, 1, 0, 0]], np.uint8), 9).tolist() == [[0, 0, 1, 0, 0]]  # edge runs kept

w, cut = xycut.widest_gap(np.array([0, 5, 30]), np.array([10, 12, 40]))
assert w == 18 and cut == 21, (w, cut)
assert xycut.widest_gap(np.array([0, 5]), np.array([10, 12]))[0] == 0

g = C.union_find_groups(5, np.array([[0, 1], [3, 4]]))
assert sorted(map(sorted, map(list, g))) == [[0, 1], [2], [3, 4]]

# Voronoi thresholds: peaks at 4 and 20; the histogram falls to 0.34 of the second peak at 23
D = np.r_[np.full(500, 4.0), np.full(300, 20.0), np.full(150, 21.0), np.full(150, 22.0), np.full(60, 23.0)]
T1, T2, v2 = voronoi.thresholds(D, w=0, t=0.34)
assert T1 == 4 and v2 == 20 and 22 < T2 < 23, (T1, T2, v2)

# ---------- synthetic page ----------
rng = np.random.default_rng(1)
H, W = 1400, 1100
gray = np.full((H, W), 245, np.uint8)
cols = [(80, 500), (600, 1020)]                                  # gutter of 100 px, about 7 h
words = []
for x in range(80, 1020, 60):                                    # title across both columns
    gray[90:114, x:x + 45] = 20
for ci, (x0, x1) in enumerate(cols):
    y = 200
    for para in range(3):
        for line in range(6):
            x = x0
            while x < x1 - 40:
                wl = int(rng.integers(25, 70))
                wl = min(wl, x1 - x)
                for cx in range(x, x + wl - 8, 10):              # letters 8 px wide, 2 px apart
                    gray[y:y + 14, cx:cx + 8] = 20
                words.append((ci, x, y, x + wl, y + 14))
                x += wl + 12                                     # word space 12 px
            y += 26                                              # line pitch 26 px, gap 12 px
        y += 50                                                  # paragraph gap
page = C.page_from_gray("synthetic", gray)
assert 12 <= page.h <= 16, page.h

for mod in (xycut, rlsa, docstrum, voronoi, whitespace):
    regions, lines, info = mod.segment(page)
    assert len(regions) >= 2, (mod.__name__, len(regions))
    for r in regions:
        x0, y0, x1, y1 = r["bbox"]
        if y1 < 150:                                             # the title
            continue
        hit = {ci for ci, wx0, wy0, wx1, wy1 in words if wx0 >= x0 - 1 and wx1 <= x1 + 1 and wy0 >= y0 - 1 and wy1 <= y1 + 1}
        assert len(hit) <= 1, (mod.__name__, r["bbox"])
    print(f"{mod.__name__:11s} {len(regions):4d} regions  {info if mod is not whitespace else info['rects']}")

# methods meant to find paragraphs find each column's 3 paragraphs as separate blocks
for mod in (xycut, whitespace):
    body = [r for r in mod.segment(page)[0] if r["bbox"][1] > 150]
    assert len(body) == 6, (mod.__name__, [r["bbox"] for r in body])
print("all checks passed")
