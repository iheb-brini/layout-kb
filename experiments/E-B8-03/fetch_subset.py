#!/usr/bin/env python3
"""E-B8-03: read the DocLayNet raw tar stream from stdin and keep only what the experiment needs.

Input: the uncompressed tar stream of the Drive archive ds-doclaynet (8 parts
datasets/doclaynet/E-B2-04-doclaynet-raw.tar.zst.part-00..07), piped as
    for p in parts; do rclone cat ...; done | zstd -d | python -I fetch_subset.py --out DIR --lists DIR
The COCO json files come first in the tar (doclaynet/raw/COCO/{test,train,val}.json), then all PNGs sorted by name.

Subsets (fixed, seed 0, numpy.random.default_rng):
  train: round(0.09 * N_train) pages drawn without replacement from the train images sorted by image id;
  val:   1,000 pages drawn the same way from the val images (checkpoint selection only);
  test:  the full test split.
Output:
  DIR/COCO/train.json  subset of train.json (images + their annotations, categories unchanged)
  DIR/COCO/val.json    1,000-page subset of val.json
  DIR/COCO/test.json   full test.json (as streamed)
  DIR/PNG/<hash>.png   only the PNGs of the three sets
  LISTS/subset_train_9pct_seed0.txt, LISTS/subset_val_1000_seed0.txt   file names, one per line (sorted)
  DIR/fetch_stats.json counts and sha256 of the three original json members
Untrusted input: member names are checked against a fixed pattern and written by basename only.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import tarfile

import numpy as np

TRAIN_FRAC = 0.09
N_VAL = 1000
SEED = 0
PNG_RE = re.compile(r"^doclaynet/raw/PNG/([0-9a-f]{64}\.png)$")
JSON_RE = re.compile(r"^doclaynet/raw/COCO/(train|val|test)\.json$")


def pick(images, n, seed=SEED):
    """Images sorted by id; n of them drawn without replacement with default_rng(seed). Returned sorted by id."""
    ims = sorted(images, key=lambda im: im["id"])
    idx = np.sort(np.random.default_rng(seed).choice(len(ims), size=n, replace=False))
    return [ims[i] for i in idx]


def subset_coco(coco, images):
    keep = {im["id"] for im in images}
    return {k: v for k, v in coco.items() if k not in ("images", "annotations")} | {
        "images": images, "annotations": [a for a in coco["annotations"] if a["image_id"] in keep]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--lists", required=True, help="where the subset page lists go (experiments/E-B8-03)")
    args = ap.parse_args()
    coco_dir, png_dir = os.path.join(args.out, "COCO"), os.path.join(args.out, "PNG")
    os.makedirs(coco_dir, exist_ok=True)
    os.makedirs(png_dir, exist_ok=True)

    raw, sha, keep_png, stats = {}, {}, None, {"members": 0, "png_seen": 0, "png_kept": 0}
    with tarfile.open(fileobj=sys.stdin.buffer, mode="r|") as tf:
        for m in tf:
            stats["members"] += 1
            if not m.isfile():
                continue
            mj = JSON_RE.match(m.name)
            if mj:
                b = tf.extractfile(m).read()
                sha[mj.group(1)] = hashlib.sha256(b).hexdigest()
                raw[mj.group(1)] = b
                print(f"read {m.name} ({len(b)} B)", flush=True)
                continue
            mp = PNG_RE.match(m.name)
            if not mp:
                continue
            stats["png_seen"] += 1
            if keep_png is None:  # first PNG: all three json files must have been read
                if set(raw) != {"train", "val", "test"}:
                    sys.exit(f"PNG before all COCO json files (have {sorted(raw)})")
                keep_png = build_subsets(raw, coco_dir, args.lists, stats)
                raw.clear()
            fn = mp.group(1)
            if fn in keep_png:
                with open(os.path.join(png_dir, fn), "wb") as f:
                    f.write(tf.extractfile(m).read())
                stats["png_kept"] += 1
            if stats["png_seen"] % 5000 == 0:
                print(f"{stats['png_seen']} PNGs seen, {stats['png_kept']} kept", flush=True)
    stats["json_sha256"] = sha
    stats["png_expected"] = len(keep_png or ())
    with open(os.path.join(args.out, "fetch_stats.json"), "w") as f:
        json.dump(stats, f, indent=1)
    print(json.dumps(stats, indent=1))
    if stats["png_kept"] != stats["png_expected"]:
        sys.exit(f"kept {stats['png_kept']} PNGs, expected {stats['png_expected']}")


def build_subsets(raw, coco_dir, lists_dir, stats):
    tr, va = json.loads(raw["train"]), json.loads(raw["val"])
    n_tr = round(TRAIN_FRAC * len(tr["images"]))
    tr_s, va_s = pick(tr["images"], n_tr), pick(va["images"], N_VAL)
    for name, coco, ims in (("train", tr, tr_s), ("val", va, va_s)):
        sub = subset_coco(coco, ims)
        with open(os.path.join(coco_dir, f"{name}.json"), "w") as f:
            json.dump(sub, f)
        stats[f"{name}_images_full"] = len(coco["images"])
        stats[f"{name}_images_subset"] = len(ims)
        stats[f"{name}_boxes_subset"] = len(sub["annotations"])
    with open(os.path.join(coco_dir, "test.json"), "wb") as f:
        f.write(raw["test"])
    te = json.loads(raw["test"])
    stats["test_images"] = len(te["images"])
    stats["test_boxes"] = len(te["annotations"])
    with open(os.path.join(lists_dir, "subset_train_9pct_seed0.txt"), "w") as f:
        f.write("\n".join(sorted(im["file_name"] for im in tr_s)) + "\n")
    with open(os.path.join(lists_dir, "subset_val_1000_seed0.txt"), "w") as f:
        f.write("\n".join(sorted(im["file_name"] for im in va_s)) + "\n")
    print(f"subsets: train {len(tr_s)}/{len(tr['images'])}, val {len(va_s)}/{len(va['images'])}, "
          f"test {len(te['images'])}", flush=True)
    return {im["file_name"] for im in tr_s + va_s + te["images"]}


if __name__ == "__main__":
    main()
