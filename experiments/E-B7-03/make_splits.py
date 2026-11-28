#!/usr/bin/env python3
"""Write the fixed, seeded splits and training subsets of E-B7-03. Standard library only.

The files it wrote on 2026-11-28 are committed as splits/horae-lsv2.json and splits/textbite.json;
setup.sh uses those committed files and never regenerates them. This script documents (and can
re-create) how they were made.

Ordering is by sha256("<tag>:<name>") instead of random.shuffle, so the result does not depend on
the Python version.

  horae     --coco all.json     No official split ships with the Zenodo record (README lists
                                train/val/test.csv but metadata.zip has none). Pages are grouped by
                                manuscript (file-name prefix before the folio part, see ms_key);
                                groups are ordered by hash and filled into test (>= 20 % of pages),
                                then val (>= 10 %), the rest is train.
  textbite  --dev dev.json      Official split: dev / test (Zenodo; arXiv 2503.16664 Sec. 3).
                                val = 200 handwritten + 800 printed dev pages (the sizes of the
                                paper's Sec. 4 validation set; its page list is not published),
                                train = dev minus val.
Training subsets (both): for draw d, train pages ordered by hash("subset-d<d>:<name>"); n10 = first
10, n50 = first 50, so n10 is inside n50 for the same draw. "all" = the whole train split.
"""
import argparse
import hashlib
import json
import re
import unicodedata

SIZES = (10, 50)
DRAWS = (0, 1, 2)


def nfc(s):
    return unicodedata.normalize("NFC", s)


def h(tag, name):
    return hashlib.sha256(f"{tag}:{nfc(name)}".encode()).hexdigest()


def sha_names(names):
    return hashlib.sha256("\n".join(sorted(nfc(n) for n in names)).encode()).hexdigest()


FOLIO = re.compile(r"_(f|fol|seq|p|vue|Page|plat|contreplat|dos|Fly)(_|$)")


def ms_key(file_name):
    """Approximate manuscript id from the HORAE naming scheme
    {country}_{city}_{institution}_{shelfmark}_{folio}.jpg (HORAE README, 'File Naming Convention')."""
    stem = nfc(file_name).rsplit(".", 1)[0]
    m = FOLIO.search(stem)
    if m:
        return stem[: m.start()]
    return re.sub(r"_[0-9]+[A-Za-z]?(-[0-9]+[A-Za-z]?)?$", "", stem)


def subsets(train, seed):
    out = {}
    for n in SIZES:
        out[f"n{n}"] = {}
        for d in DRAWS:
            order = sorted(train, key=lambda x: h(f"subset-s{seed}-d{d}", x))
            out[f"n{n}"][f"d{d}"] = order[:n]
    return out


def horae(a):
    coco = json.load(open(a.coco, encoding="utf-8"))
    names = sorted(im["file_name"] for im in coco["images"])
    groups = {}
    for n in names:
        groups.setdefault(ms_key(n), []).append(n)
    order = sorted(groups, key=lambda g: h(f"group-s{a.seed}", g))
    total = len(names)
    test, val, train = [], [], []
    for g in order:
        if len(test) < 0.20 * total:
            test += groups[g]
        elif len(val) < 0.10 * total:
            val += groups[g]
        else:
            train += groups[g]
    sp = {"dataset": "horae-lsv2", "zenodo_record": "https://zenodo.org/records/16919911",
          "made_by": "experiments/E-B7-03/make_splits.py horae", "seed": a.seed,
          "method": "manuscript-grouped split by sha256 order of groups; test >= 20 %, val >= 10 % of pages",
          "counts": {"train": len(train), "val": len(val), "test": len(test), "groups": len(groups)},
          "train": sorted(train), "val": sorted(val), "test": sorted(test),
          "subsets": subsets(sorted(train), a.seed)}
    json.dump(sp, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(sp["counts"])


def textbite(a):
    dev = json.load(open(a.dev, encoding="utf-8"))
    hw = sorted(im["file_name"] for im in dev["images"] if im.get("handwritten"))
    pr = sorted(im["file_name"] for im in dev["images"] if not im.get("handwritten"))
    val = sorted(sorted(hw, key=lambda x: h(f"val-s{a.seed}", x))[:200]
                 + sorted(pr, key=lambda x: h(f"val-s{a.seed}", x))[:800])
    vs = set(val)
    train = sorted(n for n in hw + pr if n not in vs)
    sp = {"dataset": "textbite", "zenodo_record": "https://zenodo.org/records/15746283",
          "made_by": "experiments/E-B7-03/make_splits.py textbite", "seed": a.seed,
          "method": "test = official coco/test.json; val = 200 handwritten + 800 printed dev pages by sha256 order; train = dev minus val",
          "counts": {"dev": len(hw) + len(pr), "dev_handwritten": len(hw), "train": len(train), "val": len(val),
                     "val_handwritten": len(set(hw) & vs)},
          "test": "official coco/test.json (964 pages)",
          "train": "dev minus val", "train_sha256": sha_names(train),
          "val": val, "subsets": subsets(train, a.seed)}
    json.dump(sp, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(sp["counts"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("horae"); p.add_argument("--coco", required=True)
    p.add_argument("--out", required=True); p.add_argument("--seed", type=int, default=0)
    p = sub.add_parser("textbite"); p.add_argument("--dev", required=True)
    p.add_argument("--out", required=True); p.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    {"horae": horae, "textbite": textbite}[a.cmd](a)


if __name__ == "__main__":
    main()
