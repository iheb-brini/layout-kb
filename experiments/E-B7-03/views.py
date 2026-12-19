#!/usr/bin/env python3
"""Turn predictions of any of the E-B7-03 methods into the scored views. Standard library only.

Step 1, "named" predictions: [{"image_id", "label", "bbox": [x, y, w, h], "score"}], image ids of the
historical GT, label = the model's own class name.
  named-from-coco   --pred results.json --cats coco.json --out named.json
                    COCO results whose category_id refers to the categories of --cats:
                    E-B2-02 predict.py output (categories of the DocLayNet-space pseudo GT) or
                    E-B2-04 predict_yolo.py output of a fine-tuned model (categories of the real GT)
                    or predict.py output on an image list whose categories are the DocStructBench
                    model's own class names (E-B6-01 doclaynet_zeroshot.py images --classes docstructbench)
  named-from-paddle --gt gt.json --pred-dir DIR --out named.json [--limit N]
                    raw_json/<stem>/*.json written by E-B6-01 paddleocrvl_infer.py; boxes from
                    layout_det_res.boxes, read with E-B6-01 convert_to_omnidocbench.load_raw

Step 2, views (one COCO GT file and one COCO results file per view):
  build --gt gt.json --named named.json --mapping mapping_<dataset>.json --source S --out-dir D [--limit N]
    S = doclaynet | pp-doclayoutv2 | docstructbench (zero-shot, mapped with the JSON) or native (fine-tuned model)
    mapped           GT: only mapping["mapped_gt_classes"]; preds: mapped by the table (a list
                     target copies the box once per class; null drops it). native: identity.
    agnostic         GT: every box as one class "region"; preds: every box as "region"
    agnostic-blocks  only if mapping["agnostic_blocks_exclude_gt"] is not empty: GT without those
                     classes, as "region"; preds: all (zero-shot) or all except those classes (native)
    native           (source native only) GT and preds with all dataset classes
  --limit N keeps the first N GT images (smoke runs; the predictors' --limit takes the same first N).

  check-mapping mapping_*.json   every DocLayNet / PP-DocLayoutV2 / DocStructBench label listed once, targets are GT classes
"""
import argparse
import json
import os
import sys


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def dump(o, p, indent=None):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(o, f, ensure_ascii=False, indent=indent)


def named_from_coco(a):
    names = {c["id"]: c["name"] for c in load(a.cats)["categories"]}
    out = [{"image_id": p["image_id"], "label": names[p["category_id"]], "bbox": p["bbox"], "score": p["score"]}
           for p in load(a.pred)]
    dump(out, a.out)
    print(f"named-from-coco: {len(out)} boxes")


def named_from_paddle(a):
    kb = os.environ.get("KB_ROOT")
    if not kb:
        sys.exit("KB_ROOT is not set")
    sys.path.insert(0, os.path.join(kb, "experiments", "E-B6-01"))
    from convert_to_omnidocbench import load_raw  # reuse: E-B6-01's reader of the pipeline JSON
    gt = load(a.gt)
    imgs = gt["images"][: a.limit] if a.limit else gt["images"]
    out, missing, mismatch = [], [], 0
    for im in imgs:
        stem = os.path.splitext(im["file_name"])[0]
        raw = load_raw(os.path.join(a.pred_dir, "raw_json", stem))
        if raw is None:
            missing.append(im["file_name"])
            continue
        ip = raw.get("input_path")
        if ip and os.path.splitext(os.path.basename(str(ip)))[0] != stem:
            mismatch += 1
        for b in (raw.get("layout_det_res") or {}).get("boxes", []):
            x1, y1, x2, y2 = [float(v) for v in b["coordinate"]]
            out.append({"image_id": im["id"], "label": b.get("label"), "bbox": [x1, y1, x2 - x1, y2 - y1],
                        "score": float(b.get("score", 1.0))})
    dump(out, a.out)
    print(f"named-from-paddle: {len(out)} boxes on {len(imgs) - len(missing)} pages; {len(missing)} pages without output")
    if mismatch:
        sys.exit(f"{mismatch} result files name a different input image")
    if missing:
        sys.exit(f"{len(missing)} pages have no PaddleOCR-VL output, e.g. {missing[0]} (see the inference log)")


def coco_gt(gt, imgs, anns, cats):
    return {"info": gt.get("info", {}), "images": imgs, "annotations": anns, "categories": cats}


def build(a):
    gt = load(a.gt)
    mp = load(a.mapping)
    imgs = gt["images"][: a.limit] if a.limit else gt["images"]
    img_ids = {im["id"] for im in imgs}
    id2name = {c["id"]: c["name"] for c in gt["categories"]}
    name2id = {v: k for k, v in id2name.items()}
    if sorted(id2name.values()) != sorted(mp["gt_classes"]):
        sys.exit(f"GT classes {sorted(id2name.values())} differ from mapping gt_classes {mp['gt_classes']}")
    anns = [an for an in gt["annotations"] if an["image_id"] in img_ids]
    preds = [p for p in load(a.named) if p["image_id"] in img_ids]
    bad_img = sum(1 for p in load(a.named) if p["image_id"] not in {im["id"] for im in gt["images"]})
    if bad_img:
        sys.exit(f"{bad_img} predictions have an image_id that is not in the GT")

    if a.source == "native":
        table = {n: n for n in mp["gt_classes"]}
    else:
        table = mp["sources"][a.source]["map"]
    unknown = sorted({p["label"] for p in preds} - set(table))
    if unknown:
        sys.exit(f"labels {unknown} are not in the {a.source} mapping of {a.mapping}; add them (null to drop)")
    mapped_cls = list(mp["mapped_gt_classes"])
    excl = set(mp.get("agnostic_blocks_exclude_gt", []))
    os.makedirs(a.out_dir, exist_ok=True)
    stats = {"source": a.source, "images": len(imgs), "gt_boxes": len(anns), "pred_boxes": len(preds),
             "pred_label_counts": {}, "views": {}}
    for p in preds:
        stats["pred_label_counts"][p["label"]] = stats["pred_label_counts"].get(p["label"], 0) + 1

    def res(img, cid, p):
        return {"image_id": img, "category_id": cid, "bbox": [float(v) for v in p["bbox"]], "score": float(p["score"])}

    def write(view, g_anns, cats, r):
        g = coco_gt(gt, imgs, g_anns, cats)
        per = {}
        for an in g_anns:
            per[an["image_id"]] = per.get(an["image_id"], 0) + 1
        dump(g, os.path.join(a.out_dir, f"gt_{view}.json"))
        dump(r, os.path.join(a.out_dir, f"pred_{view}.json"))
        stats["views"][view] = {"gt_boxes": len(g_anns), "pred_boxes": len(r), "classes": [c["name"] for c in cats],
                                "pages_with_over_100_gt_boxes": sum(1 for v in per.values() if v > 100)}

    # mapped
    m_ids = {n: name2id[n] for n in mapped_cls}
    m_cats = [c for c in gt["categories"] if c["name"] in m_ids]
    g_m = [an for an in anns if id2name[an["category_id"]] in m_ids]
    r_m = []
    for p in preds:
        t = table[p["label"]]
        for cls in ([] if t is None else [t] if isinstance(t, str) else t):
            if cls not in m_ids:
                if cls not in name2id:
                    sys.exit(f"mapping target {cls!r} is not a GT class")
                continue  # a valid GT class that is outside the mapped view
            r_m.append(res(p["image_id"], m_ids[cls], p))
    write("mapped", g_m, m_cats, r_m)

    # agnostic
    region = [{"id": 1, "name": "region", "supercategory": "region"}]
    g_a = [dict(an, category_id=1) for an in anns]
    write("agnostic", g_a, region, [res(p["image_id"], 1, p) for p in preds])

    # agnostic-blocks
    if excl:
        g_b = [dict(an, category_id=1) for an in anns if id2name[an["category_id"]] not in excl]
        r_b = [res(p["image_id"], 1, p) for p in preds if not (a.source == "native" and p["label"] in excl)]
        write("agnostic-blocks", g_b, region, r_b)

    # native
    if a.source == "native":
        write("native", anns, gt["categories"], [res(p["image_id"], name2id[p["label"]], p) for p in preds])

    dump(stats, os.path.join(a.out_dir, "view_stats.json"), indent=1)
    print(json.dumps({v: (s["gt_boxes"], s["pred_boxes"]) for v, s in stats["views"].items()}))


DOCLAYNET = ["Caption", "Footnote", "Formula", "List-item", "Page-footer", "Page-header",
             "Picture", "Section-header", "Table", "Text", "Title"]
# juliozhao/DocLayout-YOLO-DocStructBench@8c3299a3 doclayout_yolo_docstructbench_imgsz1024.pt model.names
# (same list as experiments/E-B6-01/doclaynet_zeroshot.py CLASSES["docstructbench"]); added 2026-12-19
DOCSTRUCTBENCH = ["title", "plain text", "abandon", "figure", "figure_caption", "table",
                  "table_caption", "table_footnote", "isolate_formula", "formula_caption"]


def check_mapping(a):
    """Every source label listed exactly once, every target a GT class (run by setup.sh)."""
    kb = os.environ.get("KB_ROOT")
    if not kb:
        sys.exit("KB_ROOT is not set")
    sys.path.insert(0, os.path.join(kb, "experiments", "E-B6-01"))
    from convert_to_omnidocbench import LABEL_MAP  # the 25 PP-DocLayoutV2 labels, as E-B6-01 lists them
    want = {"doclaynet": set(DOCLAYNET), "pp-doclayoutv2": set(LABEL_MAP), "docstructbench": set(DOCSTRUCTBENCH)}
    for path in a.mapping:
        mp = load(path)
        gtc = set(mp["gt_classes"])
        errs = []
        if not set(mp["mapped_gt_classes"]) <= gtc:
            errs.append("mapped_gt_classes not within gt_classes")
        if not set(mp.get("agnostic_blocks_exclude_gt", [])) <= gtc:
            errs.append("agnostic_blocks_exclude_gt not within gt_classes")
        for src, labels in want.items():
            table = mp["sources"][src]["map"]
            if set(table) != labels:
                errs.append(f"{src}: missing {sorted(labels - set(table))}, extra {sorted(set(table) - labels)}")
            for k, t in table.items():
                for cls in ([] if t is None else [t] if isinstance(t, str) else t):
                    if cls not in gtc:
                        errs.append(f"{src}: {k} -> {cls!r} is not a GT class")
        if errs:
            sys.exit(f"{path}: " + "; ".join(errs))
        print(f"mapping ok: {os.path.basename(path)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("named-from-coco")
    p.add_argument("--pred", required=True); p.add_argument("--cats", required=True); p.add_argument("--out", required=True)
    p = sub.add_parser("named-from-paddle")
    p.add_argument("--gt", required=True); p.add_argument("--pred-dir", required=True)
    p.add_argument("--out", required=True); p.add_argument("--limit", type=int, default=0)
    p = sub.add_parser("build")
    p.add_argument("--gt", required=True); p.add_argument("--named", required=True)
    p.add_argument("--mapping", required=True)
    p.add_argument("--source", required=True, choices=["doclaynet", "pp-doclayoutv2", "docstructbench", "native"])
    p.add_argument("--out-dir", required=True); p.add_argument("--limit", type=int, default=0)
    p = sub.add_parser("check-mapping"); p.add_argument("mapping", nargs="+")
    a = ap.parse_args()
    {"named-from-coco": named_from_coco, "named-from-paddle": named_from_paddle, "build": build,
     "check-mapping": check_mapping}[a.cmd](a)


if __name__ == "__main__":
    main()
