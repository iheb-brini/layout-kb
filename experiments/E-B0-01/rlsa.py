"""Run-length smoothing (Wong, Casey and Wahl 1982, "Document analysis system", IBM J. Res. Dev. 26(6)).

1. Horizontal smoothing: in each row, white runs no longer than C_h that lie between two ink
   pixels are filled. 2. Vertical smoothing with C_v. 3. Logical AND of the two. 4. A second
   horizontal smoothing with C_a. 5. Each connected component of the result is a block.

Wong et al. give C_h = 300, C_v = 500, C_a = 30 pixels for their 240 dpi scans (values as widely
quoted; the 1982 paper itself was not read for this experiment: UNVERIFIED). We convert them to
multiples of the character height h, taking h = 17.5 px at 240 dpi (the probe-set papers, mostly
10 pt type rendered at 200 dpi, give h = 14 to 15 px; times 240/200 is about 17.5).
White runs touching the page edge are not filled: the paper does not say, and filling them
would join everything to the margins.
The block classification step of the 1982 paper (text, picture, rule, by run-length statistics) is
not done: every block is returned as a block.
"""
from __future__ import annotations

import cv2
import numpy as np

from common import Page, region

H_REF = 17.5
PARAMS = {"c_h_h": 300 / H_REF, "c_v_h": 500 / H_REF, "c_a_h": 30 / H_REF}


def smear_rows(img: np.ndarray, c: float) -> np.ndarray:
    """Fill white runs of length <= c that lie between two ink pixels of the same row."""
    rows, cols = np.nonzero(img)
    out = img.copy()
    if len(rows) < 2:
        return out
    same = rows[1:] == rows[:-1]
    gap = cols[1:] - cols[:-1] - 1
    fill = same & (gap > 0) & (gap <= c)
    r, s, e = rows[1:][fill], cols[:-1][fill] + 1, cols[1:][fill]
    d = np.zeros((img.shape[0], img.shape[1] + 1), np.int32)
    np.add.at(d, (r, s), 1)
    np.add.at(d, (r, e), -1)
    out |= (np.cumsum(d, axis=1)[:, :-1] > 0).astype(img.dtype)
    return out


def segment(page: Page, params: dict | None = None):
    p = {**PARAMS, **(params or {})}
    ink = page.ink
    ch, cv, ca = p["c_h_h"] * page.h, p["c_v_h"] * page.h, p["c_a_h"] * page.h
    hs = smear_rows(ink, ch)
    vs = smear_rows(ink.T.copy(), cv).T
    both = hs & vs
    final = smear_rows(both, ca)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(final, connectivity=8)
    regions = []
    for i in range(1, n):
        x, y, w, hh, area = stats[i]
        mask = (lab[y:y + hh, x:x + w] == i).astype(np.uint8)
        cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        c = max(cnts, key=cv2.contourArea)
        c = cv2.approxPolyDP(c, max(1.0, 0.15 * page.h), True).reshape(-1, 2) + [x, y]
        if len(c) < 3:
            c = np.array([[x, y], [x + w, y], [x + w, y + hh], [x, y + hh]])
        regions.append(region("block", c.tolist(), None, pixels=int(area)))
    return regions, None, {"thresholds_px": [round(ch, 1), round(cv, 1), round(ca, 1)]}
