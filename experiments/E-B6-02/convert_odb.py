"""Turn E-B6-02 raw VLM records into (a) per-page parsed boxes and (b) the OmniDocBench layout prediction list.

Standard library only (runs in any Python 3.9+). Output format = the one E-B6-01 feeds to the toolkit's
`detection_dataset` loader (experiments/E-B6-01/convert_to_omnidocbench.py docstring):
  [{"page_info": {"image_path": name, "page_no": i, "width": W, "height": H},
    "layout_dets": [{"category_type": cls, "poly": [x1,y1,x2,y1,x2,y2,x1,y2], "score": 1.0, "raw_label": lab}]}]

Label handling (ours; written into config.yaml):
  - the prompt asks for the 10 eval class names, so an exact name (after lower-casing and turning spaces/hyphens
    into '_') is used as is; `label_in_list` counts these;
  - a small synonym table (SYNONYMS) catches near misses such as 'header' or 'equation'; counted as `label_synonym`;
  - a bare 'caption' / 'footnote' goes to table_* or figure_caption / dropped by the same nearest-table-or-figure rule
    as E-B6-01 (convert_to_omnidocbench.resolve);
  - anything else is dropped and counted in `unknown_labels`.
Exact duplicates (same class, same box after rounding to 1 px) are dropped and counted: they are repetition loops,
and with score 1.0 each copy would only add a false positive.
Every box gets score 1.0: the VLMs return no confidence.
"""
import argparse
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from parse_vlm import parse_record  # noqa: E402
from prompts import LABELS  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "conv_pvl", os.path.join(HERE, "..", "E-B6-01", "convert_to_omnidocbench.py"))
conv_pvl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(conv_pvl)

SYNONYMS = {
    "heading": "title", "section_header": "title", "section_heading": "title", "section_title": "title",
    "doc_title": "title", "paragraph_title": "title", "header_title": "title", "subtitle": "title",
    "paragraph": "text", "list_item": "text", "list": "text", "reference": "text", "abstract": "text",
    "body_text": "text", "text_block": "text",
    "header": "abandon", "footer": "abandon", "page_header": "abandon", "page_footer": "abandon",
    "page_number": "abandon", "page_footnote": "abandon", "margin_note": "abandon",
    "image": "figure", "picture": "figure", "chart": "figure", "diagram": "figure", "photo": "figure",
    "drawing": "figure", "code": "figure",
    "image_caption": "figure_caption", "picture_caption": "figure_caption",
    "formula": "isolate_formula", "equation": "isolate_formula", "isolated_formula": "isolate_formula",
    "display_formula": "isolate_formula", "isolate_equation": "isolate_formula",
    "formula_number": "formula_caption", "equation_number": "formula_caption", "equation_caption": "formula_caption",
    "caption": "CAPTION", "footnote": "FOOTNOTE",
}


def norm(lab):
    return lab.strip().strip("\"'").lower().replace(" ", "_").replace("-", "_")


def map_label(lab, st):
    n = norm(lab)
    if n in LABELS:
        st["label_in_list"] += 1
        return n
    if n in SYNONYMS:
        st["label_synonym"] += 1
        st["synonym_counts"][n] = st["synonym_counts"].get(n, 0) + 1
        return SYNONYMS[n]
    st["unknown_labels"][n] = st["unknown_labels"].get(n, 0) + 1
    return None


def page_boxes(rec, st, score_mode="one"):
    """Parse one raw record and map labels. Returns (status, parsed boxes, eval dets).
    score_mode 'one': every box 1.0 (main result). 'order': sensitivity variant, score = 1 / (1 + output index), so
    COCO ranks earlier boxes of a page first (a proxy confidence; repetition loops come last)."""
    pr = parse_record(rec)
    st["parse_status"][pr["status"]] = st["parse_status"].get(pr["status"], 0) + 1
    for k, v in pr["counts"].items():
        st["box_fixes"][k] = st["box_fixes"].get(k, 0) + v
    st["hit_token_cap"] += int(bool(rec.get("hit_token_cap")))
    items = []
    for b in pr["boxes"]:
        st["raw_label_counts"][b["label"]] = st["raw_label_counts"].get(b["label"], 0) + 1
        items.append([b["label"], map_label(b["label"], st), b["bbox"]])
    tables = [it[2] for it in items if it[1] == "table"]
    figures = [it[2] for it in items if it[1] == "figure"]
    dets, seen = [], set()
    for k, (lab, cls, box) in enumerate(items):
        if cls in ("CAPTION", "FOOTNOTE"):
            cls = conv_pvl.resolve(cls, box, tables, figures)
        if cls is None:
            st["dropped_label"] += 1
            continue
        key = (cls, tuple(round(v) for v in box))
        if key in seen:
            st["dropped_duplicate"] += 1
            continue
        seen.add(key)
        st["eval_class_counts"][cls] = st["eval_class_counts"].get(cls, 0) + 1
        score = 1.0 if score_mode == "one" else round(1.0 / (1 + k), 6)
        dets.append({"category_type": cls, "poly": conv_pvl.poly(box), "score": score, "raw_label": lab})
    return pr["status"], pr["boxes"], dets


def new_stats():
    return {"pages": 0, "pages_without_raw": 0, "parse_status": {}, "hit_token_cap": 0, "box_fixes": {},
            "boxes_parsed": 0, "boxes_out": 0, "label_in_list": 0, "label_synonym": 0, "synonym_counts": {},
            "unknown_labels": {}, "dropped_label": 0, "dropped_duplicate": 0, "raw_label_counts": {},
            "eval_class_counts": {}, "size_equal": 0, "size_swapped": 0, "size_other": 0}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--gt-json", required=True)
    p.add_argument("--raw-dir", required=True)
    p.add_argument("--layout-out", required=True)
    p.add_argument("--stats-out", required=True)
    p.add_argument("--per-page-out", help="JSONL: stem, status, n boxes, n dets, seconds, tokens")
    p.add_argument("--score-mode", choices=["one", "order"], default="one")
    a = p.parse_args()
    gt = json.load(open(a.gt_json, encoding="utf-8"))
    st, preds, rows = new_stats(), [], []
    for i, s in enumerate(gt):
        name = os.path.basename(s["page_info"]["image_path"])
        W, H = s["page_info"]["width"], s["page_info"]["height"]
        f = os.path.join(a.raw_dir, os.path.splitext(name)[0] + ".json")
        if not os.path.exists(f):
            st["pages_without_raw"] += 1
            continue
        rec = json.load(open(f, encoding="utf-8"))
        st["pages"] += 1
        iw, ih = rec["width"], rec["height"]
        st["size_equal" if (iw, ih) == (W, H) else "size_swapped" if (iw, ih) == (H, W) else "size_other"] += 1
        status, boxes, dets = page_boxes(rec, st, a.score_mode)
        st["boxes_parsed"] += len(boxes)
        st["boxes_out"] += len(dets)
        preds.append({"page_info": {"image_path": name, "page_no": i, "width": W, "height": H}, "layout_dets": dets})
        rows.append({"stem": rec["stem"], "data_source": s["page_info"]["page_attribute"].get("data_source"),
                     "status": status, "boxes": len(boxes), "dets": len(dets), "seconds": rec.get("seconds"),
                     "n_new_tokens": rec.get("n_new_tokens"), "hit_token_cap": rec.get("hit_token_cap")})
    json.dump(preds, open(a.layout_out, "w", encoding="utf-8"), ensure_ascii=False)
    json.dump(st, open(a.stats_out, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    if a.per_page_out:
        with open(a.per_page_out, "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(json.dumps({k: v for k, v in st.items() if k not in ("raw_label_counts",)}, indent=1, ensure_ascii=False))
    if st["pages"] == 0:
        sys.exit("ERROR: no raw output matched any GT page")


if __name__ == "__main__":
    main()
