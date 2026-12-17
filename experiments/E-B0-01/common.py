"""Shared steps for the five classical methods: binarisation, connected components, scale, output.

All five methods get the same binary image and the same scale estimate, so differences between
them come from the methods, not from preprocessing. Every size threshold in the methods is a
multiple of `h`, the typical character height in pixels, so one setting works for 200 dpi
renders and 3000 px photographs alike. That scaling is our choice (the papers give pixel values
for one resolution) and is recorded in the README.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from xml.sax.saxutils import escape

import cv2
import numpy as np

# Sauvola binarisation (Sauvola and Pietikainen 2000): t = m * (1 + k * (s / R - 1))
SAUVOLA_K = 0.2
SAUVOLA_R = 128.0
SAUVOLA_WINDOW = 0.02          # window side as a share of the longer page side (odd, at least 15 px)
GLOBAL_CEILING = 0.95          # pixels lighter than this share of the page's 99th percentile stay white
MIN_AREA = 4                   # components below this many pixels are specks (IPOL default N=4 for border length)


@dataclass
class Page:
    name: str
    gray: np.ndarray                 # uint8, H x W
    ink: np.ndarray                  # uint8 0/1, 1 = foreground
    labels: np.ndarray               # int32 label map of kept components, 0 = background
    boxes: np.ndarray                # (n, 4) x0, y0, x1, y1, exclusive ends, row i = label i+1
    areas: np.ndarray                # (n,) pixel count
    centroids: np.ndarray            # (n, 2) x, y
    h: float                         # typical character height, px
    info: dict = field(default_factory=dict)

    @property
    def shape(self):
        return self.gray.shape


def sauvola(gray: np.ndarray) -> np.ndarray:
    H, W = gray.shape
    w = max(15, int(round(SAUVOLA_WINDOW * max(H, W))) | 1)
    g = gray.astype(np.float64)
    m = cv2.boxFilter(g, -1, (w, w), borderType=cv2.BORDER_REFLECT)
    m2 = cv2.boxFilter(g * g, -1, (w, w), borderType=cv2.BORDER_REFLECT)
    s = np.sqrt(np.maximum(m2 - m * m, 0))
    t = m * (1 + SAUVOLA_K * (s / SAUVOLA_R - 1))
    paper = np.percentile(gray, 99)
    return ((g < t) & (g < GLOBAL_CEILING * paper)).astype(np.uint8)


def estimate_h(boxes: np.ndarray, areas: np.ndarray, page_h: int) -> float:
    """Typical character height: median of component heights, each weighted by sqrt(area).

    Components taller than 5 % of the page (pictures, rules, frames), very elongated ones and specks
    are left out. The weighting stops dots, accents and broken strokes from outvoting letters,
    which an unweighted mode or median does on handwriting (6 px instead of about 30 on the
    Newton page). For cursive script the result is a word height, which is the unit that matters."""
    hts = boxes[:, 3] - boxes[:, 1]
    wds = boxes[:, 2] - boxes[:, 0]
    ok = (areas >= 3 * MIN_AREA) & (hts >= 4) & (hts <= 0.05 * page_h) & (wds <= 6 * hts + 4)
    hts, w = hts[ok], np.sqrt(areas[ok])
    if len(hts) < 5:
        return 12.0
    o = np.argsort(hts, kind="stable")
    c = np.cumsum(w[o])
    return float(max(6, hts[o][np.searchsorted(c, c[-1] / 2)]))


FRAME_SPAN = 0.5       # "noframe" setting: a component spanning at least half the page in both directions
FRAME_FILL = 0.15      # ... and inking less than 15 % of its box is a frame, border or page edge


def load_page(path: str | Path, drop_frames: bool = False) -> Page:
    path = Path(path)
    gray = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
    if gray is None:
        raise FileNotFoundError(path)
    return page_from_gray(path.stem, gray, drop_frames)


def page_from_gray(name: str, gray: np.ndarray, drop_frames: bool = False) -> Page:
    ink = sauvola(gray)
    n, lab, stats, cent = cv2.connectedComponentsWithStats(ink, connectivity=8)
    keep = np.zeros(n, bool)
    keep[1:] = stats[1:, cv2.CC_STAT_AREA] >= MIN_AREA
    frames = 0
    if drop_frames:
        H, W = gray.shape
        w, hh, a = stats[:, cv2.CC_STAT_WIDTH], stats[:, cv2.CC_STAT_HEIGHT], stats[:, cv2.CC_STAT_AREA]
        fr = (w >= FRAME_SPAN * W) & (hh >= FRAME_SPAN * H) & (a < FRAME_FILL * w * hh)
        fr[0] = False
        frames = int(fr.sum())
        keep &= ~fr
    remap = np.zeros(n, np.int32)
    remap[keep] = np.arange(1, keep.sum() + 1)
    labels = remap[lab]
    st = stats[keep]
    boxes = np.c_[st[:, 0], st[:, 1], st[:, 0] + st[:, 2], st[:, 1] + st[:, 3]].astype(np.int64)
    areas = st[:, cv2.CC_STAT_AREA].astype(np.int64)
    ink = (labels > 0).astype(np.uint8)
    h = estimate_h(boxes, areas, gray.shape[0])
    return Page(name, gray, ink, labels, boxes, areas, cent[keep], h,
                {"components": int(len(areas)), "specks_removed": int(n - 1 - len(areas)) - frames,
                 "frames_removed": frames, "drop_frames": drop_frames, "h": round(h, 2)})


# ---------- regions ----------

def box_polygon(b) -> list[list[int]]:
    x0, y0, x1, y1 = (int(v) for v in b)
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


def hull_polygon(points: np.ndarray) -> list[list[int]]:
    pts = np.asarray(points, np.int32).reshape(-1, 2)
    if len(pts) < 3:
        x0, y0 = pts.min(0)
        x1, y1 = pts.max(0) + 1
        return box_polygon((x0, y0, x1, y1))
    hull = cv2.convexHull(pts).reshape(-1, 2)
    return hull.tolist()


def components_box_corners(page: Page, idx: np.ndarray) -> np.ndarray:
    b = page.boxes[idx]
    return np.concatenate([b[:, [0, 1]], b[:, [2, 1]], b[:, [2, 3]], b[:, [0, 3]]])


def region(kind: str, polygon, members: np.ndarray | None = None, **extra) -> dict:
    poly = [[int(x), int(y)] for x, y in polygon]
    xs = [p[0] for p in poly]
    ys = [p[1] for p in poly]
    r = {"kind": kind, "bbox": [min(xs), min(ys), max(xs), max(ys)], "polygon": poly}
    if members is not None:
        r["n_components"] = int(len(members))
    r.update(extra)
    return r


def regions_from_groups(page: Page, groups: list[np.ndarray], kind: str = "block") -> list[dict]:
    """One region per group of component indices: convex hull of the members' boxes."""
    out = []
    for g in groups:
        g = np.asarray(g)
        if len(g) == 0:
            continue
        out.append(region(kind, hull_polygon(components_box_corners(page, g)), g))
    return out


def union_find_groups(n: int, pairs: np.ndarray) -> list[np.ndarray]:
    parent = np.arange(n)

    def find(a):
        root = a
        while parent[root] != root:
            root = parent[root]
        while parent[a] != root:
            parent[a], a = root, parent[a]
        return root

    for a, b in np.asarray(pairs, dtype=np.int64).reshape(-1, 2):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)
    roots = np.array([find(i) for i in range(n)])
    order = np.argsort(roots, kind="stable")
    cuts = np.flatnonzero(np.diff(roots[order])) + 1
    return np.split(order, cuts) if n else []


# ---------- output ----------

def write_json(path: Path, page: Page, method: str, regions: list[dict], lines: list[dict] | None,
               params: dict, seconds: float, extra: dict | None = None):
    H, W = page.shape
    doc = {"page": page.name, "method": method, "width": W, "height": H, "h": round(page.h, 2),
           "seconds": round(seconds, 3), "params": params, "preprocessing": page.info,
           "regions": regions, "lines": lines or [], **(extra or {})}
    path.write_text(json.dumps(doc, separators=(",", ":")))


def write_page_xml(path: Path, page: Page, method: str, regions: list[dict], lines: list[dict] | None,
                   image_name: str):
    """PAGE XML 2019 with one TextRegion per region (no type is guessed) and TextLines when the method has them."""
    H, W = page.shape

    def pts(poly):
        return " ".join(f"{x},{y}" for x, y in poly)

    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<PcGts xmlns="http://schema.primaresearch.org/PAGE/gts/pagecontent/2019-07-15">',
           f'  <Metadata><Creator>layout-kb E-B0-01 {escape(method)}</Creator>'
           '<Created>1970-01-01T00:00:00</Created><LastChange>1970-01-01T00:00:00</LastChange></Metadata>',
           f'  <Page imageFilename="{escape(image_name)}" imageWidth="{W}" imageHeight="{H}">']
    lines = lines or []
    for i, r in enumerate(regions):
        out.append(f'    <TextRegion id="r{i}"><Coords points="{pts(r["polygon"])}"/>')
        for j, ln in enumerate(l for l in lines if l.get("region") == i):
            out.append(f'      <TextLine id="r{i}l{j}"><Coords points="{pts(ln["polygon"])}"/></TextLine>')
        out.append('    </TextRegion>')
    out += ['  </Page>', '</PcGts>']
    path.write_text("\n".join(out) + "\n")
