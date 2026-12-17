#!/usr/bin/env python3
"""Join the E-B4-03 scores (views content, text) and the toolkit-convention scores into
metrics.json, table.md and per_page.csv. Standard library only.

    python3 -I summarise.py --work DIR --run-dir RUN_DIR
"""
import argparse
import csv
import json
import os
from collections import Counter

METHODS = ("naive", "xycut", "columns")
GROUP_KEYS = ("data_source", "layout", "language")


def f(x, nd=3):
    return "–" if x is None else f"{x:.{nd}f}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--work", required=True)
    p.add_argument("--run-dir", required=True)
    a = p.parse_args()
    W, R = a.work, a.run_dir
    mc = json.load(open(os.path.join(W, "metrics_content.json")))
    mt = json.load(open(os.path.join(W, "metrics_text.json")))
    mo = json.load(open(os.path.join(W, "official.json")))
    stats = json.load(open(os.path.join(R, "data_stats.json")))
    meta = {}
    for line in open(os.path.join(W, "pages_content.jsonl"), encoding="utf-8"):
        r = json.loads(line)
        meta[r["page_id"]] = r["meta"]
    group_n = {k: Counter(str(m.get(k)) for m in meta.values()) for k in GROUP_KEYS}

    metrics = {
        "experiment": "E-B4-01", "dataset": "OmniDocBench v1.5 (1,355 pages)", "pages": len(meta),
        "data_stats": stats,
        "views": {
            "content": {"what": "every block with an order, minus furniture/masks; E-B4-03 metrics",
                        "methods": mc["methods"], "by_group": mc.get("by_group", {})},
            "text": {"what": "toolkit reading-order blocks (text_block, title, code_txt, code_txt_caption, "
                             "reference); E-B4-03 metrics", "methods": mt["methods"], "by_group": mt.get("by_group", {})},
            "official": {"what": mo["convention"], "methods": mo["methods"], "by_group": mo["by_group"],
                         "toolkit_crosscheck": mo.get("toolkit_crosscheck")},
        },
    }
    json.dump(metrics, open(os.path.join(R, "metrics.json"), "w"), indent=2)

    # ---------------------------------------------------------------- table.md
    L = ["# E-B4-01 — rule-based reading order on OmniDocBench v1.5 (GT blocks given)", "",
         "Macro means over pages. τ = Kendall tau (higher is better); NED = normalised edit distance (lower is better);",
         "exact = share of pages whose order is fully right. `content` and `text` use the E-B4-03 metric code;",
         "`official` is the OmniDocBench v1.5 toolkit's Read Order Edit computed on the GT blocks (oracle match).", "",
         "## Overall", "",
         "| Rule | content τ | content NED | content exact | text τ | text NED | text exact | official Read-Order Edit |",
         "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for m in METHODS:
        c, t, o = mc["methods"][m], mt["methods"][m], mo["methods"][m]
        L.append(f"| {m} | {f(c['kendall-tau'])} | {f(c['ro-edit-distance'])} | {f(c['exact-order-rate'])} | "
                 f"{f(t['kendall-tau'])} | {f(t['ro-edit-distance'])} | {f(t['exact-order-rate'])} | "
                 f"{f(o['official-ro-edit'])} |")
    c0, t0, o0 = mc["methods"]["naive"], mt["methods"]["naive"], mo["methods"]["naive"]
    L += ["", f"Pages scored: content {c0['pages_scored']} (≥ 2 blocks; {c0['pages_no_pairs']} with fewer), "
              f"text {t0['pages_scored']} ({t0['pages_no_pairs']} with fewer), official {o0['pages']} (≥ 1 unit).",
          f"Pooled (micro) τ, content view: " + ", ".join(f"{m} {f(mc['methods'][m]['micro']['kendall-tau'])}" for m in METHODS) + ".", ""]
    for k in GROUP_KEYS:
        L += [f"## By {k}", "",
              f"| {k} | pages | " + " | ".join(f"{m} content τ" for m in METHODS) + " | "
              + " | ".join(f"{m} content NED" for m in METHODS) + " | "
              + " | ".join(f"{m} official Edit" for m in METHODS) + " |",
              "| --- | --- | " + " | ".join(["---"] * 9) + " |"]
        for v, n in sorted(group_n[k].items(), key=lambda kv: -kv[1]):
            cg = [mc["by_group"].get(f"{m}|{k}={v}", {}) for m in METHODS]
            og = [mo["by_group"].get(f"{m}|{k}={v}", {}) for m in METHODS]
            L.append(f"| {v} | {n} | " + " | ".join(f(g.get("kendall-tau")) for g in cg) + " | "
                     + " | ".join(f(g.get("ro-edit-distance")) for g in cg) + " | "
                     + " | ".join(f(g.get("official-ro-edit")) for g in og) + " |")
        L.append("")
    L += ["## Text view by data_source (E-B4-03 metrics on the toolkit's block set)", "",
          "| data_source | " + " | ".join(f"{m} text τ" for m in METHODS) + " | "
          + " | ".join(f"{m} text NED" for m in METHODS) + " |",
          "| --- | " + " | ".join(["---"] * 6) + " |"]
    for v, n in sorted(group_n["data_source"].items(), key=lambda kv: -kv[1]):
        tg = [mt["by_group"].get(f"{m}|data_source={v}", {}) for m in METHODS]
        L.append(f"| {v} | " + " | ".join(f(g.get("kendall-tau")) for g in tg) + " | "
                 + " | ".join(f(g.get("ro-edit-distance")) for g in tg) + " |")
    open(os.path.join(R, "table.md"), "w").write("\n".join(L) + "\n")

    # ---------------------------------------------------------------- per_page.csv
    rows = {}
    for pid, m in meta.items():
        for meth in METHODS:
            rows[(pid, meth)] = {"page_id": pid, **{k: m.get(k) for k in GROUP_KEYS}, "method": meth}
    for view in ("content", "text"):
        for line in open(os.path.join(W, f"per_page_{view}.jsonl"), encoding="utf-8"):
            r = json.loads(line)
            row = rows[(r["page_id"], r["method"])]
            row[f"{view}_blocks"] = r["n_items"]
            row[f"{view}_kendall_tau"] = round(r["kendall-tau"], 6)
            row[f"{view}_ned"] = None if r["ro-edit-distance"] is None else round(r["ro-edit-distance"], 6)
            row[f"{view}_exact"] = r["exact"]
    for line in open(os.path.join(W, "official_per_page.jsonl"), encoding="utf-8"):
        r = json.loads(line)
        row = rows[(r["page_id"], r["method"])]
        row["official_units"] = r["units"]
        row["official_ro_edit"] = round(r["official-ro-edit"], 6)
    cols = ["page_id", *GROUP_KEYS, "method"] + [f"{v}_{x}" for v in ("content", "text")
                                                  for x in ("blocks", "kendall_tau", "ned", "exact")] \
        + ["official_units", "official_ro_edit"]
    with open(os.path.join(R, "per_page.csv"), "w", newline="", encoding="utf-8") as fo:
        w = csv.DictWriter(fo, fieldnames=cols)
        w.writeheader()
        for key in sorted(rows):
            w.writerow(rows[key])
    print("\n".join(L[:16]))


if __name__ == "__main__":
    main()
