#!/usr/bin/env python3
"""OmniDocBench v1.5 -> E-B4-03 page records (GT blocks + GT reading order). Standard library only.

    python3 -I odb_prepare.py --gt OmniDocBench.json --out-dir DIR --stats data_stats.json [--limit N]

Writes, in the E-B4-03 `ro_data.py` format (read by E-B4-03 ro_rules.py and score.py):
  DIR/pages_content.jsonl   view `content`  (primary): every content block that has a reading order
  DIR/pages_text.jsonl      view `text`     : only the blocks the official toolkit puts in its
                                              reading-order score, plus `official.units` (see below)

Block selection (fixed before any score was computed; README "Protocol"):
  - a block takes part if `order` is an int, `ignore` is false and its category is not page
    furniture or a mask: FURNITURE = abandon, header, footer, page_number, page_footnote,
    text_mask, table_mask, need_mask;
  - view `text` keeps only TOOLKIT_TEXT = text_block, title, code_txt, code_txt_caption, reference
    (toolkit v1_5 @59b103c4, dataset/end2end_dataset.py: the `gt_mix` text categories minus the
    `filtered_out_ignore` list; equation_isolated goes to the formula score, not the order score);
  - `merge_list` children are not separate blocks (the parent is the unit, as in the toolkit);
  - ties (equal `order`) would become an unordered group of the GT tree (no relation between them);
    blocks without an order are not scored and not given to the rules.

`official.units` (view `text` only) mirrors the toolkit's truncated-text merge
(End2EndDataset.get_page_elements): blocks linked by `extra.relation` of type `truncated` are merged
into one unit (transitively); the unit's GT key is the `order` of its first member by order, and
the unit's category is that member's category.

Leak guard: items are shuffled with the E-B4-03 seed (SHA-1 of the page id); ids are anno_ids and are
never used by the rules.
"""
import argparse
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
B403 = os.path.join(os.path.dirname(HERE), "E-B4-03")
sys.path.insert(0, B403)
from ro_data import shuffled  # noqa: E402  (E-B4-03: same leak-guard shuffle)

FURNITURE = ("abandon", "header", "footer", "page_number", "page_footnote",
             "text_mask", "table_mask", "need_mask")
TOOLKIT_TEXT = ("text_block", "title", "code_txt", "code_txt_caption", "reference")
META_KEYS = ("data_source", "layout", "language")


def poly_bbox(poly):
    xs, ys = poly[0::2], poly[1::2]
    return [min(xs), min(ys), max(xs), max(ys)]


def gt_from_orders(id_order):
    """[(id, order)] -> ro_metrics gt json. A total order unless two blocks share an order value."""
    groups = {}
    for i, o in id_order:
        groups.setdefault(o, []).append(i)
    keys = sorted(groups)
    if all(len(groups[k]) == 1 for k in keys):
        return {"type": "sequence", "sequence": [groups[k][0] for k in keys]}, 0
    tree = {"ordered": [groups[k][0] if len(groups[k]) == 1 else {"unordered": groups[k]} for k in keys]}
    return {"type": "tree", "tree": tree}, sum(len(groups[k]) - 1 for k in keys)


def truncated_units(page, blocks_by_id):
    """Toolkit merge of truncated blocks: list of member-id lists (single blocks are their own unit)."""
    groups = []  # same transitive grouping as get_page_elements(), with a proper union
    parent = {}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for r in page.get("extra", {}).get("relation", []):
        if r.get("relation_type") != "truncated":
            continue
        a, b = str(r["source_anno_id"]), str(r["target_anno_id"])
        for x in (a, b):
            parent.setdefault(x, x)
        parent[find(a)] = find(b)
    comp = {}
    for x in parent:
        comp.setdefault(find(x), []).append(x)
    in_rel = set(parent)
    for i in blocks_by_id:
        if i not in in_rel:
            groups.append([i])
    groups += [sorted(m) for m in comp.values()]
    return groups


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--gt", required=True)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--stats", required=True)
    p.add_argument("--limit", type=int, default=0)
    a = p.parse_args()
    data = json.load(open(a.gt, encoding="utf-8"))
    data.sort(key=lambda s: os.path.basename(s["page_info"]["image_path"]))
    if a.limit:
        data = data[:a.limit]
    os.makedirs(a.out_dir, exist_ok=True)
    st = Counter()
    cat_in, cat_out = Counter(), Counter()
    seen = set()
    fo = {v: open(os.path.join(a.out_dir, f"pages_{v}.jsonl"), "w", encoding="utf-8") for v in ("content", "text")}
    for page in data:
        pi = page["page_info"]
        pid = os.path.basename(pi["image_path"])
        if pid in seen:
            raise SystemExit(f"duplicate page id {pid}")
        seen.add(pid)
        st["pages"] += 1
        meta = {k: pi.get("page_attribute", {}).get(k) for k in META_KEYS}
        all_blocks = {}
        n_kept = 0
        for b in page["layout_dets"]:
            st["blocks_total"] += 1
            o, cat = b.get("order"), b["category_type"]
            if b.get("ignore"):
                st["blocks_dropped_ignore"] += 1
                cat_out[cat] += 1
                continue
            if cat in FURNITURE:
                st["blocks_dropped_furniture_or_mask"] += 1
                if o is not None:
                    st["blocks_dropped_furniture_with_order"] += 1
                cat_out[cat] += 1
                continue
            if not isinstance(o, int) or isinstance(o, bool):
                st["blocks_dropped_no_order"] += 1
                cat_out[cat] += 1
                continue
            cat_in[cat] += 1
            n_kept += 1
            all_blocks[str(b["anno_id"])] = {"id": str(b["anno_id"]), "bbox": poly_bbox(b["poly"]),
                                             "label": cat, "order": o}
        if len(all_blocks) != n_kept:
            raise SystemExit(f"duplicate anno_id on {pid}")
        for view in ("content", "text"):
            blocks = {i: b for i, b in all_blocks.items() if view == "content" or b["label"] in TOOLKIT_TEXT}
            if not blocks:
                st[f"{view}_pages_no_blocks"] += 1
            gt, ties = gt_from_orders([(i, b["order"]) for i, b in blocks.items()])
            st[f"{view}_tied_blocks"] += ties
            st[f"{view}_blocks"] += len(blocks)
            st[f"{view}_pages_ge2_blocks"] += len(blocks) >= 2
            rec = {"dataset": "omnidocbench-v1.5", "page_id": pid, "image": pi["image_path"],
                   "width": pi.get("width"), "height": pi.get("height"), "script": "latin",
                   "quality": "gold", "level": "block",
                   "items": shuffled([{"id": b["id"], "bbox": b["bbox"], "label": b["label"]}
                                      for b in sorted(blocks.values(), key=lambda b: b["id"])], pid),
                   "gt": gt, "meta": meta}
            if view == "text":
                units = []
                for members in truncated_units(page, blocks):
                    present = [m for m in members if m in blocks]
                    if len(present) != len(members):
                        st["official_units_with_member_outside_text_view"] += 1
                    if not present:
                        continue
                    first = min(present, key=lambda m: blocks[m]["order"])
                    key = blocks[first]["order"]
                    if not key:  # toolkit: `if item.get('order')` -> order 0/None falls out of the order score
                        st["official_units_dropped_falsy_order"] += 1
                        continue
                    units.append({"key": key, "members": present})
                    st["official_units"] += 1
                    st["official_units_merged"] += len(present) > 1
                rec["official"] = {"units": sorted(units, key=lambda u: u["key"])}
                st["official_pages_with_units"] += bool(units)
            fo[view].write(json.dumps(rec, ensure_ascii=False) + "\n")
    for f in fo.values():
        f.close()
    out = dict(sorted(st.items()))
    out["categories_kept"] = dict(cat_in.most_common())
    out["categories_dropped"] = dict(cat_out.most_common())
    json.dump(out, open(a.stats, "w"), indent=2)
    print(json.dumps(out), file=sys.stderr)


if __name__ == "__main__":
    main()
