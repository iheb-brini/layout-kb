# layout-kb

A verified, source-linked knowledge base of document layout analysis, built one block at a time by agents and checked by its owner.

## Start here

| Read | For |
| --- | --- |
| [HANDOVER.md](HANDOVER.md) | Mission, scope, formats, hard rules, role briefs. Every agent gets this file. |
| [docs/ROADMAP.md](docs/ROADMAP.md) | What happens in each phase, entry and exit checks, open decisions. |
| [docs/RESOURCES.md](docs/RESOURCES.md) | Compute tiers, environments, storage, proposed experiments and how they are approved. |
| [legacy/README.md](legacy/README.md) | The earlier library, kept as hints only. |

## See the state

```bash
cd app && npm install && npm run build && cd ..   # first time, and after changing app/src
python scripts/dashboard.py --serve
```

Open http://localhost:8765. The React app re-reads the repository on every load, on "Reload data", and when you return to its tab: block progress, your tasks, things to validate, paper access, leads, cards, experiments and resources.

## Agents

Five Claude Code agents in `.claude/agents/` (handover section 8.9): `resource-finder` proposes new papers, datasets and code; `resource-explorer` works one lead and writes cards; `report-writer` writes block reports, reviews and owner digests; `progress-reporter` refreshes the progress artifact (URL in `progress/artifact.json`); `ui-improver` fixes the look of and adds features to the progress artifact and the local dashboard.

## Layout

| Path | Content | Written by |
| --- | --- | --- |
| `cards/` | One markdown file per paper, dataset, method, concept, metric, code repository | Agents |
| `results/results.csv` | Reported and reproduced numbers, one per row | Curator |
| `leads/queue.jsonl` | The work queue | Orchestrator |
| `leads/inbox/`, `results/inbox/` | Proposals waiting for the curator | Agents |
| `blocks/<block>/` | Index and report per knowledge block | Curator, writer |
| `runs/` | One folder per experiment run | Code agent, experimenter |
| `probe/` | 60 fixed public pages for quick tests | Dataset agent |
| `roles/` | One brief per agent role, generated from HANDOVER section 8 | `scripts/setup_repo.py` |
| `papers/access.csv` | Which papers were read, and which the owner must fetch | `scripts/papers.py` |
| `resources/` | Machines, environments, storage, proposed experiments | Owner, curator |
| `legacy/` | Earlier library: hints, never sources | `scripts/legacy.py` |
| `data/` | Downloaded datasets and caches (git-ignored) | Agents |

## State

Phase 0 (December 2026): the repository is set up and 11 seed leads are queued; no cards exist yet. See section 1 of the roadmap.
