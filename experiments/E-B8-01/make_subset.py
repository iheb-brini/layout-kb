#!/usr/bin/env python3
"""Pick N random DocLayNet test pages (fixed seed) and write the ground truth for each geometry.

Writes OUT/gt-clean.json (used by every condition except skew) and OUT/gt-skew-{1,2,3}.json (boxes rotated with the
page, then enclosed again in an upright box).
"""
import argparse
import collections
import copy
import json
import os
import random

from degrade import LEVELS, rotate_box


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--n", type=int, default=500)
    ap.add_argument("--seed", type=int, default=801)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    g = json.load(open(a.gt))
    ids = sorted(im["id"] for im in g["images"])
    keep = set(random.Random(a.seed).sample(ids, a.n))
    sub = {"info": g.get("info", {}), "licenses": g.get("licenses", []), "categories": g["categories"],
           "images": [im for im in g["images"] if im["id"] in keep],
           "annotations": [x for x in g["annotations"] if x["image_id"] in keep]}
    json.dump(sub, open(f"{a.out}/gt-clean.json", "w"))
    size = {im["id"]: (im["width"], im["height"]) for im in sub["images"]}
    for i, deg in enumerate(LEVELS["skew"], 1):
        r = copy.deepcopy(sub)
        for x in r["annotations"]:
            x["bbox"] = rotate_box(x["bbox"], deg, *size[x["image_id"]])
            x["area"] = x["bbox"][2] * x["bbox"][3]
            x.pop("segmentation", None)
        json.dump(r, open(f"{a.out}/gt-skew-{i}.json", "w"))
    names = {c["id"]: c["name"] for c in g["categories"]}
    stats = {"n_images": len(sub["images"]), "n_boxes": len(sub["annotations"]), "seed": a.seed,
             "doc_category": collections.Counter(im["doc_category"] for im in sub["images"]),
             "boxes_per_class": collections.Counter(names[x["category_id"]] for x in sub["annotations"])}
    json.dump(stats, open(f"{a.out}/subset.json", "w"), indent=1)
    print(json.dumps(stats, indent=1))


if __name__ == "__main__":
    main()
