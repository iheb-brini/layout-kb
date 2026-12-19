#!/usr/bin/env python3
"""Page degradations for E-B8-01 (Pillow + numpy only, so both model environments can use it).

Every function takes and returns an RGB uint8 PIL image of the same size. Only skew moves content, so only skew
needs new ground truth (rotate_box). Levels 1-3 are our own choice, not a published benchmark's.

  blur    Gaussian blur, radius (sigma) in pixels of the 1025-px DocLayNet page
  noise   additive Gaussian noise, std in grey levels, seeded per image so every model sees the same page
  jpeg    JPEG re-compression, quality factor, 4:2:0 chroma
  lowres  downsample to this fraction of the side, then back up to the original size
  skew    rotation in degrees about the page centre, white fill, size kept

Combined kinds (added 2026-12-19, E-B8-01 follow-up): the parts are applied LEFT TO RIGHT as written in the name, and
level k of a combination applies every part at its own level k (e.g. skew+blur+jpeg-3 = skew 5 deg, then blur sigma 3,
then JPEG quality 5). The single kinds above are unchanged, byte for byte.

  blur+noise      optics blur, then sensor noise
  lowres+jpeg     low-resolution capture (down and back up), then JPEG re-compression of the full-size page
  skew+noise      page placed at an angle, then sensor noise
  skew+blur+jpeg  "scan-like": angle, then blur, then JPEG

Seeds: noise draws from default_rng([801 + seed_offset, image_id]). seed_offset=0 (the default) gives exactly the
pages of the 2026-12-16 run; offsets 1 and 2 are the extra repeats. Noise inside a combination uses the same draw as
the single noise kind for that page and offset.
"""
import io
import math

import numpy as np
from PIL import Image, ImageFilter

LEVELS = {
    "blur": [1.0, 2.0, 3.0],
    "noise": [15.0, 35.0, 60.0],
    "jpeg": [30, 15, 5],
    "lowres": [0.5, 0.35, 0.25],
    "skew": [1.0, 3.0, 5.0],
}
CONDITIONS = ["clean"] + [f"{k}-{i}" for k in LEVELS for i in (1, 2, 3)]
COMBOS = {
    "blur+noise": ["blur", "noise"],
    "lowres+jpeg": ["lowres", "jpeg"],
    "skew+noise": ["skew", "noise"],
    "skew+blur+jpeg": ["skew", "blur", "jpeg"],
}
COMBO_CONDITIONS = [f"{k}-{i}" for k in COMBOS for i in (1, 2, 3)]
RANDOM_KINDS = ["noise"] + [k for k, parts in COMBOS.items() if "noise" in parts]


def is_random(cond):
    return cond != "clean" and cond.rsplit("-", 1)[0] in RANDOM_KINDS


def skew_level(cond):
    """1-3 if the condition turns the page (needs gt-skew-<level>.json), else None."""
    if cond == "clean":
        return None
    kind, lvl = cond.rsplit("-", 1)
    return int(lvl) if "skew" in COMBOS.get(kind, [kind]) else None


def parse(cond):
    if cond == "clean":
        return "clean", None
    kind, lvl = cond.rsplit("-", 1)
    if kind in COMBOS:
        return kind, [LEVELS[p][int(lvl) - 1] for p in COMBOS[kind]]
    return kind, LEVELS[kind][int(lvl) - 1]


def apply(img, cond, image_id, seed_offset=0):
    kind, v = parse(cond)
    if kind == "clean":
        return img
    if kind in COMBOS:
        lvl = cond.rsplit("-", 1)[1]
        for part in COMBOS[kind]:
            img = apply(img, f"{part}-{lvl}", image_id, seed_offset)
        return img
    if kind == "blur":
        return img.filter(ImageFilter.GaussianBlur(v))
    if kind == "noise":
        rng = np.random.default_rng([801 + int(seed_offset), int(image_id)])
        a = np.asarray(img, dtype=np.float32)
        a = a + rng.standard_normal(a.shape, dtype=np.float32) * v
        return Image.fromarray(np.clip(np.rint(a), 0, 255).astype(np.uint8))
    if kind == "jpeg":
        b = io.BytesIO()
        img.save(b, "JPEG", quality=int(v), subsampling=2)
        b.seek(0)
        return Image.open(b).convert("RGB")
    if kind == "lowres":
        w, h = img.size
        small = img.resize((max(1, round(w * v)), max(1, round(h * v))), Image.LANCZOS)
        return small.resize((w, h), Image.BICUBIC)
    if kind == "skew":
        return img.rotate(v, resample=Image.BICUBIC, expand=False, fillcolor=(255, 255, 255))
    raise ValueError(cond)


def rotate_box(bbox, deg, w, h):
    """COCO box -> axis-aligned box around its four rotated corners, clipped to the page.

    PIL's rotate() turns the content counter-clockwise by deg about (w/2, h/2). With y pointing down, a point at
    offset (dx, dy) goes to (dx cos + dy sin, -dx sin + dy cos).
    """
    x, y, bw, bh = bbox
    t = math.radians(deg)
    c, s = math.cos(t), math.sin(t)
    pts = []
    for px, py in ((x, y), (x + bw, y), (x, y + bh), (x + bw, y + bh)):
        dx, dy = px - w / 2, py - h / 2
        pts.append((dx * c + dy * s + w / 2, -dx * s + dy * c + h / 2))
    x0 = min(max(min(p[0] for p in pts), 0), w)
    x1 = min(max(max(p[0] for p in pts), 0), w)
    y0 = min(max(min(p[1] for p in pts), 0), h)
    y1 = min(max(max(p[1] for p in pts), 0), h)
    return [x0, y0, x1 - x0, y1 - y0]
