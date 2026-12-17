"""E-B1-01 step 3: split leakage from file names, where the other splits' json is cheap to read.

A test (or PubLayNet val) page "leaks" when its file name, or the source document it was cut from, also
appears in another split. Source document = the part of the file name before the page number, or the
dataset's own document field:
  DocBank    paper id: '<n>.tar_<arxiv id>.gz_<name>_<page>_ori.jpg' -> '<arxiv id>.gz_<name>'
  DocLayNet  images[].doc_name (DocLayNet splits by document, so 0 is expected)
  M6Doc      file name only (no document id in the release); needs the full release's json, which is encrypted
  D4LA       file name only (RVL-CDIP pages; the file name carries no document id beyond itself)
  PubLayNet  not checked: only the validation split was downloaded (owner's scope)
Usage: python -I leakage.py --work DIR --data-root DIR  -> DIR/audit/leakage.json
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tarfile
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drivezip  # noqa: E402


def docbank_doc(fn):
    m = re.match(r"^\d+\.tar_(.+)_\d+_ori\.jpg$", fn)
    return m.group(1) if m else fn


def compare(test_imgs, others, docf):
    t_names = {i["file_name"] for i in test_imgs}
    t_docs = {docf(i) for i in test_imgs}
    out = {"test_pages": len(test_imgs), "test_docs": len(t_docs)}
    for split, imgs in others.items():
        o_names = {i["file_name"] for i in imgs}
        o_docs = {docf(i) for i in imgs}
        shared_docs = t_docs & o_docs
        out[split] = {"pages": len(imgs), "docs": len(o_docs),
                      "same_file_name": len(t_names & o_names),
                      "shared_docs": len(shared_docs),
                      "test_pages_in_shared_docs": sum(docf(i) in shared_docs for i in test_imgs),
                      "examples": sorted(shared_docs)[:5]}
    return out


def tar_members(path, wanted, max_bytes=600_000_000):
    rc = subprocess.Popen(drivezip.RC + ["cat", "--count", str(max_bytes), f"gdrive:{path}"], stdout=subprocess.PIPE)
    zd = subprocess.Popen(["zstd", "-dc"], stdin=rc.stdout, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    rc.stdout.close(); got = {}
    try:
        with tarfile.open(fileobj=zd.stdout, mode="r|") as tf:
            for m in tf:
                if m.name in wanted:
                    got[m.name] = tf.extractfile(m).read()
                if len(got) == len(wanted):
                    break
    finally:
        for p in (zd, rc):
            p.kill(); p.wait()
    return got


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--data-root", required=True)
    A = ap.parse_args()
    res = {"PubLayNet": "not checked: only the validation split is in scope"}

    z = zipfile.ZipFile(os.path.join(A.data_root, "docbank/raw/MSCOCO_Format_Annotation.zip"))
    js = {s: json.load(z.open(f"500K_{s}.json"))["images"] for s in ("test", "train", "valid")}
    res["DocBank"] = compare(js["test"], {"train": js["train"], "valid": js["valid"]},
                             lambda i: docbank_doc(i["file_name"]))
    del js
    print("[leakage] DocBank", {k: v for k, v in res["DocBank"].items() if k != "examples"}, flush=True)

    p = "datasets/doclaynet/E-B2-04-doclaynet-raw.tar.zst.part-00"
    names = [f"doclaynet/raw/COCO/{s}.json" for s in ("test", "train", "val")]
    got = tar_members(p, set(names))
    js = {n.split("/")[-1][:-5]: json.loads(got[n])["images"] for n in names}
    res["DocLayNet"] = compare(js["test"], {"train": js["train"], "val": js["val"]}, lambda i: i.get("doc_name"))
    print("[leakage] DocLayNet done", flush=True)

    # M6Doc: the train/val json are only in the full release datasets/M6Doc/M6Doc.zip, whose members are
    # encrypted (ZipCrypto, general-purpose flag bit 0; the password comes from the authors with the licence).
    p = "datasets/M6Doc/M6Doc.zip"
    idx = drivezip.zip_index(p, 13365408974)
    try:
        js = {s: json.loads(drivezip.zip_member(p, idx, f"M6Doc/annotations/instances_{s}2017.json"))["images"]
              for s in ("test", "train", "val")}
        res["M6Doc"] = compare(js["test"], {"train": js["train"], "val": js["val"]}, lambda i: i["file_name"])
    except PermissionError as e:
        res["M6Doc"] = f"not checked: {e}"
    print("[leakage] M6Doc", res["M6Doc"] if isinstance(res["M6Doc"], str) else "done", flush=True)

    p = "datasets/D4LA/D4LA.zip"
    idx = drivezip.zip_index(p)
    js = {s: json.loads(drivezip.zip_member(p, idx, f"D4LA/json/{s}.json"))["images"] for s in ("test", "train")}
    res["D4LA"] = compare(js["test"], {"train": js["train"]}, lambda i: i["file_name"])
    print("[leakage] D4LA done", flush=True)

    json.dump(res, open(os.path.join(A.work, "audit", "leakage.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))
