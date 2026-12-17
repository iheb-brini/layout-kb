"""Page lists for E-B6-02. Standard library only.

  probe:  python select_pages.py probe --manifest probe/manifest.csv --probe-dir probe --out pages.tsv
  odb:    python select_pages.py odb --gt-json OmniDocBench.json --images-dir DIR --out pages.tsv --gt-out gt.json
          [--subset N]   fixed random subset, seed 0, stratified by page_attribute.data_source (proportional,
                         largest remainder, at least 1 page per source); 0 = all pages
          [--limit N]    first N pages of the (subset) list, for a smoke test
The pages keep the order of OmniDocBench.json. pages.tsv = stem<TAB>image path; gt.json = the matching GT entries.
"""
import argparse
import csv
import json
import os
import random


def stratified(gt, n, seed=0):
    by = {}
    for i, s in enumerate(gt):
        by.setdefault(s["page_info"]["page_attribute"].get("data_source", "unknown"), []).append(i)
    total = len(gt)
    quota = {k: max(1, n * len(v) // total) for k, v in by.items()}
    rem = sorted(by, key=lambda k: -((n * len(by[k]) / total) - (n * len(by[k]) // total)))
    i = 0
    while sum(quota.values()) < n:
        k = rem[i % len(rem)]
        if quota[k] < len(by[k]):
            quota[k] += 1
        i += 1
    rng = random.Random(seed)
    pick = []
    for k in sorted(by):
        pick += rng.sample(by[k], quota[k])
    return sorted(pick), quota


def main():
    p = argparse.ArgumentParser()
    p.add_argument("what", choices=["probe", "odb"])
    p.add_argument("--manifest"); p.add_argument("--probe-dir")
    p.add_argument("--gt-json"); p.add_argument("--images-dir"); p.add_argument("--gt-out")
    p.add_argument("--subset", type=int, default=0); p.add_argument("--limit", type=int, default=0)
    p.add_argument("--out", required=True)
    a = p.parse_args()
    if a.what == "probe":
        rows = list(csv.DictReader(open(a.manifest, encoding="utf-8")))
        lines = [(os.path.splitext(os.path.basename(r["file"]))[0], os.path.join(os.path.abspath(a.probe_dir), r["file"]))
                 for r in rows]
    else:
        gt = json.load(open(a.gt_json, encoding="utf-8"))
        idx = list(range(len(gt)))
        if a.subset:
            idx, quota = stratified(gt, a.subset)
            print("subset per data_source:", json.dumps(quota, sort_keys=True))
        if a.limit:
            idx = idx[:a.limit]
        sel = [gt[i] for i in idx]
        json.dump(sel, open(a.gt_out, "w", encoding="utf-8"), ensure_ascii=False)
        lines = []
        for s in sel:
            name = os.path.basename(s["page_info"]["image_path"])
            lines.append((os.path.splitext(name)[0], os.path.join(a.images_dir, name)))
    with open(a.out, "w", encoding="utf-8") as f:
        for s, path in lines:
            assert "\t" not in s and os.path.exists(path), path
            f.write(f"{s}\t{path}\n")
    print(f"{len(lines)} pages -> {a.out}")


if __name__ == "__main__":
    main()
