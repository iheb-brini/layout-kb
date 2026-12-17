"""Area Voronoi page segmentation (Kise, Sato and Iwata 1998, CVIU 70(3)), as specified step by step in
Gardella and Ramirez, "Voronoi Diagrams for Page Segmentation", IPOL 16 (2026) 113-137,
https://doi.org/10.5201/ipol.2026.591 (sections 3.2 to 3.7 and algorithms 2 to 7).

1. Border points of every component (ink minus its 3x3 erosion), kept with probability RHO
   (fixed seed; RHO = 1 keeps all, which IPOL reports as often better).
2. Point Voronoi diagram of the border points. Its ridges are dual to the Delaunay edges, so we
   work on Delaunay edges: an edge whose two points belong to different components is a ridge
   of the approximate area Voronoi diagram (IPOL algorithm 2).
3. For each pair of neighbouring components i, j: D = the shortest such edge (IPOL eq. 6) and
   A = max(area) / min(area) (eq. 7).
4. Histogram of D with 1 px bins, smoothed by a mean over 2w+1 bins (w = 2). The two largest
   peaks v1 < v2; T1 = v1; T2 = the first T > v2 where the histogram falls to t * h(v2), with
   t = 0.34, interpolated linearly (IPOL eq. 10, algorithm 4).
5. A ridge is deleted, so its two components are in the same region, when D < T1 or
   D / T2 + A / TA < 1, TA = 40 (eqs. 8 and 9).
6. Regions are the groups of components joined by deleted ridges. This stands in for the
   loop condition (IPOL 3.7: ridges whose ends are not shared are removed until none is left):
   a ridge that does not close a loop cannot separate the components on its two sides, since
   they are joined around its free end, so both give the same groups of components. Region
   outlines are the convex hulls of the members' boxes, not the Voronoi ridges.

The speck filter is the shared one (area < 4 px) rather than IPOL's border length N (default 4).
"""
from __future__ import annotations

import cv2
import numpy as np
from scipy.spatial import Delaunay

from common import Page, regions_from_groups, union_find_groups

PARAMS = {"rho": 1.0, "max_points": 400_000, "w": 2, "t": 0.34, "ta": 40.0, "seed": 0}


def thresholds(D: np.ndarray, w: int, t: float):
    hist = np.bincount(np.floor(D).astype(np.int64)).astype(float)
    pad = np.r_[np.full(w, hist[0]), hist, np.full(w, hist[-1])]            # out-of-range values repeated
    h = np.convolve(pad, np.ones(2 * w + 1) / (2 * w + 1), mode="valid")
    inner = np.r_[False, (h[1:-1] > h[:-2]) & (h[1:-1] >= h[2:]), False]
    if len(h) >= 2:
        inner[0] = h[0] > h[1]
        inner[-1] = h[-1] > h[-2]
    peaks = np.flatnonzero(inner)
    if len(peaks) == 0:
        peaks = np.array([int(np.argmax(h))])
    top = peaks[np.argsort(h[peaks])[::-1][:2]]
    v1, v2 = (int(top.min()), int(top.max())) if len(top) == 2 else (int(top[0]), int(top[0]))
    T = v2
    target = t * h[v2]
    while T < len(h) and h[T] > target:
        T += 1
    if T >= len(h):
        T2 = float(len(h))
    else:
        T2 = (T - 1) + (target - h[T - 1]) / (h[T] - h[T - 1]) if h[T] != h[T - 1] else float(T)
    return float(v1), float(T2), int(v2)


def segment(page: Page, params: dict | None = None):
    p = {**PARAMS, **(params or {})}
    ink = page.ink
    border = ink & ~cv2.erode(ink, np.ones((3, 3), np.uint8))
    ys, xs = np.nonzero(border)
    lab = page.labels[ys, xs] - 1
    rho = p["rho"]
    if rho * len(xs) > p["max_points"]:
        rho = p["max_points"] / len(xs)
    if rho < 1:
        keep = np.random.default_rng(p["seed"]).random(len(xs)) < rho
        xs, ys, lab = xs[keep], ys[keep], lab[keep]
    info = {"points": int(len(xs)), "rho_used": round(rho, 4)}
    n = len(page.areas)
    if len(np.unique(lab)) < 3:
        return regions_from_groups(page, [np.arange(n)]), None, info

    pts = np.c_[xs, ys].astype(np.float64)
    tri = Delaunay(pts, qhull_options="QJ Qbb Qc")   # QJ: joggle, pixel grids are full of co-circular points
    s = tri.simplices
    e = np.concatenate([s[:, [0, 1]], s[:, [1, 2]], s[:, [0, 2]]])
    e = np.sort(e, axis=1)
    e = np.unique(e, axis=0)
    la, lb = lab[e[:, 0]], lab[e[:, 1]]
    diff = la != lb
    e, la, lb = e[diff], la[diff], lb[diff]
    length = np.linalg.norm(pts[e[:, 0]] - pts[e[:, 1]], axis=1)
    i, j = np.minimum(la, lb), np.maximum(la, lb)
    key = i.astype(np.int64) * n + j
    o = np.lexsort((length, key))
    key, length, i, j = key[o], length[o], i[o], j[o]
    first = np.r_[True, key[1:] != key[:-1]]
    i, j, D = i[first], j[first], length[first]                 # one entry per neighbouring pair: min distance
    ar = page.areas.astype(float)
    A = np.maximum(ar[i], ar[j]) / np.maximum(1.0, np.minimum(ar[i], ar[j]))

    T1, T2, v2 = thresholds(D, p["w"], p["t"])
    delete = (D < T1) | (D / T2 + A / p["ta"] < 1)
    groups = union_find_groups(n, np.c_[i[delete], j[delete]])
    info.update({"pairs": int(len(D)), "T1": T1, "T2": round(T2, 2), "v2": v2, "deleted": int(delete.sum())})
    return regions_from_groups(page, groups), None, info
