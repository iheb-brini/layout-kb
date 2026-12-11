#!/usr/bin/env python3
"""Turn each dataset into one JSONL file of pages with GT geometry and a GT (partial) reading order.

Standard library only. Run with `python3 -I`.

    python3 -I ro_data.py prepare --dataset ocrd-dta  --raw DIR --out pages.jsonl --stats stats.json [--limit N]
    python3 -I ro_data.py prepare --dataset textbite  --raw DIR ...
    python3 -I ro_data.py prepare --dataset cbad2019  --raw DIR --splits test ...
    python3 -I ro_data.py prepare --dataset arams     --raw DIR --splits test ...

One output line per page:
  {"dataset", "page_id", "image", "width", "height", "script": "latin"|"arabic",
   "quality": "gold"|"silver", "level": "region"|"box"|"line",
   "items": [{"id", "bbox": [x0, y0, x1, y1], "label"}],     # shuffled, see below
   "gt": {"type": "tree"|"edges"|"sequence", ...},             # read by ro_metrics.from_json
   "meta": {...}}

Leak guard: `items` are shuffled with a seed taken from the page id, so no method can read the GT
order from the item order. Methods must also not use item ids (PAGE ids are often numbered in
reading order); ro_rules.py and the model wrappers break ties by the shuffled position only.

Format sources (see README.md):
  PAGE XML: https://github.com/PRImA-Research-Lab/PAGE-XML (ReadingOrder, OrderedGroup,
            UnorderedGroup, RegionRefIndexed, OrderedGroupIndexed, UnorderedGroupIndexed, RegionRef).
  TextBite: extended COCO with top-level `relations` (from_annotation_id -> to_annotation_id),
            https://github.com/DCGM/textbite-dataset README; read in coco/test.json of v1.0.2.
  AraMS-28k: per-book `*_unified.json` line records, schema/line_record.schema.json and
            scripts/htr_builder/builder.py of https://github.com/ArchaText/AraMS-28k-Dataset.
"""
import argparse
import glob
import hashlib
import json
import os
import random
import re
import struct
import sys
import xml.etree.ElementTree as ET
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ro_metrics  # noqa: E402

IMG_EXT = (".jpg", ".jpeg", ".png", ".tif", ".tiff")


# --------------------------------------------------------------------------- generic helpers
def local(tag):
    return tag.rsplit("}", 1)[-1]


def bbox_of_points(pts):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return [min(xs), min(ys), max(xs), max(ys)]


def shuffled(items, page_id):
    seed = int(hashlib.sha1(page_id.encode("utf-8")).hexdigest()[:12], 16)
    items = list(items)
    random.Random(seed).shuffle(items)
    return items


def image_size(path):
    """(width, height) from a PNG or JPEG header, standard library only. None if unknown."""
    with open(path, "rb") as f:
        head = f.read(26)
        if head[:8] == b"\x89PNG\r\n\x1a\n":
            w, h = struct.unpack(">II", head[16:24])
            return int(w), int(h)
        if head[:2] != b"\xff\xd8":
            return None
        f.seek(2)
        while True:
            b = f.read(1)
            while b and b != b"\xff":
                b = f.read(1)
            while b == b"\xff":
                b = f.read(1)
            if not b:
                return None
            marker = b[0]
            if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                continue
            seg_len = struct.unpack(">H", f.read(2))[0]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                f.read(1)
                h, w = struct.unpack(">HH", f.read(4))
                return int(w), int(h)
            f.seek(seg_len - 2, 1)


# --------------------------------------------------------------------------- PAGE XML
def _coords_bbox(el):
    for c in el:
        if local(c.tag) != "Coords":
            continue
        pts = []
        if c.get("points"):
            for tok in c.get("points").split():
                x, y = tok.split(",")
                pts.append((float(x), float(y)))
        else:  # PAGE 2010: <Coords><Point x= y=/></Coords>
            pts = [(float(p.get("x")), float(p.get("y"))) for p in c if local(p.tag) == "Point"]
        return bbox_of_points(pts) if pts else None
    return None


ORDERED = ("OrderedGroup", "OrderedGroupIndexed")
UNORDERED = ("UnorderedGroup", "UnorderedGroupIndexed")
REFS = ("RegionRefIndexed", "RegionRef")


def _ro_node(el):
    """PAGE ReadingOrder group -> ro_metrics tree node (children sorted by @index when present)."""
    kids = [c for c in el if local(c.tag) in ORDERED + UNORDERED + REFS]
    if any(c.get("index") is not None for c in kids):
        kids.sort(key=lambda c: int(c.get("index", "0")))
    out = []
    for c in kids:
        t = local(c.tag)
        out.append(c.get("regionRef") if t in REFS else _ro_node(c))
    return {"ordered": out} if local(el.tag) in ORDERED else {"unordered": out}


def _prune(node, known, seen, stats):
    """Drop unknown/duplicate refs and empty groups. Returns None if nothing is left."""
    if isinstance(node, str):
        if node not in known:
            stats["ro_ref_unknown"] += 1
            return None
        if node in seen:
            stats["ro_ref_duplicate"] += 1
            return None
        seen.add(node)
        return node
    key = "ordered" if "ordered" in node else "unordered"
    kids = [k for k in (_prune(c, known, seen, stats) for c in node[key]) if k is not None]
    if not kids:
        return None
    return {key: kids}


CUSTOM_RO = re.compile(r"readingOrder\s*\{\s*index\s*:\s*(-?\d+)\s*;?\s*\}")


def _custom_ro_tree(page, regions, stats):
    """Transkribus (TRP) export: no PAGE ReadingOrder element, but each top-level region carries
    custom="readingOrder {index:N;}". One ordered group by that index (ties: XML order). cBAD 2019 only."""
    idx = []
    for pos, el in enumerate(c for c in page if local(c.tag).endswith("Region")):
        m = CUSTOM_RO.search(el.get("custom") or "")
        if m and el.get("id") in regions:
            idx.append((int(m.group(1)), pos, el.get("id")))
        else:
            stats["custom_ro_region_without_index"] += 1
    if not idx:
        return None
    if len({i for i, _, _ in idx}) < len(idx):
        stats["custom_ro_pages_with_duplicate_index"] += 1
    stats["ro_source:transkribus-custom-attr"] += 1
    return {"ordered": [r for _, _, r in sorted(idx)]}


def parse_page_xml(path, stats, custom_ro=False):
    root = ET.parse(path).getroot()
    page = next((e for e in root.iter() if local(e.tag) == "Page"), None)
    if page is None:
        raise ValueError("no Page element")
    creator = next((e.text for e in root.iter() if local(e.tag) == "Creator"), None)
    regions = {}
    for el in page.iter():
        t = local(el.tag)
        if t.endswith("Region") and el.get("id"):
            bb = _coords_bbox(el)
            if bb is not None:
                regions[el.get("id")] = (t, bb, el.get("type"))
    ro = next((e for e in page if local(e.tag) == "ReadingOrder"), None)
    tree = None
    if ro is not None:
        grp = next((c for c in ro if local(c.tag) in ORDERED + UNORDERED), None)
        if grp is not None:
            tree = _prune(_ro_node(grp), set(regions), set(), stats)
    if tree is None and custom_ro:
        tree = _custom_ro_tree(page, regions, stats)
    return {
        "image_filename": page.get("imageFilename"),
        "width": int(float(page.get("imageWidth", 0))),
        "height": int(float(page.get("imageHeight", 0))),
        "regions": regions,
        "tree": tree,
        "creator": (creator or "").strip()[:200],
        "doc_order": [i for i in regions],  # XML document order, for the silver diagnostics only
    }


def _find_image(xml_path, image_filename):
    d = os.path.dirname(xml_path)
    cands = []
    if image_filename:
        cands += [os.path.join(d, image_filename), os.path.join(os.path.dirname(d), image_filename),
                  os.path.join(d, os.path.basename(image_filename)),
                  os.path.join(os.path.dirname(d), os.path.basename(image_filename))]
    stem = os.path.splitext(os.path.basename(xml_path))[0]
    for base in (d, os.path.dirname(d)):
        cands += [os.path.join(base, stem + e) for e in IMG_EXT]
    for c in cands:
        if os.path.isfile(c):
            return c
    return None


def page_records(xml_files, dataset, quality, script, raw, stats, custom_ro=False):
    for x in xml_files:
        stats["xml_files"] += 1
        try:
            p = parse_page_xml(x, stats, custom_ro=custom_ro)
        except Exception as e:  # fail loudly per file, keep going
            stats["xml_parse_error"] += 1
            print(f"WARNING: cannot parse {x}: {e!r}", file=sys.stderr)
            continue
        if p["tree"] is None:
            stats["pages_without_reading_order"] += 1
            continue
        leaves = ro_metrics.tree_leaves(p["tree"])
        img = _find_image(x, p["image_filename"])
        if img is None:
            stats["image_missing"] += 1
        stats["pages_with_reading_order"] += 1
        stats["ro_regions"] += len(leaves)
        stats["regions_not_in_ro"] += len(p["regions"]) - len(leaves)
        if not p["width"] and img:
            p["width"], p["height"] = image_size(img) or (0, 0)
        rel = os.path.relpath(x, raw)
        page_id = os.path.splitext(rel)[0].replace(os.sep, "/")
        items = [{"id": r, "bbox": p["regions"][r][1], "label": p["regions"][r][2] or p["regions"][r][0]}
                 for r in leaves]
        doc_in_ro = [r for r in p["doc_order"] if r in set(leaves)]
        stats["creator:" + (p["creator"].split()[0] if p["creator"] else "none")] += 1
        yield {
            "dataset": dataset, "page_id": page_id, "image": img, "width": p["width"], "height": p["height"],
            "script": script, "quality": quality, "level": "region",
            "items": shuffled(items, page_id),
            "gt": {"type": "tree", "tree": p["tree"]},
            "meta": {"xml": rel, "creator": p["creator"],
                     "ro_equals_xml_order": doc_in_ro == leaves,
                     "fully_ordered": ro_metrics._fully_ordered(p["tree"])},
        }


# --------------------------------------------------------------------------- datasets
def prep_ocrd(raw, a, stats):
    files = sorted(glob.glob(os.path.join(raw, "**", "batches", "**", "*.xml"), recursive=True)) or \
        sorted(glob.glob(os.path.join(raw, "batch_*", "*.xml")))
    # region + reading-order PAGE files live in batches/batch_XX/ (dataset description, OCR-D-LAYOUT-GT-DTA.md)
    files = [f for f in files if "batches_lines" not in f]
    return page_records(files, "ocrd-dta", "gold", "latin", raw, stats)


def prep_cbad(raw, a, stats):
    files = []
    for s in a.splits.split(","):
        files += sorted(glob.glob(os.path.join(raw, "**", s, "page", "*.xml"), recursive=True))
    # cBAD 2019 PAGE files are TRP exports without a ReadingOrder element; their only order is the
    # Transkribus custom="readingOrder {index:N;}" attribute on each region (checked 2026-12-11).
    return page_records(files, "cbad2019", "silver", "latin", raw, stats, custom_ro=True)


def prep_textbite(raw, a, stats):
    path = os.path.join(raw, "coco", "test.json")
    d = json.load(open(path, encoding="utf-8"))
    cats = {c["id"]: c["name"] for c in d["categories"]}
    anns, rels = {}, {}
    for x in d["annotations"]:
        anns.setdefault(x["image_id"], []).append(x)
    for r in d["relations"]:
        rels.setdefault(r["image_id"], []).append((str(r["from_annotation_id"]), str(r["to_annotation_id"])))
    for im in sorted(d["images"], key=lambda i: i["file_name"]):
        stats["images"] += 1
        page_id = os.path.splitext(im["file_name"])[0]
        items = []
        for x in anns.get(im["id"], []):
            bx, by, bw, bh = x["bbox"]
            items.append({"id": str(x["id"]), "bbox": [bx, by, bx + bw, by + bh], "label": cats[x["category_id"]]})
        ids = [i["id"] for i in items]
        edges = [e for e in rels.get(im["id"], []) if e[0] in ids and e[1] in ids]
        stats["relations"] += len(edges)
        try:
            ro_metrics.from_edges(ids, edges)
        except ValueError as e:
            stats["pages_gt_cycle_skipped"] += 1
            print(f"WARNING: TextBite {page_id}: {e}", file=sys.stderr)
            continue
        img = os.path.join(raw, "images", im["file_name"])
        if not os.path.isfile(img):
            stats["image_missing"] += 1
        yield {
            "dataset": "textbite", "page_id": page_id, "image": img, "width": im["width"], "height": im["height"],
            "script": "latin", "quality": "gold", "level": "box",
            "items": shuffled(items, page_id),
            "gt": {"type": "edges", "items": ids, "edges": [list(e) for e in edges]},
            "meta": {"handwritten": im.get("handwritten")},
        }


def _bbox_from_record(geom):
    bb = geom.get("bounding_box")
    if isinstance(bb, dict) and all(k in bb for k in "xywh"):
        return [bb["x"], bb["y"], bb["x"] + bb["w"], bb["y"] + bb["h"]]
    if isinstance(bb, (list, tuple)) and len(bb) == 4:  # UNVERIFIED layout; schema says {x, y, w, h}
        return list(map(float, bb))
    poly = geom.get("boundary_polygon")
    if poly:
        return bbox_of_points([(float(p[0]), float(p[1])) for p in poly])
    return None


def _resolve_image(page_image, images_root):
    # same candidate list as AraMS-28k scripts/htr_builder/image_utils.py resolve_image_path
    cands = [os.path.join(images_root, page_image),
             os.path.join(images_root, page_image.replace("images/", "", 1).lstrip("/")),
             os.path.join(images_root, os.path.basename(page_image)), page_image]
    parts = page_image.split("/")
    cands += [os.path.join(images_root, *parts[i:]) for i in range(1, len(parts))]
    return next((c for c in cands if os.path.isfile(c)), None)


def prep_arams(raw, a, stats):
    files = sorted(glob.glob(os.path.join(raw, "**", "*_unified.json"), recursive=True))
    if not files:
        raise SystemExit(f"no *_unified.json under {raw}")
    images_root = next((d for d in glob.glob(os.path.join(raw, "**", "images"), recursive=True)
                        if os.path.isdir(d)), raw)
    want = set(a.splits.split(","))
    pages = {}
    for f in files:
        for r in json.load(open(f, encoding="utf-8")):
            stats["line_records"] += 1
            if r.get("review", {}).get("deleted", False):
                stats["lines_deleted_skipped"] += 1
                continue
            if "all" not in want and r.get("split") not in want:
                continue
            pages.setdefault(r["page_id"], []).append(r)
    for page_id in sorted(pages):
        recs = pages[page_id]
        stats["pages"] += 1
        items, mains, margins = [], [], []
        for r in recs:
            bb = _bbox_from_record(r.get("geometry", {}))
            if bb is None:
                stats["lines_without_geometry"] += 1
                continue
            items.append({"id": r["line_uid"], "bbox": bb, "label": r.get("line_type", "main")})
            (margins if r.get("line_type") == "margin" else mains).append(r)
        if not items:
            continue
        mains.sort(key=lambda r: r["line_idx"])
        main_ids = [r["line_uid"] for r in mains]
        edges = [(main_ids[i], main_ids[i + 1]) for i in range(len(main_ids) - 1)]
        by_idx = {r["line_idx"]: k for k, r in enumerate(mains)}
        for m in margins:
            anc = m.get("margin_anchor") or {}
            k = anc.get("line")
            if k is None:
                stats["margin_lines_unanchored"] += 1
                continue
            # UNVERIFIED: whether `line` is the main line's line_idx (A) or its rank among main lines (B).
            # The anchor's `before` text (text of the main line before the insertion point) decides.
            cand_a = by_idx.get(k)
            cand_b = k if isinstance(k, int) and 0 <= k < len(mains) else None
            before = (anc.get("before") or "").strip()
            txt = lambda j: (mains[j].get("text", {}).get("gt_raw") or "").strip()  # noqa: E731
            if cand_a is not None and before and txt(cand_a) == before:
                j = cand_a; stats["anchor_resolved_line_idx_text_match"] += 1
            elif cand_b is not None and before and txt(cand_b) == before:
                j = cand_b; stats["anchor_resolved_rank_text_match"] += 1
            elif cand_a is not None:
                j = cand_a; stats["anchor_resolved_line_idx_no_text_check"] += 1
            else:
                stats["anchor_unresolved"] += 1
                continue
            edges.append((main_ids[j], m["line_uid"]))
            if j + 1 < len(main_ids):
                edges.append((m["line_uid"], main_ids[j + 1]))
            stats["margin_lines_anchored"] += 1
        ids = [i["id"] for i in items]
        img = _resolve_image(recs[0].get("page_image", ""), images_root)
        w = h = 0
        if img:
            w, h = image_size(img) or (0, 0)
        else:
            stats["image_missing"] += 1
        yield {
            "dataset": "arams", "page_id": page_id, "image": img, "width": w, "height": h,
            "script": "arabic", "quality": "gold", "level": "line",
            "items": shuffled(items, page_id),
            "gt": {"type": "edges", "items": ids, "edges": [list(e) for e in edges], "chains": [main_ids]},
            "meta": {"book": recs[0].get("book_id"), "split": recs[0].get("split"),
                     "page_reviewed": any(r.get("review", {}).get("page_reviewed") for r in recs)},
        }


PREP = {"ocrd-dta": prep_ocrd, "cbad2019": prep_cbad, "textbite": prep_textbite, "arams": prep_arams}


def cmd_prepare(a):
    stats = Counter()
    n = 0
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as fo:
        for rec in PREP[a.dataset](os.path.abspath(a.raw), a, stats):
            gt = ro_metrics.from_json(rec["gt"])  # validates the GT (cycles, unknown ids)
            stats["gt_pairs"] += len(gt.pairs)
            stats["gt_items"] += len(gt.items)
            if not gt.pairs:
                stats["pages_without_pairs"] += 1
            if rec.get("meta", {}).get("ro_equals_xml_order"):
                stats["pages_ro_equals_xml_order"] += 1
            if not rec["width"] or not rec["height"]:
                stats["pages_without_size"] += 1
            fo.write(json.dumps(rec, ensure_ascii=False) + "\n")
            n += 1
            if a.limit and n >= a.limit:
                break
    stats["pages_written"] = n
    json.dump(dict(sorted(stats.items())), open(a.stats, "w"), indent=2)
    print(json.dumps(dict(sorted(stats.items())), indent=1))
    if n == 0:
        sys.exit(f"ERROR: no page with a reading order found for {a.dataset} under {a.raw}")


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("prepare")
    q.add_argument("--dataset", required=True, choices=sorted(PREP))
    q.add_argument("--raw", required=True)
    q.add_argument("--out", required=True)
    q.add_argument("--stats", required=True)
    q.add_argument("--limit", type=int, default=0, help="0 = all pages (sorted by file / page id)")
    q.add_argument("--splits", default="test", help="cbad2019: train,eval,test; arams: train,val,test or all")
    a = p.parse_args()
    cmd_prepare(a)


if __name__ == "__main__":
    main()
