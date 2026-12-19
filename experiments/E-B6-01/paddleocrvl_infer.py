"""Run PaddleOCR-VL (pipeline v1) over the OmniDocBench page images.

Runs in the parser venv ($DATA_ROOT/_envs/vlm-parser-paddleocr-vl).
Uses only the documented PaddleOCR 3.x API:
  PaddleOCRVL(pipeline_version=..., layout_detection_model_dir=..., vl_rec_model_dir=..., ...)
  pipeline.predict_iter(list_of_paths, ...)
  res.save_to_json(save_path=...), res.save_to_markdown(save_path=...)
Source: https://github.com/PaddlePaddle/PaddleOCR/blob/v3.7.0/paddleocr/_pipelines/paddleocr_vl.py
and https://github.com/PaddlePaddle/PaddleOCR/blob/main/docs/version3.x/pipeline_usage/PaddleOCR-VL.en.md (section 2.2).

Per page it writes
  <out>/raw_json/<stem>/*.json   the pipeline's own JSON (holds layout_det_res and parsing_res_list)
  <out>/md_raw/<stem>/*.md       the pipeline's own Markdown (for the end-to-end score)
  <out>/timings.jsonl            one line per page: image, seconds, status
Pages whose raw_json folder already holds a .json file are skipped, so the script can be resumed.
--layout-only (added 2026-12-19 for the PaddleOCR-VL-1.5 layout scoring) runs only the layout stage and
writes raw_json/<stem>/<stem>_res.json with input_path and layout_det_res, no Markdown; without the flag
the script behaves as before.
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--gt-json", required=True, help="OmniDocBench.json; gives the page list and order")
    p.add_argument("--images-dir", required=True)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--vl-model-dir", required=True)
    p.add_argument("--layout-model-dir", required=True)
    p.add_argument("--pipeline-version", default="v1")
    p.add_argument("--layout-threshold", type=float, default=None,
                   help="None keeps the pipeline default (per-class thresholds in PaddleX PaddleOCR-VL.yaml)")
    p.add_argument("--device", default="gpu:0")
    p.add_argument("--limit", type=int, default=0, help="0 = all pages")
    p.add_argument("--chunk", type=int, default=16, help="pages handed to predict_iter per call")
    p.add_argument("--layout-only", action="store_true",
                   help="run only the pipeline's own layout model (no VLM stage, no Markdown); see layout_only_chunk")
    return p.parse_args()


def layout_only_chunk(pipeline, paths, layout_threshold):
    """Layout stage alone, called the way the PaddleX pipeline calls it (paddlex 3.7.2,
    inference/pipelines/paddleocr_vl/pipeline.py, predict -> _process_cv): the pipeline's own
    layout_det_model (built from the pipeline config: model, threshold, NMS, unclip, merge modes),
    on images read by the pipeline's own ReadImage(format="BGR"), with layout_shape_mode="auto" and
    filter_overlap_boxes=False. The pipeline stores that output unchanged as layout_det_res (its
    overlap filter works on a deep copy), so the boxes equal the full pipeline's layout_det_res.
    Returns one dict per page in the shape save_to_json writes: {"res": {"input_path", "layout_det_res"}}."""
    inner = getattr(pipeline.paddlex_pipeline, "_pipeline", pipeline.paddlex_pipeline)  # AutoParallel wrapper
    imgs = inner.img_reader(paths)
    outs = list(inner.layout_det_model(
        imgs, threshold=layout_threshold, layout_nms=None, layout_unclip_ratio=None,
        layout_merge_bboxes_mode=None, layout_shape_mode="auto", filter_overlap_boxes=False))
    return [{"res": {"input_path": p, "page_index": None, "layout_det_res": o.json["res"]}}
            for p, o in zip(paths, outs)]


def main():
    a = parse_args()
    out = Path(a.out_dir)
    (out / "raw_json").mkdir(parents=True, exist_ok=True)
    (out / "md_raw").mkdir(parents=True, exist_ok=True)

    with open(a.gt_json, "r", encoding="utf-8") as f:
        gt = json.load(f)
    names = [os.path.basename(s["page_info"]["image_path"]) for s in gt]
    if a.limit > 0:
        names = names[: a.limit]
    missing = [n for n in names if not (Path(a.images_dir) / n).is_file()]
    if missing:
        sys.exit(f"ERROR: {len(missing)} page images listed in the GT are missing, first: {missing[:3]}")

    todo = []
    for n in names:
        stem = os.path.splitext(n)[0]
        d = out / "raw_json" / stem
        if d.is_dir() and any(d.glob("*.json")):
            continue
        todo.append(n)
    print(f"pages in list: {len(names)}; already done: {len(names) - len(todo)}; to run: {len(todo)}", flush=True)
    if not todo:
        return

    from paddleocr import PaddleOCRVL  # imported late so --help works without the GPU stack

    kwargs = dict(
        pipeline_version=a.pipeline_version,
        layout_detection_model_dir=a.layout_model_dir,
        vl_rec_model_dir=a.vl_model_dir,
        use_doc_orientation_classify=False,  # keep page geometry identical to the GT image
        use_doc_unwarping=False,
        device=a.device,
    )
    if a.layout_threshold is not None:
        kwargs["layout_threshold"] = a.layout_threshold
    t0 = time.time()
    pipeline = PaddleOCRVL(**kwargs)
    print(f"pipeline ready in {time.time() - t0:.1f} s", flush=True)
    try:  # effective PaddleX pipeline config (thresholds, model dirs); paddleocr/_pipelines/base.py
        pipeline.export_paddlex_config_to_yaml(str(out / "paddlex_pipeline_config.yaml"))
    except Exception as e:
        print(f"WARNING: could not export the PaddleX config: {e!r}", flush=True)

    tim = open(out / "timings.jsonl", "a", encoding="utf-8")
    done = 0
    t_all = time.time()
    for i in range(0, len(todo), a.chunk):
        chunk = todo[i : i + a.chunk]
        paths = [str(Path(a.images_dir) / n) for n in chunk]
        t_chunk = time.time()
        if a.layout_only:
            try:
                results = layout_only_chunk(pipeline, paths, a.layout_threshold)
            except Exception as e:
                for n in chunk:
                    tim.write(json.dumps({"image": n, "seconds": None, "status": f"failed: {e!r}"}) + "\n")
                tim.flush()
                print(f"ERROR on chunk starting {chunk[0]}: {e!r}", flush=True)
                continue
            per_page = (time.time() - t_chunk) / max(len(chunk), 1)
            for n, res in zip(chunk, results):
                stem = os.path.splitext(n)[0]
                jd = out / "raw_json" / stem
                jd.mkdir(parents=True, exist_ok=True)
                with open(jd / f"{stem}_res.json", "w", encoding="utf-8") as f:
                    json.dump(res, f, ensure_ascii=False)
                tim.write(json.dumps({"image": n, "seconds": round(per_page, 3), "status": "success"}) + "\n")
                done += 1
            tim.flush()
            print(f"{done}/{len(todo)} pages, {(time.time() - t_all) / done:.2f} s/page", flush=True)
            continue
        try:
            results = list(pipeline.predict_iter(paths))
        except Exception as e:  # fail loudly per chunk, keep going
            for n in chunk:
                tim.write(json.dumps({"image": n, "seconds": None, "status": f"failed: {e!r}"}) + "\n")
            tim.flush()
            print(f"ERROR on chunk starting {chunk[0]}: {e!r}", flush=True)
            continue
        if len(results) != len(chunk):
            print(f"WARNING: {len(chunk)} inputs gave {len(results)} results", flush=True)
        per_page = (time.time() - t_chunk) / max(len(chunk), 1)
        for n, res in zip(chunk, results):
            # Name outputs after the result's own input_path when available (PaddleX results are
            # dict-like; UNVERIFIED that the key is always set), else after the input order.
            # convert_to_omnidocbench.py re-checks input_path against the folder name.
            try:
                ip = res.get("input_path")
            except Exception:
                ip = None
            if ip:
                n = os.path.basename(str(ip))
            stem = os.path.splitext(n)[0]
            jd = out / "raw_json" / stem
            md = out / "md_raw" / stem
            jd.mkdir(parents=True, exist_ok=True)
            md.mkdir(parents=True, exist_ok=True)
            res.save_to_json(save_path=str(jd))
            res.save_to_markdown(save_path=str(md))
            tim.write(json.dumps({"image": n, "seconds": round(per_page, 3), "status": "success"}) + "\n")
            done += 1
        tim.flush()
        el = time.time() - t_all
        print(f"{done}/{len(todo)} pages, {el / done:.2f} s/page", flush=True)
    tim.close()
    print(f"inference finished: {done} pages in {time.time() - t_all:.1f} s", flush=True)


if __name__ == "__main__":
    main()
