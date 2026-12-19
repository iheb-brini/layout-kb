#!/usr/bin/env python3
"""E-B7-03 add-on (approved 2026-12-19): a seeded subset of the TextBite test split, so that
PaddleOCR-VL zero-shot (141.7 s/page, too slow for all 964 pages) and the three DocLayNet detectors
can be scored on the same pages. Standard library only.

  draw         --gt test.json --n N [--seed 0] --out pages.json
               Orders the test pages by sha256("test-subset-s<seed>:<NFC file name>") (the pack's
               convention, see make_splits.py) and keeps the first N. The order does not depend on the
               Python version, and the subset for a smaller N is a prefix of the one for a larger N.
  filter-coco  --in coco.json --pages pages.json --out sub.json
               COCO GT (test.json or test_doclaynet_space.json) restricted to the subset; image order
               and ids of the input are kept.
  filter-pagelist --in test_pagelist.json --pages pages.json --out sub_pagelist.json
               The page list E-B6-01 paddleocrvl_infer.py reads, restricted to the subset (input order).
  filter-named --in named.json --gt sub.json --out sub_named.json
               views.py "named" predictions restricted to the image ids of the subset GT.
"""
import argparse
import hashlib
import json
import os
import unicodedata


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def dump(o, p, indent=None):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(o, f, ensure_ascii=False, indent=indent)


def key(seed, name):
    return hashlib.sha256(f"test-subset-s{seed}:{unicodedata.normalize('NFC', name)}".encode()).hexdigest()


def draw(a):
    names = sorted(im["file_name"] for im in load(a.gt)["images"])
    order = sorted(names, key=lambda n: key(a.seed, n))
    pages = order[: a.n]
    out = {"dataset": "textbite", "split": "test", "source_gt": os.path.basename(a.gt), "test_pages": len(names),
           "n": len(pages), "seed": a.seed,
           "rule": f"test pages ordered by sha256('test-subset-s{a.seed}:<NFC file_name>'), first {a.n} kept "
                   "(experiments/E-B7-03/subset.py draw; hash ordering as in make_splits.py)",
           "sha256_of_sorted_list": hashlib.sha256("\n".join(sorted(pages)).encode()).hexdigest(),
           "pages": pages}
    dump(out, a.out, indent=1)
    print(f"draw: {len(pages)} of {len(names)} test pages -> {a.out}")


def pageset(p):
    return set(load(p)["pages"])


def filter_coco(a):
    gt, keep = load(a.inp), pageset(a.pages)
    imgs = [im for im in gt["images"] if im["file_name"] in keep]
    if len(imgs) != len(keep):
        raise SystemExit(f"{len(keep) - len(imgs)} subset pages are not in {a.inp}")
    ids = {im["id"] for im in imgs}
    out = dict(gt, images=imgs, annotations=[an for an in gt.get("annotations", []) if an["image_id"] in ids])
    dump(out, a.out)
    print(f"filter-coco: {len(imgs)} images, {len(out['annotations'])} boxes -> {a.out}")


def filter_pagelist(a):
    pl, keep = load(a.inp), pageset(a.pages)
    out = [s for s in pl if os.path.basename(s["page_info"]["image_path"]) in keep]
    if len(out) != len(keep):
        raise SystemExit(f"{len(keep) - len(out)} subset pages are not in {a.inp}")
    dump(out, a.out)
    print(f"filter-pagelist: {len(out)} pages -> {a.out}")


def filter_named(a):
    ids = {im["id"] for im in load(a.gt)["images"]}
    named = load(a.inp)
    out = [p for p in named if p["image_id"] in ids]
    dump(out, a.out)
    print(f"filter-named: {len(out)} of {len(named)} boxes on {len({p['image_id'] for p in out})} of {len(ids)} pages -> {a.out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("draw"); p.add_argument("--gt", required=True); p.add_argument("--n", type=int, required=True)
    p.add_argument("--seed", type=int, default=0); p.add_argument("--out", required=True)
    for c in ("filter-coco", "filter-pagelist"):
        p = sp.add_parser(c); p.add_argument("--in", dest="inp", required=True)
        p.add_argument("--pages", required=True); p.add_argument("--out", required=True)
    p = sp.add_parser("filter-named"); p.add_argument("--in", dest="inp", required=True)
    p.add_argument("--gt", required=True); p.add_argument("--out", required=True)
    a = ap.parse_args()
    {"draw": draw, "filter-coco": filter_coco, "filter-pagelist": filter_pagelist, "filter-named": filter_named}[a.cmd](a)


if __name__ == "__main__":
    main()
