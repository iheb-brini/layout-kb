#!/usr/bin/env python3
"""Score E-B4-02 predictions: Average Page-level BLEU and ARD (rb_metrics.py) in two tokenisations.

Methods scored:
  heuristic          the ReadingBank `src` order (left-to-right, top-to-bottom), paper Table 2 row 1
  layoutreader       official text+layout model (decode_official.py pointer sequences)
  port-layout-only   hantian/layoutreader (infer_port.py word orders), if its file is given

Tokenisations (see rb_metrics.py): `ws` = ReadingBank words, the tokenisation of the dataset's own
`bleu` column and of the paper's heuristic row; `bert` = the official decode script's tokenisation.

`ws` for the official model: its word-piece pointers are projected onto words
(rb_metrics.word_order_from_pointers). `bert` for word-order methods: the words (valid boxes only)
in predicted order are word-pieced, cut to the reference length and detokenised, like the official
output. References: `ws` = all gold words; `bert` = gold word pieces of valid-box words, first 511.
"""
import argparse
import csv
import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rb_data  # noqa: E402
from rb_metrics import ard, detokenize, page_bleu, valid_box, word_order_from_pointers  # noqa: E402

MAX_TGT_LENGTH = 511
MAX_SRC_LENGTH = 511
BINS = [(0.0, 0.25), (0.25, 0.5), (0.5, 0.75), (0.75, 1.0)]
_TOK = None


def _init(tok_dir):
    global _TOK
    import warnings
    warnings.filterwarnings("ignore")          # nltk warns on pages with no 4-gram match (BLEU = 0)
    from transformers import BertTokenizer
    _TOK = BertTokenizer.from_pretrained(tok_dir, do_lower_case=True)


def _score_page(args):
    pg, preds = args
    words = pg["src"].split()
    ti = pg["tgt_index"]
    gold_ws = [words[i] for i in ti]
    valid = [valid_box(b) for b in pg["src_layout"]]
    pieces = [_TOK.tokenize(w) for w in words]
    src_wp, wp_word = [], []
    for i, ok in enumerate(valid):
        if ok:
            src_wp += pieces[i]
            wp_word += [i] * len(pieces[i])
    src_wp, wp_word = src_wp[:MAX_SRC_LENGTH], wp_word[:MAX_SRC_LENGTH]
    tgt_wp = [t for i in ti if valid[i] for t in pieces[i]][:MAX_TGT_LENGTH]
    ref_bert = detokenize(tgt_wp)

    def bert_from_word_order(order):
        hyp = [t for i in order if valid[i] for t in pieces[i]][:len(tgt_wp)]
        return detokenize(hyp)

    out = {"page_id": pg["page_id"], "n_words": len(words), "bleu_col": pg["bleu"]}
    orders = {"heuristic": list(range(len(words)))}
    hyp_bert = {"heuristic": bert_from_word_order(orders["heuristic"])}
    extra = {}
    if "layoutreader" in preds:
        ptr = preds["layoutreader"]["ptr"]
        toks = []
        for p in ptr:                                    # get_tokens_from_src_and_index(modifier=x-1)
            t = src_wp[min(p - 1, len(src_wp) - 1)]
            if t in ("[SEP]", "[PAD]"):                  # decode_seq2seq.py stops at these tokens
                break
            toks.append(t)
        toks = toks[:len(tgt_wp)]
        hyp_bert["layoutreader"] = " ".join(detokenize(toks)).split()
        orders["layoutreader"] = word_order_from_pointers(ptr, wp_word)
        extra["layoutreader"] = {"dup_ptr": len(ptr) - len(set(ptr)),
                                 "omitted_words": sum(valid) - len(orders["layoutreader"]),
                                 "official_skip": preds["layoutreader"]["official_skip"]}
    if "port-layout-only" in preds:
        for key, m in (("order", "port-layout-only"), ("order_scatter", "port-layout-only-scatter")):
            o = preds["port-layout-only"].get(key)
            if o is not None:
                orders[m] = o
                hyp_bert[m] = bert_from_word_order(o)
    res = {}
    for m, o in orders.items():
        hyp_ws = [words[i] for i in o]
        res[m] = {"bleu_ws": page_bleu(gold_ws, hyp_ws), "ard_ws": ard(gold_ws, hyp_ws),
                  "bleu_bert": page_bleu(ref_bert, hyp_bert[m]), "ard_bert": ard(ref_bert, hyp_bert[m]),
                  **extra.get(m, {})}
    out["res"] = res
    out["n_valid_words"] = sum(valid)
    out["n_src_wp_all"] = sum(len(pieces[i]) for i in range(len(words)) if valid[i])
    return out


def load_jsonl(path):
    d = {}
    if path and os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            d[r["page_id"]] = r
    return d


def summarize(rows, method, subset=None):
    sel = [r for r in rows if method in r["res"] and (subset is None or subset(r))]
    if not sel:
        return None
    s = {"pages": len(sel)}
    for k in ("bleu_ws", "ard_ws", "bleu_bert", "ard_bert"):
        v = np.array([r["res"][method][k] for r in sel])
        s[k] = float(v.mean())
        s[k + "_sem"] = float(v.std(ddof=1) / np.sqrt(len(v))) if len(v) > 1 else 0.0
    return s


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data-dir", required=True)
    p.add_argument("--tokenizer-dir", required=True)
    p.add_argument("--official", help="decode_official.py JSONL")
    p.add_argument("--port", help="infer_port.py JSONL")
    p.add_argument("--limit", type=int, default=0)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--per-page-csv", help="write per-page scores here")
    p.add_argument("--procs", type=int, default=8)
    a = p.parse_args()

    t0 = time.time()
    pages = rb_data.load_pages(a.data_dir, a.limit)
    off, port = load_jsonl(a.official), load_jsonl(a.port)
    if off:
        # decode_seq2seq.py sorts pages by source length (longest first) and its loop skips the last
        # partial batch of 32: those are the n % 32 shortest pages. Recomputed here from n_src_wp
        # (ties by page id; the official order of equal-length pages depends on its file order).
        ids = sorted(off, key=lambda k: (-off[k]["n_src_wp"], k))
        kept = (len(ids) // 32) * 32 if len(ids) >= 32 else len(ids)
        skip = set(ids[kept:])
        for k, r in off.items():
            r["official_skip"] = k in skip
    jobs = []
    for pg in pages:
        preds = {}
        if pg["page_id"] in off:
            preds["layoutreader"] = off[pg["page_id"]]
        if pg["page_id"] in port:
            preds["port-layout-only"] = port[pg["page_id"]]
        jobs.append((pg, preds))
    with Pool(a.procs, initializer=_init, initargs=(a.tokenizer_dir,)) as pool:
        rows = pool.map(_score_page, jobs, chunksize=200)

    methods = [m for m in ("heuristic", "layoutreader", "port-layout-only", "port-layout-only-scatter") if any(m in r["res"] for r in rows)]
    metrics = {"pages_total": len(rows), "methods": {}, "by_heuristic_bleu_bin": {}, "checks": {}}
    for m in methods:
        metrics["methods"][m] = summarize(rows, m)
    if "layoutreader" in methods:
        metrics["methods"]["layoutreader"]["official_script_subset"] = summarize(
            rows, "layoutreader", lambda r: not r["res"]["layoutreader"]["official_skip"])
        lr = [r["res"]["layoutreader"] for r in rows if "layoutreader" in r["res"]]
        metrics["methods"]["layoutreader"]["pages_with_duplicate_pointers"] = sum(x["dup_ptr"] > 0 for x in lr)
        metrics["methods"]["layoutreader"]["pages_with_omitted_words"] = sum(x["omitted_words"] > 0 for x in lr)
        metrics["methods"]["layoutreader"]["omitted_words_total"] = sum(x["omitted_words"] for x in lr)
    if port:
        metrics["methods"].setdefault("port-layout-only", {})
        metrics["methods"]["port-layout-only"]["pages_skipped_over_max_len"] = sum(1 for r in port.values() if "skipped" in r)
    for lo, hi in BINS:
        key = f"({lo:.2f}, {hi:.2f}]"
        f = (lambda r, lo=lo, hi=hi: lo < r["bleu_col"] <= hi)
        metrics["by_heuristic_bleu_bin"][key] = {m: summarize(rows, m, f) for m in methods}
    diff = np.array([abs(r["res"]["heuristic"]["bleu_ws"] - r["bleu_col"]) for r in rows])
    metrics["checks"] = {
        "heuristic_bleu_ws_vs_dataset_bleu_column_max_abs_diff": float(diff.max()),
        "dataset_bleu_column_mean": float(np.mean([r["bleu_col"] for r in rows])),
        "words_total": int(sum(r["n_words"] for r in rows)),
        "words_with_invalid_box": int(sum(r["n_words"] - r["n_valid_words"] for r in rows)),
        "pages_with_invalid_box": int(sum(r["n_words"] > r["n_valid_words"] for r in rows)),
        "pages_over_511_word_pieces": int(sum(r["n_src_wp_all"] > MAX_SRC_LENGTH for r in rows)),
        "max_word_pieces": int(max(r["n_src_wp_all"] for r in rows)),
        "max_words": int(max(r["n_words"] for r in rows)),
    }
    metrics["seconds"] = round(time.time() - t0, 1)
    os.makedirs(a.out_dir, exist_ok=True)
    with open(os.path.join(a.out_dir, "metrics_scored.json"), "w") as f:
        json.dump(metrics, f, indent=2)
    if a.per_page_csv:
        with open(a.per_page_csv, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["page_id", "method", "bleu_ws", "ard_ws", "bleu_bert", "ard_bert"])
            for r in rows:
                for m, v in r["res"].items():
                    w.writerow([r["page_id"], m, f"{v['bleu_ws']:.6f}", f"{v['ard_ws']:.4f}",
                                f"{v['bleu_bert']:.6f}", f"{v['ard_bert']:.4f}"])
    print(json.dumps(metrics, indent=1))


if __name__ == "__main__":
    main()
