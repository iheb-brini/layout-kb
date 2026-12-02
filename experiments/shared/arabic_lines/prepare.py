#!/usr/bin/env python3
"""Prepare one Arabic-script text-line dataset into the shared layout.

    python prepare.py <dataset> --out $DATA_ROOT/arabic-lines/<dataset> [--raw DIR] [--blla-lists DIR]

Writes exactly:
    images/<page_id>.<ext>   symlink to the original image (extension lower-cased)
    gt/<page_id>.xml         PAGE 2019-07-15, TextLine Coords + Baseline (derived ones marked in
                             TextLine/@custom "derived {baseline:<rule>;}" or "{polygon:<rule>;}")
    splits.json              {"test", "fewshot_pool", "fewshot": {"1"|"3"|"5": {"s0","s1","s2"}}, "val"}
    difficulty.json          {<test page_id>: {line_density, touching_rate, curvature,
                             orientation_spread, marginal_share, bucket: {...}, blla_trained, ...}}
    prep_summary.json        counts, derivation counts, rules, thresholds, split rule, sources

Datasets (README.md, datasets.json): badam muharaf arams vml-ahte vml-moc rasm agapet tq2025 makhzan.
Raw data come from get_data.sh (or E-B3-05 / E-B4-03 for badam, muharaf, arams).
Needs numpy and Pillow (the kraken venv of E-B3-02 has both). Run with `python -I`.
"""
import argparse
import csv
import glob
import importlib.util
import json
import os
import random
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import alines as A  # noqa: E402

KB = HERE.parent.parent.parent
EB305 = Path(os.environ.get("EB305_PY", KB / "experiments" / "E-B3-05" / "eb305.py"))
IMG_EXT = (".jpg", ".jpeg", ".png", ".tif", ".tiff")
FEWSHOT_K = (1, 3, 5)
FEWSHOT_SEEDS = ("s0", "s1", "s2")
SPLIT_RULE_VERSION = "v1"

# split: "official" uses the dataset's own split hints; "random" draws val and pool with a
# seeded RNG from the sorted page ids, the rest is test. val_from_pool: when the dataset has no
# validation split, that many pages are drawn (seeded) out of the pool into val.
SPEC = {
    "badam":    {"split": "official", "val_from_pool": 10, "polygons": False, "marginal_gt": False,
                 "redistributable": True},
    "muharaf":  {"split": "official", "val_from_pool": 0, "polygons": True, "marginal_gt": False,
                 "redistributable": False},
    "arams":    {"split": "official", "val_from_pool": 0, "polygons": True, "marginal_gt": True,
                 "redistributable": False},
    "vml-ahte": {"split": "official", "val_from_pool": 2, "polygons": True, "marginal_gt": False,
                 "redistributable": True},
    "vml-moc":  {"split": "official", "val_from_pool": 2, "polygons": True, "marginal_gt": False,
                 "redistributable": True},
    "rasm":     {"split": "random", "n_val": 10, "n_pool": 20, "polygons": True, "marginal_gt": True,
                 "redistributable": True},
    "agapet":   {"split": "random", "n_val": 10, "n_pool": 20, "polygons": True, "marginal_gt": "unverified",
                 "redistributable": True},
    "tq2025":   {"split": "random", "n_val": 4, "n_pool": 10, "polygons": True, "marginal_gt": True,
                 "redistributable": True},
    "makhzan":  {"split": "official", "val_from_pool": 10, "polygons": True, "marginal_gt": True,
                 "redistributable": False},
}


def die(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def default_raw(ds, data_root):
    d = Path(data_root)
    return {"badam": d / "badam" / "raw", "muharaf": d / "muharaf-pagexml" / "raw",
            "arams": d / "arams-28k" / "raw"}.get(ds, d / "arabic-lines" / "_raw" / ds)


def safe_id(s):
    # runs of other characters become one "_"; existing "__" separators are kept
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s.strip()).strip("_.")


def eb305():
    if not EB305.is_file():
        die(f"{EB305} not found (BADAM and Muharaf readers are reused from E-B3-05)")
    spec = importlib.util.spec_from_file_location("eb305", EB305)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def find_image(directory, stem, hint=None):
    if hint:
        p = Path(directory) / Path(hint).name
        if p.is_file():
            return p
    for ext in IMG_EXT + tuple(e.upper() for e in IMG_EXT):
        p = Path(directory) / (stem + ext)
        if p.is_file():
            return p
    return None


def page_lines(pg, marginal_fn=None):
    out = []
    for l in pg["lines"]:
        out.append({"polygon": l["polygon"], "baseline": l["baseline"],
                    "marginal_gt": marginal_fn(l) if marginal_fn else None,
                    "interlinear_gt": ("interlinear" in (l.get("line_type") or "").lower()) if marginal_fn else None})
    return out


# ------------------------------------------------------------------ readers
# Each returns a list of page dicts: page_id, image (Path), lines, width, height,
# official (train|val|test|None), blla_path (path as in the kraken default model's lists or None).

def read_badam(raw, args):
    # Reuses E-B3-05: read_badam (tar layout badam/{train,val}/..., val/ = the paper's test set)
    # and fixed_page_xml (repairs the malformed Metadata block of every BADAM PAGE file).
    m = eb305()
    # eb305.read_badam(raw, seed, val_frac) always moves max(1, ...) train pages to "val"; we want
    # the whole train folder as pool, so the folders are read here with the same layout rules.
    root = Path(raw) / "badam" if (Path(raw) / "badam").is_dir() else Path(raw)
    pages = []
    for folder, split in (("train", "train"), ("val", "test")):
        d = root / folder
        if not d.is_dir():
            die(f"BADAM: {d} not found (run E-B3-05 setup.sh with DATASETS=badam, or get_data.sh badam)")
        for xml in sorted(d.rglob("*.xml")):
            stem = xml.name[: -len(".xml")]
            img = find_image(xml.parent, stem)
            if img is None:
                die(f"BADAM: no image for {xml}")
            txt = m.fixed_page_xml(xml.read_text(encoding="utf-8"), str(img.resolve()), "badam")
            tmp = Path(args.out) / ".tmp_badam.xml"
            tmp.parent.mkdir(parents=True, exist_ok=True)
            tmp.write_text(txt, encoding="utf-8")
            pg = A.read_page(tmp)
            rel = xml.relative_to(d)
            pid = safe_id("__".join(rel.parts[:-1] + (stem.replace(".plain", ""),)))
            pages.append({"page_id": pid, "image": img, "lines": page_lines(pg), "width": pg["width"],
                          "height": pg["height"], "official": split, "blla_path": None})
    (Path(args.out) / ".tmp_badam.xml").unlink(missing_ok=True)
    return pages


def read_muharaf(raw, args):
    # Reuses E-B3-05 read_muharaf: authors' split set0 from Muharaf-public (Zenodo 11492215).
    m = eb305()
    split_dir = args.muharaf_split or str(Path(raw).parent / "split")
    recs = m.read_muharaf(Path(raw), split_dir)
    pages = []
    for r in recs:
        if r["split"] not in ("train", "val", "test"):
            continue
        pg = A.read_page(r["xml"])
        pages.append({"page_id": safe_id(r["key"]), "image": r["image"], "lines": page_lines(pg),
                      "width": pg["width"], "height": pg["height"], "official": r["split"],
                      "blla_path": r["blla_path"]})
    return pages


def _arams_image(page_image, images_root):
    # Same candidate list as AraMS-28k scripts/htr_builder/image_utils.py resolve_image_path
    # (as reimplemented in experiments/E-B4-03/ro_data.py _resolve_image).
    cands = [os.path.join(images_root, page_image),
             os.path.join(images_root, page_image.replace("images/", "", 1).lstrip("/")),
             os.path.join(images_root, os.path.basename(page_image)), page_image]
    parts = page_image.split("/")
    cands += [os.path.join(images_root, *parts[i:]) for i in range(1, len(parts))]
    return next((Path(c) for c in cands if os.path.isfile(c)), None)


def read_arams(raw, args):
    # Line records per schema/line_record.schema.json (GitHub ArchaText/AraMS-28k-Dataset @ 6041ed2):
    # geometry.baseline, geometry.boundary_polygon, geometry.bounding_box (each nullable);
    # line_type main|margin; split train|val|test (book-level, splits/splits.json); review.deleted.
    files = sorted(glob.glob(os.path.join(raw, "**", "*_unified.json"), recursive=True))
    if not files:
        die(f"AraMS-28k: no *_unified.json under {raw} (get_data.sh arams, ACCEPT_ARAMS=1)")
    images_root = next((d for d in glob.glob(os.path.join(raw, "**", "images"), recursive=True)
                        if os.path.isdir(d)), raw)
    by_page = {}
    for f in files:
        for r in json.load(open(f, encoding="utf-8")):
            if (r.get("review") or {}).get("deleted", False):
                continue
            by_page.setdefault(str(r["page_id"]), []).append(r)
    pages = []
    for pid, recs in sorted(by_page.items()):
        lines = []
        for r in sorted(recs, key=lambda r: (r.get("line_type") != "main", r.get("line_idx") or 0)):
            g = r.get("geometry") or {}
            poly = [tuple(map(float, p)) for p in (g.get("boundary_polygon") or [])]
            bl = [tuple(map(float, p)) for p in (g.get("baseline") or [])]
            bb = g.get("bounding_box")
            derived_poly = None
            if len(poly) < 3 and isinstance(bb, dict) and all(k in bb for k in "xywh"):
                x, y, w, h = (float(bb[k]) for k in "xywh")
                poly, derived_poly = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], "bounding_box"
            lines.append({"polygon": poly, "baseline": bl, "marginal_gt": r.get("line_type") == "margin",
                          "interlinear_gt": None, "derived_polygon": derived_poly})
        img = _arams_image(recs[0].get("page_image", ""), images_root)
        splits = {r.get("split") for r in recs}
        if len(splits) != 1:
            die(f"AraMS-28k page {pid} has lines in several splits: {splits}")
        pages.append({"page_id": safe_id(pid), "image": img, "lines": lines, "width": 0, "height": 0,
                      "official": splits.pop(), "blla_path": None})
    return pages


def _read_vml(raw, args, prefix_xml, prefix_img):
    pages = []
    for split in ("train", "test"):
        xml_dir = Path(raw) / prefix_xml.format(split=split)
        img_dir = Path(raw) / prefix_img.format(split=split)
        if not xml_dir.is_dir():
            die(f"{xml_dir} not found (run get_data.sh)")
        for xml in sorted(xml_dir.glob("*.xml")):
            pg = A.read_page(xml)
            img = find_image(img_dir, xml.stem, pg["image"])
            pages.append({"page_id": safe_id(xml.stem), "image": img, "lines": page_lines(pg),
                          "width": pg["width"], "height": pg["height"], "official": split, "blla_path": None})
    return pages


def read_vml_ahte(raw, args):
    # ahte_dataset.zip layout (central directory read 2026-12-02): ahte_{train,test}_ground_xml/*.xml,
    # ahte_{train,test}_binary_images/*.png (20 train, 10 test).
    return _read_vml(raw, args, "ahte_{split}_ground_xml", "ahte_{split}_binary_images")


def read_vml_moc(raw, args):
    # moc_dataset.zip (Zenodo 3559101): moc_dataset/{train,test}/moc_{split}_xml/*.xml and
    # moc_{split}_images/*.png (20 train, 10 test).
    return _read_vml(raw, args, "moc_dataset/{split}/moc_{split}_xml", "moc_dataset/{split}/moc_{split}_images")


def _marg_region(l):
    return "marginal" in (l.get("region_type") or "").lower() or "margin" in (l.get("region_type") or "").lower()


def read_rasm(raw, args):
    # RASM2019_part_{1,2}.zip (British Library, DOI 10.23636/1135): flat <shelfmark>_<nnnn>.tif + .xml,
    # PAGE 2013-07-15, regions 'paragraph' / 'marginalia', TextLine Coords, no Baseline.
    pages = []
    for xml in sorted(Path(raw).rglob("*.xml")):
        try:
            pg = A.read_page(xml)
        except (ValueError, Exception) as e:  # noqa: BLE001 - non-PAGE xml (none expected)
            print(f"skip {xml}: {e}")
            continue
        img = find_image(xml.parent, xml.stem, pg["image"])
        pages.append({"page_id": safe_id(xml.stem), "image": img, "lines": page_lines(pg, _marg_region),
                      "width": pg["width"], "height": pg["height"], "official": None, "blla_path": None})
    return pages


def read_agapet(raw, args):
    # Zenodo 15473122: three zips extracted by get_data.sh into <raw>/<zip stem>/ ; Transkribus PAGE
    # 2013 (TextLine Coords + Baseline). METS.xml and any non-PAGE xml are skipped.
    pages = []
    for xml in sorted(Path(raw).rglob("*.xml")):
        if xml.name.upper().startswith("METS"):
            continue
        try:
            pg = A.read_page(xml)
        except Exception as e:  # noqa: BLE001
            print(f"skip {xml}: {e}")
            continue
        coll = xml.relative_to(raw).parts[0]
        img = find_image(xml.parent, xml.stem, pg["image"])
        pages.append({"page_id": safe_id(f"{coll}__{xml.stem}"), "image": img,
                      "lines": page_lines(pg, _marg_region), "width": pg["width"], "height": pg["height"],
                      "official": None, "blla_path": None})
    return pages


def _alto_marg(l):
    return "margin" in (l.get("region_type") or "").lower()


def read_tq2025(raw, args):
    # Zenodo 17107061: ten <manuscript>_alto.zip, each <n>_<hash>_default.{jpg,xml} (ALTO v4,
    # eScriptorium: TextLine BASELINE + Shape/Polygon, block types MarginTextZone / Marginal_Material,
    # line type InterlinearLine) + METS.xml. get_data.sh extracts each into <raw>/<zip stem>/.
    pages = []
    for xml in sorted(Path(raw).rglob("*.xml")):
        if xml.name.upper().startswith("METS"):
            continue
        pg = A.read_alto(xml)
        coll = xml.relative_to(raw).parts[0].replace("_alto", "")
        img = find_image(xml.parent, xml.stem, pg["image"])
        pages.append({"page_id": safe_id(f"{coll}__{xml.stem}"), "image": img,
                      "lines": page_lines(pg, _alto_marg), "width": pg["width"], "height": pg["height"],
                      "official": None, "blla_path": None})
    return pages


def read_makhzan(raw, args):
    # Zenodo 19861912 (CC-BY-NC-SA-4.0, gated): OpenITI-Makhzan_Data_2026-1-2.zip holds Doc<id>.zip,
    # each with <DocID>_<DocPartID>.{jpg,xml} (ALTO v4) + METS.xml. Split from the metadata TSV:
    # test = 'Dataset Source' ACDC-Evaluation (123 parts, all 'Segmentation Complete' TRUE);
    # pool = 'Segmentation Complete' TRUE, 'Type' manuscript, source Research (95 parts); rest unused.
    tsv = next(iter(sorted(Path(raw).glob("OpenITI-Makhzan_Metadata_*.tsv"))), None)
    if tsv is None:
        die(f"MAKHZAN metadata TSV not found in {raw}")
    split_of = {}
    with open(tsv, encoding="utf-8") as fp:
        for r in csv.DictReader(fp, delimiter="\t"):
            key = f"{r['Doc ID']}_{r['Doc Part ID']}"
            if r["Dataset Source"] == "ACDC-Evaluation":
                split_of[key] = "test"
            elif (r["Segmentation Complete"] == "TRUE" and r["Type"] == "manuscript"
                  and r["Dataset Source"] == "Research"):
                split_of[key] = "train"
    docs = Path(raw) / "docs"
    if not docs.is_dir():
        die(f"{docs} missing (get_data.sh makhzan unpacks the per-document zips there)")
    pages = []
    for xml in sorted(docs.rglob("*.xml")):
        if xml.name.upper().startswith("METS") or xml.stem not in split_of:
            continue
        pg = A.read_alto(xml)
        img = find_image(xml.parent, xml.stem, pg["image"])
        pages.append({"page_id": safe_id(xml.stem), "image": img, "lines": page_lines(pg, _alto_marg),
                      "width": pg["width"], "height": pg["height"], "official": split_of[xml.stem],
                      "blla_path": None})
    missing = len(split_of) - len(pages)
    if missing:
        print(f"MAKHZAN: {missing} parts listed in the TSV split have no ALTO file")
    return pages


READERS = {"badam": read_badam, "muharaf": read_muharaf, "arams": read_arams, "vml-ahte": read_vml_ahte,
           "vml-moc": read_vml_moc, "rasm": read_rasm, "agapet": read_agapet, "tq2025": read_tq2025,
           "makhzan": read_makhzan}


# ------------------------------------------------------------------ splits
def make_splits(ds, pages, spec):
    ids = sorted(p["page_id"] for p in pages)
    if spec["split"] == "random":
        rng = random.Random(f"{ds}|split|{SPLIT_RULE_VERSION}")
        order = ids[:]
        rng.shuffle(order)
        val = sorted(order[:spec["n_val"]])
        pool = sorted(order[spec["n_val"]:spec["n_val"] + spec["n_pool"]])
        test = sorted(order[spec["n_val"] + spec["n_pool"]:])
    else:
        off = {p["page_id"]: p["official"] for p in pages}
        test = sorted(i for i in ids if off[i] == "test")
        pool = sorted(i for i in ids if off[i] == "train")
        val = sorted(i for i in ids if off[i] == "val")
        if not val and spec.get("val_from_pool"):
            rng = random.Random(f"{ds}|val|{SPLIT_RULE_VERSION}")
            order = pool[:]
            rng.shuffle(order)
            val = sorted(order[:spec["val_from_pool"]])
            pool = sorted(set(pool) - set(val))
    few = {}
    for k in FEWSHOT_K:
        few[str(k)] = {}
        for s in FEWSHOT_SEEDS:
            rng = random.Random(f"{ds}|fewshot|k={k}|{s}|{SPLIT_RULE_VERSION}")
            few[str(k)][s] = sorted(rng.sample(pool, min(k, len(pool))))
    assert not (set(test) & set(pool)) and not (set(test) & set(val)) and not (set(val) & set(pool))
    return {"test": test, "fewshot_pool": pool, "fewshot": few, "val": val}


def read_blla_lists(d):
    sets = {}
    for name in ("train", "val", "test"):
        f = Path(d) / f"{name}.lst"
        if not f.is_file():
            return None
        sets[name] = {re.sub(r"^\./", "", l.strip()) for l in f.read_text().splitlines() if l.strip()}
    return sets


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dataset", choices=sorted(READERS))
    ap.add_argument("--out", required=True)
    ap.add_argument("--raw", help="raw data folder (default: see default_raw)")
    ap.add_argument("--data-root", default=os.environ.get("DATA_ROOT", ""))
    ap.add_argument("--blla-lists", help="folder with the kraken default model's train/val/test.lst "
                    "(default $DATA_ROOT/_weights/kraken-7.2-blla-lists, as fetched by E-B3-05 / get_data.sh)")
    ap.add_argument("--muharaf-split", help="folder with pretrain_{train,valid,test}_1150.json")
    ap.add_argument("--overwrite", action="store_true")
    args = ap.parse_args()
    ds = args.dataset
    spec = SPEC[ds]
    if not args.data_root and not args.raw:
        die("set DATA_ROOT or pass --raw")
    raw = Path(args.raw) if args.raw else default_raw(ds, args.data_root)
    out = Path(args.out)
    if (out / "splits.json").exists() and not args.overwrite:
        die(f"{out} already prepared; pass --overwrite to rebuild")
    (out / "images").mkdir(parents=True, exist_ok=True)
    (out / "gt").mkdir(parents=True, exist_ok=True)
    args.out = str(out)

    pages = READERS[ds](raw, args)
    stats = Counter()
    kept = []
    for p in pages:
        stats["pages_read"] += 1
        if p["image"] is None or not Path(p["image"]).is_file():
            stats["dropped_no_image"] += 1
            continue
        if not p["width"] or not p["height"]:
            from PIL import Image
            with Image.open(p["image"]) as im:
                p["width"], p["height"] = im.size
        lines = []
        bls_for_spacing = [l["baseline"] for l in p["lines"] if len(l["baseline"]) >= 2]
        spacing = A.page_line_spacing(bls_for_spacing, p["height"])
        for l in p["lines"]:
            poly, bl, der = list(l["polygon"]), list(l["baseline"]), {}
            if l.get("derived_polygon"):
                der["polygon"] = l["derived_polygon"]
            if len(poly) < 3 and len(bl) >= 2:
                poly = A.polygon_from_baseline(bl, spacing)
                der["polygon"] = A.RULES["polygon_from_baseline"]
            if len(poly) < 3:
                stats["lines_dropped_no_geometry"] += 1
                continue
            if len(bl) < 2:
                bl = A.baseline_from_polygon(poly)
                der["baseline"] = A.RULES["baseline_from_polygon"]
                if len(bl) < 2:
                    stats["lines_dropped_degenerate_polygon"] += 1
                    continue
            stats["lines"] += 1
            stats["baselines_derived"] += "baseline" in der
            stats["polygons_derived"] += "polygon" in der
            lines.append({"polygon": poly, "baseline": bl, "derived": der,
                          "marginal": bool(l.get("marginal_gt")), "marginal_gt": l.get("marginal_gt"),
                          "interlinear_gt": l.get("interlinear_gt"), "id": f"l{len(lines)}"})
        if not lines:
            stats["dropped_no_lines"] += 1
            continue
        p["lines"] = lines
        kept.append(p)
    ids = [p["page_id"] for p in kept]
    dup = [k for k, v in Counter(ids).items() if v > 1]
    if dup:
        die(f"duplicate page ids after sanitising: {dup[:5]}")

    for p in kept:
        ext = Path(p["image"]).suffix.lower()
        link = out / "images" / f"{p['page_id']}{ext}"
        if link.is_symlink() or link.exists():
            link.unlink()
        link.symlink_to(Path(p["image"]).resolve())
        p["image_name"] = link.name
        A.write_page(out / "gt" / f"{p['page_id']}.xml", link.name, p["width"], p["height"], p["lines"],
                     creator=f"layout-kb experiments/shared/arabic_lines/prepare.py {ds}")

    splits = make_splits(ds, kept, spec)
    (out / "splits.json").write_text(json.dumps(splits, indent=1))

    blla_dir = args.blla_lists or (os.path.join(args.data_root, "_weights", "kraken-7.2-blla-lists")
                                   if args.data_root else None)
    bl = read_blla_lists(blla_dir) if blla_dir else None
    if bl is None and ds == "muharaf":
        die(f"kraken default-model lists not found in {blla_dir}; run get_data.sh (it fetches them)")
    by_id = {p["page_id"]: p for p in kept}
    diff = {}
    for pid in splits["test"]:
        p = by_id[pid]
        poly_ann = not any("polygon" in l["derived"] for l in p["lines"])
        bl_ann = not any("baseline" in l["derived"] for l in p["lines"])
        d = A.difficulty(p["lines"], p["height"], polygons_annotated=poly_ann, baselines_annotated=bl_ann)
        if spec["marginal_gt"]:
            d["marginal_share_gt"] = sum(bool(l["marginal_gt"]) for l in p["lines"]) / len(p["lines"])
        else:
            d["marginal_share_gt"] = None
        il = [l["interlinear_gt"] for l in p["lines"] if l["interlinear_gt"] is not None]
        d["interlinear_share_gt"] = (sum(il) / len(il)) if il and ds in ("tq2025", "makhzan") else None
        d["blla_trained"] = bool(bl and p["blla_path"] and p["blla_path"] in bl["train"])
        d["blla_split"] = next((k for k in ("train", "val", "test") if bl and p["blla_path"] in bl[k]), None) \
            if p["blla_path"] else None
        diff[pid] = d
    (out / "difficulty.json").write_text(json.dumps(diff, indent=1))

    def dist(tag):
        v = sorted(x[tag] for x in diff.values() if x[tag] is not None)
        if not v:
            return None
        q = lambda f: v[min(len(v) - 1, int(f * (len(v) - 1) + 0.5))]  # noqa: E731
        return {"n": len(v), "min": v[0], "p25": q(.25), "median": q(.5), "p75": q(.75), "max": v[-1],
                "buckets": dict(Counter(x["bucket"][tag] for x in diff.values()))}

    summary = {
        "dataset": ds, "raw": str(raw), "out": str(out),
        "pages": {"read": stats["pages_read"], "kept": len(kept), "dropped_no_image": stats["dropped_no_image"],
                  "dropped_no_lines": stats["dropped_no_lines"]},
        "splits": {"test": len(splits["test"]), "fewshot_pool": len(splits["fewshot_pool"]),
                   "val": len(splits["val"]), "rule": spec["split"], "version": SPLIT_RULE_VERSION,
                   "seed_strings": {"random": f"{ds}|split|{SPLIT_RULE_VERSION}",
                                    "val_from_pool": f"{ds}|val|{SPLIT_RULE_VERSION}",
                                    "fewshot": f"{ds}|fewshot|k=<k>|<s>|{SPLIT_RULE_VERSION}"}},
        "lines": {"kept": stats["lines"], "baselines_derived": stats["baselines_derived"],
                  "polygons_derived": stats["polygons_derived"],
                  "dropped_no_geometry": stats["lines_dropped_no_geometry"],
                  "dropped_degenerate_polygon": stats["lines_dropped_degenerate_polygon"]},
        "gt_polygons": "annotated" if spec["polygons"] else "derived_from_baselines",
        "gt_baselines": ("annotated" if stats["baselines_derived"] == 0 else
                         ("derived" if stats["baselines_derived"] == stats["lines"] else "partly_derived")),
        "rules": A.RULES, "thresholds": {k: list(v) for k, v in A.THRESHOLDS.items()},
        "marginal_gt_labels": spec["marginal_gt"], "redistributable_examples": spec["redistributable"],
        "blla_lists": blla_dir if bl else None,
        "blla_trained_test_pages": sum(d["blla_trained"] for d in diff.values()),
        "difficulty_distribution": {t: dist(t) for t in A.TAGS},
    }
    (out / "prep_summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps({k: summary[k] for k in ("dataset", "pages", "splits", "lines", "blla_trained_test_pages")},
                     indent=1))


if __name__ == "__main__":
    main()
