#!/usr/bin/env python3
"""Shared geometry and PAGE XML helpers for the Arabic-script text-line layer.

Used by prepare.py, score.py (this folder) and the E-B3-06 / E-B3-07 packs.
Needs only the standard library, numpy and Pillow.

Every rule that changes a number is versioned (RULES below) and documented in README.md
("Derived geometry" and "Difficulty tags"). Change a rule -> bump its version string.
"""
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

PAGE_NS = "http://schema.primaresearch.org/PAGE/gts/pagecontent/2019-07-15"

RULES = {
    "baseline_from_polygon": "polygon_lower_quarter_v1",
    "polygon_from_baseline": "baseline_band_v1",
    "touching": "neighbour_pairs_k2_v1",
    "curvature": "mean_chord_deviation_v1",
    "orientation_spread": "axial_circular_std_v1",
    "marginal": "main_block_v1",
}

# Fixed bucket thresholds (our choice, not calibrated on data; README "Difficulty tags").
# value < low_max -> low; low_max <= value < high_min -> mid; value >= high_min -> high.
THRESHOLDS = {
    "line_density": (6.0, 12.0),          # lines per 1000 px of page height
    "touching_rate": (0.10, 0.30),        # share of neighbour pairs that touch or overlap
    "curvature": (0.005, 0.02),           # mean |deviation from chord| / chord length
    "orientation_spread": (3.0, 10.0),    # degrees
    "marginal_share": (0.05, 0.20),       # share of lines outside the main block
}
TAGS = tuple(THRESHOLDS)


# ------------------------------------------------------------------ points
def parse_points(s):
    """PAGE 'x,y x,y ...' or ALTO 'x y x y ...' -> list of (float, float)."""
    if not s:
        return []
    s = s.strip()
    if "," in s:
        pts = []
        for tok in s.split():
            if "," not in tok:
                continue
            x, y = tok.split(",")[:2]
            pts.append((float(x), float(y)))
        return pts
    nums = [float(t) for t in s.split()]
    return [(nums[i], nums[i + 1]) for i in range(0, len(nums) - 1, 2)]


def fmt_points(pts):
    return " ".join(f"{int(round(x))},{int(round(y))}" for x, y in pts)


def local(tag):
    return tag.rsplit("}", 1)[-1]


# ------------------------------------------------------------------ PAGE XML I/O
def read_page(path):
    """Read a PAGE XML file (any PAGE namespace version) into a dict.

    Returns {"width", "height", "image", "lines": [{"id", "polygon", "baseline",
    "region_type", "custom"}]}. polygon/baseline are lists of (x, y) or [] if absent.
    """
    root = ET.parse(path).getroot()
    page = next((e for e in root.iter() if local(e.tag) == "Page"), None)
    if page is None:
        raise ValueError(f"{path}: no Page element")
    out = {"width": int(float(page.get("imageWidth", 0) or 0)),
           "height": int(float(page.get("imageHeight", 0) or 0)),
           "image": page.get("imageFilename", ""), "lines": []}

    def walk(el, rtype):
        for ch in el:
            t = local(ch.tag)
            if t == "TextRegion":
                walk(ch, ch.get("type") or _custom_type(ch.get("custom")) or rtype)
            elif t == "TextLine":
                poly, bl = [], []
                for g in ch:
                    gt = local(g.tag)
                    if gt == "Coords":
                        poly = parse_points(g.get("points"))
                        if not poly:  # PAGE 2009 style <Point x= y=/>
                            poly = [(float(p.get("x")), float(p.get("y"))) for p in g if local(p.tag) == "Point"]
                    elif gt == "Baseline":
                        bl = parse_points(g.get("points"))
                out["lines"].append({"id": ch.get("id", f"l{len(out['lines'])}"), "polygon": poly,
                                     "baseline": bl, "region_type": rtype or "",
                                     "custom": ch.get("custom", "") or ""})
            elif t in ("TableRegion", "Page", "TextRegionGroup") or len(ch):
                walk(ch, rtype)
    walk(page, "")
    return out


def _custom_type(custom):
    m = re.search(r"structure\s*\{[^}]*type:([^;}]+)", custom or "")
    return m.group(1).strip() if m else None


def read_alto(path):
    """Read ALTO v4 (eScriptorium export): TextLine BASELINE + Shape/Polygon, block type from TAGREFS."""
    root = ET.parse(path).getroot()
    tags = {e.get("ID"): (e.get("LABEL") or "") for e in root.iter() if local(e.tag) == "OtherTag"}
    page = next((e for e in root.iter() if local(e.tag) == "Page"), None)
    fname = next((e.text for e in root.iter() if local(e.tag) == "fileName"), "") or ""
    out = {"width": int(float(page.get("WIDTH", 0))) if page is not None else 0,
           "height": int(float(page.get("HEIGHT", 0))) if page is not None else 0,
           "image": fname.strip(), "lines": []}
    for blk in root.iter():
        if local(blk.tag) != "TextBlock":
            continue
        btype = " ".join(tags.get(t, "") for t in (blk.get("TAGREFS") or "").split())
        for ln in blk.iter():
            if local(ln.tag) != "TextLine":
                continue
            poly = []
            for sh in ln:
                if local(sh.tag) == "Shape":
                    for p in sh:
                        if local(p.tag) == "Polygon":
                            poly = parse_points(p.get("POINTS"))
            ltype = " ".join(tags.get(t, "") for t in (ln.get("TAGREFS") or "").split())
            out["lines"].append({"id": ln.get("ID", f"l{len(out['lines'])}"), "polygon": poly,
                                 "baseline": parse_points(ln.get("BASELINE")),
                                 "region_type": btype, "line_type": ltype, "custom": ""})
    return out


def write_page(path, image_name, width, height, lines, creator="arabic_lines"):
    """Write PAGE 2019-07-15 with one TextRegion per line group.

    lines: dicts with polygon, baseline, and optional 'marginal' (bool), 'derived' (dict
    e.g. {"baseline": RULES[...]}). Lines without a polygon get none written only if they
    also have no baseline (dropped); a polygon is required by the schema, so callers derive one.
    """
    ET.register_namespace("", PAGE_NS)
    q = lambda t: f"{{{PAGE_NS}}}{t}"  # noqa: E731
    root = ET.Element(q("PcGts"))
    md = ET.SubElement(root, q("Metadata"))
    ET.SubElement(md, q("Creator")).text = creator
    ET.SubElement(md, q("Created")).text = "1970-01-01T00:00:00"
    ET.SubElement(md, q("LastChange")).text = "1970-01-01T00:00:00"
    page = ET.SubElement(root, q("Page"), imageFilename=image_name,
                         imageWidth=str(int(width)), imageHeight=str(int(height)))
    groups = [("r_main", "paragraph", [l for l in lines if not l.get("marginal")]),
              ("r_marginal", "marginalia", [l for l in lines if l.get("marginal")])]
    n = 0
    for rid, rtype, ls in groups:
        ls = [l for l in ls if len(l.get("polygon") or []) >= 3]
        if not ls:
            continue
        allp = np.array([p for l in ls for p in l["polygon"]], dtype=float)
        x0, y0 = allp.min(0)
        x1, y1 = allp.max(0)
        reg = ET.SubElement(page, q("TextRegion"), id=rid, type=rtype)
        ET.SubElement(reg, q("Coords"), points=fmt_points([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]))
        for l in ls:
            attrs = {"id": l.get("id") or f"l{n}"}
            custom = []
            if l.get("marginal"):
                custom.append("structure {type:marginal;}")
            if l.get("derived"):
                custom.append("derived {" + "".join(f"{k}:{v};" for k, v in sorted(l["derived"].items())) + "}")
            if custom:
                attrs["custom"] = " ".join(custom)
            tl = ET.SubElement(reg, q("TextLine"), **attrs)
            ET.SubElement(tl, q("Coords"), points=fmt_points(l["polygon"]))
            if len(l.get("baseline") or []) >= 2:
                ET.SubElement(tl, q("Baseline"), points=fmt_points(l["baseline"]))
            n += 1
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)
    return n


def derived_fields(custom):
    m = re.search(r"derived\s*\{([^}]*)\}", custom or "")
    if not m:
        return {}
    return dict(kv.split(":", 1) for kv in m.group(1).split(";") if ":" in kv)


def is_marginal_custom(custom):
    return "structure {type:marginal;}" in (custom or "")


# ------------------------------------------------------------------ rasterisation
class LineMask:
    """A line polygon rasterised in its own bounding box (Pillow polygon fill, outline included)."""

    __slots__ = ("x0", "y0", "mask", "area")

    def __init__(self, polygon):
        pts = np.asarray(polygon, dtype=float)
        if len(pts) < 3:
            self.x0 = self.y0 = 0
            self.mask = np.zeros((0, 0), bool)
            self.area = 0
            return
        x0, y0 = np.floor(pts.min(0)).astype(int)
        x1, y1 = np.ceil(pts.max(0)).astype(int)
        w, h = int(x1 - x0 + 1), int(y1 - y0 + 1)
        im = Image.new("L", (w, h), 0)
        ImageDraw.Draw(im).polygon([(float(x - x0), float(y - y0)) for x, y in pts], fill=1, outline=1)
        self.x0, self.y0 = int(x0), int(y0)
        self.mask = np.asarray(im, dtype=bool)
        self.area = int(self.mask.sum())

    @property
    def box(self):
        h, w = self.mask.shape
        return self.x0, self.y0, self.x0 + w, self.y0 + h


def intersection(a, b, dilate=0):
    """Pixel count of a ∩ b (b dilated by `dilate` px with a square element if > 0)."""
    if a.area == 0 or b.area == 0:
        return 0
    ax0, ay0, ax1, ay1 = a.box
    bx0, by0, bx1, by1 = b.box
    bx0 -= dilate; by0 -= dilate; bx1 += dilate; by1 += dilate
    x0, y0, x1, y1 = max(ax0, bx0), max(ay0, by0), min(ax1, bx1), min(ay1, by1)
    if x0 >= x1 or y0 >= y1:
        return 0
    ma = a.mask[y0 - a.y0:y1 - a.y0, x0 - a.x0:x1 - a.x0]
    if dilate:
        bm = np.pad(b.mask, dilate)
        bm = _dilate(bm, dilate)
        mb = bm[y0 - (b.y0 - dilate):y1 - (b.y0 - dilate), x0 - (b.x0 - dilate):x1 - (b.x0 - dilate)]
    else:
        mb = b.mask[y0 - b.y0:y1 - b.y0, x0 - b.x0:x1 - b.x0]
    return int(np.logical_and(ma, mb).sum())


def _dilate(m, r):
    out = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx == 0 and dy == 0:
                continue
            out |= np.roll(np.roll(m, dy, 0), dx, 1)
    return out


def page_mask(masks, width, height):
    """Union of line masks on a width x height page (clipped to the page)."""
    pm = np.zeros((max(1, height), max(1, width)), bool)
    for m in masks:
        if m.area == 0:
            continue
        x0, y0, x1, y1 = m.box
        cx0, cy0, cx1, cy1 = max(0, x0), max(0, y0), min(width, x1), min(height, y1)
        if cx0 >= cx1 or cy0 >= cy1:
            continue
        pm[cy0:cy1, cx0:cx1] |= m.mask[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0]
    return pm


# ------------------------------------------------------------------ derived geometry
def baseline_from_polygon(polygon):
    """Rule polygon_lower_quarter_v1 (README "Derived geometry").

    1. Rasterise the polygon; principal axis of its pixels (PCA) gives the line direction,
       taken in (-90, 90] degrees so it points to +x.
    2. Rotate pixels into (u along, v across, v grows "downwards" relative to the line).
    3. Thickness h = pixel count / length along u. K = clamp(round(length / h), 2, 32) equal bins on u.
    4. Per bin: v_top = 5th, v_bot = 95th percentile of v; baseline point at
       v_top + 0.75 * (v_bot - v_top), u = bin centre. End points extended to the u range.
    5. Rotate back. Points run left to right along the axis (the cBAD metric is direction
       independent per the E-B3-05 code reading, UNVERIFIED).
    Returns [] for degenerate polygons.
    """
    m = LineMask(polygon)
    if m.area < 3:
        return []
    ys, xs = np.nonzero(m.mask)
    if len(xs) > 40000:
        idx = np.linspace(0, len(xs) - 1, 40000).astype(int)
        xs, ys = xs[idx], ys[idx]
    pts = np.stack([xs + m.x0 + 0.5, ys + m.y0 + 0.5], 1).astype(float)
    c = pts.mean(0)
    d = pts - c
    cov = d.T @ d / max(1, len(d) - 1)
    w, v = np.linalg.eigh(cov)
    ax = v[:, int(np.argmax(w))]
    if ax[0] < 0 or (ax[0] == 0 and ax[1] < 0):
        ax = -ax
    nrm = np.array([-ax[1], ax[0]])  # +90 deg: image "down" for a left-to-right axis
    u = d @ ax
    vv = d @ nrm
    umin, umax = float(u.min()), float(u.max())
    length = max(1e-6, umax - umin)
    h = max(1.0, m.area / length)
    k = int(min(32, max(2, round(length / h))))
    edges = np.linspace(umin, umax, k + 1)
    out = []
    for i in range(k):
        sel = (u >= edges[i]) & (u <= edges[i + 1])
        if sel.sum() < 2:
            continue
        vt, vb = np.percentile(vv[sel], [5, 95])
        uc = umin if i == 0 else (umax if i == k - 1 else 0.5 * (edges[i] + edges[i + 1]))
        vc = vt + 0.75 * (vb - vt)
        p = c + uc * ax + vc * nrm
        out.append((float(p[0]), float(p[1])))
    return out if len(out) >= 2 else []


def polygon_from_baseline(baseline, spacing):
    """Rule baseline_band_v1: band from the baseline 0.6*spacing up to 0.2*spacing down (image y).

    spacing = median distance between neighbouring baselines on the page (page_line_spacing).
    Used only where a dataset has baselines and no polygons (BADAM) and for predicted lines that
    come without a polygon. Polygon metrics are never computed on such GT pages.
    """
    if len(baseline) < 2:
        return []
    up, down = 0.6 * spacing, 0.2 * spacing
    top = [(x, y - up) for x, y in baseline]
    bot = [(x, y + down) for x, y in reversed(baseline)]
    return top + bot


def page_line_spacing(baselines, page_height):
    """Median over lines of the distance from a baseline's midpoint to the nearest other midpoint."""
    mids = np.array([np.mean(np.asarray(b, float), 0) for b in baselines if len(b) >= 2])
    if len(mids) < 2:
        return max(10.0, 0.05 * page_height)
    dd = np.sqrt(((mids[:, None, :] - mids[None, :, :]) ** 2).sum(-1))
    np.fill_diagonal(dd, np.inf)
    return float(max(10.0, np.median(dd.min(1))))


# ------------------------------------------------------------------ difficulty tags
def _resample(poly, n=32):
    p = np.asarray(poly, float)
    seg = np.sqrt((np.diff(p, axis=0) ** 2).sum(1))
    L = seg.sum()
    if L <= 0:
        return p[:1].repeat(n, 0), 0.0
    t = np.concatenate([[0], np.cumsum(seg)])
    s = np.linspace(0, L, n)
    return np.stack([np.interp(s, t, p[:, 0]), np.interp(s, t, p[:, 1])], 1), L


def line_curvature(baseline):
    """Mean perpendicular distance of the resampled baseline from its chord / chord length."""
    if len(baseline) < 2:
        return None
    r, _ = _resample(baseline)
    a, b = r[0], r[-1]
    ch = b - a
    L = float(np.hypot(*ch))
    if L < 1:
        return None
    dist = np.abs(ch[0] * (r[:, 1] - a[1]) - ch[1] * (r[:, 0] - a[0])) / L
    return float(dist.mean() / L)


def chord_angle(baseline):
    a, b = np.asarray(baseline[0], float), np.asarray(baseline[-1], float)
    return math.atan2(b[1] - a[1], b[0] - a[0])


def axial_spread_deg(angles):
    """Circular std of axial angles (direction ignored): doubled angles, std/2, in degrees."""
    if len(angles) < 2:
        return 0.0 if angles else None
    z = np.exp(2j * np.asarray(angles))
    R = float(min(1.0, abs(z.mean())))
    if R <= 1e-12:
        return 90.0
    return float(math.degrees(math.sqrt(max(0.0, -2.0 * math.log(R))) / 2.0))


def axial_diff_deg(a, b):
    d = abs(math.degrees(a - b)) % 180.0
    return min(d, 180.0 - d)


def bucket(tag, value):
    if value is None:
        return "na"
    lo, hi = THRESHOLDS[tag]
    return "low" if value < lo else ("mid" if value < hi else "high")


def difficulty(lines, page_height, polygons_annotated=True, baselines_annotated=True):
    """Tags of one page from GT only. lines: dicts with polygon, baseline (both possibly derived).

    polygons_annotated=False (polygons derived from baselines) -> touching_rate is None.
    """
    n = len(lines)
    res = {"n_lines": n, "page_height": page_height}
    res["line_density"] = (n / (page_height / 1000.0)) if page_height > 0 else None
    masks = [LineMask(l["polygon"]) for l in lines]
    # touching: neighbour pairs = each line with its 2 nearest lines by polygon-centroid distance
    if polygons_annotated and n >= 2:
        cents = np.array([np.mean(np.asarray(l["polygon"], float), 0) if len(l["polygon"]) else (0, 0) for l in lines])
        dd = np.sqrt(((cents[:, None] - cents[None]) ** 2).sum(-1))
        np.fill_diagonal(dd, np.inf)
        pairs = set()
        for i in range(n):
            for j in np.argsort(dd[i])[:min(2, n - 1)]:
                pairs.add((min(i, int(j)), max(i, int(j))))
        touch = sum(1 for i, j in pairs if intersection(masks[i], masks[j], dilate=1) > 0)
        res["touching_rate"] = touch / len(pairs)
        allp = n * (n - 1) // 2
        if n <= 400:
            t_all = sum(1 for i in range(n) for j in range(i + 1, n)
                        if _boxes_near(masks[i], masks[j]) and intersection(masks[i], masks[j], dilate=1) > 0)
            res["touching_rate_all_pairs"] = t_all / allp
        else:
            res["touching_rate_all_pairs"] = None
    else:
        res["touching_rate"] = None
        res["touching_rate_all_pairs"] = None
    bls = [l["baseline"] for l in lines if len(l.get("baseline") or []) >= 2]
    curv = [c for c in (line_curvature(b) for b in bls) if c is not None]
    res["curvature"] = float(np.mean(curv)) if curv else None
    angs = [chord_angle(b) for b in bls if np.hypot(*(np.asarray(b[-1], float) - np.asarray(b[0], float))) >= 1]
    res["orientation_spread"] = axial_spread_deg(angs) if angs else None
    res["marginal_share"] = marginal_share(lines, masks)
    # Extra, resolution-free crowding measure (no bucket): median baseline spacing divided by the
    # median line thickness (polygon pixels / baseline chord length). Lower = more crowded.
    thick = [m.area / max(1.0, float(np.hypot(*(np.asarray(l["baseline"][-1], float) - np.asarray(l["baseline"][0], float)))))
             for l, m in zip(lines, masks) if len(l.get("baseline") or []) >= 2 and m.area]
    res["spacing_over_thickness"] = (page_line_spacing(bls, page_height) / float(np.median(thick))
                                     if polygons_annotated and len(bls) >= 2 and thick else None)
    res["baselines_annotated"] = bool(baselines_annotated)
    res["polygons_annotated"] = bool(polygons_annotated)
    res["bucket"] = {t: bucket(t, res[t]) for t in TAGS}
    return res


def _boxes_near(a, b, pad=1):
    ax0, ay0, ax1, ay1 = a.box
    bx0, by0, bx1, by1 = b.box
    return not (ax1 + pad <= bx0 or bx1 + pad <= ax0 or ay1 + pad <= by0 or by1 + pad <= ay0)


def marginal_share(lines, masks=None):
    """Rule main_block_v1 (README "Difficulty tags").

    Reference lines: baseline chord length >= 0.5 * median chord length and chord angle within
    15 deg of the median axial angle. Main block: x from the 10th percentile of their left
    edges to the 90th percentile of their right edges, y from the min top to the max bottom of
    the reference lines whose centre x lies in that x range; expanded on every side by the
    median line thickness (polygon pixels / chord length). A line is marginal if its polygon
    centroid lies outside the expanded block or its angle differs from the median by > 20 deg.
    """
    n = len(lines)
    if n == 0:
        return None
    if n < 3:
        return 0.0
    masks = masks or [LineMask(l["polygon"]) for l in lines]
    info = []
    for l, m in zip(lines, masks):
        bl = l.get("baseline") or []
        poly = np.asarray(l["polygon"], float) if len(l.get("polygon") or []) >= 3 else None
        if len(bl) < 2 or poly is None:
            info.append(None)
            continue
        L = float(np.hypot(*(np.asarray(bl[-1], float) - np.asarray(bl[0], float))))
        info.append({"L": L, "ang": chord_angle(bl), "x0": poly[:, 0].min(), "x1": poly[:, 0].max(),
                     "y0": poly[:, 1].min(), "y1": poly[:, 1].max(), "c": poly.mean(0),
                     "th": m.area / max(1.0, L)})
    ok = [i for i in info if i is not None]
    if len(ok) < 3:
        return None
    medL = float(np.median([i["L"] for i in ok]))
    z = np.exp(2j * np.array([i["ang"] for i in ok]))
    med_ang = float(np.angle(z.mean()) / 2.0)
    ref = [i for i in ok if i["L"] >= 0.5 * medL and axial_diff_deg(i["ang"], med_ang) <= 15.0]
    if not ref:
        return None
    bx0 = float(np.percentile([i["x0"] for i in ref], 10))
    bx1 = float(np.percentile([i["x1"] for i in ref], 90))
    inx = [i for i in ref if bx0 <= i["c"][0] <= bx1] or ref
    by0 = min(i["y0"] for i in inx)
    by1 = max(i["y1"] for i in inx)
    pad = float(np.median([i["th"] for i in ok]))
    bx0, by0, bx1, by1 = bx0 - pad, by0 - pad, bx1 + pad, by1 + pad
    marg = 0
    for i in ok:
        cx, cy = i["c"]
        if not (bx0 <= cx <= bx1 and by0 <= cy <= by1) or axial_diff_deg(i["ang"], med_ang) > 20.0:
            marg += 1
    return marg / len(ok)
