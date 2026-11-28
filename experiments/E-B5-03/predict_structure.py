#!/usr/bin/env python3
"""TATR table structure recognition on GloSAT ground-truth table regions ("table provided").

For every distinct (page, table box) in the --gt-tables files the page is cropped to the table box plus
--pad pixels and passed through the structure model. Pre-processing and decoding follow
table-transformer src/inference.py (structure_transform = MaxResize(1000) + Normalize;
softmax, best class per query, rescale_bboxes). The objects are turned into cells with the
repository's own src/eval.py objects_to_cells (class thresholds 0.5, src/postprocess.py), the same
function its GriTS evaluation applies to model output. No words are passed (GloSAT has no
transcriptions), so the text-based refinement steps in postprocess.py are skipped by design of that
code (refine_rows / refine_columns take the "no tokens" branch).

Output JSON: {key: {"page_id", "crop": [x0,y0,x1,y1], "objects": [...], "cells": [...]}} with all
boxes in page coordinates. key = "<page_id>|<x0>,<y0>,<x1>,<y1>" of the GT table box (rounded).
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # run with python -I
from tatr_common import add_tatr_paths, load_model


def table_key(page_id, b):
    return page_id + "|" + ",".join(str(int(round(v))) for v in b)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--config", required=True)
    ap.add_argument("--weights", required=True)
    ap.add_argument("--gt-tables", required=True, nargs="+", help="prepared gt_tables/<style>_<split>.json")
    ap.add_argument("--raw", required=True)
    ap.add_argument("--pad", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--limit-pages", type=int, default=0)
    a = ap.parse_args()

    add_tatr_paths(a.src)
    import torch
    from PIL import Image
    import eval as tatr_eval
    from inference import structure_transform, rescale_bboxes

    model, _ = load_model(a.src, a.config, a.weights, a.device)

    todo, pages = {}, []
    for path in a.gt_tables:
        for e in json.load(open(path)):
            k = table_key(e["page_id"], e["table_bbox"])
            if k not in todo:
                todo[k] = e
                if e["page_id"] not in pages:
                    pages.append(e["page_id"])
    if a.limit_pages:
        keep = set(pages[: a.limit_pages])
        todo = {k: e for k, e in todo.items() if e["page_id"] in keep}

    out, t0, n_empty = {}, time.time(), 0
    cache = {}
    with torch.no_grad():
        for k, e in todo.items():
            if e["image"] not in cache:
                cache.clear()
                cache[e["image"]] = Image.open(os.path.join(a.raw, "datasets", e["image"])).convert("RGB")
            page = cache[e["image"]]
            W, H = page.size
            tb = e["table_bbox"]
            crop = [max(0, int(tb[0] - a.pad)), max(0, int(tb[1] - a.pad)),
                    min(W, int(tb[2] + a.pad + 1)), min(H, int(tb[3] + a.pad + 1))]
            img = page.crop(crop)
            x = structure_transform(img).unsqueeze(0).to(a.device)
            outputs = model(x)
            m = outputs["pred_logits"].softmax(-1).max(-1)
            labels = m.indices[0].cpu().tolist()
            scores = m.values[0].cpu().tolist()
            boxes = rescale_bboxes(outputs["pred_boxes"][0].cpu(), img.size).tolist()
            _, cells, conf = tatr_eval.objects_to_cells(boxes, labels, scores, [],
                                                        tatr_eval.structure_class_names,
                                                        tatr_eval.structure_class_thresholds,
                                                        tatr_eval.structure_class_map)
            dx, dy = crop[0], crop[1]
            sh = lambda b: [b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy]
            objs = [{"label": tatr_eval.structure_class_names[l], "score": s, "bbox": sh(b)}
                    for l, s, b in zip(labels, scores, boxes)
                    if tatr_eval.structure_class_names[l] != "no object"]
            cells = [{"bbox": sh(list(c["bbox"])), "row_nums": sorted(c["row_nums"]),
                      "column_nums": sorted(c["column_nums"]), "header": bool(c.get("header", False)),
                      "subheader": bool(c.get("subheader", False))} for c in cells]
            n_empty += not cells
            out[k] = {"page_id": e["page_id"], "crop": crop, "objects": objs, "cells": cells}
    dt = time.time() - t0
    json.dump(out, open(a.out, "w"))
    stats = {"tables": len(todo), "tables_without_cells": n_empty, "pad": a.pad, "seconds": round(dt, 1),
             "seconds_per_table": round(dt / max(1, len(todo)), 3),
             "max_gpu_mem_gb": round(torch.cuda.max_memory_allocated() / 1e9, 2) if a.device.startswith("cuda") else None}
    json.dump(stats, open(a.out + ".stats.json", "w"), indent=1)
    print(json.dumps(stats))


if __name__ == "__main__":
    main()
