#!/usr/bin/env python3
"""Run the full PaddleOCR-VL pipeline (v1) on the page images of the prepared datasets.

Runs in the E-B6-01 parser venv ($DATA_ROOT/_envs/vlm-parser-paddleocr-vl). Only the documented
PaddleOCR 3.x API is used (same calls as experiments/E-B6-01/paddleocrvl_infer.py):
    PaddleOCRVL(pipeline_version=..., layout_detection_model_dir=..., vl_rec_model_dir=..., ...)
    pipeline.predict_iter(list_of_paths);  res.save_to_json(save_path=dir)
Sources: https://github.com/PaddlePaddle/PaddleOCR/blob/v3.7.0/paddleocr/_pipelines/paddleocr_vl.py and
docs/version3.x/pipeline_usage/PaddleOCR-VL.en.md (result fields: `parsing_res_list`, "The list order
is the reading order after parsing", with `block_bbox`, `block_label`, `block_order`).

Page selection: for each pages file, at most --max-pages pages (0 = all), chosen deterministically
by the SHA-1 of "<dataset>/<page_id>" (lowest first), then split over --nshards by position.
Output: <out>/raw_json/<dataset>/<key>/*.json and <out>/timings_shard<k>.jsonl. Pages whose folder
already has a .json file are skipped, so the script resumes.
"""
import argparse
import hashlib
import json
import os
import sys
import time


def page_key(dataset, page_id):
    return hashlib.sha1(f"{dataset}/{page_id}".encode("utf-8")).hexdigest()


def select(pages_files, max_pages):
    sel = []
    for f in pages_files:
        rows = []
        for line in open(f, encoding="utf-8"):
            pg = json.loads(line)
            if pg.get("image"):
                rows.append((page_key(pg["dataset"], pg["page_id"]), pg["dataset"], pg["page_id"], pg["image"]))
        rows.sort()
        sel += rows[:max_pages] if max_pages else rows
    return sel


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--pages", nargs="+", required=True)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--vl-model-dir", required=True)
    p.add_argument("--layout-model-dir", required=True)
    p.add_argument("--pipeline-version", default="v1")
    p.add_argument("--max-pages", type=int, default=0, help="per dataset; 0 = all")
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--nshards", type=int, default=1)
    p.add_argument("--device", default="gpu:0")
    p.add_argument("--chunk", type=int, default=8)
    p.add_argument("--list-only", action="store_true", help="write the selection to <out>/selection.jsonl and stop")
    a = p.parse_args()

    sel = select(a.pages, a.max_pages)
    os.makedirs(a.out_dir, exist_ok=True)
    if a.list_only:
        with open(os.path.join(a.out_dir, "selection.jsonl"), "w", encoding="utf-8") as fo:
            for k, ds, pid, img in sel:
                fo.write(json.dumps({"key": k, "dataset": ds, "page_id": pid, "image": img}) + "\n")
        print(f"selected {len(sel)} pages")
        return
    mine = [s for i, s in enumerate(sel) if i % a.nshards == a.shard]
    todo = []
    for k, ds, pid, img in mine:
        d = os.path.join(a.out_dir, "raw_json", ds, k)
        if os.path.isdir(d) and any(f.endswith(".json") for f in os.listdir(d)):
            continue
        todo.append((k, ds, pid, img))
    print(f"shard {a.shard}/{a.nshards}: {len(mine)} pages, {len(mine) - len(todo)} done, {len(todo)} to run", flush=True)
    if not todo:
        return

    from paddleocr import PaddleOCRVL  # late import: --list-only works without the GPU stack

    pipeline = PaddleOCRVL(
        pipeline_version=a.pipeline_version,
        layout_detection_model_dir=a.layout_model_dir,
        vl_rec_model_dir=a.vl_model_dir,
        use_doc_orientation_classify=False,  # keep page geometry identical to the GT image
        use_doc_unwarping=False,
        device=a.device,
    )
    try:  # effective PaddleX pipeline config; paddleocr/_pipelines/base.py
        pipeline.export_paddlex_config_to_yaml(os.path.join(a.out_dir, f"paddlex_pipeline_config_shard{a.shard}.yaml"))
    except Exception as e:
        print(f"WARNING: could not export the PaddleX config: {e!r}", flush=True)
    tim = open(os.path.join(a.out_dir, f"timings_shard{a.shard}.jsonl"), "a", encoding="utf-8")
    t_all, done = time.time(), 0
    for i in range(0, len(todo), a.chunk):
        chunk = todo[i:i + a.chunk]
        t = time.time()
        try:
            results = list(pipeline.predict_iter([c[3] for c in chunk]))
        except Exception as e:  # fail loudly per chunk, keep going
            for k, ds, pid, img in chunk:
                tim.write(json.dumps({"key": k, "dataset": ds, "page_id": pid, "seconds": None,
                                      "status": f"failed: {e!r}"}) + "\n")
            tim.flush()
            print(f"ERROR on chunk starting {chunk[0][3]}: {e!r}", flush=True)
            continue
        if len(results) != len(chunk):
            print(f"WARNING: {len(chunk)} inputs gave {len(results)} results; pages of this chunk skipped", flush=True)
            continue
        per = (time.time() - t) / len(chunk)
        for (k, ds, pid, img), res in zip(chunk, results):
            d = os.path.join(a.out_dir, "raw_json", ds, k)
            os.makedirs(d, exist_ok=True)
            res.save_to_json(save_path=d)
            with open(os.path.join(d, "source.json"), "w", encoding="utf-8") as f:
                json.dump({"dataset": ds, "page_id": pid, "image": img}, f, ensure_ascii=False)
            tim.write(json.dumps({"key": k, "dataset": ds, "page_id": pid, "seconds": round(per, 3),
                                  "status": "success"}) + "\n")
            done += 1
        tim.flush()
        print(f"shard {a.shard}: {done}/{len(todo)} pages, {(time.time() - t_all) / max(done, 1):.2f} s/page", flush=True)
    tim.close()


if __name__ == "__main__":
    sys.exit(main())
