#!/usr/bin/env python3
"""One-off repository setup (HANDOVER.md section 12, "Setup").

Safe to re-run. It creates what is missing and regenerates `roles/` from
HANDOVER.md section 8. It never overwrites `leads/queue.jsonl`,
`results/results.csv` or an existing `blocks/<block>/index.md`: after setup
those belong to the orchestrator and the curator.

Usage: python scripts/setup_repo.py
"""
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import legacy as lg  # noqa: E402  (shares KB_ROOT, block names, seed parser)

ROOT = lg.KB_ROOT

DIRS = [
    "roles", "cards/papers", "cards/datasets", "cards/methods", "cards/concepts",
    "cards/metrics", "cards/code", "results/inbox", "leads/inbox", "runs",
    "probe/pages", "logs", "papers/inbox", "resources/inbox",
] + [f"blocks/{d}" for d in lg.BLOCK_DIRS.values()]

GITIGNORE = """# downloaded datasets, cloned repos, API cache (HANDOVER sections 5, 8.5, 10)
/data/
__pycache__/
*.pyc
.venv/

# generated owner dashboard data (python scripts/dashboard.py)
/dashboard/
/app/node_modules/
/app/dist/
"""

RESULTS_HEADER = ("result_id,method,dataset,split,metric,value,unit,kind,conditions,"
                  "source,card,agent,date\n")
MANIFEST_HEADER = "file,category,source_url,licence\n"

ROLE_FILES = {
    "8.1": "scout", "8.2": "reference-chaser", "8.3": "curator",
    "8.4": "dataset-agent", "8.5": "code-agent", "8.6": "experimenter",
    "8.7": "writer", "8.8": "reviewer",
}

PHASE = {
    "B0": "Phase 0 (Dec 2026)", "B1": "Phase 1 (Jan-Mar 2027)",
    "B2": "Phase 1 (Jan-Mar 2027)", "B3": "Phase 2 (Apr-Jun 2027)",
    "B4": "Phase 2 (Apr-Jun 2027)", "B5": "Phase 2 (Apr-Jun 2027)",
    "B6": "Phase 3 (Jul-Sep 2027)", "B7": "Phase 3 (Jul-Sep 2027)",
    "B8": "Phase 4 (Oct-Nov 2027)",
}


# Long legacy documents that bear on a block as a whole (hints for the curator).
BLOCK_HINT_DOCS = {
    "B0": ["docs/02_classical_methods/layout_analysis_methods.md",
           "docs/02_classical_methods/competitions_2003_2013.md",
           "docs/02_classical_methods/tools_and_repos.md"],
    "B1": ["docs/01_original_prompt/datasets_and_tools.md"],
    "B2": ["docs/01_original_prompt/literature_study.md"],
    "B3": ["docs/02_classical_methods/text_line_methods.md",
           "docs/01_original_prompt/text_line_detection_2024_2025.md",
           "library/topics/03_text_line_detection/surveys/recent-2024-2025.md",
           "docs/01_original_prompt/comprehensive_literature_review.md"],
    "B4": ["docs/03_reading_order/reading_order_notes.md"],
    "B5": ["docs/01_original_prompt/datasets_and_tools.md"],
    "B7": ["docs/01_original_prompt/complex_historical_datasets.md",
           "docs/01_original_prompt/layout_analysis_datasets.md",
           "docs/01_original_prompt/missing_script_datasets.md"],
}


def handover():
    return (ROOT / "HANDOVER.md").read_text(encoding="utf-8")


def make_layout():
    for d in DIRS:
        p = ROOT / d
        p.mkdir(parents=True, exist_ok=True)
        if not any(p.iterdir()):
            (p / ".gitkeep").touch()
    defaults = {
        ".gitignore": GITIGNORE,
        "results/results.csv": RESULTS_HEADER,
        "probe/manifest.csv": MANIFEST_HEADER,
        "leads/done.jsonl": "",
    }
    for name, content in defaults.items():
        p = ROOT / name
        if not p.exists():
            p.write_text(content, encoding="utf-8")
            print("created", name)


def sync_roles():
    text = handover()
    for num, name in ROLE_FILES.items():
        m = re.search(r"^### %s (.*?)\n(.*?)(?=^### |^---\s*$)" % re.escape(num),
                      text, re.S | re.M)
        if not m:
            sys.exit(f"section {num} not found in HANDOVER.md")
        title, body = m.group(1).strip(), m.group(2).strip()
        out = (f"<!-- Generated from HANDOVER.md section {num} by scripts/setup_repo.py. "
               f"Edit HANDOVER.md, then re-run. -->\n\n# {title}\n\n{body}\n\n"
               f"---\n\nShared context: read `HANDOVER.md` in full before your first "
               f"task, and section 7 (Hard rules) before every task.\n")
        (ROOT / "roles" / f"{name}.md").write_text(out, encoding="utf-8")
    print("roles/: 8 briefs written from HANDOVER.md section 8")


def init_queue():
    q = ROOT / "leads" / "queue.jsonl"
    if q.exists() and q.read_text().strip():
        print("leads/queue.jsonl exists: left untouched")
        return
    hints_path = lg.LEGACY / "seed_hints.json"
    hints = json.loads(hints_path.read_text()) if hints_path.exists() else {}
    date = re.search(r"\*\*Handover date:\*\* (\d{4}-\d{2}-\d{2})", handover()).group(1)
    lines = []
    for seed in lg.load_seeds():
        lead = {
            "id": seed["id"], "block": seed["block"], "kind": seed["kind"],
            "target": seed["target"], "params": dict(seed.get("params") or {}),
            "priority": seed["priority"], "status": seed["status"], "hop": seed["hop"],
            "from": seed["from"], "created_by": seed["created_by"],
            "created": f"{date}T00:00:00Z", "assigned_to": None, "outcome": None,
        }
        extra = hints.get(seed["id"])
        if extra:
            for k, v in extra.items():
                if k == "note" and lead["params"].get("note"):
                    lead["params"]["legacy_note"] = v
                elif v not in ([], None, ""):
                    lead["params"]["legacy_note" if k == "note" else k] = v
        lines.append(json.dumps(lead, ensure_ascii=False))
    q.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"leads/queue.jsonl: {len(lines)} seed leads "
          f"({sum(1 for s in lg.load_seeds() if s['id'] in hints)} with legacy hints)")


def block_table():
    """Rows of the section 3 table: id -> (name, covers, datasets, metrics)."""
    rows = {}
    for m in re.finditer(r"^\| \*\*(B\d) ([^*]+)\*\* \| (.*?) \| (.*?) \| (.*?) \|\s*$",
                         handover(), re.M):
        rows[m.group(1)] = tuple(x.strip() for x in m.groups()[1:])
    return rows


def init_block_indexes():
    mapping = []
    mp = lg.LEGACY / "mapping.csv"
    if mp.exists():
        with mp.open(newline="", encoding="utf-8") as fh:
            mapping = list(csv.DictReader(fh))
    seeds = lg.load_seeds()
    rp = lg.LEGACY / "released.json"
    released = json.loads(rp.read_text()) if rp.exists() else {}
    table = block_table()
    for block, folder in lg.BLOCK_DIRS.items():
        out = ROOT / "blocks" / folder / "index.md"
        if out.exists():
            continue
        name, covers, datasets, metrics = table[block]
        staged = sorted((lg.LEGACY / "leads" / block).glob("*.json")) \
            if (lg.LEGACY / "leads" / block).is_dir() else []
        kinds = [json.loads(f.read_text())["kind"] for f in staged]
        cards = [r for r in mapping if r["block"] == block and r["legacy_type"] != "reference"]
        refs = [r for r in mapping if r["block"] == block and r["legacy_type"] == "reference"]
        holds = [r for r in cards if r["action"] == "hold"]
        bseeds = [s for s in seeds if s["block"] == block]
        L = []
        L.append(f"# {block} {name} — index\n")
        L.append(f"**Status:** not started · **Scheduled:** {PHASE[block]} · "
                 f"**Maintained by:** curator (this first version was written by "
                 f"`scripts/setup_repo.py`)\n")
        L.append("## Scope\n")
        L.append(f"- Covers: {covers}")
        L.append(f"- Datasets to start from: {datasets}")
        L.append(f"- Metrics: {metrics}")
        L.append("- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.\n")
        L.append("## Cards\n")
        L.append("| Type | Count | found | verified | reproduced | dead |")
        L.append("| --- | ---: | ---: | ---: | ---: | ---: |")
        for t in ("paper", "dataset", "method", "concept", "metric", "code"):
            L.append(f"| {t} | 0 | 0 | 0 | 0 | 0 |")
        L.append("\n## Coverage (datasets × methods)\n")
        L.append("No result rows yet. One line per dataset × method pair: reported "
                 "rows, reproduced rows.\n")
        L.append("## Leads\n")
        L.append(f"- Seed leads in HANDOVER section 12: {len(bseeds)}"
                 + (f" ({', '.join(s['id'] for s in bseeds)})" if bseeds else ""))
        L.append(f"- Legacy leads staged in `legacy/leads/{block}/`: {len(staged)} "
                 f"({kinds.count('read_paper')} `read_paper`, "
                 f"{kinds.count('check_code')} `check_code`)")
        L.append(f"- They come from {sum(1 for r in cards if r['action'] == 'lead')} old "
                 f"cards and {sum(1 for r in refs if r['action'] == 'lead')} reference-list "
                 f"entries; {sum(1 for r in cards if r['action'] == 'seed-hint')} more old "
                 f"cards are attached to seed leads as hints.")
        if block in released:
            L.append(f"- Released to `leads/inbox/` on {released[block]['date']} "
                     f"({released[block]['leads']} files).")
        elif staged:
            L.append(f"- Release when the block opens: "
                     f"`python scripts/legacy.py release {block}`")
        docs = [d for d in BLOCK_HINT_DOCS.get(block, []) if (lg.LEGACY / d).exists()]
        if docs:
            L.append("- Legacy documents that bear on this block as a whole (hints only, "
                     "HANDOVER rule 7.11): " + ", ".join(f"`legacy/{d}`" for d in docs))
        L.append("")
        L.append("## Legacy accuracy (HANDOVER section 14.4)\n")
        L.append("| Leads with hints finished | Claims checked | agree | disagree | "
                 "not in source | unreachable |")
        L.append("| ---: | ---: | ---: | ---: | ---: | ---: |")
        L.append("| 0 | 0 | 0 | 0 | 0 | 0 |\n")
        L.append("## Open questions\n")
        if holds:
            L.append("Old items with no lead, for the owner to decide "
                     "(`legacy/mapping.csv`, action `hold`):\n")
            for r in holds:
                L.append(f"- {r['name']} (`{r['legacy_path']}`): {r['reason']}")
        else:
            L.append("None recorded yet.")
        L.append("\n## Budget used (defaults from HANDOVER section 9)\n")
        L.append("| Budget | Limit | Used |")
        L.append("| --- | --- | --- |")
        L.append("| Citation depth | hop ≤ 3 | 0 |")
        L.append("| Papers carded | ≤ 150 | 0 |")
        L.append("| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 0 GB |")
        L.append("| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | 0 h |")
        out.write_text("\n".join(L) + "\n", encoding="utf-8")
        print("created", lg.rel(out))


def main():
    make_layout()
    sync_roles()
    init_queue()
    init_block_indexes()


if __name__ == "__main__":
    main()
