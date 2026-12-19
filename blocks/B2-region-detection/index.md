# B2 Region detection — index

**Status:** not opened by the owner (Phase 1, Jan-Mar 2027). The four seed papers are carded and B2 experiments E-B2-01..04 are done. · **Maintained by:** curator · **Last curate:** L-000212, 2026-12-19

## Scope

- Covers: CNN and DETR-family detectors, YOLO variants, document backbones (DiT, LayoutLMv3), DocLayout-YOLO, HybriDLA
- Datasets to start from: DocLayNet, M6Doc, D4LA
- Metrics: COCO mAP@[.5:.95]
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

There are 18 cards with `B2` in `blocks`. Cards shared with other blocks are counted here too.

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 5 | 3 | 2 | 0 | 0 |
| dataset | 6 | 6 | 0 | 0 | 0 |
| method | 5 | 3 | 2 | 0 | 0 |
| concept | 0 | 0 | 0 | 0 | 0 |
| metric | 2 | 1 | 1 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |

- **paper:**
  - `paper/arxiv-2503.17213` (PP-DocLayout, verified)
  - `paper/arxiv-2610.28171` (DocLayout-YOLO 2026, verified)
  - `paper/arxiv-2511.19919` (HybriDLA)
  - `paper/arxiv-2509.11720` (Docling layout models)
  - `paper/arxiv-2410.21169` (survey; B0 seed)
- **dataset:**
  - `dataset/d4la`
  - `dataset/publaynet`
  - `dataset/docbank`
  - `dataset/canonical-doclaynet`
  - `dataset/meshlayout-1m`
  - `dataset/pp-doclayout-dataset`
- **method:**
  - `method/doclayout-yolo` (verified)
  - `method/pp-doclayout` (verified)
  - `method/docling-heron`
  - `method/hybridla`
  - `method/pp-doclayoutv2` (shared with B6 and B4)
- **metric:**
  - `metric/coco-map` (verified)
  - `metric/coco-ap50`
- **Missing cards** that B2 result rows or links already use:
  - Datasets:
    - `dataset/doclaynet`: open lead L-000009.
    - `dataset/m6doc`: open lead L-000169.
    - `dataset/hjdataset` and `dataset/indicdlp`: no lead.
  - Methods:
    - `method/rtdetrv2`: L-000164.
    - `method/aryn-deformable-detr`: L-000181.
    - `method/yolo-doclaynet`: L-000191.
    - `method/rt-detr`, `method/d-fine`, `method/pp-picodet`, `method/yolov12`, `method/dlaformer` and `method/rodla`: leads accepted in L-000212.
  - Code: there are no code cards yet. `code/opendatalab-doclayout-yolo`, `code/docling-project-docling` and `code/paddlepaddle-paddlex` were accepted in L-000212.

## Coverage (datasets × methods)

Rows in `results/results.csv` on 2026-12-19. Reproduced counts include the degraded-input, label-noise and short-training runs of E-B2-04, E-B8-01 and E-B8-03.

| Dataset | Method | Reported | Reproduced | Main source / run |
| --- | --- | ---: | ---: | --- |
| doclaynet | doclayout-yolo | 1 | 80 | r-0035 (2026 version, 82.3); r-0191 released 2024 checkpoint 76.28 test; E-B2-04 / E-B8 runs |
| doclaynet | rtdetrv2 | 0 | 36 | E-B2-04 (76.29 test, r-0491..r-0494), E-B8 degraded runs |
| doclaynet | docling-heron | 8 | 3 | r-0043.. (0.699 test, direct-th0); r-0189 68.9 |
| doclaynet | hybridla | 5 | 0 | r-0019..r-0023 (split unstated) |
| doclaynet | aryn-deformable-detr | 0 | 3 | r-0195 74.43 test |
| doclaynet | yolo-doclaynet | 0 | 3 | r-0199 77.31 test |
| doclaynet | mineru2-5 | 3 | 0 | r-0016..r-0018 (PageIoU, val) |
| doclaynet | machine-judge-claude | 0 | 2 | B1 audit run |
| m6doc | hybridla | 5 | 0 | r-0024..r-0028 |
| m6doc | doclayout-yolo | 1 | 4 | r-0030 (2026, 75.5); E-B2-03 zero-shot r-0600, r-0608 |
| m6doc | rtdetrv2 / docling-heron / aryn-deformable-detr / yolo-doclaynet | 0 | 2 each | E-B2-03 zero-shot (r-0600..r-0611) |
| m6doc | machine-judge-claude | 0 | 2 | B1 audit run |
| d4la | doclayout-yolo | 1 | 4 | r-0029 (2026, 72.4); E-B2-03 zero-shot |
| d4la | rtdetrv2 / docling-heron / aryn-deformable-detr / yolo-doclaynet | 0 | 2 each | E-B2-03 zero-shot (r-0612..r-0623) |
| d4la | mineru2-5 | 3 | 0 | r-0013..r-0015 (PageIoU) |
| d4la | machine-judge-claude | 0 | 2 | B1 audit run |
| publaynet | doclayout-yolo | 1 | 0 | r-0034 (2026, 97.5) |
| publaynet / docbank | machine-judge-claude | 0 | 2 / 3 | B1 audit run |
| canonical-doclaynet | docling-heron | 2 | 0 | r-0048, r-0049 |
| pp-doclayout-dataset | pp-doclayout | 6 | 0 | r-0037..r-0042 (mAP@0.5, private set) |
| hjdataset / prima-lad / indicdlp | doclayout-yolo | 1 / 2 / 1 | 0 | r-0031..r-0033, r-0036 |

- **Same-protocol comparison (E-B2-03):** the DocLayNet ranking does not carry over to M6Doc or D4LA.
  - Heron is last on DocLayNet (68.9) but first zero-shot on M6Doc (32.0) and D4LA (35.4).
  - See `resources/experiments.csv` E-B2-03 and `runs/20261217-experimenter-detectors-same-protocol`.
- **Reported vs reproduced within 1.0 point:** Docling heron on DocLayNet test, 0.699 reported (r-0043) and 68.9 reproduced (r-0189).

## Leads

- Open in the queue for B2: L-000164 (`method/rtdetrv2`), L-000181 (`method/aryn-deformable-detr`), L-000191 (`method/yolo-doclaynet`).
- L-000212 ranked 30 B2 proposals: 28 accept (3 p1, 13 p2, 12 p3) and 2 dead (duplicates). See `leads/curated/L-000212.jsonl`.
- Legacy leads staged in `legacy/leads/B2/`: 12 (6 `read_paper`, 6 `check_code`). They are not released yet (`legacy/released.json`). To release them when the block opens: `python scripts/legacy.py release B2`.
- Legacy documents that bear on this block as a whole (hints only, HANDOVER rule 7.11): `legacy/docs/01_original_prompt/literature_study.md`.

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 |

- None of the four finished B2 seed leads (L-000014..L-000017) had `params.legacy`, so there is no Legacy check table to tally.
- `legacy/mapping.csv` has 14 B2 rows, all `action: lead`, and **0 `hold` rows**. Nothing is waiting for an owner decision.

## Open questions

1. **GPU budget overrun.** B2 GPU use is about 171 GPU-h, against a 40 GPU-h limit (over 400 %). It comes from the notes of E-B2-04 in `resources/experiments.csv`: DocLayout-YOLO 68.4 h and RT-DETRv2 102.8 h. The E-B2-01..03 inference runs add a few hours more, not summed. The owner chose to keep E-B2-04 running past the cap (2026-12-13 note). Rule 7.7 applies: no new B2 GPU run without an owner decision. The accepted `check_code` leads have probe runs already, except PaddleX (L-000016-1), which should run CPU-only or wait.
2. **Missing dataset cards.** DocLayNet (144 rows) and M6Doc (20 rows) have none; L-000009 and L-000169 are open. HJDataset and IndicDLP have rows (r-0031, r-0036) but neither a card nor a lead.
3. **RT-DETRv2 slug.** Result rows use `method/rtdetrv2` (40 rows). `method/docling-heron` and `paper/arxiv-2509.11720` link `method/rt-detrv2`. Whoever works L-000164 should write `method/rtdetrv2`; the curator then re-points the two links.
4. **DocLayout-YOLO versions.**
   - Rows r-0029..r-0036 are the 2026 version (arXiv 2610.28171).
   - Our reproduced rows r-0191 and r-0193 use the 2024 checkpoint (DocSynth-300K pre-training), which has no reported counterpart yet.
   - Decide whether the 2024 version needs its own slug (6.1) when L-000015-1 is carded.
5. **Split names in DocLayout-YOLO 2026 rows.** The paper names no evaluation split, only the "# Testing" column of Table S2, p. 17. The rows record `test`.
6. **README vs paper (DocLayout-YOLO 2026).** The README gives the M model 23.7 M params, 189.8 G FLOPs and 2.8 ms; Table 2 gives 19.7 M, 377.1 G and 3.1 ms. The README gives the L model 72.4 on D4LA; Table 2 gives 72.0. Unresolved (`paper/arxiv-2610.28171`).
7. **PP-DocLayout.** Its only numbers are mAP@0.5 on a private 500-image set. There is no DocLayNet or PubLayNet result to compare. Paper and model pages disagree on the base of PP-DocLayout-M (PicoDet-M vs PicoDet-L).
8. **HybriDLA rows have split `unstated`** (r-0019..r-0028).
9. **PubLayNet download.** That the IBM download links are dead is the owner's statement of 2026-12-17. No citable notice was found (`dataset/publaynet`).
10. **Disagreements over 1 point:** none. No two `reported` rows on the same method, dataset, split, metric and conditions differ by more than 1 point (checked over all B2 datasets, 2026-12-19). No result rows were merged in this run.
11. **Block not opened.** B2 is scheduled for Phase 1, but its seeds are done and 28 more B2 leads were accepted in L-000212. If B2 work should wait, filter B2 out of `orchestrate.py run`.

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | max hop 2 (accepted proposals); seeds hop 0 |
| Papers carded | ≤ 150 | 5 paper cards with B2 (4 seeds + survey arXiv 2410.21169); 28 more leads accepted |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | No B2-only download. B2 runs use DocLayNet 30.01 GB, M6Doc 13.4 GB and D4LA 1.39 GB, about 44.8 GB measured, all counted under B1 in `resources/storage.csv` |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | about 171 GPU-h (E-B2-04: 68.4 + 102.8), **over budget** with owner approval to continue; E-B2-04 runs exceeded 6 h each with owner approval |
