"""Convert PaddleOCR-VL page results into the two inputs the OmniDocBench toolkit reads.

Runs in the toolkit venv ($DATA_ROOT/_envs/omnidocbench); needs only the standard library and Pillow.

1. Layout boxes -> one JSON list in the OmniDocBench page format, read by the toolkit's
   `detection_dataset` loader (v1_5 branch, dataset/detection_dataset.py, DetectionDataset.get_preds):
     [{"page_info": {"image_path": <GT image file name>, "page_no": i, "width": W, "height": H},
       "layout_dets": [{"category_type": <eval class>, "poly": [x1,y1,x2,y1,x2,y2,x1,y2],
                        "score": s, "raw_label": <PP-DocLayoutV2 label>}, ...]}, ...]
   The loader matches prediction to GT by page_info.image_path and turns poly into a box with
   utils/ocr_utils.py poly2bbox (uses poly[0], poly[1], poly[2], poly[5]).
   We use this loader, not `detection_dataset_simple_format`, because the simple loader appends
   ".jpg" to every image name and 374 of the 1355 v1.5 images are .png.
2. Markdown -> <md-out>/<image name without extension>.md, the name the end2end loader looks up
   (v1_5 dataset/end2end_dataset.py line 165: img_name[:-4] + '.md').

The boxes come from `layout_det_res.boxes` (cls_id, label, score, coordinate=[x1,y1,x2,y2]),
the raw output of the layout stage (PP-DocLayoutV2) after its own threshold and NMS, before
the VLM. Field names: PaddleOCR-VL.en.md, "default output" example in section 2.1.
"""
import argparse
import glob
import json
import os
import shutil
import sys

# PP-DocLayoutV2 label -> OmniDocBench layout_detection.yaml eval class.
# This mapping is OURS (no official one exists); it is recorded in config.yaml of every run.
# Labels: PP-DocLayoutV2/inference.yml label_list in
# https://huggingface.co/PaddlePaddle/PaddleOCR-VL/blob/dae2996584399c9fb7eabfeecf8acd2c7cae95b7/PP-DocLayoutV2/inference.yml
# Eval classes and GT mapping: https://github.com/opendatalab/OmniDocBench/blob/v1_5/configs/layout_detection.yaml
LABEL_MAP = {
    "doc_title": "title",
    "paragraph_title": "title",
    "text": "text",
    "abstract": "text",
    "content": "text",            # table-of-contents block
    "reference": "text",          # GT 'reference' is meant to map to text (config spells it 'refernece')
    "reference_content": "text",
    "vertical_text": "text",
    "header": "abandon",
    "header_image": "abandon",
    "footer": "abandon",
    "footer_image": "abandon",
    "number": "abandon",          # page number; GT page_number -> abandon
    "footnote": "abandon",        # GT page_footnote -> abandon
    "aside_text": "abandon",
    "image": "figure",
    "chart": "figure",
    "seal": "figure",
    "algorithm": "figure",        # GT code_txt -> figure
    "table": "table",
    "display_formula": "isolate_formula",
    "formula_number": "formula_caption",  # GT equation_caption -> formula_caption
    "figure_title": "CAPTION",    # resolved below: table_caption or figure_caption
    "vision_footnote": "FOOTNOTE",  # resolved below: table_footnote, else dropped (figure_footnote is not evaluated)
    "inline_formula": None,       # span level; not in the block-level eval classes
}


def poly(b):
    x1, y1, x2, y2 = [float(v) for v in b]
    return [x1, y1, x2, y1, x2, y2, x1, y2]


def gap(a, b):
    """Distance between two boxes [x1,y1,x2,y2]; 0 if they touch or overlap."""
    dx = max(0.0, max(a[0], b[0]) - min(a[2], b[2]))
    dy = max(0.0, max(a[1], b[1]) - min(a[3], b[3]))
    return (dx * dx + dy * dy) ** 0.5


def resolve(label, box, tables, figures):
    """figure_title / vision_footnote -> table_* if the nearest table is nearer than the nearest figure."""
    dt = min((gap(box, t) for t in tables), default=float("inf"))
    df = min((gap(box, f) for f in figures), default=float("inf"))
    near_table = dt < df
    if label == "CAPTION":
        return "table_caption" if near_table else "figure_caption"
    if label == "FOOTNOTE":
        return "table_footnote" if near_table else None
    return label


def load_raw(raw_dir):
    # glob.escape: 4 OmniDocBench page names contain "[...]", which glob reads as a character class
    files = sorted(glob.glob(os.path.join(glob.escape(raw_dir), "*.json")))
    if not files:
        return None
    with open(files[0], "r", encoding="utf-8") as f:
        d = json.load(f)
    # UNVERIFIED: that save_to_json writes the same structure as the documented printed output
    # ({'res': {..., 'layout_det_res': {'boxes': [...]}}}); both the wrapped and bare forms are accepted.
    return d.get("res", d)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--gt-json", required=True)
    p.add_argument("--images-dir", required=True)
    p.add_argument("--pred-dir", required=True, help="out dir of paddleocrvl_infer.py")
    p.add_argument("--layout-out", required=True)
    p.add_argument("--md-out", required=True)
    p.add_argument("--stats-out", required=True)
    a = p.parse_args()

    try:
        from PIL import Image
    except ImportError:
        Image = None

    with open(a.gt_json, "r", encoding="utf-8") as f:
        gt = json.load(f)
    os.makedirs(a.md_out, exist_ok=True)

    preds, stats = [], {"pages_gt": len(gt), "pages_with_pred": 0, "pages_without_pred": 0,
                        "input_path_mismatch": 0, "md_written": 0,
                        "raw_label_counts": {}, "eval_class_counts": {}, "dropped_boxes": 0}
    for i, s in enumerate(gt):
        name = os.path.basename(s["page_info"]["image_path"])
        stem = os.path.splitext(name)[0]
        W, H = s["page_info"]["width"], s["page_info"]["height"]
        raw = load_raw(os.path.join(a.pred_dir, "raw_json", stem))
        if raw is None:
            stats["pages_without_pred"] += 1
            continue
        stats["pages_with_pred"] += 1
        ip = raw.get("input_path")
        if ip and os.path.splitext(os.path.basename(str(ip)))[0] != stem:
            stats["input_path_mismatch"] += 1
        # No rescaling: GT polys are in image-pixel coordinates. In the toolkit's own demo GT
        # (demo_data/omnidocbench_demo/OmniDocBench_demo.json) 10 of 18 pages have page_info
        # width/height swapped relative to the image while every poly fits the image, so the image
        # size, not page_info, defines the frame. PaddleOCR-VL boxes are in the same image pixels.
        if Image is not None:
            with Image.open(os.path.join(a.images_dir, name)) as im:
                iw, ih = im.size
            key = "size_equal" if (iw, ih) == (W, H) else "size_swapped" if (iw, ih) == (H, W) else "size_other"
            stats[key] = stats.get(key, 0) + 1
        boxes = (raw.get("layout_det_res") or {}).get("boxes", [])
        mapped = []
        for b in boxes:
            lab = b.get("label")
            stats["raw_label_counts"][lab] = stats["raw_label_counts"].get(lab, 0) + 1
            c = b["coordinate"]
            box = [float(c[0]), float(c[1]), float(c[2]), float(c[3])]
            mapped.append((lab, LABEL_MAP.get(lab), box, float(b.get("score", 1.0))))
        tables = [m[2] for m in mapped if m[1] == "table"]
        figures = [m[2] for m in mapped if m[1] == "figure"]
        dets = []
        for lab, cls, box, score in mapped:
            cls = resolve(cls, box, tables, figures) if cls in ("CAPTION", "FOOTNOTE") else cls
            if cls is None:
                stats["dropped_boxes"] += 1
                continue
            stats["eval_class_counts"][cls] = stats["eval_class_counts"].get(cls, 0) + 1
            dets.append({"category_type": cls, "poly": poly(box), "score": score, "raw_label": lab})
        preds.append({"page_info": {"image_path": name, "page_no": i, "width": W, "height": H},
                      "layout_dets": dets})
        mds = sorted(glob.glob(os.path.join(glob.escape(os.path.join(a.pred_dir, "md_raw", stem)), "*.md")))
        if mds:
            shutil.copyfile(mds[0], os.path.join(a.md_out, stem + ".md"))
            stats["md_written"] += 1

    with open(a.layout_out, "w", encoding="utf-8") as f:
        json.dump(preds, f, ensure_ascii=False)
    with open(a.stats_out, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2, ensure_ascii=False)
    print(json.dumps({k: v for k, v in stats.items() if not isinstance(v, dict)}, indent=2))
    if stats["pages_with_pred"] == 0:
        sys.exit("ERROR: no PaddleOCR-VL result matched any GT page")
    if stats.get("size_other"):
        print(f"WARNING: {stats['size_other']} pages: image size differs from GT page size (not a swap); check the frame")
    if stats["input_path_mismatch"]:
        sys.exit(f"ERROR: {stats['input_path_mismatch']} result files name a different input image")


if __name__ == "__main__":
    main()
