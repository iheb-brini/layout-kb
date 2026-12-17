#!/usr/bin/env python3
"""Make the ground-truth and prediction files for the scoring views of E-B2-03.

  gt-mapped    --gt SRC --map MAP.json --dln-cats DLN.json --out GT.json [--unmapped ignore|drop]
      Relabels a foreign COCO GT (M6Doc) into the DocLayNet label space with a written class map
      (MAP.json: {"map": {src_name: dln_name or null}}). Source classes mapped to null are either
      turned into ignore regions (iscrowd=1, one copy per DocLayNet class, so a prediction of any
      class that falls inside one is neither a TP nor an FP; pycocotools crowd matching) or dropped
      (a prediction on them then counts as an FP). Map value PAGE_FURNITURE = Page-header if the box centre is
      in the top half of the page, else Page-footer.
  present      --gt SRC --images DIR --out GT.json   keep only images whose file exists (and their boxes)
  agnostic     --gt GT.json --pred PRED.json --out-gt G.json --out-pred P.json
      Class-agnostic view: every GT box (all source classes, crowd flags kept) and every prediction
      get category 1 "object". No extra NMS: duplicate boxes of different classes at one place stay
      and count as FPs after the first match, which is part of what this view shows.
"""
import argparse
import json
import sys



def gt_mapped(a):
    src = json.load(open(a.gt))
    mp = json.load(open(a.map))["map"]
    dln = json.load(open(a.dln_cats))["categories"]
    dln_id = {c["name"]: c["id"] for c in dln}
    src_name = {c["id"]: c["name"] for c in src["categories"]}
    missing = [n for n in src_name.values() if n not in mp]
    if missing:
        sys.exit(f"class map has no entry for {missing}")
    bad = [v for v in mp.values() if v is not None and v != "PAGE_FURNITURE" and v not in dln_id]
    if bad:
        sys.exit(f"class map targets unknown DocLayNet classes {bad}")
    img_h = {im["id"]: im["height"] for im in src["images"]}
    anns, nid, kept, ign = [], 1, 0, 0
    for an in src["annotations"]:
        tgt = mp[src_name[an["category_id"]]]
        if tgt == "PAGE_FURNITURE":  # by position, as DocLayNet labels page numbers
            tgt = "Page-header" if an["bbox"][1] + an["bbox"][3] / 2 < img_h[an["image_id"]] / 2 else "Page-footer"
        if tgt is not None:
            b = dict(an, id=nid, category_id=dln_id[tgt]); nid += 1
            b.setdefault("iscrowd", 0); b.setdefault("area", an["bbox"][2] * an["bbox"][3])
            b.pop("segmentation", None)
            anns.append(b); kept += 1
        elif a.unmapped == "ignore":
            for c in dln:
                anns.append({"id": nid, "image_id": an["image_id"], "category_id": c["id"], "bbox": an["bbox"],
                             "area": an["bbox"][2] * an["bbox"][3], "iscrowd": 1}); nid += 1
            ign += 1
    out = {"images": src["images"], "annotations": anns, "categories": dln}
    json.dump(out, open(a.out, "w"))
    print(f"{kept} boxes mapped, {ign} unmapped boxes -> {a.unmapped}, {len(src['images'])} images -> {a.out}")


def agnostic(a):
    gt = json.load(open(a.gt))
    pred = json.load(open(a.pred))
    anns, seen = [], set()
    for an in gt["annotations"]:
        if an.get("iscrowd", 0):
            key = (an["image_id"], tuple(an["bbox"]))  # ignore regions were copied once per class
            if key in seen:
                continue
            seen.add(key)
        b = dict(an, category_id=1); b.pop("segmentation", None)
        b.setdefault("area", an["bbox"][2] * an["bbox"][3]); b.setdefault("iscrowd", 0)
        anns.append(b)
    json.dump({"images": gt["images"], "annotations": anns, "categories": [{"id": 1, "name": "object"}]},
              open(a.out_gt, "w"))
    json.dump([dict(p, category_id=1) for p in pred], open(a.out_pred, "w"))
    print(f"agnostic: {len(anns)} GT boxes, {len(pred)} predictions")


def present(a):
    src = json.load(open(a.gt))
    import os
    keep = {im["id"] for im in src["images"] if os.path.exists(os.path.join(a.images, im["file_name"]))}
    gone = [im["file_name"] for im in src["images"] if im["id"] not in keep]
    src["images"] = [im for im in src["images"] if im["id"] in keep]
    src["annotations"] = [an for an in src["annotations"] if an["image_id"] in keep]
    json.dump(src, open(a.out, "w"))
    print(f"{len(keep)} images kept, missing files: {gone}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gt-mapped")
    g.add_argument("--gt", required=True); g.add_argument("--map", required=True)
    g.add_argument("--dln-cats", required=True); g.add_argument("--out", required=True)
    g.add_argument("--unmapped", choices=["ignore", "drop"], default="ignore")
    g2 = sub.add_parser("agnostic")
    g2.add_argument("--gt", required=True); g2.add_argument("--pred", required=True)
    g2.add_argument("--out-gt", required=True); g2.add_argument("--out-pred", required=True)
    g3 = sub.add_parser("present")
    g3.add_argument("--gt", required=True); g3.add_argument("--images", required=True); g3.add_argument("--out", required=True)
    a = ap.parse_args()
    {"gt-mapped": gt_mapped, "agnostic": agnostic, "present": present}[a.cmd](a)


if __name__ == "__main__":
    main()
