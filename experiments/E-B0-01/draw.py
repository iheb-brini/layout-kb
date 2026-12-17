"""Overlays: page in light grey, each region outlined and lightly filled in its own colour, lines in thin dark blue.

    python draw.py OUT_DIR PAGES_DIR [--methods a,b] [--pages p1,p2] [--height 1400]
writes OUT_DIR/overlays/<method>/<page>.jpg from OUT_DIR/<method>/<page>.json, and
OUT_DIR/overlays/sheet-<page>.jpg with all methods side by side.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
import numpy as np

METHODS = ["xycut", "rlsa", "docstrum", "voronoi", "whitespace"]
PALETTE = [(0x2b, 0x6c, 0xc4), (0xd9, 0x48, 0x2b), (0x1e, 0x9e, 0x5a), (0x9b, 0x4d, 0xca), (0xe0, 0x9b, 0x10),
           (0x18, 0xa0, 0xb8), (0xc2, 0x3b, 0x80), (0x6b, 0x8e, 0x23)]


def overlay(img: np.ndarray, doc: dict, height: int) -> np.ndarray:
    s = height / img.shape[0]
    base = cv2.resize(img, (int(round(img.shape[1] * s)), height), interpolation=cv2.INTER_AREA)
    base = cv2.cvtColor(base, cv2.COLOR_BGR2GRAY)
    base = cv2.cvtColor((140 + base.astype(np.float32) * (115 / 255)).astype(np.uint8), cv2.COLOR_GRAY2BGR)
    fill = base.copy()
    t = max(1, round(height / 700))
    for i, r in enumerate(doc["regions"]):
        rgb = PALETTE[i % len(PALETTE)]
        bgr = rgb[::-1]
        poly = (np.array(r["polygon"], np.float32) * s).round().astype(np.int32)
        cv2.fillPoly(fill, [poly], bgr)
    out = cv2.addWeighted(fill, 0.28, base, 0.72, 0)
    for i, r in enumerate(doc["regions"]):
        bgr = PALETTE[i % len(PALETTE)][::-1]
        poly = (np.array(r["polygon"], np.float32) * s).round().astype(np.int32)
        cv2.polylines(out, [poly], True, bgr, t, cv2.LINE_AA)
    for ln in doc.get("lines", []):
        poly = (np.array(ln["polygon"], np.float32) * s).round().astype(np.int32)
        cv2.polylines(out, [poly], True, (90, 30, 10), 1, cv2.LINE_AA)
    return out


def label(img: np.ndarray, text: str) -> np.ndarray:
    bar = np.full((34, img.shape[1], 3), 255, np.uint8)
    cv2.putText(bar, text, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (30, 30, 30), 2, cv2.LINE_AA)
    return np.vstack([bar, img])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("pages")
    ap.add_argument("--methods", default=",".join(METHODS))
    ap.add_argument("--pages-only", default="")
    ap.add_argument("--height", type=int, default=1400)
    ap.add_argument("--sheet-height", type=int, default=900)
    a = ap.parse_args()
    out, pages = Path(a.out), Path(a.pages)
    methods = [m for m in a.methods.split(",") if (out / m).is_dir()]
    names = sorted({p.stem for m in methods for p in (out / m).glob("*.json")})
    if a.pages_only:
        names = [n for n in names if any(n.startswith(q) for q in a.pages_only.split(","))]
    for n in names:
        img = cv2.imread(str(pages / f"{n}.jpg"))
        tiles = []
        for m in methods:
            f = out / m / f"{n}.json"
            if not f.exists():
                continue
            doc = json.loads(f.read_text())
            o = overlay(img, doc, a.height)
            d = out / "overlays" / m
            d.mkdir(parents=True, exist_ok=True)
            cv2.imwrite(str(d / f"{n}.jpg"), o, [cv2.IMWRITE_JPEG_QUALITY, 85])
            small = overlay(img, doc, a.sheet_height)
            tiles.append(label(small, f"{m}: {len(doc['regions'])} regions"))
        if tiles:
            cv2.imwrite(str(out / "overlays" / f"sheet-{n}.jpg"), np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 82])


if __name__ == "__main__":
    main()
