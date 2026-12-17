"""E-B5-01: metrics.json, config.yaml and table.md for one run folder (detection or structure).

Inputs are the files src/main.py --mode eval and tatr_hooks.py wrote into --pred:
<data_type>-coco-stats.json (COCO stats of the same COCOeval src/eval.py prints) and, for structure,
structure-per-table-metrics.json (src/eval.py --metrics_save_filepath, one dict per table).
Means over tables follow src/eval.py compute_metrics_summary (simple = no spanning cell in the GT).
"""
import argparse
import json
import os
import re

import numpy as np

PAPER = "arXiv 2110.00061v3 (CVPR 2022)"
README = "table-transformer README@16d124f, 'Evaluation Metrics'"
# Reported numbers: paper Table 3 (object detection metrics) and Table 4 (TSR metrics, Canonical, DETR);
# README table for the released weights.
REPORTED = {
    "det": {
        "paper": {"AP": 0.966, "AP50": 0.995, "AP75": 0.988, "AR": 0.981},
        "readme": {"AP": 0.970, "AP50": 0.995, "AP75": 0.989, "AR": 0.985},
    },
    "str": {
        "paper": {"AP": 0.912, "AP50": 0.971, "AP75": 0.948, "AR": 0.942,
                  "simple": {"acc_con": 0.9468, "grits_top": 0.9949, "grits_con": 0.9938, "grits_loc": 0.9922, "dar_con": 0.9893},
                  "complex": {"acc_con": 0.6944, "grits_top": 0.9752, "grits_con": 0.9763, "grits_loc": 0.9654, "dar_con": 0.9667},
                  "all": {"acc_con": 0.8138, "grits_top": 0.9845, "grits_con": 0.9846, "grits_loc": 0.9781, "dar_con": 0.9774}},
        "readme": {"AP": 0.902, "AP50": 0.970, "AP75": 0.941, "AR": 0.935,
                   "all": {"acc_con": 0.8243, "grits_top": 0.9849, "grits_con": 0.9850, "grits_loc": 0.9786}},
    },
}
TSR_KEYS = ["acc_con", "grits_top", "grits_con", "grits_loc", "dar_con_original", "dar_con",
            "grits_precision_top", "grits_recall_top", "grits_precision_con", "grits_recall_con",
            "grits_precision_loc", "grits_recall_loc"]


def f(v, nd=4):
    return "--" if v is None else f"{v:.{nd}f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--step", required=True)
    ap.add_argument("--run", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--wall-s", type=float, required=True)
    ap.add_argument("--weights", required=True)
    ap.add_argument("--smoke", default="0")
    ap.add_argument("--n", default="all")
    ap.add_argument("--tsr-subset", default="all", help="tables scored with GriTS (score_tsr.py --subset)")
    a = ap.parse_args()
    dt = "detection" if a.step == "det" else "structure"
    stats = json.load(open(os.path.join(a.pred, f"{dt}-coco-stats.json")))
    c = stats["coco_eval_bbox"]
    log = open(os.path.join(a.run, "log.txt"), errors="replace").read()
    m = {"experiment": "E-B5-01", "step": dt, "smoke": int(a.smoke), "n_requested": a.n,
         "num_images": stats.get("num_images"),
         "coco": {"AP": c["AP"], "AP50": c["AP50"], "AP75": c["AP75"], "AR": c["AR100"], "all12": c},
         "coco_per_category": stats.get("per_category"),
         "tsr_scored_tables": a.tsr_subset if a.step == "str" else None,
         "wall_s": a.wall_s, "gpu_hours": round(a.wall_s / 3600, 3),
         "scorer": "table-transformer src/main.py --mode eval (src/eval.py, detr/datasets/coco_eval.py)"}
    mline = re.search(r"COCO metrics summary: AP50: ([\d.]+), AP75: ([\d.]+), AP: ([\d.]+), AR: ([\d.]+)", log)
    if mline:
        m["printed_by_main_py"] = dict(zip(["AP50", "AP75", "AP", "AR"], map(float, mline.groups())))
    rep = REPORTED[a.step]
    rows = [f"| Metric | Reproduced | Paper ({PAPER}) | README (released weights) |", "| --- | --- | --- | --- |"]
    for k in ["AP", "AP50", "AP75", "AR"]:
        rows.append(f"| {k} ({'table detection' if a.step == 'det' else 'structure objects'}) | {f(m['coco'][k], 3)} "
                    f"| {f(rep['paper'][k], 3)} | {f(rep['readme'][k], 3)} |")
    if a.step == "str":
        per = json.load(open(os.path.join(a.pred, "structure-per-table-metrics.json")))
        groups = {"simple": [p for p in per if p["num_spanning_cells"] == 0],
                  "complex": [p for p in per if p["num_spanning_cells"] > 0], "all": per}
        tsr = {}
        for g, items in groups.items():
            tsr[g] = {"num_tables": len(items)}
            for k in TSR_KEYS:
                vals = [p[k] for p in items if k in p]
                tsr[g][k] = float(np.mean(vals)) if vals else None
        m["tsr"] = tsr
        # the summary src/eval.py prints (all tables), parsed from log.txt as a cross-check
        blk = log.split("Results on all tables")[-1] if "Results on all tables" in log else ""
        pr = {}
        for lab, key in [("Accuracy_Con", "acc_con"), ("GriTS_Top", "grits_top"), ("GriTS_Con", "grits_con"), ("GriTS_Loc", "grits_loc")]:
            mm = re.search(lab + r": ([\d.]+)", blk)
            if mm:
                pr[key] = float(mm.group(1))
        m["printed_by_main_py_tsr_all"] = pr
        rows += ["", "| Tables | Metric | Reproduced | Paper Table 4 (DETR, canonical) | README |", "| --- | --- | --- | --- | --- |"]
        for g in ["simple", "complex", "all"]:
            for k, lab in [("acc_con", "AccCon"), ("grits_top", "GriTS_Top"), ("grits_con", "GriTS_Con"),
                           ("grits_loc", "GriTS_Loc"), ("dar_con_original", "AdjCon (DAR, blanks ignored)"),
                           ("dar_con", "AdjCon (DAR with blanks)")]:
                pk = "dar_con" if k == "dar_con_original" else (None if k == "dar_con" else k)
                pv = rep["paper"][g].get(pk) if pk else None
                rv = rep["readme"].get(g, {}).get(k)
                rows.append(f"| {g} ({tsr[g]['num_tables']}) | {lab} | {f(tsr[g][k])} | {f(pv)} | {f(rv)} |")
    json.dump(m, open(os.path.join(a.run, "metrics.json"), "w"), indent=1)
    with open(os.path.join(a.run, "table.md"), "w") as fh:
        fh.write(f"# E-B5-01 {dt}: released TATR v1.0 on PubTables-1M test ({m['num_images']} "
                 f"{'pages' if a.step == 'det' else 'tables'}{', SMOKE' if a.smoke == '1' else ''})\n\n"
                 + ("" if a.step == "det" else f"Structure-object AP/AR: all {m['num_images']} tables. GriTS / AccCon / AdjCon: {m['tsr']['all']['num_tables']} tables "
                    f"({'random subset, seed 0' if a.tsr_subset != 'all' else 'all scored'}).\n\n"))
        fh.write("\n".join(rows) + "\n")
    with open(os.path.join(a.run, "config.yaml"), "w") as fh:
        fh.write(f'experiment: "E-B5-01"\ntier: "T2"\nmachine: "DGX, GPU 3 (A100-SXM4-40GB)"\n'
                 f'dataset: "PubTables-1M (HF bsmock/pubtables-1m @35b1c097), test split"\n'
                 f'task: "{dt}"\nn_images: {m["num_images"]}\nsubset: "{a.n}"\nsmoke: {a.smoke}\n'
                 + (f'grits_subset: "{a.tsr_subset} tables (score_tsr.py: random.Random(0).sample over the tables sorted by id; ids in tsr-scored-ids.txt)"\n'
                    if a.step == "str" else "") +
                 f'tatr_code: "github.com/microsoft/table-transformer@16d124f616109746b7785f03085100f1f6247575"\n'
                 f'weights: "{os.path.basename(a.weights)} (huggingface.co/bsmock/tatr-pubtables1m-v1.0 @ecadece2)"\n'
                 f'config: "src/{dt}_config.json unchanged; batch_size 2 (data loader batch 4)"\n'
                 f'input: "{"MaxResize 800 (get_detection_transform val)" if a.step == "det" else "RandomMaxResize(1000,1000) (get_structure_transform val)"}"\n'
                 f'class_thresholds: "{"none for AP (all queries)" if a.step == "det" else "0.5 for every structure class (src/eval.py)"}"\n'
                 f'training: "none"\ntorch: "2.4.1+cu121 (environment.yml pins 1.13.1)"\n')
    print(json.dumps({k: m[k] for k in ("coco", "num_images", "gpu_hours")}, indent=1))
    if a.step == "str":
        print(json.dumps(m["tsr"]["all"], indent=1))


if __name__ == "__main__":
    main()
