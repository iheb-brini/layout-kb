#!/usr/bin/env python3
"""E-B8-03 label-noise model: corrupt the boxes of a DocLayNet COCO json (training labels only).

Each ground-truth box is corrupted independently with probability p. The corruption type is drawn uniformly from
  jitter : each edge moves by U(-0.25, 0.25) x box width (x edges) or box height (y edges), then clipped to the page;
  drop   : the box is removed;
  relabel: the class becomes a uniformly random *other* DocLayNet class.
Random numbers: numpy.random.default_rng(seed=0). For every box, in a fixed order (annotations sorted by image id,
then annotation id), the same seven numbers are drawn whatever p is: u (corrupt if u < p), the type, four edge
shifts and the new class. So the noise levels are nested: every box corrupted at p = 0.10 is also corrupted, the
same way, at p = 0.20 and 0.40.

  python noise.py --in train.json --out train_p10.json --p 0.10 --counts counts_p10.json

The output is a COCO json (same images and categories) that coco_to_yolo.py turns into YOLO txt labels.
Standard library + numpy.
"""
import argparse
import json
import sys

import numpy as np

TYPES = ("jitter", "drop", "relabel")
JITTER = 0.25
SEED = 0


def corrupt(coco, p, seed=SEED):
    """Return (new_coco, counts). coco is not modified."""
    if not 0.0 <= p <= 1.0:
        raise ValueError(f"p must be in [0, 1], got {p}")
    cat_ids = sorted(c["id"] for c in coco["categories"])
    names = {c["id"]: c["name"] for c in coco["categories"]}
    size = {im["id"]: (float(im["width"]), float(im["height"])) for im in coco["images"]}
    rng = np.random.default_rng(seed)
    anns = sorted(coco["annotations"], key=lambda a: (a["image_id"], a["id"]))
    n = len(anns)
    u = rng.random(n)
    kind = rng.integers(0, len(TYPES), n)
    shift = rng.uniform(-JITTER, JITTER, (n, 4))       # dx0, dy0, dx1, dy1 as fractions of w / h
    other = rng.integers(0, len(cat_ids) - 1, n)         # index into the other K-1 classes

    counts = {"p": p, "seed": seed, "boxes_in": n, "boxes_out": 0, "corrupted": 0,
              "by_type": {t: 0 for t in TYPES},
              "by_class": {names[c]: {"boxes": 0, **{t: 0 for t in TYPES}} for c in cat_ids},
              "relabel_to": {names[c]: 0 for c in cat_ids}}
    out = []
    for i, a in enumerate(anns):
        cname = names[a["category_id"]]
        counts["by_class"][cname]["boxes"] += 1
        if u[i] >= p:
            out.append(a)
            continue
        t = TYPES[kind[i]]
        counts["corrupted"] += 1
        counts["by_type"][t] += 1
        counts["by_class"][cname][t] += 1
        if t == "drop":
            continue
        b = dict(a)
        if t == "relabel":
            rest = [c for c in cat_ids if c != a["category_id"]]
            b["category_id"] = rest[other[i]]
            counts["relabel_to"][names[b["category_id"]]] += 1
        else:
            W, H = size[a["image_id"]]
            x, y, w, h = a["bbox"]
            x0 = min(max(x + shift[i, 0] * w, 0.0), W)
            y0 = min(max(y + shift[i, 1] * h, 0.0), H)
            x1 = min(max(x + w + shift[i, 2] * w, 0.0), W)
            y1 = min(max(y + h + shift[i, 3] * h, 0.0), H)
            b["bbox"] = [x0, y0, x1 - x0, y1 - y0]
            b["area"] = (x1 - x0) * (y1 - y0)
            b.pop("segmentation", None)  # the polygon no longer matches the box; YOLO detection ignores it
        out.append(b)
    counts["boxes_out"] = len(out)
    new = {k: v for k, v in coco.items() if k != "annotations"}
    new["annotations"] = out
    return new, counts


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--p", type=float, required=True)
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--counts", required=True)
    args = ap.parse_args()
    with open(args.inp) as f:
        coco = json.load(f)
    new, counts = corrupt(coco, args.p, args.seed)
    with open(args.out, "w") as f:
        json.dump(new, f)
    with open(args.counts, "w") as f:
        json.dump(counts, f, indent=1)
    print(f"p={args.p}: {counts['corrupted']}/{counts['boxes_in']} boxes corrupted {counts['by_type']}, "
          f"{counts['boxes_out']} kept", file=sys.stderr)


if __name__ == "__main__":
    main()
