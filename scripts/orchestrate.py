#!/usr/bin/env python3
"""Orchestrator: works the lead queue one lead at a time (HANDOVER sections 6.5, 8, 9).

  python3 scripts/orchestrate.py status [--block B0]
  python3 scripts/orchestrate.py next   [--block B0] [--kinds read_paper,chase_refs]
  python3 scripts/orchestrate.py add-curate B0          # queue a `curate` lead for a block
  python3 scripts/orchestrate.py apply leads/curated/L-000040.jsonl
  python3 scripts/orchestrate.py run    [--block B0] [--kinds ...] [--max 1] [--dry-run]

`run` picks the highest-priority open lead whose kind has an enabled agent,
marks it `assigned`, launches that agent headless (`claude -p --agent <name>`,
decision 1 in docs/ROADMAP.md section 9) with the lead JSON as its task,
checks the expected outputs, marks the lead `done` (moved to leads/done.jsonl)
or `blocked` (kept in the queue with the reason), and makes one commit
`<lead-id> <kind> <target>` (rule 7.8). It never pushes.

`apply` turns a curator's ranked decisions (leads/curated/<lead-id>.jsonl)
into queue entries: accepted proposals get the next `L-` id and status `open`,
dropped ones are written to leads/done.jsonl as `dead` with the reason, and
the inbox files are removed (git keeps their history).

Only this script writes leads/queue.jsonl and leads/done.jsonl.
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUEUE = ROOT / "leads" / "queue.jsonl"
DONE = ROOT / "leads" / "done.jsonl"
INBOX = ROOT / "leads" / "inbox"

# lead kind -> (agent, role folder under logs/)
AGENTS = {
    "read_paper": ("resource-explorer", "scout"),
    "download_dataset": ("resource-explorer", "dataset-agent"),
    "check_code": ("resource-explorer", "code-agent"),
    "chase_refs": ("resource-finder", "resource-finder"),
    "curate": ("curator", "curator"),
    "write_report": ("report-writer", "writer"),
    "review_report": ("report-writer", "reviewer"),
}
# Phase 0 enables scout, curator and reference chaser (HANDOVER section 12).
DEFAULT_KINDS = ["curate", "read_paper", "chase_refs"]
KIND_ORDER = {"curate": 0}  # a pending curate runs before other leads of the same priority
TOOLS = "Read,Grep,Glob,Bash,Write,Edit,WebFetch,WebSearch"
COMMIT_PATHS = ["cards", "leads", "results", "papers", "logs", "blocks", "resources", "runs"]


def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_jsonl(path):
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def write_jsonl(path, rows):
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")


def next_id(*lists):
    n = 0
    for rows in lists:
        for r in rows:
            m = re.fullmatch(r"L-(\d+)", str(r.get("id") or ""))
            if m:
                n = max(n, int(m.group(1)))
    return n + 1


def pick(queue, block=None, kinds=None, exclude=(), origin=None):
    cands = [l for l in queue if l.get("status") == "open"
             and (not block or l.get("block") == block) and l.get("block") not in exclude
             and (not origin or l.get("from") == origin)
             and l.get("kind") in (kinds or DEFAULT_KINDS) and l.get("kind") in AGENTS]
    cands.sort(key=lambda l: (l.get("priority", 2), KIND_ORDER.get(l["kind"], 1),
                              (l.get("params") or {}).get("rank", 999), l["id"]))
    return cands[0] if cands else None


def git(*args, check=True):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=check)


def changed_paths():
    out = git("status", "--porcelain", "--untracked-files=all", "--", *COMMIT_PATHS).stdout
    return sorted({line[3:].split(" -> ")[-1] for line in out.splitlines() if line.strip()})


def cmd_status(a):
    queue, done = read_jsonl(QUEUE), read_jsonl(DONE)
    inbox = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(INBOX.glob("*.json"))]
    rows = {}
    for src, ls in (("queue", queue), ("done", done), ("inbox", inbox)):
        for l in ls:
            if a.block and l.get("block") != a.block:
                continue
            key = (l.get("block"), src, l.get("status") or "proposal")
            rows[key] = rows.get(key, 0) + 1
    for (b, src, st), n in sorted(rows.items(), key=lambda x: (str(x[0][0]), x[0][1], x[0][2])):
        print(f"{b:4} {src:6} {st:9} {n}")


def cmd_next(a):
    lead = pick(read_jsonl(QUEUE), a.block, a.kinds)
    print(json.dumps(lead, ensure_ascii=False, indent=1) if lead else "no open lead with an enabled agent")


def cmd_add_curate(a):
    queue, done = read_jsonl(QUEUE), read_jsonl(DONE)
    if any(l["kind"] == "curate" and l["target"] == a.block and l["status"] in ("open", "assigned") for l in queue):
        sys.exit(f"a curate lead for {a.block} is already open")
    lead = {"id": f"L-{next_id(queue, done):06d}", "block": a.block, "kind": "curate", "target": a.block,
            "params": {}, "priority": 1, "status": "open", "hop": 0, "from": "owner", "created_by": "orchestrator",
            "created": now(), "assigned_to": None, "outcome": None}
    queue.append(lead)
    write_jsonl(QUEUE, queue)
    print(f"queued {lead['id']} curate {a.block}")


def cmd_apply(a):
    path = Path(a.file).resolve()
    decisions = read_jsonl(path)
    queue, done = read_jsonl(QUEUE), read_jsonl(DONE)
    n = next_id(queue, done)
    curated_by = path.stem
    acc = dead = skipped = 0
    for d in decisions:
        f = ROOT / d["inbox"]
        if not f.exists():
            print(f"skip: {d['inbox']} not found (already applied?)")
            skipped += 1
            continue
        lead = json.loads(f.read_text(encoding="utf-8"))
        lead["id"] = f"L-{n:06d}"
        n += 1
        lead.setdefault("params", {})
        lead["params"]["curated_by"] = curated_by
        lead["params"]["inbox_file"] = d["inbox"]
        if d["decision"] == "accept":
            lead.update(status="open", priority=int(d.get("priority", lead.get("priority", 2))),
                        assigned_to=None, outcome=None)
            lead["params"]["rank"] = d.get("rank")
            queue.append(lead)
            acc += 1
        else:
            lead.update(status="dead", outcome=f"dead ({curated_by}): {d.get('reason', 'no reason given')}")
            done.append(lead)
            dead += 1
        if not a.dry_run:
            f.unlink()
    if a.dry_run:
        print(f"dry run: would accept {acc}, mark dead {dead}, skip {skipped}")
        return
    write_jsonl(QUEUE, queue)
    write_jsonl(DONE, done)
    print(f"accepted {acc}, dead {dead}, skipped {skipped}; next id L-{n:06d}")


def prompt_for(lead, role):
    return (
        "You are launched by scripts/orchestrate.py on exactly one lead. "
        "Read HANDOVER.md in full first, then your role brief, and work only this lead:\n\n"
        f"```json\n{json.dumps(lead, ensure_ascii=False, indent=1)}\n```\n\n"
        f"Write your log to logs/{role}/{lead['id']}.md. Do not edit leads/queue.jsonl or leads/done.jsonl, "
        "do not commit and do not push. End your reply with one line `OUTCOME: done` or "
        "`OUTCOME: blocked - <reason>`."
    )


def check_outputs(lead, role, before):
    problems = []
    log = ROOT / "logs" / role / f"{lead['id']}.md"
    if not log.exists():
        problems.append(f"no log at {log.relative_to(ROOT)}")
    cards = [p for p in changed_paths() if p.startswith("cards/") and p.endswith(".md") and p not in before]
    if cards:
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "check_cards.py"), "--quiet", *cards],
                           cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            fails = [l.strip()[6:] for l in r.stdout.splitlines() if l.startswith("FAIL")]
            problems.append(f"card checker fails on {', '.join(fails)}")
    elif lead["kind"] == "read_paper":
        problems.append("no card written or changed")
    return problems, cards


def set_lead(lead_id, **fields):
    queue = read_jsonl(QUEUE)
    for l in queue:
        if l["id"] == lead_id:
            l.update(fields)
            lead = l
    if fields.get("status") == "done":
        queue = [l for l in queue if l["id"] != lead_id]
        done = read_jsonl(DONE)
        done.append(lead)
        write_jsonl(DONE, done)
    write_jsonl(QUEUE, queue)
    return lead


def run_one(lead, a):
    agent, role = AGENTS[lead["kind"]]
    print(f"\n== {lead['id']} {lead['kind']} {lead['target']} -> {agent}", flush=True)
    if a.dry_run:
        print(prompt_for(lead, role))
        return "dry-run"
    before = set(changed_paths())
    set_lead(lead["id"], status="assigned", assigned_to=agent)
    cmd = ["claude", "-p", "--agent", agent, "--permission-mode", "acceptEdits", "--allowedTools", TOOLS]
    if a.model:
        cmd += ["--model", a.model]
    cmd += ["--", prompt_for(lead, role)]  # after `--`, so the CLI never reads it as a flag value
    out_dir = ROOT / "logs" / "orchestrator"
    out_dir.mkdir(parents=True, exist_ok=True)
    transcript = out_dir / f"{lead['id']}.txt"
    try:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=a.timeout * 60)
        reply = (r.stdout or "") + (f"\n[stderr]\n{r.stderr}" if r.stderr.strip() else "")
        rc = r.returncode
    except subprocess.TimeoutExpired as e:
        reply, rc = f"{e.stdout or ''}\n[timeout after {a.timeout} min]", 124
    transcript.write_text(reply, encoding="utf-8")

    m = re.findall(r"OUTCOME:\s*(done|blocked)\s*[-:]?\s*(.*)", reply, re.I)
    said, why = (m[-1][0].lower(), m[-1][1].strip()) if m else (None, "")
    problems, cards = check_outputs(lead, role, before)
    files = [p for p in changed_paths() if p not in before]
    if rc != 0:
        status, outcome = "blocked", f"agent exited {rc}; see logs/orchestrator/{lead['id']}.txt"
    elif said == "blocked":
        status, outcome = "blocked", why or "agent reported blocked"
    elif problems:
        status, outcome = "blocked", "outputs failed checks: " + "; ".join(problems)
    else:
        status, outcome = "done", ", ".join(files[:20]) + (f" (+{len(files) - 20} more)" if len(files) > 20 else "")
    set_lead(lead["id"], status=status, outcome=outcome)
    print(f"   {status}: {outcome[:300]}")

    git("add", "--", *COMMIT_PATHS)
    msg = f"{lead['id']} {lead['kind']} {lead['target']}"
    c = git("commit", "-q", "-m", msg, check=False)
    print(f"   commit: {msg}" if c.returncode == 0 else f"   commit failed: {c.stdout}{c.stderr}".strip())
    return status


def cmd_run(a):
    if git("status", "--porcelain", "--", *COMMIT_PATHS).stdout.strip() and not a.dry_run:
        sys.exit("uncommitted changes under " + " ".join(COMMIT_PATHS) + ": commit or stash them first")
    n = 0
    while n < a.max:
        lead = pick(read_jsonl(QUEUE), a.block, a.kinds, a.exclude_blocks, a.origin)
        if not lead:
            print("no open lead with an enabled agent")
            break
        status = run_one(lead, a)
        n += 1
        if a.dry_run:
            break
        if status == "blocked" and a.stop_on_blocked:
            break
    print(f"\n{n} lead(s) worked")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    kinds = lambda s: [k.strip() for k in s.split(",") if k.strip()]

    p = sub.add_parser("status"); p.add_argument("--block"); p.set_defaults(fn=cmd_status)
    p = sub.add_parser("next"); p.add_argument("--block"); p.add_argument("--kinds", type=kinds, default=DEFAULT_KINDS)
    p.set_defaults(fn=cmd_next)
    p = sub.add_parser("add-curate"); p.add_argument("block"); p.set_defaults(fn=cmd_add_curate)
    p = sub.add_parser("apply"); p.add_argument("file"); p.add_argument("--dry-run", action="store_true")
    p.set_defaults(fn=cmd_apply)
    p = sub.add_parser("run")
    p.add_argument("--block")
    p.add_argument("--kinds", type=kinds, default=DEFAULT_KINDS, help="enabled lead kinds, comma-separated")
    p.add_argument("--origin", help="only leads whose `from` equals this, e.g. card-backlog")
    p.add_argument("--exclude-blocks", type=kinds, default=[], help="blocks to skip, comma-separated")
    p.add_argument("--max", type=int, default=1, help="leads to work before stopping")
    p.add_argument("--timeout", type=int, default=90, help="minutes per lead")
    p.add_argument("--model", help="override the agent's model")
    p.add_argument("--stop-on-blocked", action="store_true")
    p.add_argument("--dry-run", action="store_true", help="print the prompt for the next lead, launch nothing")
    p.set_defaults(fn=cmd_run)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
