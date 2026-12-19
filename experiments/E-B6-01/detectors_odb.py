"""Released layout detectors (E-B2-02 predictor) on OmniDocBench v1.5, scored like the parser rows.

Two steps around experiments/E-B2-02/predict.py, which is used unchanged:

1. `images`: write a COCO-style image list for predict.py from OmniDocBench.json
   (image id = index in OmniDocBench.json, file_name = GT image name). Its `categories` are the
   model's OWN class names, so predict.py's by-name class check maps every model class to itself
   (nothing dropped inside predict.py) and stops on any unexpected name. The class lists below come
   from the checkpoints (DocLayout-YOLO model.names, heron config.json id2label) and are re-checked
   by predict.py at load time.
2. `convert`: predict.py's COCO results -> the OmniDocBench page format read by the toolkit's
   `detection_dataset` loader (same format as convert_to_omnidocbench.py), with one of the label
   maps below. Detector scores are kept.

Standard library only (runs in the toolkit venv).
"""
import argparse
import json
import os
import sys

# Model class names (index order).
CLASSES = {
    # juliozhao/DocLayout-YOLO-DocStructBench, doclayout_yolo_docstructbench_imgsz1024.pt, model.names
    "docstructbench": ["title", "plain text", "abandon", "figure", "figure_caption", "table",
                       "table_caption", "table_footnote", "isolate_formula", "formula_caption"],
    # juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained, model.names (DocLayNet 11 classes)
    "doclaynet": ["Caption", "Footnote", "Formula", "List-item", "Page-footer", "Page-header",
                  "Picture", "Section-header", "Table", "Text", "Title"],
    # docling-project/docling-layout-heron@8f39ad3c, config.json id2label (DocLayNet 11 + 6 extra)
    "heron": ["Caption", "Footnote", "Formula", "List-item", "Page-footer", "Page-header",
              "Picture", "Section-header", "Table", "Text", "Title", "Document Index", "Code",
              "Checkbox-Selected", "Checkbox-Unselected", "Form", "Key-Value Region"],
}

# Model class -> OmniDocBench eval class (configs/layout_detection.yaml eval_cat). None = dropped.
# DocStructBench: its 10 classes are the OmniDocBench layout classes (same names); 'plain text'
# is the eval class 'text'. This is a renaming, not a judgement.
MAP_DOCSTRUCTBENCH = {
    "title": "title", "plain text": "text", "abandon": "abandon", "figure": "figure",
    "figure_caption": "figure_caption", "table": "table", "table_caption": "table_caption",
    "table_footnote": "table_footnote", "isolate_formula": "isolate_formula",
    "formula_caption": "formula_caption",
}

# DocLayNet (+ heron extras) -> OmniDocBench. OURS, not official; in the spirit of the
# PaddleOCR-VL map (convert_to_omnidocbench.py LABEL_MAP). Reasons in the run notes.md.
MAP_DOCLAYNET = {
    "Text": "text",
    "List-item": "text",            # ODB GT has no list class; list items are text_block
    "Title": "title",
    "Section-header": "title",      # ODB 'title' covers doc and section titles (PP: paragraph_title -> title)
    "Picture": "figure",
    "Table": "table",
    "Caption": "CAPTION",           # proximity split, as PP figure_title: table_caption / figure_caption
    "Formula": "isolate_formula",   # DocLayNet Formula = display formula
    "Page-header": "abandon",       # GT header -> abandon
    "Page-footer": "abandon",       # GT footer / page_number -> abandon
    "Footnote": "abandon",          # GT page_footnote -> abandon (PP: footnote -> abandon)
    # heron extras (classes 11-16)
    "Document Index": "text",       # table of contents (PP: content -> text)
    "Code": "figure",               # GT code_txt -> figure (PP: algorithm -> figure)
    "Checkbox-Selected": None,      # glyph-sized, no ODB counterpart
    "Checkbox-Unselected": None,
    "Form": None,                   # container over its own fields; no ODB counterpart
    "Key-Value Region": None,       # form field region; no ODB counterpart
}


def poly(b):
    x1, y1, x2, y2 = b
    return [x1, y1, x2, y1, x2, y2, x1, y2]


def gap(a, b):
    dx = max(0.0, max(a[0], b[0]) - min(a[2], b[2]))
    dy = max(0.0, max(a[1], b[1]) - min(a[3], b[3]))
    return (dx * dx + dy * dy) ** 0.5


def cmd_images(a):
    gt = json.load(open(a.gt_json, encoding="utf-8"))
    images = []
    for i, s in enumerate(gt):
        name = os.path.basename(s["page_info"]["image_path"])
        images.append({"id": i, "file_name": name,
                       "width": s["page_info"]["width"], "height": s["page_info"]["height"]})
    cats = [{"id": k + 1, "name": n} for k, n in enumerate(CLASSES[a.classes])]
    if a.limit:
        images = images[:a.limit]
    json.dump({"images": images, "annotations": [], "categories": cats}, open(a.out, "w"), ensure_ascii=False)
    print(f"{len(images)} images, {len(cats)} categories ({a.classes}) -> {a.out}")


def cmd_convert(a):
    gt = json.load(open(a.gt_json, encoding="utf-8"))
    im = json.load(open(a.images_json, encoding="utf-8"))
    id2cat = {c["id"]: c["name"] for c in im["categories"]}
    lmap = MAP_DOCSTRUCTBENCH if a.map == "docstructbench" else MAP_DOCLAYNET
    unknown = set(id2cat.values()) - set(lmap)
    if unknown:
        sys.exit(f"classes without a map entry: {sorted(unknown)}")
    dets = json.load(open(a.pred))
    by_img = {}
    for d in dets:
        by_img.setdefault(d["image_id"], []).append(d)
    predicted_ids = {i["id"] for i in im["images"]}
    stats = {"pages_gt": len(gt), "pages_predicted": len(predicted_ids), "pages_with_boxes": 0,
             "raw_boxes": len(dets), "scored_boxes": 0, "dropped_boxes": 0, "caption_mode": a.caption,
             "raw_label_counts": {}, "eval_class_counts": {}, "caption_resolution": {}}
    out = []
    for i, s in enumerate(gt):
        if i not in predicted_ids:
            continue
        name = os.path.basename(s["page_info"]["image_path"])
        mapped = []
        for d in by_img.get(i, []):
            lab = id2cat[d["category_id"]]
            x, y, w, h = [float(v) for v in d["bbox"]]
            stats["raw_label_counts"][lab] = stats["raw_label_counts"].get(lab, 0) + 1
            mapped.append((lab, lmap[lab], [x, y, x + w, y + h], float(d["score"])))
        if mapped:
            stats["pages_with_boxes"] += 1
        tables = [m[2] for m in mapped if m[1] == "table"]
        figures = [m[2] for m in mapped if m[1] == "figure"]
        page = []
        for lab, cls, box, sc in mapped:
            if cls == "CAPTION":
                if a.caption == "figure":
                    cls = "figure_caption"
                else:  # proximity, the rule of convert_to_omnidocbench.py resolve()
                    dt = min((gap(box, t) for t in tables), default=float("inf"))
                    df = min((gap(box, f) for f in figures), default=float("inf"))
                    cls = "table_caption" if dt < df else "figure_caption"
                stats["caption_resolution"][cls] = stats["caption_resolution"].get(cls, 0) + 1
            if cls is None:
                stats["dropped_boxes"] += 1
                continue
            stats["scored_boxes"] += 1
            stats["eval_class_counts"][cls] = stats["eval_class_counts"].get(cls, 0) + 1
            page.append({"category_type": cls, "poly": poly(box), "score": sc, "raw_label": lab})
        out.append({"page_info": {"image_path": name, "page_no": i, "width": s["page_info"]["width"],
                                  "height": s["page_info"]["height"]}, "layout_dets": page})
    json.dump(out, open(a.layout_out, "w", encoding="utf-8"), ensure_ascii=False)
    json.dump(stats, open(a.stats_out, "w"), indent=2)
    print(json.dumps({k: v for k, v in stats.items() if not isinstance(v, dict)}, indent=2))


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("images")
    q.add_argument("--gt-json", required=True)
    q.add_argument("--classes", required=True, choices=sorted(CLASSES))
    q.add_argument("--out", required=True)
    q.add_argument("--limit", type=int, default=0)
    q = sub.add_parser("convert")
    q.add_argument("--gt-json", required=True)
    q.add_argument("--images-json", required=True)
    q.add_argument("--pred", required=True, help="predict.py output (COCO results)")
    q.add_argument("--map", required=True, choices=["docstructbench", "doclaynet"])
    q.add_argument("--caption", default="proximity", choices=["proximity", "figure"])
    q.add_argument("--layout-out", required=True)
    q.add_argument("--stats-out", required=True)
    a = p.parse_args()
    cmd_images(a) if a.cmd == "images" else cmd_convert(a)


if __name__ == "__main__":
    main()
