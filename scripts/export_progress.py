#!/usr/bin/env python3
"""Export the progress data shown on the Layout-KB Progress artifact.

  python scripts/export_progress.py

Reads the repository (the same collector as scripts/dashboard.py) and writes
one JSON file per dataset to progress/out/, each as {rows, meta}. It also
records today's totals in progress/history.csv (one row per day; a second
run on the same day replaces that day's row), so the artifact can show how
the numbers move over time.

Only reads the repository, except progress/. The progress-reporter agent
(.claude/agents/progress-reporter.md) uploads the files to the artifact.
"""
import csv
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dashboard  # noqa: E402
import legacy as lg  # noqa: E402

ROOT = lg.KB_ROOT
OUT = ROOT / "progress" / "out"
HISTORY = ROOT / "progress" / "history.csv"
HISTORY_COLS = ["date", "cards", "cards_verified", "leads_queued", "leads_done", "leads_blocked",
                "proposals", "papers_read", "papers_needs_owner", "experiments_approved",
                "experiments_done", "checklist_done", "checklist_total", "results_reported",
                "results_reproduced"]


def commit():
    r = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                       capture_output=True, text=True)
    return r.stdout.strip() or "none"


def main():
    d = dashboard.collect()
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    today = dt.date.today().isoformat()
    t = d["tasks"]
    leads, papers, exps, cards = d["leads"], d["papers"], d["experiments"], d["cards"]
    results = dashboard.read_csv("results/results.csv")
    card_blocks = {c["path"]: ",".join(c["blocks"]) for c in cards}

    summary = {
        "phase": d["phase"], "current_block": d["current_block"],
        "cards": len(cards),
        "cards_verified": sum(c["status"] in ("verified", "reproduced") for c in cards),
        "cards_to_verify": sum(c["status"] == "found" for c in cards),
        "leads_queued": sum(l["status"] in ("open", "assigned") for l in leads),
        "leads_done": sum(l["status"] == "done" for l in leads),
        "leads_blocked": sum(l["status"] == "blocked" for l in leads),
        "proposals": sum(l["status"] == "proposal" for l in leads),
        "papers_total": len(papers),
        "papers_read": sum(p["status"] in ("fetched", "provided") for p in papers),
        "papers_needs_owner": sum(p["status"] == "needs-owner" for p in papers),
        "papers_no_open_copy": len(t["papers_likely"]),
        "experiments_total": len(exps),
        "experiments_proposed": sum(e["status"] == "proposed" for e in exps),
        "experiments_approved": sum(e["status"] == "approved" for e in exps),
        "experiments_done": sum(e["status"] == "done" for e in exps),
        "results_reported": sum(r["kind"] == "reported" for r in results),
        "results_reproduced": sum(r["kind"] == "reproduced" for r in results),
        "checklist_done": sum(c["done"] for c in t["checklist"]),
        "checklist_total": len(t["checklist"]),
        "blocks_closed": sum(b["status"] == "closed" for b in d["blocks"]),
        "blocks_total": len(d["blocks"]),
        "exported": now,
    }

    blocks = [{
        "block": b["id"], "name": b["name"], "status": b["status"], "scheduled": b["scheduled"],
        "cards": b["cards"], "verified": b["verified"], "leads_done": b["done"],
        "leads_queued": b["open"] + b["assigned"], "leads_blocked": b["blocked"],
        "proposals": b["proposals"], "staged": b["staged"],
        "papers_carded": b["papers_carded"], "paper_budget": b["paper_budget"],
    } for b in d["blocks"]]

    tasks = []
    for p in t["papers_needed"]:
        tasks.append({"group": "Fetch a paper", "item": p["title"], "detail": p["reason"] or "agent could not get the full text",
                      "where": "data/papers/" + p["key"] + ".pdf", "block": p["block"], "urgent": "yes"})
    for l in t["blocked"]:
        tasks.append({"group": "Unblock a lead", "item": f"{l['ref']} {l['label']}", "detail": l["outcome"],
                      "where": "leads/queue.jsonl", "block": l["block"], "urgent": "yes"})
    for e in t["experiments"]:
        tasks.append({"group": "Approve an experiment", "item": f"{e['id']} {e['title']}",
                      "detail": f"tier {e['tier']}, needs {e['depends_on']}", "where": "resources/experiments.csv",
                      "block": e["block"], "urgent": "no"})
    for m in t["machines"]:
        tasks.append({"group": "Describe a machine", "item": f"{m['tier']} {m['name']}", "detail": m["notes"],
                      "where": "resources/machines.csv", "block": "", "urgent": "no"})
    for e in t["environments"]:
        tasks.append({"group": "Prepare an environment", "item": e["env"], "detail": e["purpose"],
                      "where": "resources/environments.csv", "block": "", "urgent": "no"})
    for c in t["decisions"]:
        tasks.append({"group": "Decide", "item": c["title"], "detail": c["text"].replace("`", "").replace("*", ""),
                      "where": "docs/ROADMAP.md section 9", "block": "", "urgent": "no"})
    for c in t["checklist"]:
        if not c["done"]:
            tasks.append({"group": "Checklist", "item": c["text"].replace("`", "").replace("*", ""), "detail": c["group"],
                          "where": "docs/ROADMAP.md", "block": d["current_block"], "urgent": "no"})
    for i, row in enumerate(tasks):
        row["n"] = i + 1

    paper_rows = [{"key": p["key"], "title": p["title"], "year": p["year"], "block": p["block"],
                   "status": p["status"], "precheck": p["precheck"] or "not checked",
                   "doi_candidate": p["doi_candidate"]} for p in papers]

    result_rows = []
    for r in results:
        row = {k: r[k] for k in ("result_id", "method", "dataset", "split", "metric", "unit", "kind",
                                 "conditions", "source", "date")}
        try:
            row["value"] = float(r["value"])
        except ValueError:
            row["value"] = None
        row["block"] = card_blocks.get(r["card"], "")
        result_rows.append(row)

    exp_rows = [{k: e[k] for k in ("id", "block", "phase", "title", "tier", "gpu_class", "env", "status", "machine")}
                for e in exps]

    # history: replace today's row, keep the rest
    HISTORY.parent.mkdir(parents=True, exist_ok=True)
    hist = []
    if HISTORY.exists():
        with HISTORY.open(newline="", encoding="utf-8") as fh:
            hist = [{c: r.get(c) or "0" for c in HISTORY_COLS}
                    for r in csv.DictReader(fh) if r["date"] != today]
    hist.append({"date": today, **{k: summary[k] for k in HISTORY_COLS if k != "date"}})
    hist.sort(key=lambda r: r["date"])
    with HISTORY.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=HISTORY_COLS)
        w.writeheader()
        w.writerows(hist)
    hist_rows = [{k: (v if k == "date" else int(v)) for k, v in r.items()} for r in hist]

    code = Path(__file__).read_text(encoding="utf-8")
    sources = {
        "results": "results/results.csv (reported rows from papers, reproduced rows from runs/)",
        "summary": "cards/, leads/, papers/access.csv, resources/experiments.csv, docs/ROADMAP.md, blocks/*/index.md",
        "history": "progress/history.csv",
        "blocks": "blocks/*/index.md, cards/, leads/, legacy/leads/",
        "tasks": "papers/access.csv, leads/queue.jsonl, resources/*.csv, docs/ROADMAP.md",
        "papers": "papers/access.csv",
        "experiments": "resources/experiments.csv",
    }
    data = {"summary": [summary], "history": hist_rows, "blocks": blocks, "tasks": tasks,
            "papers": paper_rows, "experiments": exp_rows, "results": result_rows}
    OUT.mkdir(parents=True, exist_ok=True)
    for name, rows in data.items():
        meta = [
            {"label": "Read from", "value": sources[name]},
            {"label": "Exported", "value": now},
            {"label": "Repository commit", "value": commit()},
            {"label": "export_progress.py", "value": code, "type": "code", "lang": "python"},
        ]
        (OUT / f"{name}.json").write_text(json.dumps({"rows": rows, "meta": meta}, ensure_ascii=False, indent=1) + "\n",
                                          encoding="utf-8")
    print(f"progress/out/: {', '.join(f'{k} ({len(v)})' for k, v in data.items())}")
    print(f"progress/history.csv: {len(hist)} days")


if __name__ == "__main__":
    main()
