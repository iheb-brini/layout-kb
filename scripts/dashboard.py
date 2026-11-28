#!/usr/bin/env python3
"""Owner dashboard: a React app (app/) over the repository's own files.

  python scripts/dashboard.py --serve    serve the built app at http://localhost:8765;
                                         /api/data is read from the repository on every request
  python scripts/dashboard.py            write the same data to dashboard/data.json

Build the app once, and again after changing app/src:
  cd app && npm install && npm run build
For live editing, run --serve and, in app/, `npm run dev` (http://localhost:5173).

It only reads. Sources: cards/, leads/, results/, runs/, logs/, blocks/,
papers/access.csv, resources/*.csv, legacy/mapping.csv, docs/ROADMAP.md,
HANDOVER.md.
"""
import argparse
import csv
import datetime as dt
import http.server
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import legacy as lg  # noqa: E402

ROOT = lg.KB_ROOT
APP_DIST = ROOT / "app" / "dist"
OUT = ROOT / "dashboard" / "data.json"
PAPER_BUDGET = 150


def read_csv(path):
    p = ROOT / path
    if not p.exists():
        return []
    with p.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def read_jsonl(path):
    p = ROOT / path
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def text(path):
    p = ROOT / path
    return p.read_text(encoding="utf-8") if p.exists() else ""


def load_cards():
    cards = []
    for f in sorted((ROOT / "cards").glob("*/*.md")):
        m = re.match(r"---\n(.*?)\n---", f.read_text(encoding="utf-8"), re.S)
        if not m:
            cards.append({"id": lg.rel(f), "type": "?", "title": f.stem, "status": "invalid",
                          "blocks": [], "scope": "", "updated": "", "created_by": "",
                          "path": lg.rel(f)})
            continue
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError:
            fm = {"status": "invalid"}
        cards.append({
            "id": str(fm.get("id", "")), "type": str(fm.get("type", "?")),
            "title": str(fm.get("title", f.stem)), "status": str(fm.get("status", "?")),
            "blocks": [str(b) for b in (fm.get("blocks") or [])],
            "scope": str(fm.get("scope", "")), "updated": str(fm.get("updated", "")),
            "created_by": str(fm.get("created_by", "")), "path": lg.rel(f),
        })
    return cards


def lead_row(lead, ref, where):
    p = lead.get("params") or {}
    label = p.get("title") or (p.get("resolve") or {}).get("name") or p.get("url") \
        or lead.get("target", "")
    return {
        "ref": ref, "block": lead.get("block", ""), "kind": lead.get("kind", ""),
        "target": lead.get("target", ""), "label": str(label),
        "priority": lead.get("priority", ""), "status": lead.get("status", "") if where == "queue" else "proposal",
        "hop": lead.get("hop", ""), "from": lead.get("from", ""),
        "created": str(lead.get("created", ""))[:10],
        "outcome": str(lead.get("outcome") or ""), "hints": len(p.get("legacy") or []),
        "experiment": p.get("experiment", ""),
    }


def roadmap_phase(phase_label):
    """Checklist items of the roadmap section for the current phase."""
    road = text("docs/ROADMAP.md")
    m = re.search(r"^## \d+\. %s\b.*?\n(.*?)(?=^## )" % re.escape(phase_label), road, re.S | re.M)
    items, group = [], ""
    if m:
        for line in m.group(1).splitlines():
            g = re.match(r"###\s+(.*)", line)
            if g:
                group = g.group(1).strip()
            c = re.match(r"- \[( |x)\] (.*)", line)
            if c:
                items.append({"group": group, "done": c.group(1) == "x", "text": c.group(2)})
    return items


def roadmap_decisions():
    road = text("docs/ROADMAP.md")
    m = re.search(r"^## \d+\. Decisions waiting on the owner\s*\n(.*?)(?=^## |\Z)", road, re.S | re.M)
    out = []
    if m:
        for title, body in re.findall(r"^\d+\. \*\*(.+?)\*\*\s*(.*)$", m.group(1), re.M):
            out.append({"title": title.rstrip("."), "text": body})
    return out


def legacy_checks():
    rows = []
    for f in sorted((ROOT / "logs").glob("*/*.md")):
        body = f.read_text(encoding="utf-8")
        m = re.search(r"^## Legacy check\s*\n(.*?)(?=^## |\Z)", body, re.S | re.M)
        if not m:
            continue
        for line in m.group(1).splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 4 and cells[3] in ("agree", "disagree", "not in source", "unreachable"):
                rows.append({"log": lg.rel(f), "legacy": cells[0], "claim": cells[1],
                             "source_says": cells[2], "verdict": cells[3]})
    return rows


def collect():
    handover = text("HANDOVER.md")
    pm = re.search(r"\*\*Current phase:\*\* (.*)", handover)
    phase = pm.group(1).strip() if pm else ""
    phase_label = re.match(r"Phase \d+", phase).group(0) if re.match(r"Phase \d+", phase) else "Phase 0"

    cards = load_cards()
    queue = read_jsonl("leads/queue.jsonl")
    done = read_jsonl("leads/done.jsonl")
    leads = [lead_row(l, l.get("id", ""), "queue") for l in queue + done]
    for f in sorted((ROOT / "leads" / "inbox").glob("*.json")):
        leads.append(lead_row(json.loads(f.read_text(encoding="utf-8")), f.stem, "inbox"))
    papers = read_csv("papers/access.csv")
    mapping = read_csv("legacy/mapping.csv")
    experiments = read_csv("resources/experiments.csv")
    machines = read_csv("resources/machines.csv")
    environments = read_csv("resources/environments.csv")
    storage = read_csv("resources/storage.csv")
    released = json.loads(text("legacy/released.json") or "{}")

    # block table (names from HANDOVER section 3)
    names = {m.group(1): m.group(2).strip() for m in
             re.finditer(r"^\| \*\*(B\d) ([^*]+)\*\* \|", handover, re.M)}
    blocks = []
    for bid, folder in lg.BLOCK_DIRS.items():
        idx = text(f"blocks/{folder}/index.md")
        sm = re.search(r"\*\*Status:\*\* ([^·\n]+)", idx)
        sched = re.search(r"\*\*Scheduled:\*\* ([^·\n]+)", idx)
        bc = [c for c in cards if bid in c["blocks"]]
        bl = [l for l in leads if l["block"] == bid]
        staged_dir = lg.LEGACY / "leads" / bid
        staged = len(list(staged_dir.glob("*.json"))) if staged_dir.is_dir() and bid not in released else 0
        blocks.append({
            "id": bid, "name": names.get(bid, ""), "status": (sm.group(1).strip() if sm else "?"),
            "scheduled": sched.group(1).strip() if sched else "",
            "cards": len(bc), "verified": sum(c["status"] in ("verified", "reproduced") for c in bc),
            "found": sum(c["status"] == "found" for c in bc),
            "open": sum(l["status"] == "open" for l in bl),
            "assigned": sum(l["status"] == "assigned" for l in bl),
            "done": sum(l["status"] == "done" for l in bl),
            "blocked": sum(l["status"] == "blocked" for l in bl),
            "dead": sum(l["status"] == "dead" for l in bl),
            "proposals": sum(l["status"] == "proposal" for l in bl),
            "staged": staged,
            "papers_carded": sum(c["type"] == "paper" for c in bc), "paper_budget": PAPER_BUDGET,
        })
    current = next((b["id"] for b in blocks if b["status"] != "closed"), "B0")

    need = [p for p in papers if p["status"] == "needs-owner"]
    likely = [p for p in papers if p["status"] == "unchecked" and p["block"] == current
              and p["precheck"] in ("closed", "not-found")]
    checklist = roadmap_phase(phase_label)
    checks = legacy_checks()
    recent = []
    for c in cards:
        if c["updated"]:
            recent.append({"date": c["updated"], "kind": "card", "text": f"{c['id']} ({c['status']})",
                           "path": c["path"]})
    for l in done:
        recent.append({"date": str(l.get("finished") or l.get("created") or "")[:10], "kind": "lead done",
                       "text": f"{l.get('id')} {l.get('kind')} {l.get('target')}", "path": "leads/done.jsonl"})
    for r in sorted((ROOT / "runs").glob("*")):
        m = re.match(r"(\d{4})(\d{2})(\d{2})-", r.name)
        if r.is_dir() and m:
            recent.append({"date": "-".join(m.groups()), "kind": "run", "text": r.name, "path": lg.rel(r)})
    recent.sort(key=lambda x: x["date"], reverse=True)

    data = {
        "generated": dt.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "today": dt.date.today().isoformat(),
        "phase": phase, "phase_label": phase_label, "current_block": current,
        "blocks": blocks, "cards": cards, "leads": leads, "papers": papers,
        "experiments": experiments, "machines": machines, "environments": environments,
        "storage": storage, "recent": recent[:200],
        "tasks": {
            "papers_needed": need, "papers_likely": likely,
            "blocked": [l for l in leads if l["status"] == "blocked"],
            "checklist": checklist, "decisions": roadmap_decisions(),
            "experiments": [e for e in experiments if e["status"] == "proposed"
                            and e["phase"] == phase_label],
            "machines": [m for m in machines if m["status"] == "to-confirm"],
            "environments": [e for e in environments if e["status"] == "proposed"
                             and e["first_needed"] == phase_label],
        },
        "validate": {
            "cards_found": sorted([c for c in cards if c["status"] == "found"],
                                  key=lambda c: c["updated"], reverse=True),
            "proposals": [l for l in leads if l["status"] == "proposal"],
            "legacy_checks": checks,
            "holds": [r for r in mapping if r["action"] == "hold" and r["scope"] != "out"],
            "id_failed": [r for r in read_csv("legacy/id_check.csv") if r["result"] != "match"],
            "result_inbox": len(list((ROOT / "results" / "inbox").glob("*.csv"))),
        },
    }
    return data


def data_json():
    return json.dumps(collect(), ensure_ascii=False).encode("utf-8")


TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css",
         ".svg": "image/svg+xml", ".png": "image/png", ".ico": "image/x-icon", ".json": "application/json"}

MISSING_BUILD = (b"<!doctype html><meta charset=utf-8><title>Layout-KB overview</title>"
                 b"<p style='font:15px system-ui;padding:24px'>The app is not built yet. Run "
                 b"<code>cd app &amp;&amp; npm install &amp;&amp; npm run build</code>, then reload.</p>")


class Handler(http.server.BaseHTTPRequestHandler):
    def send(self, code, body, ctype):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0].split("#")[0]
        if path == "/api/data":
            try:
                self.send(200, data_json(), "application/json; charset=utf-8")
            except Exception as e:  # shown in the app's banner
                self.send(500, json.dumps({"error": str(e)}).encode(), "application/json")
            return
        root = APP_DIST.resolve()
        target = (root / path.lstrip("/")).resolve()
        if path in ("", "/") or not target.is_file():
            target = root / "index.html"
        if root not in target.parents and target != root / "index.html":
            self.send_error(404)
            return
        if not target.is_file():
            self.send(200, MISSING_BUILD, "text/html; charset=utf-8")
            return
        self.send(200, target.read_bytes(), TYPES.get(target.suffix, "application/octet-stream"))

    def log_message(self, *args):
        pass


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--serve", action="store_true")
    ap.add_argument("--port", type=int, default=8765)
    args = ap.parse_args()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(data_json())
    print("wrote", lg.rel(OUT))
    if args.serve:
        if not (APP_DIST / "index.html").exists():
            print("app/dist is missing: run `cd app && npm install && npm run build`")
        print(f"serving http://localhost:{args.port}  (data re-read on every request, Ctrl-C to stop)")
        http.server.ThreadingHTTPServer(("127.0.0.1", args.port), Handler).serve_forever()


if __name__ == "__main__":
    main()
