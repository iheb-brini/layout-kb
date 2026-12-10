#!/usr/bin/env python3
"""Line probability map -> text-line polygons and baselines (E-B3-07). numpy + PIL only.

Written once and used unchanged for both pixel methods (U-Net, connectivity-aware UNet++);
run_one.sh passes the same options to both. kraken predicts polygons and baselines itself and
does not go through this file.

Input per page (written by pixel_train.py): `<id>.png`, the line probability at the working
scale as uint8 (round(255 p)), and `<id>.json` {"scale", "width", "height", "image"}, where
scale = working size / full size.

Algorithm (all distances in working-scale pixels; README "Post-processing"):
  1. binarise: p >= threshold (0.5, the threshold of the UNet++ authors' repository)
  2. connected components, 8-connectivity (`label`, run-length union-find, no scipy needed)
  3. drop components smaller than max(min_area_px, min_area_rel * median component area)
  4. per component: principal axis a by PCA of its pixel coordinates, oriented to point right
     (down for an exactly vertical line); normal n = (-a_y, a_x) points down the page.
     t = coordinate along a, u = along n. The axis is cut into bins of bin_px; per bin the 2 %
     and 98 % quantiles of u give the top (lo) and bottom (hi) of the line.
     polygon  = top envelope (min u - margin) left to right, then bottom envelope (max u + margin)
                right to left
     baseline = lo + frac * (hi - lo) per bin, running median over 3 bins, Douglas-Peucker 1 px.
                frac is calibrated on the k training pages (`calibrate`: where the GT baseline
                sits between the top and bottom of its GT polygon, median over all lines)
  5. merge end-to-end fragments (after Sterzinger et al. 2025, Sec. 5.1: "lines within 50 pixels
     and 15 degrees of each other are merged"): closest baseline endpoints <= merge_dist_px,
     axis angles within merge_angle, overlap along the common axis <= 10 % of the shorter line,
     centroid offset across the axis <= the larger line height; merged lines are recomputed from
     the union of their pixels; repeated until nothing merges
  6. drop lines whose axis length < min_len_px (paper: "segments shorter than 50 pixels")
  7. baseline points ordered right to left (`--direction rtl`, Arabic script) and all
     coordinates scaled to the full-size image (divide by scale)

Subcommands: `lines` (probability maps -> PAGE XML), `calibrate` (training GT -> frac).
"""
import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pagexml  # noqa: E402

DEFAULTS = dict(threshold=0.5, min_area_px=40, min_area_rel=0.05, bin_px=20.0, margin_px=1.0,
                min_len_px=50.0, merge_dist_px=50.0, merge_angle=15.0, frac=0.75, direction="rtl")


# ---------------------------------------------------------------- connected components
def label(mask, connectivity=8):
    """Connected components of a 2-D boolean mask. Returns (labels int32, n); labels 1..n in
    raster order of each component's first run. Runs of each row are joined to overlapping runs
    of the next row (8-connectivity: touching diagonally counts), then union-find on runs with
    vectorised hooking and pointer jumping."""
    m = np.asarray(mask, dtype=bool)
    if m.ndim != 2:
        raise ValueError("label() needs a 2-D mask")
    H, W = m.shape
    out = np.zeros((H, W), np.int32)
    if not m.any():
        return out, 0
    pad = np.zeros((H, W + 2), np.int8)
    pad[:, 1:-1] = m
    d = np.diff(pad, axis=1)
    sr, sc = np.nonzero(d == 1)      # run starts (column of first pixel)
    er, ec = np.nonzero(d == -1)     # run ends (exclusive)
    n = len(sr)
    stride = W + 2
    KS = sr.astype(np.int64) * stride + sc
    KE = er.astype(np.int64) * stride + ec
    rows = sr > 0
    b_idx = np.nonzero(rows)[0]
    base = (sr[b_idx].astype(np.int64) - 1) * stride
    if connectivity == 8:
        lo = np.searchsorted(KE, base + sc[b_idx], side="left")    # first run above with end >= start
        hi = np.searchsorted(KS, base + ec[b_idx], side="right")   # runs above with start <= end
    elif connectivity == 4:
        lo = np.searchsorted(KE, base + sc[b_idx], side="right")   # end > start
        hi = np.searchsorted(KS, base + ec[b_idx], side="left")    # start < end
    else:
        raise ValueError("connectivity must be 4 or 8")
    cnt = np.maximum(hi - lo, 0)
    ea = np.repeat(b_idx, cnt)
    eb = np.repeat(lo, cnt) + (np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt))
    lab = np.arange(n, dtype=np.int64)
    if len(ea):
        while True:
            la, lb = lab[ea], lab[eb]
            if np.array_equal(la, lb):
                break
            mn = np.minimum(la, lb)
            np.minimum.at(lab, la, mn)
            np.minimum.at(lab, lb, mn)
            while True:
                nl = lab[lab]
                if np.array_equal(nl, lab):
                    break
                lab = nl
    _, comp = np.unique(lab, return_inverse=True)
    comp = comp.astype(np.int32) + 1
    lens = ec - sc
    flat_start = sr.astype(np.int64) * W + sc
    tot = int(lens.sum())
    idx = np.repeat(flat_start - (np.cumsum(lens) - lens), lens) + np.arange(tot)
    out.ravel()[idx] = np.repeat(comp, lens)
    return out, int(comp.max())


def component_pixels(lab, n):
    """List of (ys, xs) arrays, one per label 1..n."""
    flat = lab.ravel()
    order = np.argsort(flat, kind="stable")
    counts = np.bincount(flat, minlength=n + 1)
    ends = np.cumsum(counts)
    W = lab.shape[1]
    res = []
    for i in range(1, n + 1):
        sel = order[ends[i - 1]:ends[i]]
        res.append((sel // W, sel % W))
    return res


# ---------------------------------------------------------------- geometry of one line
def _axis(xs, ys):
    cx, cy = xs.mean(), ys.mean()
    if len(xs) < 2:
        return np.array([cx, cy]), np.array([1.0, 0.0]), np.array([0.0, 1.0])
    X = np.stack([xs - cx, ys - cy])
    cov = X @ X.T / len(xs)
    w, v = np.linalg.eigh(cov)
    a = v[:, int(np.argmax(w))]
    if a[0] < 0 or (abs(a[0]) < 1e-12 and a[1] < 0):
        a = -a
    nrm = np.array([-a[1], a[0]])       # image coords (x right, y down): n_y = a_x >= 0
    return np.array([cx, cy]), a, nrm


def _bin_stats(t, u, bin_px):
    tmin, tmax = float(t.min()), float(t.max())
    nb = max(1, int(math.ceil((tmax - tmin) / bin_px)))
    bw = (tmax - tmin) / nb if tmax > tmin else 1.0
    b = np.minimum(nb - 1, ((t - tmin) / bw).astype(np.int64))
    order = np.lexsort((u, b))
    bs, us = b[order], u[order]
    cnt = np.bincount(bs, minlength=nb)
    start = np.cumsum(cnt) - cnt
    ok = cnt > 0
    q = lambda f: us[start[ok] + np.floor(f * (cnt[ok] - 1)).astype(np.int64)]  # noqa: E731
    mids = tmin + (np.arange(nb)[ok] + 0.5) * bw
    return dict(tmin=tmin, tmax=tmax, mid=mids, umin=q(0.0), umax=q(1.0), lo=q(0.02), hi=q(0.98))


def _running_median3(v):
    if len(v) < 3:
        return v.copy()
    p = np.concatenate([v[:1], v, v[-1:]])
    return np.median(np.stack([p[:-2], p[1:-1], p[2:]]), axis=0)


def douglas_peucker(pts, tol):
    pts = np.asarray(pts, float)
    if len(pts) <= 2:
        return pts
    keep = np.zeros(len(pts), bool)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        if j <= i + 1:
            continue
        p0, p1 = pts[i], pts[j]
        seg = p1 - p0
        L = np.hypot(*seg)
        mid = pts[i + 1:j]
        if L < 1e-12:
            dist = np.hypot(*(mid - p0).T)
        else:
            dist = np.abs(seg[0] * (mid[:, 1] - p0[1]) - seg[1] * (mid[:, 0] - p0[0])) / L
        k = int(np.argmax(dist))
        if dist[k] > tol:
            m = i + 1 + k
            keep[m] = True
            stack += [(i, m), (m, j)]
    return pts[keep]


def line_geometry(ys, xs, p):
    """Polygon, baseline (working scale, baseline left to right along the axis) and stats."""
    xs = xs.astype(float); ys = ys.astype(float)
    c, a, nrm = _axis(xs, ys)
    t = (xs - c[0]) * a[0] + (ys - c[1]) * a[1]
    u = (xs - c[0]) * nrm[0] + (ys - c[1]) * nrm[1]
    s = _bin_stats(t, u, p["bin_px"])
    mid = s["mid"]
    ts = np.concatenate([[s["tmin"]], mid, [s["tmax"]]])
    ext = lambda v: np.concatenate([v[:1], v, v[-1:]])  # noqa: E731
    top = ext(s["umin"]) - p["margin_px"]
    bot = ext(s["umax"]) + p["margin_px"]
    lo, hi = _running_median3(ext(s["lo"])), _running_median3(ext(s["hi"]))
    base_u = lo + p["frac"] * (hi - lo)
    to_xy = lambda tt, uu: np.stack([c[0] + tt * a[0] + uu * nrm[0], c[1] + tt * a[1] + uu * nrm[1]], 1)  # noqa: E731
    poly = np.concatenate([to_xy(ts, top), to_xy(ts[::-1], bot[::-1])])
    base = douglas_peucker(to_xy(ts, base_u), 1.0)
    return dict(polygon=poly, baseline=base, center=c, axis=a, normal=nrm, length=s["tmax"] - s["tmin"],
                height=float(np.median(hi - lo)) if len(hi) else 0.0, xs=xs, ys=ys)


# ---------------------------------------------------------------- merging fragments
def _angle(a):
    return math.degrees(math.atan2(a[1], a[0]))


def _mergeable(g1, g2, p):
    d = abs(_angle(g1["axis"]) - _angle(g2["axis"])) % 180.0
    if min(d, 180.0 - d) > p["merge_angle"]:
        return None
    e1, e2 = g1["baseline"][[0, -1]], g2["baseline"][[0, -1]]
    dist = min(np.hypot(*(x - y)) for x in e1 for y in e2)
    if dist > p["merge_dist_px"]:
        return None
    am = g1["axis"] + (g2["axis"] if np.dot(g1["axis"], g2["axis"]) >= 0 else -g2["axis"])
    am = am / (np.hypot(*am) or 1.0)
    nm = np.array([-am[1], am[0]])
    i1 = ((g1["xs"] * am[0] + g1["ys"] * am[1]).min(), (g1["xs"] * am[0] + g1["ys"] * am[1]).max())
    i2 = ((g2["xs"] * am[0] + g2["ys"] * am[1]).min(), (g2["xs"] * am[0] + g2["ys"] * am[1]).max())
    overlap = min(i1[1], i2[1]) - max(i1[0], i2[0])
    if overlap > 0.1 * min(i1[1] - i1[0], i2[1] - i2[0]):
        return None
    off = abs(float(np.dot(g1["center"] - g2["center"], nm)))
    if off > max(g1["height"], g2["height"], 1.0):
        return None
    return dist


def merge_fragments(geoms, p):
    geoms = list(geoms)
    merged = 0
    while len(geoms) > 1:
        best = None
        for i in range(len(geoms)):
            for j in range(i + 1, len(geoms)):
                d = _mergeable(geoms[i], geoms[j], p)
                if d is not None and (best is None or d < best[0]):
                    best = (d, i, j)
        if best is None:
            break
        _, i, j = best
        g = line_geometry(np.concatenate([geoms[i]["ys"], geoms[j]["ys"]]),
                          np.concatenate([geoms[i]["xs"], geoms[j]["xs"]]), p)
        geoms = [x for k, x in enumerate(geoms) if k not in (i, j)] + [g]
        merged += 1
    return geoms, merged


# ---------------------------------------------------------------- page level
def extract_lines(prob, scale=1.0, width=None, height=None, **kw):
    """prob: 2-D array in [0, 1] (or bool) at working scale. Returns (lines, stats); line
    coordinates are full-image pixels (divided by `scale`), baselines ordered by `direction`."""
    p = dict(DEFAULTS); p.update({k: v for k, v in kw.items() if v is not None})
    mask = np.asarray(prob) >= p["threshold"] if np.asarray(prob).dtype != bool else np.asarray(prob)
    lab, n = label(mask, 8)
    stats = {"components": n}
    if n == 0:
        stats.update(kept_area=0, merged=0, dropped_short=0, lines=0)
        return [], stats
    areas = np.bincount(lab.ravel(), minlength=n + 1)[1:]
    min_area = max(p["min_area_px"], p["min_area_rel"] * float(np.median(areas)))
    pix = component_pixels(lab, n)
    geoms = [line_geometry(ys, xs, p) for (ys, xs), ar in zip(pix, areas) if ar >= min_area]
    stats["kept_area"] = len(geoms)
    merged = 0
    if p["merge_dist_px"] > 0:
        geoms, merged = merge_fragments(geoms, p)
    stats["merged"] = merged
    long_ = [g for g in geoms if g["length"] >= p["min_len_px"]]
    stats["dropped_short"] = len(geoms) - len(long_)
    W = width if width is not None else mask.shape[1] / scale
    H = height if height is not None else mask.shape[0] / scale
    lines = []
    for g in sorted(long_, key=lambda g: (g["center"][1], g["center"][0])):
        poly = g["polygon"] / scale
        base = g["baseline"] / scale
        poly[:, 0] = np.clip(poly[:, 0], 0, W - 1); poly[:, 1] = np.clip(poly[:, 1], 0, H - 1)
        base[:, 0] = np.clip(base[:, 0], 0, W - 1); base[:, 1] = np.clip(base[:, 1], 0, H - 1)
        if p["direction"] == "rtl":
            base = base[::-1]
        lines.append({"polygon": [tuple(map(float, q)) for q in poly],
                      "baseline": [tuple(map(float, q)) for q in base]})
    stats["lines"] = len(lines)
    return lines, stats


# ---------------------------------------------------------------- calibration of frac
def _ray_hits(p, nrm, poly):
    q0 = np.asarray(poly, float)
    q1 = np.roll(q0, -1, axis=0)
    e = q1 - q0
    den = nrm[0] * (-e[:, 1]) - nrm[1] * (-e[:, 0])
    ok = np.abs(den) > 1e-12
    rhs = q0 - p
    s = (rhs[:, 0] * (-e[:, 1]) - rhs[:, 1] * (-e[:, 0]))
    r = (nrm[0] * rhs[:, 1] - nrm[1] * rhs[:, 0])
    s = np.where(ok, s / np.where(ok, den, 1), np.nan)
    r = np.where(ok, r / np.where(ok, den, 1), np.nan)
    good = ok & (r >= 0) & (r <= 1)
    return s[good]


def baseline_fractions(polygon, baseline):
    """Position of the baseline between top (0) and bottom (1) of its polygon, measured along the
    normal of the baseline's chord at every baseline vertex and segment midpoint."""
    b = np.asarray(baseline, float)
    if len(b) < 2 or len(polygon) < 3:
        return []
    a = b[-1] - b[0]
    L = np.hypot(*a)
    if L < 1e-9:
        return []
    a = a / L
    if a[0] < 0 or (abs(a[0]) < 1e-12 and a[1] < 0):
        a = -a
    nrm = np.array([-a[1], a[0]])
    pts = np.concatenate([b, (b[:-1] + b[1:]) / 2])
    out = []
    for p in pts:
        s = _ray_hits(p, nrm, polygon)
        up, down = s[s < 0], s[s > 0]
        if len(up) and len(down):
            su, sd = up.max(), down.min()
            out.append(float(-su / (sd - su)))
    return out


def cmd_calibrate(a):
    fr, n_lines, used = [], 0, 0
    for pid in pagexml.read_ids(a.ids):
        for ln in pagexml.read_page(Path(a.gt_dir) / f"{pid}.xml")["lines"]:
            n_lines += 1
            f = baseline_fractions(ln["polygon"], ln["baseline"])
            if f:
                used += 1
                fr.append(float(np.median(f)))
    if fr:
        frac = float(np.clip(np.median(fr), 0.3, 1.0))
        src = "median over training lines"
    else:
        frac = DEFAULTS["frac"]
        src = "default (no training line had both a polygon and a baseline inside it)"
    out = {"frac": frac, "source": src, "lines_total": n_lines, "lines_used": used,
           "per_line_quartiles": [float(np.percentile(fr, q)) for q in (25, 50, 75)] if fr else None}
    Path(a.out).write_text(json.dumps(out, indent=1))
    print(json.dumps(out))
    return 0


def params_from_args(a):
    p = {k: getattr(a, k) for k in DEFAULTS if getattr(a, k, None) is not None}
    if getattr(a, "calib", None):
        p["frac"] = float(json.loads(Path(a.calib).read_text())["frac"])
    if getattr(a, "no_merge", False):
        p["merge_dist_px"] = 0.0
    return p


def cmd_lines(a):
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    p = params_from_args(a)
    out = Path(a.out_dir); out.mkdir(parents=True, exist_ok=True)
    ids = pagexml.read_ids(a.ids)
    tot = {"pages": 0, "missing": [], "lines": 0, "components": 0, "merged": 0, "dropped_short": 0}
    for pid in ids:
        png, side = Path(a.prob_dir) / f"{pid}.png", Path(a.prob_dir) / f"{pid}.json"
        if not png.is_file() or not side.is_file():
            tot["missing"].append(pid)
            continue
        meta = json.loads(side.read_text())
        with Image.open(png) as im:
            prob = np.asarray(im.convert("L"), dtype=np.float32) / 255.0
        lines, st = extract_lines(prob, meta["scale"], meta["width"], meta["height"], **p)
        pagexml.write_page(out / f"{pid}.xml", meta["image"], meta["width"], meta["height"], lines,
                           creator="E-B3-07 postprocess.py")
        tot["pages"] += 1
        for k in ("lines", "components", "merged", "dropped_short"):
            tot[k] += st[k]
    tot["params"] = p
    Path(out / "_postprocess_summary.json").write_text(json.dumps(tot, indent=1))
    print(json.dumps({k: v for k, v in tot.items() if k != "missing"} | {"missing": len(tot["missing"])}))
    return 0 if not tot["missing"] else 1


def add_params(p):
    p.add_argument("--threshold", type=float)
    p.add_argument("--min-area-px", dest="min_area_px", type=float)
    p.add_argument("--min-area-rel", dest="min_area_rel", type=float)
    p.add_argument("--bin-px", dest="bin_px", type=float)
    p.add_argument("--margin-px", dest="margin_px", type=float)
    p.add_argument("--min-len-px", dest="min_len_px", type=float)
    p.add_argument("--merge-dist-px", dest="merge_dist_px", type=float)
    p.add_argument("--merge-angle", dest="merge_angle", type=float)
    p.add_argument("--direction", choices=["rtl", "ltr"])
    p.add_argument("--no-merge", action="store_true")
    p.add_argument("--calib", help="calib.json from `calibrate` (sets frac)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("lines")
    p.add_argument("--prob-dir", required=True); p.add_argument("--ids", required=True)
    p.add_argument("--out-dir", required=True)
    add_params(p)
    p = sp.add_parser("calibrate")
    p.add_argument("--gt-dir", required=True); p.add_argument("--ids", required=True)
    p.add_argument("--out", required=True)
    a = ap.parse_args()
    return {"lines": cmd_lines, "calibrate": cmd_calibrate}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
