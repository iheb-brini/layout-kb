#!/usr/bin/env python3
"""Convert DocLayNet COCO annotations to the YOLO txt layout used by DocLayout-YOLO / Ultralytics.

Input  (DocLayNet core, github.com/DS4SD/DocLayNet README "Download"): COCO/{train,val,test}.json, PNG/<hash>.png
Output (under --out, normally $DATA_ROOT/doclaynet/yolo/):
  images/<split>/<hash>.png   symlinks to the original PNGs (no copy)
  labels/<split>/<hash>.txt   one line per box: "<class> <cx> <cy> <w> <h>", normalised to [0, 1]
  <split>.txt                 absolute image paths, one per line
  doclaynet_kb.yaml           dataset file for the trainer (absolute path, 11 names in DocLayNet id order)
  classes.json                YOLO index -> DocLayNet category id and name
  stats.json                  images, boxes and skipped boxes per split

Ultralytics finds a label by replacing /images/ with /labels/ in the image path
(doclayout_yolo/data/utils.py, img2label_paths), hence the parallel trees.
YOLO class index i is the i-th category when sorted by DocLayNet category_id, so the 11 original
class names stay in their original order. Standard library only.
"""
import argparse
import json
import os
import sys

# DocLayNet's 11 classes in category_id order (1..11). The same order appears in
# DocLayout-YOLO's doclayout_yolo/cfg/datasets/doclaynet.yaml (names 0..10).
EXPECTED = ["Caption", "Footnote", "Formula", "List-item", "Page-footer", "Page-header",
            "Picture", "Section-header", "Table", "Text", "Title"]


def convert_split(split, coco_dir, png_dir, out):
    with open(os.path.join(coco_dir, f"{split}.json")) as f:
        coco = json.load(f)
    cats = sorted(coco["categories"], key=lambda c: c["id"])
    names = [c["name"] for c in cats]
    if len(names) != 11:
        sys.exit(f"{split}: expected 11 categories, found {len(names)}: {names}")
    if names != EXPECTED:
        print(f"WARNING {split}: category names differ from the expected list: {names}", file=sys.stderr)
    cat2idx = {c["id"]: i for i, c in enumerate(cats)}

    img_dir = os.path.join(out, "images", split)
    lab_dir = os.path.join(out, "labels", split)
    os.makedirs(img_dir, exist_ok=True)
    os.makedirs(lab_dir, exist_ok=True)

    anns = {}
    for a in coco["annotations"]:
        anns.setdefault(a["image_id"], []).append(a)

    n_box = n_skip = n_missing = 0
    listing = []
    for im in coco["images"]:
        fn, W, H = im["file_name"], float(im["width"]), float(im["height"])
        src = os.path.join(png_dir, fn)
        if not os.path.exists(src):
            n_missing += 1
            continue
        dst = os.path.join(img_dir, fn)
        if os.path.islink(dst) or os.path.exists(dst):
            if os.path.realpath(dst) != os.path.realpath(src):
                os.remove(dst)
                os.symlink(src, dst)
        else:
            os.symlink(src, dst)
        lines = []
        for a in anns.get(im["id"], []):
            if a.get("iscrowd", 0):
                n_skip += 1
                continue
            x, y, w, h = a["bbox"]
            x0, y0 = max(0.0, x), max(0.0, y)
            x1, y1 = min(W, x + w), min(H, y + h)
            if x1 <= x0 or y1 <= y0:
                n_skip += 1
                continue
            cx, cy = (x0 + x1) / 2 / W, (y0 + y1) / 2 / H
            bw, bh = (x1 - x0) / W, (y1 - y0) / H
            lines.append(f"{cat2idx[a['category_id']]} {cx:.6f} {cy:.6f} {bw:.6f} {bh:.6f}")
            n_box += 1
        stem = os.path.splitext(fn)[0]
        with open(os.path.join(lab_dir, stem + ".txt"), "w") as f:
            f.write("\n".join(lines) + ("\n" if lines else ""))
        listing.append(os.path.abspath(dst))

    with open(os.path.join(out, f"{split}.txt"), "w") as f:
        f.write("\n".join(listing) + "\n")
    stats = {"images_in_json": len(coco["images"]), "images_written": len(listing),
             "images_missing_png": n_missing, "boxes_written": n_box, "boxes_skipped": n_skip}
    print(f"{split}: {stats}")
    return cats, stats


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--coco-dir", required=True, help="DocLayNet COCO/ directory")
    ap.add_argument("--png-dir", required=True, help="DocLayNet PNG/ directory")
    ap.add_argument("--out", required=True, help="output root, e.g. $DATA_ROOT/doclaynet/yolo")
    ap.add_argument("--splits", nargs="+", default=["train", "val", "test"])
    args = ap.parse_args()
    out = os.path.abspath(args.out)
    os.makedirs(out, exist_ok=True)

    all_stats, cats_ref = {}, None
    for s in args.splits:
        cats, st = convert_split(s, args.coco_dir, args.png_dir, out)
        if cats_ref is None:
            cats_ref = cats
        elif [(c["id"], c["name"]) for c in cats] != [(c["id"], c["name"]) for c in cats_ref]:
            sys.exit(f"category list of {s} differs from {args.splits[0]}")
        all_stats[s] = st
        if st["images_missing_png"]:
            sys.exit(f"{s}: {st['images_missing_png']} PNG files listed in the json are missing")

    names = [c["name"] for c in cats_ref]
    # YAML written by hand (no PyYAML needed); names are plain words, quoted anyway.
    with open(os.path.join(out, "doclaynet_kb.yaml"), "w") as f:
        f.write("# Written by experiments/E-B2-04/coco_to_yolo.py from the DocLayNet COCO json files.\n")
        f.write(f"path: {out}\n")
        for s, key in (("train", "train"), ("val", "val"), ("test", "test")):
            if s in args.splits:
                f.write(f"{key}: {s}.txt\n")
        f.write("names:\n")
        for i, n in enumerate(names):
            f.write(f"  {i}: \"{n}\"\n")
    with open(os.path.join(out, "classes.json"), "w") as f:
        json.dump([{"index": i, "category_id": c["id"], "name": c["name"]} for i, c in enumerate(cats_ref)], f, indent=1)
    with open(os.path.join(out, "stats.json"), "w") as f:
        json.dump(all_stats, f, indent=1)
    print(f"wrote {out}/doclaynet_kb.yaml with names {names}")


if __name__ == "__main__":
    main()
