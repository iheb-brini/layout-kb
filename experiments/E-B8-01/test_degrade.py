"""python test_degrade.py : checks that rotate_box follows PIL's rotation, that degradations (single and combined) are
repeatable, that combined kinds apply their parts in order, and that the single kinds are unchanged since 2026-12-16."""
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

# --- follow-up 2026-12-19: combined kinds and seed offsets
arr = lambda im: np.asarray(im)  # noqa: E731
for c in degrade.COMBO_CONDITIONS:
    for k in (0, 1, 2):
        p, q = degrade.apply(page, c, 7, k), degrade.apply(page, c, 7, k)
        assert p.size == page.size and p.mode == "RGB" and np.array_equal(arr(p), arr(q)), (c, k)
    kind, lvl = c.rsplit("-", 1)
    ref = page
    for part in degrade.COMBOS[kind]:                      # parts applied left to right, each at level lvl
        ref = degrade.apply(ref, f"{part}-{lvl}", 7, 1)
    assert np.array_equal(arr(degrade.apply(page, c, 7, 1)), arr(ref)), c
    assert degrade.skew_level(c) == (int(lvl) if kind.startswith("skew") else None), c
for c in degrade.CONDITIONS + degrade.COMBO_CONDITIONS:   # offset 0 is the default; only noise depends on it
    base = arr(degrade.apply(page, c, 7))
    assert np.array_equal(base, arr(degrade.apply(page, c, 7, 0))), c
    assert np.array_equal(base, arr(degrade.apply(page, c, 7, 1))) != degrade.is_random(c), c

# old single conditions must give the same bytes as the code of the 2026-12-16 run (commit e0c426b)
import importlib.util, os, subprocess, tempfile  # noqa: E401,E402
here = os.path.dirname(os.path.abspath(__file__))
try:
    src = subprocess.run(["git", "-C", here, "show", "e0c426ba:experiments/E-B8-01/degrade.py"],
                         capture_output=True, check=True, text=True).stdout
except (OSError, subprocess.CalledProcessError):
    src = None
if src is None:
    print("skip: git or commit e0c426b not available, old-output check not run")
else:
    with tempfile.TemporaryDirectory() as d:
        open(f"{d}/degrade_old.py", "w").write(src)
        spec = importlib.util.spec_from_file_location("degrade_old", f"{d}/degrade_old.py")
        old = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(old)
    assert old.CONDITIONS == degrade.CONDITIONS and old.LEVELS == degrade.LEVELS
    for c in old.CONDITIONS:
        for img_id in (7, 1234):
            assert arr(old.apply(page, c, img_id)).tobytes() == arr(degrade.apply(page, c, img_id)).tobytes(), c
    for box in ([100, 80, 600, 40], [700, 820, 200, 90]):
        for deg in degrade.LEVELS["skew"]:
            assert old.rotate_box(box, deg, W, H) == degrade.rotate_box(box, deg, W, H)
    print(f"ok: {len(old.CONDITIONS)} old conditions byte-identical to commit e0c426b")
print(f"ok: {len(degrade.COMBO_CONDITIONS)} combined conditions repeatable at offsets 0-2 and equal to their parts in order;"
      f" seed offset changes only {', '.join(degrade.RANDOM_KINDS)}")
