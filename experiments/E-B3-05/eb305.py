#!/usr/bin/env python3
"""Helpers for E-B3-05 (kraken baselines across scripts on historical pages).

Reuses experiments/E-B3-02/cbad_eval.py (imported by path, not copied) for
PAGE/JSON baseline reading and the evaluator's txt format. The evaluator
output parser and the overlay drawer are called as E-B3-02 subcommands from
run.sh.

Subcommands
  unpack-diva  find the per-manuscript PAGE-gt-*/img-* zips inside the
               extracted DIVA-HisDB archive and unpack them by split
  prepare      build one dataset's work folder: splits/*.txt, fixed PAGE XML
               copies (absolute imageFilename, BADAM metadata repaired),
               train.lst / val.lst manifests for ketos, test image symlinks,
               GT baselines as evaluator txt, contamination subsets
  convert      kraken predictions (native JSON or PAGE XML) -> evaluator txt,
               truth/reco lists for the full test split and every subset
  expfile      write the ketos experiment file (class mapping read from the
               model to fine-tune, hyperparameters from the kraken docs)
  ckpts        list the checkpoints ketos wrote (epoch, val_metric)
  metrics      assemble metrics.json from parsed evaluator outputs

Standard library only, except `expfile` (needs kraken, run it with the
kraken venv's python).
"""
import argparse
import importlib.util
import json
import os
import random
import re
import shutil
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CBAD_EVAL = Path(os.environ.get("CBAD_EVAL", HERE.parent / "E-B3-02" / "cbad_eval.py"))
IMG_EXT = (".jpg", ".jpeg", ".png", ".tif", ".tiff")
DIVA_MSS = ("CB55", "CSG18", "CSG863")


def die(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def load_cbad_eval():
    if not CBAD_EVAL.is_file():
        die(f"{CBAD_EVAL} not found; this pack reuses E-B3-02's helper (pull the E-B3-02 pack)")
    spec = importlib.util.spec_from_file_location("cbad_eval", CBAD_EVAL)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


CE = None  # E-B3-02 helper module, loaded lazily


def ce():
    global CE
    if CE is None:
        CE = load_cbad_eval()
    return CE


# ---------------------------------------------------------------- page records
# Each dataset reader returns a list of dicts:
#   key, split (train|val|test|public_test|unused), image (Path), xml (Path)

def find_image(directory, stem, hint=None):
    """Image next to the XML: the imageFilename hint first, then any extension."""
    if hint:
        p = directory / Path(hint).name
        if p.is_file():
            return p
    for ext in IMG_EXT + tuple(e.upper() for e in IMG_EXT):
        p = directory / (stem + ext)
        if p.is_file():
            return p
    return None


def image_filename_attr(xml_text):
    m = re.search(r'imageFilename\s*=\s*"([^"]*)"', xml_text) or \
        re.search(r"imageFilename\s*=\s*'([^']*)'", xml_text)
    return m.group(1) if m else None


def read_cbad2019(raw):
    # Zip layout (central directory, 2026-11-28): train/, eval/, test/ each
    # with <stem>.jpg and page/<stem>.xml. eval = the competition's
    # evaluation (validation) set.
    root = raw
    if not (root / "test").is_dir():
        cand = [p.parent for p in raw.glob("*/test") if p.is_dir()]
        if len(cand) != 1:
            die(f"cBAD 2019: train/eval/test folders not found under {raw}")
        root = cand[0]
    out = []
    for folder, split in (("train", "train"), ("eval", "val"), ("test", "test")):
        for xml in sorted((root / folder / "page").glob("*.xml")):
            img = find_image(root / folder, xml.stem)
            if img is None:
                die(f"cBAD 2019: no image for {xml}")
            out.append({"key": f"{folder}__{xml.stem}", "split": split, "image": img, "xml": xml,
                        "blla_path": f"cbad/{folder}/page/{xml.stem}.xml"})
    return out


def read_badam(raw, seed, val_frac):
    # Tar layout (all headers read 2026-11-28): badam/train/ (320 pages) and
    # badam/val/ (80 pages), <collection>/[<manuscript>/]<id>.plain.{xml,png,path}.
    # Paper (section 2.2): "A predefined random split into a 320 page training set
    # and a 80 page test set is provided." The 80-page folder is named val/ in the
    # release; it is used as the test split. Validation for fine-tuning: a seeded
    # sample of train.
    root = raw / "badam" if (raw / "badam").is_dir() else raw
    out = []
    for folder, split in (("train", "train"), ("val", "test")):
        d = root / folder
        if not d.is_dir():
            die(f"BADAM: {d} not found")
        for xml in sorted(d.rglob("*.xml")):
            rel = xml.relative_to(d)
            stem = xml.name[: -len(".xml")]
            img = find_image(xml.parent, stem)
            if img is None:
                die(f"BADAM: no image for {xml}")
            key = "__".join(rel.parts[:-1] + (stem,))
            out.append({"key": key, "split": split, "image": img, "xml": xml})
    train = [r for r in out if r["split"] == "train"]
    rng = random.Random(seed)
    keys = sorted(r["key"] for r in train)
    rng.shuffle(keys)
    nval = max(1, round(len(keys) * val_frac))
    val = set(keys[:nval])
    for r in train:
        if r["key"] in val:
            r["split"] = "val"
    return out


def read_muharaf(raw, split_dir):
    # Archive public_data_files_corrected.tar.bz2: muharaf/<stem>.xml plus the
    # image (extension varies). Split: set0 of the authors' three random splits
    # in Muharaf-public (Zenodo 11492215, public_1100_untrained.zip).
    root = raw / "muharaf" if (raw / "muharaf").is_dir() else raw
    split_of = {}
    for name, split in (("train", "train"), ("valid", "val"), ("test", "test")):
        f = Path(split_dir) / f"pretrain_{name}_1150.json"
        if not f.is_file():
            die(f"Muharaf split file {f} missing (run setup.sh)")
        for pair in json.loads(f.read_text(encoding="utf-8")):
            stem = Path(pair[1]).stem
            split_of[stem] = split
    out = []
    xmls = {p.stem: p for p in root.glob("*.xml")}
    missing = sorted(s for s in split_of if s not in xmls)
    if missing:
        die(f"Muharaf: {len(missing)} split pages have no PAGE XML, e.g. {missing[:5]}")
    for stem, xml in sorted(xmls.items()):
        split = split_of.get(stem, "unused")
        hint = image_filename_attr(xml.read_text(encoding="utf-8", errors="replace"))
        img = find_image(root, stem, hint)
        if img is None:
            die(f"Muharaf: no image for {xml}")
        out.append({"key": stem, "split": split, "image": img, "xml": xml,
                    "blla_path": f"muharaf/{stem}.xml"})
    return out


def diva_split(token):
    t = token.lower()
    if "private" in t:
        return "test"
    if "public" in t:
        return "public_test"
    if "valid" in t:
        return "val"
    if "train" in t:
        return "train"
    return None


def read_diva(raw):
    u = raw / "unpacked"
    if not u.is_dir():
        die(f"DIVA-HisDB: {u} missing (setup.sh runs unpack-diva)")
    out = []
    for split in ("train", "val", "public_test", "test"):
        for ms in DIVA_MSS:
            pdir, idir = u / split / "page" / ms, u / split / "img" / ms
            if not pdir.is_dir():
                continue
            imgs = {p.name: p for p in idir.rglob("*") if p.suffix.lower() in IMG_EXT} if idir.is_dir() else {}
            for xml in sorted(pdir.rglob("*.xml")):
                hint = image_filename_attr(xml.read_text(encoding="utf-8", errors="replace"))
                img = imgs.get(Path(hint).name) if hint else None
                if img is None:
                    stem = re.sub(r"_gt$", "", xml.stem)
                    img = next((p for n, p in imgs.items() if Path(n).stem == stem), None)
                if img is None:
                    die(f"DIVA-HisDB: no image for {xml} (looked in {idir})")
                key = f"{ms}__{re.sub(r'_gt$', '', xml.stem)}"
                out.append({"key": key, "split": split, "image": img, "xml": xml})
    return out


# ---------------------------------------------------------------- PAGE fixes
BADAM_META = re.compile(r"(?s)<Metadata>.*?</Metadata>")


def fixed_page_xml(text, image_abs, dataset):
    """Copy of a GT PAGE file that kraken can train on and the readers can parse.

    - imageFilename set to the absolute image path (kraken resolves it relative
      to the XML file: kraken/lib/xml/page.py line 87; absolute paths stay).
    - BADAM only: the Metadata block in the release is not well-formed XML
      (`</LastChange>...</Created>`), so it is replaced by a minimal valid one.
    """
    # BADAM writes every points value with a trailing space ("682,539 694,676 "). kraken splits
    # on single spaces (kraken/lib/xml/common.py parse_page_coords), fails on the empty last item
    # and drops the line as "TextLine ... without baseline", so the fine-tune saw 0 baselines.
    text = re.sub(r'points="\s*([^"]*?)\s*"', r'points="\1"', text)
    if dataset == "diva":
        # DIVA-HisDB's 2017 PAGE files put custom="0" on every region and line. kraken reads custom
        # as Transkribus-style "key {k:v;}" and fails on the bare "0" (parse_page_custom: "not enough
        # values to unpack"), so ketos drops every training page. The value carries no information.
        text = re.sub(r'\s+custom="0"', "", text)
    if dataset == "badam":
        text = BADAM_META.sub("<Metadata><Creator>kraken</Creator>"
                              "<Created>2019-07-24T15:45:08</Created>"
                              "<LastChange>2019-07-24T15:45:08</LastChange></Metadata>", text, count=1)
    new = f'imageFilename="{image_abs}"'
    text, n = re.subn(r'imageFilename\s*=\s*"[^"]*"', new, text, count=1)
    if n == 0:
        text, n = re.subn(r"imageFilename\s*=\s*'[^']*'", new, text, count=1)
    if n == 0:
        raise ValueError("no imageFilename attribute")
    return text


def http_namespace(text):
    # The evaluator's PRImA reader knows the http:// PAGE namespaces (E-B3-02 README).
    return (text.replace("https://schema.primaresearch.org/", "http://schema.primaresearch.org/")
                .replace("https://www.w3.org/2001/XMLSchema-instance", "http://www.w3.org/2001/XMLSchema-instance"))


# ---------------------------------------------------------------- prepare
def read_blla_lists(d):
    sets = {}
    for name in ("train", "val", "test"):
        f = Path(d) / f"{name}.lst"
        if not f.is_file():
            die(f"default-model split list {f} missing (run setup.sh)")
        sets[name] = {re.sub(r"^\./", "", l.strip()) for l in f.read_text().splitlines() if l.strip()}
    return sets


def cmd_prepare(a):
    raw, work = Path(a.raw), Path(a.work)
    ds = a.dataset
    if ds == "cbad2019":
        recs = read_cbad2019(raw)
    elif ds == "badam":
        recs = read_badam(raw, a.seed, a.val_frac)
    elif ds == "muharaf":
        recs = read_muharaf(raw, a.muharaf_split)
    elif ds == "diva":
        recs = read_diva(raw)
    else:
        die(f"unknown dataset {ds}")

    by = {s: sorted((r for r in recs if r["split"] == s), key=lambda r: r["key"])
          for s in ("train", "val", "test", "public_test", "unused")}
    full_counts = {s: len(v) for s, v in by.items()}
    for s in ("train", "val", "test"):
        if not by[s]:
            die(f"{ds}: split '{s}' is empty; counts {full_counts}")
    if a.val_limit and a.val_limit > 0 and len(by["val"]) > a.val_limit:
        rng = random.Random(a.seed)
        by["val"] = sorted(rng.sample(by["val"], a.val_limit), key=lambda r: r["key"])
    if a.limit and a.limit > 0:
        for s in ("train", "val", "test"):
            by[s] = by[s][: a.limit]

    for sub in ("xml", "splits", "subsets"):
        (work / sub).mkdir(parents=True, exist_ok=True)
    test_dir = work / "test"
    if test_dir.exists():
        shutil.rmtree(test_dir)
    for sub in ("img", "gt_txt", "gt_xml"):
        (test_dir / sub).mkdir(parents=True)

    stats = {"dataset": ds, "counts_in_release": full_counts, "used": {}, "gt_lines": {},
             "lines_without_baseline": {}, "limit": a.limit, "val_limit": a.val_limit,
             "seed": a.seed}
    for s in ("train", "val", "test"):
        nlines = 0
        missing_bl = 0
        keys = []
        with open(work / f"{s}.lst", "w", encoding="utf-8") as lst:
            for r in by[s]:
                text = r["xml"].read_text(encoding="utf-8", errors="replace")
                try:
                    fixed = fixed_page_xml(text, r["image"].resolve(), ds)
                except ValueError as e:
                    die(f"{r['xml']}: {e}")
                out = work / "xml" / f"{r['key']}.xml"
                out.write_text(fixed, encoding="utf-8")
                try:
                    bls = ce().page_baselines(out)
                except Exception as e:  # noqa: BLE001
                    die(f"{out} is not parseable XML after fixing: {e}")
                nlines += len(bls)
                missing_bl += len(re.findall(r"<(?:\w+:)?TextLine\b", fixed)) - len(bls)
                lst.write(str(out.resolve()) + "\n")
                keys.append(r["key"])
                if s == "test":
                    link = test_dir / "img" / (r["key"] + r["image"].suffix)
                    link.symlink_to(r["image"].resolve())
                    ce().write_txt(test_dir / "gt_txt" / f"{r['key']}.txt", bls)
                    (test_dir / "gt_xml" / f"{r['key']}.xml").write_text(http_namespace(fixed), encoding="utf-8")
        (work / "splits" / f"{s}.txt").write_text("\n".join(keys) + "\n", encoding="utf-8")
        stats["used"][s] = len(by[s])
        stats["gt_lines"][s] = nlines
        stats["lines_without_baseline"][s] = missing_bl
    with open(test_dir / "manifest.tsv", "w", encoding="utf-8") as man:
        man.write("key\timage\tgt_xml\tgt_lines\n")
        for r in by["test"]:
            n = sum(1 for _ in open(test_dir / "gt_txt" / f"{r['key']}.txt", encoding="utf-8"))
            man.write(f"{r['key']}\t{r['image']}\t{r['xml']}\t{n}\n")

    # Contamination subsets: test pages that kraken's default model did not train on.
    subsets = {}
    for old in (work / "subsets").glob("*.txt"):
        old.unlink()
    if a.blla_lists and ds in ("cbad2019", "muharaf"):
        bl = read_blla_lists(a.blla_lists)
        test = by["test"]
        subsets["blla_heldout_test"] = [r["key"] for r in test if r["blla_path"] in bl["test"]]
        subsets["blla_not_trained"] = [r["key"] for r in test if r["blla_path"] not in bl["train"]]
        stats["test_pages_in_blla_train"] = sum(1 for r in test if r["blla_path"] in bl["train"])
        for name, keys in subsets.items():
            (work / "subsets" / f"{name}.txt").write_text("\n".join(keys) + ("\n" if keys else ""))
        stats["subsets"] = {k: len(v) for k, v in subsets.items()}
        if ds == "muharaf":
            # Extra zero-shot-only set: every Muharaf page in the default model's
            # own test split (never trained on by blla). Overlaps the set0 train
            # split, so it is not used for the fine-tuned model.
            extra = [r for r in recs if r.get("blla_path") in bl["test"]]
            stats["blla_test_pages_all_splits"] = len(extra)
            (work / "splits" / "blla_test_all.txt").write_text(
                "\n".join(sorted(r["key"] for r in extra)) + "\n")
    (work / "prepare_summary.json").write_text(json.dumps(stats, indent=2))
    print(json.dumps(stats))


# ---------------------------------------------------------------- extra test set (muharaf zero-shot)
def cmd_extra_testset(a):
    """Build a second test folder from a list of keys (Muharaf blla_test_all)."""
    work, out = Path(a.work), Path(a.out)
    # one key per line: some Muharaf page names contain spaces ("2015 5-07b El-Khouri_Letter ...")
    keys = [k.strip() for k in Path(a.keys).read_text(encoding="utf-8").splitlines() if k.strip()]
    if a.limit and a.limit > 0:
        keys = keys[: a.limit]
    raw = Path(a.raw)
    recs = {r["key"]: r for r in read_muharaf(raw, a.muharaf_split)}
    if out.exists():
        shutil.rmtree(out)
    for sub in ("img", "gt_txt"):
        (out / sub).mkdir(parents=True)
    with open(out / "manifest.tsv", "w", encoding="utf-8") as man:
        man.write("key\timage\tgt_xml\tgt_lines\n")
        for k in keys:
            r = recs[k]
            fixed = fixed_page_xml(r["xml"].read_text(encoding="utf-8", errors="replace"), r["image"].resolve(), "muharaf")
            tmp = work / "xml" / f"{k}.xml"
            tmp.write_text(fixed, encoding="utf-8")
            bls = ce().page_baselines(tmp)
            ce().write_txt(out / "gt_txt" / f"{k}.txt", bls)
            (out / "img" / (k + r["image"].suffix)).symlink_to(r["image"].resolve())
            man.write(f"{k}\t{r['image']}\t{r['xml']}\t{len(bls)}\n")
    print(f"extra test set: {len(keys)} pages in {out}")


def cmd_split_testset(a):
    """Build a test folder (same layout as prepare's test/) from another DIVA-HisDB split, e.g. public_test."""
    raw, out = Path(a.raw), Path(a.out)
    recs = sorted((r for r in read_diva(raw) if r["split"] == a.split), key=lambda r: r["key"])
    if not recs:
        die(f"DIVA-HisDB: split '{a.split}' is empty")
    if out.exists():
        shutil.rmtree(out)
    for sub in ("img", "gt_txt", "gt_xml", "xml"):
        (out / sub).mkdir(parents=True)
    with open(out / "manifest.tsv", "w", encoding="utf-8") as man:
        man.write("key\timage\tgt_xml\tgt_lines\n")
        for r in recs:
            fixed = fixed_page_xml(r["xml"].read_text(encoding="utf-8", errors="replace"), r["image"].resolve(), "diva")
            tmp = out / "xml" / f"{r['key']}.xml"
            tmp.write_text(fixed, encoding="utf-8")
            bls = ce().page_baselines(tmp)
            ce().write_txt(out / "gt_txt" / f"{r['key']}.txt", bls)
            (out / "gt_xml" / f"{r['key']}.xml").write_text(http_namespace(fixed), encoding="utf-8")
            (out / "img" / (r["key"] + r["image"].suffix)).symlink_to(r["image"].resolve())
            man.write(f"{r['key']}\t{r['image']}\t{r['xml']}\t{len(bls)}\n")
    print(f"{a.split}: {len(recs)} pages in {out}")


# ---------------------------------------------------------------- unpack DIVA
DIVA_ZIP = re.compile(r"^(PAGE-gt|img)-(CB55|CSG18|CSG863)-(.+)\.zip$")
DIVA_WHOLE_ZIP = re.compile(r"^(PAGE-gt|img)-(CB55|CS18|CS863|CSG18|CSG863)\.zip$")
DIVA_OLD_NAMES = {"CS18": "CSG18", "CS863": "CSG863"}


def safe_extract(zf, dest):
    dest = Path(dest).resolve()
    for m in zf.infolist():
        target = (dest / m.filename).resolve()
        if dest not in target.parents and target != dest:
            die(f"unsafe path in zip: {m.filename}")
    zf.extractall(dest)


def cmd_unpack_diva(a):
    raw, out = Path(a.raw), Path(a.out)
    found = {}  # (kind, ms, split) -> Path or (outer zip, member)
    for p in sorted(raw.rglob("*.zip")):
        m = DIVA_ZIP.match(p.name)
        if m and diva_split(m.group(3)):
            found.setdefault((m.group(1), m.group(2), diva_split(m.group(3))), p)
    # The per-split all-*.zip bundles hold the same zips; use them for anything missing.
    for p in sorted(raw.rglob("all-*.zip")):
        with zipfile.ZipFile(p) as z:
            for name in z.namelist():
                m = DIVA_ZIP.match(Path(name).name)
                if m and diva_split(m.group(3)):
                    found.setdefault((m.group(1), m.group(2), diva_split(m.group(3))), (p, name))
    summary = {}
    # Train / validation / public test come as one zip per manuscript with the split as a folder
    # inside (PAGE-gt-CB55.zip: PAGE-gt/{training,validation,public-test}/*.xml; img-CB55.zip:
    # img/<split>/*.jpg), and CSG18 / CSG863 are named CS18 / CS863 there (DIVAHisDB.tar.gz of
    # Zenodo 19127869, checked 2026-11-29). The *-TASK-2.zip files are a different task; skipped.
    for p in sorted(raw.rglob("*.zip")):
        m = DIVA_WHOLE_ZIP.match(p.name)
        if not m:
            continue
        kind, ms = m.group(1), DIVA_OLD_NAMES.get(m.group(2), m.group(2))
        with zipfile.ZipFile(p) as z:
            members = [n for n in z.namelist() if not n.endswith("/")]
            for split in ("train", "val", "public_test"):
                if (kind, ms, split) in found:
                    continue
                pick = [n for n in members if len(Path(n).parts) >= 3 and diva_split(Path(n).parts[-2]) == split]
                if not pick:
                    continue
                dest = out / split / ("page" if kind == "PAGE-gt" else "img") / ms
                if (dest / ".ok").is_file():
                    summary[f"{kind}/{ms}/{split}"] = "already unpacked"
                    continue
                if dest.exists():
                    shutil.rmtree(dest)
                dest.mkdir(parents=True)
                for n in pick:
                    with z.open(n) as fi, open(dest / Path(n).name, "wb") as fo:
                        shutil.copyfileobj(fi, fo)
                (dest / ".ok").write_text(f"{p.relative_to(raw)}\n")
                summary[f"{kind}/{ms}/{split}"] = f"{len(pick)} files from {p.relative_to(raw)}"
    for (kind, ms, split), src in sorted(found.items(), key=lambda kv: kv[0]):
        dest = out / split / ("page" if kind == "PAGE-gt" else "img") / ms
        if (dest / ".ok").is_file():
            summary[f"{kind}/{ms}/{split}"] = "already unpacked"
            continue
        if dest.exists():
            shutil.rmtree(dest)
        dest.mkdir(parents=True)
        if isinstance(src, tuple):
            outer, member = src
            with zipfile.ZipFile(outer) as z:
                tmp = dest / "_inner.zip"
                with z.open(member) as fi, open(tmp, "wb") as fo:
                    shutil.copyfileobj(fi, fo)
            with zipfile.ZipFile(tmp) as zi:
                safe_extract(zi, dest)
            tmp.unlink()
            origin = f"{outer.name}:{member}"
        else:
            with zipfile.ZipFile(src) as z:
                safe_extract(z, dest)
            origin = str(src.relative_to(raw))
        n = sum(1 for p in dest.rglob("*") if p.is_file())
        (dest / ".ok").write_text(origin + "\n")
        summary[f"{kind}/{ms}/{split}"] = f"{n} files from {origin}"
    (out / "unpack_summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))
    counts = {}
    for split in ("train", "val", "public_test", "test"):
        for ms in DIVA_MSS:
            d = out / split / "page" / ms
            counts[f"{split}/{ms}"] = len(list(d.rglob("*.xml"))) if d.is_dir() else 0
    (out / "page_counts.json").write_text(json.dumps(counts, indent=2))
    print("PAGE XML per split/manuscript:", json.dumps(counts))
    if not all(counts[f"test/{ms}"] for ms in DIVA_MSS):
        die("DIVA-HisDB: private-test PAGE ground truth not found for every manuscript")


# ---------------------------------------------------------------- convert
def cmd_convert(a):
    tdir, pred, out = Path(a.test_dir), Path(a.pred), Path(a.out)
    reco = out / "reco_txt"
    reco.mkdir(parents=True, exist_ok=True)
    rows = []
    with open(tdir / "manifest.tsv", encoding="utf-8") as fp:
        next(fp)
        for line in fp:
            rows.append(line.rstrip("\n").split("\t")[0])
    missing, bad, nlines = [], [], 0
    for k in rows:
        lines = []
        pj, px = pred / f"{k}.json", pred / f"{k}.xml"
        try:
            if pj.is_file():
                lines = ce().json_baselines(pj)
            elif px.is_file():
                lines = ce().page_baselines(px)
            else:
                missing.append(k)
        except Exception as e:  # noqa: BLE001 - unreadable prediction counts as empty
            bad.append(f"{k}: {e}")
        nlines += len(lines)
        ce().write_txt(reco / f"{k}.txt", lines)

    def write_lists(name, keys):
        with open(out / f"truth_{name}.lst", "w") as t, open(out / f"reco_{name}.lst", "w") as r, \
                open(out / f"truth_xml_{name}.lst", "w") as tx:
            for k in keys:
                t.write(str((tdir / "gt_txt" / f"{k}.txt").resolve()) + "\n")
                tx.write(str((tdir / "gt_xml" / f"{k}.xml").resolve()) + "\n")
                r.write(str((reco / f"{k}.txt").resolve()) + "\n")
        return len(keys)

    lists = {"test": write_lists("test", rows)}
    for f in sorted(Path(a.subsets).glob("*.txt")) if a.subsets else []:
        keys = [k for k in f.read_text().split() if k in set(rows)]
        lists[f.stem] = write_lists(f.stem, keys)
    # sanity: GT against itself on the first 20 pages
    lists["sanity"] = write_lists("sanity", rows[:20])
    with open(out / "reco_sanity.lst", "w") as r:  # sanity: reco = truth
        for k in rows[:20]:
            r.write(str((tdir / "gt_txt" / f"{k}.txt").resolve()) + "\n")
    summary = {"pages": len(rows), "missing_predictions": len(missing),
               "unreadable_predictions": len(bad), "hypothesis_lines": nlines,
               "lists": lists, "missing_keys": missing[:50], "unreadable": bad[:50]}
    (out / "convert_summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps({k: v for k, v in summary.items() if not isinstance(v, list)}))


# ---------------------------------------------------------------- ketos experiment file
def cmd_expfile(a):
    """ketos experiment file for fine-tuning `--load <model>`.

    Class mapping: every line type and every region type in the data is merged
    into the model's own line/region class(es), as the default model card says
    its training data were ("Region and line types ... merged into single
    classes"). With the default `resize: fail`, ketos aborts if the names do
    not match (kraken/train/blla.py, _fit_class_mapping), so a mismatch is loud.
    Hyperparameters: the segtrain example in the kraken 7.2 docs
    (user_guide/training_segmentation, "Experiment Files"), epochs overridable.
    """
    # kraken 7.2 API (kraken/models/loaders.py, load_models; kraken/models/base.py, user_metadata).
    # UNVERIFIED: not run while writing the pack; stops with the metadata keys if class_mapping is absent.
    from kraken.models import load_models
    models = load_models(a.model, tasks=["segmentation"])
    if not models:
        die(f"no segmentation model in {a.model}")
    cm = models[0].user_metadata.get("class_mapping")
    if not cm or not cm.get("baselines"):
        die(f"model {a.model} has no class_mapping metadata: {models[0].user_metadata.keys()}")

    def mapping(section):
        items = sorted(cm.get(section, {}).items(), key=lambda kv: kv[1])
        if not items:
            return []
        # '*' first so every unseen name falls to the first model class; the
        # explicit names then fix which name is canonical (docs, "Class Mappings").
        return [["*", items[0][1]]] + [[name, idx] for name, idx in items]

    exp = {
        "precision": "32-true",
        "segtrain": {
            "format_type": "xml",
            "checkpoint_path": a.checkpoint_path,
            "weights_format": "safetensors",
            "topline": False,
            "augment": True,
            "line_class_mapping": mapping("baselines"),
            "region_class_mapping": mapping("regions"),
            "quit": "fixed",
            "epochs": a.epochs,
            "lrate": 2e-4,
            "weight_decay": 1e-5,
            "schedule": "cosine",
            "cos_t_max": a.epochs,
            "cos_min_lr": 2e-5,
            "warmup": 200,
        },
    }
    # JSON is valid YAML; ketos reads the file with yaml.safe_load (kraken/ketos/util.py).
    Path(a.out).write_text(json.dumps(exp, indent=2) + "\n")
    print(json.dumps({"model_class_mapping": cm, "experiment_file": a.out}, indent=2))


def cmd_ckpts(a):
    rows = []
    for p in sorted(Path(a.dir).glob("checkpoint_*.ckpt")):
        m = re.match(r"checkpoint_(\d+)-([0-9.]+)\.ckpt$", p.name)
        if m:
            rows.append({"epoch": int(m.group(1)), "val_metric": float(m.group(2)), "file": p.name})
    best = sorted(Path(a.dir).glob("best_*.safetensors"))
    out = {"checkpoints_kept": rows, "best_weights": [b.name for b in best]}
    print(json.dumps(out, indent=2))


# ---------------------------------------------------------------- metrics
def cmd_metrics(a):
    out = {"experiment": "E-B3-05", "dataset": a.dataset, "setting": a.setting,
           "unit": "fraction", "metric_slugs_provisional": True,
           "metric_note": ("metric/cbad-baseline-{p,r,f}: Transkribus BaseLineEvaluationScheme "
                           "v0.1.3 'Avg (over pages) P/R' and 'Resulting F_1' (F from the "
                           "page-averaged P and R), as in E-B3-02."),
           "results": {}}
    for item in a.eval:
        name, path = item.split("=", 1)
        if not os.path.isfile(path):
            out["results"][name] = {"status": "not run"}
            continue
        d = json.loads(Path(path).read_text())
        out["results"][name] = {
            "metric/cbad-baseline-p": d["P"], "metric/cbad-baseline-r": d["R"],
            "metric/cbad-baseline-f": d["F"], "pages_total": d["pages_total"],
            "pages_loaded": d["pages_loaded"], "load_errors": d["load_errors"],
            "gt_lines": d["gt_lines"], "hypo_lines": d["hypo_lines"]}
    for item in a.extra or []:
        k, v = item.split("=", 1)
        try:
            v = json.loads(v)
        except ValueError:
            pass
        out[k] = v
    Path(a.out).write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("unpack-diva"); p.add_argument("--raw", required=True); p.add_argument("--out", required=True)
    p = sp.add_parser("prepare")
    p.add_argument("--dataset", required=True, choices=["cbad2019", "badam", "muharaf", "diva"])
    p.add_argument("--raw", required=True); p.add_argument("--work", required=True)
    p.add_argument("--limit", type=int, default=0); p.add_argument("--val-limit", type=int, default=0)
    p.add_argument("--seed", type=int, default=42); p.add_argument("--val-frac", type=float, default=0.1)
    p.add_argument("--blla-lists"); p.add_argument("--muharaf-split")
    p = sp.add_parser("extra-testset"); p.add_argument("--raw", required=True)
    p.add_argument("--work", required=True); p.add_argument("--keys", required=True)
    p.add_argument("--out", required=True); p.add_argument("--muharaf-split", required=True)
    p.add_argument("--limit", type=int, default=0)
    p = sp.add_parser("split-testset"); p.add_argument("--raw", required=True)
    p.add_argument("--split", default="public_test"); p.add_argument("--out", required=True)
    p = sp.add_parser("convert"); p.add_argument("--test-dir", required=True)
    p.add_argument("--pred", required=True); p.add_argument("--out", required=True); p.add_argument("--subsets")
    p = sp.add_parser("expfile"); p.add_argument("--model", required=True); p.add_argument("--out", required=True)
    p.add_argument("--epochs", type=int, required=True); p.add_argument("--checkpoint-path", required=True)
    p = sp.add_parser("ckpts"); p.add_argument("--dir", required=True)
    p = sp.add_parser("metrics"); p.add_argument("--dataset", required=True); p.add_argument("--setting", required=True)
    p.add_argument("--eval", nargs="+", required=True); p.add_argument("--extra", nargs="*")
    p.add_argument("--out", required=True)
    a = ap.parse_args()
    {"unpack-diva": cmd_unpack_diva, "prepare": cmd_prepare, "extra-testset": cmd_extra_testset,
     "split-testset": cmd_split_testset,
     "convert": cmd_convert, "expfile": cmd_expfile, "ckpts": cmd_ckpts,
     "metrics": cmd_metrics}[a.cmd](a)


if __name__ == "__main__":
    main()
