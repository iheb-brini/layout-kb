"""Layout stage of three more document parsers on OmniDocBench v1.5 pages (E-B6-01, part 2).

One script, three back ends; each runs in its own venv (setup_parsers.sh):
  mineru  MinerU2.5 Stage I ("Layout Detection:") via mineru-vl-utils 2.0.10, transformers back end.
          Source: mineru_vl_utils/mineru_client.py @b76a3cc0 (layout_detect L848, batch_layout_detect L861,
          _convert_bbox L151-160: bbox = [x1,y1,x2,y2] / 1000, relative to the page; the page is stretched
          to 1036x1036 before inference, prepare_for_layout L293-298). No per-box score.
  dots    dots.ocr with prompt_layout_only_en (dots_ocr/utils/prompts.py @c3084bd), HF transformers back end
          as in dots_ocr/parser.py _load_hf_model/_inference_with_hf (L62-117). Boxes are in the pixels of
          the smart_resize'd image and are mapped back as in layout_utils.post_process_cells (L146-189).
          No per-box score.
  glmocr  GLM-OCR layout stage = PP-DocLayoutV3 (transformers port) with GLM-OCR's own defaults and
          post-processing: glmocr 0.1.5 = git 0288f96, glmocr/layout/layout_detector.py process() L315-357
          and glmocr/utils/layout_postprocess_utils.py apply_layout_postprocess. 'abandon' labels are KEPT
          here (GLM-OCR drops them before the VLM, L387-388) because headers/footers are an eval class.

Writes, per page, <out>/raw/<image stem>.json:
  {"image": name, "width": W, "height": H, "parser": ..., "boxes": [{"label", "bbox": [x1,y1,x2,y2] px,
   "score" (or null), "order": i}], "raw_text": <model output, VLM back ends only>}
and appends one line per page to <out>/timings.jsonl. Pages with an existing raw JSON are skipped (resume).
"""
import argparse
import json
import math
import os
import re
import sys
import time
import traceback

from PIL import Image

DOTS_PROMPT = (
    "Please output the layout information from this PDF image, including each layout's bbox and its category. "
    "The bbox should be in the format [x1, y1, x2, y2]. The layout categories for the PDF document include "
    "['Caption', 'Footnote', 'Formula', 'List-item', 'Page-footer', 'Page-header', 'Picture', 'Section-header', "
    "'Table', 'Text', 'Title']. Do not output the corresponding text. The layout result should be in JSON format."
)  # dots_ocr/utils/prompts.py, prompt_layout_only_en, identical at c3084bd and 36d7248


def clip_box(b, W, H):
    x1, y1, x2, y2 = [float(v) for v in b]
    x1, x2 = sorted((min(max(x1, 0.0), W), min(max(x2, 0.0), W)))
    y1, y2 = sorted((min(max(y1, 0.0), H), min(max(y2, 0.0), H)))
    return None if x2 - x1 < 1 or y2 - y1 < 1 else [x1, y1, x2, y2]


# ------------------------------------------------------------------ MinerU2.5
class MinerU:
    def __init__(self, weights, batch_size):
        from mineru_vl_utils import MinerUClient
        from mineru_vl_utils.transformers_loading import load_transformers_model, load_transformers_processor
        model = load_transformers_model(weights, device_map="cuda:0")
        processor = load_transformers_processor(weights)
        self.client = MinerUClient(backend="transformers", model=model, processor=processor,
                                   batch_size=batch_size, use_tqdm=False)

    def run(self, imgs):
        res = self.client.batch_layout_detect(imgs)
        out = []
        for img, blocks in zip(imgs, res):
            W, H = img.size
            boxes = []
            for i, b in enumerate(blocks):
                x1, y1, x2, y2 = b["bbox"]
                bb = clip_box([x1 * W, y1 * H, x2 * W, y2 * H], W, H)
                if bb:
                    boxes.append({"label": b["type"], "bbox": bb, "score": None, "order": i,
                                  "angle": b.get("angle")})
            out.append({"boxes": boxes})
        return out


# ------------------------------------------------------------------ dots.ocr
def smart_resize(h, w, factor=28, min_pixels=3136, max_pixels=11289600):
    """Copy of dots_ocr/utils/image_utils.py smart_resize (L29-63, @c3084bd)."""
    r = lambda n: round(n / factor) * factor
    hb, wb = max(factor, r(h)), max(factor, r(w))
    if hb * wb > max_pixels:
        b = math.sqrt(h * w / max_pixels)
        hb = max(factor, math.floor(h / b / factor) * factor)
        wb = max(factor, math.floor(w / b / factor) * factor)
    elif hb * wb < min_pixels:
        b = math.sqrt(min_pixels / (h * w))
        hb = math.ceil(h * b / factor) * factor
        wb = math.ceil(w * b / factor) * factor
    return hb, wb


CELL_RE = re.compile(r'\{\s*"bbox"\s*:\s*\[\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*\]\s*,'
                     r'\s*"category"\s*:\s*"([^"]+)"')


class Dots:
    def __init__(self, weights, max_new_tokens, attn):
        import torch
        from transformers import AutoConfig, AutoModelForCausalLM, AutoProcessor
        self.torch = torch
        cfg = AutoConfig.from_pretrained(weights, trust_remote_code=True)
        # The vision tower reads its own attn setting (modeling_dots_vision.py L421) and silently falls
        # back to 'eager' (full seq x seq mask, OOM at high resolution) if flash_attn is missing.
        cfg.vision_config.attn_implementation = attn
        self.model = AutoModelForCausalLM.from_pretrained(
            weights, config=cfg, attn_implementation=attn, torch_dtype=torch.bfloat16,
            device_map="cuda", trust_remote_code=True).eval()
        self.processor = AutoProcessor.from_pretrained(weights, trust_remote_code=True, use_fast=True)
        self.max_new_tokens = max_new_tokens

    def run(self, imgs):
        out = []
        for orig in imgs:
            W, H = orig.size
            h, w = smart_resize(H, W)
            img = orig.resize((w, h), Image.BICUBIC) if (w, h) != (W, H) else orig
            msgs = [{"role": "user", "content": [{"type": "image", "image": img},
                                                 {"type": "text", "text": DOTS_PROMPT}]}]
            text = self.processor.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
            inputs = self.processor(text=[text], images=[img], padding=True, return_tensors="pt").to("cuda")
            with self.torch.inference_mode():
                gen = self.model.generate(**inputs, max_new_tokens=self.max_new_tokens, do_sample=False)
            resp = self.processor.batch_decode(gen[:, inputs["input_ids"].shape[1]:], skip_special_tokens=True,
                                               clean_up_tokenization_spaces=False)[0]
            n_new = int(gen.shape[1] - inputs["input_ids"].shape[1])
            parse = "json"
            try:
                cells = json.loads(resp)
                cells = [(c["bbox"], c["category"]) for c in cells]
            except Exception:
                # Truncated or malformed JSON: keep every complete {"bbox": [...], "category": "..."} element
                # (same idea as dots_ocr/utils/output_cleaner.py; the repo's layout-only path returns "" here).
                parse = "regex"
                cells = [([float(m.group(k)) for k in range(1, 5)], m.group(5)) for m in CELL_RE.finditer(resp)]
            boxes = []
            for i, (bb, cat) in enumerate(cells):
                # layout_utils.post_process_cells L175-188: x_orig = x * W / w_resized, y_orig = y * H / h_resized
                bb = clip_box([bb[0] * W / w, bb[1] * H / h, bb[2] * W / w, bb[3] * H / h], W, H)
                if bb:
                    boxes.append({"label": cat, "bbox": bb, "score": None, "order": i})
            out.append({"boxes": boxes, "raw_text": resp, "parse": parse, "new_tokens": n_new,
                        "hit_token_cap": n_new >= self.max_new_tokens, "model_input_wh": [w, h]})
        return out


# ------------------------------------------------------------------ GLM-OCR layout stage
class GlmOcrLayout:
    def __init__(self, weights):
        import torch
        from glmocr.config import GlmOcrConfig            # from_yaml: package yaml only, no env / .env
        from glmocr.layout.layout_detector import PPDocLayoutDetector   # direct import: layout/__init__ hides errors
        from glmocr.utils.layout_postprocess_utils import apply_layout_postprocess
        self.torch, self.post = torch, apply_layout_postprocess
        self.cfg = GlmOcrConfig.from_yaml().pipeline.layout
        self.cfg.model_dir = weights
        self.cfg.device = "cuda:0"
        self.det = PPDocLayoutDetector(self.cfg)
        self.det.start()

    def run(self, imgs):
        torch, cfg, det = self.torch, self.cfg, self.det
        imgs = [im.convert("RGB") for im in imgs]
        with torch.no_grad():
            inputs = {k: v.to(det._device) for k, v in det._image_processor(images=imgs, return_tensors="pt").items()}
            outputs = det._model(**inputs)
            raw = det._image_processor.post_process_object_detection(
                outputs, threshold=cfg.threshold,
                target_sizes=torch.tensor([im.size[::-1] for im in imgs], device=det._device))
        res = self.post(raw, det.id2label, [im.size for im in imgs], layout_nms=cfg.layout_nms,
                        layout_unclip_ratio=cfg.layout_unclip_ratio,
                        layout_merge_bboxes_mode=cfg.layout_merge_bboxes_mode)
        out = []
        for im, page in zip(imgs, res):
            W, H = im.size
            boxes = []
            for i, r in enumerate(page):   # already sorted by the model's order head (order_seq)
                bb = clip_box(r["coordinate"], W, H)
                if bb:
                    boxes.append({"label": r["label"], "bbox": bb, "score": float(r["score"]), "order": i})
            out.append({"boxes": boxes})
        return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--parser", required=True, choices=["mineru", "dots", "glmocr"])
    p.add_argument("--gt-json", required=True)
    p.add_argument("--images-dir", required=True)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--weights", required=True)
    p.add_argument("--batch-size", type=int, default=8)
    p.add_argument("--max-new-tokens", type=int, default=8192, help="dots only")
    p.add_argument("--attn", default="flash_attention_2", help="dots only: flash_attention_2 or sdpa")
    a = p.parse_args()

    gt = json.load(open(a.gt_json, encoding="utf-8"))
    names = [os.path.basename(s["page_info"]["image_path"]) for s in gt]
    raw_dir = os.path.join(a.out_dir, "raw")
    os.makedirs(raw_dir, exist_ok=True)
    def done_ok(n):  # resume: a page counts as done only if its raw JSON parses (quota crashes left empty files)
        f = os.path.join(raw_dir, os.path.splitext(n)[0] + ".json")
        try:
            with open(f, encoding="utf-8") as fh:
                json.load(fh)
            return True
        except (OSError, ValueError):
            return False
    todo = [n for n in names if not done_ok(n)]
    print(f"{a.parser}: {len(names)} pages, {len(names) - len(todo)} done, {len(todo)} to run", flush=True)
    if not todo:
        return

    t0 = time.time()
    if a.parser == "mineru":
        eng, bs = MinerU(a.weights, a.batch_size), a.batch_size
    elif a.parser == "dots":
        eng, bs = Dots(a.weights, a.max_new_tokens, a.attn), 1
    else:
        eng, bs = GlmOcrLayout(a.weights), a.batch_size
    print(f"model loaded in {time.time() - t0:.1f} s", flush=True)

    tlog = open(os.path.join(a.out_dir, "timings.jsonl"), "a")
    done, t_start = 0, time.time()
    for k in range(0, len(todo), bs):
        chunk = todo[k:k + bs]
        imgs = []
        for n in chunk:
            with Image.open(os.path.join(a.images_dir, n)) as im:
                imgs.append(im.convert("RGB"))
        t = time.time()
        try:
            res, status = eng.run(imgs), "success"
        except Exception as e:  # keep going; failed pages get no raw JSON and are retried on resume
            traceback.print_exc()
            res, status = None, f"error: {type(e).__name__}: {e}"[:300]
        dt = (time.time() - t) / len(chunk)
        for n, im, r in zip(chunk, imgs, res or [None] * len(chunk)):
            if r is not None:
                rec = {"image": n, "width": im.size[0], "height": im.size[1], "parser": a.parser, **r}
                tmp = os.path.join(raw_dir, ".tmp.json")
                # explicit close: a failed flush (e.g. disk quota) must raise, not leave an empty file behind
                with open(tmp, "w", encoding="utf-8") as fh:
                    json.dump(rec, fh, ensure_ascii=False)
                os.replace(tmp, os.path.join(raw_dir, os.path.splitext(n)[0] + ".json"))
            tlog.write(json.dumps({"image": n, "seconds": round(dt, 3), "status": status,
                                   "n_boxes": len(r["boxes"]) if r else None}) + "\n")
        tlog.flush()
        done += len(chunk)
        if done % 40 < bs or done == len(todo):
            el = time.time() - t_start
            print(f"{a.parser}: {done}/{len(todo)} pages, {el / done:.2f} s/page", flush=True)


if __name__ == "__main__":
    sys.exit(main())
