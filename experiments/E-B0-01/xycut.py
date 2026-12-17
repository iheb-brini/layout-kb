"""Recursive X-Y cut on connected-component boxes (Nagy and Seth 1984; Ha, Phillips and Haralick 1995).

The boxes of the components in a zone are projected on both axes. The widest empty gap between
projected intervals, in either direction, is the cut, provided it is at least the direction's
threshold; the two halves are cut again. A zone with no gap wide enough is a block. The order in
which leaves are reached (top before bottom, left before right) is the method's reading order.

Thresholds are multiples of the character height h (our scaling; the 1995 paper sets them per
image resolution). A vertical cut (gap along x) needs at least GAP_X * h, a horizontal cut
(gap along y) at least GAP_Y * h. When both directions qualify, the larger gap relative to its
threshold wins, as in Ha et al.'s variant that picks the widest valley.
"""
from __future__ import annotations

import numpy as np

from common import Page, box_polygon, region

PARAMS = {"gap_x_h": 1.2, "gap_y_h": 1.5}


def widest_gap(lo: np.ndarray, hi: np.ndarray):
    """Widest gap between the union of intervals [lo, hi). Returns (width, cut position)."""
    o = np.argsort(lo, kind="stable")
    lo, hi = lo[o], hi[o]
    reach = np.maximum.accumulate(hi)                    # right end of the union so far
    gaps = lo[1:] - reach[:-1]
    if len(gaps) == 0 or gaps.max() <= 0:
        return 0, None
    k = int(np.argmax(gaps))
    return int(gaps[k]), (reach[k] + lo[k + 1]) / 2.0


def segment(page: Page, params: dict | None = None):
    p = {**PARAMS, **(params or {})}
    tx, ty = p["gap_x_h"] * page.h, p["gap_y_h"] * page.h
    b = page.boxes
    leaves, cuts = [], 0
    stack = [np.arange(len(b))]
    while stack:
        idx = stack.pop()
        if len(idx) == 0:
            continue
        bb = b[idx]
        gx, cx = widest_gap(bb[:, 0], bb[:, 2])
        gy, cy = widest_gap(bb[:, 1], bb[:, 3])
        sx, sy = gx / tx, gy / ty
        if max(sx, sy) < 1:
            leaves.append(idx)
            continue
        cuts += 1
        if sy >= sx:   # horizontal cut: top part is read first
            first = (bb[:, 1] + bb[:, 3]) / 2 < cy
        else:          # vertical cut: left part first
            first = (bb[:, 0] + bb[:, 2]) / 2 < cx
        stack.append(idx[~first])   # pushed first, popped last
        stack.append(idx[first])
    regions = []
    for order, idx in enumerate(leaves):
        bb = b[idx]
        box = (bb[:, 0].min(), bb[:, 1].min(), bb[:, 2].max(), bb[:, 3].max())
        regions.append(region("block", box_polygon(box), idx, order=order))
    return regions, None, {"cuts": cuts}
