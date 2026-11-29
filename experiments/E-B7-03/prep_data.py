#!/usr/bin/env python3
"""Data preparation for E-B7-03 (HORAE-LSv2 and TextBite -> COCO, splits, YOLO trees).

Runs in the E-B2-04 DocLayout-YOLO venv (it has Pillow); every sub-command except the image
ones needs only the standard library. Sources for every format fact are in README.md.

Sub-commands
  unzip        ZIP OUT [--prefix P]        extract members (optionally only those under prefix P,
                                           with P stripped); CRC-checked by zipfile; resumable
  textbite-fetch URL OUT                   TextBite coco/ + images/ by HTTP range requests (E-B4-03 helper)
  horae        CSV -> COCO                 HORAE_LSv2_elements.csv (';'-separated, cp1252) to COCO,
                                           7 classes = type_arkindex, polygon -> enclosing box
  textbite     COCO -> COCO                TextBite extended COCO to plain COCO with fixed class ids
                                           (mapped by NAME; 'relations' dropped and counted)
  apply-split  split json -> COCO files    train/val/test and the fixed training subsets
  pseudo-gt    GT -> DocLayNet-space GT    same images, the 11 DocLayNet categories, no boxes; the
                                           input E-B2-02 predict.py needs to name its classes
  pagelist     GT -> page list             OmniDocBench-shaped list read by E-B6-01 paddleocrvl_infer.py
  yolo-images  resized JPEG copies         longest side <= --max-side, for training only
  yolo-labels  COCO -> YOLO txt            one file per image, class index = category order by id
  yolo-set     per-run symlink tree        train/ and val/ images+labels and a dataset yaml
"""
import argparse
import ast
import csv
import hashlib
import io
import json
import os
import shutil
import sys
import unicodedata
import zipfile

HORAE_CLASSES = ["single_page", "text", "text_line", "rubrication", "miniature", "initial", "decoration"]
TEXTBITE_CLASSES = ["text", "title", "page-number"]
DOCLAYNET_CLASSES = ["Caption", "Footnote", "Formula", "List-item", "Page-footer", "Page-header",
                     "Picture", "Section-header", "Table", "Text", "Title"]


def nfc(s):
    return unicodedata.normalize("NFC", s)


def dump(obj, path, indent=None):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=indent)
    os.replace(tmp, path)


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def image_size(path):
    """Raw pixel size (no EXIF transpose) and the EXIF orientation tag (None if absent).
    UNVERIFIED: that no page carries an EXIF orientation other than 1; counted in the stats because
    cv2 (YOLO) applies it while PIL (HF processors) does not."""
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = 300_000_000  # HORAE IRHT images are capped at 8000 px (HORAE README)
    with Image.open(path) as im:
        try:
            orient = im.getexif().get(0x0112)
        except Exception:
            orient = None
        return im.size[0], im.size[1], orient


# ---------------------------------------------------------------- unzip
def cmd_unzip(a):
    n_new = n_skip = 0
    with zipfile.ZipFile(a.zip) as zf:
        for info in zf.infolist():
            name = info.filename
            if a.prefix:
                if not name.startswith(a.prefix):
                    continue
                name = name[len(a.prefix):]
            if not name or name.endswith("/"):
                continue
            if os.path.isabs(name) or ".." in name.split("/"):
                sys.exit(f"unsafe member name {info.filename!r}")
            dst = os.path.join(a.out, name)
            if os.path.isfile(dst) and os.path.getsize(dst) == info.file_size:
                n_skip += 1
                continue
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with zf.open(info) as src, open(dst + ".part", "wb") as out:
                shutil.copyfileobj(src, out, 1 << 20)  # zipfile checks the CRC at end of stream
            os.replace(dst + ".part", dst)
            n_new += 1
    print(f"unzip {a.zip}: {n_new} extracted, {n_skip} already present")


# ---------------------------------------------------------------- TextBite range fetch
def cmd_textbite_fetch(a):
    """coco/{dev,test}.json and every image they name, member by member with HTTP range requests,
    using experiments/E-B4-03/textbite_zip.py (central_directory, fetch: CRC-32 per member, files
    already present with the right size are skipped). Same folder layout as E-B4-03 (OUT/coco,
    OUT/images), so the two packs share one copy of the test pages."""
    import concurrent.futures as cf
    kb = os.environ.get("KB_ROOT")
    if not kb:
        sys.exit("KB_ROOT is not set")
    sys.path.insert(0, os.path.join(kb, "experiments", "E-B4-03"))
    import textbite_zip as tz  # reuse by path; do not edit that file
    size, mem = tz.central_directory(a.url)
    if size != a.expect_size:
        sys.exit(f"archive is {size} bytes, expected {a.expect_size} (Zenodo API 'size'): wrong record?")
    for j in ("coco/dev.json", "coco/test.json"):
        tz.fetch(a.url, j, mem[j], a.out)
    names = []
    for j in ("dev", "test"):
        names += ["images/" + im["file_name"] for im in load(os.path.join(a.out, "coco", f"{j}.json"))["images"]]
    miss = [n for n in names if n not in mem]
    if miss:
        sys.exit(f"{len(miss)} images named in the json are not in the archive, e.g. {miss[0]}")
    total = sum(mem[n]["csize"] for n in names)
    print(f"textbite-fetch: {len(names)} images, {total} bytes compressed in the archive", flush=True)
    done = 0
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        futs = [ex.submit(tz.fetch, a.url, n, mem[n], a.out) for n in names]
        for k, f in enumerate(cf.as_completed(futs), 1):
            done += f.result()
            if k % 500 == 0:
                print(f"  {k}/{len(names)} images, {done} bytes fetched this run", flush=True)
    print(f"textbite-fetch done: {done} bytes fetched this run")


# ---------------------------------------------------------------- HORAE-LSv2
def cmd_horae(a):
    raw = open(a.csv, "rb").read()
    # The CSV is not UTF-8 (byte 0xC9 for 'E-acute'); cp1252 decodes it and reproduces the
    # image file names of images.zip for 542 of its 546 page names (checked 2026-11-28).
    text = raw.decode(a.encoding)
    rows = list(csv.DictReader(io.StringIO(text), delimiter=";"))
    img_files = {}
    if not a.skip_image_check:
        for fn in os.listdir(a.images_dir):
            img_files[nfc(fn)] = fn
    elif a.image_names:
        for fn in load(a.image_names):
            img_files[nfc(fn)] = fn
    st = {"csv_rows": len(rows), "csv_pages": 0, "pages_matched": 0, "csv_pages_without_image": [],
          "images_without_annotation": [], "pages_size_mismatch": [], "exif_orientation_not_1": 0,
          "boxes": 0, "boxes_degenerate": 0, "boxes_clipped": 0, "per_class": {c: 0 for c in HORAE_CLASSES},
          "unknown_types": {}, "size_check": "skipped" if a.skip_image_check else "pillow header"}
    pages = {}
    for r in rows:
        pages.setdefault(nfc(r["page_name"]), []).append(r)
    st["csv_pages"] = len(pages)
    cat_id = {c: i + 1 for i, c in enumerate(HORAE_CLASSES)}
    images, anns = [], []
    for name in sorted(pages):
        rs = pages[name]
        if img_files and name not in img_files:
            st["csv_pages_without_image"].append(name)
            continue
        fn = img_files.get(name, name)
        W, H = int(rs[0]["width"]), int(rs[0]["height"])
        if not a.skip_image_check:
            iw, ih, orient = image_size(os.path.join(a.images_dir, fn))
            if orient not in (None, 1):
                st["exif_orientation_not_1"] += 1
        sx = sy = 1.0
        if not a.skip_image_check:
            if (iw, ih) != (W, H):
                rec = {"page": fn, "csv": [W, H], "image": [iw, ih]}
                st["pages_size_mismatch"].append(rec)
                if a.on_size_mismatch == "drop":
                    rec["action"] = "dropped"
                    continue
                # "scale": the JPEG is the CSV page resized by one factor (on the DGX, 2026-11-28: 46 of
                # 47 mismatches, IIIF images capped at 8000 px; 3 of them have polygons past the JPEG
                # edge but inside the CSV frame, so the polygons are in CSV coordinates). Scale them.
                # Otherwise ("keep", or a non-uniform mismatch) trust the image frame, coordinates unchanged.
                if a.on_size_mismatch == "scale" and abs(iw / W - ih / H) < 0.01:
                    sx, sy = iw / W, ih / H
                    rec["action"] = f"scaled x{sx:.4f} y{sy:.4f}"
                else:
                    rec["action"] = "kept, image frame, coordinates unchanged"
                W, H = iw, ih
        img_id = len(images) + 1
        images.append({"id": img_id, "file_name": fn, "width": W, "height": H})
        st["pages_matched"] += 1
        for r in rs:
            t = r["type_arkindex"]
            if t not in cat_id:
                st["unknown_types"][t] = st["unknown_types"].get(t, 0) + 1
                continue
            pts = ast.literal_eval(r["polygon"])
            xs = [float(p[0]) * sx for p in pts]
            ys = [float(p[1]) * sy for p in pts]
            x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
            cx0, cy0, cx1, cy1 = max(0.0, x0), max(0.0, y0), min(float(W), x1), min(float(H), y1)
            if (cx0, cy0, cx1, cy1) != (x0, y0, x1, y1):
                st["boxes_clipped"] += 1
            if cx1 <= cx0 or cy1 <= cy0:
                st["boxes_degenerate"] += 1
                continue
            w, h = cx1 - cx0, cy1 - cy0
            anns.append({"id": len(anns) + 1, "image_id": img_id, "category_id": cat_id[t],
                         "bbox": [round(cx0, 2), round(cy0, 2), round(w, 2), round(h, 2)],
                         "area": round(w * h, 2), "iscrowd": 0,
                         "attributes": {"class_name": r.get("class_name", ""),
                                        "class_name_arkindex": r.get("class_name_arkindex", ""),
                                        "element_id": r.get("element_id", "")}})
            st["per_class"][t] += 1
    if img_files:
        st["images_without_annotation"] = sorted(set(img_files) - set(pages))
    st["boxes"] = len(anns)
    coco = {"info": {"description": "HORAE-LSv2 (Zenodo 10.5281/zenodo.16919911) converted by E-B7-03 prep_data.py horae",
                     "source_csv": os.path.basename(a.csv)},
            "images": images, "annotations": anns,
            "categories": [{"id": i + 1, "name": c, "supercategory": "region"} for i, c in enumerate(HORAE_CLASSES)]}
    dump(coco, a.out)
    dump(st, a.stats, indent=1)
    print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in st.items()}, ensure_ascii=False))
    if st["unknown_types"]:
        sys.exit(f"unknown type_arkindex values: {st['unknown_types']}")


# ---------------------------------------------------------------- TextBite
def cmd_textbite(a):
    src = load(a.inp)
    by_name = {c["name"]: c["id"] for c in src["categories"]}
    if set(by_name) != set(TEXTBITE_CLASSES):
        sys.exit(f"TextBite categories {sorted(by_name)} differ from {TEXTBITE_CLASSES}")
    old2new = {by_name[n]: i + 1 for i, n in enumerate(TEXTBITE_CLASSES)}
    st = {"images_in": len(src["images"]), "annotations_in": len(src["annotations"]),
          "relations_dropped": len(src.get("relations", [])), "pages_size_mismatch": [],
          "exif_orientation_not_1": 0, "images_missing": [], "boxes_degenerate": 0, "boxes_clipped": 0,
          "per_class": {c: 0 for c in TEXTBITE_CLASSES}, "handwritten_pages": 0,
          "size_check": "skipped" if a.skip_image_check else "pillow header",
          "category_ids_in_source": by_name}
    img_map, images = {}, []
    for im in src["images"]:
        W, H = int(im["width"]), int(im["height"])
        if not a.skip_image_check:
            p = os.path.join(a.images_dir, im["file_name"])
            if not os.path.isfile(p):
                st["images_missing"].append(im["file_name"])
                continue
            iw, ih, orient = image_size(p)
            if orient not in (None, 1):
                st["exif_orientation_not_1"] += 1
            if (iw, ih) != (W, H):
                st["pages_size_mismatch"].append({"page": im["file_name"], "json": [W, H], "image": [iw, ih]})
                if a.on_size_mismatch == "drop":
                    continue
                W, H = iw, ih
        new = {"id": len(images) + 1, "file_name": im["file_name"], "width": W, "height": H,
               "handwritten": int(im.get("handwritten", 0))}
        st["handwritten_pages"] += new["handwritten"]
        img_map[im["id"]] = new
        images.append(new)
    anns = []
    for an in src["annotations"]:
        im = img_map.get(an["image_id"])
        if im is None:
            continue
        x, y, w, h = [float(v) for v in an["bbox"]]
        x0, y0, x1, y1 = max(0.0, x), max(0.0, y), min(float(im["width"]), x + w), min(float(im["height"]), y + h)
        if (x0, y0, x1, y1) != (x, y, x + w, y + h):
            st["boxes_clipped"] += 1
        if x1 <= x0 or y1 <= y0:
            st["boxes_degenerate"] += 1
            continue
        cid = old2new[an["category_id"]]
        anns.append({"id": len(anns) + 1, "image_id": im["id"], "category_id": cid,
                     "bbox": [round(x0, 2), round(y0, 2), round(x1 - x0, 2), round(y1 - y0, 2)],
                     "area": round((x1 - x0) * (y1 - y0), 2), "iscrowd": int(an.get("iscrowd", 0)),
                     "attributes": {"source_annotation_id": an["id"]}})
        st["per_class"][TEXTBITE_CLASSES[cid - 1]] += 1
    st["images_out"], st["annotations_out"] = len(images), len(anns)
    coco = {"info": {"description": f"TextBite {os.path.basename(a.inp)} converted by E-B7-03 prep_data.py textbite"},
            "images": images, "annotations": anns,
            "categories": [{"id": i + 1, "name": c, "supercategory": "region"} for i, c in enumerate(TEXTBITE_CLASSES)]}
    dump(coco, a.out)
    dump(st, a.stats, indent=1)
    print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in st.items()}, ensure_ascii=False))
    if st["images_missing"]:
        sys.exit(f"{len(st['images_missing'])} images listed in {a.inp} are missing, e.g. {st['images_missing'][0]}")


# ---------------------------------------------------------------- splits
def subset_coco(coco, names, tag):
    keep = {nfc(n) for n in names}
    imgs = [im for im in coco["images"] if nfc(im["file_name"]) in keep]
    ids = {im["id"] for im in imgs}
    out = dict(coco)
    out["info"] = dict(coco.get("info", {}), subset=tag)
    out["images"] = imgs
    out["annotations"] = [an for an in coco["annotations"] if an["image_id"] in ids]
    return out, keep - {nfc(im["file_name"]) for im in imgs}


def sha_names(names):
    return hashlib.sha256("\n".join(sorted(nfc(n) for n in names)).encode()).hexdigest()


def cmd_apply_split(a):
    sp = load(a.split)
    st = {"split_file": os.path.basename(a.split), "missing": {}}
    if a.dataset == "horae-lsv2":
        allc = load(os.path.join(a.coco_dir, "all.json"))
        parts = {"train": sp["train"], "val": sp["val"], "test": sp["test"]}
        listed = {nfc(n) for k in parts for n in parts[k]}
        extra = sorted(nfc(im["file_name"]) for im in allc["images"] if nfc(im["file_name"]) not in listed)
        if extra:
            sys.exit(f"{len(extra)} converted pages are in no split of {a.split}, e.g. {extra[0]}")
        sources = {k: allc for k in parts}
    else:
        dev = load(os.path.join(a.coco_dir, "dev.json"))
        test = load(os.path.join(a.coco_dir, "test.json"))
        val = {nfc(n) for n in sp["val"]}
        train = [im["file_name"] for im in dev["images"] if nfc(im["file_name"]) not in val]
        if sha_names(train) != sp["train_sha256"]:
            print(f"WARNING: train list (dev minus val, {len(train)} pages) differs from the split file "
                  f"(sha256 {sp['train_sha256']}, {sp['counts']['train']} pages)", file=sys.stderr)
            st["train_sha256_mismatch"] = True
        parts = {"train": train, "val": sp["val"], "test": [im["file_name"] for im in test["images"]]}
        sources = {"train": dev, "val": dev, "test": test}
    counts = {}
    for k, names in parts.items():
        c, miss = subset_coco(sources[k], names, k)
        st["missing"][k] = sorted(miss)
        counts[k] = {"images": len(c["images"]), "boxes": len(c["annotations"])}
        dump(c, os.path.join(a.coco_dir, f"{k}.json"))
    train_c = load(os.path.join(a.coco_dir, "train.json"))
    for size, draws in sp["subsets"].items():
        for d, names in draws.items():
            c, miss = subset_coco(train_c, names, f"train_{size}_{d}")
            if miss:
                sys.exit(f"subset {size}/{d}: {len(miss)} pages not in train, e.g. {sorted(miss)[0]}")
            counts[f"train_{size}_{d}"] = {"images": len(c["images"]), "boxes": len(c["annotations"])}
            dump(c, os.path.join(a.coco_dir, f"train_{size}_{d}.json"))
    st["counts"] = counts
    dump(st, os.path.join(a.coco_dir, "split_stats.json"), indent=1)
    print(json.dumps(counts))
    n_miss = sum(len(v) for v in st["missing"].values())
    if n_miss:
        print(f"WARNING: {n_miss} split pages are not in the converted COCO (see split_stats.json)", file=sys.stderr)


# ---------------------------------------------------------------- inputs for the reused predictors
def cmd_pseudo_gt(a):
    g = load(a.gt)
    out = {"info": {"description": f"DocLayNet-space copy of {os.path.basename(a.gt)} for E-B2-02 predict.py; no boxes"},
           "images": g["images"], "annotations": [],
           "categories": [{"id": i + 1, "name": n, "supercategory": "layout"} for i, n in enumerate(DOCLAYNET_CLASSES)]}
    dump(out, a.out)


def cmd_pagelist(a):
    g = load(a.gt)
    dump([{"page_info": {"image_path": im["file_name"], "page_no": i, "width": im["width"], "height": im["height"]}}
          for i, im in enumerate(g["images"])], a.out)


# ---------------------------------------------------------------- YOLO
def _resize_one(job):
    src, dst, max_side = job
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = 300_000_000
    if os.path.isfile(dst):
        return "skip"
    with Image.open(src) as im:
        w, h = im.size
        r = min(1.0, max_side / float(max(w, h)))
        if im.mode not in ("RGB", "L"):
            im = im.convert("RGB")
        if r < 1.0:
            im = im.resize((max(1, round(w * r)), max(1, round(h * r))), Image.LANCZOS)
        im.save(dst + ".part.jpg", "JPEG", quality=95)  # no EXIF copied: pixels stay in raw orientation
    os.replace(dst + ".part.jpg", dst)
    return "done"


def cmd_yolo_images(a):
    import multiprocessing as mp
    jobs = []
    os.makedirs(a.out, exist_ok=True)
    for c in a.coco:
        for im in load(c)["images"]:
            stem = os.path.splitext(im["file_name"])[0]
            jobs.append((os.path.join(a.images_dir, im["file_name"]), os.path.join(a.out, stem + ".jpg"), a.max_side))
    with mp.Pool(a.workers) as pool:
        res = pool.map(_resize_one, jobs, chunksize=8)
    print(f"yolo-images: {res.count('done')} written, {res.count('skip')} already present -> {a.out}")


def cmd_yolo_labels(a):
    os.makedirs(a.out, exist_ok=True)
    n_img = n_box = 0
    for c in a.coco:
        coco = load(c)
        cats = sorted(coco["categories"], key=lambda x: x["id"])
        idx = {cat["id"]: i for i, cat in enumerate(cats)}
        per = {}
        for an in coco["annotations"]:
            if not an.get("iscrowd", 0):
                per.setdefault(an["image_id"], []).append(an)
        for im in coco["images"]:
            W, H = float(im["width"]), float(im["height"])
            lines = []
            for an in per.get(im["id"], []):
                x, y, w, h = an["bbox"]
                lines.append(f"{idx[an['category_id']]} {(x + w / 2) / W:.6f} {(y + h / 2) / H:.6f} {w / W:.6f} {h / H:.6f}")
            stem = os.path.splitext(im["file_name"])[0]
            with open(os.path.join(a.out, stem + ".txt"), "w") as f:
                f.write("\n".join(lines) + ("\n" if lines else ""))
            n_img += 1
            n_box += len(lines)
    print(f"yolo-labels: {n_img} files, {n_box} boxes -> {a.out}")


def cmd_yolo_set(a):
    """Per-run tree, so each run has its own Ultralytics labels.cache (runs may share a dataset)."""
    names = None
    for part, cpath in (("train", a.train_coco), ("val", a.val_coco)):
        coco = load(cpath)
        cats = [c["name"] for c in sorted(coco["categories"], key=lambda x: x["id"])]
        if names is None:
            names = cats
        elif cats != names:
            sys.exit("train and val category lists differ")
        di, dl = os.path.join(a.out, part, "images"), os.path.join(a.out, part, "labels")
        os.makedirs(di, exist_ok=True)
        os.makedirs(dl, exist_ok=True)
        for im in coco["images"]:
            stem = os.path.splitext(im["file_name"])[0]
            si = os.path.abspath(os.path.join(a.images, stem + ".jpg"))
            sl = os.path.abspath(os.path.join(a.labels, stem + ".txt"))
            if not (os.path.isfile(si) and os.path.isfile(sl)):
                sys.exit(f"missing resized image or label for {im['file_name']} (run setup.sh)")
            for s, d in ((si, os.path.join(di, stem + ".jpg")), (sl, os.path.join(dl, stem + ".txt"))):
                if not os.path.lexists(d):
                    os.symlink(s, d)
    with open(a.yaml, "w", encoding="utf-8") as f:
        f.write("# Written by experiments/E-B7-03/prep_data.py yolo-set\n")
        f.write(f"path: {os.path.abspath(a.out)}\ntrain: train/images\nval: val/images\nnames:\n")
        for i, n in enumerate(names):
            f.write(f"  {i}: \"{n}\"\n")
    print(f"yolo-set: {a.yaml} names={names}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("unzip"); p.add_argument("zip"); p.add_argument("out"); p.add_argument("--prefix", default="")
    p = sub.add_parser("textbite-fetch"); p.add_argument("url"); p.add_argument("out")
    p.add_argument("--expect-size", type=int, required=True); p.add_argument("-j", "--jobs", type=int, default=8)
    p = sub.add_parser("horae")
    p.add_argument("--csv", required=True); p.add_argument("--images-dir"); p.add_argument("--out", required=True)
    p.add_argument("--stats", required=True); p.add_argument("--encoding", default="cp1252")
    p.add_argument("--on-size-mismatch", choices=["drop", "keep", "scale"], default="drop")
    p.add_argument("--skip-image-check", action="store_true", help="offline split generation only")
    p.add_argument("--image-names", help="with --skip-image-check: JSON list of image file names")
    p = sub.add_parser("textbite")
    p.add_argument("--in", dest="inp", required=True); p.add_argument("--images-dir"); p.add_argument("--out", required=True)
    p.add_argument("--stats", required=True); p.add_argument("--on-size-mismatch", choices=["drop", "keep"], default="drop")
    p.add_argument("--skip-image-check", action="store_true", help="offline split generation only")
    p = sub.add_parser("apply-split")
    p.add_argument("--split", required=True); p.add_argument("--dataset", choices=["horae-lsv2", "textbite"], required=True)
    p.add_argument("--coco-dir", required=True)
    p = sub.add_parser("pseudo-gt"); p.add_argument("--gt", required=True); p.add_argument("--out", required=True)
    p = sub.add_parser("pagelist"); p.add_argument("--gt", required=True); p.add_argument("--out", required=True)
    p = sub.add_parser("yolo-images")
    p.add_argument("--coco", nargs="+", required=True); p.add_argument("--images-dir", required=True)
    p.add_argument("--out", required=True); p.add_argument("--max-side", type=int, default=1600)
    p.add_argument("--workers", type=int, default=8)
    p = sub.add_parser("yolo-labels"); p.add_argument("--coco", nargs="+", required=True); p.add_argument("--out", required=True)
    p = sub.add_parser("yolo-set")
    p.add_argument("--train-coco", required=True); p.add_argument("--val-coco", required=True)
    p.add_argument("--images", required=True); p.add_argument("--labels", required=True)
    p.add_argument("--out", required=True); p.add_argument("--yaml", required=True)
    a = ap.parse_args()
    if a.cmd in ("horae", "textbite") and not a.skip_image_check and not a.images_dir:
        ap.error("--images-dir is required unless --skip-image-check")
    {"unzip": cmd_unzip, "textbite-fetch": cmd_textbite_fetch, "horae": cmd_horae, "textbite": cmd_textbite, "apply-split": cmd_apply_split,
     "pseudo-gt": cmd_pseudo_gt, "pagelist": cmd_pagelist, "yolo-images": cmd_yolo_images,
     "yolo-labels": cmd_yolo_labels, "yolo-set": cmd_yolo_set}[a.cmd](a)


if __name__ == "__main__":
    main()
