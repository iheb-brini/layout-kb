"""Whitespace analysis (Breuel 2002, "Two geometric algorithms for layout analysis", DAS 2002, LNCS 2423).

1. Obstacles are the boxes of all components. The search area is the box around all ink.
2. Maximal empty rectangles are found by Breuel's branch and bound: a queue of (bound, obstacles
   inside it) ordered by the bound's area; the bound with the largest area is taken; if it has no
   obstacle it is a maximal whitespace rectangle; otherwise the obstacle nearest its centre is the
   pivot and the bound is split into the four parts left, right, above and below the pivot.
   A rectangle that is found is added to the obstacles, so the next ones do not overlap it.
3. Only rectangles that can separate layout parts are kept, which is how Breuel turns a
   whitespace cover into a page segmentation: tall gutters (width >= GUTTER_W * h, height >=
   GUTTER_H * h) and wide gaps (height >= GAP_H * h, width >= GAP_W * h). Bounds that cannot
   hold such a rectangle are dropped from the queue, which keeps the search small.
4. Blocks: the search area minus the kept rectangles falls apart into connected parts; the
   components in one part form one block. (Breuel's later steps, constrained line finding and
   reading order, are not part of this experiment.)

Quality is plain area. The size limits are our choice, in units of the character height h; the
2002 paper gives the algorithm, not values for these limits. The search stops after MAX_RECTS
rectangles or MAX_NODES queue steps; reaching either is recorded.
"""
from __future__ import annotations

import heapq

import numpy as np
from scipy import ndimage

from common import Page, regions_from_groups

PARAMS = {"gutter_w_h": 1.2, "gutter_h_h": 6.0, "gap_h_h": 1.5, "gap_w_h": 8.0,
          "max_rects": 400, "max_nodes": 400_000}


def segment(page: Page, params: dict | None = None):
    p = {**PARAMS, **(params or {})}
    h = page.h
    gw, gh = p["gutter_w_h"] * h, p["gutter_h_h"] * h
    sh, sw = p["gap_h_h"] * h, p["gap_w_h"] * h
    B = page.boxes.astype(np.float64)
    n = len(B)
    if n == 0:
        return [], None, {"rects": 0}
    area = (B[:, 0].min(), B[:, 1].min(), B[:, 2].max(), B[:, 3].max())

    def feasible(x0, y0, x1, y1):
        w, hh = x1 - x0, y1 - y0
        return (w >= gw and hh >= gh) or (w >= sw and hh >= sh)

    def inside(idx, x0, y0, x1, y1):
        b = B[idx]
        return idx[(b[:, 0] < x1) & (b[:, 2] > x0) & (b[:, 1] < y1) & (b[:, 3] > y0)]

    found: list[tuple] = []
    F = np.zeros((0, 4))
    heap = [(-(area[2] - area[0]) * (area[3] - area[1]), 0, area, np.arange(n))]
    counter, nodes = 1, 0
    while heap and len(found) < p["max_rects"] and nodes < p["max_nodes"]:
        q, _, bd, idx = heapq.heappop(heap)
        nodes += 1
        x0, y0, x1, y1 = bd
        # rectangles found since this bound was queued are obstacles too
        fo = F[(F[:, 0] < x1) & (F[:, 2] > x0) & (F[:, 1] < y1) & (F[:, 3] > y0)] if len(F) else F
        if len(idx) == 0 and len(fo) == 0:
            found.append(bd)
            F = np.vstack([F, bd])
            continue
        obs = np.vstack([B[idx], fo]) if len(fo) else B[idx]
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        k = int(np.argmin(((obs[:, 0] + obs[:, 2]) / 2 - cx) ** 2 + ((obs[:, 1] + obs[:, 3]) / 2 - cy) ** 2))
        px0, py0, px1, py1 = obs[k]
        for child in ((x0, y0, px0, y1), (px1, y0, x1, y1), (x0, y0, x1, py0), (x0, py1, x1, y1)):
            if child[2] <= child[0] or child[3] <= child[1] or not feasible(*child):
                continue
            heapq.heappush(heap, (-(child[2] - child[0]) * (child[3] - child[1]), counter, child, inside(idx, *child)))
            counter += 1

    info = {"rects": len(found), "nodes": nodes,
            "stopped_by": "max_rects" if len(found) >= p["max_rects"] else ("max_nodes" if nodes >= p["max_nodes"] else "done")}

    # blocks: connected parts of the search area outside the whitespace rectangles
    ax0, ay0 = int(area[0]), int(area[1])
    free = np.ones((int(area[3]) - ay0, int(area[2]) - ax0), bool)
    for x0, y0, x1, y1 in found:
        free[int(y0) - ay0:int(np.ceil(y1)) - ay0, int(x0) - ax0:int(np.ceil(x1)) - ax0] = False
    lab, nparts = ndimage.label(free)
    cy = ((B[:, 1] + B[:, 3]) // 2).astype(int) - ay0
    cx = ((B[:, 0] + B[:, 2]) // 2).astype(int) - ax0
    part = lab[cy, cx]
    order = np.argsort(part, kind="stable")
    cuts = np.flatnonzero(np.diff(part[order])) + 1
    groups = np.split(order, cuts)
    regions = regions_from_groups(page, groups)
    info["whitespace_rects"] = [[int(v) for v in r] for r in found]
    return regions, None, info
