#!/usr/bin/env python3
"""Work folder for E-B3-03 (Orli on cBAD 2019 test), in the layout of experiments/E-B3-02/cbad_eval.py.

  W/manifest.tsv        key, image, gt_xml, gt_lines (cbad_eval.py `convert` reads it)
  W/img/<key>.jpg       symlinks to the test images
  W/gt_txt/<key>.txt    GT baselines in the evaluator's txt format
  W/gt_xml/<key>.xml    GT PAGE XML copies with an absolute imageFilename, for `orli compile`
                        (kraken resolves imageFilename relative to the XML; cBAD keeps images one level up)
  W/xml.lst             the gt_xml files, for `orli compile`

usage: prep.py --raw $DATA_ROOT/cbad-2019/raw --work W [--limit N]
"""
import argparse
import importlib.util
import re
from pathlib import Path

CE_PATH = Path(__file__).resolve().parent.parent / "E-B3-02" / "cbad_eval.py"
spec = importlib.util.spec_from_file_location("cbad_eval", CE_PATH)
ce = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ce)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    test = Path(a.raw) / "test"
    W = Path(a.work)
    for d in ("img", "gt_txt", "gt_xml"):
        (W / d).mkdir(parents=True, exist_ok=True)
    xmls = sorted((test / "page").glob("*.xml"))
    if a.limit:
        xmls = xmls[: a.limit]
    with open(W / "manifest.tsv", "w") as man, open(W / "xml.lst", "w") as xl:
        man.write("key\timage\tgt_xml\tgt_lines\n")
        for x in xmls:
            img = test / (x.stem + ".jpg")
            if not img.is_file():
                raise SystemExit(f"no image for {x}")
            k = x.stem
            link = W / "img" / f"{k}.jpg"
            if link.is_symlink() or link.exists():
                link.unlink()
            link.symlink_to(img.resolve())
            bls = ce.page_baselines(x)
            ce.write_txt(W / "gt_txt" / f"{k}.txt", bls)
            t = x.read_text(encoding="utf-8")
            t, n = re.subn(r'imageFilename="[^"]*"', f'imageFilename="{img.resolve()}"', t, count=1)
            if n != 1:
                raise SystemExit(f"no imageFilename in {x}")
            (W / "gt_xml" / f"{k}.xml").write_text(t, encoding="utf-8")
            xl.write(str((W / "gt_xml" / f"{k}.xml").resolve()) + "\n")
            man.write(f"{k}\t{img}\t{x}\t{len(bls)}\n")
    print(f"prepared {len(xmls)} pages in {W}")


if __name__ == "__main__":
    main()
