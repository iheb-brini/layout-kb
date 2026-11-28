#!/usr/bin/env python3
"""Paper access sheet: which papers could be read, and which the owner must fetch.

`papers/access.csv` has one row per paper named by a `read_paper` lead. This
script is its only writer (HANDOVER section 6.8). Agents report through
`papers/inbox/<lead-id>.csv`; the owner provides a paper by saving it as
`$DATA_ROOT/papers/<key>.<ext>`.

Subcommands
  init                 add a row for every read_paper lead not yet in the sheet
  precheck [--block B0] [--limit N]
                       ask OpenAlex whether an open copy is listed (a hint only)
  sync                 merge agent reports, detect owner-provided files,
                       list the leads that can be reopened

status    unchecked | fetched | needs-owner | provided | unavailable
precheck  open | closed | not-found | (blank = not pre-checked)
"""
import argparse
import csv
import datetime as dt
import difflib
import json
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import legacy as lg  # noqa: E402

ROOT = lg.KB_ROOT
SHEET = ROOT / "papers" / "access.csv"
INBOX = ROOT / "papers" / "inbox"
PAPER_DIR = lg.DATA_ROOT / "papers"

COLS = ["key", "title", "year", "block", "leads", "status", "precheck", "open_url",
        "doi_candidate", "tried", "reason", "file", "updated_by", "updated"]
REPORT_COLS = ["key", "title", "status", "tried", "reason", "source_url", "agent", "date"]
RANK = {"unchecked": 0, "needs-owner": 1, "unavailable": 2, "provided": 3, "fetched": 4}
TODAY = dt.date.today().isoformat()


def load_sheet():
    if not SHEET.exists():
        return {}
    with SHEET.open(newline="", encoding="utf-8") as fh:
        return {r["key"]: r for r in csv.DictReader(fh)}


def save_sheet(rows):
    SHEET.parent.mkdir(parents=True, exist_ok=True)
    INBOX.mkdir(parents=True, exist_ok=True)
    order = sorted(rows.values(), key=lambda r: (r["block"], r["title"].lower()))
    with SHEET.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        w.writeheader()
        w.writerows(order)


def paper_key(lead):
    """Stable, file-system-safe key for the paper a lead points at."""
    p = lead.get("params") or {}
    m = re.match(r"paper/(arxiv-.+)$", lead.get("target") or "")
    if m:
        return m.group(1)
    if p.get("title"):
        key = lg.slugify(p["title"], words=8)
        return f"{key}-{p['year']}" if p.get("year") else key
    name = (p.get("resolve") or {}).get("name") or "untitled"
    return "item-" + lg.slugify(name)


def all_paper_leads():
    """(lead reference, lead) for queue, inbox and staged legacy leads."""
    seen, out = set(), []
    q = ROOT / "leads" / "queue.jsonl"
    if q.exists():
        for line in q.read_text(encoding="utf-8").splitlines():
            if line.strip():
                lead = json.loads(line)
                out.append((lead["id"], lead))
    for folder in [ROOT / "leads" / "inbox"] + sorted((lg.LEGACY / "leads").glob("*")):
        for f in sorted(Path(folder).glob("*.json")):
            if f.name in seen:
                continue
            seen.add(f.name)
            out.append((f.stem, json.loads(f.read_text(encoding="utf-8"))))
    return [(ref, l) for ref, l in out if l.get("kind") == "read_paper"]


def cmd_init(args):
    rows = load_sheet()
    added = 0
    for ref, lead in all_paper_leads():
        p = lead.get("params") or {}
        key = paper_key(lead)
        if key not in rows:
            title = p.get("title") or f"[no paper named] {(p.get('resolve') or {}).get('name', '')}"
            rows[key] = {c: "" for c in COLS}
            rows[key].update(key=key, title=title, year=str(p.get("year") or ""),
                             block=lead.get("block", ""), status="unchecked",
                             updated_by="papers.py init", updated=TODAY)
            if key.startswith("arxiv-"):
                rows[key].update(precheck="open",
                                 open_url="https://arxiv.org/abs/" + key[len("arxiv-"):])
            added += 1
        refs = [x for x in rows[key]["leads"].split("|") if x]
        if ref not in refs:
            refs.append(ref)
            rows[key]["leads"] = "|".join(refs)
    save_sheet(rows)
    print(f"papers/access.csv: {len(rows)} papers ({added} added)")


def openalex(title):
    query = re.sub(r"[^\w\s-]", " ", title)
    url = ("https://api.openalex.org/works?filter=title.search:"
           + urllib.parse.quote(query)
           + "&per-page=5&select=id,doi,title,publication_year,open_access")
    body = lg.fetch(url)
    return json.loads(body).get("results", []) if body else []


def cmd_precheck(args):
    rows = load_sheet()
    todo = [r for r in rows.values()
            if r["status"] == "unchecked" and not r["precheck"]
            and not r["title"].startswith("[no paper named]")
            and (not args.block or r["block"] == args.block.upper())]
    todo = todo[:args.limit]
    tally = {}
    for r in todo:
        want = lg.norm(r["title"])
        best = None
        try:
            results = openalex(r["title"])
        except Exception as e:  # recorded, not hidden
            r["reason"] = f"pre-check error: {str(e)[:60]}"
            tally["error"] = tally.get("error", 0) + 1
            continue
        for res in results:
            sim = difflib.SequenceMatcher(None, want, lg.norm(res.get("title"))).ratio()
            if sim < 0.9:
                continue
            oa = res.get("open_access") or {}
            score = (sim, str(res.get("publication_year")) == r["year"], bool(oa.get("is_oa")))
            if best is None or score > best[0]:
                best = (score, res)
        year_off = (best is not None and r["year"].isdigit()
                    and best[1].get("publication_year")
                    and abs(int(r["year"]) - int(best[1]["publication_year"])) > 1)
        if best is None:
            r["precheck"] = "not-found"
        elif year_off:
            # same title, other year: probably a different paper (e.g. a yearly
            # competition report), so no identifier is taken from it
            r["precheck"] = "not-found"
            r["reason"] = (f"index has this title only for "
                           f"{best[1]['publication_year']}, sheet says {r['year']}")
        else:
            res = best[1]
            oa = res.get("open_access") or {}
            r["precheck"] = "open" if oa.get("is_oa") else "closed"
            r["open_url"] = oa.get("oa_url") or ""
            r["doi_candidate"] = (res.get("doi") or "").replace("https://doi.org/", "")
        r["updated_by"], r["updated"] = "papers.py precheck (OpenAlex)", TODAY
        tally[r["precheck"]] = tally.get(r["precheck"], 0) + 1
    save_sheet(rows)
    print(f"pre-checked {len(todo)} papers: {tally}")


def cmd_sync(args):
    rows = load_sheet()
    changed = []
    # 1. agent reports
    for f in sorted(INBOX.glob("*.csv")) if INBOX.is_dir() else []:
        with f.open(newline="", encoding="utf-8") as fh:
            for rep in csv.DictReader(fh):
                key = rep.get("key", "").strip()
                if not key or rep.get("status") not in ("fetched", "needs-owner"):
                    print(f"  skipped a row in {f.name}: key or status not valid")
                    continue
                r = rows.setdefault(key, {c: "" for c in COLS})
                r["key"] = key
                r["title"] = r["title"] or rep.get("title", "")
                r["status"] = r["status"] or "unchecked"
                if f.stem not in r["leads"].split("|"):
                    r["leads"] = "|".join(x for x in [r["leads"], f.stem] if x)
                if RANK[rep["status"]] >= RANK.get(r["status"], 0) or r["status"] == "unavailable":
                    r["status"] = rep["status"]
                    changed.append((key, rep["status"]))
                r["tried"] = rep.get("tried", "") or r["tried"]
                r["reason"] = rep.get("reason", "") or r["reason"]
                if rep["status"] == "fetched":
                    r["open_url"] = rep.get("source_url", "") or r["open_url"]
                r["updated_by"] = rep.get("agent", "agent")
                r["updated"] = rep.get("date", TODAY)
        f.unlink()
    # 2. owner-provided files
    reopen = []
    files = {p.stem: p for p in PAPER_DIR.iterdir()} if PAPER_DIR.is_dir() else {}
    for key, r in rows.items():
        if key in files and r["status"] != "fetched":
            if r["status"] != "provided":
                reopen.append((key, r["leads"]))
                changed.append((key, "provided"))
            r["status"] = "provided"
            r["file"] = "data/papers/" + files[key].name
            r["updated_by"], r["updated"] = "owner", TODAY
    unknown = sorted(set(files) - set(rows))
    save_sheet(rows)
    tally = {}
    for r in rows.values():
        tally[r["status"]] = tally.get(r["status"], 0) + 1
    print("papers/access.csv:", tally)
    for key, status in changed:
        print(f"  {status:12s} {key}")
    if reopen:
        print("leads that can be reopened (paper now in data/papers/):")
        for key, leads in reopen:
            print(f"  {leads}  <- {key}")
    for name in unknown:
        print(f"  file data/papers/{files[name].name} matches no key in the sheet")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init").set_defaults(fn=cmd_init)
    s = sub.add_parser("precheck")
    s.add_argument("--block", default="")
    s.add_argument("--limit", type=int, default=40)
    s.set_defaults(fn=cmd_precheck)
    sub.add_parser("sync").set_defaults(fn=cmd_sync)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
