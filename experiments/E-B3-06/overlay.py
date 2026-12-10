#!/usr/bin/env python3
"""Example overlays for E-B3-06: GT (blue) and prediction (red) line polygons and baselines.

Only for datasets whose licence allows redistribution (prep_summary.json redistributable_examples);
run_one.sh checks that. Picks the N pages with the highest GT touching_rate (difficulty.json),
ties broken by page id. Output: <out-dir>/<page_id>.jpg, longest side 1400 px.
"""
import argparse
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared" / "arabic_lines"))
import alines as A  # noqa: E402

Image.MAX_IMAGE_PIXELS = None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset-dir", required=True)
    ap.add_argument("--pred-dir", required=True)
    ap.add_argument("--ids-file", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--n", type=int, default=3)
    ap.add_argument("--max-side", type=int, default=1400)
    a = ap.parse_args()
    d = Path(a.dataset_dir)
    ids = [l.strip() for l in Path(a.ids_file).read_text().splitlines() if l.strip()]
    diff = json.loads((d / "difficulty.json").read_text())
    key = lambda p: (-(diff.get(p, {}).get("touching_rate") or -1.0), p)  # noqa: E731
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for pid in sorted(ids, key=key)[:a.n]:
        img = next(iter(sorted((d / "images").glob(f"{pid}.*"))))
        im = Image.open(img).convert("RGB")
        dr = ImageDraw.Draw(im)
        w = max(2, im.width // 500)
        layers = [(d / "gt" / f"{pid}.xml", (0, 90, 255))]
        if (Path(a.pred_dir) / f"{pid}.xml").is_file():
            layers.append((Path(a.pred_dir) / f"{pid}.xml", (230, 0, 0)))
        for path, col in layers:
            for l in A.read_page(path)["lines"]:
                if len(l["polygon"]) >= 3 and "polygon" not in A.derived_fields(l["custom"]):
                    dr.line(l["polygon"] + l["polygon"][:1], fill=col, width=w)
                if len(l["baseline"]) >= 2:
                    dr.line(l["baseline"], fill=col, width=max(1, w // 2))
        im.thumbnail((a.max_side, a.max_side))
        im.save(out / f"{pid}.jpg", quality=80)
        print(f"wrote {out / (pid + '.jpg')}")


if __name__ == "__main__":
    main()
