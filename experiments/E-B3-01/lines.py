"""Three classical (no learning) text-line finders and one baseline rule, for cBAD 2017.

All three work on one *zone* at a time: the whole page (Track B, and Track A without regions) or one
ground-truth TextRegion (Track A with regions given, the competition's Track A setting). A zone is a
set of connected components of the page's binary image, taken from experiments/E-B0-01/common.py
(Sauvola binarisation, 8-connected components, specks and page frames removed, character height h).

Components taller than 3 h or wider than 15 h are set aside before every method (pictures, rules,
stains, page edges), the same rule as E-B0-01's Docstrum. Each method returns *lines*, each a group of
component indices. A line's polygon is the convex hull of its members' boxes, and its baseline comes
from that polygon by the rule polygon_lower_quarter_v1 (experiments/shared/arabic_lines/alines.py,
README "Derived geometry", the rule E-B3-06 used for polygon-only methods). Lines shorter than
MIN_LEN_H * h along their axis, or whose baseline chord is more than MAX_TILT_DEG off horizontal (a
single tall component gives a vertical "line" under the rule's PCA axis), are dropped (one rule for all
methods).

Methods
- pp (projection profile): deskew the zone by the angle in [-5, 5] deg (0.5 deg steps) that maximises
  the variance of the horizontal ink profile; smooth the profile (Gaussian, sigma 0.25 h); peaks at
  least 0.75 h apart and at least 5 % of the highest peak are lines, band limits are the profile
  minima between neighbouring peaks; components go to the band of their (rotated) centroid; a band is
  cut where the horizontal gap between neighbouring members exceeds GAP_H * h (columns, marginalia).
- docstrum: E-B0-01's Docstrum (O'Gorman 1993) unchanged; its text lines (transitive closure of
  along-line nearest-neighbour pairs closer than f_t * d_w) are used, its blocks are not.
- rlsa: horizontal run-length smoothing (Wong et al. 1982, horizontal pass only) of the zone's ink with
  C = C_H * h, then a morphological opening with a 1 x h horizontal element, which removes thin vertical
  bridges (ascenders and descenders touching the next line) and keeps the smeared line bodies; each
  connected component of the result at least h wide is a line core; every ink component joins the
  core it overlaps most; components that overlap no core are left out.
"""
from __future__ import annotations

import sys
from pathlib import Path

import cv2
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "E-B0-01"))
sys.path.insert(0, str(HERE.parent / "shared" / "arabic_lines"))
import common as C          # noqa: E402  E-B0-01 shared preprocessing
import docstrum             # noqa: E402  E-B0-01 Docstrum
from rlsa import smear_rows  # noqa: E402  E-B0-01 run-length smoothing of rows
from alines import baseline_from_polygon  # noqa: E402  rule polygon_lower_quarter_v1

LARGE_H, LARGE_W_H = 3.0, 15.0     # as docstrum.PARAMS large_h, large_w_h
MIN_LEN_H = 1.5                    # drop lines shorter than this many h along their axis
MAX_TILT_DEG = 30.0                # drop lines whose baseline chord is steeper than this
PP = {"angles_deg": (-5.0, 5.0, 0.5), "sigma_h": 0.25, "peak_dist_h": 0.75, "peak_rel": 0.05, "gap_h": 8.0}
RL = {"c_h": 3.0, "open_w_h": 1.0, "min_core_w_h": 1.0}
DS = {"f_t": 8.0}                  # overrides of docstrum.PARAMS (E-B0-01 default f_t 3.0)


class Zone:
    """Components of one zone: indices into the page's component arrays, minus large ones."""

    def __init__(self, page: C.Page, idx: np.ndarray):
        b = page.boxes[idx]
        hts, wds = b[:, 3] - b[:, 1], b[:, 2] - b[:, 0]
        small = (hts <= LARGE_H * page.h) & (wds <= LARGE_W_H * page.h)
        self.page = page
        self.idx = np.asarray(idx)[small]
        self.n_large = int((~small).sum())

    def crop(self):
        """(ink crop of member components only, x0, y0, local label map of members or 0)."""
        p, idx = self.page, self.idx
        b = p.boxes[idx]
        x0, y0 = int(b[:, 0].min()), int(b[:, 1].min())
        x1, y1 = int(b[:, 2].max()), int(b[:, 3].max())
        lab = p.labels[y0:y1, x0:x1]
        lut = np.zeros(len(p.areas) + 1, np.int32)
        lut[idx + 1] = np.arange(1, len(idx) + 1)       # page label i+1 -> local id 1..m
        loc = lut[lab]
        return (loc > 0).astype(np.uint8), x0, y0, loc


def _hull(page, members):
    return C.hull_polygon(C.components_box_corners(page, members))


def _finish(page, groups):
    """groups of page component indices -> list of {polygon, baseline} (page coordinates)."""
    return _finish_polys(page, [_hull(page, np.asarray(g)) for g in groups if len(g)])


def _finish_polys(page, polys):
    """line polygons -> list of {polygon, baseline}; rule polygon_lower_quarter_v1, then MIN_LEN_H, MAX_TILT_DEG."""
    out = []
    for poly in polys:
        bl = baseline_from_polygon(poly)
        if len(bl) < 2:
            continue
        dx, dy = np.asarray(bl[-1]) - np.asarray(bl[0])
        if float(np.hypot(dx, dy)) < MIN_LEN_H * page.h:
            continue
        if abs(np.degrees(np.arctan2(abs(dy), abs(dx)))) > MAX_TILT_DEG:
            continue
        out.append({"polygon": [[int(x), int(y)] for x, y in poly],
                    "baseline": [[round(x, 1), round(y, 1)] for x, y in bl]})
    return out


# ------------------------------------------------------------------ projection profile
def lines_pp(zone: Zone, params: dict | None = None):
    p = {**PP, **(params or {})}
    page, idx = zone.page, zone.idx
    if len(idx) == 0:
        return [], {}
    h = page.h
    ink, x0, y0, _ = zone.crop()
    H, W = ink.shape
    # skew search on a reduced copy (longer side <= 800 px)
    f = min(1.0, 800.0 / max(H, W))
    small = cv2.resize(ink * 255, (max(1, int(W * f)), max(1, int(H * f))), interpolation=cv2.INTER_AREA)
    a0, a1, st = p["angles_deg"]
    best, best_v = 0.0, -1.0
    cs = (small.shape[1] / 2, small.shape[0] / 2)
    for a in np.arange(a0, a1 + 1e-9, st):
        M = cv2.getRotationMatrix2D(cs, float(a), 1.0)
        r = cv2.warpAffine(small, M, (small.shape[1], small.shape[0]), flags=cv2.INTER_NEAREST)
        v = float(np.var(r.sum(1, dtype=np.float64)))
        if v > best_v:
            best, best_v = float(a), v
    # rotate component centroids and box corners with the same angle (about the crop centre)
    M = cv2.getRotationMatrix2D((W / 2, H / 2), best, 1.0)
    # profile of the rotated full-resolution crop; the canvas grows so nothing is cut
    cos, sin = abs(M[0, 0]), abs(M[0, 1])
    nW, nH = int(W * cos + H * sin) + 2, int(W * sin + H * cos) + 2
    M[0, 2] += nW / 2 - W / 2
    M[1, 2] += nH / 2 - H / 2
    rot = cv2.warpAffine(ink, M, (nW, nH), flags=cv2.INTER_NEAREST)
    prof = gaussian_filter1d(rot.sum(1).astype(np.float64), max(1.0, p["sigma_h"] * h))
    if prof.max() <= 0:
        return [], {"skew_deg": best}
    peaks, _ = find_peaks(prof, distance=max(2, int(p["peak_dist_h"] * h)), height=p["peak_rel"] * prof.max())
    if len(peaks) == 0:
        peaks = np.array([int(np.argmax(prof))])
    cuts = [int(peaks[i] + np.argmin(prof[peaks[i]:peaks[i + 1] + 1])) for i in range(len(peaks) - 1)]
    cen = page.centroids[idx] - [x0, y0]
    rc = np.c_[cen, np.ones(len(cen))] @ M.T                 # rotated centroids (x', y')
    band = np.searchsorted(np.asarray(cuts), rc[:, 1])
    # rotated horizontal extent of each component: rotate its four box corners
    b = page.boxes[idx] - [x0, y0, x0, y0]
    xs = []
    for cx, cy in ((0, 1), (2, 1), (2, 3), (0, 3)):
        pts = np.c_[b[:, cx], b[:, cy], np.ones(len(b))] @ M.T
        xs.append(pts[:, 0])
    xs = np.stack(xs, 1)
    xl, xr = xs.min(1), xs.max(1)
    groups = []
    for k in np.unique(band):
        m = np.flatnonzero(band == k)
        o = m[np.argsort(xl[m], kind="stable")]
        reach = np.maximum.accumulate(xr[o])
        gaps = xl[o][1:] - reach[:-1]
        split = np.flatnonzero(gaps > p["gap_h"] * h) + 1
        for seg in np.split(o, split):
            groups.append(idx[seg])
    return _finish(page, groups), {"skew_deg": best, "peaks": int(len(peaks))}


# ------------------------------------------------------------------ docstrum (E-B0-01)
def lines_docstrum(zone: Zone, params: dict | None = None):
    """E-B0-01 docstrum.segment() unchanged; its line polygons (hull of the line's member boxes, the
    same polygon _finish builds) go through the same baseline rule. Zones with fewer than k + 1
    components, where segment() finds no lines, become one line (our rule)."""
    page, idx = zone.page, zone.idx
    p = {**DS, **(params or {})}
    if len(idx) < docstrum.PARAMS["k"] + 1:
        return _finish(page, [idx] if len(idx) else []), {"fallback_one_line": True}
    sub = C.Page(page.name, page.gray, page.ink, page.labels, page.boxes[idx], page.areas[idx],
                 page.centroids[idx], page.h)
    _, out_lines, info = docstrum.segment(sub, p)
    return _finish_polys(page, [ln["polygon"] for ln in out_lines]), \
        {k: info.get(k) for k in ("skew_deg", "d_within", "d_between", "text_lines")}


# ------------------------------------------------------------------ RLSA line finder
def lines_rlsa(zone: Zone, params: dict | None = None):
    p = {**RL, **(params or {})}
    page, idx = zone.page, zone.idx
    if len(idx) == 0:
        return [], {}
    h = page.h
    ink, x0, y0, loc = zone.crop()
    sm = smear_rows(ink, p["c_h"] * h)
    kw = max(3, int(round(p["open_w_h"] * h)))
    core = cv2.morphologyEx(sm, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (kw, 1)))
    n, cl, st, _ = cv2.connectedComponentsWithStats(core, connectivity=8)
    keep = np.zeros(n, bool)
    keep[1:] = st[1:, cv2.CC_STAT_WIDTH] >= p["min_core_w_h"] * h
    cl = np.where(keep[cl], cl, 0)
    on = (loc > 0) & (cl > 0)
    if not on.any():
        return [], {"cores": 0}
    pair = loc[on].astype(np.int64) * (n + 1) + cl[on]
    u, cnt = np.unique(pair, return_counts=True)
    comp, cor = u // (n + 1), u % (n + 1)
    # for each component the core with the largest overlap
    o = np.lexsort((-cnt, comp))
    first = np.r_[True, comp[o][1:] != comp[o][:-1]]
    comp_best, core_best = comp[o][first], cor[o][first]
    groups = [idx[comp_best[core_best == c] - 1] for c in np.unique(core_best)]
    return _finish(page, groups), {"cores": int(keep.sum()), "unassigned": int(len(idx) - len(comp_best))}


METHODS = {"pp": lines_pp, "docstrum": lines_docstrum, "rlsa": lines_rlsa}
