"""Layout-detection evaluation with the official OmniDocBench toolkit (v1_5 branch).

Runs in the toolkit venv, with the toolkit checkout as --odb-dir. It does what the toolkit's own
entry point does for a `detection_eval` task (pdf_validation.py -> task/detection_eval.py):

    val_dataset = DATASET_REGISTRY.get(cfg['dataset']['dataset_name'])(cfg)
    dataset.coco_det_metric(predictions=dataset.samples['preds'], groundtruths=dataset.samples['gts'])

The toolkit only prints that dict; this script also writes it as JSON, once for all pages and once
per page attribute value (data_source by default), using the config's `filter` field the way the
README describes ("Layout Detection" section, https://github.com/opendatalab/OmniDocBench/tree/v1_5).
The metric is mmeval COCODetection(metric=['bbox'], classwise=True): bbox_mAP (IoU .50:.95),
bbox_mAP_50, bbox_mAP_75, size buckets and bbox_<class>_precision, all as fractions 0-1.
"""
import argparse
import copy
import json
import math
import os
import sys

import yaml


def to_float(v):
    try:
        f = float(v)
    except (TypeError, ValueError):
        return str(v)
    return None if math.isnan(f) else f


def run_one(DATASET_REGISTRY, task_cfg):
    ds = DATASET_REGISTRY.get(task_cfg["dataset"]["dataset_name"])(task_cfg)
    n = len(ds.samples["gts"])
    res = ds.coco_det_metric(predictions=ds.samples["preds"], groundtruths=ds.samples["gts"])
    return n, {k: to_float(v) for k, v in res.items()}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--odb-dir", required=True)
    p.add_argument("--config", required=True, help="filled layout_detection.yaml")
    p.add_argument("--out", required=True)
    p.add_argument("--split-by", default="data_source", help="page_attribute key; '' to skip")
    a = p.parse_args()

    sys.path.insert(0, os.path.abspath(a.odb_dir))
    os.chdir(a.odb_dir)
    from registry.registry import DATASET_REGISTRY  # noqa: E402
    import dataset  # noqa: F401,E402  registers detection_dataset

    with open(a.config, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)["detection_eval"]

    gt_path = cfg["dataset"]["ground_truth"]["data_path"]
    with open(gt_path, "r", encoding="utf-8") as f:
        gt = json.load(f)
    out = {"all": None, "by_" + (a.split_by or "none"): {}}
    n, res = run_one(DATASET_REGISTRY, copy.deepcopy(cfg))
    out["all"] = {"pages": n, **res}
    print("detect_matrix all:", res, flush=True)

    if a.split_by:
        values = sorted({s["page_info"]["page_attribute"].get(a.split_by) for s in gt} - {None})
        for v in values:
            c = copy.deepcopy(cfg)
            c["dataset"]["filter"] = {a.split_by: v}
            n, res = run_one(DATASET_REGISTRY, c)
            out["by_" + a.split_by][v] = {"pages": n, **res}
            print(f"detect_matrix {a.split_by}={v}:", res, flush=True)

    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
