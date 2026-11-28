#!/usr/bin/env python3
"""Run a DocLayout-YOLO checkpoint on every image of a DocLayNet COCO split and write COCO results JSON.

Output: a list of {"image_id", "category_id", "bbox": [x, y, w, h] in pixels, "score"}, the standard
COCO detection results format, for ../E-B2-02/eval_coco.py.

API used (DocLayout-YOLO README, "2. Prediction"): YOLOv10(path).predict(path, imgsz=..., conf=..., device=...).
The README notes batch prediction is not implemented before YOLOv11, so images go one at a time.
Classes are mapped by name: model.names[cls] -> DocLayNet category_id from the ground-truth json,
so this works for both our checkpoints and the released one.
"""
import argparse
import json
import os
import sys
import time


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--weights", required=True)
    ap.add_argument("--gt", required=True, help="DocLayNet COCO json of the split")
    ap.add_argument("--img-dir", required=True, help="DocLayNet PNG/ directory")
    ap.add_argument("--out", required=True)
    ap.add_argument("--imgsz", type=int, default=1120)
    # conf 0.001 and max_det 300 are the Ultralytics validation defaults (cfg/default.yaml, "conf" comment, "max_det").
    ap.add_argument("--conf", type=float, default=0.001)
    ap.add_argument("--max-det", type=int, default=300)
    ap.add_argument("--device", default="0")
    ap.add_argument("--limit", type=int, default=0, help="only the first N images (smoke test)")
    args = ap.parse_args()

    from doclayout_yolo import YOLOv10

    with open(args.gt) as f:
        gt = json.load(f)
    name2id = {c["name"]: c["id"] for c in gt["categories"]}
    model = YOLOv10(args.weights)
    names = model.names if isinstance(model.names, dict) else dict(enumerate(model.names))
    missing = [n for n in names.values() if n not in name2id]
    if missing:
        sys.exit(f"model classes not in ground truth categories: {missing}; model names: {names}")
    cls2cat = {int(k): name2id[v] for k, v in names.items()}

    images = gt["images"][: args.limit] if args.limit else gt["images"]
    results, t0 = [], time.time()
    for k, im in enumerate(images):
        path = os.path.join(args.img_dir, im["file_name"])
        r = model.predict(path, imgsz=args.imgsz, conf=args.conf, max_det=args.max_det,
                          device=args.device, verbose=False)[0]
        b = r.boxes
        if b is not None and len(b):
            xyxy = b.xyxy.cpu().tolist()
            conf = b.conf.cpu().tolist()
            cls = b.cls.cpu().tolist()
            for (x0, y0, x1, y1), s, c in zip(xyxy, conf, cls):
                results.append({"image_id": im["id"], "category_id": cls2cat[int(c)],
                                "bbox": [round(x0, 2), round(y0, 2), round(x1 - x0, 2), round(y1 - y0, 2)],
                                "score": round(float(s), 5)})
        if (k + 1) % 500 == 0:
            print(f"{k + 1}/{len(images)} images, {time.time() - t0:.0f} s", flush=True)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w") as f:
        json.dump(results, f)
    dt = time.time() - t0
    print(f"wrote {len(results)} detections for {len(images)} images to {args.out} in {dt:.0f} s "
          f"({len(images) / max(dt, 1e-9):.2f} img/s)")


if __name__ == "__main__":
    main()
