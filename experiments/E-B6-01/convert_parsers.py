"""Convert parsers_infer.py raw page JSON into the OmniDocBench layout prediction list (detection_dataset format).

Runs in the toolkit venv. Output format and the caption/footnote proximity rule are the same as
convert_to_omnidocbench.py (PaddleOCR-VL run), so the four parsers are scored the same way.

All three label maps below are OURS (no official map exists); they are written into config.yaml of each run.
Eval classes (OmniDocBench v1_5 configs/layout_detection.yaml): title, text, abandon, figure, figure_caption,
table, table_caption, table_footnote, isolate_formula, formula_caption.

Special values:
  CAPTION      -> table_caption if the nearest table is nearer than the nearest figure, else figure_caption
  FOOTNOTE     -> table_footnote if nearer a table than a figure, else dropped (figure_footnote is not evaluated)
  FOOTNOTE_PG  -> table_footnote if a table lies within 2% of the page height above it, else abandon
                 (dots.ocr has one DocLayNet 'Footnote' class for page and table footnotes)
  ("CONTAINER", fallback, child labels) -> dropped when a child box lies mostly (>=50%) inside it, else fallback
                 (MinerU2.5 emits list / image_block / equation_block wrappers around their parts)
Boxes without a model score (MinerU2.5, dots.ocr) get score 1.0; COCO mAP then has no ranking within a page.
"""
import argparse
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("conv_pvl", os.path.join(HERE, "convert_to_omnidocbench.py"))
conv_pvl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(conv_pvl)
gap, poly = conv_pvl.gap, conv_pvl.poly

# MinerU2.5 block types: mineru_vl_utils/structs.py BLOCK_TYPES L45-82 @b76a3cc0 ('unknown' is remapped to image
# and inline_formula dropped inside the client, mineru_client.py L311-317).
MAP_MINERU = {
    "text": "text", "title": "title", "doc_title": "title", "paragraph_title": "title",
    "ref_text": "text", "index": "text", "phonetic": "text", "list_item": "text",
    "list": ("CONTAINER", "text", ("list_item", "text")),
    "table": "table", "table_caption": "table_caption", "table_footnote": "table_footnote",
    "image": "figure", "chart": "figure", "code": "figure", "algorithm": "figure",   # GT code_txt -> figure
    "image_block": ("CONTAINER", "figure", ("image", "chart", "image_caption", "image_footnote")),
    "image_caption": "figure_caption", "code_caption": "figure_caption", "caption": "CAPTION",
    "image_footnote": None, "footnote": "FOOTNOTE",
    "equation": "isolate_formula", "formula_number": "formula_caption",
    "equation_block": ("CONTAINER", "isolate_formula", ("equation", "formula_number")),
    "header": "abandon", "footer": "abandon", "page_number": "abandon", "page_footnote": "abandon",
    "aside_text": "abandon",
    "unknown": "figure",
}
# dots.ocr: the 11 DocLayNet classes of prompt_layout_only_en. No formula-number class, so formula_caption
# can only score 0 for this parser.
MAP_DOTS = {
    "Caption": "CAPTION", "Footnote": "FOOTNOTE_PG", "Formula": "isolate_formula", "List-item": "text",
    "Page-footer": "abandon", "Page-header": "abandon", "Picture": "figure", "Section-header": "title",
    "Table": "table", "Text": "text", "Title": "title",
}
# GLM-OCR layout stage = PP-DocLayoutV3; its 25 labels are the 25 PP-DocLayoutV2 labels, so the PaddleOCR-VL
# map is reused unchanged (comparable with the 2026-11-28 PaddleOCR-VL run).
MAP_GLMOCR = dict(conv_pvl.LABEL_MAP)
MAPS = {"mineru": MAP_MINERU, "dots": MAP_DOTS, "glmocr": MAP_GLMOCR}


def inside_frac(child, parent):
    ix = max(0.0, min(child[2], parent[2]) - max(child[0], parent[0]))
    iy = max(0.0, min(child[3], parent[3]) - max(child[1], parent[1]))
    a = (child[2] - child[0]) * (child[3] - child[1])
    return ix * iy / a if a > 0 else 0.0


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--parser", required=True, choices=sorted(MAPS))
    p.add_argument("--gt-json", required=True)
    p.add_argument("--pred-dir", required=True)
    p.add_argument("--layout-out", required=True)
    p.add_argument("--stats-out", required=True)
    a = p.parse_args()
    M = MAPS[a.parser]
    gt = json.load(open(a.gt_json, encoding="utf-8"))
    st = {"pages_gt": len(gt), "pages_with_pred": 0, "pages_without_pred": 0, "pages_empty": 0,
          "size_equal": 0, "size_swapped": 0, "size_other": 0, "boxes_in": 0, "boxes_out": 0,
          "dropped_unmapped": 0, "dropped_container": 0, "dropped_footnote": 0, "unknown_labels": {},
          "raw_label_counts": {}, "eval_class_counts": {}, "dots_parse": {}, "dots_hit_token_cap": 0}
    preds = []
    for i, s in enumerate(gt):
        name = os.path.basename(s["page_info"]["image_path"])
        W, H = s["page_info"]["width"], s["page_info"]["height"]
        f = os.path.join(a.pred_dir, "raw", os.path.splitext(name)[0] + ".json")
        if not os.path.exists(f):
            st["pages_without_pred"] += 1
            continue
        r = json.load(open(f, encoding="utf-8"))
        st["pages_with_pred"] += 1
        iw, ih = r["width"], r["height"]
        st["size_equal" if (iw, ih) == (W, H) else "size_swapped" if (iw, ih) == (H, W) else "size_other"] += 1
        if "parse" in r:
            st["dots_parse"][r["parse"]] = st["dots_parse"].get(r["parse"], 0) + 1
            st["dots_hit_token_cap"] += int(bool(r.get("hit_token_cap")))
        boxes = r["boxes"]
        if not boxes:
            st["pages_empty"] += 1
        st["boxes_in"] += len(boxes)
        items = []
        for b in boxes:
            lab = b["label"]
            st["raw_label_counts"][lab] = st["raw_label_counts"].get(lab, 0) + 1
            if lab not in M:
                st["unknown_labels"][lab] = st["unknown_labels"].get(lab, 0) + 1
            items.append([lab, M.get(lab), b["bbox"], 1.0 if b.get("score") is None else float(b["score"])])
        for it in items:  # containers
            if isinstance(it[1], tuple):
                _, fallback, kids = it[1]
                has_kid = any(o is not it and o[0] in kids and inside_frac(o[2], it[2]) >= 0.5 for o in items)
                if has_kid:
                    st["dropped_container"] += 1
                    it[1] = "DROP"
                else:
                    it[1] = fallback
        tables = [it[2] for it in items if it[1] == "table"]
        figures = [it[2] for it in items if it[1] == "figure"]
        dets = []
        for lab, cls, box, score in items:
            if cls == "DROP":
                continue
            if cls in ("CAPTION", "FOOTNOTE"):
                cls = conv_pvl.resolve(cls, box, tables, figures)
                if cls is None:
                    st["dropped_footnote"] += 1
                    continue
            elif cls == "FOOTNOTE_PG":
                near = any(0 <= box[1] - t[3] <= 0.02 * ih and min(box[2], t[2]) > max(box[0], t[0]) for t in tables)
                cls = "table_footnote" if near else "abandon"
            if cls is None:
                st["dropped_unmapped"] += 1
                continue
            st["eval_class_counts"][cls] = st["eval_class_counts"].get(cls, 0) + 1
            dets.append({"category_type": cls, "poly": poly(box), "score": score, "raw_label": lab})
        st["boxes_out"] += len(dets)
        preds.append({"page_info": {"image_path": name, "page_no": i, "width": W, "height": H}, "layout_dets": dets})
    json.dump(preds, open(a.layout_out, "w", encoding="utf-8"), ensure_ascii=False)
    json.dump(st, open(a.stats_out, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print(json.dumps({k: v for k, v in st.items() if not isinstance(v, dict) or k in ("unknown_labels", "dots_parse")},
                     indent=2))
    if st["pages_with_pred"] == 0:
        sys.exit("ERROR: no predictions matched any GT page")
    if st["size_other"]:
        print(f"WARNING: {st['size_other']} pages: image size differs from GT page size (not a swap)")


if __name__ == "__main__":
    main()
