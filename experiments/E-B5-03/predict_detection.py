#!/usr/bin/env python3
"""TATR table detection on GloSAT pages -> COCO results JSON (+ GloSAT ICDAR XML for its own scorer).

Pre-processing and output decoding as in table-transformer src/inference.py:
  detection_transform = MaxResize(800) + ToTensor + Normalize(ImageNet mean/std)
Scores as in the repository's own COCO evaluation (detr/models/detr.py PostProcess, used by
src/eval.py): softmax, drop the "no object" column, best remaining class per query, so all 15
queries (detection_config.json num_queries) are kept for mAP. Boxes: inference.py rescale_bboxes.
Both TATR detection classes ("table", "table rotated") are mapped to GloSAT's single "table"
(category_id 1): GloSAT has no rotated-table label.
The ICDAR XML keeps only boxes with score >= 0.5 (inference.py detection_class_thresholds).
With --limit N the GT is cut to the same N images and written to <out>.gt.json.
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # run with python -I
from tatr_common import add_tatr_paths, box_to_points, load_model


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True, help="table-transformer clone")
    ap.add_argument("--config", required=True)
    ap.add_argument("--weights", required=True)
    ap.add_argument("--gt", required=True, help="prepared coco/<split>.json")
    ap.add_argument("--raw", required=True, help="folder that holds datasets/")
    ap.add_argument("--out", required=True, help="COCO results JSON")
    ap.add_argument("--icdar-out", default="", help="folder for per-page ICDAR XML (score >= 0.5)")
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()

    add_tatr_paths(a.src)
    import torch
    from PIL import Image
    from inference import detection_transform, rescale_bboxes, get_class_map, detection_class_thresholds

    model, _ = load_model(a.src, a.config, a.weights, a.device)
    idx2name = {v: k for k, v in get_class_map("detection").items()}
    gt = json.load(open(a.gt))
    images = gt["images"][: a.limit] if a.limit else gt["images"]
    if a.icdar_out:
        os.makedirs(a.icdar_out, exist_ok=True)

    results, t0, n_kept = [], time.time(), 0
    with torch.no_grad():
        for im in images:
            img = Image.open(os.path.join(a.raw, "datasets", im["file_name"])).convert("RGB")
            if img.size != (im["width"], im["height"]):
                raise SystemExit(f"size mismatch for {im['file_name']}: {img.size} vs GT")
            x = detection_transform(img).unsqueeze(0).to(a.device)
            outputs = model(x)
            prob = outputs["pred_logits"].softmax(-1)[0, :, :-1]
            scores, labels = prob.max(-1)
            boxes = rescale_bboxes(outputs["pred_boxes"][0].cpu(), img.size).tolist()
            objs = [{"label": idx2name[int(l)], "score": float(s), "bbox": b}
                    for l, s, b in zip(labels.tolist(), scores.tolist(), boxes)]
            kept = []
            for o in objs:
                x0, y0, x1, y1 = o["bbox"]
                results.append({"image_id": im["id"], "category_id": 1, "score": float(o["score"]),
                                "bbox": [x0, y0, x1 - x0, y1 - y0], "tatr_label": o["label"]})
                if o["score"] >= detection_class_thresholds[o["label"]]:
                    kept.append(o)
            n_kept += len(kept)
            if a.icdar_out:
                stem = os.path.splitext(os.path.basename(im["file_name"]))[0]
                with open(os.path.join(a.icdar_out, stem + ".xml"), "w") as f:
                    f.write('<document filename="%s.xml">' % stem)
                    for k, o in enumerate(kept):
                        f.write('<table id="Table_%d"><Coords points="%s" /></table>' % (k, box_to_points(o["bbox"])))
                    f.write("</document>")
    dt = time.time() - t0
    for r in results:
        r.pop("tatr_label")
    json.dump(results, open(a.out, "w"))
    if a.limit:
        ids = {im["id"] for im in images}
        cut = dict(gt, images=images, annotations=[x for x in gt["annotations"] if x["image_id"] in ids])
        json.dump(cut, open(a.out + ".gt.json", "w"))
    stats = {"images": len(images), "pred_boxes": len(results), "boxes_score_ge_0.5": n_kept,
             "seconds": round(dt, 1), "seconds_per_image": round(dt / max(1, len(images)), 3),
             "max_gpu_mem_gb": round(torch.cuda.max_memory_allocated() / 1e9, 2) if a.device.startswith("cuda") else None}
    json.dump(stats, open(a.out + ".stats.json", "w"), indent=1)
    print(json.dumps(stats))


if __name__ == "__main__":
    main()
