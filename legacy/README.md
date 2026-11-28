# legacy/ — hints only

A frozen copy of the owner's earlier literature library. **Nothing here is a source.** Do not cite it, and do not copy from it into a card. The rules are HANDOVER.md rule 7.11 and section 14.

Do not edit files here by hand. Only `scripts/legacy.py` writes to this folder.

## What is here

| Path | Content |
| --- | --- |
| `SOURCE.json` | Source repository, commit and time of the copy |
| `library/topics/` | 131 old cards: 36 datasets, 33 methods, 25 tools, 36 papers, 1 mini-survey |
| `library/registry/` | Old dataset and tool tables, BibTeX file |
| `library/_meta/lessons.md` | Three process lessons from the old project |
| `docs/` | 14 long research documents |
| `id_check.csv` | Each old DOI / arXiv id checked against Crossref / arXiv |
| `mapping.csv` | One row per old card and per reference-list entry: block, scope, action, lead |
| `leads/<block>/` | Staged leads, released to `leads/inbox/` when the owner opens the block |
| `seed_hints.json` | Hints merged into the seed leads of HANDOVER section 12 |
| `released.json` | Blocks already released |

## Why it is not trusted

- No card has per-line sources.
- Much of the text was drafted from AI research reports.
- 9 of 26 paper identifiers failed the registry check on 2026-11-28: 6 resolve to a different title, 3 were not found.
- 30 of 36 dataset cards give the licence as "open", with no licence name.
- Cards carry one project's priorities and recommendations, which do not belong in a project-agnostic knowledge base.

## What was changed in the copy

The generated `## Graph` block at the end of each card was removed. Nothing else. The copy was taken from the working tree, which had uncommitted changes (see `SOURCE.json`).

## Commands

```bash
python scripts/legacy.py stats
python scripts/legacy.py build
python scripts/legacy.py release <block>
```
