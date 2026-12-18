#!/usr/bin/env python3
"""Card checker (HANDOVER sections 6.1-6.3 and rule 7.11).

  python3 scripts/check_cards.py                 # every card under cards/
  python3 scripts/check_cards.py cards/methods/x.md cards/datasets/y.md
  python3 scripts/check_cards.py --block B0      # cards whose `blocks` include B0
  python3 scripts/check_cards.py --json          # machine-readable report

Checks, per card:
  - frontmatter present and parses as YAML, with every required field
  - `type`, `status`, `scope` take allowed values; `dead_reason` set when dead
  - `id` is `<type>/<slug>`, the slug uses allowed characters, and the file
    lives at `cards/<type>s/<slug>.md`
  - `sources` is a non-empty list of {url, where}; no source points into legacy/
  - `links` are well-formed ids
  - every claim line in the body ends with a source tag [sN] (several allowed,
    e.g. [s1][s3] or [s1, s3]) and every N exists in `sources`

Lines that are not claims are exempt: blank lines, headings, table header and
separator rows, lines ending in ":" that introduce a list, code fences and
their contents, horizontal rules, everything under an "Open questions" heading
(rule 7.1 sends unsourced points there) and the dataset agent's "Local copy"
section (our own measurements, recorded with paths and checksums).

Exit code 0 when every checked card passes, 1 otherwise. Reads only.
"""
import argparse
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "cards"

REQUIRED = ["id", "type", "title", "aliases", "blocks", "status", "scope",
            "sources", "links", "created_by", "updated", "dead_reason"]
TYPES = {"paper", "dataset", "method", "concept", "metric", "code"}
STATUSES = {"found", "verified", "reproduced", "dead"}
SCOPES = {"in", "unsure", "out"}
BLOCKS = {f"B{i}" for i in range(9)}
SLUG = {"paper": re.compile(r"^[a-z0-9][a-z0-9.\-]*$")}  # arXiv ids keep their dot
SLUG_DEFAULT = re.compile(r"^[a-z0-9][a-z0-9\-]*$")
ID_RE = re.compile(r"^(paper|dataset|method|concept|metric|code)/[a-z0-9][a-z0-9.\-]*$")
TAG_GROUP = re.compile(r"\[(s\d+(?:\s*,\s*s\d+)*)\]")
TRAILING_TAGS = re.compile(r"(?:\s*\[s\d+(?:\s*,\s*s\d+)*\])+[\s.;,)]*$")
EXEMPT_SECTIONS = re.compile(r"^#+\s*(open questions|local copy)", re.I)
SEPARATOR = re.compile(r"\|?[\s:|-]+\|?")


def split_frontmatter(text):
    if not text.startswith("---"):
        return None, text, 0
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?", text, re.S)
    if not m:
        return None, text, 0
    return m.group(1), text[m.end():], m.group(0).count("\n")


def check_card(path):
    errs = []
    rel = path.relative_to(ROOT).as_posix()
    text = path.read_text(encoding="utf-8")
    fm_text, body, offset = split_frontmatter(text)
    if fm_text is None:
        return rel, None, ["no frontmatter block (--- ... ---) at the top"]
    try:
        fm = yaml.safe_load(fm_text) or {}
    except yaml.YAMLError as e:
        return rel, None, [f"frontmatter is not valid YAML: {str(e).splitlines()[0]}"]
    if not isinstance(fm, dict):
        return rel, None, ["frontmatter is not a mapping"]

    for f in REQUIRED:
        if f not in fm:
            errs.append(f"missing field `{f}`")

    ctype, cid, status = fm.get("type"), fm.get("id"), fm.get("status")
    if ctype not in TYPES:
        errs.append(f"type `{ctype}` not one of {sorted(TYPES)}")
    if status not in STATUSES:
        errs.append(f"status `{status}` not one of {sorted(STATUSES)}")
    if fm.get("scope") not in SCOPES:
        errs.append(f"scope `{fm.get('scope')}` not one of {sorted(SCOPES)}")
    if status == "dead" and not fm.get("dead_reason"):
        errs.append("status is dead but dead_reason is empty")
    blocks = fm.get("blocks")
    if not isinstance(blocks, list) or not blocks:
        errs.append("blocks must be a non-empty list")
    else:
        bad = [b for b in blocks if b not in BLOCKS]
        if bad:
            errs.append(f"unknown blocks {bad}")
    if not isinstance(fm.get("aliases", []), list):
        errs.append("aliases must be a list")

    # id <-> path
    if isinstance(cid, str) and "/" in cid:
        t, slug = cid.split("/", 1)
        if ctype in TYPES and t != ctype:
            errs.append(f"id type `{t}` differs from type `{ctype}`")
        if not SLUG.get(t, SLUG_DEFAULT).match(slug):
            errs.append(f"slug `{slug}` has characters outside a-z0-9-")
        want = f"cards/{t}s/{slug}.md"
        if rel != want:
            errs.append(f"id `{cid}` should live at {want}")
    else:
        errs.append(f"id `{cid}` is not <type>/<slug>")

    # sources
    sources = fm.get("sources")
    n_src = 0
    if not isinstance(sources, list) or not sources:
        errs.append("sources must be a non-empty list")
    else:
        n_src = len(sources)
        for i, s in enumerate(sources, 1):
            if not isinstance(s, dict) or not s.get("url") or not s.get("where"):
                errs.append(f"source s{i} needs both url and where")
                continue
            if "legacy/" in str(s.get("url")) or str(s.get("url")).startswith("legacy"):
                errs.append(f"source s{i} points into legacy/ (rule 7.11)")

    # links
    links = fm.get("links")
    if not isinstance(links, list):
        errs.append("links must be a list")
    else:
        bad = [l for l in links if not isinstance(l, str) or not ID_RE.match(l)]
        if bad:
            errs.append(f"malformed links {bad[:5]}")

    # body: every claim line ends with an existing source tag
    in_fence, exempt = False, False
    untagged, unknown = [], set()
    body_lines = body.splitlines()
    for i, line in enumerate(body_lines, offset + 1):
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not s:
            continue
        if s.startswith("#"):
            exempt = bool(EXEMPT_SECTIONS.match(s))
            continue
        if exempt or re.fullmatch(r"[-*_]{3,}", s) or SEPARATOR.fullmatch(s):
            continue
        nxt = body_lines[i - offset].strip() if i - offset < len(body_lines) else ""
        if s.startswith("|") and SEPARATOR.fullmatch(nxt):
            continue  # table header row
        if s.endswith(":") and not TAG_GROUP.search(s):
            continue  # introduces a list; its items carry the tags
        for grp in TAG_GROUP.findall(s):
            for n in re.findall(r"\d+", grp):
                if int(n) < 1 or int(n) > n_src:
                    unknown.add(f"s{n}")
        if s.startswith("|"):
            if not TAG_GROUP.search(s):
                untagged.append(i)
        elif not TRAILING_TAGS.search(s):
            untagged.append(i)
    if untagged:
        more = f" (+{len(untagged) - 8} more)" if len(untagged) > 8 else ""
        errs.append(f"{len(untagged)} line(s) without a trailing source tag: lines "
                    + ", ".join(map(str, untagged[:8])) + more)
    if unknown:
        errs.append(f"tags {sorted(unknown)} not in sources (has s1..s{n_src})")
    return rel, fm, errs


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("paths", nargs="*", help="card files (default: all cards)")
    ap.add_argument("--block", help="only cards whose blocks include this id, e.g. B0")
    ap.add_argument("--json", action="store_true", help="print a JSON report")
    ap.add_argument("--quiet", action="store_true", help="print failures and the summary only")
    a = ap.parse_args()

    paths = [Path(p).resolve() for p in a.paths] or sorted(CARDS.glob("*/*.md"))
    report = []
    for p in paths:
        rel, fm, errs = check_card(p)
        if a.block and (not fm or a.block not in (fm.get("blocks") or [])):
            continue
        report.append({"card": rel, "ok": not errs, "errors": errs})

    n_fail = sum(not r["ok"] for r in report)
    if a.json:
        print(json.dumps({"checked": len(report), "failed": n_fail, "cards": report}, indent=1))
    else:
        for r in report:
            if r["ok"]:
                if not a.quiet:
                    print(f"ok    {r['card']}")
            else:
                print(f"FAIL  {r['card']}")
                for e in r["errors"]:
                    print(f"      - {e}")
        print(f"\n{len(report)} card(s) checked, {len(report) - n_fail} pass, {n_fail} fail")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
