#!/usr/bin/env python3
"""Collect the follow-up (2026-12-19) scores of one model: sanity reruns, combined degradations, seed repeats, CIs.

    python score_ext.py NEW_DIR OLD_DIR CI_JSON METHOD OUT_JSON OUT_MD

NEW_DIR holds this run's pred-/score-<key>.json (key = condition, or condition.sK for seed offset K); OLD_DIR the
2026-12-16 run's files for the same model (seed 0 of noise-1/2 come from there).
"""
import json
import sys

import degrade

SANITY = ["clean", "blur-2", "noise-3"]
SEEDS = (0, 1, 2)


def load(path):
    return json.load(open(path))


def same_boxes(p, q):
    a, b = load(p), load(q)
    if a == b:
        return True, 0.0
    if len(a) != len(b):
        return False, None
    d = max(max(abs(x - y) for x, y in zip(u["bbox"] + [u["score"]], v["bbox"] + [v["score"]])) for u, v in zip(a, b))
    return False, d


def main():
    new, old, ci_path, method, out_json, out_md = sys.argv[1:7]
    sc = lambda d, k: load(f"{d}/score-{k}.json")  # noqa: E731
    sanity = {}
    for c in SANITY:
        same, diff = same_boxes(f"{new}/pred-{c}.json", f"{old}/pred-{c}.json")
        sanity[c] = {"old_map": sc(old, c)["coco-map"], "new_map": sc(new, c)["coco-map"],
                     "old_map50": sc(old, c)["coco-map-50"], "new_map50": sc(new, c)["coco-map-50"],
                     "identical_predictions": same, "max_abs_box_or_score_diff": diff}
    clean = sc(new, "clean")["coco-map"]
    combos = {}
    for c in degrade.COMBO_CONDITIONS:
        s = sc(new, c)
        kind, v = degrade.parse(c)
        combos[c] = {"kind": kind, "parts": degrade.COMBOS[kind], "values": v, "coco-map": s["coco-map"],
                     "coco-map-50": s["coco-map-50"], "drop": round(clean - s["coco-map"], 2),
                     "kept_pct": round(100 * s["coco-map"] / clean, 1), "per_class_ap": s["per_class_ap"]}
    seeds = {}
    for c in [x for x in degrade.CONDITIONS + degrade.COMBO_CONDITIONS if degrade.is_random(x)]:
        m = {}
        for k in SEEDS:
            key = c if k == 0 else f"{c}.s{k}"
            src = old if (k == 0 and c in degrade.CONDITIONS and c not in SANITY) else new
            m[k] = sc(src, key)["coco-map"]
        v = list(m.values())
        mean = sum(v) / len(v)
        seeds[c] = {"map_by_seed_offset": m, "mean": round(mean, 2), "min": min(v), "max": max(v),
                    "range": round(max(v) - min(v), 2), "mean_drop": round(clean - mean, 2)}
    ci = load(ci_path)
    d = {"experiment": "E-B8-01", "part": "follow-up 2026-12-19: combined degradations, seed repeats, bootstrap CIs",
         "method": method, "status": "done", "unit": "pct", "n_images": sc(new, "clean")["n_gt_images"],
         "scorer": sc(new, "clean")["scorer"], "clean_map": clean, "sanity_vs_20261216": sanity,
         "combined": combos, "seed_spread": seeds, "bootstrap": ci}
    json.dump(d, open(out_json, "w"), indent=1)
    with open(out_md, "w") as f:
        f.write("## Sanity: rerun vs 2026-12-16\n\n| Condition | Old mAP | New mAP | Same boxes |\n| --- | ---: | ---: | --- |\n")
        for c, r in sanity.items():
            f.write(f"| {c} | {r['old_map']} | {r['new_map']} | {'yes' if r['identical_predictions'] else 'no, max diff ' + str(r['max_abs_box_or_score_diff'])} |\n")
        f.write("\n## Combined degradations (parts applied left to right, each at the same level)\n\n"
                "| Degradation | Level | Values | mAP | AP50 | Drop |\n| --- | --- | --- | ---: | ---: | ---: |\n")
        f.write(f"| clean |  |  | {clean} | {sc(new, 'clean')['coco-map-50']} | 0.0 |\n")
        for c, r in combos.items():
            f.write(f"| {r['kind']} | {c.rsplit('-', 1)[1]} | {' / '.join(str(x) for x in r['values'])} | {r['coco-map']} | {r['coco-map-50']} | {r['drop']} |\n")
        f.write("\n## Seed spread (noise draw offsets 0, 1, 2; offset 0 = the 2026-12-16 pages)\n\n"
                "| Condition | s0 | s1 | s2 | Mean | Min-max | Range |\n| --- | ---: | ---: | ---: | ---: | --- | ---: |\n")
        for c, r in seeds.items():
            m = r["map_by_seed_offset"]
            f.write(f"| {c} | {m[0]} | {m[1]} | {m[2]} | {r['mean']} | {r['min']}-{r['max']} | {r['range']} |\n")
        f.write(f"\n## Page bootstrap ({ci['n_resamples']} resamples, seed {ci['seed']}, same resamples for every row)\n\n"
                "| Condition | mAP | 95% CI | Drop | Drop 95% CI |\n| --- | ---: | --- | ---: | --- |\n")
        for c, r in ci["conditions"].items():
            f.write(f"| {c} | {r['coco-map']} | {r['ci95'][0]}-{r['ci95'][1]} | {r['drop']} | {r['drop_ci95'][0]}-{r['drop_ci95'][1]} |\n")
    print(open(out_md).read())


if __name__ == "__main__":
    main()
