#!/usr/bin/env python3
"""Reading-order edit distance with the OmniDocBench v1.5 toolkit convention, on GT blocks.

    python3 -I odb_official.py --pages pages_text.jsonl --preds rules_text.jsonl \
        --out official.json --per-page official_per_page.jsonl \
        [--toolkit-src DIR]   # cross-check: run the toolkit's own get_order_paired() (needs Levenshtein)

Toolkit v1_5 @59b103c4 (dataset/end2end_dataset.py, metrics/cal_metric.py, metrics/show_result.py):
  per page, over the text blocks it scores (see odb_prepare.py), after merging truncated blocks:
    gt   = sorted(GT `order` of every unit)
    pred = GT `order` of the units, sorted by their position in the parser output
    edit = Levenshtein(gt, pred) / max(len(gt), len(pred))
  "Read Order Edit" = mean of `edit` over pages that have at least one unit (pages with a single
  unit count, with edit 0). Per attribute (data_source, layout, language): mean over those pages.

Here the "parser output" is a rule-based order of the GT blocks, so every unit is matched (an oracle
match: no detection or recognition error). A merged unit is placed at the earliest predicted position
of its members. This is the only adaptation; it is written in README "Protocol".
"""
import argparse
import ast
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "E-B4-03"))
from ro_metrics import levenshtein  # noqa: E402

GROUP_KEYS = ("data_source", "layout", "language")


def official_page(units, order):
    """units: [{"key", "members"}]; order: predicted id sequence. Returns (edit, gt, pred) or None."""
    if not units:
        return None
    pos = {i: k for k, i in enumerate(order)}
    ranked = sorted(units, key=lambda u: (min(pos[m] for m in u["members"]), u["key"]))
    gt = sorted(u["key"] for u in units)
    pred = [u["key"] for u in ranked]
    return levenshtein(gt, pred) / max(len(gt), len(pred)), gt, pred, ranked, pos


def load_toolkit_fn(src):
    """Exec only End2EndDataset.get_order_paired from the toolkit source (pure function + Levenshtein)."""
    import Levenshtein  # noqa: F401  (pinned 0.25.1, as in the toolkit requirements.txt)
    path = os.path.join(src, "dataset", "end2end_dataset.py")
    tree = ast.parse(open(path, encoding="utf-8").read())
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "get_order_paired":
            ns = {"Levenshtein": Levenshtein}
            exec(compile(ast.Module(body=[node], type_ignores=[]), path, "exec"), ns)
            return ns["get_order_paired"], Levenshtein
    raise SystemExit("get_order_paired not found in toolkit source")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--pages", required=True)
    p.add_argument("--preds", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--per-page", required=True)
    p.add_argument("--toolkit-src", default=None)
    a = p.parse_args()
    pages = {}
    for line in open(a.pages, encoding="utf-8"):
        r = json.loads(line)
        pages[r["page_id"]] = r
    tk = load_toolkit_fn(a.toolkit_src) if a.toolkit_src else None
    scores = defaultdict(list)
    groups = defaultdict(list)
    check = {"pages_checked": 0, "max_abs_diff": 0.0}
    with open(a.per_page, "w", encoding="utf-8") as fo:
        for line in open(a.preds, encoding="utf-8"):
            r = json.loads(line)
            pg = pages[r["page_id"]]
            res = official_page(pg["official"]["units"], r["order"])
            if res is None:
                continue
            edit, gt, pred, ranked, pos = res
            m = r["method"]
            scores[m].append(edit)
            for k in GROUP_KEYS:
                groups[(m, k, str(pg["meta"].get(k)))].append(edit)
            if tk:
                fn, Lev = tk
                om = [{"gt_position": [u["key"]], "pred_position": min(pos[x] for x in u["members"])}
                      for u in ranked]
                o = fn(None, om, r["page_id"])
                # metrics/cal_metric.py call_Edit_dist recomputes Levenshtein(pred, gt) / max(len)
                e2 = Lev.distance(o["pred"], o["gt"]) / max(len(o["pred"]), len(o["gt"]))
                check["pages_checked"] += 1
                check["max_abs_diff"] = max(check["max_abs_diff"], abs(e2 - edit), abs(o["edit"] - edit))
            fo.write(json.dumps({"page_id": r["page_id"], "method": m, "units": len(gt),
                                 "official-ro-edit": edit}) + "\n")
    out = {"convention": "OmniDocBench v1.5 toolkit end2end reading_order Edit_dist ALL_page_avg "
                         "(oracle match on GT blocks)", "methods": {}, "by_group": {}}
    for m, s in sorted(scores.items()):
        out["methods"][m] = {"pages": len(s), "official-ro-edit": sum(s) / len(s)}
    for (m, k, v), s in sorted(groups.items()):
        out["by_group"][f"{m}|{k}={v}"] = {"pages": len(s), "official-ro-edit": sum(s) / len(s)}
    if tk:
        out["toolkit_crosscheck"] = check
    json.dump(out, open(a.out, "w"), indent=2)
    for m, v in out["methods"].items():
        print(f"official {m:10s} pages={v['pages']} ro-edit={v['official-ro-edit']:.4f}")
    if tk:
        print(f"toolkit cross-check: {check}")


if __name__ == "__main__":
    main()
