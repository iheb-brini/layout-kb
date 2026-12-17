"""E-B1-03: draw 200 pages per dataset (seed 0) for a manual label-noise audit and build the viewer folder.

Input: the common page/box files of E-B1-01 ($WORK/pages/<dataset>.json; same split as the audit).
Output folder (licensed page images: keep OUT outside the repository):
  index.html viewer.js viewer.css        the static viewer (copied from experiments/E-B1-03/viewer/)
  data/<dataset>.js                      sampled pages and their boxes, loaded by index.html
  images/<dataset>/<rank>_<file>          original page image (DocBank: a page drawn from its tokens, see below)
  overlays/<dataset>/<rank>.jpg           the same page with numbered boxes drawn in (for use without the viewer)
  boxes.csv                               every box of the sample (dataset, rank, page_id, box_no, ann_id, class, x, y, w, h)
  pages_template.csv issues_template.csv  forms to fill in by hand (or exported from the viewer)
  manifest.json                           seed, sources, counts

Sampling: pages sorted by their dataset id; numpy default_rng(0).choice(n, 200, replace=False), sorted.
Images:
  PubLayNet  local HF parquet (image bytes as stored)
  DocLayNet  local copy of the full test PNGs in $DATA_ROOT/_work/E-B8-03/doclaynet9/PNG (read only), or
             --doclaynet-png DIR
  M6Doc      Drive datasets/M6Doc/M6Doc_test.zip, members M6Doc_test/test2017/<file> (range reads). The full
             release M6Doc.zip is encrypted; M6Doc_test.zip holds 2,723 of the 2,724 test images, so the pool
             is the 2,723 pages that have an image there (the one json page without one is left out).
             --m6doc-zip uses a local copy of the zip instead (used 2026-12-17: Drive API quota).
  D4LA       Drive datasets/D4LA/D4LA.zip, members D4LA/test_images/<file> (range reads), or a local copy of
             the zip (--d4la-zip; used 2026-12-17 when Drive API quota made range reads slow)
  DocBank    no images in scope (owner's choice): the page is drawn from DocBank_500K_txt/<stem>.txt
             (token text at its box; ##LTFigure##/##LTLine## graphics as grey boxes), coordinates
             scaled from 0-1000 to the COCO page size.
Usage: python -I sample.py --work DIR --out DIR --data-root DIR [--n 200] [--seed 0] [datasets...]
"""
import argparse
import csv
import glob
import hashlib
import io
import json
import os
import shutil
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "E-B1-01"))
import drivezip  # noqa: E402

ORDER = ["publaynet", "docbank", "doclaynet", "m6doc", "d4la"]
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
PALETTE = ["#e6194b", "#3cb44b", "#4363d8", "#f58231", "#911eb4", "#42d4f4", "#f032e6", "#9a6324", "#469990",
           "#800000", "#808000", "#000075", "#bfef45", "#fabed4", "#ffd8b1", "#dcbeff", "#aaffc3", "#a9a9a9"]


def font(sz):
    try:
        return ImageFont.truetype(FONT, max(6, int(sz)))
    except OSError:
        return ImageFont.load_default()


def safe(name):
    return "".join(ch if ch.isalnum() or ch in "._-" else "_" for ch in name)[-120:]


def draw_overlay(img, boxes, classes, out, max_side=1600):
    img = img.convert("RGB")
    s = min(1.0, max_side / max(img.size))
    if s < 1:
        img = img.resize((round(img.width * s), round(img.height * s)), Image.BILINEAR)
    d = ImageDraw.Draw(img, "RGBA")
    f = font(max(10, img.height / 90))
    for k, b in enumerate(boxes):
        x, y, w, h, c = b[0] * s, b[1] * s, b[2] * s, b[3] * s, b[4]
        col = PALETTE[c % len(PALETTE)]
        d.rectangle([x, y, x + max(w, 1), y + max(h, 1)], outline=col, width=2)
        lab = f"{k} {classes[c]}"
        tw = d.textlength(lab, font=f)
        d.rectangle([x, y - f.size - 2, x + tw + 4, y], fill=col + "cc")
        d.text((x + 2, y - f.size - 2), lab, fill="white", font=f)
    img.save(out, quality=85)


def docbank_render(txt, W, H):
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    sx, sy = W / 1000.0, H / 1000.0
    for line in txt.splitlines():
        p = line.split("\t")
        if len(p) < 10:
            continue
        tok = p[0]
        x0, y0, x1, y1 = (int(v) for v in p[1:5])
        X0, Y0, X1, Y1 = x0 * sx, y0 * sy, x1 * sx, y1 * sy
        if tok.startswith("##LT"):
            d.rectangle([X0, Y0, max(X1, X0 + 1), max(Y1, Y0 + 1)], fill="#d9d9d9", outline="#9a9a9a")
            continue
        hgt = max(6, (Y1 - Y0) * 0.9)
        d.text((X0, Y0), tok, fill="black", font=font(hgt))
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--data-root", required=True)
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--doclaynet-png", default=None)
    ap.add_argument("--d4la-zip", default=None, help="local copy of D4LA.zip (instead of Drive range reads)")
    ap.add_argument("--m6doc-zip", default=None, help="local copy of M6Doc_test.zip (instead of Drive range reads)")
    ap.add_argument("datasets", nargs="*", default=ORDER)
    A = ap.parse_args()
    out = A.out
    for sub in ("data", "images", "overlays"):
        os.makedirs(os.path.join(out, sub), exist_ok=True)
    for f in ("index.html", "viewer.js", "viewer.css"):
        shutil.copy(os.path.join(HERE, "viewer", f), os.path.join(out, f))
    man_path = os.path.join(out, "manifest.json")
    manifest = json.load(open(man_path)) if os.path.exists(man_path) else {"seed": A.seed, "n": A.n, "datasets": {}}
    for ds in A.datasets:
        P = json.load(open(os.path.join(A.work, "pages", f"{ds}.json")))
        pages = sorted(P["pages"], key=lambda p: p["id"])
        if ds == "m6doc":
            M6 = "datasets/M6Doc/M6Doc_test.zip"
            if A.m6doc_zip:
                with zipfile.ZipFile(A.m6doc_zip) as z:
                    m6idx = {n: None for n in z.namelist()}
            else:
                m6idx = drivezip.zip_index(M6, 4026173251)
            have = {n.rsplit("/", 1)[-1] for n in m6idx if n.startswith("M6Doc_test/test2017/")}
            left_out = [p["file"] for p in pages if p["file"] not in have]
            pages = [p for p in pages if p["file"] in have]
            print(f"[sample] m6doc: {len(left_out)} json page(s) without an image in M6Doc_test.zip left out: {left_out}", flush=True)
        rng = np.random.default_rng(A.seed)
        pick = sorted(rng.choice(len(pages), size=min(A.n, len(pages)), replace=False).tolist())
        sample = [pages[i] for i in pick]
        classes = P["classes"]
        os.makedirs(os.path.join(out, "images", ds), exist_ok=True)
        os.makedirs(os.path.join(out, "overlays", ds), exist_ok=True)
        names = {}

        def img_name(rank, p, ext=None):
            base = safe(os.path.basename(p["file"]))
            if ext:
                base = os.path.splitext(base)[0] + ext
            return f"{rank:03d}_{base}"

        # ---------------------------------------------------- fetch or render page images -> bytes
        def get_bytes(rank_p):
            rank, p = rank_p
            if ds == "doclaynet":
                src = os.path.join(A.doclaynet_png or os.path.join(A.data_root, "_work/E-B8-03/doclaynet9/PNG"), p["file"])
                return rank, open(src, "rb").read(), None
            if ds == "m6doc":
                if A.m6doc_zip:
                    with zipfile.ZipFile(A.m6doc_zip) as z:
                        return rank, z.read(f"M6Doc_test/test2017/{p['file']}"), None
                return rank, drivezip.zip_member(M6, m6idx, f"M6Doc_test/test2017/{p['file']}"), None
            if ds == "d4la":
                if A.d4la_zip:
                    with zipfile.ZipFile(A.d4la_zip) as z:
                        return rank, z.read(f"D4LA/test_images/{p['file']}"), None
                return rank, drivezip.zip_member(D4, d4idx, f"D4LA/test_images/{p['file']}"), None
            if ds == "docbank":
                stem = p["file"][:-len("_ori.jpg")]
                txt = dbz.read(f"DocBank_500K_txt/{stem}.txt").decode("utf-8", "replace")
                buf = io.BytesIO(); docbank_render(txt, p["w"], p["h"]).save(buf, "PNG")
                return rank, buf.getvalue(), ".png"
            raise ValueError(ds)

        if ds == "d4la" and not A.d4la_zip:
            D4 = "datasets/D4LA/D4LA.zip"; d4idx = drivezip.zip_index(D4, 1387469346)
        if ds == "docbank":
            dbz = zipfile.ZipFile(os.path.join(A.data_root, "docbank/raw/DocBank_500K_txt.zip"))
        got = {}
        if ds == "publaynet":
            import pyarrow.parquet as pq
            want = {p["id"]: r for r, p in enumerate(sample)}
            for f in sorted(glob.glob(os.path.join(A.data_root, "publaynet/raw/validation-*.parquet"))):
                t = pq.read_table(f, columns=["image_id", "image"]).to_pylist()
                for row in t:
                    if row["image_id"] in want:
                        got[want[row["image_id"]]] = (row["image"]["bytes"], None)
        else:
            threads = 1 if ds == "docbank" else A.threads
            with ThreadPoolExecutor(threads) as ex:
                for rank, b, ext in ex.map(get_bytes, list(enumerate(sample))):
                    got[rank] = (b, ext)
        assert len(got) == len(sample), (ds, len(got))
        # ---------------------------------------------------- write images, overlays, data
        recs, sha = [], hashlib.sha256()
        for rank, p in enumerate(sample):
            b, ext = got[rank]
            name = img_name(rank, p, ext)
            open(os.path.join(out, "images", ds, name), "wb").write(b)
            sha.update(b)
            im = Image.open(io.BytesIO(b))
            iw, ih = im.size
            draw_overlay(im, p["boxes"], classes, os.path.join(out, "overlays", ds, f"{rank:03d}.jpg"))
            recs.append({"rank": rank, "page_id": p["id"], "file": p["file"], "img": f"images/{ds}/{name}",
                         "overlay": f"overlays/{ds}/{rank:03d}.jpg", "w": p["w"], "h": p["h"], "img_w": iw, "img_h": ih,
                         "boxes": [[round(x, 1), round(y, 1), round(w, 1), round(h, 1), c, aid]
                                   for x, y, w, h, c, aid in p["boxes"]]})
            if (iw, ih) != (p["w"], p["h"]):
                names[rank] = (iw, ih, p["w"], p["h"])
        data = {"dataset": P["dataset"], "key": ds, "split": P["split"], "classes": classes,
                "colors": [PALETTE[i % len(PALETTE)] for i in range(len(classes))],
                "synthetic_image": ds == "docbank", "pages": recs}
        with open(os.path.join(out, "data", f"{ds}.js"), "w") as f:
            f.write("window.EB103 = window.EB103 || {};\nwindow.EB103[" + json.dumps(ds) + "] = " + json.dumps(data) + ";\n")
        manifest["datasets"][ds] = {"dataset": P["dataset"], "split": P["split"], "pool_pages": len(pages),
                                    "sampled": len(sample), "boxes": sum(len(p["boxes"]) for p in sample),
                                    "source": P["source"], "images_sha256": sha.hexdigest(),
                                    "size_mismatch_pages": len(names), "size_mismatch_examples": list(names.items())[:5]}
        print(f"[sample] {ds}: {len(sample)} pages, {manifest['datasets'][ds]['boxes']} boxes, "
              f"image/json size mismatches {len(names)}", flush=True)
        json.dump(manifest, open(man_path, "w"), indent=1)
    # ---------------------------------------------------------------- CSVs (all datasets present in data/)
    write_csvs(out)


def write_csvs(out):
    rows_b, rows_p = [], []
    for ds in ORDER:
        f = os.path.join(out, "data", f"{ds}.js")
        if not os.path.exists(f):
            continue
        d = json.loads(open(f).read().splitlines()[1].split("] = ", 1)[1].rstrip(";"))
        for p in d["pages"]:
            rows_p.append([ds, p["rank"], p["page_id"], p["file"], len(p["boxes"]), "", "", ""])
            for k, (x, y, w, h, c, aid) in enumerate(p["boxes"]):
                rows_b.append([ds, p["rank"], p["page_id"], k, aid, d["classes"][c], x, y, w, h])
    with open(os.path.join(out, "boxes.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["dataset", "rank", "page_id", "box_no", "ann_id", "class", "x", "y", "w", "h"]); w.writerows(rows_b)
    with open(os.path.join(out, "pages_template.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["dataset", "rank", "page_id", "file", "n_boxes", "reviewed", "n_issues", "note"]); w.writerows(rows_p)
    shutil.copy(os.path.join(HERE, "issues_template.csv"), os.path.join(out, "issues_template.csv"))
    shutil.copy(os.path.join(HERE, "HOWTO.txt"), os.path.join(out, "HOWTO.txt"))


if __name__ == "__main__":
    main()
