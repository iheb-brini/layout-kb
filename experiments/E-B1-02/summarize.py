#!/usr/bin/env python3
"""Collect the condition files into metrics.json and table.md, and compare with eval_coco.py."""
import glob
import json
import os
import sys

import perturb

full, check, run = sys.argv[1:4]
d = {c: json.load(open(f"{full}/{c}.json")) for c in perturb.CONDITIONS}
agree = {}
for f in sorted(glob.glob(f"{check}/eval_coco-*.json")):
    c, e = os.path.basename(f)[len("eval_coco-"):-5], json.load(open(f))
    diff = [abs(e["all_stats"][k] - v) for k, v in d[c]["stats"].items()] + [abs(e["per_class_ap"][k] - v["AP"]) for k, v in d[c]["per_class"].items()]
    agree[c] = {"eval_coco_map": e["coco-map"], "largest_difference": round(max(diff), 4)}
assert agree and all(v["largest_difference"] <= 0.011 for v in agree.values()), agree
json.dump({"experiment": "E-B1-02", "status": "done", "unit": "pct", "dataset": "doclaynet val", "n_images": 6489,
           "scorer": "pycocotools COCOeval bbox, default params (IoU .50:.95, maxDets 100)", "agreement_with_eval_coco": agree,
           "conditions": d}, open(f"{run}/metrics.json", "w"), indent=1)
cols = ["AP", "AP50", "AP75", "AP_small", "AP_medium", "AP_large"]
with open(f"{run}/table.md", "w") as f:
    f.write("| Condition | mAP | AP50 | AP75 | Small | Medium | Large | Mean IoU |\n| --- |" + " ---: |" * 7 + "\n")
    for c, r in d.items():
        f.write(f"| {c} | " + " | ".join("-" if r["stats"][k] is None else f"{r['stats'][k]:.1f}" for k in cols) + f" | {r.get('iou', {}).get('mean', '')} |\n")
    f.write("\nPer-class AP\n\n| Condition | " + " | ".join(perturb.NAMES.values()) + " |\n| --- |" + " ---: |" * 11 + "\n")
    for c, r in d.items():
        f.write(f"| {c} | " + " | ".join("-" if v["AP"] is None else f"{v['AP']:.1f}" for v in r["per_class"].values()) + " |\n")
print(open(f"{run}/table.md").read(), agree)
