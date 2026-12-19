#!/usr/bin/env python3
"""Run one released detector over a DocLayNet split and write COCO-format results.

Each method runs in its own venv (see setup.sh); this file only imports the
libraries of the method it is asked to run.

  python predict.py --method doclayout-yolo --gt COCO/test.json --images PNG/ \
      --weights <file or dir> --out preds.json [--device cuda:0]

Settings per method are documented, with sources, in README.md ("Methods").
Class mapping is done by class NAME against the GT categories (normalised:
lower case, '-', '_' and spaces removed); model classes with no DocLayNet
counterpart are dropped and counted. An unexpected name stops the run.
"""
import argparse
import json
import os
import sys
import time


def norm(name):
    return name.lower().replace("-", "").replace("_", "").replace(" ", "")


# Model classes that have no DocLayNet-v1 counterpart and are dropped on purpose.
# heron: classes 11-16 (model card, docling-project/docling-layout-heron README).
# Aryn: id 0 "N/A" (config.json id2label).
DROP = {norm(n) for n in ["N/A", "Document Index", "Code", "Checkbox-Selected",
                          "Checkbox-Unselected", "Form", "Key-Value Region"]}


def build_map(model_names, gt_cats):
    """model_names: {model_class_index: name}. Returns {index: gt_category_id or None}."""
    gt = {norm(c["name"]): c["id"] for c in gt_cats}
    out = {}
    for idx, name in model_names.items():
        n = norm(name)
        if n in gt:
            out[int(idx)] = gt[n]
        elif n in DROP:
            out[int(idx)] = None
        else:
            sys.exit(f"model class {idx}={name!r} has no DocLayNet match and is not in the drop list")
    missing = set(gt.values()) - {v for v in out.values() if v}
    if missing:
        sys.exit(f"GT categories {sorted(missing)} have no model class")
    return out


def xyxy_to_coco(b):
    x1, y1, x2, y2 = [float(v) for v in b]
    return [x1, y1, x2 - x1, y2 - y1]


def run_doclayout_yolo(a, images, gt_cats, kind="doclayout-yolo"):
    if kind == "doclayout-yolo":
        from doclayout_yolo import YOLOv10  # README "Prediction" (opendatalab/DocLayout-YOLO)
        model = YOLOv10(a.weights)
    else:
        # yolo-doclaynet: plain Ultralytics (hantian/yolo-doclaynet model card "Usage": YOLO(path)).
        from ultralytics import YOLO
        model = YOLO(a.weights)
    cmap = build_map(model.names, gt_cats)
    print("class map:", {model.names[k]: v for k, v in cmap.items()}, flush=True)
    if a.device.startswith("cuda"):
        # Ultralytics select_device() rewrites CUDA_VISIBLE_DEVICES to the requested index ('cuda:0' -> '0')
        # before CUDA starts, so CUDA_VISIBLE_DEVICES=4 + --device cuda:0 ran on PHYSICAL GPU 0 (found
        # 2026-12-19). Starting CUDA here fixes the visible set first; the later rewrite has no effect.
        import torch
        torch.cuda.init()
        print("cuda device:", torch.cuda.get_device_name(0),
              "CUDA_VISIBLE_DEVICES =", os.environ.get("CUDA_VISIBLE_DEVICES"), flush=True)
    res, dropped = [], 0
    for i in range(0, len(images), a.batch):
        chunk = images[i:i + a.batch]
        outs = model.predict([p for _, p in chunk], imgsz=a.imgsz, conf=a.conf, iou=a.iou,
                             max_det=a.max_det, device=a.device, verbose=False)
        for (img_id, _), r in zip(chunk, outs):
            b = r.boxes
            for xyxy, sc, c in zip(b.xyxy.tolist(), b.conf.tolist(), b.cls.tolist()):
                cid = cmap[int(c)]
                if cid is None:
                    dropped += 1
                    continue
                res.append({"image_id": img_id, "category_id": cid, "bbox": xyxy_to_coco(xyxy), "score": float(sc)})
        progress(i + len(chunk), len(images))
    return res, dropped


def run_hf(a, images, gt_cats, kind):
    import torch
    from PIL import Image
    if kind == "aryn-deformable-detr":
        # Model card Aryn/deformable-detr-DocLayNet "How to use"
        from transformers import AutoImageProcessor, DeformableDetrForObjectDetection
        proc = AutoImageProcessor.from_pretrained(a.weights)
        # use_pretrained_backbone=False: do not fetch ImageNet timm weights at init;
        # all weights come from model.safetensors. Check log.txt for missing-key warnings.
        model = DeformableDetrForObjectDetection.from_pretrained(a.weights, use_pretrained_backbone=False)
        post = lambda o, ts: proc.post_process_object_detection(o, threshold=a.conf, target_sizes=ts, top_k=a.max_det)
    elif kind == "docling-heron":
        # Model card docling-project/docling-layout-heron "Inference code example"
        from transformers import RTDetrImageProcessor, RTDetrV2ForObjectDetection
        proc = RTDetrImageProcessor.from_pretrained(a.weights)
        model = RTDetrV2ForObjectDetection.from_pretrained(a.weights)
        post = lambda o, ts: proc.post_process_object_detection(o, threshold=a.conf, target_sizes=ts)
    else:
        raise ValueError(kind)
    model.to(a.device).eval()
    cmap = build_map(model.config.id2label, gt_cats)
    print("class map:", {model.config.id2label[k]: v for k, v in cmap.items()}, flush=True)
    res, dropped = [], 0
    for i in range(0, len(images), a.batch):
        chunk = images[i:i + a.batch]
        ims = [Image.open(p).convert("RGB") for _, p in chunk]
        inputs = proc(images=ims, return_tensors="pt").to(a.device)
        with torch.no_grad():
            out = model(**inputs)
        ts = torch.tensor([im.size[::-1] for im in ims], device=a.device)
        for (img_id, _), r in zip(chunk, post(out, ts)):
            for sc, lab, box in zip(r["scores"].tolist(), r["labels"].tolist(), r["boxes"].tolist()):
                cid = cmap[int(lab)]
                if cid is None:
                    dropped += 1
                    continue
                res.append({"image_id": img_id, "category_id": cid, "bbox": xyxy_to_coco(box), "score": float(sc)})
        progress(i + len(chunk), len(images))
    return res, dropped


def progress(n, total):
    if n == total or (n // 500) != ((n - 1) // 500):
        print(f"  {n}/{total} images", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", required=True,
                    choices=["doclayout-yolo", "yolo-doclaynet", "aryn-deformable-detr", "docling-heron"])
    ap.add_argument("--gt", required=True)
    ap.add_argument("--images", required=True)
    ap.add_argument("--weights", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--device", default="cuda:0")
    ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--imgsz", type=int, default=1120, help="doclayout-yolo / yolo-doclaynet only")
    ap.add_argument("--conf", type=float, default=0.0, help="score threshold before scoring")
    ap.add_argument("--iou", type=float, default=0.7, help="doclayout-yolo / yolo-doclaynet only")
    ap.add_argument("--max-det", type=int, default=300)
    ap.add_argument("--limit", type=int, default=0, help="first N images only (smoke test)")
    a = ap.parse_args()

    gt = json.load(open(a.gt))
    images = [(im["id"], os.path.join(a.images, im["file_name"])) for im in gt["images"]]
    if a.limit:
        images = images[:a.limit]
    missing = [p for _, p in images if not os.path.exists(p)]
    if missing:
        sys.exit(f"{len(missing)} images missing, e.g. {missing[0]}")
    t0 = time.time()
    if a.method in ("doclayout-yolo", "yolo-doclaynet"):
        res, dropped = run_doclayout_yolo(a, images, gt["categories"], a.method)
    else:
        res, dropped = run_hf(a, images, gt["categories"], a.method)
    dt = time.time() - t0
    with open(a.out, "w") as f:
        json.dump(res, f)
    stats = {"images": len(images), "boxes": len(res), "dropped_non_doclaynet_boxes": dropped,
             "seconds": round(dt, 1), "seconds_per_image": round(dt / max(1, len(images)), 4)}
    with open(a.out + ".stats.json", "w") as f:
        json.dump(stats, f, indent=2)
    print("predict stats:", stats)


if __name__ == "__main__":
    main()
