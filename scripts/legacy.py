#!/usr/bin/env python3
"""Legacy migration: the old LTU library becomes hints and staged leads.

Rules are in HANDOVER.md section 14. Nothing here writes a card: legacy
material is a hint for agents, never a source.

Subcommands
  snapshot <old-repo>   copy the old library and research docs into legacy/
  verify-ids            check legacy DOIs / arXiv ids against Crossref / arXiv
  build                 write legacy/mapping.csv, legacy/leads/<block>/*.json,
                        legacy/seed_hints.json
  release <block>       copy that block's staged leads into leads/inbox/
  stats                 print counts per block

Paths come from KB_ROOT and DATA_ROOT (HANDOVER section 10); both default to
this checkout.
"""
import argparse
import csv
import datetime as dt
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

KB_ROOT = Path(os.environ.get("KB_ROOT") or Path(__file__).resolve().parents[1])
DATA_ROOT = Path(os.environ.get("DATA_ROOT") or KB_ROOT / "data")
LEGACY = KB_ROOT / "legacy"
CACHE = DATA_ROOT / "_cache"
USER_AGENT = "layout-kb-legacy-check/0.1"

CARD_DIRS = {"datasets": "dataset", "methods": "method", "tools": "tool",
             "papers": "paper", "surveys": "survey"}

SNAPSHOT_DOCS = [
    "docs/01_original_prompt/literature_study.md",
    "docs/01_original_prompt/comprehensive_literature_review.md",
    "docs/01_original_prompt/datasets_and_tools.md",
    "docs/01_original_prompt/layout_analysis_datasets.md",
    "docs/01_original_prompt/complex_historical_datasets.md",
    "docs/01_original_prompt/missing_script_datasets.md",
    "docs/01_original_prompt/text_line_detection_2024_2025.md",
    "docs/01_original_prompt/url_verification.md",
    "docs/02_classical_methods/layout_analysis_methods.md",
    "docs/02_classical_methods/text_line_methods.md",
    "docs/02_classical_methods/tools_and_repos.md",
    "docs/02_classical_methods/competitions_2003_2013.md",
    "docs/03_reading_order/reading_order_notes.md",
    "docs/deep-research-gemini/document_analysis_papers_extraction.md",
]
SNAPSHOT_EXTRA = [
    "library/registry/datasets.csv",
    "library/registry/tools.csv",
    "library/registry/papers.bib",
    "library/_meta/lessons.md",
]

# --------------------------------------------------------------------------
# Mapping rules: old card -> (block, scope). Scope "out" means no lead.
# Edit here, re-run `build`, review legacy/mapping.csv.
# --------------------------------------------------------------------------

# Default per (topic number, card type); overridden by RULES below.
DEFAULTS = {
    ("01", "paper"): (None, "out"), ("01", "tool"): (None, "out"),
    ("01", "dataset"): (None, "out"),
    ("02", "dataset"): ("B7", "in"), ("02", "method"): ("B2", "unsure"),
    ("02", "paper"): ("B2", "in"), ("02", "tool"): ("B2", "in"),
    ("03", "dataset"): ("B3", "in"), ("03", "method"): ("B3", "in"),
    ("03", "paper"): ("B3", "in"), ("03", "tool"): ("B3", "in"),
    ("03", "survey"): ("B3", "in"),
    ("05", "dataset"): ("B5", "in"),
    ("06", "method"): ("B4", "in"),
    ("07", "paper"): ("B7", "unsure"),
}

RULES = {
    # topic 01 preprocessing: out of scope except degradation material (B8)
    "datasets/sdadds-guelma": ("B8", "unsure"),
    "papers/kefali-2025-sdadds-guelma": ("B8", "unsure"),
    "papers/vidal-gorene-2025-fire-damaged": ("B8", "unsure"),
    # topic 02 layout analysis
    "datasets/diva-hisdb": ("B3", "in"),
    "datasets/docbank": ("B1", "in"),
    "datasets/doclaynet": ("B1", "in"),
    "datasets/publaynet": ("B1", "in"),
    "datasets/prima": ("B0", "in"),
    "datasets/textbite": ("B4", "in"),
    "methods/dhsegment": ("B3", "in"),
    "methods/dit": ("B2", "in"),
    "methods/doc-ufcn": ("B3", "in"),
    "methods/layoutlmv3": ("B2", "in"),
    "methods/p2pala-method": ("B3", "in"),
    "methods/rlsa": ("B0", "in"),
    "methods/seghist": ("B3", "in"),
    "methods/t-recs": ("B5", "in"),
    "methods/tab-stop": ("B0", "in"),
    "methods/watershed": ("B0", "unsure"),
    "methods/whitespace-rectangles": ("B0", "in"),
    "methods/xy-cut": ("B0", "in"),
    "papers/ares-oliveira-2018-dhsegment": ("B3", "in"),
    "papers/breuel-2003-whitespace": ("B0", "in"),
    "papers/ha-1995-xy-cut": ("B0", "in"),
    "papers/nikolaidou-2022-survey": ("B7", "in"),
    "papers/simistira-2016-divahisdb": ("B3", "in"),
    "papers/sterzinger-2025-fewshot": ("B3", "in"),
    "tools/dhsegment-torch": ("B3", "in"),
    "tools/gamera": ("B0", "in"),
    "tools/larex": ("B7", "in"),
    "tools/laypa": ("B3", "in"),
    "tools/p2pala": ("B3", "in"),
    "tools/prima-tools": ("B0", "in"),
    "tools/diva-tools": ("B3", "in"),
    "tools/sam": ("B2", "unsure"),
    # topic 03 text lines: classical page-segmentation items belong to B0
    "methods/docstrum": ("B0", "in"),
    "methods/voronoi": ("B0", "in"),
    "methods/projection-profiles": ("B0", "in"),
    "papers/kise-1998-voronoi": ("B0", "in"),
    "papers/ogorman-1993-docstrum": ("B0", "in"),
    # topic 07 HTR/OCR: only what carries a layout stage
    "papers/kiessling-2020-kraken": ("B3", "in"),
    "papers/meghana-2025-trocr-line-detection": ("B3", "unsure"),
    "papers/saeed-2024-muharaf": ("B7", "in"),
    "datasets/finnish-church-records": ("B5", "unsure"),
    "datasets/churro-ds": ("B4", "unsure"),
    "tools/kraken": ("B3", "in"),
    "tools/tesseract": ("B0", "in"),
    "tools/ocropus": ("B0", "unsure"),
    "tools/surya": ("B2", "in"),
    "tools/doctr": ("B2", "unsure"),
    "tools/ocr4all": ("B7", "unsure"),
    "tools/calamari": (None, "out"),
}

# Dataset card -> legacy paper card that introduces it.
DATASET_PAPER = {
    "sdadds-guelma": "kefali-2025-sdadds-guelma",
    "diva-hisdb": "simistira-2016-divahisdb",
    "cbad-2017": "diem-2017-cbad",
    "cbad-2019": "diem-2019-cbad",
    "badam": "kiessling-2019-badam",
    "muharaf": "saeed-2024-muharaf",
    "u-diads-tl": "zottin-2025-fest",
}

# Papers named as later-block seeds in HANDOVER section 12: hop 0, priority 1.
LATER_SEEDS = {
    "papers/li-2022-dit", "papers/huang-2022-layoutlmv3",
    "papers/ares-oliveira-2018-dhsegment", "papers/gruning-2019-arunet",
    "papers/diem-2017-cbad", "papers/diem-2019-cbad",
    "methods/layoutreader", "datasets/pubtables-1m",
}

# Extra hints attached by hand: (card key, normalised title of the target).
EXTRA_HINTS = [
    ("methods/xy-cut", "hierarchicalrepresentationofopticallyscanneddocuments",
     "Legacy card credits XY-cut to Ha, Haralick & Phillips (1995); this seed "
     "names Nagy & Seth (1984) as the origin. Settle the attribution from the "
     "primary sources."),
]

LAYOUT_ANNOTATIONS = {"regions", "tables", "reading_order"}
LINE_ANNOTATIONS = {"lines", "baselines"}
LAYOUT_CAPABILITIES = {"layout", "text_line", "table", "reading_order"}

REFERENCE_DOCS = [
    ("docs/02_classical_methods/layout_analysis_methods.md", "B0"),
    ("docs/02_classical_methods/competitions_2003_2013.md", "B0"),
    ("docs/02_classical_methods/text_line_methods.md", "B3"),
]
REF_OUT = re.compile(r"binari[sz]|dibco", re.I)
REF_UNSURE = re.compile(r"\b(gabor|wavelets?|cursive|watershed|texture|border noise)\b", re.I)
REF_B5 = re.compile(r"\btable", re.I)
REF_B3 = re.compile(r"handwrit|text[- ]?line|line segmentation|line detection|"
                    r"line extraction|baseline", re.I)

BLOCK_DIRS = {
    "B0": "B0-foundations", "B1": "B1-datasets", "B2": "B2-region-detection",
    "B3": "B3-text-lines", "B4": "B4-reading-order", "B5": "B5-tables",
    "B6": "B6-vlm-parsers", "B7": "B7-domain-layouts", "B8": "B8-robustness",
}


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------

def norm(title):
    return re.sub(r"[^a-z0-9]", "", (title or "").lower())


def slugify(text, words=7):
    parts = re.sub(r"[^a-z0-9]+", " ", text.lower()).split()
    return "-".join(parts[:words])


def quoted_titles(text):
    out = []
    for m in re.finditer(r"[\"\u201c]([^\"\u201d\n]{6,})[\"\u201d]", text):
        out.append(re.sub(r"\s+", " ", m.group(1)).strip().rstrip(".,"))
    return out


def section(body, name):
    m = re.search(r"^## %s\s*\n(.*?)(?=^## |\Z)" % re.escape(name), body, re.S | re.M)
    return m.group(1) if m else ""


def read_card(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n?", text, re.S)
    if not m:
        return None, text
    return yaml.safe_load(m.group(1)) or {}, text[m.end():]


def strip_graph(text):
    text = re.sub(r"\n*## Graph\s*\n<!-- kg:start.*?<!-- kg:end -->\s*", "\n", text, flags=re.S)
    return text.rstrip() + "\n"


def rel(path):
    return path.relative_to(KB_ROOT).as_posix()


def source_info():
    p = LEGACY / "SOURCE.json"
    if not p.exists():
        sys.exit("legacy/SOURCE.json missing: run `legacy.py snapshot <old-repo>` first")
    return json.loads(p.read_text())


# --------------------------------------------------------------------------
# snapshot
# --------------------------------------------------------------------------

def cmd_snapshot(args):
    src = Path(args.src).resolve()
    if not (src / "library" / "topics").is_dir():
        sys.exit(f"{src} does not look like the old library repo")
    head = subprocess.run(["git", "-C", str(src), "rev-parse", "HEAD"],
                          capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "-C", str(src), "status", "--porcelain"],
                           capture_output=True, text=True).stdout.splitlines()
    for sub in ("library", "docs"):
        shutil.rmtree(LEGACY / sub, ignore_errors=True)
    copied = 0
    for topic in sorted((src / "library" / "topics").iterdir()):
        if not topic.is_dir():
            continue
        files = [topic / "_topic.md"]
        for kind in CARD_DIRS:
            files += sorted((topic / kind).glob("*.md")) if (topic / kind).is_dir() else []
        for f in files:
            if not f.exists():
                continue
            dest = LEGACY / f.relative_to(src)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(strip_graph(f.read_text(encoding="utf-8")), encoding="utf-8")
            copied += 1
    for name in SNAPSHOT_DOCS + SNAPSHOT_EXTRA:
        f = src / name
        if not f.exists():
            print(f"  missing in source, skipped: {name}")
            continue
        dest = LEGACY / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(f, dest)
        copied += 1
    info = {
        "source_repo": src.name,
        "source_commit": head,
        "source_uncommitted_paths": len(dirty),
        "snapshot_taken": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "files": copied,
        "note": "Working tree copied as found. Generated '## Graph' blocks were "
                "stripped from cards; nothing else was edited.",
    }
    (LEGACY / "SOURCE.json").write_text(json.dumps(info, indent=2) + "\n")
    print(f"snapshot: {copied} files from {src.name}@{head[:7]} "
          f"(+{len(dirty)} uncommitted paths)")


# --------------------------------------------------------------------------
# load the snapshot
# --------------------------------------------------------------------------

def load_cards():
    cards = {}
    for path in sorted((LEGACY / "library" / "topics").glob("*/*/*.md")):
        kind = path.parent.name
        if kind not in CARD_DIRS:
            continue
        fm, body = read_card(path)
        if fm is None:
            continue
        key = f"{kind}/{path.stem}"
        topic = path.parts[-3][:2]
        ctype = CARD_DIRS[kind]
        cards[key] = {"key": key, "slug": path.stem, "type": ctype, "topic": topic,
                      "path": rel(path), "fm": fm, "body": body,
                      "name": fm.get("name") or fm.get("title") or path.stem}
    return cards


def card_rule(card):
    """(block, scope, reason) for one legacy card."""
    if card["key"] in RULES:
        block, scope = RULES[card["key"]]
        return block, scope, "explicit rule"
    fm, ctype, topic = card["fm"], card["type"], card["topic"]
    if ctype == "dataset" and topic == "07":
        ann = set(fm.get("annotation_type") or [])
        if ann & LAYOUT_ANNOTATIONS:
            return "B7", "in", "has region/table/reading-order annotations"
        if ann & LINE_ANNOTATIONS:
            return "B7", "unsure", "HTR dataset with line annotations only"
        return None, "out", "recognition-only dataset (no layout annotations)"
    if ctype == "tool" and topic == "07":
        caps = set(fm.get("capabilities") or [])
        if caps & LAYOUT_CAPABILITIES:
            return "B7", "unsure", "OCR/HTR tool with a layout stage"
        return None, "out", "recognition-only tool"
    block, scope = DEFAULTS.get((topic, ctype), (None, "out"))
    return block, scope, f"default for topic {topic} {ctype}"


def parse_references(doc_rel):
    path = LEGACY / doc_rel
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^## (?:\d+\.\s*)?References\s*\n(.*)\Z", text, re.S | re.M)
    if not m:
        return []
    block = re.split(r"^## ", m.group(1), flags=re.M)[0]
    refs = []
    for n, entry in re.findall(r"^\s*(\d+)\.\s+(.*?)(?=^\s*\d+\.\s|\Z)", block, re.S | re.M):
        entry = re.sub(r"\s+", " ", entry).strip()
        titles = quoted_titles(entry)
        if not titles:
            continue
        years = re.findall(r"\b(1[89]\d\d|20\d\d)\b", entry)
        refs.append({"n": int(n), "title": titles[0], "citation": entry,
                     "year": int(years[0]) if years else None,
                     "doc": "legacy/" + doc_rel})
    return refs


def load_seeds():
    """Seed leads from the jsonl block in HANDOVER.md section 12."""
    text = (KB_ROOT / "HANDOVER.md").read_text(encoding="utf-8")
    m = re.search(r"```jsonl\n(.*?)```", text, re.S)
    seeds = [json.loads(line) for line in m.group(1).splitlines() if line.strip()]
    return seeds


def load_id_checks():
    p = LEGACY / "id_check.csv"
    if not p.exists():
        return {}
    with p.open(newline="", encoding="utf-8") as fh:
        return {(r["id_type"], r["id"]): r for r in csv.DictReader(fh)}


# --------------------------------------------------------------------------
# verify-ids
# --------------------------------------------------------------------------

def fetch(url):
    CACHE.mkdir(parents=True, exist_ok=True)
    cpath = CACHE / (hashlib.sha1(url.encode()).hexdigest() + ".txt")
    if cpath.exists():
        return cpath.read_text(encoding="utf-8")
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=30) as resp:
                body = resp.read().decode("utf-8", "replace")
            cpath.write_text(body, encoding="utf-8")
            time.sleep(0.4)
            return body
        except urllib.error.HTTPError as e:
            if e.code == 404:
                cpath.write_text("", encoding="utf-8")
                return ""
            if e.code == 429:
                time.sleep(5 * (attempt + 1))
                continue
            raise
    raise RuntimeError(f"gave up on {url}")


def registry_title(id_type, ident):
    if id_type == "doi":
        body = fetch("https://api.crossref.org/works/" + urllib.parse.quote(ident, safe="/"))
        if not body:
            return None
        titles = json.loads(body)["message"].get("title") or []
        return titles[0] if titles else None
    body = fetch("https://export.arxiv.org/api/query?id_list=" + urllib.parse.quote(ident))
    m = re.search(r"<entry>.*?<title>(.*?)</title>", body, re.S)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else None


def cmd_verify_ids(args):
    cards = load_cards()
    rows = []
    for card in cards.values():
        if card["type"] != "paper":
            continue
        fm = card["fm"]
        for id_type in ("arxiv", "doi"):
            ident = str(fm.get(id_type) or "").strip()
            if not ident:
                continue
            legacy_title = str(fm.get("title") or "")
            try:
                found = registry_title(id_type, ident)
            except Exception as e:  # network trouble is recorded, not hidden
                rows.append([card["path"], id_type, ident, legacy_title, "", "",
                             "error", str(e)[:80]])
                continue
            if not found:
                rows.append([card["path"], id_type, ident, legacy_title, "", "",
                             "not-found", ""])
                continue
            a, b = norm(legacy_title), norm(found)
            sim = difflib.SequenceMatcher(None, a, b).ratio()
            contained = bool(a and b) and (a in b or b in a)
            result = "match" if sim >= 0.9 or contained else "mismatch"
            rows.append([card["path"], id_type, ident, legacy_title, found,
                         f"{sim:.2f}", result, ""])
    rows.sort()
    with (LEGACY / "id_check.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["legacy_path", "id_type", "id", "legacy_title", "registry_title",
                    "similarity", "result", "error"])
        w.writerows(rows)
    tally = {}
    for r in rows:
        tally[r[6]] = tally.get(r[6], 0) + 1
    print("id check:", tally)
    for r in rows:
        if r[6] != "match":
            print(f"  {r[6]:9s} {r[1]} {r[2]}\n            legacy:   {r[3]}\n            registry: {r[4]}")


# --------------------------------------------------------------------------
# build
# --------------------------------------------------------------------------

class Cand:
    """One paper to read, with every legacy hint that points at it."""

    def __init__(self, title):
        self.title = title
        self.block = None
        self.scopes = []
        self.hints = []
        self.covers = []
        self.notes = []
        self.meta = {}
        self.resolve = None
        self.seed = None          # seed lead dict from HANDOVER
        self.later_seed = False
        self.from_card = False
        self.ref_only = False
        self.slug = None

    def add_hint(self, path):
        if path not in self.hints:
            self.hints.append(path)

    def scope(self):
        if "in" in self.scopes:
            return "in"
        return "unsure"


def cmd_build(args):
    info = source_info()
    cards = load_cards()
    seeds = load_seeds()
    checks = load_id_checks()
    created = info["snapshot_taken"]

    cands = {}       # normalised title (or resolve key) -> Cand
    by_paper = {}    # legacy paper slug -> Cand
    mapping = []     # rows for mapping.csv

    def row(card, action, lead="", reason="", block=None, scope=None):
        b, s, why = card_rule(card)
        mapping.append({"legacy_path": card["path"], "legacy_type": card["type"],
                        "name": card["name"], "block": block or b or "",
                        "scope": scope or s, "action": action, "lead": lead,
                        "reason": reason or why})

    def get(title, key=None):
        k = key or norm(title)
        if k not in cands:
            cands[k] = Cand(title)
        return cands[k]

    # 1. seeds first, so legacy items that match a seed become hints on it
    for seed in seeds:
        title = (seed.get("params") or {}).get("title")
        if seed["kind"] != "read_paper" or not title:
            continue
        c = get(title)
        c.seed, c.block = seed, seed["block"]

    pending_rows = []   # (card, cand) resolved to lead names once those exist

    def attach(card, cand, cover):
        block, scope, _ = card_rule(card)
        cand.add_hint(card["path"])
        if cover not in cand.covers:
            cand.covers.append(cover)
        cand.scopes.append(scope)
        if cand.block is None:
            cand.block = block
        if card["key"] in LATER_SEEDS:
            cand.later_seed = True
        pending_rows.append((card, cand))

    # 2. paper cards
    for card in cards.values():
        if card["type"] != "paper":
            continue
        block, scope, why = card_rule(card)
        if scope == "out":
            row(card, "hold", reason="out of scope: " + why)
            continue
        fm = card["fm"]
        c = get(str(fm.get("title")))
        c.from_card, c.slug = True, c.slug or card["slug"]
        for k in ("doi", "arxiv", "year", "venue"):
            if fm.get(k):
                c.meta[k] = str(fm[k]) if k != "year" else fm[k]
        if fm.get("authors"):
            c.meta["authors"] = list(fm["authors"])
        by_paper[card["slug"]] = c
        attach(card, c, f"paper: {card['name']}")

    def resolve_cand(card, cover):
        """Candidate for a method/dataset card that has no paper card.

        Method cards list the introducing paper first. Dataset cards also list
        papers that merely use the dataset, so only a line labelled as the
        dataset's own paper counts.
        """
        fm = card["fm"]
        src = section(card["body"], "Sources")
        lines = [l for l in src.splitlines() if re.search(r"[\"\u201c]", l)
                 and not re.search(r"Originally extracted|Reported in", l)]
        if card["type"] == "dataset":
            lines = [l for l in lines
                     if re.match(r"\s*-\s*(Key paper|Paper|Competition paper)\s*:", l)]
        lines = lines[:1]
        titles = quoted_titles("\n".join(lines))
        if titles:
            c = get(titles[0])
            c.meta.setdefault("citation_in_legacy", lines[0].strip("- ").strip())
        else:
            c = get(None, key="resolve:" + card["key"])
            c.resolve = {k: v for k, v in {
                "name": card["name"],
                "year": fm.get("year") or fm.get("year_introduced"),
                "authors": fm.get("authors") or None,
                "url": fm.get("url"),
            }.items() if v}
            c.notes.append("Legacy card names no paper title. Resolve the paper that "
                           "introduces this item through the section 10 APIs; if none "
                           "exists, set the lead dead with the reason.")
            c.slug = c.slug or card["slug"]
        attach(card, c, cover)

    # 3. method cards
    for card in cards.values():
        if card["type"] != "method":
            continue
        _, scope, why = card_rule(card)
        if scope == "out":
            row(card, "hold", reason="out of scope: " + why)
            continue
        kp = str(card["fm"].get("key_paper") or "")
        cover = f"method: {card['name']}"
        if kp in by_paper:
            attach(card, by_paper[kp], cover)
        else:
            resolve_cand(card, cover)

    # 4. dataset cards
    for card in cards.values():
        if card["type"] != "dataset":
            continue
        _, scope, why = card_rule(card)
        if scope == "out":
            row(card, "hold", reason="out of scope: " + why)
            continue
        cover = f"dataset: {card['name']}"
        paper = DATASET_PAPER.get(card["slug"])
        if paper in by_paper:
            attach(card, by_paper[paper], cover)
        else:
            resolve_cand(card, cover)

    # 5. hand-written extra hints
    for key, target, note in EXTRA_HINTS:
        if key in cards and target in cands:
            cands[target].add_hint(cards[key]["path"])
            cands[target].covers.append(f"{cards[key]['type']}: {cards[key]['name']}")
            cands[target].notes.append(note)

    # 6. reference lists of the long docs
    ref_rows = []
    for doc, default_block in REFERENCE_DOCS:
        for ref in parse_references(doc):
            title = ref["title"]
            tag = f"{ref['doc']}#ref-{ref['n']}"
            if REF_OUT.search(title):
                ref_rows.append((tag, title, "", "out", "hold", None,
                                 "out of scope: binarization"))
                continue
            scope = "unsure" if REF_UNSURE.search(title) else "in"
            block = ("B5" if REF_B5.search(title) else
                     "B3" if REF_B3.search(title) else default_block)
            k = norm(title)
            prev = cands.get(k)
            if (prev is not None and prev.ref_only and ref["year"]
                    and prev.meta.get("year") not in (None, ref["year"])):
                k += str(ref["year"])     # same title, different year: two papers
            new = k not in cands
            c = get(title, key=k)
            if new:
                c.ref_only = True
            c.add_hint(ref["doc"])
            c.scopes.append(scope)
            c.meta.setdefault("citation_in_legacy", ref["citation"])
            if ref["year"]:
                c.meta.setdefault("year", ref["year"])
            if c.block is None:
                c.block = block
            ref_rows.append((tag, title, block, scope, None, c, "reference list entry"))

    def checked_ids(c):
        """Legacy ids that the registry confirmed, plus notes on the rest.

        An id that failed the check is dropped from the lead so that it cannot
        be copied onward; the note says what the registry returned instead.
        """
        ids, notes = {}, []
        for k in ("arxiv", "doi"):
            ident = c.meta.get(k)
            if not ident:
                continue
            chk = checks.get((k, ident))
            if chk is None:
                ids[k] = ident
                ids.setdefault("id_check", {})[k] = "unchecked"
            elif chk["result"] == "match":
                ids[k] = ident
                ids.setdefault("id_check", {})[k] = "match"
            elif chk["result"] == "mismatch":
                notes.append(f"Legacy {k} {ident} resolves at the registry to "
                             f"\"{chk['registry_title']}\", not to the legacy title; "
                             f"it was dropped. Resolve the paper by title.")
            else:
                notes.append(f"Legacy {k} {ident} was not found at the registry "
                             f"({chk['result']}); it was dropped. Resolve the paper by title.")
        return ids, notes

    # ---- write leads ----
    leads_dir = LEGACY / "leads"
    shutil.rmtree(leads_dir, ignore_errors=True)
    seed_hints = {}
    lead_name = {}
    used = set()
    for c in cands.values():
        if not c.hints:
            continue          # a seed with no legacy material
        if c.seed is not None:
            ids, id_notes = checked_ids(c)
            notes = c.notes + id_notes
            seed_hints[c.seed["id"]] = {
                "legacy": c.hints, "covers": c.covers, **ids,
                **({"note": " ".join(notes)} if notes else {}),
            }
            lead_name[id(c)] = ("seed-hint", c.seed["id"])
            continue
        block = c.block or "B7"
        scope = c.scope()
        slug = c.slug or slugify(c.title or "untitled")
        name = f"legacy-{block}-{slug}"
        n = 2
        while name in used:
            name = f"legacy-{block}-{slug}-{n}"
            n += 1
        used.add(name)
        params = {}
        target = "title"
        if c.title:
            params["title"] = c.title
        for k in ("authors", "year", "venue", "citation_in_legacy"):
            if k in c.meta:
                params[k] = c.meta[k]
        ids, id_notes = checked_ids(c)
        params.update(ids)
        if ids.get("id_check", {}).get("arxiv") == "match":
            target = "paper/arxiv-" + ids["arxiv"]
        if c.resolve:
            params["resolve"] = c.resolve
        params["covers"] = c.covers or ["paper: " + (c.title or "")]
        params["legacy"] = c.hints
        params["legacy_scope"] = scope
        notes = c.notes + id_notes
        if notes:
            params["note"] = " ".join(notes)
        lead = {
            "id": None, "block": block, "kind": "read_paper", "target": target,
            "params": params,
            "priority": 1 if c.later_seed else (2 if c.from_card or c.covers else 3),
            "status": "open", "hop": 0 if c.later_seed else 1, "from": "legacy",
            "created_by": "legacy-import", "created": created,
            "assigned_to": None, "outcome": None,
        }
        if scope == "unsure" and not c.later_seed:
            lead["priority"] = 3
        out = leads_dir / block / f"{name}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(lead, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        lead_name[id(c)] = ("lead", rel(out))

    for card, cand in pending_rows:
        action, ref = lead_name[id(cand)]
        row(card, action, lead=ref, block=cand.block if action == "lead" else None)

    # ---- tools -> check_code ----
    for card in cards.values():
        if card["type"] != "tool":
            continue
        block, scope, why = card_rule(card)
        if scope == "out":
            row(card, "hold", reason="out of scope: " + why)
            continue
        url = str(card["fm"].get("url") or "")
        m = re.match(r"https?://github\.com/([^/\s]+)/([^/\s#?]+)/?$", url)
        if not m:
            row(card, "hold", reason="no single GitHub repo at the legacy URL, so no "
                "code/<owner>-<repo> id can be formed (owner decision needed)")
            continue
        slug = re.sub(r"[^a-z0-9]+", "-", f"{m.group(1)}-{m.group(2)}".lower()).strip("-")
        lead = {
            "id": None, "block": block, "kind": "check_code", "target": "code/" + slug,
            "params": {"url": url, "covers": [f"tool: {card['name']}"],
                       "legacy": [card["path"]], "legacy_scope": scope},
            "priority": 2 if scope == "in" else 3, "status": "open", "hop": 1,
            "from": "legacy", "created_by": "legacy-import", "created": created,
            "assigned_to": None, "outcome": None,
        }
        out = leads_dir / block / f"legacy-{block}-code-{card['slug']}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(lead, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        row(card, "lead", lead=rel(out))

    # ---- survey cards: no card type in the new base ----
    for card in cards.values():
        if card["type"] == "survey":
            row(card, "hold", reason="mini-survey has no card type; its papers are "
                "covered by their own leads. Curator may read it as a hint for the "
                "block index")

    for tag, title, block, scope, action, cand, why in ref_rows:
        if cand is not None:
            action, ref = lead_name[id(cand)]
        else:
            ref = ""
        mapping.append({"legacy_path": tag, "legacy_type": "reference", "name": title,
                        "block": (cand.block if cand is not None and action == "lead" else block) or "",
                        "scope": scope, "action": action, "lead": ref, "reason": why})

    mapping.sort(key=lambda r: (r["legacy_type"] == "reference", r["block"] or "ZZ",
                                r["legacy_type"], r["legacy_path"]))
    cols = ["legacy_path", "legacy_type", "name", "block", "scope", "action", "lead", "reason"]
    with (LEGACY / "mapping.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(mapping)
    (LEGACY / "seed_hints.json").write_text(
        json.dumps(seed_hints, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"build: {len(mapping)} mapping rows, "
          f"{sum(1 for _ in leads_dir.glob('*/*.json'))} staged leads, "
          f"{len(seed_hints)} seeds with hints")
    cmd_stats(args)


# --------------------------------------------------------------------------
# release / stats
# --------------------------------------------------------------------------

def cmd_release(args):
    block = args.block.upper()
    src = LEGACY / "leads" / block
    if not src.is_dir():
        sys.exit(f"no staged leads for {block}")
    log = LEGACY / "released.json"
    released = json.loads(log.read_text()) if log.exists() else {}
    if block in released and not args.force:
        sys.exit(f"{block} was already released on {released[block]['date']} "
                 f"(--force to copy again)")
    inbox = KB_ROOT / "leads" / "inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    names = []
    already = set((released.get("individual") or {}).get("files", []))
    for f in sorted(src.glob("*.json")):
        if f.name in already:      # queued one by one earlier, on the owner's request
            continue
        shutil.copyfile(f, inbox / f.name)
        names.append(f.name)
    released[block] = {"date": dt.date.today().isoformat(), "leads": len(names)}
    log.write_text(json.dumps(released, indent=2, sort_keys=True) + "\n")
    print(f"released {len(names)} leads for {block} into leads/inbox/")


def cmd_stats(args):
    p = LEGACY / "mapping.csv"
    if not p.exists():
        sys.exit("run build first")
    with p.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    cards = [r for r in rows if r["legacy_type"] != "reference"]
    refs = [r for r in rows if r["legacy_type"] == "reference"]
    print(f"legacy cards: {len(cards)}   reference entries: {len(refs)}")
    print("block  leads(read_paper/check_code)  cards->lead  cards->seed  refs->lead")
    for block in list(BLOCK_DIRS) + [""]:
        d = LEGACY / "leads" / block if block else None
        rp = cc = 0
        if d and d.is_dir():
            for f in d.glob("*.json"):
                k = json.loads(f.read_text())["kind"]
                rp += k == "read_paper"
                cc += k == "check_code"
        cl = sum(1 for r in cards if r["block"] == block and r["action"] == "lead")
        cs = sum(1 for r in cards if r["block"] == block and r["action"] == "seed-hint")
        rl = sum(1 for r in refs if r["block"] == block and r["action"] == "lead")
        if block:
            print(f"{block:5s}  {rp:3d} / {cc:<3d}                     {cl:4d}        {cs:4d}       {rl:4d}")
    held = [r for r in rows if r["action"] == "hold"]
    print(f"held (no lead): {sum(1 for r in held if r['legacy_type'] != 'reference')} cards, "
          f"{sum(1 for r in held if r['legacy_type'] == 'reference')} references")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("snapshot"); s.add_argument("src"); s.set_defaults(fn=cmd_snapshot)
    s = sub.add_parser("verify-ids"); s.set_defaults(fn=cmd_verify_ids)
    s = sub.add_parser("build"); s.set_defaults(fn=cmd_build)
    s = sub.add_parser("release"); s.add_argument("block")
    s.add_argument("--force", action="store_true"); s.set_defaults(fn=cmd_release)
    s = sub.add_parser("stats"); s.set_defaults(fn=cmd_stats)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
