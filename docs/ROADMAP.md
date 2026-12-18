# Layout-KB — Roadmap

**Owner:** Iheb · **Written:** 2026-11-28 · **Rules and formats:** `HANDOVER.md` (this file never overrides it)

This file says what has to happen in each phase, what must be true before a phase starts, and what closes it. Dates inside a phase are proposals; the phase boundaries come from HANDOVER section 3.

---

## 1. Where things stand (2026-11-28)

| Item | State |
| --- | --- |
| Repository layout, `.gitignore`, role briefs | Done (`scripts/setup_repo.py`) |
| Seed leads in `leads/queue.jsonl` | Done: 11 leads, 7 of them carry legacy hints |
| Earlier library copied to `legacy/` | Done: 131 cards, 14 documents, 3 registries |
| Legacy mapping and staged leads | Done: 126 leads staged, 30 (B0) released to `leads/inbox/` |
| Handover rules for legacy | Done: rule 7.11 and section 14 |
| Paper access sheet | Done: `papers/access.csv`, 120 papers; the 33 for B0 are pre-checked (5 have an open copy listed) |
| Resource plan | Done: 26 proposed experiments, 5 tiers, 9 environments, storage table (`docs/RESOURCES.md`) |
| Owner dashboard | Done: React app in `app/`, served by `python scripts/dashboard.py --serve` |
| Progress artifact | Done: "Layout-KB Progress" on claude.ai, refreshed by the `progress-reporter` agent |
| Agent definitions | Done: `resource-finder`, `resource-explorer`, `report-writer`, `progress-reporter` in `.claude/agents/` |
| Machines described, environments prepared, experiments approved | **Not done** (owner) |
| Owner review of `legacy/mapping.csv` | **Not done** |
| Orchestrator script | **Not built** |
| Way to launch an agent on a lead | **Not decided** (see section 9) |
| Card checker (format and source tags) | **Not built** |
| Probe set (60 public pages) | Done 2026-12-16: `probe/`, 10 pages in each of 6 categories, licences in `probe/manifest.csv` |
| Cards, result rows, runs | None yet |

## 2. What the earlier library gives each block

Counts come from `python scripts/legacy.py stats`. A lead is a paper to read or a repository to check; the old card is attached as a hint and is never a source (HANDOVER section 14).

| Block | Staged leads (`read_paper` / `check_code`) | From old cards | From old reference lists | Old cards attached to seeds | No legacy lead or hint for |
| --- | --- | ---: | ---: | ---: | --- |
| B0 Foundations | 27 / 3 | 12 | 31 | 4 | ALTO, vector-text vs scanned PDFs, the Binmakhashen & Mahmoud survey |
| B1 Datasets and evaluation | 0 / 0 | 0 | 0 | 3 | M6Doc, D4LA, OmniDocBench, every metric definition |
| B2 Region detection | 6 / 6 | 14 | 0 | 0 | DETR-family detectors, DocLayout-YOLO, HybriDLA |
| B3 Text lines and baselines | 47 / 5 | 55 | 19 | 0 | Little: this is the strongest part of the old library |
| B4 Reading order | 3 / 0 | 3 | 0 | 0 | ReadingBank, OmniDocBench, graph and relation models |
| B5 Tables | 9 / 0 | 5 | 5 | 0 | PubTabNet, FinTabNet, TableFormer, TEDS, GriTS |
| B6 Layout inside VLM parsers | 0 / 0 | 0 | 0 | 0 | Everything |
| B7 Domain layouts | 16 / 2 | 19 | 0 | 0 | Engineering drawings |
| B8 Robustness and explainability | 2 / 0 | 3 | 0 | 0 | Almost everything |

Held, with no lead: 7 old cards that are out of scope (binarization tools, recognition-only datasets), 5 software items that are not a single GitHub repository, 1 mini-survey, and 7 binarization references.

Known quality of the old material: of its 26 paper identifiers, 9 failed a registry check on 2026-11-28 (`legacy/id_check.csv`). No old card has per-line sources, and 30 of 36 dataset cards give the licence only as "open".

---

## 3. Opening and closing a block

The same steps apply to every block. Only the owner opens and closes.

**Open**

1. Set `Status: active` in `blocks/<block>/index.md`.
2. Release the legacy leads: `python scripts/legacy.py release <block>`.
3. Add the block's seed leads to the queue: the arXiv ids and titles listed under "Later-block seeds" in HANDOVER section 12. A title that is already a staged legacy lead is not added twice.
4. Run `curate` for the block. Reorder the ranked queue by hand if needed.
5. Check the budget table in the index and change limits there if this block needs different ones.

**Run** (HANDOVER section 9): week 1 scout and reference chaser; weeks 2–3 dataset agent, code agent, experimenter, with a `curate` run every 2–3 days; week 4 writer, reviewer, fixes.

**Close**

1. Review verdict is "pass" or every required fix is done.
2. Owner spot-checks 10 cards against their sources and rebuilds one method by hand.
3. Owner reads the "Legacy accuracy" table in the index.
4. Owner writes a short note in the index and sets `Status: closed`.

---

## 4. Phase 0 — pipeline and B0 (December 2026)

> **Status on 2026-12-19 (plan approved by the owner).** Experiments ran ahead of this roadmap: 30 of 33 are done across B0–B8 (789 rows in `results/results.csv`), while the knowledge base did not move (66 cards, none verified, none in B0; 101 slugs used in results have no card). The next phase therefore catches the knowledge base up:
> - **A. Close Phase 0 (19–31 Dec):** card checker (`scripts/check_cards.py`) and orchestrator (`scripts/orchestrate.py`) written; curator agent added; curate B0's 30 proposals; run B0 seed and queued leads to ≥30 cards passing the checker; link E-B0-01…04 results; owner spot-checks 10 cards, makes decisions 3 and 4, closes B0.
> - **B. January 2027:** cards for the 101 missing slugs (by number of result rows: datasets, then methods, then metrics); `read_paper` leads for reproduced results that lack a reported row; curator verification passes; B1 and B2 reports (their experiments are done).
> - **C. DGX, small runs only:** E-B4-03 LayoutReader re-run; PaddleOCR-VL on a TextBite subset (cap 6 GPU-h); E-B7-02 waits for a drawing dataset (search lead); E-B8-01 full grid deferred.

**Goal (HANDOVER section 12):** the pipeline runs end to end on B0 with at least 30 cards, every one sourced.

**Agents enabled:** scout and curator; reference chaser from week 2.

B0 has 6 seed papers and 27 legacy papers queued or proposed, so 30 cards are reachable without citation chasing.

### Week 1 (1–6 Dec): build

- [ ] Review `legacy/mapping.csv`. Fix wrong blocks or scopes in the rules at the top of `scripts/legacy.py`, run `build`, and re-release B0 with `release B0 --force` if B0 rows changed.
- [ ] Decide how an agent is launched on a lead (section 9, decision 1).
- [ ] Write the orchestrator: read queue → pick the highest-priority open lead with an enabled agent → mark `assigned` → launch with `HANDOVER.md` + role brief + lead JSON → check expected outputs → mark `done` → one commit `<lead-id> <kind> <target>`. It must also assign `L-` ids to inbox proposals (HANDOVER section 6.5).
- [ ] Write a card checker: frontmatter fields present, id matches path, every body line ends with a source tag that exists in `sources`, no `legacy/` path in `sources`. The orchestrator runs it as part of "check outputs".
- [ ] Set `KB_ROOT` and `DATA_ROOT` on every machine that will run agents.
- [ ] Fill in `resources/machines.csv` (GPU, VRAM, RAM, free disk per tier).
- [ ] Prepare the `classical` environment on the local workstation and mark it `ready` in `resources/environments.csv`.
- [ ] Approve or drop the three Phase 0 experiments in `resources/experiments.csv` (E-B0-01, E-B0-02, E-B0-04).
- [ ] Fetch the B0 papers that have no open copy listed (dashboard, "Your tasks"), save them under `data/papers/`, run `python scripts/papers.py sync`.

### Week 2 (7–13 Dec): first leads

- [ ] Run one lead by hand through the scout brief before automating: L-000004 (Docstrum). Its old card carries a DOI that resolves to another paper, so it exercises the Legacy check.
- [ ] Read the resulting cards yourself. Fix the brief or the checker, not the cards.
- [ ] Run the remaining B0 seed leads (L-000001 to L-000006).
- [ ] First `curate` run: merges the 30 B0 legacy proposals, writes the ranked queue, updates `blocks/B0-foundations/index.md`.
- [ ] Enable the reference chaser; run L-000007.

### Week 3 (14–20 Dec): volume

- [ ] Scout works the B0 queue. `curate` every 2–3 days.
- [ ] Owner starts rebuilding one B0 method by hand.
- [ ] Settle from primary sources who introduced XY-cut: the old card says Ha, Haralick and Phillips (1995), seed L-000003 says Nagy and Seth (1984).

### Week 4 (21–31 Dec): gate

- [ ] At least 30 cards, all passing the card checker.
- [ ] Owner spot-checks 10 cards.
- [ ] Owner reads the B0 "Legacy accuracy" table and writes the decision required by HANDOVER section 14.7.
- [ ] Decide whether B0 gets a report now (section 9, decision 3).
- [ ] Owner closes B0.

**Carried into Phase 1 if not finished:** the probe set (60 public pages with source and licence in `probe/manifest.csv`). The code agent cannot run without it.

---

## 5. Phase 1 — B1 and B2 (January–March 2027)

**Entry checks:** B0 closed; orchestrator and card checker in use; probe set built; dataset agent, code agent, experimenter, writer and reviewer enabled; T1 and T2 described in `resources/machines.csv`; the three `detect-*` environments ready; storage for B1 approved (about 180 GB, two datasets likely over the 50 GB limit).

Before opening each block from here on: run `python scripts/papers.py init` and `python scripts/papers.py precheck --block <block>`, and approve that block's experiments.

Proposed windows: B1 in January, B2 in February, March for overruns and the first `compare` run.

### B1 Datasets and evaluation

- Seeds: L-000008 to L-000011 (PubLayNet, DocLayNet, DocBank, OmniDocBench), plus M6Doc and D4LA by title.
- Legacy: the old PubLayNet, DocLayNet and DocBank cards ride on the seeds as hints. Nothing else.
- [ ] One dataset card per dataset with the exact licence name and URL. The old cards say "open"; that is not a licence.
- [ ] One metric card per metric (COCO mAP, mAP@0.5, per-class AP), each pointing to the function in the reference implementation.
- [ ] Downloads within 200 GB in total; anything over 50 GB is escalated before download.
- [ ] Each local copy converted to COCO and re-loaded with pycocotools; leakage and empty-box checks recorded under "Known issues".
- [ ] First rows in `results/results.csv`, all `reported`.

### B2 Region detection

- Seeds: HybriDLA (`arxiv-2511.19919`); DiT, LayoutLMv3, DocLayout-YOLO by title.
- Legacy: 6 papers (DiT and LayoutLMv3 at priority 1; Mask R-CNN, Mask2Former, SegFormer and U-Net marked `unsure` because they are general vision models) and 6 repositories (Detectron2, LayoutParser, Ultralytics, Surya; docTR and SAM marked `unsure`).
- [ ] Curator decides the `unsure` items early so the scout does not card general vision papers by default.
- [ ] Code agent runs each official repository on the probe set.
- [ ] Experimenter reproduces at least one reported DocLayNet result from released weights.
- [ ] First `compare` run: same data, metric code, hardware and input size for every method.

**Exit:** both blocks closed; `results.csv` holds reported and reproduced rows in separate rows; at least one method card at `reproduced`.

---

## 6. Phase 2 — B3, B4, B5 (April–June 2027)

**Entry checks:** Phase 1 closed; the section 14.7 decision on legacy hints is still the one you want.

### B3 Text lines and baselines

- Seeds: cBAD competition reports, dhSegment, ARU-Net (all three already staged as legacy leads at priority 1).
- Legacy: 47 papers and 5 repositories. This block starts with a third of its 150-paper budget already proposed, so keep citation chasing narrow.
- [ ] Expect identifier trouble: the old DOIs for both cBAD reports, DIVA-HisDB, ARU-Net and the Likforman-Sulem survey failed the registry check. Scouts resolve by title.
- [ ] Old log claim to test, not to copy: object-level metrics predict recognition quality better than pixel IoU. It becomes a finding only if a carded source shows it.
- [ ] Metric cards for baseline P/R/F and pixel IoU with their reference implementations.

### B4 Reading order

- Seeds: LayoutReader (staged as a legacy lead at priority 1).
- Legacy: 3 leads, plus `legacy/docs/03_reading_order/reading_order_notes.md` as a block-level hint for the curator.
- [ ] ReadingBank and OmniDocBench order annotations carded.
- [ ] Metric cards for edit distance, BLEU and Kendall's tau as used for reading order.

### B5 Tables

- Seeds: PubTables-1M / Table Transformer (staged), TableFormer.
- Legacy: 9 leads, mostly older surveys and T-Recs.
- [ ] PubTabNet, FinTabNet, TEDS and GriTS carded from scratch.

**Exit:** three blocks closed.

---

## 7. Phase 3 — B6 and B7 (July–September 2027)

### B6 Layout inside VLM parsers

- Seeds: PaddleOCR-VL (`arxiv-2510.14528`), GLM-OCR (`arxiv-2603.10910`); MinerU and dots.ocr to resolve.
- Legacy: nothing. This block is built entirely by the pipeline.
- [ ] Decide early how "the layout stage" of an end-to-end parser is isolated for measurement; write it in the block index before any run.

### B7 Domain layouts

- Legacy: 16 papers or dataset records and 2 repositories, all historical or handwritten.
- [ ] Engineering drawings need their own seeds; the old library has none.
- [ ] Expect `blocked` leads: several historical datasets are registration-only or non-commercial, and HANDOVER rule 7.5 requires owner approval before download.
- [ ] Decide the three held platforms (eScriptorium, OCR-D, Transkribus): see section 9, decision 2.

**Exit:** both blocks closed.

---

## 8. Phase 4 — B8 and synthesis (October–November 2027)

### B8 Robustness and explainability

- Seeds: PureDocBench (`arxiv-2605.07492`).
- Legacy: 2 leads, both `unsure`.
- [ ] Perturbed copies of the B1 datasets built by the experimenter, each with a recorded recipe.

### Synthesis

- [ ] One cross-block report written from the nine block reports and `results.csv` only.
- [ ] Reviewer traces every claim to a card.
- [ ] Before any public release: remove `legacy/` (it contains notes from a private application project), and add a licence for the repository content.

---

## 9. Decisions waiting on the owner

1. **How agents are launched.** *Decided 2026-12-19 (owner approved the next-phase plan):* `scripts/orchestrate.py run` starts the Claude Code agent for the lead's kind headless (`claude -p --agent <name>`) on the local workstation, one lead at a time, with the lead JSON as its task, then runs `scripts/check_cards.py` on the cards it touched and makes one commit per lead. Models: `resource-finder` and `progress-reporter` on Sonnet; `resource-explorer`, `curator` and `report-writer` inherit the default (Opus). The curator now has its own agent (`.claude/agents/curator.md`).
2. **Software that is not one GitHub repository.** Five old items have no card type: PRImA tools, DIVA tools (an organisation), eScriptorium (GitLab), OCR-D (an organisation), Transkribus (a platform). Options: allow `code/<name>` ids for them, or leave them out.
3. **B0 report.** Section 12 enables only scout, curator and reference chaser in Phase 0, so no writer or reviewer runs. Either B0 closes without a report, or the report is written in January.
4. **Legacy hints after B0** (HANDOVER section 14.7).
5. **Tables timing.** B5 is scheduled for April–June 2027. Move it earlier only if a project needs it sooner; the knowledge base itself has no reason to.

## 10. Commands

```bash
(cd app && npm run build)                    # rebuild the dashboard app after changing app/src
python scripts/dashboard.py --serve          # owner overview at http://localhost:8765
python scripts/papers.py sync                # merge agent reports, pick up files you saved in data/papers/
python scripts/papers.py precheck --block B1 # index lookup for a block's papers (about 100 lookups a day without a key)
python scripts/setup_repo.py                 # create missing folders, regenerate roles/
python scripts/legacy.py stats               # counts per block
python scripts/legacy.py build               # rebuild mapping and staged leads after a rule change
python scripts/legacy.py release B1          # copy a block's staged leads into leads/inbox/
python scripts/legacy.py verify-ids          # re-check old DOIs and arXiv ids (uses the network)
```
