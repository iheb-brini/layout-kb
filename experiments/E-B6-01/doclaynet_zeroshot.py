#!/usr/bin/env python3
"""General-document layout models zero-shot on the DocLayNet v1.0 test split (add-on, 2026-12-19).

Two models that were NOT trained on DocLayNet are scored on DocLayNet test with the E-B2-02 scorer
(experiments/E-B2-02/eval_coco.py, pycocotools COCOeval, default parameters), next to the
DocLayNet-trained detectors of E-B2-02:
  - PaddleOCR-VL-1.5 layout stage (PP-DocLayoutV3, 25 labels), run with paddleocrvl_infer.py --layout-only
  - DocLayout-YOLO DocStructBench checkpoint (10 labels), run with E-B2-02 predict.py

Standard library only. Subcommands:
  pages    --gt test.json --out pages.json
           OmniDocBench-style page list for paddleocrvl_infer.py ([{"page_info": {"image_path", ...}}]),
           in the order of test.json images
  images   --gt test.json --classes docstructbench --out images.json
           COCO image list for E-B2-02 predict.py whose categories are the MODEL'S OWN class names
           (ids 1..N in model index order), so predict.py's by-name check maps each class to itself
  named-from-coco   --pred pred.json --cats images.json --out named.json
  named-from-paddle --gt test.json --pred-dir DIR --out named.json
           -> [{"image_id", "label", "bbox": [x, y, w, h], "score"}] in the GT image frame
  views    --gt test.json --named named.json --source docstructbench|pp-doclayoutv3 --out-dir D
           writes gt_<view>.json / pred_<view>.json for the views
             mapped    GT: only the DocLayNet classes the source can express (MAPS[source] targets);
                       preds: mapped by MAPS (null = dropped)
             full11    GT: all 11 classes; preds: as mapped (unreachable classes then score AP 0)
             agnostic  GT: every box as one class; preds: every raw box (dropped labels included,
                       as experiments/E-B7-03/views.py does), one class
             agnostic-mapped (diagnostic) as agnostic, but only boxes the map keeps
           and view_stats.json, plus a confusion diagnostic (raw label -> GT class of the best-IoU GT
           box at IoU >= 0.5, preds with score >= --diag-score)
  maps     print the label maps as JSON (for label_map.json in the run folders)

The label maps are OURS, not official. Every choice is commented below and in the run notes.
Header/footer rule: a box whose label means "page furniture" with no top/bottom distinction
(DocStructBench 'abandon', PP 'number') goes to Page-header if its vertical centre is in the
upper half of the page, else Page-footer.
"""
import argparse
import json
import os
import sys

DOCLAYNET = ["Caption", "Footnote", "Formula", "List-item", "Page-footer", "Page-header",
             "Picture", "Section-header", "Table", "Text", "Title"]
POS = "BY_POSITION:Page-header|Page-footer"  # vertical centre < H/2 -> Page-header, else Page-footer

# Model class names in model index order (checked again by predict.py / the pipeline at run time).
CLASSES = {
    # juliozhao/DocLayout-YOLO-DocStructBench@8c3299a3, doclayout_yolo_docstructbench_imgsz1024.pt, model.names
    "docstructbench": ["title", "plain text", "abandon", "figure", "figure_caption", "table",
                       "table_caption", "table_footnote", "isolate_formula", "formula_caption"],
    # PaddlePaddle/PP-DocLayoutV3@241f8bdf inference.yml label_list (= PP-DocLayoutV2's)
    "pp-doclayoutv3": ["abstract", "algorithm", "aside_text", "chart", "content", "display_formula",
                       "doc_title", "figure_title", "footer", "footer_image", "footnote", "formula_number",
                       "header", "header_image", "image", "inline_formula", "number", "paragraph_title",
                       "reference", "reference_content", "seal", "table", "text", "vertical_text",
                       "vision_footnote"],
}

# Model class -> DocLayNet class, None (dropped from the mapped/full11 views; kept in agnostic), or POS.
# One target per class, no box copies. Where a model class merges several DocLayNet classes it goes
# to the one that holds most of it by definition, and the others become unreachable for that model.
MAPS = {
    "docstructbench": {
        "title": "Section-header",       # DocStructBench/OmniDocBench 'title' = document AND section titles;
                                         # most are section headings, so Section-header. DocLayNet Title
                                         # (document title) is then unreachable.
        "plain text": "Text",            # includes list items; DocLayNet List-item is unreachable
        "abandon": POS,                  # headers, footers, page numbers, page footnotes, margin notes
        "figure": "Picture",
        "figure_caption": "Caption",
        "table": "Table",
        "table_caption": "Caption",
        "table_footnote": "Footnote",    # DocLayNet Footnote also covers notes under tables
        "isolate_formula": "Formula",    # display formula
        "formula_caption": None,         # equation number; no DocLayNet class of its own
    },
    "pp-doclayoutv3": {
        "doc_title": "Title",
        "paragraph_title": "Section-header",
        "text": "Text",                  # includes list items (PP has no list class)
        "abstract": "Text",
        "content": "Text",               # table-of-contents block
        "reference": "Text",             # reference block (as E-B6-01 LABEL_MAP: reference -> text)
        "reference_content": "List-item",  # one bibliography entry; DocLayNet labels bibliography
                                           # entries as list items (UNVERIFIED against the guideline;
                                           # see the confusion diagnostic)
        "vertical_text": "Text",
        "aside_text": None,              # margin / side text; no clear DocLayNet class
        "header": "Page-header",
        "header_image": "Page-header",   # logo in the header area
        "footer": "Page-footer",
        "footer_image": "Page-footer",
        "number": POS,                   # page number: top -> Page-header, bottom -> Page-footer
        "footnote": "Footnote",
        "vision_footnote": "Footnote",   # note under a table/figure
        "figure_title": "Caption",       # figure and table captions
        "image": "Picture",
        "chart": "Picture",
        "seal": "Picture",
        "algorithm": None,               # code / algorithm block; DocLayNet v1 has no code class
        "table": "Table",
        "display_formula": "Formula",
        "formula_number": None,          # equation number; no DocLayNet class of its own
        "inline_formula": None,          # span-level, inside text lines
    },
}


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def dump(o, p, indent=None):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(o, f, ensure_ascii=False, indent=indent)


def check_maps():
    for src, m in MAPS.items():
        if set(m) != set(CLASSES[src]):
            sys.exit(f"{src}: map keys differ from class list: "
                     f"missing {sorted(set(CLASSES[src]) - set(m))}, extra {sorted(set(m) - set(CLASSES[src]))}")
        for k, t in m.items():
            if t is not None and t != POS and t not in DOCLAYNET:
                sys.exit(f"{src}: {k} -> {t!r} is not a DocLayNet class")


def targets(src):
    out = set()
    for t in MAPS[src].values():
        if t == POS:
            out |= {"Page-header", "Page-footer"}
        elif t:
            out.add(t)
    return [c for c in DOCLAYNET if c in out]


def cmd_pages(a):
    gt = load(a.gt)
    dump([{"page_info": {"image_path": im["file_name"], "page_no": i, "width": im["width"],
                         "height": im["height"]}} for i, im in enumerate(gt["images"])], a.out)
    print(f"pages: {len(gt['images'])}")


def cmd_images(a):
    gt = load(a.gt)
    cats = [{"id": i + 1, "name": n} for i, n in enumerate(CLASSES[a.classes])]
    dump({"images": [{"id": im["id"], "file_name": im["file_name"], "width": im["width"],
                      "height": im["height"]} for im in gt["images"]], "categories": cats}, a.out)
    print(f"images: {len(gt['images'])}, categories: {[c['name'] for c in cats]}")


def cmd_named_from_coco(a):
    names = {c["id"]: c["name"] for c in load(a.cats)["categories"]}
    out = [{"image_id": p["image_id"], "label": names[p["category_id"]], "bbox": p["bbox"], "score": p["score"]}
           for p in load(a.pred)]
    dump(out, a.out)
    print(f"named-from-coco: {len(out)} boxes")


def cmd_named_from_paddle(a):
    gt = load(a.gt)
    out, missing, mismatch, empty = [], [], 0, 0
    for im in gt["images"]:
        stem = os.path.splitext(im["file_name"])[0]
        p = os.path.join(a.pred_dir, "raw_json", stem, stem + "_res.json")
        if not os.path.isfile(p):
            missing.append(im["file_name"])
            continue
        r = load(p)
        r = r.get("res", r)
        ip = r.get("input_path")
        if ip and os.path.splitext(os.path.basename(str(ip)))[0] != stem:
            mismatch += 1
        boxes = (r.get("layout_det_res") or {}).get("boxes", [])
        if not boxes:
            empty += 1
        for b in boxes:
            x1, y1, x2, y2 = [float(v) for v in b["coordinate"]]
            out.append({"image_id": im["id"], "label": b.get("label"), "bbox": [x1, y1, x2 - x1, y2 - y1],
                        "score": float(b["score"])})
    dump(out, a.out)
    print(f"named-from-paddle: {len(out)} boxes on {len(gt['images']) - len(missing)} pages; "
          f"{len(missing)} pages without output; {empty} pages with no box")
    if mismatch:
        sys.exit(f"{mismatch} result files name a different input image")
    if missing:
        sys.exit(f"{len(missing)} pages have no output, e.g. {missing[0]}")


def iou(a, b):
    ax2, ay2, bx2, by2 = a[0] + a[2], a[1] + a[3], b[0] + b[2], b[1] + b[3]
    iw = max(0.0, min(ax2, bx2) - max(a[0], b[0]))
    ih = max(0.0, min(ay2, by2) - max(a[1], b[1]))
    inter = iw * ih
    u = a[2] * a[3] + b[2] * b[3] - inter
    return inter / u if u > 0 else 0.0


def cmd_views(a):
    check_maps()
    gt = load(a.gt)
    imgs = gt["images"]
    H = {im["id"]: float(im["height"]) for im in imgs}
    name2id = {c["name"]: c["id"] for c in gt["categories"]}
    id2name = {v: k for k, v in name2id.items()}
    if sorted(name2id) != sorted(DOCLAYNET):
        sys.exit(f"GT categories {sorted(name2id)} are not the 11 DocLayNet classes")
    table = MAPS[a.source]
    preds = load(a.named)
    unknown = sorted({p["label"] for p in preds} - set(table))
    if unknown:
        sys.exit(f"labels {unknown} have no map entry for {a.source}")
    bad = sum(1 for p in preds if p["image_id"] not in H)
    if bad:
        sys.exit(f"{bad} predictions with an image_id not in the GT")
    reach = targets(a.source)
    os.makedirs(a.out_dir, exist_ok=True)
    stats = {"source": a.source, "images": len(imgs), "gt_boxes": len(gt["annotations"]),
             "raw_pred_boxes": len(preds), "reachable_classes": reach,
             "unreachable_classes": [c for c in DOCLAYNET if c not in reach],
             "raw_label_counts": {}, "mapped_class_counts": {}, "dropped_boxes": 0,
             "position_rule": {"Page-header": 0, "Page-footer": 0}, "views": {}}

    def res(p, cid):
        return {"image_id": p["image_id"], "category_id": cid, "bbox": [float(v) for v in p["bbox"]],
                "score": float(p["score"])}

    mapped = []  # (pred, DocLayNet class)
    for p in preds:
        stats["raw_label_counts"][p["label"]] = stats["raw_label_counts"].get(p["label"], 0) + 1
        t = table[p["label"]]
        if t is None:
            stats["dropped_boxes"] += 1
            continue
        if t == POS:
            yc = p["bbox"][1] + p["bbox"][3] / 2.0
            t = "Page-header" if yc < H[p["image_id"]] / 2.0 else "Page-footer"
            stats["position_rule"][t] += 1
        stats["mapped_class_counts"][t] = stats["mapped_class_counts"].get(t, 0) + 1
        mapped.append((p, t))

    def write(view, anns, cats, r):
        dump({"info": gt.get("info", {}), "images": imgs, "annotations": anns, "categories": cats},
             os.path.join(a.out_dir, f"gt_{view}.json"))
        dump(r, os.path.join(a.out_dir, f"pred_{view}.json"))
        stats["views"][view] = {"gt_boxes": len(anns), "pred_boxes": len(r), "classes": [c["name"] for c in cats]}

    # mapped: GT restricted to the reachable classes (original category ids kept)
    keep = {name2id[c] for c in reach}
    write("mapped", [an for an in gt["annotations"] if an["category_id"] in keep],
          [c for c in gt["categories"] if c["id"] in keep], [res(p, name2id[t]) for p, t in mapped])
    # full11: all GT classes, same predictions
    write("full11", gt["annotations"], gt["categories"], [res(p, name2id[t]) for p, t in mapped])
    # agnostic: one class; all raw boxes (E-B7-03 convention)
    region = [{"id": 1, "name": "region", "supercategory": "region"}]
    g_a = [dict(an, category_id=1) for an in gt["annotations"]]
    write("agnostic", g_a, region, [res(p, 1) for p in preds])
    write("agnostic-mapped", g_a, region, [res(p, 1) for p, _ in mapped])

    # confusion diagnostic: raw label -> class of the best-IoU GT box (IoU >= 0.5), preds with score >= diag
    by_img = {}
    for an in gt["annotations"]:
        by_img.setdefault(an["image_id"], []).append(an)
    conf = {}
    for p in preds:
        if p["score"] < a.diag_score:
            continue
        best, bc = 0.0, None
        for an in by_img.get(p["image_id"], []):
            v = iou(p["bbox"], an["bbox"])
            if v > best:
                best, bc = v, id2name[an["category_id"]]
        key = bc if best >= 0.5 else "(no GT at IoU>=0.5)"
        row = conf.setdefault(p["label"], {})
        row[key] = row.get(key, 0) + 1
    stats["confusion_diagnostic"] = {
        "rule": f"preds with score >= {a.diag_score}; GT class of the highest-IoU GT box on the page if IoU >= 0.5. "
                "Computed after the map was fixed; not used to choose it.",
        "rows": {k: dict(sorted(v.items(), key=lambda kv: -kv[1])) for k, v in sorted(conf.items())}}
    dump(stats, os.path.join(a.out_dir, "view_stats.json"), indent=1)
    print(json.dumps({v: (s["gt_boxes"], s["pred_boxes"]) for v, s in stats["views"].items()}))


def cmd_maps(a):
    check_maps()
    print(json.dumps({"note": "OURS, not official. One DocLayNet target per model class; null = dropped from the "
                              "mapped and full11 views (kept in the agnostic view). "
                              + POS + " = vertical box centre in the upper half of the page -> Page-header, "
                              "else Page-footer.",
                      "source": a.source, "model_classes": CLASSES[a.source], "map": MAPS[a.source],
                      "reachable_doclaynet_classes": targets(a.source),
                      "unreachable_doclaynet_classes": [c for c in DOCLAYNET if c not in targets(a.source)]},
                     indent=1))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("pages"); p.add_argument("--gt", required=True); p.add_argument("--out", required=True)
    p = sub.add_parser("images"); p.add_argument("--gt", required=True); p.add_argument("--out", required=True)
    p.add_argument("--classes", required=True, choices=sorted(CLASSES))
    p = sub.add_parser("named-from-coco")
    p.add_argument("--pred", required=True); p.add_argument("--cats", required=True); p.add_argument("--out", required=True)
    p = sub.add_parser("named-from-paddle")
    p.add_argument("--gt", required=True); p.add_argument("--pred-dir", required=True); p.add_argument("--out", required=True)
    p = sub.add_parser("views")
    p.add_argument("--gt", required=True); p.add_argument("--named", required=True)
    p.add_argument("--source", required=True, choices=sorted(MAPS)); p.add_argument("--out-dir", required=True)
    p.add_argument("--diag-score", type=float, default=0.3)
    p = sub.add_parser("maps"); p.add_argument("--source", required=True, choices=sorted(MAPS))
    a = ap.parse_args()
    {"pages": cmd_pages, "images": cmd_images, "named-from-coco": cmd_named_from_coco,
     "named-from-paddle": cmd_named_from_paddle, "views": cmd_views, "maps": cmd_maps}[a.cmd](a)


if __name__ == "__main__":
    main()
