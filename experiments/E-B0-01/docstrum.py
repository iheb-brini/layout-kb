"""Docstrum (O'Gorman 1993, "The document spectrum for page layout analysis", IEEE PAMI 15(11)).

1. Components of character size are kept; larger ones (pictures, rules, frames, big initials) are
   returned as their own regions of kind "large".
2. For every component, its K nearest neighbours by centroid distance. Each pair gives a distance
   and an angle: together, the document spectrum.
3. Skew = peak of the angle histogram. Within-line spacing d_w = peak of the distance histogram
   of pairs within ANGLE_TOL of the skew; between-line spacing d_b = peak for pairs within
   ANGLE_TOL of the perpendicular.
4. Text lines: transitive closure of neighbour pairs within ANGLE_TOL of the skew and closer
   than F_T * d_w. Each line gets a least-squares fit through its centroids.
5. Blocks: two lines join when their directions differ by less than ANGLE_TOL, the distance
   between them, perpendicular to the line direction, is below F_PA * d_b, and they overlap
   along the line direction or the gap between their ends is below F_PE * d_w.

K = 5 and the use of +-30 degree sectors are from O'Gorman as commonly described. F_T, F_PA, F_PE
are our reading of the paper's factors; the paper itself (not open) was not read for this
experiment: UNVERIFIED. Distances are in pixels from the page; histograms use 1 px bins and the
angle histogram 1 degree bins, both smoothed over 5 bins.
"""
from __future__ import annotations

import numpy as np
from scipy.spatial import cKDTree

from common import Page, components_box_corners, hull_polygon, region, union_find_groups

PARAMS = {"k": 5, "angle_tol_deg": 30.0, "f_t": 3.0, "f_pa": 1.3, "f_pe": 3.0, "large_h": 3.0, "large_w_h": 15.0}


def _peak(values: np.ndarray, lo: float = 0.0) -> float:
    v = values[values >= lo]
    if len(v) == 0:
        return float("nan")
    hist = np.bincount(np.round(v).astype(np.int64))
    hist = np.convolve(hist, np.ones(5) / 5, mode="same")
    return float(np.argmax(hist))


def segment(page: Page, params: dict | None = None):
    p = {**PARAMS, **(params or {})}
    b = page.boxes
    hts, wds = b[:, 3] - b[:, 1], b[:, 2] - b[:, 0]
    large = (hts > p["large_h"] * page.h) | (wds > p["large_w_h"] * page.h)
    small_idx = np.flatnonzero(~large)
    regions = []
    info = {"large_components": int(large.sum()), "text_components": int(len(small_idx))}
    if len(small_idx) < p["k"] + 1:
        for i in np.flatnonzero(large):
            regions.append(region("large", hull_polygon(components_box_corners(page, np.array([i]))), np.array([i])))
        return regions, [], info

    c = page.centroids[small_idx]
    tree = cKDTree(c)
    dist, nb = tree.query(c, k=p["k"] + 1)
    dist, nb = dist[:, 1:], nb[:, 1:]
    src = np.repeat(np.arange(len(c)), p["k"])
    dst = nb.ravel()
    d = dist.ravel()
    ok = np.isfinite(d) & (dst < len(c))
    src, dst, d = src[ok], dst[ok], d[ok]
    vec = c[dst] - c[src]
    ang = np.degrees(np.arctan2(vec[:, 1], vec[:, 0])) % 180.0        # 0 = horizontal, image y down

    # skew: peak of the angle histogram, angles near 0 and near 180 are the same direction
    hist = np.bincount(np.round(ang).astype(np.int64) % 180, minlength=180).astype(float)
    hist = np.convolve(np.r_[hist[-2:], hist, hist[:2]], np.ones(5) / 5, mode="same")[2:-2]
    skew = float(np.argmax(hist))
    if skew > 90:
        skew -= 180.0
    tol = p["angle_tol_deg"]

    def near(a, target):
        diff = (a - target + 90.0) % 180.0 - 90.0
        return np.abs(diff) <= tol

    along = near(ang, skew)
    across = near(ang, skew + 90.0)
    d_w = _peak(d[along], lo=1.0)
    d_b = _peak(d[across], lo=1.0)
    if not np.isfinite(d_w):
        d_w = page.h
    if not np.isfinite(d_b):
        d_b = 2 * page.h
    info.update({"skew_deg": round(skew, 1), "d_within": d_w, "d_between": d_b})

    link = along & (d <= p["f_t"] * d_w)
    groups = union_find_groups(len(c), np.c_[src[link], dst[link]])

    t = np.radians(skew)
    u_dir = np.array([np.cos(t), np.sin(t)])
    v_dir = np.array([-np.sin(t), np.cos(t)])
    lines = []
    for g in groups:
        members = small_idx[g]
        corners = components_box_corners(page, members)
        u = corners @ u_dir
        cc = page.centroids[members]
        cu, cv = cc @ u_dir, cc @ v_dir
        if len(g) >= 2 and np.ptp(cu) > 0:
            slope = np.polyfit(cu, cv, 1)[0]
        else:
            slope = 0.0
        mid_u = (u.min() + u.max()) / 2
        v_mid = float(np.mean(cv) + slope * (mid_u - np.mean(cu)))
        lines.append({"members": members, "u0": float(u.min()), "u1": float(u.max()), "v": v_mid,
                      "angle": skew + float(np.degrees(np.arctan(slope)))})

    # blocks from lines
    order = np.argsort([ln["v"] for ln in lines])
    vs = np.array([lines[i]["v"] for i in order])
    pairs = []
    for a_pos, a in enumerate(order):
        la = lines[a]
        hi = np.searchsorted(vs, la["v"] + p["f_pa"] * d_b, side="right")
        for b_pos in range(a_pos + 1, hi):
            lb = lines[order[b_pos]]
            if abs(((la["angle"] - lb["angle"]) + 90) % 180 - 90) > tol:
                continue
            gap = max(la["u0"], lb["u0"]) - min(la["u1"], lb["u1"])
            if gap <= p["f_pe"] * d_w:
                pairs.append((a, order[b_pos]))
    blocks = union_find_groups(len(lines), np.array(pairs).reshape(-1, 2))

    out_lines = []
    for bi, bl in enumerate(blocks):
        members = np.concatenate([lines[i]["members"] for i in bl])
        regions.append(region("block", hull_polygon(components_box_corners(page, members)), members,
                              lines=int(len(bl))))
        for i in bl:
            out_lines.append({"region": len(regions) - 1,
                              "polygon": hull_polygon(components_box_corners(page, lines[i]["members"]))})
    for i in np.flatnonzero(large):
        regions.append(region("large", hull_polygon(components_box_corners(page, np.array([i]))), np.array([i])))
    info["text_lines"] = len(lines)
    return regions, out_lines, info
