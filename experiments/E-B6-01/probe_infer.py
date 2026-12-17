"""Run one VLM parser over the probe pages, one page at a time, and record layout, time and VRAM per page.

No ground truth: nothing is scored. Reuses the pack's inference code:
  paddleocrvl  PaddleOCRVL pipeline v1 with the same constructor settings as paddleocrvl_infer.py (full
               pipeline: PP-DocLayoutV2 layout + reading order, then PaddleOCR-VL-0.9B on each block).
  mineru       parsers_infer.MinerU   (MinerU2.5 Stage I, "Layout Detection:")
  dots         parsers_infer.Dots     (dots.ocr, prompt_layout_only_en)
  glmocr       parsers_infer.GlmOcrLayout (GLM-OCR layout stage = PP-DocLayoutV3 + GLM-OCR post-processing)
Batch size is 1 for every parser, so the time and the VRAM peak belong to one page.

Per page it writes <out>/<stem>.json:
  {"image", "category", "width", "height", "parser", "status", "seconds", "peak_vram_mib",
   "torch_peak_alloc_mib", "reading_order": true/false, "boxes": [{"label", "bbox": [x1,y1,x2,y2] px,
   "score" (or null), "order" (reading-order rank or null)}], ...parser extras}
PaddleOCR-VL's own JSON and Markdown go to <out>/raw/<stem>/. Pages with a valid JSON are skipped (resume).

peak_vram_mib: highest GPU memory used by THIS process (nvidia-smi --query-compute-apps, sampled every
~0.1 s by a thread) while the page ran. It includes the CUDA context, the weights and the allocator cache.
"""
import argparse
import csv
import json
import os
import subprocess
import sys
import threading
import time
import traceback

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


class VramSampler(threading.Thread):
    """Samples this process's GPU memory (MiB) on one physical GPU; peak() since the last reset()."""

    def __init__(self, gpu_index, period=0.1):
        super().__init__(daemon=True)
        self.gpu, self.period, self.pid = str(gpu_index), period, os.getpid()
        self._peak, self._overall, self._stop = 0, 0, threading.Event()

    def sample(self):
        try:
            out = subprocess.run(["nvidia-smi", "-i", self.gpu, "--query-compute-apps=pid,used_memory",
                                  "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=10).stdout
        except Exception:
            return 0
        used = 0
        for line in out.splitlines():
            parts = [p.strip() for p in line.split(",")]
            if len(parts) == 2 and parts[0] == str(self.pid) and parts[1].isdigit():
                used += int(parts[1])
        return used

    def run(self):
        while not self._stop.is_set():
            u = self.sample()
            self._peak, self._overall = max(self._peak, u), max(self._overall, u)
            time.sleep(self.period)

    def reset(self):
        self._peak = self.sample()

    def peak(self):
        self._peak = max(self._peak, self.sample())
        return self._peak

    def stop(self):
        self._stop.set()


# ------------------------------------------------------------------ PaddleOCR-VL
class PaddleVL:
    def __init__(self, vl_dir, layout_dir, raw_dir):
        from paddleocr import PaddleOCRVL
        # same settings as paddleocrvl_infer.py (pipeline v1, no orientation / unwarping, default thresholds)
        self.pipe = PaddleOCRVL(pipeline_version="v1", layout_detection_model_dir=layout_dir,
                                vl_rec_model_dir=vl_dir, use_doc_orientation_classify=False,
                                use_doc_unwarping=False, device="gpu:0")
        self.raw_dir = raw_dir

    def run_path(self, path):
        res = list(self.pipe.predict_iter([path]))
        assert len(res) == 1, f"{len(res)} results for one page"
        res = res[0]
        stem = os.path.splitext(os.path.basename(path))[0]
        jd, md = os.path.join(self.raw_dir, stem), os.path.join(self.raw_dir, stem, "md")
        os.makedirs(md, exist_ok=True)
        res.save_to_json(save_path=jd)       # documented API, as in paddleocrvl_infer.py
        res.save_to_markdown(save_path=md)
        js = [f for f in os.listdir(jd) if f.endswith(".json")]
        r = json.load(open(os.path.join(jd, js[0]), encoding="utf-8"))
        r = r.get("res", r)
        lay = (r.get("layout_det_res") or {}).get("boxes") or []
        blocks = r.get("parsing_res_list") or []
        # Reading order: parsing_res_list blocks carry block_order (None for blocks outside the reading
        # order, e.g. headers). Match each layout box to its block by identical bbox, else leave null.
        key = lambda b: tuple(int(round(v)) for v in b)
        order_by_box = {}
        for b in blocks:
            bb = b.get("block_bbox")
            if bb is not None:
                order_by_box[key(bb)] = b.get("block_order")
        boxes = []
        for b in lay:
            bb = [float(v) for v in b["coordinate"]]
            boxes.append({"label": b["label"], "bbox": bb, "score": float(b.get("score", 0)),
                          "order": order_by_box.get(key(bb))})
        n_matched = sum(1 for b in boxes if key(b["bbox"]) in order_by_box)
        return {"boxes": boxes, "n_parsing_blocks": len(blocks), "n_boxes_matched_to_blocks": n_matched,
                "blocks": [{"label": b.get("block_label"), "bbox": b.get("block_bbox"), "order": b.get("block_order"),
                            "content": (b.get("block_content") or "")[:2000]} for b in blocks]}


def load_engine(a):
    if a.parser == "paddleocrvl":
        return PaddleVL(a.vl_model_dir, a.layout_model_dir, os.path.join(a.out_dir, "raw"))
    import parsers_infer as P
    if a.parser == "mineru":
        return P.MinerU(a.weights, 1)
    if a.parser == "dots":
        return P.Dots(a.weights, a.max_new_tokens, a.attn)
    return P.GlmOcrLayout(a.weights)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--parser", required=True, choices=["paddleocrvl", "mineru", "dots", "glmocr"])
    p.add_argument("--manifest", required=True, help="probe/manifest.csv")
    p.add_argument("--pages-dir", required=True, help="probe/ (manifest 'file' paths are relative to it)")
    p.add_argument("--out-dir", required=True)
    p.add_argument("--gpu-index", required=True, help="physical GPU index, for the VRAM sampler")
    p.add_argument("--pages", default="", help="space-separated page stems (default: all manifest pages)")
    p.add_argument("--weights", default="")
    p.add_argument("--vl-model-dir", default="")
    p.add_argument("--layout-model-dir", default="")
    p.add_argument("--max-new-tokens", type=int, default=8192)
    p.add_argument("--attn", default="flash_attention_2")
    a = p.parse_args()

    rows = list(csv.DictReader(open(a.manifest, encoding="utf-8")))
    pages = [(os.path.join(a.pages_dir, r["file"]), r["category"]) for r in rows]
    if a.pages.strip():
        want = a.pages.split()
        by = {os.path.splitext(os.path.basename(f))[0]: (f, c) for f, c in pages}
        missing = [w for w in want if w not in by]
        if missing:
            sys.exit(f"unknown page stems: {missing}")
        pages = [by[w] for w in want]
    os.makedirs(a.out_dir, exist_ok=True)

    def done_ok(stem):
        try:
            return json.load(open(os.path.join(a.out_dir, stem + ".json"), encoding="utf-8"))["status"] == "ok"
        except (OSError, ValueError, KeyError):
            return False

    todo = [(f, c) for f, c in pages if not done_ok(os.path.splitext(os.path.basename(f))[0])]
    print(f"{a.parser}: {len(pages)} pages, {len(pages) - len(todo)} done, {len(todo)} to run", flush=True)
    if not todo:
        return 0

    torch = None
    if a.parser != "paddleocrvl":
        import torch
    sampler = VramSampler(a.gpu_index)
    sampler.start()
    t0 = time.time()
    eng = load_engine(a)
    load_s = time.time() - t0
    print(f"model loaded in {load_s:.1f} s, process VRAM {sampler.peak()} MiB", flush=True)
    with open(os.path.join(a.out_dir, "load.json"), "w") as fh:
        json.dump({"parser": a.parser, "load_seconds": round(load_s, 2), "vram_after_load_mib": sampler.peak()}, fh)

    for i, (path, cat) in enumerate(todo, 1):
        stem = os.path.splitext(os.path.basename(path))[0]
        with Image.open(path) as im:
            img = im.convert("RGB")
        W, H = img.size
        if torch is not None:
            torch.cuda.synchronize()
            torch.cuda.reset_peak_memory_stats()
        sampler.reset()
        t = time.time()
        try:
            r = eng.run_path(path) if a.parser == "paddleocrvl" else eng.run([img])[0]
            status, err = "ok", None
        except Exception as e:
            traceback.print_exc()
            r, status, err = {"boxes": []}, "failed", f"{type(e).__name__}: {e}"[:500]
            if torch is not None:
                torch.cuda.empty_cache()
        if torch is not None:
            torch.cuda.synchronize()
        dt = time.time() - t
        rec = {"image": os.path.basename(path), "category": cat, "width": W, "height": H, "parser": a.parser,
               "status": status, "error": err, "seconds": round(dt, 3), "peak_vram_mib": sampler.peak(),
               "torch_peak_alloc_mib": round(torch.cuda.max_memory_allocated() / 2**20) if torch is not None else None,
               "reading_order": any(b.get("order") is not None for b in r["boxes"]), **r}
        tmp = os.path.join(a.out_dir, ".tmp.json")
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(rec, fh, ensure_ascii=False)
        os.replace(tmp, os.path.join(a.out_dir, stem + ".json"))
        print(f"{a.parser} {i}/{len(todo)} {stem}: {status}, {len(r['boxes'])} boxes, {dt:.1f} s, "
              f"{rec['peak_vram_mib']} MiB", flush=True)
    sampler.stop()
    print(f"{a.parser}: finished in {time.time() - t0:.1f} s (overall process VRAM peak {sampler._overall} MiB)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
