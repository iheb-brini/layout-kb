#!/usr/bin/env python3
"""Controlled inputs for E-B1-02: ground-truth boxes turned into fake predictions.

build(name, gt) returns (gt_variant, pred). Both are dicts of numpy arrays:
img, cat, box [x, y, w, h], and score (pred only). Nothing here reads an image.
The same random numbers are reused across levels, so levels differ only in size.
"""
import numpy as np

NAMES = {1: "Caption", 2: "Footnote", 3: "Formula", 4: "List-item", 5: "Page-footer", 6: "Page-header",
         7: "Picture", 8: "Section-header", 9: "Table", 10: "Text", 11: "Title"}
ID = {v: k for k, v in NAMES.items()}
# Our own maps. Keys are old ids, values new ids; classes not listed stay as they are.
MERGE5 = {ID[n]: ID["Text"] for n in ("Caption", "Footnote", "Formula", "Page-footer", "Page-header")} | {ID["Title"]: ID["Section-header"]}
MERGE1 = {i: ID["Text"] for i in NAMES}

JITTER_PX, JITTER_REL, PAD_PX = (1, 2, 3, 5, 10), (0.01, 0.02, 0.05, 0.1), (-5, -2, 2, 5, 10)
MISS = (0.05, 0.1, 0.25, 0.5)
CONDITIONS = (
    ["identity"]
    + [f"jitter-px-{v}" for v in JITTER_PX] + ["jitter-px-3-seed1", "jitter-px-3-seed2", "jitter-px-3-scoreiou"]
    + [f"jitter-rel-{v}" for v in JITTER_REL] + [f"pad-px-{v}" for v in PAD_PX]
    + [f"dropclass-{n}" for n in ("Title", "Page-footer", "Text")] + [f"miss-{v}" for v in MISS]
    + ["gt-without-Title", "gt-and-pred-without-Title"]
    + ["remap-Title-to-Section-header", "remap-List-item-to-Text", "remap-Caption-to-Text", "remap-swap-header-footer", "remap-shift-by-one"]
    + ["extra-low", "extra-mixed", "extra-high", "duplicate-low", "duplicate-mixed"]
    + ["base", "base-merge5", "base-merge1", "base-scale0.5", "base-scale2"]
)


def jitter(box, sd, z):
    """Move the left, top, right and bottom edge independently; sd is (n, 2) for x and y edges."""
    sd = np.broadcast_to(sd, (len(box), 2))
    x1 = box[:, 0] + sd[:, 0] * z[:, 0]
    y1 = box[:, 1] + sd[:, 1] * z[:, 1]
    x2 = box[:, 0] + box[:, 2] + sd[:, 0] * z[:, 2]
    y2 = box[:, 1] + box[:, 3] + sd[:, 1] * z[:, 3]
    x1, x2 = np.minimum(x1, x2), np.maximum(x1, x2)
    y1, y2 = np.minimum(y1, y2), np.maximum(y1, y2)
    return np.c_[x1, y1, np.maximum(x2 - x1, 1), np.maximum(y2 - y1, 1)]


def pad(box, px):
    """Grow (px > 0) or shrink every side by px, keeping the centre and at least 1 px."""
    c = box[:, :2] + box[:, 2:] / 2
    wh = np.maximum(box[:, 2:] + 2 * px, 1)
    return np.c_[c - wh / 2, wh]


def pair_iou(a, b):
    """IoU of a[i] with b[i]."""
    lo, hi = np.maximum(a[:, :2], b[:, :2]), np.minimum(a[:, :2] + a[:, 2:], b[:, :2] + b[:, 2:])
    inter = np.clip(hi - lo, 0, None).prod(1)
    return inter / (a[:, 2:].prod(1) + b[:, 2:].prod(1) - inter)


def take(d, m):
    return {k: v[m] for k, v in d.items()}


def remap(d, table):
    return d | {"cat": np.array([table.get(int(c), int(c)) for c in d["cat"]])}


def append(d, e):
    return {k: np.concatenate([d[k], e[k]]) for k in d}


def build(name, gt):
    seed = {"jitter-px-3-seed1": 1, "jitter-px-3-seed2": 2}.get(name, 0)
    r = np.random.default_rng([102, seed])
    n = len(gt["img"])
    z, score, u, other = r.standard_normal((n, 4)), r.uniform(0.5, 1, n), r.random(n), r.integers(1, 11, n)
    g = {k: gt[k] for k in ("img", "cat", "box")}
    p = g | {"score": score}

    if name == "identity":
        return g, p
    if name.startswith("jitter-px-"):
        p["box"] = jitter(g["box"], float(name.split("-")[2]), z)
        if name.endswith("scoreiou"):
            p["score"] = pair_iou(p["box"], g["box"])
        return g, p
    if name.startswith("jitter-rel-"):
        p["box"] = jitter(g["box"], float(name.split("-")[2]) * g["box"][:, 2:], z)
        return g, p
    if name.startswith("pad-px-"):
        p["box"] = pad(g["box"], float(name[len("pad-px-"):]))
        return g, p
    if name.startswith("dropclass-"):
        return g, take(p, p["cat"] != ID[name[len("dropclass-"):]])
    if name.startswith("miss-"):
        return g, take(p, u >= float(name.split("-")[1]))
    if name == "gt-without-Title":
        return take(g, g["cat"] != ID["Title"]), p
    if name == "gt-and-pred-without-Title":
        return take(g, g["cat"] != ID["Title"]), take(p, p["cat"] != ID["Title"])
    if name.startswith("remap-"):
        table = {"remap-Title-to-Section-header": {ID["Title"]: ID["Section-header"]},
                 "remap-List-item-to-Text": {ID["List-item"]: ID["Text"]},
                 "remap-Caption-to-Text": {ID["Caption"]: ID["Text"]},
                 "remap-swap-header-footer": {ID["Page-header"]: ID["Page-footer"], ID["Page-footer"]: ID["Page-header"]},
                 "remap-shift-by-one": {i: i % 11 + 1 for i in NAMES}}[name]
        return g, remap(p, table)
    if name.startswith("extra-"):
        # one wrong box per true box: same page, class and size, moved where it overlaps the source by at most 1/3
        e = {k: v.copy() for k, v in p.items()}
        step = np.where((r.random((n, 1)) < 0.5), [[0.5, 0.0]], [[0.0, 0.5]]) * np.sign(z[:, :1])
        e["box"][:, :2] += step * e["box"][:, 2:]
        lo, hi = {"extra-low": (0, 0.5), "extra-mixed": (0.5, 1), "extra-high": (1, 1.5)}[name]
        e["score"] = r.uniform(lo, hi, n)
        return g, append(p, e)
    if name.startswith("duplicate-"):
        e = {k: v.copy() for k, v in p.items()}
        e["score"] = r.uniform(*((0, 0.5) if name.endswith("low") else (0.5, 1)), n)
        return g, append(p, e)
    if name.startswith("base"):
        # an imperfect detector: 3 px edge noise, 5 % of boxes missing, 5 % given a uniformly drawn wrong class
        p["box"] = jitter(g["box"], 3, z)
        wrong = (u >= 0.05) & (u < 0.10)
        p["cat"] = np.where(wrong, (g["cat"] - 1 + other) % 11 + 1, g["cat"])
        p = take(p, u >= 0.05)
        if "merge" in name:
            t = MERGE5 if name.endswith("5") else MERGE1
            g, p = remap(g, t), remap(p, t)
        if "scale" in name:
            s = float(name.split("scale")[1])
            g, p = g | {"box": g["box"] * s}, p | {"box": p["box"] * s}
        return g, p
    raise ValueError(name)
