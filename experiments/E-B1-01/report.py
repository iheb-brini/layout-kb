"""E-B1-01 step 4: one table across the five datasets, the class-overlap table and metrics.json.

Usage: python -I report.py --work DIR --out RUN_DIR
Reads DIR/audit/<dataset>.json, DIR/audit/leakage.json and the four *_to_doclaynet.json mappings.
"""
import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
KB = os.path.dirname(os.path.dirname(HERE))
ORDER = ["publaynet", "docbank", "doclaynet", "m6doc", "d4la"]
MAPS = {"publaynet": os.path.join(HERE, "publaynet_to_doclaynet.json"),
        "docbank": os.path.join(HERE, "docbank_to_doclaynet.json"),
        "m6doc": os.path.join(KB, "experiments/E-B2-03/m6doc_to_doclaynet.json"),
        "d4la": os.path.join(KB, "experiments/E-B2-03/d4la_to_doclaynet.json")}
DLN = ["Caption", "Footnote", "Formula", "List-item", "Page-footer", "Page-header", "Picture",
       "Section-header", "Table", "Text", "Title"]
LICENCE = {
    "publaynet": "CDLA-Permissive-1.0 (annotations, IBM); images: PMC Open Access Subset terms",
    "docbank": "Apache-2.0 (GitHub README 'We update the license to Apache-2.0', HF card); the COCO json still says CC BY-NC-ND 4.0; README: 'Please DO NOT re-distribute our data'",
    "doclaynet": "CDLA-Permissive-1.0",
    "m6doc": "CC BY-NC-ND 4.0 (non-commercial research)",
    "d4la": "Apache-2.0 (ModelScope iic/D4LA); images from RVL-CDIP / IIT-CDIP",
}
LIC_SHORT = {"publaynet": "CDLA-P-1.0 + PMC OA", "docbank": "Apache-2.0 (json: CC BY-NC-ND)",
             "doclaynet": "CDLA-P-1.0", "m6doc": "CC BY-NC-ND 4.0", "d4la": "Apache-2.0"}


def pct(x, n):
    return f"{100 * x / n:.2f}%" if n else "-"


def fmt_area(v):
    return f"{100 * v:.3g}%"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    A = ap.parse_args()
    R = {ds: json.load(open(os.path.join(A.work, "audit", f"{ds}.json"))) for ds in ORDER}
    leak = json.load(open(os.path.join(A.work, "audit", "leakage.json")))
    L = []
    L.append("# E-B1-01 dataset audit (2026-12-17)\n")
    L.append("Split audited: PubLayNet validation (the only split in the owner's scope), test for the other four. "
             "Definitions under the tables. Sizes are relative to the page area.\n")
    L.append("## 1. Audit table\n")
    L.append("| Dataset | Split | Pages | Boxes | Classes used / declared | Boxes per page: mean / median / p95 / max | "
             "Box area p5 / p50 / p95 | Empty pages | Degenerate boxes | Out-of-page boxes | Duplicate pairs (same class, IoU>0.95) | "
             "Diff.-class pairs IoU>0.5 | Diff.-class pairs contained (>90 %) | Licence |")
    L.append("|" + "---|" * 14)
    for ds in ORDER:
        r = R[ds]; n = r["boxes"]; b = r["boxes_per_page"]; a = r["box_rel_area"]; o = r["overlap_diff_class"]
        L.append(f"| {r['dataset']} | {r['split']} | {r['pages']:,} | {n:,} | {r['classes_used']} / {r['classes_declared']} | "
                 f"{b['mean']:.1f} / {b['median']:.0f} / {b['p95']:.0f} / {b['max']} | "
                 f"{fmt_area(a['p5'])} / {fmt_area(a['p50'])} / {fmt_area(a['p95'])} | "
                 f"{r['empty_pages']:,} ({pct(r['empty_pages'], r['pages'])}) | {r['degenerate']:,} ({pct(r['degenerate'], n)}) | "
                 f"{r['out_of_page']:,} ({pct(r['out_of_page'], n)}) | {r['duplicates']['pairs']:,} | "
                 f"{o['conflict']['pairs']:,} on {o['conflict']['pages']:,} pages | "
                 f"{o['contained']['pairs']:,} on {o['contained']['pages']:,} pages | {LIC_SHORT[ds]} |")
    L.append("")
    L.append("## 2. Box-size distribution (share of boxes by box area / page area)\n")
    bins = list(R[ORDER[0]]["box_rel_area"]["hist"])
    L.append("| Dataset | " + " | ".join(bins) + " | min side p1 / p5 / p50 (px) |")
    L.append("|" + "---|" * (len(bins) + 2))
    for ds in ORDER:
        r = R[ds]; h = r["box_rel_area"]["hist_frac"]; m = r["box_min_side_px"]
        L.append(f"| {r['dataset']} | " + " | ".join(f"{100 * h[k]:.1f}%" for k in bins) +
                 f" | {m['p1']:.0f} / {m['p5']:.0f} / {m['p50']:.0f} |")
    L.append("")
    L.append("## 3. Classes with box counts (pages containing the class in brackets)\n")
    for ds in ORDER:
        r = R[ds]
        items = sorted(r["class_counts"].items(), key=lambda kv: -kv[1])
        L.append(f"- **{r['dataset']} {r['split']}** ({r['classes_used']} used): " +
                 ", ".join(f"{k} {v:,} ({r['class_pages'][k]:,})" for k, v in items if v) +
                 (f"; declared but unused: {', '.join(r['unused_classes'])}" if r["unused_classes"] else ""))
    L.append("")
    L.append("## 4. Where the issues sit\n")
    L.append("| Dataset | Degenerate by class | Out-of-page by class | Duplicates by class | Top different-class overlaps (contained > 90 %) |")
    L.append("|---|---|---|---|---|")
    for ds in ORDER:
        r = R[ds]
        top = "; ".join(f"{k} {v:,}" for k, v in r["overlap_diff_class"]["contained"]["top"][:5]) or "none"
        L.append(f"| {r['dataset']} | {', '.join(f'{k} {v:,}' for k, v in r['degenerate_by_class'].items()) or 'none'} | "
                 f"{', '.join(f'{k} {v:,}' for k, v in r['out_of_page_by_class'].items()) or 'none'} | "
                 f"{', '.join(f'{k} {v}' for k, v in r['duplicates']['by_class'].items()) or 'none'} | {top} |")
    L.append("")
    # ------------------------------------------------------------ class overlap
    maps = {ds: json.load(open(p))["map"] for ds, p in MAPS.items()}
    L.append("## 5. Class overlap across the five label sets (DocLayNet classes as the pivot)\n")
    L.append("PubLayNet and DocBank mappings: this experiment (`experiments/E-B1-01/*_to_doclaynet.json`); M6Doc and D4LA: "
             "E-B2-03's mappings, reused unchanged. `PAGE_FURNITURE` = Page-header or Page-footer by the box centre. "
             "Box counts are those of the audited split.\n")
    L.append("| DocLayNet | DocLayNet boxes | PubLayNet | DocBank | M6Doc | D4LA |")
    L.append("|---|---|---|---|---|---|")

    def cell(ds, target):
        cc = R[ds]["class_counts"]
        ks = [k for k, v in maps[ds].items() if v == target or (target in ("Page-header", "Page-footer") and v == "PAGE_FURNITURE")]
        ks = [k for k in ks if k in cc]
        if not ks:
            return "—"
        star = lambda k: k + ("*" if maps[ds][k] == "PAGE_FURNITURE" else "")
        return ", ".join(f"{star(k)} ({cc[k]:,})" for k in sorted(ks, key=lambda k: -cc[k]))
    for t in DLN:
        L.append(f"| {t} | {R['doclaynet']['class_counts'][t]:,} | " + " | ".join(cell(ds, t) for ds in ["publaynet", "docbank", "m6doc", "d4la"]) + " |")
    L.append("| no counterpart (ignored) | — | " + " | ".join(cell(ds, None) for ds in ["publaynet", "docbank", "m6doc", "d4la"]) + " |")
    L.append("\n\\* split between Page-header and Page-footer by position.\n")
    cover = {}
    for ds in maps:
        cc = R[ds]["class_counts"]; tot = sum(cc.values())
        mapped = sum(v for k, v in cc.items() if maps[ds].get(k) is not None)
        cover[ds] = {"boxes_mapped": mapped, "boxes_total": tot, "share": mapped / tot,
                     "doclaynet_classes_reached": sorted({t for v in maps[ds].values() if v
                                                          for t in (["Page-header", "Page-footer"] if v == "PAGE_FURNITURE" else [v])})}
    L.append("| Label set | Classes | Boxes with a DocLayNet counterpart | DocLayNet classes it can express |")
    L.append("|---|---|---|---|")
    for ds in ["publaynet", "docbank", "m6doc", "d4la"]:
        c = cover[ds]
        L.append(f"| {R[ds]['dataset']} | {R[ds]['classes_used']} | {100 * c['share']:.1f}% | {len(c['doclaynet_classes_reached'])}: {', '.join(c['doclaynet_classes_reached'])} |")
    L.append("")
    # ------------------------------------------------------------ leakage
    L.append("## 6. Split leakage (file names and source documents shared with the training splits)\n")
    L.append("| Dataset | Audited pages | Other split | Same file name | Source documents shared | Audited pages from shared documents |")
    L.append("|---|---|---|---|---|---|")
    for ds in ("PubLayNet", "DocBank", "DocLayNet", "M6Doc", "D4LA"):
        lk = leak.get(ds)
        if not isinstance(lk, dict):
            n = R[ds.lower()]["pages"]
            L.append(f"| {ds} | {n:,} | — | {lk} | | |")
            continue
        for sp, v in lk.items():
            if not isinstance(v, dict):
                continue
            docnote = "" if ds in ("DocBank", "DocLayNet") else " (file name = document)"
            L.append(f"| {ds} | {lk['test_pages']:,} | {sp} ({v['pages']:,}) | {v['same_file_name']:,} | "
                     f"{v['shared_docs']:,}{docnote} | {v['test_pages_in_shared_docs']:,} ({pct(v['test_pages_in_shared_docs'], lk['test_pages'])}) |")
    L.append("")
    L.append("## Definitions\n")
    L.append("- **Degenerate:** width or height under 1 px (includes zero and negative). **Out of page:** an edge more than 1 px outside the page.")
    L.append("- **Duplicate:** two boxes on one page with the same class and IoU > 0.95. **Diff.-class IoU>0.5:** two boxes of different classes with IoU > 0.5. "
             "**Contained:** intersection > 90 % of the smaller box of a different-class pair (one box inside another; by design in some label sets, e.g. inline formulas in M6Doc paragraphs).")
    L.append("- **Source document:** DocBank = arXiv id + TeX file name from the page's file name; DocLayNet = `doc_name`; M6Doc and D4LA = the file name itself.")
    L.append("- Boxes are taken as stored (COCO xywh, page pixels); nothing is clipped or dropped.")
    L.append("\n## Licences\n")
    for ds in ORDER:
        L.append(f"- **{R[ds]['dataset']}:** {LICENCE[ds]}")
    os.makedirs(A.out, exist_ok=True)
    open(os.path.join(A.out, "table.md"), "w").write("\n".join(L) + "\n")
    M = {"experiment": "E-B1-01", "date": "2026-12-17", "datasets": {}, "class_overlap_coverage": cover, "leakage": leak}
    for ds in ORDER:
        r = dict(R[ds]); r.pop("examples", None); r["licence"] = LICENCE[ds]
        M["datasets"][ds] = r
    json.dump(M, open(os.path.join(A.out, "metrics.json"), "w"), indent=1)
    print(open(os.path.join(A.out, "table.md")).read())
