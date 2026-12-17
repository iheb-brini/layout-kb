#!/usr/bin/env python3
"""Write an image-only COCO json (no annotations) for a folder of page images.

The predictors of E-B2-02 / E-B2-04 read the image list and the category names from a COCO json,
so a json with DocLayNet's categories and no annotations lets them run on unlabelled pages
(the probe set, E-B2-01).

  python make_image_coco.py --images probe/pages --categories-from DocLayNet/COCO/test.json --out probe.json
"""
import argparse
import json
import os

import cv2

EXT = (".png", ".jpg", ".jpeg", ".tif", ".tiff")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--images", required=True)
    ap.add_argument("--categories-from", required=True, help="COCO json whose 'categories' are copied")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    with open(a.categories_from) as f:
        cats = json.load(f)["categories"]
    images = []
    for i, name in enumerate(sorted(n for n in os.listdir(a.images) if n.lower().endswith(EXT)), start=1):
        im = cv2.imread(os.path.join(a.images, name), cv2.IMREAD_UNCHANGED)
        if im is None:
            raise SystemExit(f"cannot read {name}")
        h, w = im.shape[:2]
        images.append({"id": i, "file_name": name, "width": w, "height": h})
    with open(a.out, "w") as f:
        json.dump({"images": images, "annotations": [], "categories": cats}, f)
    print(f"{len(images)} images, {len(cats)} categories -> {a.out}")


if __name__ == "__main__":
    main()
