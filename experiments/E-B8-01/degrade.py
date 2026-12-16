#!/usr/bin/env python3
"""Page degradations for E-B8-01 (Pillow + numpy only, so both model environments can use it).

Every function takes and returns an RGB uint8 PIL image of the same size. Only skew moves content, so only skew
needs new ground truth (rotate_box). Levels 1-3 are our own choice, not a published benchmark's.

  blur    Gaussian blur, radius (sigma) in pixels of the 1025-px DocLayNet page
  noise   additive Gaussian noise, std in grey levels, seeded per image so every model sees the same page
  jpeg    JPEG re-compression, quality factor, 4:2:0 chroma
  lowres  downsample to this fraction of the side, then back up to the original size
  skew    rotation in degrees about the page centre, white fill, size kept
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


def parse(cond):
    if cond == "clean":
        return "clean", None
    kind, lvl = cond.rsplit("-", 1)
    return kind, LEVELS[kind][int(lvl) - 1]


def apply(img, cond, image_id):
    kind, v = parse(cond)
    if kind == "clean":
        return img
    if kind == "blur":
        return img.filter(ImageFilter.GaussianBlur(v))
    if kind == "noise":
        rng = np.random.default_rng([801, int(image_id)])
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
