"""E-B6-02 inference: one grounding prompt per page with Qwen2.5-VL-7B-Instruct or InternVL3-8B (HF transformers, bf16,
greedy). Writes one raw record per page; parsing is done later (parse_vlm.py), so nothing is lost when a format breaks.

  python vlm_infer.py --model qwen|internvl --weights DIR --pages pages.tsv --out-dir OUT [--batch-size 4]

pages.tsv: two tab-separated columns, stem and image path (no header). Pages with OUT/raw/<stem>.json are skipped
(resume). Each record: stem, image, width, height (PIL size, no EXIF rotation: the OmniDocBench GT frame), model,
prompt_id, output (raw decoded text), n_new_tokens, hit_token_cap, input_width/input_height (Qwen: resized model
input = image_grid_thw * 14; InternVL: number of 448 tiles), seconds (batch wall time / batch size), batch_size.

Model loading and pre-processing follow the model cards at the pinned revisions (see README "Models"):
  Qwen2.5-VL  Qwen2_5_VLForConditionalGeneration + AutoProcessor + qwen_vl_utils.process_vision_info; min/max_pixels
              per image in the message; left padding for batches.
  InternVL3   AutoModel(trust_remote_code) + the card's build_transform / dynamic_preprocess / load_image
              (448 tiles, max_num 12, thumbnail); model.batch_chat for batches, model.chat for one page.
"""
import argparse
import json
import os
import sys
import time
import traceback

import torch
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prompts import INTERNVL_PROMPT, PROMPT_ID, QWEN_PROMPT, QWEN_SYSTEM  # noqa: E402


# ----------------------------------------------------------------------------- Qwen2.5-VL
class Qwen:
    def __init__(self, a):
        from transformers import AutoProcessor, Qwen2_5_VLForConditionalGeneration
        self.model = Qwen2_5_VLForConditionalGeneration.from_pretrained(
            a.weights, torch_dtype=torch.bfloat16, attn_implementation=a.attn, device_map="cuda").eval()
        self.processor = AutoProcessor.from_pretrained(a.weights)
        self.processor.tokenizer.padding_side = "left"
        self.a = a

    def run(self, images):
        from qwen_vl_utils import process_vision_info
        texts, msgs = [], []
        for im in images:
            m = [{"role": "system", "content": QWEN_SYSTEM},
                 {"role": "user", "content": [{"type": "text", "text": QWEN_PROMPT},
                                              {"type": "image", "image": im, "min_pixels": self.a.min_pixels,
                                               "max_pixels": self.a.max_pixels}]}]
            texts.append(self.processor.apply_chat_template(m, tokenize=False, add_generation_prompt=True))
            msgs.append(m)
        image_inputs, _ = process_vision_info(msgs)
        inputs = self.processor(text=texts, images=image_inputs, padding=True, return_tensors="pt").to("cuda")
        with torch.inference_mode():
            out = self.model.generate(**inputs, max_new_tokens=self.a.max_new_tokens, do_sample=False,
                                      temperature=None, top_p=None, top_k=None)
        gen = out[:, inputs.input_ids.shape[1]:]
        pad = self.processor.tokenizer.pad_token_id
        res = []
        for i in range(len(images)):
            ids = gen[i]
            n = int((ids != pad).sum())
            txt = self.processor.decode(ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)
            t, h, w = [int(v) for v in inputs["image_grid_thw"][i]]
            res.append({"output": txt, "n_new_tokens": n, "input_width": w * 14, "input_height": h * 14})
        return res


# ----------------------------------------------------------------------------- InternVL3 (model card code)
IMAGENET_MEAN = (0.485, 0.456, 0.406)
IMAGENET_STD = (0.229, 0.224, 0.225)


def build_transform(input_size):
    import torchvision.transforms as T
    from torchvision.transforms.functional import InterpolationMode
    return T.Compose([
        T.Lambda(lambda img: img.convert("RGB") if img.mode != "RGB" else img),
        T.Resize((input_size, input_size), interpolation=InterpolationMode.BICUBIC),
        T.ToTensor(),
        T.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD)])


def find_closest_aspect_ratio(aspect_ratio, target_ratios, width, height, image_size):
    best_ratio_diff = float("inf")
    best_ratio = (1, 1)
    area = width * height
    for ratio in target_ratios:
        target_aspect_ratio = ratio[0] / ratio[1]
        ratio_diff = abs(aspect_ratio - target_aspect_ratio)
        if ratio_diff < best_ratio_diff:
            best_ratio_diff = ratio_diff
            best_ratio = ratio
        elif ratio_diff == best_ratio_diff:
            if area > 0.5 * image_size * image_size * ratio[0] * ratio[1]:
                best_ratio = ratio
    return best_ratio


def dynamic_preprocess(image, min_num=1, max_num=12, image_size=448, use_thumbnail=False):
    orig_width, orig_height = image.size
    aspect_ratio = orig_width / orig_height
    target_ratios = set(
        (i, j) for n in range(min_num, max_num + 1) for i in range(1, n + 1) for j in range(1, n + 1) if
        i * j <= max_num and i * j >= min_num)
    target_ratios = sorted(target_ratios, key=lambda x: x[0] * x[1])
    target_aspect_ratio = find_closest_aspect_ratio(aspect_ratio, target_ratios, orig_width, orig_height, image_size)
    target_width = image_size * target_aspect_ratio[0]
    target_height = image_size * target_aspect_ratio[1]
    blocks = target_aspect_ratio[0] * target_aspect_ratio[1]
    resized_img = image.resize((target_width, target_height))
    processed_images = []
    for i in range(blocks):
        box = ((i % (target_width // image_size)) * image_size, (i // (target_width // image_size)) * image_size,
               ((i % (target_width // image_size)) + 1) * image_size, ((i // (target_width // image_size)) + 1) * image_size)
        processed_images.append(resized_img.crop(box))
    assert len(processed_images) == blocks
    if use_thumbnail and len(processed_images) != 1:
        processed_images.append(image.resize((image_size, image_size)))
    return processed_images


def load_image(image, input_size=448, max_num=12):
    transform = build_transform(input_size=input_size)
    images = dynamic_preprocess(image, image_size=input_size, use_thumbnail=True, max_num=max_num)
    return torch.stack([transform(im) for im in images])


class InternVL:
    def __init__(self, a):
        from transformers import AutoModel, AutoTokenizer
        self.model = AutoModel.from_pretrained(
            a.weights, torch_dtype=torch.bfloat16, low_cpu_mem_usage=True, use_flash_attn=(a.attn == "flash_attention_2"),
            trust_remote_code=True).eval().cuda()
        self.tok = AutoTokenizer.from_pretrained(a.weights, trust_remote_code=True, use_fast=False)
        self.a = a

    def run(self, images):
        pvs = [load_image(im, max_num=self.a.max_num) for im in images]
        n_patches = [p.shape[0] for p in pvs]
        pv = torch.cat(pvs).to(torch.bfloat16).cuda()
        gc = dict(max_new_tokens=self.a.max_new_tokens, do_sample=False)
        with torch.inference_mode():
            if len(images) == 1:
                outs = [self.model.chat(self.tok, pv, INTERNVL_PROMPT, gc)]
            else:
                outs = self.model.batch_chat(self.tok, pv, num_patches_list=n_patches,
                                             questions=[INTERNVL_PROMPT] * len(images), generation_config=gc)
        res = []
        for o, n in zip(outs, n_patches):
            # chat() returns the decoded answer only; count its tokens again (end-of-turn token not included)
            nt = len(self.tok(o, add_special_tokens=False).input_ids)
            res.append({"output": o, "n_new_tokens": nt, "input_width": n, "input_height": None})
        return res


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", required=True, choices=["qwen", "internvl"])
    p.add_argument("--weights", required=True)
    p.add_argument("--pages", required=True, help="TSV: stem<TAB>image path")
    p.add_argument("--out-dir", required=True)
    p.add_argument("--batch-size", type=int, default=1)
    p.add_argument("--max-new-tokens", type=int, default=4096)
    p.add_argument("--attn", default="sdpa")
    p.add_argument("--min-pixels", type=int, default=512 * 28 * 28)
    p.add_argument("--max-pixels", type=int, default=2048 * 28 * 28)
    p.add_argument("--max-num", type=int, default=12)
    p.add_argument("--limit", type=int, default=0)
    a = p.parse_args()

    raw_dir = os.path.join(a.out_dir, "raw")
    os.makedirs(raw_dir, exist_ok=True)
    pages = [l.rstrip("\n").split("\t") for l in open(a.pages, encoding="utf-8") if l.strip()]
    if a.limit:
        pages = pages[:a.limit]
    todo = [(s, f) for s, f in pages if not os.path.exists(os.path.join(raw_dir, s + ".json"))]
    print(f"[{a.model}] {len(pages)} pages, {len(pages) - len(todo)} already done, {len(todo)} to run", flush=True)
    if not todo:
        return
    t0 = time.time()
    M = (Qwen if a.model == "qwen" else InternVL)(a)
    print(f"[{a.model}] model loaded in {time.time() - t0:.1f} s; GPU mem allocated "
          f"{torch.cuda.memory_allocated() / 2**20:.0f} MiB", flush=True)
    tim = open(os.path.join(a.out_dir, "timings.jsonl"), "a", encoding="utf-8")

    def write(stem, path, im, r, secs, bs):
        rec = {"stem": stem, "image": os.path.basename(path), "width": im.size[0], "height": im.size[1],
               "model": a.model, "prompt_id": PROMPT_ID, **r, "max_new_tokens": a.max_new_tokens,
               "hit_token_cap": r.get("n_new_tokens", 0) >= a.max_new_tokens - 1, "seconds": round(secs, 3),
               "batch_size": bs}
        tmp = os.path.join(raw_dir, stem + ".json.tmp")
        json.dump(rec, open(tmp, "w", encoding="utf-8"), ensure_ascii=False)
        os.replace(tmp, os.path.join(raw_dir, stem + ".json"))
        tim.write(json.dumps({"stem": stem, "seconds": rec["seconds"], "n_new_tokens": rec.get("n_new_tokens"),
                              "status": "error" if r.get("error") else "success", "batch_size": bs,
                              "peak_mem_mib": round(torch.cuda.max_memory_reserved() / 2**20)}) + "\n")
        tim.flush()

    done = 0
    for i in range(0, len(todo), a.batch_size):
        chunk = todo[i:i + a.batch_size]
        ims = [Image.open(f).convert("RGB") for _, f in chunk]
        t = time.time()
        try:
            res = M.run(ims)
            secs = (time.time() - t) / len(chunk)
            for (s, f), im, r in zip(chunk, ims, res):
                write(s, f, im, r, secs, len(chunk))
        except Exception as e:  # OOM or a model error: retry the pages one by one, record failures
            torch.cuda.empty_cache()
            print(f"[{a.model}] batch failed ({type(e).__name__}: {e}); retrying one by one", flush=True)
            for (s, f), im in zip(chunk, ims):
                t = time.time()
                try:
                    r = M.run([im])[0]
                except Exception as e2:
                    torch.cuda.empty_cache()
                    traceback.print_exc()
                    r = {"output": "", "error": f"{type(e2).__name__}: {e2}"[:500], "n_new_tokens": 0,
                         "input_width": None, "input_height": None}
                write(s, f, im, r, time.time() - t, 1)
        done += len(chunk)
        el = time.time() - t0
        print(f"[{a.model}] {done}/{len(todo)} pages, last batch {time.time() - t:.1f} s, elapsed {el / 60:.1f} min",
              flush=True)


if __name__ == "__main__":
    main()
