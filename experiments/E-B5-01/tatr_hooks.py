"""Read-only hooks around table-transformer src/eval.py (E-B5-01).

They never change a metric. They only write what the official evaluation computes anyway, so that
E-B5-02 (TEDS vs GriTS) can rescore the same predictions:

* detection: every post-processed prediction that src/eval.py passes to CocoEvaluator.update
  (all queries, labels and scores, page-pixel xyxy boxes), one JSON line per page;
  (structure object detections are not dumped this way (125 queries x 93,834 tables);
  with E_B5_01_DEFER_TSR=1 the raw outputs are stored instead, see eval_tsr_sample_defer);
* structure: for every table, the ground-truth cells and predicted cells that eval_tsr_sample builds
  (same calls, same arguments as src/eval.py), the class-thresholded predicted objects, and two extra
  per-table metrics the paper reports but `--mode eval` does not print: AdjCon (DAR, original and
  with blanks, src/eval.py dar_con_original / dar_con_new).

Output folder: environment variable E_B5_01_PRED_DIR (inherited by the spawned GriTS workers).
"""
import json
import os
import pickle

import eval as tatr_eval  # table-transformer src/eval.py (src/ is on sys.path)

_orig_eval_tsr_sample = tatr_eval.eval_tsr_sample

CELL_KEYS = ("bbox", "row_nums", "column_nums", "header", "subheader", "cell_text")


def _slim(cells):
    out = []
    for c in cells:
        d = {k: c.get(k) for k in CELL_KEYS if k in c}
        d["bbox"] = [round(float(v), 2) for v in d.get("bbox", [])]
        d["row_nums"] = [int(v) for v in d.get("row_nums", [])]
        d["column_nums"] = [int(v) for v in d.get("column_nums", [])]
        d["header"] = bool(d.get("header", False))
        d["subheader"] = bool(d.get("subheader", False))
        out.append(d)
    return out


def eval_tsr_sample_saving(target, pred_logits, pred_bboxes, mode):
    """Calls the original eval_tsr_sample (metrics unchanged), then rebuilds the same cells to save them."""
    metrics = _orig_eval_tsr_sample(target, pred_logits, pred_bboxes, mode)

    # Same steps as src/eval.py eval_tsr_sample (commit 16d124f), repeated to get the cells it discards.
    true_img_size = list(reversed(target['orig_size'].tolist()))
    true_bboxes = [e.tolist() for e in tatr_eval.rescale_bboxes(target['boxes'], true_img_size)]
    true_labels = target['labels'].tolist()
    true_scores = [1 for _ in true_labels]
    with open(target["img_words_path"], 'r') as f:
        tokens = json.load(f)
    _, true_cells, _ = tatr_eval.objects_to_cells(
        true_bboxes, true_labels, true_scores, tokens, tatr_eval.structure_class_names,
        tatr_eval.structure_class_thresholds, tatr_eval.structure_class_map)
    m = pred_logits.softmax(-1).max(-1)
    p_labels = list(m.indices.detach().cpu().numpy())
    p_scores = list(m.values.detach().cpu().numpy())
    p_bboxes = [e.tolist() for e in tatr_eval.rescale_bboxes(pred_bboxes, true_img_size)]
    _, pred_cells, _ = tatr_eval.objects_to_cells(
        p_bboxes, p_labels, p_scores, tokens, tatr_eval.structure_class_names,
        tatr_eval.structure_class_thresholds, tatr_eval.structure_class_map)
    kb, ks, kl = tatr_eval.postprocess.apply_class_thresholds(
        p_bboxes, p_labels, p_scores, tatr_eval.structure_class_names, tatr_eval.structure_class_thresholds)
    objects = [{"bbox": [round(float(v), 2) for v in b], "label": tatr_eval.structure_class_names[int(l)],
                "score": round(float(s), 5)} for b, s, l in zip(kb, ks, kl)]

    extra = {}
    try:
        (extra['dar_recall_con_original'], extra['dar_precision_con_original'],
         extra['dar_con_original']) = tatr_eval.dar_con_original(true_cells, pred_cells)
        (extra['dar_recall_con'], extra['dar_precision_con'],
         extra['dar_con']) = tatr_eval.dar_con_new(true_cells, pred_cells)
    except Exception as e:  # keep the official metrics even if the extra metric fails
        extra['dar_error'] = repr(e)

    rec = {"id": metrics["id"], "metrics": {k: (float(v) if isinstance(v, (int, float)) or hasattr(v, "item") else v)
                                           for k, v in metrics.items() if k != "id"},
           "extra_metrics": extra, "true_cells": _slim(true_cells), "pred_cells": _slim(pred_cells),
           "pred_objects": objects, "img_size": true_img_size}
    out_dir = os.environ["E_B5_01_PRED_DIR"]
    with open(os.path.join(out_dir, f"structure-part-{os.getpid()}.jsonl"), "a") as f:
        f.write(json.dumps(rec) + "\n")
    metrics.update(extra)
    return metrics


def eval_tsr_sample_defer(target, pred_logits, pred_bboxes, mode):
    """GPU phase of a deferred structure run: store the exact inputs of eval_tsr_sample (raw model outputs
    for all 125 queries and the target) and return placeholder metrics (NaN). score_tsr.py later calls
    eval_tsr_sample_saving (i.e. the original eval_tsr_sample) on them, so GriTS runs on CPU only after the
    GPU is released. The TSR summary that main.py prints during the GPU phase is therefore NaN."""
    rec = {"target": {k: v for k, v in target.items()}, "pred_logits": pred_logits.clone(),
           "pred_bboxes": pred_bboxes.clone(), "mode": mode}
    with open(os.path.join(os.environ["E_B5_01_PRED_DIR"], f"tsr-inputs-{os.getpid()}.pkl"), "ab") as f:
        pickle.dump(rec, f, protocol=4)
    nan = float("nan")
    return {"id": target["img_path"].split('/')[-1].split('.')[0], "num_spanning_cells": 0,
            "acc_con": nan, "grits_top": nan, "grits_con": nan, "grits_loc": nan}


def install(data_type):
    out_dir = os.environ["E_B5_01_PRED_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    if data_type == "structure":
        if os.environ.get("E_B5_01_DEFER_TSR") == "1":
            tatr_eval.eval_tsr_sample = eval_tsr_sample_defer
        else:
            tatr_eval.eval_tsr_sample = eval_tsr_sample_saving
        return  # raw structure outputs are kept in tsr-inputs-*.pkl (deferred) or not at all
    # CocoEvaluator.update receives {image_id: {"scores","labels","boxes"}} in original-image pixels.
    from datasets.coco_eval import CocoEvaluator  # detr/datasets/coco_eval.py
    orig_update = CocoEvaluator.update
    fh = open(os.path.join(out_dir, f"{data_type}-coco-preds.jsonl"), "a")

    def update(self, predictions):
        for image_id, out in predictions.items():
            page = self.coco_gt.page_ids[int(image_id)]
            fh.write(json.dumps({
                "image_id": int(image_id), "page": page,
                "labels": out["labels"].tolist(), "scores": [float(s) for s in out["scores"].tolist()],
                "boxes": [[round(float(v), 2) for v in b] for b in out["boxes"].tolist()]}) + "\n")
        fh.flush()
        return orig_update(self, predictions)

    CocoEvaluator.update = update
