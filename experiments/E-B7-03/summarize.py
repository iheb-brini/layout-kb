#!/usr/bin/env python3
"""Print the E-B7-03 result table from the run folders. Standard library only.

  python3 summarize.py [--runs $KB_ROOT/runs] [--include-smoke]

Reads every runs/*/metrics.json with experiment E-B7-03 and prints one Markdown table: dataset,
method, training pages (n, draw), and COCO mAP@[.5:.95] / mAP@0.5 per view (mapped, agnostic,
agnostic-blocks, native). A second table gives mean and min-max over the draws of each fine-tuning
size. Numbers are copied from metrics.json; nothing is recomputed.
"""
import argparse
import glob
import json
import os

VIEWS = ["mapped", "agnostic", "agnostic-blocks", "native"]


def cell(s, key):
    if not isinstance(s, dict) or key not in s:
        return "-"
    return f"{s[key]:.2f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default=os.path.join(os.environ.get("KB_ROOT", "."), "runs"))
    ap.add_argument("--include-smoke", action="store_true")
    a = ap.parse_args()
    rows = []
    for p in sorted(glob.glob(os.path.join(a.runs, "*", "metrics.json"))):
        try:
            m = json.load(open(p))
        except ValueError:
            continue
        if m.get("experiment") != "E-B7-03":
            continue
        if m.get("smoke") and not a.include_smoke:
            continue
        rows.append((os.path.basename(os.path.dirname(p)), m))
    if not rows:
        print("no E-B7-03 run folders found under", a.runs)
        return
    head = "| run | dataset | method | train pages | draw | " + " | ".join(f"{v} mAP / AP50" for v in VIEWS) + " |"
    print(head)
    print("|" + "---|" * (5 + len(VIEWS)))
    groups = {}
    for rid, m in rows:
        sc = m.get("scores", {})
        cells = [f"{cell(sc.get(v), 'coco-map')} / {cell(sc.get(v), 'coco-map-50')}" for v in VIEWS]
        print(f"| {rid} | {m.get('dataset')} | {m.get('method')} | {m.get('train_pages', 0)} | {m.get('draw', '-')} | "
              + " | ".join(cells) + " |")
        if m.get("kind") == "finetune":
            groups.setdefault((m.get("dataset"), m.get("method"), m.get("train_size")), []).append(sc)
    if groups:
        print()
        print("| dataset | method | train size | runs | " + " | ".join(f"{v} mAP mean [min-max]" for v in VIEWS) + " |")
        print("|" + "---|" * (4 + len(VIEWS)))
        for (ds, meth, size), scs in sorted(groups.items(), key=lambda kv: str(kv[0])):
            out = []
            for v in VIEWS:
                vals = [s[v]["coco-map"] for s in scs if isinstance(s.get(v), dict) and "coco-map" in s[v]]
                out.append(f"{sum(vals) / len(vals):.2f} [{min(vals):.2f}-{max(vals):.2f}]" if vals else "-")
            print(f"| {ds} | {meth} | {size} | {len(scs)} | " + " | ".join(out) + " |")


if __name__ == "__main__":
    main()
