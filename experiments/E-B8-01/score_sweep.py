#!/usr/bin/env python3
"""Collect the eval_coco.py outputs of one model into metrics.json and a Markdown table."""
import json
import sys

import degrade

score_dir, method, out_json, out_md = sys.argv[1:5]
s = {c: json.load(open(f"{score_dir}/score-{c}.json")) for c in degrade.CONDITIONS}
clean = s["clean"]["coco-map"]
rows = {}
for c in degrade.CONDITIONS:
    kind, v = degrade.parse(c)
    rows[c] = {"kind": kind, "value": v, "coco-map": s[c]["coco-map"], "coco-map-50": s[c]["coco-map-50"],
               "drop": round(clean - s[c]["coco-map"], 2), "kept_pct": round(100 * s[c]["coco-map"] / clean, 1),
               "per_class_ap": s[c]["per_class_ap"]}
deg = [r["coco-map"] for c, r in rows.items() if c != "clean"]
d = {"experiment": "E-B8-01", "method": method, "status": "done", "unit": "pct", "n_images": s["clean"]["n_gt_images"],
     "scorer": s["clean"]["scorer"], "clean_map": clean, "mean_degraded_map": round(sum(deg) / len(deg), 2),
     "conditions": rows}
json.dump(d, open(out_json, "w"), indent=1)
with open(out_md, "w") as f:
    f.write("| Degradation | Level | mAP | AP50 | Drop |\n| --- | --- | ---: | ---: | ---: |\n")
    for c, r in rows.items():
        f.write(f"| {r['kind']} | {'' if r['value'] is None else r['value']} | {r['coco-map']} | {r['coco-map-50']} | {r['drop']} |\n")
print(open(out_md).read())
