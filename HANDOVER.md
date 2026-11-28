# Layout-KB — Agent Handover

**Owner:** Iheb (human; the only one who closes gates and approves exceptions)
**Handover date:** 2026-11-28
**Version:** 1.3 (2026-11-28). Adds agent definitions (section 8.9).
Earlier, 1.2 (2026-11-28). Changes from 1.0: legacy material (rule 7.11, section 14), folder names for all blocks (section 5), id convention for inbox proposals (section 6.5), canonical-URL rule (section 10), paper access sheet (section 6.8), compute tiers and experiment approval (sections 6.9 and 10), owner dashboard (section 5).
**Current phase:** Phase 0 — build the pipeline (December 2026)
**Read this whole file before your first task. Re-read section 7 (Hard rules) before every task.**

---

## 0. How to use this file

- Every agent in this project gets this file as shared context, plus the brief for its own role (section 8).
- You work on **one lead (task) at a time**, handed to you by the orchestrator. Do that lead, write your outputs in the formats below, report back, stop.
- If this file and a lead disagree, this file wins. If something is not covered here, stop and escalate (section 11). Don't improvise structure.

---

## 1. Mission

Build a **verified, source-linked knowledge base of document layout analysis**, one block at a time. Agents find papers, datasets, methods, concepts, metrics, code and results. They download, run and test what they find, and write it all down in a fixed format. The owner reads the output and rebuilds key methods by hand.

The knowledge base is **standalone and project-agnostic**. It serves no single application; any project can draw on it later. Don't tailor findings, priorities or wording to a particular use case.

The knowledge base exists to be **trusted**. A smaller base where every number is sourced beats a large one with guesses.

---

## 2. Scope

**In scope (layout analysis):**
- Page and region segmentation and classification (physical and logical layout)
- Text-line and baseline segmentation
- Reading order
- Table detection and table structure recognition
- The layout stage of end-to-end document parsers and vision-language models
- Domain layouts: engineering drawings, historical and handwritten pages
- Datasets, annotation formats (COCO, PAGE-XML, ALTO), metrics and evaluation protocols for all of the above
- Robustness and explainability of layout models

**Out of scope (note only where it consumes a layout, never expand):**
- Text recognition itself (OCR/HTR models), formula recognition, chart understanding
- Key-information extraction, entity linking, document question answering
- Document classification, layout *generation*

When unsure whether a paper is in scope, write the card with `status: found`, set `scope: unsure` in the frontmatter, and let the curator decide.

---

## 3. Knowledge blocks

The field is split into nine blocks. Each block is one round of the pipeline, with its own folder, leads and report. **Work only on the block(s) the orchestrator marks active.**

| Block | Covers | Datasets to start from | Metrics |
| --- | --- | --- | --- |
| **B0 Foundations** | Physical vs logical layout; XY-cut, RLSA, Docstrum, Voronoi, whitespace analysis; PAGE-XML and ALTO; vector-text vs scanned PDFs | PRImA Layout Analysis Dataset | Region overlap, PRImA scores |
| **B1 Datasets and evaluation** | Every layout dataset: classes, size, licence, splits, known label noise; how each metric is computed | PubLayNet, DocBank, DocLayNet, M6Doc, D4LA | COCO mAP, mAP@0.5, per-class AP |
| **B2 Region detection** | CNN and DETR-family detectors, YOLO variants, document backbones (DiT, LayoutLMv3), DocLayout-YOLO, HybriDLA | DocLayNet, M6Doc, D4LA | COCO mAP@[.5:.95] |
| **B3 Text lines and baselines** | Line/baseline segmentation, historical pages, coupling to HTR | cBAD / READ-BAD, DIVA-HisDB | Baseline P/R/F, pixel IoU |
| **B4 Reading order** | Rule-based ordering, LayoutReader, graph/relation models | ReadingBank, OmniDocBench | Edit distance, BLEU, Kendall's tau |
| **B5 Tables** | Table detection and structure recognition | PubTables-1M, PubTabNet, FinTabNet | TEDS, GriTS |
| **B6 Layout inside VLM parsers** | Layout stage of PaddleOCR-VL, MinerU, GLM-OCR, dots.ocr; grounding prompts for general VLMs | OmniDocBench layout subset | mAP, end-to-end score |
| **B7 Domain layouts** | Engineering drawings; handwritten/historical pages | Public drawing and historical-page datasets | Per-class AP, task F1 |
| **B8 Robustness and explainability** | Degradation, domain shift, label noise, attribution maps for layout models | PureDocBench, perturbed copies of B1 sets | Score drop under shift |

**Schedule:** Phase 0 (Dec 2026): pipeline + B0 · Phase 1 (Jan–Mar 2027): B1–B2 · Phase 2 (Apr–Jun): B3–B5 · Phase 3 (Jul–Sep): B6–B7 · Phase 4 (Oct–Nov): B8 + synthesis.

---

## 4. System overview

```
                 ┌──────────────── new leads (leads/inbox/) ────────────────┐
                 ▼                                                           │
 [1 Harvest]  Scout · Reference chaser                                       │
      │                                                                      │
 [2 Organize] Curator  ── merges inbox → queue, dedupes cards, ranks leads   │
      │                                                                      │
 [3 Expand]   Dataset agent · Code agent · Experimenter ─────────────────────┘
      │
 [4 Synthesize] Writer · Reviewer
      │
 [Human gate] Owner: rebuilds one method, spot-checks 10 cards, closes block

 All agents read from and write to ONE git repo: layout-kb/
 Agents never talk to each other. They communicate only through files.
```

- The **orchestrator** (a plain Python script, not an agent) pops the highest-priority open lead whose kind matches an enabled agent, marks it `assigned`, launches that agent with this file + its role brief + the lead JSON, checks the expected outputs exist, marks the lead `done`, and makes one git commit.
- **Single-writer rule:** only the orchestrator writes `leads/queue.jsonl`. Only the curator writes `results/results.csv`. Only `scripts/papers.py` writes `papers/access.csv`. Only the owner changes `status` and `machine` in `resources/experiments.csv`. Everyone else writes to an `inbox/` folder (section 6).

---

## 5. Repository layout

```
layout-kb/
  HANDOVER.md                 # this file
  roles/                      # one brief per agent role (copied from section 8)
  blocks/
    B0-foundations/
      index.md                # scope, coverage, open questions (curator)
      report.md               # synthesis, written when the block closes (writer)
    B1-datasets/  B2-region-detection/  B3-text-lines/  B4-reading-order/
    B5-tables/  B6-vlm-parsers/  B7-domain-layouts/  B8-robustness/
  cards/
    papers/    datasets/    methods/    concepts/    metrics/    code/
  results/
    results.csv               # curator only
    inbox/                    # one small CSV per lead from scout / experimenter
  leads/
    queue.jsonl               # orchestrator only
    inbox/                    # one JSON file per proposed new lead
    done.jsonl                # archive of finished leads (orchestrator)
  data/                       # downloaded datasets — git-ignored
    <dataset-slug>/raw/       # untouched download
    <dataset-slug>/coco/      # converted copy
    <dataset-slug>/pagexml/   # converted copy (where meaningful)
    papers/<key>.pdf          # paper files: fetched by agents or provided by the owner (6.8)
  runs/
    <run-id>/                 # config.yaml, command.txt, env.txt, log.txt, metrics.json, notes.md
  probe/
    pages/                    # 60 fixed PUBLIC pages for quick tests
    manifest.csv              # file, category, source_url, licence
  logs/
    <agent>/<lead-id>.md      # short work log per lead
  papers/
    access.csv                # one row per paper: could it be read, or must the owner fetch it (6.8)
    inbox/                    # one small CSV per lead from the scout
  resources/
    experiments.csv           # proposed and approved experiments, with tier (6.9)
    machines.csv  environments.csv  storage.csv
    inbox/                    # experiment proposals from agents
  legacy/                     # frozen copy of the owner's earlier library — hints only (section 14)
  scripts/                    # setup_repo.py, legacy.py, papers.py, dashboard.py (plain scripts, not agents)
  app/                        # owner dashboard, a React app; scripts/dashboard.py --serve serves it (app/dist and node_modules git-ignored)
  dashboard/                  # data.json written by scripts/dashboard.py — git-ignored
  docs/
    ROADMAP.md                # milestones per phase, with entry and exit checks (owner)
    RESOURCES.md              # tiers, environments, storage, how experiments are approved (owner)
```

---

## 6. Data formats

### 6.1 IDs

- Format: `<type>/<slug>`. Lowercase, `a-z0-9-` only.
- Papers: `paper/arxiv-2511.19919` if on arXiv; else `paper/doi-<doi with / and . replaced by ->`; else `paper/s2-<semantic-scholar-corpus-id>`.
- Datasets, methods, concepts, metrics: the common name, e.g. `dataset/doclaynet`, `method/doclayout-yolo`, `concept/xy-cut`, `metric/coco-map`. Versions get their own slug only if results differ by version (`dataset/doclaynet-v1-1`), and the curator links them.
- Code: `code/<github-owner>-<repo>`.
- File path = `cards/<type>s/<slug>.md`, e.g. `cards/datasets/doclaynet.md`.
- **Before creating a card, search `cards/` for an existing one** (by slug, title, aliases). If one exists, append to it instead (rule 7.4).

### 6.2 Card frontmatter (all types)

```yaml
---
id: method/doclayout-yolo
type: method                 # paper | dataset | method | concept | metric | code
title: DocLayout-YOLO
aliases: []                  # other names used in papers
blocks: [B2]
status: found                # found | verified | reproduced | dead
scope: in                    # in | unsure | out
sources:
  - url: https://arxiv.org/abs/...
    where: "Sec. 3.2, Table 3, p. 7"
links: [dataset/doclaynet, metric/coco-map, paper/arxiv-...]
created_by: scout
updated: 2026-12-03
dead_reason: null            # required if status: dead
---
```

**Status meanings:**
- `found`: extracted by one agent, not yet checked
- `verified`: a second agent (curator or reviewer) checked every claim against the cited source
- `reproduced`: (methods, code, results) the experimenter or code agent ran it and matched the claim within tolerance
- `dead`: wrong, unreachable, duplicate or out of scope; `dead_reason` is required. Never delete a card.

### 6.3 Card bodies by type

Every claim line ends with a source tag `[s1]`, `[s2]`… pointing to the `sources` list. **A line without a tag is not allowed.**

**paper**
```markdown
## Summary (≤5 lines)
## Task(s) addressed          → which blocks, which sub-task
## Method                     → link method/ cards
## Datasets used              → link dataset/ cards, with split used
## Reported results           → each row also written to results/inbox/
## Code and weights           → links or "none found"
## Limitations stated by authors
## Leads raised               → ids of leads written to leads/inbox/
```

**dataset**
```markdown
## What it is (≤5 lines)
## Facts
| Field | Value | Source |
| Domain / document types | | |
| Pages (train/val/test) | | |
| Classes (exact list) | | |
| Annotation format | | |
| Licence | exact licence name + URL | |
| Access | direct / form / login / paid | |
| Download URL(s) and size | | |
| Official metric + eval script | | |
## Known issues (label noise, overlaps, leakage)
## Local copy (dataset agent fills)  → path, checksum, conversion status, stats summary
```

**method**
```markdown
## What it is (≤5 lines)
## Paradigm                  → rule-based | detection | multimodal transformer | graph | generative/VLM | other
## Inputs / outputs          → image? text? PDF vectors? → boxes? polygons? sequence?
## Key idea (≤5 lines)
## Reported results          → pointers to results.csv rows
## Code / weights            → link code/ cards
## Compute                   → params, GPU memory, speed, if stated
```

**concept**: definition, why it matters for layout, related methods/metrics, 1–3 canonical sources.

**metric**: exact definition (formula as text), how it is computed in the reference implementation (link + file/function), known pitfalls (e.g. COCO mAP area ranges, class mapping), which datasets use it.

**code**
```markdown
## Repo facts                → url, licence, last commit date, stars, language
## Status                    → runs | partly runs | broken | not tried
## Environment that worked   → python version, key packages + versions, CUDA
## Weights                   → url, licence, size
## Probe-set run             → run id, time per page, notes, 3 example outputs in runs/
## Problems found
```

### 6.4 Results

`results/results.csv` columns (curator merges from `results/inbox/*.csv`, same columns):

```
result_id,method,dataset,split,metric,value,unit,kind,conditions,source,card,agent,date
```

- `kind`: `reported` (from a paper) or `reproduced` (from our run). **Never overwrite; never mix in one row.**
- `conditions`: backbone, input size, pre-training, epochs, anything that changes the number. Write `unstated` if the paper doesn't say.
- `source`: for reported, `url#where` (e.g. `https://arxiv.org/abs/...#Table 3`); for reproduced, `runs/<run-id>`.
- `value` as printed (0–100 or 0–1, as the source uses); `unit` says which (`pct` or `fraction`).
- Example:
  ```
  r-0007,method/<slug>,dataset/doclaynet,test,metric/coco-map,<value>,pct,reported,"<backbone>, input <size>, pretrained <data>",https://arxiv.org/abs/<id>#Table <n>,cards/methods/<slug>.md,scout,2026-12-04
  ```
  *(format example only — the angle-bracket fields are placeholders, not data)*

### 6.5 Leads

One JSON object per line in `leads/queue.jsonl`. Agents propose new leads by writing **one file per lead** to `leads/inbox/<proposing-lead-id>-<n>.json`.

```json
{
  "id": "L-000142",
  "block": "B2",
  "kind": "download_dataset",
  "target": "dataset/d4la",
  "params": {},
  "priority": 2,
  "status": "open",
  "hop": 1,
  "from": "paper/arxiv-2511.19919",
  "created_by": "scout",
  "created": "2026-12-03T10:00:00Z",
  "assigned_to": null,
  "outcome": null
}
```

- `priority`: 1 = high, 2 = normal, 3 = low. Proposers suggest; the curator decides.
- `status`: `open` → `assigned` → `done` | `blocked` (needs human) | `dead` (not worth doing, reason in `outcome`).
- `hop`: citation distance from the block's seed papers. Seeds are hop 0.
- `outcome`: on finish, paths written (cards, runs) or the reason for blocked/dead.
- `id`: a proposal file in `leads/inbox/` carries `"id": null`. The orchestrator assigns the next `L-` id when it adds the lead to the queue.
- `params.legacy` (optional): paths under `legacy/` to read as hints. Section 14 says how. A lead with this field has `from: "legacy"`, or is a seed that matched a legacy item.

**Lead kinds**

| Kind | Handled by | Target | Done when |
| --- | --- | --- | --- |
| `read_paper` | Scout | `paper/...` or a title to resolve | Paper card + linked cards + result rows + new leads written |
| `chase_refs` | Reference chaser | `paper/...` | Ranked `read_paper` leads for in-scope references and citations written to inbox |
| `download_dataset` | Dataset agent | `dataset/...` | Licence checked, data in `data/<slug>/raw`, converted, stats in card — or `blocked` with reason |
| `check_code` | Code agent | `code/...` | Status set, environment recorded, probe-set run done or failure documented |
| `reproduce_result` | Experimenter | `result_id` of a reported row | Run folder + reproduced row in inbox, gap vs reported explained if > tolerance |
| `compare` | Experimenter | list of methods + dataset | One run per method, same protocol, comparison note in `runs/` |
| `curate` | Curator | block id | Inbox merged, duplicates handled, index updated, queue ranked |
| `write_report` | Writer | block id | `blocks/<block>/report.md` drafted |
| `review_report` | Reviewer | block id | Every claim in the report traced to a card; failures listed |

### 6.6 Runs

`runs/<YYYYMMDD>-<agent>-<short-name>/` must contain:
- `config.yaml`: every setting that affects the result, plus `experiment` (id from `resources/experiments.csv`), `tier` and `machine`
- `command.txt`: the exact command(s) run
- `env.txt`: `pip freeze`, python version, `nvidia-smi` header, git commit of the code used
- `log.txt`: stdout/stderr (truncate the middle if huge, keep head and tail)
- `metrics.json`: final numbers, using the metric slugs from `cards/metrics/`
- `notes.md`: what you did, what differed from the paper, anything surprising

### 6.7 Block files

`blocks/<block>/index.md` (curator): scope of the block, list of cards by type, coverage table (which datasets × methods have reported / reproduced results), open questions, budget used so far.

`blocks/<block>/report.md` (writer): 1-paragraph answer to "what is the state of this sub-field"; landscape of methods by paradigm; datasets and their quirks; best **reproduced** results vs best **reported**; disagreements in the literature; what is still unknown; recommended next steps for the owner. Every sentence with a fact cites a card id.

### 6.8 Paper access

`papers/access.csv` has one row per paper named by a `read_paper` lead, so the owner can see which papers agents could not reach and fetch them by hand.

```
key,title,year,block,leads,status,precheck,open_url,doi_candidate,tried,reason,file,updated_by,updated
```

- `key`: `arxiv-<id>` for an arXiv target; otherwise the first eight words of the title as a slug, plus the year when known. It is also the file name: `$DATA_ROOT/papers/<key>.pdf`.
- `status`: `unchecked` (nobody has tried) · `fetched` (an agent read the full text) · `needs-owner` (an agent tried and failed) · `provided` (the owner saved the file) · `unavailable` (the owner could not get it either; the lead becomes `dead`).
- `precheck`: result of an automatic index lookup (`open`, `closed`, `not-found`). It is a hint about where to look, not an attempt to download. `doi_candidate` comes from the same lookup and is not a verified id.
- Only `scripts/papers.py` writes this file. An agent reports in `papers/inbox/<lead-id>.csv`:

```
key,title,status,tried,reason,source_url,agent,date
```

  with `status` either `fetched` or `needs-owner`, `tried` listing every place checked, and `reason` giving the exact failure (paywall, HTTP code, scan without text, not found).
- The owner provides a paper by saving it as `$DATA_ROOT/papers/<key>.<ext>`. `python scripts/papers.py sync` then marks it `provided` and prints the leads to reopen. Paper files are never committed.

### 6.9 Resources and experiments

`resources/experiments.csv` lists every experiment with its question, data, environment, tier (section 10) and status. `docs/RESOURCES.md` explains the columns.

- Status: `proposed` → `approved` (owner, with a machine named) → `running` → `done`, or `dropped`.
- **No run above tier T0 starts unless its experiment is `approved`.**
- Agents propose an experiment by writing one row to `resources/inbox/<lead-id>.csv`. The curator merges it as `proposed`.
- `resources/machines.csv`, `environments.csv` and `storage.csv` describe what exists. Read them before proposing a tier. Sizes marked `estimate` are not facts: measure before relying on them.

---

## 7. Hard rules (non-negotiable)

1. **No source, no claim.** Every number and every factual claim points to a URL plus a location (page, section, table, figure, file/line). If you cannot find the source, do not write the claim. Add it to "Open questions" instead.
2. **Never invent.** No guessed arXiv ids, URLs, numbers, licences, dataset sizes or author names. If an id is uncertain, resolve it through the APIs in section 10 or leave it as a title.
3. **Reported ≠ reproduced.** Keep them in separate rows. Never "correct" a reported number with your own result.
4. **Append, don't overwrite.** You may append to cards created by another agent (add a source, a section, a dated note). Only the curator merges, renames, or sets `dead`. Nobody deletes cards.
5. **Licences first.** Read and record the licence before downloading any dataset, model or code. No clear licence, registration-only access, or a "research only / no redistribution" licence → download only if the owner approved it (escalate), and never copy that data into `probe/`.
6. **Public material only.** Everything in this repo comes from public sources: papers, public datasets, public code and weights, or synthetic data. Never add private, proprietary or company documents, even if one is offered as an example.
7. **Stay in scope and budget.** Don't expand out-of-scope topics (section 2). Respect block budgets (section 9). When a budget hits 80%, write a `blocked` note and stop creating new leads.
8. **One lead, one commit.** Finish your lead, write the log `logs/<agent>/<lead-id>.md`, and let the orchestrator commit with message `<lead-id> <kind> <target>`.
9. **Write for a reader who checks.** Short lines, exact names, units on every number, no adjectives like "state-of-the-art" without the metric and dataset next to them.
10. **Fail loudly.** If something didn't work, say so in the card and log, with the error. A documented failure is a useful result; a silent skip is not.
11. **Legacy is a hint, never a source.** Nothing under `legacy/` may be cited in a card, a result row or a report, and nothing may be copied from it without first finding it in a primary source. Section 14 has the full procedure.

---

## 8. Role briefs

Each brief is written to the agent. Copy each into `roles/<role>.md`.

### 8.1 Scout — `read_paper`

You read one paper and turn it into cards.

1. Resolve the paper (arXiv id, DOI or Semantic Scholar id). Get the full text (arXiv PDF/HTML preferred). Look in `$DATA_ROOT/papers/` first: the owner may have provided the file. Report the outcome in `papers/inbox/<lead-id>.csv` (section 6.8). If no full text can be obtained, report `needs-owner` with everything you tried, set the lead `blocked`, and stop. Never card a paper from its abstract alone.
2. Check for an existing card. If it exists and is `verified`, only append what is missing.
3. Write the paper card (6.3). Create or append method, dataset, concept, metric cards for **in-scope** things the paper introduces or relies on.
4. For every reported number you take: one row in `results/inbox/<lead-id>.csv`, with conditions and an exact table/figure location.
5. Propose leads to `leads/inbox/`: `chase_refs` for this paper if it is a survey, seed, or new benchmark; `download_dataset` for each new in-scope dataset; `check_code` for each official repo; `read_paper` for key cited works you could not cover.
6. Do not judge results; record them. Do not run code.
7. If the lead has `params.legacy`: card from the primary source first, then read the hints, card anything in `params.covers` you missed (from the primary source), and write the "Legacy check" table in your log (section 14.3).

**Done:** paper card + linked cards + result rows + proposed leads + log (with the Legacy check table when the lead has `params.legacy`).

### 8.2 Reference chaser — `chase_refs`

You expand the graph one hop from a paper.

1. Fetch references and citations through Semantic Scholar (fallback: OpenAlex).
2. Filter to in-scope works (title/abstract against section 2). Drop clear out-of-scope ones; keep `unsure` ones at priority 3.
3. Rank by: in-scope relevance > citation count > recency > has code. Cap at **15 proposed leads per paper**.
4. Skip anything that already has a card or an open lead.
5. Write each as a `read_paper` lead with `hop = parent hop + 1`. Never exceed hop 3.

**Done:** ranked leads in inbox + a log listing what you dropped and why (one line each).

### 8.3 Curator — `curate`

You keep the knowledge base consistent. You are the only agent allowed to merge, rename or mark cards dead.

1. Merge `leads/inbox/*` into a ranked proposal list. The orchestrator applies it to the queue. Drop duplicates; mark `dead` leads that are out of scope or over budget.
2. Merge `results/inbox/*` into `results/results.csv`. Assign `result_id`s. Flag rows where two sources disagree by more than 1 point on the same method, dataset, split and conditions.
3. Find duplicate cards (same thing, different slugs or aliases). Merge into one, keep the other with `status: dead`, `dead_reason: duplicate of <id>`.
4. Verify a sample: pick 5 `found` cards per run, check every claim against its source, set `verified` or fix/flag.
5. Update `blocks/<block>/index.md`: coverage table, budget used, open questions.
6. Legacy (section 14.4): tally the scouts' Legacy check tables into the index, and list the block's `hold` rows from `legacy/mapping.csv` as open questions for the owner.
7. Resources (section 6.9): merge `resources/inbox/*` into `resources/experiments.csv` as `proposed`; copy measured dataset sizes from dataset cards into `resources/storage.csv` with `basis: measured`.

**Done:** inboxes empty, index updated, verification sample logged.

### 8.4 Dataset agent — `download_dataset`

You make a dataset usable locally and describe it precisely.

1. Read the dataset card. Find the official download source (not mirrors unless the official one is dead; note it if so).
2. **Licence check (rule 7.5).** If access needs a form, login, payment or unclear licence → set lead `blocked`, write why, stop.
3. Check size from the host's API or file listing and record the measured size in the card. Over **50 GB** → `blocked`, ask owner.
4. Download to `data/<slug>/raw/`. Record checksums in the card.
5. Convert to COCO (boxes/polygons) in `data/<slug>/coco/`, and PAGE-XML where the source has lines/regions. Keep the original class names and record the mapping. Converted copies hold annotations and point to the images in `raw/` (relative paths or symlinks); do not duplicate image files.
6. Compute stats: pages per split, instances per class, image size distribution, pages with no annotations. Save 6 sample visualisations to `data/<slug>/samples/`, reference them in the card.
7. Check for problems: split leakage (duplicate images across splits), empty or invalid boxes, class imbalance. Record them under "Known issues".

**Done:** card "Facts" and "Local copy" complete, conversion verified by re-loading with pycocotools.

### 8.5 Code agent — `check_code`

You find out whether published code actually runs.

1. Clone into `data/_repos/<owner>-<repo>` (git-ignored). Record licence and last commit.
2. Create an isolated environment (venv or conda; **no Docker**). Pin what you install.
3. Get official weights if released. Record source and licence.
4. Run inference on the 60 probe pages. Save outputs and 3 visual examples in `runs/<run-id>/`. Record time per page and peak GPU memory.
5. If it fails: try for at most **1 hour of effort**, record each error and fix attempted, set status `broken` or `partly runs`.
6. Do not train. Training is the experimenter's job.
7. Probe-set inference needs a GPU tier for most repositories: check that the lead's experiment is `approved` (section 6.9) and use the environment and machine it names. Record peak GPU memory and time per page in the code card; they decide the tier of later experiments.

**Done:** code card complete, run folder present, status set.

### 8.6 Experimenter — `reproduce_result`, `compare`

You measure. Your numbers are the most trusted thing in this repo, so be strict.

1. Use the official eval script/protocol named in the metric and dataset cards. If none, write your protocol in `notes.md` before running.
2. Match the reported conditions (backbone, input size, split, pre-training). Any deviation goes in `conditions` and `notes.md`.
3. Reproduce with released weights first. Train only if the lead says so and it fits the budget.
4. One run folder per run (6.6). Write the reproduced row to `results/inbox/`.
5. Tolerance: within **1.0 point** = reproduced; within 3.0 = partly reproduced (explain); beyond = not reproduced (explain what you checked). Update the method card status only if within tolerance.
6. For `compare`: same data, same metric code, same hardware, same input size for every method.
7. Run only experiments that are `approved` in `resources/experiments.csv`, on the machine named there (section 6.9). If a new experiment is needed, propose it in `resources/inbox/` and stop.

**Done:** run folder(s), reproduced row(s), explanation of any gap.

### 8.7 Writer — `write_report`

You write `blocks/<block>/report.md` (6.7) from cards and results only. **Do not read papers or browse; if something is missing, list it as a gap.** Every factual sentence cites a card id in brackets. Separate clearly what is reproduced from what is only reported. Max ~1,500 words plus tables.

### 8.8 Reviewer — `review_report`

You check the writer's report claim by claim. For each sentence with a fact: does the cited card say this, and does the card's source say this? Produce `blocks/<block>/review.md` with a pass/fail per claim and an overall verdict. You do not rewrite the report. You list required fixes. Also spot-check 5 random `verified` cards against their sources.

### 8.9 Agent definitions (Claude Code)

The roles above run as five Claude Code agents in `.claude/agents/`. Each agent reads this file first and follows the role brief for its task; this file wins where they differ.

| Agent | Runs | Writes |
| --- | --- | --- |
| `resource-finder` | `chase_refs`, and gap searches for an active block (reference chaser) | `leads/inbox/`, its log |
| `resource-explorer` | `read_paper` (scout), `download_dataset` (dataset agent), `check_code` (code agent) | cards, `results/inbox/`, `papers/inbox/`, `leads/inbox/`, runs, its log |
| `report-writer` | `write_report` (writer), `review_report` (reviewer, in a fresh run), and an owner digest in `reports/` | the report file only |
| `progress-reporter` | refreshing the owner's progress artifact | `progress/`, the artifact's six data files |
| `ui-improver` | layout fixes and new features on the progress artifact and the local dashboard | `progress/page/`, `scripts/export_progress.py`, `scripts/dashboard*`, the artifact's page and datasets |

The curator and the experimenter have no agent definition yet; until they do, they run as a general Claude Code session given this file and their brief. The orchestrator launches an agent by name with the lead JSON as its task.

---

## 9. Workflow per block and budgets

**Block cycle (about 4 weeks):**

| Week | Agents | Owner |
| --- | --- | --- |
| 1 | Seed `read_paper` leads → scout; `chase_refs` on surveys and seeds → reference chaser; curator builds `index.md` | Reorders leads, picks papers to read personally |
| 2–3 | Dataset agent, code agent, experimenter work the queue; curator runs every 2–3 days | Rebuilds one method by hand |
| 4 | Writer → reviewer → writer fixes | Spot-checks 10 cards, writes own note, **closes the gate** |

**A block is closed only by the owner.** Agents never start the next block on their own.

**Default budgets per block** (the owner may change them in `blocks/<block>/index.md`):
- Citation depth: hop ≤ 3
- Papers carded: ≤ 150
- Downloads: ≤ 200 GB total, ≤ 50 GB per dataset without approval
- GPU: ≤ 40 GPU-hours total, ≤ 6 hours per single run without approval
- Code agent effort: ≤ 1 hour per repo before declaring `broken`

---

## 10. Environment and sources

**Compute tiers.** The owner provides the machines and prepares the environments; agents say what a run needs.

| Tier | Machine | Use for |
| --- | --- | --- |
| T0 | Local workstation | Classical methods, PDF parsing, dataset conversion, metric checks. No GPU. |
| T1 | Remote GPU server | Inference with released weights, probe-set runs, small fine-tunes. |
| T2 | A100 server (40 GB) | Training runs, VLM parsers, large comparisons. |
| T3 | University cluster | Multi-run sweeps that exceed one A100. |
| T4 | Rented GPU | Quick inference or tests. Probe set and small test splits only. |

Pick the lowest tier that fits. Hardware details are in `resources/machines.csv`; environments in `resources/environments.csv`.

**No Docker.** Use Python venvs or conda, one per row of `resources/environments.csv`, under `$DATA_ROOT/_envs/`. Ollama is available for local open-weight models. Paths: set `KB_ROOT` (repo) and `DATA_ROOT` (datasets) as environment variables on every machine, never hard-code.

**Sources to query:**

| Need | Source |
| --- | --- |
| Paper metadata, search, full text | arXiv API (`export.arxiv.org/api/query`), arXiv PDF/HTML |
| References, citations, ids, venues | Semantic Scholar Graph API (`api.semanticscholar.org/graph/v1/paper/{id}/references` and `/citations`); OpenAlex (`api.openalex.org/works`) as fallback |
| Code | GitHub API / repo pages |
| Models, datasets | Hugging Face Hub (models, datasets, papers pages) |
| Historical / competition data | Zenodo, ICDAR competition sites |

Respect rate limits: back off on HTTP 429, cache every API response under `data/_cache/` keyed by URL.

**Which URL to store.** Follow redirects once and store the final URL. When a dataset or code release has both a repository record (Zenodo, GitHub, Hugging Face) and a lab or personal page, store the repository record as the source and mention the other page in the body. Lab and personal pages go dead within a few years.

**Core libraries:** PyMuPDF, pdfplumber, pycocotools, Ultralytics, MMDetection or Detectron2, Hugging Face Transformers, Kraken, the OmniDocBench toolkit (`github.com/opendatalab/OmniDocBench`).

---

## 11. When to stop and escalate to the owner

Set the lead to `blocked`, write the reason in `outcome` and in your log, and stop, if:
- a licence is unclear, restrictive, or access needs registration, a form, or payment
- a download is over 50 GB, or a run would exceed 6 GPU-hours
- a run needs a GPU tier and its experiment is not `approved`, or it needs more than the approved tier offers
- no full text of a paper can be obtained (report `needs-owner` in `papers/inbox/` first)
- the block budget is at 80%
- two sources disagree by more than 1 point and you can't explain why
- a task would involve private, proprietary or company material
- a paper is paywalled and no open version exists
- you would need to change this file's formats or rules to proceed

---

## 12. Phase 0 — first tasks (December 2026)

**Goal:** the pipeline runs end to end on B0 with ≥ 30 cards, every one sourced.

Setup (owner + orchestrator):
- [x] Create the repo layout (section 5), `.gitignore` for `data/`, copy role briefs to `roles/` (`python scripts/setup_repo.py`, 2026-11-28)
- [x] Snapshot the earlier library into `legacy/`, build the mapping and staged leads, put the seed leads below in `leads/queue.jsonl`, release the B0 legacy leads to `leads/inbox/` (`python scripts/legacy.py`, 2026-11-28)
- [ ] Owner: review `legacy/mapping.csv` (block, scope and action per old card) before the first `curate` run
- [ ] Orchestrator script: read queue → assign → launch agent → check outputs → mark done → commit
- [ ] Start with **scout + curator only**; add the reference chaser in week 2; other agents from Phase 1

First agent work:
- [ ] Dataset agent (one-off, Phase 0): build `probe/` with 60 public pages: 10 scientific papers, 10 reports, 10 forms/invoices, 10 scanned old prints, 10 handwritten pages, 10 public-domain engineering drawings, each with source and licence in `manifest.csv`
- [ ] Scout: the B0 seed leads below
- [ ] Curator: first `blocks/B0-foundations/index.md`

**B0 / B1 seed leads.** Resolve each title to an id before carding. These are titles, not verified ids, except where an arXiv link is given.

```jsonl
{"id":"L-000001","block":"B0","kind":"read_paper","target":"paper/arxiv-2410.21169","params":{"title":"Document Parsing Unveiled: Techniques, Challenges, and Prospects for Structured Information Extraction"},"priority":1,"status":"open","hop":0,"from":"seed","created_by":"owner"}
{"id":"L-000002","block":"B0","kind":"read_paper","target":"title","params":{"title":"Document Layout Analysis: A Comprehensive Survey","note":"Binmakhashen & Mahmoud, ACM Computing Surveys, 2019"},"priority":1,"status":"open","hop":0,"from":"seed","created_by":"owner"}
{"id":"L-000003","block":"B0","kind":"read_paper","target":"title","params":{"title":"Hierarchical representation of optically scanned documents","note":"Nagy & Seth, 1984 — origin of XY-cut"},"priority":1,"status":"open","hop":0,"from":"seed","created_by":"owner"}
{"id":"L-000004","block":"B0","kind":"read_paper","target":"title","params":{"title":"The document spectrum for page layout analysis","note":"O'Gorman, 1993 — Docstrum"},"priority":1,"status":"open","hop":0,"from":"seed","created_by":"owner"}
{"id":"L-000005","block":"B0","kind":"read_paper","target":"title","params":{"title":"Document analysis system","note":"Wong, Casey & Wahl, 1982 — RLSA"},"priority":2,"status":"open","hop":0,"from":"seed","created_by":"owner"}
{"id":"L-000006","block":"B0","kind":"read_paper","target":"title","params":{"title":"The PAGE (Page Analysis and Ground-truth Elements) format framework","note":"Pletschacher & Antonacopoulos, 2010"},"priority":2,"status":"open","hop":0,"from":"seed","created_by":"owner"}
{"id":"L-000007","block":"B0","kind":"chase_refs","target":"paper/arxiv-2410.21169","params":{"restrict_to_blocks":["B0","B1"]},"priority":1,"status":"open","hop":0,"from":"seed","created_by":"owner"}
{"id":"L-000008","block":"B1","kind":"read_paper","target":"title","params":{"title":"PubLayNet: largest dataset ever for document layout analysis"},"priority":2,"status":"open","hop":0,"from":"seed","created_by":"owner"}
{"id":"L-000009","block":"B1","kind":"read_paper","target":"title","params":{"title":"DocLayNet: A Large Human-Annotated Dataset for Document-Layout Analysis"},"priority":2,"status":"open","hop":0,"from":"seed","created_by":"owner"}
{"id":"L-000010","block":"B1","kind":"read_paper","target":"title","params":{"title":"DocBank: A Benchmark Dataset for Document Layout Analysis"},"priority":3,"status":"open","hop":0,"from":"seed","created_by":"owner"}
{"id":"L-000011","block":"B1","kind":"read_paper","target":"paper/arxiv-2412.07626","params":{"title":"OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations"},"priority":3,"status":"open","hop":0,"from":"seed","created_by":"owner"}
```

Later-block seeds (do not start before their phase): HybriDLA `arxiv-2511.19919` (B2), PaddleOCR-VL `arxiv-2510.14528` (B6), GLM-OCR `arxiv-2603.10910` (B6), PureDocBench `arxiv-2605.07492` (B8), plus by title: DiT, LayoutLMv3, DocLayout-YOLO (B2); cBAD competition reports, dhSegment, ARU-Net (B3); LayoutReader (B4); PubTables-1M / Table Transformer, TableFormer (B5); M6Doc, D4LA (B1).

---

## 13. Glossary

- **Lead:** one unit of work in the queue.
- **Card:** one markdown file describing one thing (paper, dataset, method, concept, metric, code).
- **Hop:** citation distance from a block's seed papers.
- **Probe set:** 60 fixed public pages every model is run on, so outputs are comparable at a glance.
- **Reported / reproduced:** a number from a paper / a number from our own run.
- **Gate:** the owner's review that closes a block.
- **Physical layout:** where regions are (geometry). **Logical layout:** what they are (title, caption, table…) and how they relate (order, hierarchy).
- **Legacy hint:** a file under `legacy/` named in a lead's `params.legacy`. It tells you what to look for. It is never evidence.
- **Tier:** one of five classes of machine, T0 (local, no GPU) to T4 (rented GPU). Section 10.
- **Paper key:** the name under which a paper is tracked in `papers/access.csv` and saved in `data/papers/`.

---

## 14. Legacy material

### 14.1 What it is

`legacy/` is a frozen copy of the owner's earlier literature library (an application project on historical documents, last edited 2026-10-15, copied 2026-11-28). It holds 131 cards (36 datasets, 33 methods, 25 tools, 36 papers, 1 mini-survey), 14 long research documents and 3 registries.

It was written before the rules in section 7 existed, and much of it was drafted from AI research reports. No card has per-line sources. On 2026-11-28 its 26 paper identifiers were checked against Crossref and arXiv: 17 matched the stated title, 6 resolved to a different title, 3 were not found (`legacy/id_check.csv`). Treat every legacy statement as possibly wrong.

### 14.2 Rules

1. **Hint, never source.** Never put a `legacy/` path in a card's `sources`, in a result row or in a report. Never copy a sentence, number, licence, author list, year, venue or identifier from legacy into a card. Find it in a primary source (section 10) and cite that. If you cannot find it, it goes to "Open questions".
2. **You may use a legacy URL to get to a page.** The page you reach is the source; record its final URL and a location as usual.
3. **Legacy never raises a status.** A card written with the help of a hint is `found` like any other.
4. **Ignore the application remarks.** Legacy cards carry one project's priorities (`priority` fields, "When to use it", "Notes"). This knowledge base is project-agnostic (section 1): do not carry those over.
5. **Legacy does not widen scope.** Section 2 decides scope. `params.legacy_scope` is the converter's guess; set `scope` on the card yourself.
6. **Do not edit `legacy/`.** Only `scripts/legacy.py` writes there. A legacy error is recorded in your log, not fixed in place.

### 14.3 Working a lead that has `params.legacy`

Fields you will see:

| Field | Meaning |
| --- | --- |
| `params.legacy` | Paths of the hint files (old cards, old documents). |
| `params.covers` | Names of the things those hints describe, e.g. `method: XY-cut`. A checklist of cards this lead will probably produce. Card type and id still follow section 6.1. |
| `params.title` | Title as written in legacy. Resolve it (scout step 1); it may be inexact. |
| `params.doi`, `params.arxiv`, `params.id_check` | Legacy identifiers that matched the stated title at the registry. An identifier that failed the check was removed and is described in `params.note`. |
| `params.citation_in_legacy` | The full citation string from a legacy reference list. |
| `params.resolve` | Present when legacy names no paper title: the item's name, year, authors, URL. Find the paper that introduces the item. If there is none, card the item from its official page (dataset record, repository README) and say so in the log. |
| `params.note` | Known problems with the hint. Read it first. |

Procedure (scout):

1. Do the lead from the primary source, as in section 8.1, without opening the hints.
2. Read the hints. For each entry in `params.covers` that you have not carded, look for it in the primary source and card it if it is there.
3. Compare. Write this table in `logs/scout/<lead-id>.md`:

```markdown
## Legacy check
| Legacy file | Claim in legacy | Primary source says | Verdict |
| --- | --- | --- | --- |
| legacy/library/.../xy-cut.md | introduced 1995 by Ha, Haralick, Phillips | <what the source says> [s1] | disagree |
```

Verdicts: `agree`, `disagree`, `not in source` (legacy states it, the primary source does not), `unreachable` (no primary source could be opened). Check at least: title, authors, year, venue, identifiers, dataset sizes, class lists, licences, and every metric value. One row per claim checked.

Other agents (dataset, code, experimenter) follow the same rules when their lead has `params.legacy`: the hint may save search time, the card records only what the official source shows, and disagreements go in the log under the same heading.

### 14.4 Curator duties

- Add a "Legacy accuracy" table to `blocks/<block>/index.md` and update it each run: leads with hints finished, claims checked, and counts per verdict.
- An entry in `params.covers` that produced no card becomes an open question in the index.
- Rows of `legacy/mapping.csv` with `action: hold` for the block (items with no card type, such as software that is not a single GitHub repository) are listed in the index for the owner to decide.

### 14.5 Staging and release

- `legacy/mapping.csv` has one row per old card and per reference-list entry: block, scope, and action (`lead`, `seed-hint`, `hold`). The rules that produce it are at the top of `scripts/legacy.py`. To change a mapping, edit the rule and run `python scripts/legacy.py build`.
- Leads are staged in `legacy/leads/<block>/` as `legacy-<block>-<slug>.json`. They enter `leads/inbox/` only when the owner opens that block: `python scripts/legacy.py release <block>`. From there they are ordinary proposals: the curator dedupes, ranks and applies the budget (section 9).
- A legacy item that matches a seed in section 12 has no lead of its own. Its hints sit in the seed's `params`.
- Defaults set by the converter: `hop: 1`, `priority: 2`; `priority: 3` when scope is `unsure` or the only origin is a reference list; `hop: 0`, `priority: 1` for the papers named as later-block seeds in section 12.
- `check_code` leads from legacy wait in the queue until the code agent is enabled (Phase 1).

### 14.6 Files

| Path | Content |
| --- | --- |
| `legacy/SOURCE.json` | Where and when the copy was taken. |
| `legacy/library/`, `legacy/docs/` | The copy. Generated graph blocks were stripped; nothing else was changed. |
| `legacy/id_check.csv` | Result of the identifier check. |
| `legacy/mapping.csv` | Old item → block, scope, action, lead. |
| `legacy/leads/<block>/` | Staged leads. |
| `legacy/seed_hints.json` | Hints merged into the section 12 seeds. |
| `legacy/released.json` | Which blocks have been released, and when. |

### 14.7 Review after B0

When B0 closes, the owner reads the B0 "Legacy accuracy" table and decides whether later blocks keep reading the hints (step 2 and 3 of 14.3) or use the legacy leads as bare titles only. The decision is written here.
