#!/usr/bin/env python3
"""E-B1-03: aggregate the machine judges' verdicts (judge/<dataset>_<part>.jsonl) into the template CSVs and tables.

Main numbers use parts a (ranks 0-99) and b (100-199); parts xa/xb (re-judged pages of the other half) only feed the
judge-agreement table. Last line per (dataset, part, rank) wins.
"""
import argparse, csv, json, math
from collections import Counter, defaultdict
from pathlib import Path

TYPES = ["wrong_class", "loose_box", "cut_box", "missing_box", "spurious_box",
         "should_split", "should_merge", "duplicate", "other"]
ORDER = ["publaynet", "docbank", "doclaynet", "m6doc", "d4la"]
NAMES = {"publaynet": "PubLayNet val", "docbank": "DocBank test", "doclaynet": "DocLayNet test",
         "m6doc": "M6Doc test", "d4la": "D4LA test"}


def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"),) * 2
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def load(judge_dir):
    v = {}
    for f in sorted(Path(judge_dir).glob("*.jsonl")):
        ds, part = f.stem.rsplit("_", 1)
        for line in open(f):
            if line.strip():
                r = json.loads(line)
                v[(ds, part, r["rank"])] = r
    return v


def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return float("nan") if pe == 1 else (po - pe) / (1 - pe)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--judge", required=True); ap.add_argument("--sample", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    v = load(a.judge)
    nbox = Counter(); geo = {}; figs = defaultdict(list)
    for r in csv.DictReader(open(Path(a.sample) / "boxes.csv")):
        k = (r["dataset"], int(r["rank"])); nbox[k] += 1
        x, y, w, h = (float(r[c]) for c in "xywh")
        geo[k + (int(r["box_no"]),)] = (x + w / 2, y + h / 2, r["class"])
        if r["class"].lower() in ("figure", "picture"):
            figs[k].append((x, y, x + w, y + h, int(r["box_no"])))

    def in_figure(ds, rank, box_no):
        g = geo.get((ds, rank, box_no))
        if g is None or g[2].lower() in ("figure", "picture"):
            return False
        return any(x0 <= g[0] <= x1 and y0 <= g[1] <= y1 for x0, y0, x1, y1, b in figs[(ds, rank)] if b != box_no)

    def is_fig_text(ds, p, i):
        return (i["box_no"] is not None and i["issue_type"] in ("spurious_box", "wrong_class")
                and (i["issue_type"] == "spurious_box" or i["correct_class"].lower() in ("figure", "picture"))
                and in_figure(ds, p["rank"], i["box_no"]))
    summary = {"judge": "machine (Claude agents, claude-opus-5-5), not the owner", "datasets": {}}
    issues_rows, pages_rows = [], []
    md = ["# E-B1-03 label-noise sample audit: MACHINE-JUDGED results", "",
          "Judged by Claude agents from the overlay JPEGs against each dataset's own guideline "
          "(`experiments/E-B1-03/machine_judge/RUBRIC.md`), **not by the owner**. 200 pages per dataset (seed 0). "
          "Intervals are 95% Wilson; the per-box rates treat boxes as independent (issues cluster by page, so the "
          "true intervals are wider).", "",
          "## Pages with at least one issue, and issues per 100 boxes", "",
          "| dataset | pages judged | boxes | pages with >=1 issue | 95% CI | issues | per 100 boxes | 95% CI |",
          "| --- | ---: | ---: | ---: | --- | ---: | ---: | --- |"]
    ex_md = ["", "## Without text inside figures", "",
             "Boxes whose centre lies inside a figure/picture box and that a judge flagged as spurious_box or "
             "wrong_class -> figure (text tokens of a chart or diagram labelled as their own text element; mostly "
             "DocBank). The two DocBank judges recorded this habit under different types, so it is split out here.", "",
             "| dataset | such issues | other issues | per 100 boxes | 95% CI | pages with >=1 other issue | 95% CI |",
             "| --- | ---: | ---: | ---: | --- | ---: | --- |"]
    by_type_md = ["", "## Issues per 100 boxes by type (main judgement)", "",
                  "| dataset | " + " | ".join(TYPES) + " |", "| --- |" + " ---: |" * len(TYPES)]
    for ds in ORDER:
        pages = [v[k] for k in sorted(v) if k[0] == ds and k[1] in ("a", "b")]
        if not pages:
            continue
        n = len(pages)
        boxes = sum(nbox[(ds, p["rank"])] for p in pages)
        with_issue = sum(1 for p in pages if p["issues"])
        n_iss = sum(len(p["issues"]) for p in pages)
        t = Counter(i["issue_type"] for p in pages for i in p["issues"])
        n_fig = sum(1 for p in pages for i in p["issues"] if is_fig_text(ds, p, i))
        n_ex = n_iss - n_fig
        with_ex = sum(1 for p in pages if any(not is_fig_text(ds, p, i) for i in p["issues"]))
        lo, hi = wilson(with_issue, n)
        rlo, rhi = wilson(n_iss, boxes) if n_iss <= boxes else (float("nan"),) * 2
        summary["datasets"][ds] = {
            "pages": n, "boxes": boxes, "pages_with_issue": with_issue,
            "pages_with_issue_pct": round(100 * with_issue / n, 1),
            "pages_with_issue_ci95": [round(100 * lo, 1), round(100 * hi, 1)],
            "issues": n_iss, "issues_per_100_boxes": round(100 * n_iss / boxes, 2),
            "issues_per_100_boxes_ci95": [round(100 * rlo, 2), round(100 * rhi, 2)],
            "figure_internal_text_issues": n_fig,
            "issues_excl_figure_text": n_ex, "issues_excl_figure_text_per_100_boxes": round(100 * n_ex / boxes, 2),
            "pages_with_issue_excl_figure_text": with_ex,
            "by_type": {k: {"n": t[k], "per_100_boxes": round(100 * t[k] / boxes, 2),
                            "ci95": [round(100 * x, 2) for x in wilson(t[k], boxes)]} for k in TYPES},
            "wrong_class_pairs": Counter(f'{i["class"]} -> {i["correct_class"]}' for p in pages for i in p["issues"]
                                         if i["issue_type"] == "wrong_class").most_common(10)}
        md.append(f"| {NAMES[ds]} | {n} | {boxes:,} | {with_issue} ({100*with_issue/n:.1f}%) | "
                  f"{100*lo:.1f}-{100*hi:.1f}% | {n_iss} | {100*n_iss/boxes:.2f} | {100*rlo:.2f}-{100*rhi:.2f} |")
        ex_md.append(f"| {NAMES[ds]} | {n_fig} | {n_ex} | {100*n_ex/boxes:.2f} | "
                     + "{:.2f}-{:.2f}".format(*(100 * x for x in wilson(n_ex, boxes))) + f" | {with_ex} ({100*with_ex/n:.1f}%) | "
                     + "{:.1f}-{:.1f}%".format(*(100 * x for x in wilson(with_ex, n))) + " |")
        by_type_md.append(f"| {NAMES[ds]} | " + " | ".join(
            f"{100*t[k]/boxes:.2f}" + (f" ({t[k]})" if t[k] else "") for k in TYPES) + " |")
        for p in pages:
            pages_rows.append({"dataset": ds, "rank": p["rank"], "page_id": p["page_id"], "reviewed": "y",
                               "n_issues": len(p["issues"]), "judge": "machine"})
            for i in p["issues"]:
                issues_rows.append({"dataset": ds, "rank": p["rank"], "page_id": p["page_id"],
                                    "box_no": "" if i["box_no"] is None else i["box_no"], "ann_id": i["ann_id"],
                                    "class": i["class"], "issue_type": i["issue_type"],
                                    "correct_class": i["correct_class"], "note": i["note"]})
    # agreement on the re-judged pages
    ag_md = ["", "## Judge agreement (pages judged twice, blind)", "",
             "| dataset | pages | same clean/issue verdict | Cohen kappa | issues judge 1 | issues judge 2 | "
             "same (box, type) pairs | Jaccard of (box, type) |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    summary["agreement"] = {}
    for ds in ORDER:
        pairs = []
        for (d, part, rank), r in v.items():
            if d != ds or part not in ("xa", "xb"):
                continue
            main = v.get((ds, "b" if part == "xa" else "a", rank))
            if main:
                pairs.append((main, r))
        if not pairs:
            continue
        A = [bool(m["issues"]) for m, _ in pairs]; B = [bool(x["issues"]) for _, x in pairs]
        sa = Counter(); sb = Counter(); inter = 0; union = 0
        for m, x in pairs:
            s1 = {(i["box_no"], i["issue_type"]) for i in m["issues"]}
            s2 = {(i["box_no"], i["issue_type"]) for i in x["issues"]}
            inter += len(s1 & s2); union += len(s1 | s2)
        n1 = sum(len(m["issues"]) for m, _ in pairs); n2 = sum(len(x["issues"]) for _, x in pairs)
        same = sum(p == q for p, q in zip(A, B)); k = kappa(A, B)
        summary["agreement"][ds] = {"pages": len(pairs), "same_verdict": same, "kappa": None if math.isnan(k) else round(k, 2),
                                    "issues_1": n1, "issues_2": n2, "same_box_type": inter,
                                    "jaccard": round(inter / union, 2) if union else None}
        ag_md.append(f"| {NAMES[ds]} | {len(pairs)} | {same}/{len(pairs)} | {'-' if math.isnan(k) else f'{k:.2f}'} | {n1} | {n2} | {inter} | "
                     f"{inter/union:.2f} |" if union else
                     f"| {NAMES[ds]} | {len(pairs)} | {same}/{len(pairs)} | {'-' if math.isnan(k) else f'{k:.2f}'} | {n1} | {n2} | 0 | - |")
    (out / "table.md").write_text("\n".join(md + ex_md + by_type_md + ag_md) + "\n")
    (out / "summary.json").write_text(json.dumps(summary, indent=1))
    with open(out / "issues.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["dataset", "rank", "page_id", "box_no", "ann_id", "class", "issue_type",
                                          "correct_class", "note"]); w.writeheader(); w.writerows(issues_rows)
    with open(out / "pages.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["dataset", "rank", "page_id", "reviewed", "n_issues", "judge"])
        w.writeheader(); w.writerows(pages_rows)
    print("\n".join(md + ex_md + by_type_md + ag_md))


if __name__ == "__main__":
    main()
