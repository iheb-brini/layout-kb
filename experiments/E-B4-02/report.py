#!/usr/bin/env python3
"""Merge score.py output with the paper's reported numbers and the run log -> metrics.json, table.md."""
import argparse
import json
import os
import re

PAPER = "https://arxiv.org/abs/2108.11591v2"
# Wang et al. 2021, Table 2 (p. 6): ReadingBank test, src in left-to-right/top-to-bottom order.
REPORTED_T2 = {
    "heuristic": (0.6972, 8.46),
    "layoutreader-text-only-bert": (0.8510, 12.08),
    "layoutreader-text-only-unilm": (0.8765, 10.65),
    "layoutreader-layout-only": (0.9732, 2.31),
    "layoutreader": (0.9819, 1.75),
}


def parse_log(path):
    out = {}
    if not os.path.exists(path):
        return out
    txt = open(path, encoding="utf-8").read()
    m = re.findall(r"official decode done: (\d+) pages in ([\d.]+) s", txt)
    if m:
        out["layoutreader"] = {"pages": int(m[-1][0]), "gpu_seconds": float(m[-1][1])}
    m = re.findall(r"port done: (\d+) pages \((\d+) skipped\) in ([\d.]+) s", txt)
    if m:
        out["port-layout-only"] = {"pages": int(m[-1][0]), "skipped": int(m[-1][1]), "gpu_seconds": float(m[-1][2])}
    mems = re.findall(r"peak mem ([\d.]+) GiB", txt)
    if mems:
        out["peak_gpu_mem_gib_max"] = max(float(x) for x in mems)
    return out


def f4(x):
    return "–" if x is None else f"{x:.4f}"


def f2(x):
    return "–" if x is None else f"{x:.2f}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--scored", required=True)
    p.add_argument("--log", required=True)
    p.add_argument("--run-dir", required=True)
    a = p.parse_args()
    s = json.load(open(a.scored))
    rt = parse_log(a.log)
    metrics = {"experiment": "E-B4-02", "dataset": "dataset/readingbank", "split": "test",
               "reported": {"source": PAPER + "#Table 2 (Sec. 5.4 p. 6)",
                            "rows": {k: {"avg_page_bleu": v[0], "ard": v[1]} for k, v in REPORTED_T2.items()}},
               "reproduced": s, "runtime": rt}
    json.dump(metrics, open(os.path.join(a.run_dir, "metrics.json"), "w"), indent=2)

    M = s["methods"]
    lines = [
        f"# E-B4-02 — LayoutReader on ReadingBank test ({s['pages_total']:,} pages)",
        "",
        "Avg. Page-level BLEU (higher is better) and ARD (lower is better). `ws` = ReadingBank words "
        "(tokenisation of the dataset's `bleu` column and of the paper's heuristic row); `bert` = "
        "BERT-uncased word pieces glued back, as in the official decode script (where the released model's "
        "'98.2' is computed). Mean over pages; ± = standard error of the mean.",
        "",
        "| Method | Weights | Reported BLEU | Reported ARD | BLEU (ws) | ARD (ws) | BLEU (bert) | ARD (bert) | Pages |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    rows = [("Heuristic (src order)", "–", "heuristic", "heuristic"),
            ("LayoutReader (text + layout)", "official `zilongwang/layoutreader-base`", "layoutreader", "layoutreader"),
            ("LayoutReader (layout only)", "port `hantian/layoutreader` (LayoutLMv3-large, span-level training)",
             "layoutreader-layout-only", "port-layout-only")]
    for name, w, rk, mk in rows:
        rb, ra = REPORTED_T2[rk]
        m = M.get(mk) or {}
        if "bleu_ws" not in m:
            lines.append(f"| {name} | {w} | {rb:.4f} | {ra:.2f} | not run | | | | |")
            continue
        lines.append(
            f"| {name} | {w} | {rb:.4f} | {ra:.2f} | {f4(m['bleu_ws'])} ± {m['bleu_ws_sem']:.4f} | "
            f"{f2(m['ard_ws'])} ± {m['ard_ws_sem']:.2f} | {f4(m['bleu_bert'])} ± {m['bleu_bert_sem']:.4f} | "
            f"{f2(m['ard_bert'])} ± {m['ard_bert_sem']:.2f} | {m['pages']:,} |")
    sc = M.get("port-layout-only-scatter")
    if sc and "bleu_ws" in sc:
        lines.append(f"| (diagnostic) port, orders read as 'scatter' like E-B4-03 | port | – | – | "
                     f"{f4(sc['bleu_ws'])} ± {sc['bleu_ws_sem']:.4f} | {f2(sc['ard_ws'])} ± {sc['ard_ws_sem']:.2f} | "
                     f"{f4(sc['bleu_bert'])} ± {sc['bleu_bert_sem']:.4f} | {f2(sc['ard_bert'])} ± {sc['ard_bert_sem']:.2f} | {sc['pages']:,} |")
    for rk in ("layoutreader-text-only-bert", "layoutreader-text-only-unilm"):
        rb, ra = REPORTED_T2[rk]
        lines.append(f"| {rk} | not released | {rb:.4f} | {ra:.2f} | not run | | | | |")
    sub = (M.get("layoutreader") or {}).get("official_script_subset")
    if sub:
        lines += ["", f"Official-script subset (decode_seq2seq.py drops the last partial batch of 32, i.e. the "
                      f"{s['pages_total'] - sub['pages']} shortest pages): LayoutReader BLEU (bert) "
                      f"{sub['bleu_bert']:.4f} on {sub['pages']:,} pages."]
    lines += ["", "## By difficulty (heuristic page BLEU bins of ReadingBank Table 1), BLEU (ws) / ARD (ws)", "",
              "| Bin | Pages | Heuristic | LayoutReader | Port (layout only) |", "| --- | --- | --- | --- | --- |"]
    for b, d in s["by_heuristic_bleu_bin"].items():
        cells = []
        for mk in ("heuristic", "layoutreader", "port-layout-only"):
            x = d.get(mk)
            cells.append("–" if not x else f"{x['bleu_ws']:.4f} / {x['ard_ws']:.2f}")
        n = (d.get("heuristic") or {}).get("pages", 0)
        lines.append(f"| {b} | {n:,} | " + " | ".join(cells) + " |")
    c = s["checks"]
    lines += ["", "## Checks", "",
              f"- Heuristic BLEU (ws) vs. the dataset's `bleu` column: max |diff| = {c['heuristic_bleu_ws_vs_dataset_bleu_column_max_abs_diff']:.2e}; column mean {c['dataset_bleu_column_mean']:.4f}.",
              f"- Words with an invalid box (dropped from model inputs, as the official loader does): {c['words_with_invalid_box']:,} of {c['words_total']:,} on {c['pages_with_invalid_box']:,} pages.",
              f"- Pages over 511 word pieces (truncated by the official model): {c['pages_over_511_word_pieces']} (max {c['max_word_pieces']}); max words per page {c['max_words']}."]
    lr = M.get("layoutreader") or {}
    if "pages_with_duplicate_pointers" in lr:
        lines.append(f"- Official model: {lr['pages_with_duplicate_pointers']:,} pages with a repeated pointer, "
                     f"{lr['pages_with_omitted_words']:,} pages with omitted words ({lr['omitted_words_total']:,} words).")
    if rt:
        parts = []
        for k in ("layoutreader", "port-layout-only"):
            if k in rt:
                parts.append(f"{k}: {rt[k]['pages']:,} pages in {rt[k]['gpu_seconds'] / 3600:.2f} GPU-h")
        if "peak_gpu_mem_gib_max" in rt:
            parts.append(f"peak GPU memory {rt['peak_gpu_mem_gib_max']:.1f} GiB")
        lines.append("- Runtime (1× A100-40GB): " + "; ".join(parts) + ".")
    open(os.path.join(a.run_dir, "table.md"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
