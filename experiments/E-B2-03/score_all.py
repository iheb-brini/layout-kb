#!/usr/bin/env python3
"""E-B2-03: score every (dataset, view, method) with the one scorer and write the comparison tables.

  python score_all.py --work $DATA_ROOT/E-B2-03 --run RUN_DIR --scorer-python PY --eval-coco eval_coco.py \
      --views views.py --doclaynet-gt test.json --doclaynet-preds m1=path,m2=path,... \
      --m6doc-gt M6Doc/instances_test2017.json --m6doc-map m6doc_to_doclaynet.json

Views:
  doclaynet/native     DocLayNet test, 11 classes, the existing test predictions of E-B2-02 / E-B2-04
  doclaynet/agnostic   same, every box one class
  m6doc/mapped-ignore  M6Doc test relabelled to DocLayNet classes; unmapped M6Doc classes are ignore regions
  m6doc/mapped-drop    same, unmapped M6Doc boxes removed (a prediction on them is an FP)
  m6doc/agnostic       all M6Doc boxes (74 classes) vs all predictions, one class
Scorer for every view: experiments/E-B2-02/eval_coco.py (pycocotools COCOeval bbox, default parameters).
"""
import argparse
import json
import os
import subprocess

METHODS = ["doclayout-yolo", "yolo-doclaynet", "aryn-deformable-detr", "docling-heron",
           "ours-doclayout-yolo-15ep", "ours-rtdetrv2-r50-12ep"]


def kendall(a, b):
    """Kendall tau-a between two score lists over the same items (no tie correction)."""
    n, s = len(a), 0
    for i in range(n):
        for j in range(i + 1, n):
            x, y = a[i] - a[j], b[i] - b[j]
            s += (x * y > 0) - (x * y < 0)
    return s / (n * (n - 1) / 2)


def main():
    ap = argparse.ArgumentParser()
    for k in ["work", "run", "scorer-python", "eval-coco", "views", "doclaynet-gt", "doclaynet-preds", "m6doc-gt", "m6doc-map"]:
        ap.add_argument("--" + k, required=True)
    a = ap.parse_args()
    sc = os.path.join(a.work, "scores"); os.makedirs(sc, exist_ok=True)

    def run(cmd):
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)

    def score(gt, pred, out, method, split):
        if not os.path.exists(out):
            run([a.scorer_python, a.eval_coco, "--gt", gt, "--pred", pred, "--out", out, "--method", method, "--split", split])
        return json.load(open(out))

    def agn(gt, pred, tag):
        g, p = os.path.join(sc, f"{tag}.gt.json"), os.path.join(sc, f"{tag}.pred.json")
        if not os.path.exists(p):
            run([a.scorer_python, a.views, "agnostic", "--gt", gt, "--pred", pred, "--out-gt", g, "--out-pred", p])
        return g, p

    res = {}
    dpred = dict(kv.split("=", 1) for kv in a.doclaynet_preds.split(","))
    for m in METHODS:
        res[("doclaynet", "native", m)] = score(a.doclaynet_gt, dpred[m], f"{sc}/doclaynet-native-{m}.json", m, "test")
        g, p = agn(a.doclaynet_gt, dpred[m], f"doclaynet-agnostic-{m}")
        res[("doclaynet", "agnostic", m)] = score(g, p, f"{sc}/doclaynet-agnostic-{m}.json", m, "test")

    gts = {}
    for mode in ["ignore", "drop"]:
        gts[mode] = os.path.join(a.work, f"m6doc_gt_dln_{mode}.json")
        if not os.path.exists(gts[mode]):
            run([a.scorer_python, a.views, "gt-mapped", "--gt", a.m6doc_gt, "--map", a.m6doc_map,
                 "--dln-cats", a.doclaynet_gt, "--out", gts[mode], "--unmapped", mode])
    for m in METHODS:
        pred = os.path.join(a.work, "preds", "m6doc", m, "pred.json")
        for mode in ["ignore", "drop"]:
            res[("m6doc", f"mapped-{mode}", m)] = score(gts[mode], pred, f"{sc}/m6doc-mapped-{mode}-{m}.json", m, "test")
        g, p = agn(a.m6doc_gt, pred, f"m6doc-agnostic-{m}")
        res[("m6doc", "agnostic", m)] = score(g, p, f"{sc}/m6doc-agnostic-{m}.json", m, "test")

    views = [("doclaynet", "native"), ("doclaynet", "agnostic"), ("m6doc", "mapped-ignore"),
             ("m6doc", "mapped-drop"), ("m6doc", "agnostic")]
    speed = {m: json.load(open(os.path.join(a.work, "preds", "m6doc", m, "run.json"))) for m in METHODS}
    metrics = {"views": {f"{d}/{v}": {m: {k: res[(d, v, m)][k] for k in ("coco-map", "coco-map-50", "coco-map-75")}
                                      | {"per_class_ap": res[(d, v, m)]["per_class_ap"]} for m in METHODS} for d, v in views},
               "speed_m6doc": speed}
    base = [res[("doclaynet", "native", m)]["coco-map"] for m in METHODS]
    metrics["kendall_tau_vs_doclaynet_native"] = {
        f"{d}/{v}": round(kendall(base, [res[(d, v, m)]["coco-map"] for m in METHODS]), 3) for d, v in views}
    json.dump(metrics, open(os.path.join(a.run, "metrics.json"), "w"), indent=2)

    with open(os.path.join(a.run, "table.md"), "w") as f:
        f.write("COCO mAP@[.5:.95] in percent (AP50 in brackets); one scorer (E-B2-02 eval_coco.py) for every cell.\n\n")
        f.write("| method | " + " | ".join(f"{d} {v}" for d, v in views) + " | M6Doc s/page | peak GPU MB |\n")
        f.write("|---|" + "---|" * (len(views) + 2) + "\n")
        for m in METHODS:
            f.write(f"| {m} | " + " | ".join(f"{res[(d, v, m)]['coco-map']:.1f} ({res[(d, v, m)]['coco-map-50']:.1f})" for d, v in views)
                    + f" | {speed[m]['s_per_image']:.3f} | {speed[m]['peak_above_idle_mb']} |\n")
        f.write("\nRank per view (1 = best mAP):\n\n| method | " + " | ".join(f"{d} {v}" for d, v in views) + " |\n|---|" + "---|" * len(views) + "\n")
        ranks = {}
        for d, v in views:
            order = sorted(METHODS, key=lambda m: -res[(d, v, m)]["coco-map"])
            ranks[(d, v)] = {m: i + 1 for i, m in enumerate(order)}
        for m in METHODS:
            f.write(f"| {m} | " + " | ".join(str(ranks[(d, v)][m]) for d, v in views) + " |\n")
        f.write("\nKendall tau (tau-a) of each view's mAP ranking against DocLayNet native: "
                + ", ".join(f"{k} {t}" for k, t in metrics["kendall_tau_vs_doclaynet_native"].items()) + "\n")
    print(open(os.path.join(a.run, "table.md")).read())


if __name__ == "__main__":
    main()
