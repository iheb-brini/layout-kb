#!/usr/bin/env python3
"""Layout-only LayoutReader (LayoutLMv3 port, `hantian/layoutreader`) on GT boxes.

Runs in $DATA_ROOT/_envs/ro-layoutreader. Usage follows the README of
https://github.com/ppaanngggg/layoutreader (now FreeOCR-AI/layoutreader) at commit 3b46ee8, "How to use?":
    model = LayoutLMv3ForTokenClassification.from_pretrained(...)
    inputs = boxes2inputs(boxes)          # boxes: [left, top, right, bottom] in 0..1000
    inputs = prepare_inputs(inputs, model)
    logits = model(**inputs).logits.cpu().squeeze(0)
    orders = parse_logits(logits, len(boxes))
`helpers.py` (v3/) is not copied into this repository (CC BY-NC-SA 4.0); setup.sh fetches it at the
pinned commit and passes its folder here with --helpers-dir.

`orders[k]` is the input box read k-th ("gather"), as the port's own v3/eval.py reads it
(`pred_texts = [source_texts[idx] for idx in pred_index]`) and as its training labels are built
(tools.py: target_index[reading position] = source position). The prediction is
`[feed_ids[j] for j in orders]` (gather_order below).

Fixed 2026-12-18. Before, this script read `orders[i]` as the reading position of input box i
("scatter", the inverse permutation). E-B4-02 showed on ReadingBank that the scatter reading gives
BLEU 0.5405 and the gather reading 0.8169 (runs/20261217-experimenter-layoutreader-readingbank).
Rows r-0221, r-0222, r-0229, r-0230, r-0237, r-0238 came from the scatter reading and are superseded
by the re-run.

Input order: the model was trained on ReadingBank with left-to-right, top-to-bottom source order
(README tables). We feed the boxes in our `naive` order (ro_rules.py), never in GT order.
Variants:
  layoutreader         boxes as they are
  layoutreader-mirror  x mirrored (x -> 1000 - x) before the model, for right-to-left scripts
Pages with more than MAX_LEN = 510 boxes (v3/helpers.py) are skipped and counted.
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ro_rules  # noqa: E402


def norm_boxes(items, width, height, mirror):
    if not width or not height:  # fall back to the extent of the boxes
        width = max(it["bbox"][2] for it in items) or 1
        height = max(it["bbox"][3] for it in items) or 1
    out = []
    for it in items:
        x0, y0, x1, y1 = it["bbox"]
        b = [x0 / width * 1000, y0 / height * 1000, x1 / width * 1000, y1 / height * 1000]
        if mirror:
            b = [1000 - b[2], b[1], 1000 - b[0], b[3]]
        b = [int(round(min(1000, max(0, v)))) for v in b]
        if b[2] < b[0]:
            b[0], b[2] = b[2], b[0]
        if b[3] < b[1]:
            b[1], b[3] = b[3], b[1]
        out.append(b)
    return out


def gather_order(feed_ids, orders):
    """Reading order of the fed items: orders[k] is the index (into feed_ids) of the item read k-th."""
    n = len(feed_ids)
    if sorted(orders) != list(range(n)):
        raise ValueError(f"parse_logits did not return a permutation of 0..{n - 1}: {list(orders)[:20]}")
    return [feed_ids[j] for j in orders]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--pages", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--model-dir", required=True)
    p.add_argument("--helpers-dir", required=True, help="folder holding the pinned v3/helpers.py")
    p.add_argument("--variants", default="layoutreader,layoutreader-mirror")
    p.add_argument("--device", default="cuda")
    p.add_argument("--dtype", default="bfloat16", choices=["bfloat16", "float16", "float32"])
    a = p.parse_args()

    import torch
    from transformers import LayoutLMv3ForTokenClassification
    sys.path.insert(0, a.helpers_dir)
    from helpers import MAX_LEN, boxes2inputs, parse_logits, prepare_inputs  # noqa: E402

    model = LayoutLMv3ForTokenClassification.from_pretrained(a.model_dir, torch_dtype=getattr(torch, a.dtype))
    model.to(a.device).eval()
    variants = a.variants.split(",")
    n = 0
    t0 = time.time()
    with open(a.out, "w", encoding="utf-8") as fo, torch.no_grad():
        for line in open(a.pages, encoding="utf-8"):
            pg = json.loads(line)
            items = pg["items"]
            for v in variants:
                mirror = v.endswith("-mirror")
                row = {"page_id": pg["page_id"], "method": v}
                if len(items) > MAX_LEN:
                    row["skipped"] = f"over_{MAX_LEN}_boxes"
                    fo.write(json.dumps(row) + "\n")
                    continue
                feed_ids = ro_rules.order(items, "naive-rtl" if mirror else "naive")
                by_id = {it["id"]: it for it in items}
                feed = [by_id[i] for i in feed_ids]
                boxes = norm_boxes(feed, pg.get("width"), pg.get("height"), mirror)
                t = time.time()
                inputs = prepare_inputs(boxes2inputs(boxes), model)
                logits = model(**inputs).logits.cpu().squeeze(0)
                orders = parse_logits(logits, len(boxes))
                pred = gather_order(feed_ids, orders)
                row.update({"order": pred, "seconds": round(time.time() - t, 4)})
                fo.write(json.dumps(row, ensure_ascii=False) + "\n")
            n += 1
            if n % 200 == 0:
                print(f"{n} pages, {(time.time() - t0) / n:.3f} s/page", flush=True)
    print(f"LayoutReader done: {n} pages in {time.time() - t0:.1f} s -> {a.out}", flush=True)


if __name__ == "__main__":
    main()
