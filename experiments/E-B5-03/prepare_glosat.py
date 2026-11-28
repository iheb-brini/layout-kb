#!/usr/bin/env python3
"""GloSAT (Zenodo 5363457, datasets.zip) -> everything E-B5-03 needs. Needs Pillow only.

Input  --raw   folder that holds the extracted datasets/Train, datasets/Test (setup.sh)
Output --out   $DATA_ROOT/glosat/prepared/
  splits.json                 official Train/Test lists + a seeded val carve-out of Train
  coco/{train,val,test}.json  table boxes (ICDAR table Coords, Coarse folder), one category "table"
  gt_tables/{fine,coarse}_{train,val,test}.json
                              one entry per table: page, table box, cells with row/column
                              numbers re-derived from the cell geometry (see GRID below)
  tatr_det/                   TATR detection layout: images/ (symlinks), {train,val,test}/*.xml,
                              {train,val,test}_filelist.txt  (src/main.py get_data)
  tatr_str/                   TATR structure layout built from the Fine cells: images/ (table crops),
                              {train,val,test}/*.xml, *_filelist.txt, words/<id>_words.json ([])
  stats.json                  counts and data-quality numbers

Page ids are "<split>-<stem>" because Test/JPEGImages/257.jpg and Train/JPEGImages/257.jpg are two
different images with the same file name (sizes 512,935 B and 626,259 B in the zip index).

GRID. The ICDAR files of GloSAT give start-row/end-row/start-col/end-col per cell (end exclusive), but in
the Fine files the header cells and the body cells are numbered independently (e.g. Test/Fine/ICDAR/0.xml,
third table: header columns 11..14, body columns 0..3, overlapping row numbers). So the row/column grid is
rebuilt from the cell boxes: all cell top/bottom edges are clustered (gap <= --edge-tol px) into row
boundaries, left/right edges into column boundaries, and each cell spans the boundaries between its edges.
This is this pack's own procedure (not GloSAT's, not TATR's); its effects are counted in stats.json.

TATR structure classes derived per table (class names from table-transformer src/main.py get_class_map):
  table                  grid extent
  table row / column     one per grid row / column, full table width / height
  table column header    the top block of rows whose every grid slot is a header="true" cell
  table spanning cell    every cell that spans more than one grid row or column (grid-aligned box)
  table projected row header   not derivable: GloSAT has no such label
"""
import argparse
import json
import os
import random
import statistics
import sys
import xml.etree.ElementTree as ET

from PIL import Image

Image.MAX_IMAGE_PIXELS = None


# ----------------------------------------------------------------------------- reading GloSAT
def read_list(path):
    with open(path) as f:
        return [l.strip() for l in f if l.strip()]


def pts_to_box(el):
    c = el.find("Coords")
    pts = c.attrib.get("points") or c.attrib.get("point")
    xy = [tuple(float(v) for v in p.split(",")) for p in pts.split()]
    xs, ys = [p[0] for p in xy], [p[1] for p in xy]
    return [min(xs), min(ys), max(xs), max(ys)]


def read_icdar(path):
    """cTDaR-19 style XML as written by GloSAT (dla/src/xml_utils.py): document/table/cell, Coords points."""
    root = ET.parse(path).getroot()
    tables = []
    for t in root.iter("table"):
        cells = []
        for c in t.iter("cell"):
            a = c.attrib
            cells.append({
                "bbox": pts_to_box(c),
                "icdar_rows": [int(a["start-row"]), int(a["end-row"])],
                "icdar_cols": [int(a["start-col"]), int(a["end-col"])],
                "header": a.get("header", "").lower() == "true",
            })
        tables.append({"bbox": pts_to_box(t), "type": t.attrib.get("type", ""), "cells": cells})
    return {"doc_type": root.attrib.get("type", ""), "tables": tables}


# ----------------------------------------------------------------------------- grid
def cluster(values, tol):
    vals = sorted(values)
    groups = [[vals[0]]]
    for v in vals[1:]:
        if v - groups[-1][-1] <= tol:
            groups[-1].append(v)
        else:
            groups.append([v])
    return [statistics.median(g) for g in groups]


def nearest(bounds, v):
    return min(range(len(bounds)), key=lambda i: abs(bounds[i] - v))


def build_grid(table, tol, st):
    """Returns (rows_b, cols_b, cells) or None. cells get row_nums/column_nums from geometry."""
    raw = []
    seen = set()
    for c in table["cells"]:
        b = c["bbox"]
        if b[2] - b[0] <= 0 or b[3] - b[1] <= 0:
            st["cells_degenerate"] += 1
            continue
        key = tuple(round(v) for v in b)
        if key in seen:
            st["cells_duplicate_box"] += 1
            continue
        seen.add(key)
        raw.append(c)
    if not raw:
        return None
    rows_b = cluster([c["bbox"][1] for c in raw] + [c["bbox"][3] for c in raw], tol)
    cols_b = cluster([c["bbox"][0] for c in raw] + [c["bbox"][2] for c in raw], tol)
    if len(rows_b) < 2 or len(cols_b) < 2:
        return None
    cells = []
    for c in raw:
        r0, r1 = nearest(rows_b, c["bbox"][1]), nearest(rows_b, c["bbox"][3])
        c0, c1 = nearest(cols_b, c["bbox"][0]), nearest(cols_b, c["bbox"][2])
        if r1 <= r0 or c1 <= c0:
            st["cells_collapsed_by_tol"] += 1
            continue
        cells.append({
            "bbox": c["bbox"], "header": c["header"],
            "row_nums": list(range(r0, r1)), "column_nums": list(range(c0, c1)),
            "icdar_rows": c["icdar_rows"], "icdar_cols": c["icdar_cols"],
        })
    if not cells:
        return None
    # GloSAT index consistency (informative only)
    by_icdar = {}
    for c in cells:
        k = (c["icdar_rows"][0], c["icdar_cols"][0])
        by_icdar.setdefault(k, set()).add((c["row_nums"][0], c["column_nums"][0]))
    if any(len(v) > 1 for v in by_icdar.values()):
        st["tables_icdar_index_ambiguous"] += 1
    # occupancy
    nr, nc = len(rows_b) - 1, len(cols_b) - 1
    occ = [[0] * nc for _ in range(nr)]
    for c in cells:
        for r in c["row_nums"]:
            for k in c["column_nums"]:
                occ[r][k] += 1
    holes = sum(1 for r in range(nr) for k in range(nc) if occ[r][k] == 0)
    over = sum(1 for r in range(nr) for k in range(nc) if occ[r][k] > 1)
    st["grid_slots"] += nr * nc
    st["grid_holes"] += holes
    st["grid_overlaps"] += over
    if holes:
        st["tables_with_holes"] += 1
    if over:
        st["tables_with_overlaps"] += 1
    # fill holes with 1x1 placeholder cells (grid-aligned box), flagged
    for r in range(nr):
        for k in range(nc):
            if occ[r][k] == 0:
                cells.append({"bbox": [cols_b[k], rows_b[r], cols_b[k + 1], rows_b[r + 1]], "header": False,
                              "row_nums": [r], "column_nums": [k], "placeholder": True})
    return rows_b, cols_b, cells


def structure_objects(rows_b, cols_b, cells):
    x0, x1, y0, y1 = cols_b[0], cols_b[-1], rows_b[0], rows_b[-1]
    objs = [("table", [x0, y0, x1, y1])]
    for i in range(len(rows_b) - 1):
        objs.append(("table row", [x0, rows_b[i], x1, rows_b[i + 1]]))
    for k in range(len(cols_b) - 1):
        objs.append(("table column", [cols_b[k], y0, cols_b[k + 1], y1]))
    nr, nc = len(rows_b) - 1, len(cols_b) - 1
    hdr = [[False] * nc for _ in range(nr)]
    for c in cells:
        if c.get("header"):
            for r in c["row_nums"]:
                for k in c["column_nums"]:
                    hdr[r][k] = True
    n_hdr = 0
    while n_hdr < nr and all(hdr[n_hdr]):
        n_hdr += 1
    if n_hdr:
        objs.append(("table column header", [x0, y0, x1, rows_b[n_hdr]]))
    n_span = 0
    for c in cells:
        if len(c["row_nums"]) > 1 or len(c["column_nums"]) > 1:
            r0, r1 = c["row_nums"][0], c["row_nums"][-1] + 1
            k0, k1 = c["column_nums"][0], c["column_nums"][-1] + 1
            objs.append(("table spanning cell", [cols_b[k0], rows_b[r0], cols_b[k1], rows_b[r1]]))
            n_span += 1
    return objs, n_hdr, n_span


# ----------------------------------------------------------------------------- writing
def write_voc(path, filename, w, h, objects):
    root = ET.Element("annotation")
    ET.SubElement(root, "filename").text = filename
    size = ET.SubElement(root, "size")
    ET.SubElement(size, "width").text = str(w)
    ET.SubElement(size, "height").text = str(h)
    ET.SubElement(size, "depth").text = "3"
    for name, b in objects:
        o = ET.SubElement(root, "object")
        ET.SubElement(o, "name").text = name
        bb = ET.SubElement(o, "bndbox")
        for k, v in zip(("xmin", "ymin", "xmax", "ymax"), b):
            ET.SubElement(bb, k).text = f"{v:.2f}"
    ET.ElementTree(root).write(path)


def shift(b, dx, dy):
    return [b[0] - dx, b[1] - dy, b[2] - dx, b[3] - dy]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True, help="folder containing datasets/Train and datasets/Test")
    ap.add_argument("--out", required=True)
    ap.add_argument("--val-frac", type=float, default=0.1)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--edge-tol", type=float, default=15.0, help="px; cell edges closer than this are one boundary")
    ap.add_argument("--train-pad", type=int, default=40, help="crop margin for TATR structure train/val crops")
    ap.add_argument("--test-pad", type=int, default=10, help="crop margin for TATR structure test crops")
    a = ap.parse_args()

    ds = os.path.join(a.raw, "datasets")
    for d in ("Train/JPEGImages", "Test/JPEGImages", "Train/Coarse/ICDAR", "Test/Coarse/ICDAR",
              "Train/Fine/ICDAR", "Test/Fine/ICDAR"):
        if not os.path.isdir(os.path.join(ds, d)):
            sys.exit(f"missing {os.path.join(ds, d)}")

    # ---- splits: official Train/Test (datasets/README.md: "Train/Test split used for HIP 2021 paper")
    def stems(split):
        listed = read_list(os.path.join(ds, split, "ImageSets", f"{split.lower()}set.txt"))
        on_disk = sorted(f[:-4] for f in os.listdir(os.path.join(ds, split, "JPEGImages")) if f.endswith(".jpg"))
        if sorted(listed, key=str) != sorted(on_disk, key=str):
            print(f"WARNING: {split}/ImageSets list ({len(listed)}) differs from JPEGImages ({len(on_disk)}); using JPEGImages")
        return on_disk

    train_all, test = stems("Train"), stems("Test")
    rng = random.Random(a.seed)
    val = sorted(rng.sample(sorted(train_all), max(1, round(a.val_frac * len(train_all)))))
    train = [s for s in train_all if s not in set(val)]
    split_of = {}
    for s in train:
        split_of[f"train-{s}"] = ("Train", s, "train")
    for s in val:
        split_of[f"train-{s}"] = ("Train", s, "val")
    for s in test:
        split_of[f"test-{s}"] = ("Test", s, "test")

    os.makedirs(a.out, exist_ok=True)
    splits = {"source": "Zenodo 5363457 datasets.zip, folders datasets/Train and datasets/Test",
              "val_rule": f"random.Random({a.seed}).sample(sorted Train stems, round({a.val_frac} * n))",
              "train": [f"train-{s}" for s in train], "val": [f"train-{s}" for s in val],
              "test": [f"test-{s}" for s in test]}
    json.dump(splits, open(os.path.join(a.out, "splits.json"), "w"), indent=1)

    def new_stats():
        return {k: 0 for k in ("cells_degenerate", "cells_duplicate_box", "cells_collapsed_by_tol",
                               "tables_icdar_index_ambiguous", "grid_slots", "grid_holes", "grid_overlaps",
                               "tables_with_holes", "tables_with_overlaps", "tables_skipped_no_grid",
                               "tables_grid_covers_lt_90pct_of_table_box",
                               "tables_with_more_than_125_structure_objects")}
    grid_stats = {}
    counts = {}
    sizes = {}

    def page_size(pid):
        if pid not in sizes:
            sp, s, _ = split_of[pid]
            with Image.open(os.path.join(ds, sp, "JPEGImages", s + ".jpg")) as im:
                sizes[pid] = im.size
        return sizes[pid]

    # ---- detection: COCO + TATR VOC (tables from the Coarse ICDAR files; same table boxes in Fine)
    det = os.path.join(a.out, "tatr_det")
    for d in ("images", "train", "val", "test"):
        os.makedirs(os.path.join(det, d), exist_ok=True)
    os.makedirs(os.path.join(a.out, "coco"), exist_ok=True)
    for split in ("train", "val", "test"):
        coco = {"images": [], "annotations": [], "categories": [{"id": 1, "name": "table"}]}
        filelist = []
        for img_id, pid in enumerate(splits[split], start=1):
            sp, s, _ = split_of[pid]
            src_img = os.path.join(ds, sp, "JPEGImages", s + ".jpg")
            w, h = page_size(pid)
            coco["images"].append({"id": img_id, "file_name": f"{sp}/JPEGImages/{s}.jpg", "width": w,
                                   "height": h, "page_id": pid})
            xml = os.path.join(ds, sp, "Coarse", "ICDAR", s + ".xml")
            tables = read_icdar(xml)["tables"] if os.path.exists(xml) else []
            objs = []
            for t in tables:
                b = t["bbox"]
                coco["annotations"].append({"id": len(coco["annotations"]) + 1, "image_id": img_id, "category_id": 1,
                                            "bbox": [b[0], b[1], b[2] - b[0], b[3] - b[1]],
                                            "area": (b[2] - b[0]) * (b[3] - b[1]), "iscrowd": 0})
                objs.append(("table", b))
            link = os.path.join(det, "images", pid + ".jpg")
            if not os.path.lexists(link):
                os.symlink(os.path.abspath(src_img), link)
            write_voc(os.path.join(det, split, pid + ".xml"), pid + ".jpg", w, h, objs)
            filelist.append(f"{split}/{pid}.xml")
        json.dump(coco, open(os.path.join(a.out, "coco", f"{split}.json"), "w"))
        with open(os.path.join(det, f"{split}_filelist.txt"), "w") as f:
            f.write("\n".join(filelist) + "\n")
        counts[f"det_{split}"] = {"pages": len(coco["images"]), "tables": len(coco["annotations"])}

    # ---- structure GT (both styles) + TATR structure crops (Fine)
    os.makedirs(os.path.join(a.out, "gt_tables"), exist_ok=True)
    stru = os.path.join(a.out, "tatr_str")
    for d in ("images", "train", "val", "test", "words"):
        os.makedirs(os.path.join(stru, d), exist_ok=True)
    for style in ("fine", "coarse"):
        sub = "Fine" if style == "fine" else "Coarse"
        for split in ("train", "val", "test"):
            st = grid_stats[f"{style}_{split}"] = new_stats()
            entries, filelist, n_pages = [], [], 0
            n_hdr_tables = n_span_tables = 0
            for pid in splits[split]:
                sp, s, _ = split_of[pid]
                xml = os.path.join(ds, sp, sub, "ICDAR", s + ".xml")
                if not os.path.exists(xml):
                    counts.setdefault(f"{style}_{split}_pages_without_annotation", []).append(pid)
                    continue
                n_pages += 1
                for ti, t in enumerate(read_icdar(xml)["tables"]):
                    g = build_grid(t, a.edge_tol, st)
                    if g is None:
                        st["tables_skipped_no_grid"] += 1
                        continue
                    rows_b, cols_b, cells = g
                    objs, n_hdr, n_span = structure_objects(rows_b, cols_b, cells)
                    if len(objs) > 125:  # structure_config.json num_queries
                        st["tables_with_more_than_125_structure_objects"] += 1
                    n_hdr_tables += n_hdr > 0
                    n_span_tables += n_span > 0
                    tid = f"{pid}_table_{ti}"
                    gb, tb0 = objs[0][1], t["bbox"]
                    t_area = max(1e-9, (tb0[2] - tb0[0]) * (tb0[3] - tb0[1]))
                    ix = max(0, min(gb[2], tb0[2]) - max(gb[0], tb0[0])) * max(0, min(gb[3], tb0[3]) - max(gb[1], tb0[1]))
                    coverage = round(ix / t_area, 4)
                    if coverage < 0.9:
                        st["tables_grid_covers_lt_90pct_of_table_box"] += 1
                    entries.append({"table_id": tid, "page_id": pid, "image": f"{sp}/JPEGImages/{s}.jpg",
                                    "table_bbox": t["bbox"], "grid_bbox": objs[0][1], "grid_coverage": coverage, "table_type": t["type"],
                                    "n_rows": len(rows_b) - 1, "n_cols": len(cols_b) - 1,
                                    "n_header_rows": n_hdr, "num_spanning_cells": n_span, "cells": cells})
                    if style != "fine":
                        continue
                    pad = a.test_pad if split == "test" else a.train_pad
                    W, H = page_size(pid)
                    tb = t["bbox"]
                    crop = [max(0, int(tb[0] - pad)), max(0, int(tb[1] - pad)),
                            min(W, int(tb[2] + pad + 1)), min(H, int(tb[3] + pad + 1))]
                    out_img = os.path.join(stru, "images", tid + ".jpg")
                    if not os.path.exists(out_img):
                        with Image.open(os.path.join(ds, sp, "JPEGImages", s + ".jpg")) as im:
                            im.convert("RGB").crop(crop).save(out_img, quality=95)
                    cw, chh = crop[2] - crop[0], crop[3] - crop[1]
                    write_voc(os.path.join(stru, split, tid + ".xml"), tid + ".jpg", cw, chh,
                              [(n, shift(b, crop[0], crop[1])) for n, b in objs])
                    filelist.append(f"{split}/{tid}.xml")
                    if split == "test":
                        with open(os.path.join(stru, "words", tid + "_words.json"), "w") as f:
                            f.write("[]")
            json.dump(entries, open(os.path.join(a.out, "gt_tables", f"{style}_{split}.json"), "w"))
            if style == "fine":
                with open(os.path.join(stru, f"{split}_filelist.txt"), "w") as f:
                    f.write("\n".join(filelist) + "\n")
            counts[f"{style}_{split}"] = {"pages": n_pages, "tables": len(entries),
                                          "tables_with_column_header": n_hdr_tables,
                                          "tables_with_spanning_cells": n_span_tables,
                                          "cells": sum(len(e["cells"]) for e in entries)}

    # sanity check of the grid rebuild: Coarse cells merge rows, not columns, so a table should get the
    # same number of columns from its Fine and its Coarse cells
    for split in ("train", "val", "test"):
        f = {(e["page_id"], tuple(e["table_bbox"])): e["n_cols"] for e in json.load(open(os.path.join(a.out, "gt_tables", f"fine_{split}.json")))}
        c = {(e["page_id"], tuple(e["table_bbox"])): e["n_cols"] for e in json.load(open(os.path.join(a.out, "gt_tables", f"coarse_{split}.json")))}
        both = [k for k in f if k in c]
        counts[f"fine_vs_coarse_same_n_cols_{split}"] = f"{sum(f[k] == c[k] for k in both)}/{len(both)}"
    stats = {"counts": counts, "grid": grid_stats, "edge_tol_px": a.edge_tol, "train_pad": a.train_pad,
             "test_pad": a.test_pad, "seed": a.seed}
    json.dump(stats, open(os.path.join(a.out, "stats.json"), "w"), indent=1)
    print(json.dumps(stats, indent=1))


if __name__ == "__main__":
    main()
