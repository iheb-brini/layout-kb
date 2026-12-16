#!/usr/bin/env python3
"""Checks with known answers, on made-up boxes."""
import numpy as np

import perturb as P
from run_checks import score

r = np.random.default_rng(0)
n, pages = 6600, list(range(300))
# boxes on a grid, so no two true boxes of a page overlap
slot = np.arange(n) % 22
gt = {"img": np.arange(n) // 22, "cat": np.arange(n) % 11 + 1,
      "box": np.c_[50.0 + 450 * (slot % 2), 20.0 + 90 * (slot // 2), r.uniform(100, 400, n), r.uniform(12, 60, n)]}
ap = lambda name, k="AP": score(*P.build(name, gt), pages)["stats"][k]

assert ap("identity") == 100
assert np.allclose(P.pair_iou(np.array([[0, 0, 10, 10.]]), np.array([[5, 0, 10, 10.]])), 1 / 3)
assert np.allclose(P.pad(np.array([[10, 10, 20, 20.]]), 5), [[5, 5, 30, 30]])
assert np.allclose(P.jitter(gt["box"], 0, r.standard_normal((n, 4))), gt["box"])
assert ap("dropclass-Title") == 90.91 and ap("dropclass-Text") == 90.91          # 10 of 11 classes perfect
assert ap("remap-shift-by-one") == 0
assert ap("gt-without-Title") == 100                                              # boxes of an absent class cost nothing
assert ap("extra-low") == 100 and ap("duplicate-low") == 100                      # wrong boxes ranked last cost nothing
assert ap("extra-high") < 55
a, b = P.build("jitter-px-3", gt)[1], P.build("jitter-px-3", gt)[1]
assert all(np.array_equal(a[k], b[k]) for k in a)
g, p = P.build("base", gt)
assert abs((len(p["img"]) / n) - .95) < .01
s = [score(*P.build(c, gt), pages)["stats"]["AP"] for c in ("base", "base-scale0.5", "base-scale2")]
assert max(s) - min(s) < 0.02, s                                                  # overall AP does not depend on page scale
assert set(P.build("base-merge5", gt)[0]["cat"]) == {4, 7, 8, 9, 10}
print("all checks passed")
