"""python test_degrade.py : checks that rotate_box follows PIL's rotation, and that degradations are repeatable."""
import numpy as np
from PIL import Image, ImageDraw

import degrade

W, H = 1025, 1025
worst = 0
for box in ([100, 80, 600, 40], [700, 820, 200, 90], [60, 500, 30, 300]):
    for deg in degrade.LEVELS["skew"]:
        im = Image.new("RGB", (W, H), "white")
        x, y, w, h = box
        ImageDraw.Draw(im).rectangle([x, y, x + w - 1, y + h - 1], fill="black")
        a = np.asarray(im.rotate(deg, resample=Image.BICUBIC, fillcolor=(255, 255, 255)).convert("L")) < 128
        ys, xs = np.where(a)
        got = np.array([xs.min(), ys.min(), xs.max() + 1, ys.max() + 1])
        r = degrade.rotate_box(box, deg, W, H)
        worst = max(worst, np.abs(got - [r[0], r[1], r[0] + r[2], r[1] + r[3]]).max())
assert worst <= 1.5, worst
rng = np.random.default_rng(0)
page = Image.fromarray(rng.integers(0, 255, (H, W, 3), dtype=np.uint8))
for c in degrade.CONDITIONS:
    p, q = degrade.apply(page, c, 7), degrade.apply(page, c, 7)
    assert p.size == page.size and p.mode == "RGB" and np.array_equal(np.asarray(p), np.asarray(q)), c
print(f"ok: worst corner error {worst:.2f} px, {len(degrade.CONDITIONS)} conditions repeatable")
