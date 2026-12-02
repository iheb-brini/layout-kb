#!/usr/bin/env python3
"""E-B3-06 inference adapters: one method on a list of page images -> PAGE XML per page.

    <method venv python> infer.py <method> --images-dir D --ids-file ids.txt --out-dir O [--device cuda:0]

Methods (each runs inside its own venv, see setup.sh):
  kraken-json   convert kraken 7.2 native JSON (written by the kraken CLI in run_one.sh) to PAGE:
                lines[].boundary -> Coords, lines[].baseline -> Baseline (no derivation needed)
  surya         surya-ocr 0.17.1 DetectionPredictor: bboxes[].polygon (4-point quads) -> Coords
  paddle        PaddleOCR 3.7.0 TextDetection, PP-OCRv5_server_det with PostProcess box_type 'poly'
  paddle-quad   the same model with its shipped config (4-point quads)
  docufcn       Doc-UFCN 0.1.9, model generic-historical-line: contour polygons -> Coords
  oracle        CPU reference, no model: the GT polygons without their baselines. Its cBAD score is the
                ceiling that the derived-baseline rule allows a perfect polygon-only method on that dataset
Polygon-only methods write no Baseline; score.py derives one (rule polygon_lower_quarter_v1) and flags it.

Pages already written are skipped (resume). Timing goes to <out-dir>/../timing_<method>.json.
Writes PAGE via experiments/shared/arabic_lines/alines.py (numpy + Pillow).
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "shared" / "arabic_lines"
sys.path.insert(0, str(SHARED))
import alines as A  # noqa: E402
from PIL import Image  # noqa: E402

Image.MAX_IMAGE_PIXELS = None  # RASM TIFFs are ~40 Mpx; trusted dataset files


def find_image(images_dir, pid):
    for p in sorted(Path(images_dir).glob(f"{pid}.*")):
        return p
    raise FileNotFoundError(f"no image for {pid} in {images_dir}")


def load_rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def write(out_dir, pid, img_name, w, h, polys, baselines=None, creator="", derived=None):
    lines = []
    for k, poly in enumerate(polys):
        poly = [(float(x), float(y)) for x, y in poly]
        if len(poly) < 3:
            continue
        bl = [(float(x), float(y)) for x, y in (baselines[k] if baselines else [])]
        lines.append({"id": f"l{k}", "polygon": poly, "baseline": bl if len(bl) >= 2 else [],
                      "derived": (derived[k] if derived else None) or {}})
    A.write_page(Path(out_dir) / f"{pid}.xml", img_name, w, h, lines, creator=creator)
    return len(lines)


# ------------------------------------------------------------------ methods
def run_kraken_json(a, ids):
    # kraken JSON = json.dump(dataclasses.asdict(Segmentation)) (kraken/kraken.py, E-B3-02 README);
    # BaselineLine fields baseline, boundary (kraken 7.2 docs user_guide/api.rst).
    stats = {"pages": 0, "lines": 0, "lines_without_boundary": 0, "missing_json": 0}
    for pid in ids:
        src = Path(a.raw_dir) / f"{pid}.json"
        img = find_image(a.images_dir, pid)
        with Image.open(img) as im:
            w, h = im.size
        if not src.is_file():
            stats["missing_json"] += 1
            continue
        d = json.loads(src.read_text(encoding="utf-8"))
        polys, bls, der = [], [], []
        spacing = A.page_line_spacing([l.get("baseline") for l in d.get("lines") or []
                                       if len(l.get("baseline") or []) >= 2], h)
        for ln in d.get("lines") or []:
            bl = ln.get("baseline") or []
            poly = ln.get("boundary") or []
            dv = {}
            if len(poly) < 3 and len(bl) >= 2:
                # PAGE needs Coords: a band around the baseline (rule baseline_band_v1), marked derived;
                # score.py counts such lines (flags.pred_polygons_derived).
                stats["lines_without_boundary"] += 1
                poly, dv = A.polygon_from_baseline(bl, spacing), {"polygon": A.RULES["polygon_from_baseline"]}
            polys.append(poly)
            bls.append(bl)
            der.append(dv)
        stats["lines"] += write(a.out_dir, pid, img.name, w, h, polys, bls, "kraken 7.2 segment -bl (E-B3-06)", der)
        stats["pages"] += 1
    return stats


def run_surya(a, ids):
    # surya 0.17.1: surya/detection/__init__.py DetectionPredictor.__call__(images, batch_size=None);
    # result TextDetectionResult.bboxes: PolygonBox(polygon, confidence) (surya/detection/schema.py).
    from surya.detection import DetectionPredictor
    pred = DetectionPredictor()
    stats = {"pages": 0, "lines": 0}
    todo = [p for p in ids if not (Path(a.out_dir) / f"{p}.xml").is_file()]
    for i in range(0, len(todo), a.chunk):
        chunk = todo[i:i + a.chunk]
        paths = [find_image(a.images_dir, p) for p in chunk]
        imgs = [load_rgb(p) for p in paths]
        res = pred(imgs)
        for pid, path, im, r in zip(chunk, paths, imgs, res):
            polys = [b.polygon for b in r.bboxes]
            stats["lines"] += write(a.out_dir, pid, path.name, im.width, im.height, polys,
                                    creator="surya-ocr 0.17.1 DetectionPredictor (E-B3-06)")
            stats["pages"] += 1
    return stats


def run_paddle(a, ids):
    # PaddleOCR 3.7.0 docs/version3.x/module_usage/text_detection.en.md: TextDetection(model_name, model_dir,
    # device, limit_side_len, limit_type, ...); predict(input, batch_size) -> results with "dt_polys", "dt_scores".
    from paddleocr import TextDetection
    model = TextDetection(model_name="PP-OCRv5_server_det", model_dir=a.model_dir,
                          device=a.device.replace("cuda", "gpu"), limit_side_len=a.limit_side_len, limit_type="max")
    stats = {"pages": 0, "lines": 0}
    for pid in ids:
        if (Path(a.out_dir) / f"{pid}.xml").is_file():
            continue
        path = find_image(a.images_dir, pid)
        im = load_rgb(path)
        import numpy as np
        arr = np.asarray(im)[:, :, ::-1].copy()   # PaddleX DecodeImage img_mode BGR (inference.yml)
        polys = []
        for res in model.predict(arr, batch_size=1):
            polys += [[(float(x), float(y)) for x, y in np.asarray(p).reshape(-1, 2)] for p in res["dt_polys"]]
        stats["lines"] += write(a.out_dir, pid, path.name, im.width, im.height, polys,
                                creator=f"PaddleOCR 3.7.0 PP-OCRv5_server_det {a.method} (E-B3-06)")
        stats["pages"] += 1
    return stats


def run_docufcn(a, ids):
    # doc-ufcn 0.1.9 (PyPI wheel): DocUFCN(no_of_classes, model_input_size, device); load(model_path, mean, std);
    # predict(rgb ndarray, min_cc=50) -> (polygons, ...); polygons[1] = [{"confidence", "polygon": [(x, y), ...]}]
    # in original image coordinates (doc_ufcn/prediction.py resize_predicted_polygons).
    import numpy as np
    import yaml
    from doc_ufcn.main import DocUFCN
    params = yaml.safe_load(open(Path(a.model_dir) / "parameters.yml"))["parameters"]
    model = DocUFCN(len(params["classes"]), params["input_size"], a.device)
    model.load(str(Path(a.model_dir) / "model.pth"), params["mean"], params["std"])
    stats = {"pages": 0, "lines": 0, "classes": params["classes"], "input_size": params["input_size"]}
    for pid in ids:
        if (Path(a.out_dir) / f"{pid}.xml").is_file():
            continue
        path = find_image(a.images_dir, pid)
        im = load_rgb(path)
        polys_by_class, *_ = model.predict(np.asarray(im), min_cc=a.min_cc)
        polys = [p["polygon"] for c in range(1, len(params["classes"])) for p in polys_by_class.get(c, [])]
        stats["lines"] += write(a.out_dir, pid, path.name, im.width, im.height, polys,
                                creator="doc-ufcn 0.1.9 generic-historical-line (E-B3-06)")
        stats["pages"] += 1
    return stats


def run_oracle(a, ids):
    stats = {"pages": 0, "lines": 0}
    for pid in ids:
        pg = A.read_page(Path(a.gt_dir) / f"{pid}.xml")
        stats["lines"] += write(a.out_dir, pid, pg["image"], pg["width"], pg["height"],
                                [l["polygon"] for l in pg["lines"]], creator="GT polygons without baselines (E-B3-06 oracle)")
        stats["pages"] += 1
    return stats


METHODS = {"oracle": run_oracle, "kraken-json": run_kraken_json, "surya": run_surya, "paddle": run_paddle,
           "paddle-quad": run_paddle, "docufcn": run_docufcn}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("method", choices=sorted(METHODS))
    ap.add_argument("--images-dir", required=True)
    ap.add_argument("--ids-file", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--raw-dir", help="kraken-json: folder with <page_id>.json")
    ap.add_argument("--model-dir", help="paddle*/docufcn: local model folder")
    ap.add_argument("--gt-dir", help="oracle: GT PAGE folder")
    ap.add_argument("--device", default="cuda:0")
    ap.add_argument("--chunk", type=int, default=8, help="surya: images per predictor call")
    ap.add_argument("--limit-side-len", type=int, default=int(os.environ.get("PADDLE_LIMIT_SIDE_LEN", 2048)))
    ap.add_argument("--min-cc", type=int, default=50)
    a = ap.parse_args()
    ids = [l.strip() for l in Path(a.ids_file).read_text().splitlines() if l.strip()]
    Path(a.out_dir).mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    stats = METHODS[a.method](a, ids)
    stats.update({"method": a.method, "ids": len(ids), "seconds": round(time.time() - t0, 1)})
    if stats.get("pages"):
        stats["seconds_per_new_page"] = round(stats["seconds"] / stats["pages"], 3)
    try:
        import torch
        if torch.cuda.is_available():
            stats["torch_peak_mem_mib"] = round(torch.cuda.max_memory_allocated() / 2**20)
    except Exception:  # noqa: BLE001 - not every venv has torch
        pass
    (Path(a.out_dir).parent / f"timing_{a.method}.json").write_text(json.dumps(stats, indent=1))
    print(json.dumps(stats))


if __name__ == "__main__":
    main()
