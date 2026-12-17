#!/usr/bin/env python3
"""Layout-only LayoutReader port (hantian/layoutreader @ 629be376, LayoutLMv3-large token
classification, CC BY-NC-SA 4.0) on the ReadingBank test split.

This is NOT the paper's model: it was fine-tuned by a third party (FreeOCR-AI/layoutreader, ex
ppaanngggg/layoutreader) from layoutlmv3-large on a *span-level* rebuild of ReadingBank train
(words on one line merged, tools.py; 50% of training pages with shuffled input order), and it predicts
all positions in one pass (no seq2seq decoding). Here it gets word boxes, in the src order.

Usage follows the port README "How to use?" and v3/helpers.py (fetched by setup.sh at commit 3b46ee8,
not copied into the repository): boxes2inputs-style inputs (CLS=0, UNK=3 per box, EOS=2; padding as in
helpers.DataCollator: box [0,0,0,0], id EOS, mask 0), logits -> parse_logits(logits, n).
`orders` is read as the port's own eval.py (v3/eval.py) reads it: `pred_texts = [source_texts[idx]
for idx in pred_index]`, i.e. orders[k] = the input box read k-th ("gather"). Training agrees:
tools.py sets target_index[reading position] = source position, and helpers.DataCollator uses it as
the label of input position k. experiments/E-B4-03 read it the other way round (orders[j] = reading
position of box j, "scatter"); both orders are written here (`order`, `order_scatter`) so that
score.py can show the difference. Words with an invalid box
(x1 < x0 or y1 < y0) are dropped, as the official loader does. MAX_LEN = 510 boxes; longer pages
would be skipped and counted (ReadingBank test has at most 502 words per page).
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rb_data  # noqa: E402
from rb_metrics import valid_box  # noqa: E402


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data-dir", required=True)
    p.add_argument("--model-dir", required=True)
    p.add_argument("--helpers-dir", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--limit", type=int, default=0)
    p.add_argument("--batch-size", type=int, default=32)
    p.add_argument("--dtype", default="float32", choices=["float32", "bfloat16", "float16"])
    p.add_argument("--threads", type=int, default=8)
    a = p.parse_args()

    import torch
    from transformers import LayoutLMv3ForTokenClassification
    torch.set_num_threads(a.threads)
    sys.path.insert(0, a.helpers_dir)
    from helpers import MAX_LEN, CLS_TOKEN_ID, UNK_TOKEN_ID, EOS_TOKEN_ID, parse_logits

    model = LayoutLMv3ForTokenClassification.from_pretrained(a.model_dir, torch_dtype=getattr(torch, a.dtype))
    model.to("cuda").eval()
    pages = rb_data.load_pages(a.data_dir, a.limit, columns=["src_layout"])
    feeds = []
    for pg in pages:
        keep = [i for i, b in enumerate(pg["src_layout"]) if valid_box(b)]
        feeds.append((pg["page_id"], keep, [pg["src_layout"][i] for i in keep]))
    order = sorted(range(len(feeds)), key=lambda k: -len(feeds[k][1]))   # length buckets -> less padding
    t0 = time.time()
    n_skip = 0
    with open(a.out, "w", encoding="utf-8") as fo, torch.no_grad():
        for b0 in range(0, len(order), a.batch_size):
            chunk = [feeds[k] for k in order[b0:b0 + a.batch_size]]
            run = [c for c in chunk if len(c[1]) <= MAX_LEN]
            for c in chunk:
                if len(c[1]) > MAX_LEN:
                    n_skip += 1
                    fo.write(json.dumps({"page_id": c[0], "skipped": f"over_{MAX_LEN}_boxes"}) + "\n")
            if not run:
                continue
            L = max(len(c[1]) for c in run) + 2
            bbox, ids, mask = [], [], []
            for _, keep, boxes in run:
                m = len(boxes)
                bbox.append([[0, 0, 0, 0]] + boxes + [[0, 0, 0, 0]] * (L - m - 1))
                ids.append([CLS_TOKEN_ID] + [UNK_TOKEN_ID] * m + [EOS_TOKEN_ID] * (L - m - 1))
                mask.append([1] * (m + 2) + [0] * (L - m - 2))
            inputs = {"bbox": torch.tensor(bbox, device="cuda"), "input_ids": torch.tensor(ids, device="cuda"),
                      "attention_mask": torch.tensor(mask, device="cuda")}
            logits = model(**inputs).logits.float().cpu()
            for (pid, keep, boxes), lg in zip(run, logits):
                orders = parse_logits(lg, len(boxes))          # a permutation of 0..n-1
                gather = [keep[j] for j in orders]
                scatter = [keep[j] for j in sorted(range(len(keep)), key=lambda j: (orders[j], j))]
                fo.write(json.dumps({"page_id": pid, "order": gather, "order_scatter": scatter}) + "\n")
            done = min(b0 + a.batch_size, len(order))
            if (b0 // a.batch_size + 1) % 50 == 0 or done == len(order):
                el = time.time() - t0
                print(f"{done}/{len(order)} pages, {el:.0f} s, {el / done:.4f} s/page, peak mem "
                      f"{torch.cuda.max_memory_allocated() / 2**30:.2f} GiB", flush=True)
    print(f"port done: {len(order)} pages ({n_skip} skipped) in {time.time() - t0:.1f} s -> {a.out}", flush=True)


if __name__ == "__main__":
    main()
