"""python test_noise.py : checks the E-B8-03 label-noise model (noise.py) on a synthetic COCO set."""
import numpy as np

import noise

K, N_IM, PER = 11, 400, 50
rng = np.random.default_rng(123)
cats = [{"id": i + 1, "name": f"c{i + 1}"} for i in range(K)]
images = [{"id": i, "file_name": f"{i}.png", "width": 1025, "height": 1025} for i in range(N_IM)]
anns, aid = [], 0
for im in images:
    for _ in range(PER):
        w, h = rng.uniform(20, 600), rng.uniform(10, 300)
        x, y = rng.uniform(0, 1025 - w), rng.uniform(0, 1025 - h)
        anns.append({"id": aid, "image_id": im["id"], "category_id": int(rng.integers(1, K + 1)),
                     "bbox": [x, y, w, h], "area": w * h, "iscrowd": 0})
        aid += 1
coco = {"images": images, "categories": cats, "annotations": anns}
n = len(anns)
by_id = {a["id"]: a for a in anns}
orig = [dict(a, bbox=list(a["bbox"])) for a in anns]

# p = 0 changes nothing
c0, k0 = noise.corrupt(coco, 0.0)
assert k0["corrupted"] == 0 and c0["annotations"] == sorted(anns, key=lambda a: (a["image_id"], a["id"]))

sets = {}
for p in (0.1, 0.2, 0.4):
    new, k = noise.corrupt(coco, p)
    # input untouched
    assert [a["bbox"] for a in anns] == [a["bbox"] for a in orig]
    # rate close to p, types close to uniform (binomial, 5 sigma)
    sd = np.sqrt(n * p * (1 - p))
    assert abs(k["corrupted"] - n * p) < 5 * sd, (p, k["corrupted"])
    for t in noise.TYPES:
        e = k["corrupted"] / 3
        assert abs(k["by_type"][t] - e) < 5 * np.sqrt(e), (p, t, k["by_type"])
    assert k["boxes_out"] == n - k["by_type"]["drop"] == len(new["annotations"])
    assert sum(v["boxes"] for v in k["by_class"].values()) == n
    assert sum(k["relabel_to"].values()) == k["by_type"]["relabel"]
    changed = set()
    for b in new["annotations"]:
        a = by_id[b["id"]]
        if b["category_id"] != a["category_id"]:  # relabel: another class, box unchanged
            assert b["bbox"] == a["bbox"]
            changed.add(b["id"])
        elif b["bbox"] != a["bbox"]:              # jitter: each edge within 0.25 w/h, inside the page
            x, y, w, h = a["bbox"]
            bx, by, bw, bh = b["bbox"]
            assert abs(bx - x) <= 0.25 * w + 1e-9 and abs(by - y) <= 0.25 * h + 1e-9
            assert abs((bx + bw) - (x + w)) <= 0.25 * w + 1e-9 and abs((by + bh) - (y + h)) <= 0.25 * h + 1e-9
            assert bx >= 0 and by >= 0 and bx + bw <= 1025 + 1e-9 and by + bh <= 1025 + 1e-9 and bw > 0 and bh > 0
            changed.add(b["id"])
    dropped = set(by_id) - {b["id"] for b in new["annotations"]}
    assert len(dropped) == k["by_type"]["drop"]
    assert len(changed) == k["by_type"]["jitter"] + k["by_type"]["relabel"]
    sets[p] = (changed | dropped)
    # repeatable
    new2, k2 = noise.corrupt(coco, p)
    assert new2 == new and k2 == k
    # relabel targets are spread over the other classes
    assert min(k["relabel_to"].values()) > 0

# nested: boxes corrupted at a lower p are corrupted at the higher ones
assert sets[0.1] <= sets[0.2] <= sets[0.4]
print(f"ok: {n} boxes; corrupted {[len(sets[p]) for p in sorted(sets)]} at p = 0.1, 0.2, 0.4; nested, repeatable")
