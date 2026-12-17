"""E-B1-01 step 1: read each dataset's annotations and write one common page/box file per dataset.

Output: $WORK/pages/<dataset>.json  {dataset, split, source, classes, n_categories_declared, pages: [
          {id, file, w, h, boxes: [[x, y, w, h, class_index, ann_id], ...]}]}
Boxes are COCO xywh in the page's pixel coordinates, as stored; nothing is clipped or dropped here.

  publaynet  local HF parquet files (validation), columns without images
  docbank    local MSCOCO_Format_Annotation.zip, 500K_test.json (+ page/box counts of the other splits)
  doclaynet  Drive datasets/doclaynet/E-B2-04-doclaynet-raw.tar.zst.part-00: first tar member doclaynet/raw/COCO/test.json
  m6doc      Drive datasets/M6Doc/M6Doc_test.zip: member M6Doc_test/instances_test2017.json (range reads)
  d4la       Drive datasets/D4LA/D4LA.zip: member json/test.json (range reads)

Usage: python -I extract.py --work DIR --data-root DIR [datasets...]
"""
import argparse
import glob
import hashlib
import json
import os
import sys
import time
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drivezip  # noqa: E402


def coco_pages(d, dataset, split, source):
    cats = sorted(d["categories"], key=lambda c: c["id"])
    cidx = {c["id"]: i for i, c in enumerate(cats)}
    pages, by_img = [], {}
    for im in d["images"]:
        p = {"id": im["id"], "file": im["file_name"], "w": im["width"], "h": im["height"], "boxes": []}
        by_img[im["id"]] = p
        pages.append(p)
    orphans = 0
    for a in d["annotations"]:
        p = by_img.get(a["image_id"])
        if p is None:
            orphans += 1
            continue
        x, y, w, h = a["bbox"]
        p["boxes"].append([float(x), float(y), float(w), float(h), cidx[a["category_id"]], a["id"]])
    return {"dataset": dataset, "split": split, "source": source, "classes": [c["name"] for c in cats],
            "n_categories_declared": len(cats), "orphan_annotations": orphans,
            "coco_licenses": d.get("licenses"), "pages": pages}


def do_publaynet(a):
    import pyarrow.parquet as pq
    files = sorted(glob.glob(os.path.join(a.data_root, "publaynet/raw/validation-*.parquet")))
    assert len(files) == 8, files
    names = None
    pages = []
    for f in files:
        pf = pq.ParquetFile(f)
        if names is None:
            meta = json.loads(pf.schema_arrow.metadata[b"huggingface"])
            names = meta["info"]["features"]["annotations"]["feature"]["category"]["name"]["names"]
        t = pf.read(columns=["image_id", "file_name", "width", "height", "annotations"])
        for r in t.to_pylist():
            an = r["annotations"]
            boxes = []
            for k in range(len(an["annotation_id"])):
                x, y, w, h = an["bbox"][k]
                # category.name is a ClassLabel index into names (text, title, list, table, figure); category_id = index + 1
                ci = an["category"][k]["name"]
                assert an["category_id"][k] == ci + 1
                boxes.append([float(x), float(y), float(w), float(h), ci, an["annotation_id"][k]])
            pages.append({"id": r["image_id"], "file": r["file_name"], "w": r["width"], "h": r["height"], "boxes": boxes})
    return {"dataset": "PubLayNet", "split": "val", "classes": names, "n_categories_declared": len(names),
            "orphan_annotations": 0, "coco_licenses": None,
            "source": "HF creative-graphic-design/PubLayNet@4bfc1ae3, data/validation-0000[0-7]-of-00008.parquet", "pages": pages}


def do_docbank(a):
    z = zipfile.ZipFile(os.path.join(a.data_root, "docbank/raw/MSCOCO_Format_Annotation.zip"))
    other = {}
    for split, member in (("train", "500K_train.json"), ("valid", "500K_valid.json")):
        d = json.load(z.open(member))
        other[split] = {"pages": len(d["images"]), "boxes": len(d["annotations"]),
                        "pages_with_boxes": len({x["image_id"] for x in d["annotations"]})}
        del d
    d = json.load(z.open("500K_test.json"))
    out = coco_pages(d, "DocBank", "test", "HF liminghao1630/DocBank@783cc735, MSCOCO_Format_Annotation.zip:500K_test.json")
    out["other_splits"] = other
    return out


def do_doclaynet(a):
    path = "datasets/doclaynet/E-B2-04-doclaynet-raw.tar.zst.part-00"
    raw = drivezip.tar_zst_first_member(path, "doclaynet/raw/COCO/test.json")
    out = coco_pages(json.loads(raw), "DocLayNet", "test", f"Drive {path}, first tar member doclaynet/raw/COCO/test.json")
    out["member_sha256"] = hashlib.sha256(raw).hexdigest()
    return out


def zip_json(path, member_suffix, listing_name):
    idx = drivezip.zip_index(path)
    lst = os.path.join(A.data_root, "_archives/contents", listing_name)
    if not os.path.exists(lst):          # catalogue listing (same format as scripts/drive_catalog.py list-archives)
        with open(lst + ".part", "w") as f:
            f.write("\n".join(drivezip.listing_lines(idx)) + "\n")
        os.rename(lst + ".part", lst)
    cands = [n for n in idx if n.endswith(member_suffix) and "checkpoint" not in n and "__MACOSX" not in n]
    assert len(cands) == 1, cands
    raw = drivezip.zip_member(path, idx, cands[0])
    return cands[0], raw


def do_m6doc(a):
    path = "datasets/M6Doc/M6Doc_test.zip"
    name, raw = zip_json(path, "instances_test2017.json", "datasets__M6Doc__M6Doc_test.zip.txt")
    out = coco_pages(json.loads(raw), "M6Doc", "test", f"Drive {path}:{name}")
    out["member_sha256"] = hashlib.sha256(raw).hexdigest()
    return out


def do_d4la(a):
    path = "datasets/D4LA/D4LA.zip"
    name, raw = zip_json(path, "json/test.json", "datasets__D4LA__D4LA.zip.txt")
    out = coco_pages(json.loads(raw), "D4LA", "test", f"Drive {path}:{name}")
    out["member_sha256"] = hashlib.sha256(raw).hexdigest()
    return out


DO = {"publaynet": do_publaynet, "docbank": do_docbank, "doclaynet": do_doclaynet, "m6doc": do_m6doc, "d4la": do_d4la}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--data-root", required=True)
    ap.add_argument("datasets", nargs="*", default=list(DO))
    A = ap.parse_args()
    os.makedirs(os.path.join(A.work, "pages"), exist_ok=True)
    for ds in A.datasets:
        t0 = time.time()
        out = DO[ds](A)
        nb = sum(len(p["boxes"]) for p in out["pages"])
        dst = os.path.join(A.work, "pages", f"{ds}.json")
        with open(dst + ".part", "w") as f:
            json.dump(out, f)
        os.rename(dst + ".part", dst)
        print(f"[extract] {ds}: {len(out['pages'])} pages, {nb} boxes, {len(out['classes'])} classes "
              f"({time.time() - t0:.0f}s) -> {dst}", flush=True)
