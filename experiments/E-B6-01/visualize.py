"""Draw GT (green) and PaddleOCR-VL layout boxes (red, after class mapping) on a few pages.

Runs in the toolkit venv (Pillow). Picks the first page (GT order) of N different data_source
values among pages that have a prediction, so the examples are deterministic and varied.
Images are downscaled to at most --max-side px and saved as JPEG to keep the run folder small.
"""
import argparse
import json
import os

from PIL import Image, ImageDraw, ImageFont


def bbox(poly):
    xs, ys = poly[0::2], poly[1::2]
    return [min(xs), min(ys), max(xs), max(ys)]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--gt-json", required=True)
    p.add_argument("--pred-json", required=True, help="output of convert_to_omnidocbench.py")
    p.add_argument("--layout-config", required=True, help="filled layout_detection.yaml (for gt_cat_mapping)")
    p.add_argument("--images-dir", required=True)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--n", type=int, default=3)
    p.add_argument("--max-side", type=int, default=1400)
    a = p.parse_args()

    import yaml
    with open(a.layout_config, "r", encoding="utf-8") as f:
        cats = yaml.safe_load(f)["detection_eval"]["categories"]
    eval_cls = set(sum(cats["eval_cat"].values(), []))
    gmap = cats["gt_cat_mapping"]

    gt = json.load(open(a.gt_json, "r", encoding="utf-8"))
    pred = {x["page_info"]["image_path"]: x for x in json.load(open(a.pred_json, "r", encoding="utf-8"))}
    os.makedirs(a.out_dir, exist_ok=True)

    seen, picked = set(), []
    for s in gt:
        name = os.path.basename(s["page_info"]["image_path"])
        src = s["page_info"]["page_attribute"].get("data_source")
        if name in pred and src not in seen:
            seen.add(src)
            picked.append(s)
        if len(picked) == a.n:
            break

    for s in picked:
        name = os.path.basename(s["page_info"]["image_path"])
        im = Image.open(os.path.join(a.images_dir, name)).convert("RGB")
        sx = sy = 1.0  # GT polys and predictions are both in image pixels (see convert_to_omnidocbench.py)
        d = ImageDraw.Draw(im)
        lw = max(2, im.width // 400)
        try:
            font = ImageFont.load_default(size=max(14, im.width // 90))  # Pillow >= 10.1
        except TypeError:
            font = ImageFont.load_default()
        for det in s["layout_dets"]:
            c = gmap.get(det["category_type"], det["category_type"])
            if c not in eval_cls:
                continue
            x1, y1, x2, y2 = bbox(det["poly"])
            d.rectangle([x1 * sx, y1 * sy, x2 * sx, y2 * sy], outline=(0, 170, 0), width=lw)
            d.text((x1 * sx + 3, y1 * sy + 2), "GT " + c, fill=(0, 120, 0), font=font)
        for det in pred[name]["layout_dets"]:
            x1, y1, x2, y2 = bbox(det["poly"])
            d.rectangle([x1 * sx, y1 * sy, x2 * sx, y2 * sy], outline=(220, 0, 0), width=lw)
            d.text((x1 * sx + 3, y2 * sy - font.size - 4 if hasattr(font, 'size') else y2 * sy - 12), f"{det['category_type']} {det['score']:.2f}", fill=(200, 0, 0), font=font)
        im.thumbnail((a.max_side, a.max_side))
        src = s["page_info"]["page_attribute"].get("data_source", "unknown")
        out = os.path.join(a.out_dir, f"{src}__{os.path.splitext(name)[0]}.jpg")
        im.save(out, quality=85)
        print("wrote", out)


if __name__ == "__main__":
    main()
