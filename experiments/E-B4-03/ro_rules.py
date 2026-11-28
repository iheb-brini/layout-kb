#!/usr/bin/env python3
"""Rule-based reading-order baselines on GT boxes (our own implementations, standard library only).

Methods (each also as a right-to-left variant, "-rtl", which mirrors x before ordering):
  naive    sort by (top y, left x)                          -- "top-to-bottom, left-to-right"
  xycut    recursive XY-cut on the boxes: split at every horizontal gap of the y-projection
           (bands, top to bottom); if there is none, at every vertical gap of the x-projection
           (columns, left to right); if neither exists, fall back to `naive`.
  columns  column-aware: boxes no wider than SPAN_FACTOR x the median width are grouped into columns
           (connected components of x-interval overlap >= COL_OVERLAP of the narrower box); wider
           boxes that overlap two or more columns are "spanning" (headlines, column-wide titles) and
           cut the page into horizontal bands. Output: for each band top to bottom, its columns left
           to right, each column top to bottom; then the spanning box that closes the band. Wide
           boxes overlapping at most one column join that column.

Leak guard: only `bbox` is used. Ties are broken by the item's position in the (shuffled) input
list, never by its id.

    python3 -I ro_rules.py --pages pages.jsonl --out preds.jsonl [--methods naive,xycut,columns]
"""
import argparse
import bisect
import json
import statistics
import sys

SPAN_FACTOR = 1.6
COL_OVERLAP = 0.3


def _boxes(items):
    return [(i, float(it["bbox"][0]), float(it["bbox"][1]), float(it["bbox"][2]), float(it["bbox"][3]))
            for i, it in enumerate(items)]


def mirror(boxes):
    """x -> -x (keeps widths and the vertical geometry); used for right-to-left scripts."""
    return [(i, -x1, y0, -x0, y1) for i, x0, y0, x1, y1 in boxes]


def naive(boxes):
    return [b[0] for b in sorted(boxes, key=lambda b: (b[2], b[1], b[0]))]


def _gaps(intervals):
    """Split points between groups of 1-D intervals that do not overlap (touching counts as a gap)."""
    iv = sorted(intervals)
    groups, cur, end = [], [iv[0]], iv[0][1]
    for a, b, k in iv[1:]:
        if a >= end:
            groups.append(cur)
            cur, end = [(a, b, k)], b
        else:
            cur.append((a, b, k))
            end = max(end, b)
    groups.append(cur)
    return [[k for _, _, k in g] for g in groups]


def xycut(boxes):
    if len(boxes) <= 1:
        return [b[0] for b in boxes]
    by_idx = {b[0]: b for b in boxes}
    bands = _gaps([(b[2], b[4], b[0]) for b in boxes])
    if len(bands) > 1:
        return [i for g in bands for i in xycut([by_idx[k] for k in g])]
    cols = _gaps([(b[1], b[3], b[0]) for b in boxes])
    if len(cols) > 1:
        return [i for g in cols for i in xycut([by_idx[k] for k in g])]
    return naive(boxes)


def _overlap(a0, a1, b0, b1):
    return max(0.0, min(a1, b1) - max(a0, b0))


def columns(boxes):
    if len(boxes) <= 1:
        return [b[0] for b in boxes]
    widths = [b[3] - b[1] for b in boxes]
    med = statistics.median(widths)
    narrow = [b for b in boxes if b[3] - b[1] <= SPAN_FACTOR * med]
    wide = [b for b in boxes if b[3] - b[1] > SPAN_FACTOR * med]
    # union-find over narrow boxes by x overlap
    parent = {b[0]: b[0] for b in narrow}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for i, a in enumerate(narrow):
        for b in narrow[i + 1:]:
            ov = _overlap(a[1], a[3], b[1], b[3])
            if ov > 0 and ov >= COL_OVERLAP * min(a[3] - a[1], b[3] - b[1]):
                parent[find(a[0])] = find(b[0])
    cols = {}
    for b in narrow:
        cols.setdefault(find(b[0]), []).append(b)
    col_ext = {c: (min(b[1] for b in m), max(b[3] for b in m)) for c, m in cols.items()}
    spanning = []
    for w in wide:
        hit = [c for c, (x0, x1) in col_ext.items() if _overlap(w[1], w[3], x0, x1) > 0]
        if len(hit) >= 2:
            spanning.append(w)
        elif len(hit) == 1:
            cols[hit[0]].append(w)
        else:  # a wide box beside every column: its own column
            cols[("solo", w[0])] = [w]
            col_ext[("solo", w[0])] = (w[1], w[3])
    col_ext = {c: (min(b[1] for b in m), max(b[3] for b in m)) for c, m in cols.items()}
    spanning.sort(key=lambda b: ((b[2] + b[4]) / 2, b[1], b[0]))
    # band k holds the column boxes whose vertical centre lies between the centres of spanning
    # boxes k-1 and k (bisect_right, so every box gets exactly one band)
    cuts = [(s[2] + s[4]) / 2 for s in spanning]
    band = {b[0]: bisect.bisect_right(cuts, (b[2] + b[4]) / 2) for m in cols.values() for b in m}
    out = []
    for k in range(len(spanning) + 1):
        for c in sorted(cols, key=lambda c: (col_ext[c][0], col_ext[c][1], str(c))):
            members = [b for b in cols[c] if band[b[0]] == k]
            out += [b[0] for b in sorted(members, key=lambda b: (b[2], b[1], b[0]))]
        if k < len(spanning):
            out.append(spanning[k][0])
    assert sorted(out) == sorted(b[0] for b in boxes), "columns(): lost or duplicated a box"
    return out


METHODS = {"naive": naive, "xycut": xycut, "columns": columns}


def order(items, method):
    """Return item ids in predicted reading order. method = name or name-rtl."""
    rtl = method.endswith("-rtl")
    fn = METHODS[method[:-4] if rtl else method]
    boxes = _boxes(items)
    if rtl:
        boxes = mirror(boxes)
    return [items[i]["id"] for i in fn(boxes)]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--pages", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--methods", default="naive,xycut,columns,naive-rtl,xycut-rtl,columns-rtl")
    a = p.parse_args()
    methods = a.methods.split(",")
    n = 0
    with open(a.out, "w", encoding="utf-8") as fo:
        for line in open(a.pages, encoding="utf-8"):
            pg = json.loads(line)
            for m in methods:
                fo.write(json.dumps({"page_id": pg["page_id"], "method": m,
                                     "order": order(pg["items"], m)}, ensure_ascii=False) + "\n")
            n += 1
    print(f"rule-based orders written for {n} pages x {len(methods)} methods -> {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
