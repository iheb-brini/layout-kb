# B2 Region detection — index

**Status:** not opened by the owner (Phase 1, Jan-Mar 2027). The four seed papers are carded and B2 experiments E-B2-01..04 are done. · **Maintained by:** curator · **Last curate:** L-000411, 2026-12-19

## Scope

- Covers: CNN and DETR-family detectors, YOLO variants, document backbones (DiT, LayoutLMv3), DocLayout-YOLO, HybriDLA
- Datasets to start from: DocLayNet, M6Doc, D4LA
- Metrics: COCO mAP@[.5:.95]
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

There are 26 cards with `B2` in `blocks`. Cards shared with other blocks are counted here too. `scripts/check_cards.py --block B2`: 25 pass, 1 fail (`dataset/docbank`, see open question 12).

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 8 | 5 | 3 | 0 | 0 |
| dataset | 7 | 7 | 0 | 0 | 0 |
| method | 9 | 4 | 5 | 0 | 0 |
| concept | 0 | 0 | 0 | 0 | 0 |
| metric | 2 | 0 | 2 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |

- **paper:**
  - `paper/arxiv-2503.17213` (PP-DocLayout, verified)
  - `paper/arxiv-2610.28171` (DocLayout-YOLO 2026, verified)
  - `paper/arxiv-2509.11720` (Docling layout models, verified L-000411)
  - `paper/arxiv-2511.19919` (HybriDLA)
  - `paper/arxiv-2407.17140` (RT-DETRv2)
  - `paper/arxiv-2010.04159` (Deformable DETR)
  - `paper/arxiv-2305.08719` (M6Doc; shared with B1)
  - `paper/arxiv-2410.21169` (survey; B0 seed)
- **dataset:**
  - `dataset/d4la`
  - `dataset/m6doc`
  - `dataset/publaynet`
  - `dataset/docbank`
  - `dataset/canonical-doclaynet`
  - `dataset/meshlayout-1m`
  - `dataset/pp-doclayout-dataset`
- **method:**
  - `method/doclayout-yolo` (verified)
  - `method/pp-doclayout` (verified)
  - `method/docling-heron` (verified L-000411)
  - `method/rtdetrv2` (verified L-000411)
  - `method/aryn-deformable-detr` (verified L-000411)
  - `method/hybridla`
  - `method/transdlanet`
  - `method/pp-doclayoutv2` (shared with B6 and B4)
  - `method/pp-doclayoutv3` (shared with B6 and B4)
- **metric:**
  - `metric/coco-map` (verified)
  - `metric/coco-ap50` (verified L-000411)
- **Missing cards** that B2 result rows or links already use:
  - Datasets:
    - `dataset/doclaynet` (152 rows): open lead L-000009 (B1).
    - `dataset/hjdataset` and `dataset/indicdlp`: no lead.
    - `dataset/doclaynet-v2` (proprietary, 2 rows): no lead.
  - Methods:
    - `method/yolo-doclaynet`: L-000191.
    - `method/istr`: accepted in L-000411 (L-000169-3).
    - `method/rt-detr`, `method/d-fine`, `method/pp-picodet`, `method/yolov12`, `method/dlaformer` and `method/rodla`: leads accepted in L-000212.
  - Code: there are no code cards yet. Open `check_code` leads: L-000375 (`code/opendatalab-doclayout-yolo`), L-000376 (`code/docling-project-docling`), L-000399 (`code/paddlepaddle-paddlex`); `code/lyuwenyu-rt-detr` accepted in L-000411.

## Coverage (datasets × methods)

Rows in `results/results.csv` on 2026-12-19, up to r-1821. Reproduced counts include the degraded-input, label-noise and short-training runs of E-B2-04, E-B8-01 and E-B8-03.

| Dataset | Method | Reported | Reproduced | Main source / run |
| --- | --- | ---: | ---: | --- |
| doclaynet | doclayout-yolo | 1 | 85 | r-0035 (2026 version, 82.3); r-0191 released 2024 DocLayNet checkpoint 76.28 test; r-1817..r-1821 DocStructBench checkpoint zero-shot (30.60 all 11 classes, 37.40 on 9 mapped classes); E-B2-04 / E-B8 runs |
| doclaynet | rtdetrv2 | 0 | 36 | E-B2-04 (76.29 test, r-0491..r-0494), E-B8 degraded runs |
| doclaynet | docling-heron | 8 | 3 | r-0043.. (0.699 test, direct-th0); r-0189 68.9 |
| doclaynet | hybridla | 5 | 0 | r-0019..r-0023 (split unstated) |
| doclaynet | aryn-deformable-detr | 1 | 3 | r-1816 model card 57.1 (split unstated); r-0195 74.43 test |
| doclaynet | yolo-doclaynet | 0 | 3 | r-0199 77.31 test |
| doclaynet | mineru2-5 | 3 | 0 | r-0016..r-0018 (PageIoU, val) |
| doclaynet | surya | 2 | 0 | r-1744, r-1745 (B3 rows) |
| doclaynet | machine-judge-claude | 0 | 2 | B1 audit run |
| doclaynet-v2 (proprietary) | docling-heron | 2 | 0 | r-0050, r-0051 |
| canonical-doclaynet | docling-heron | 2 | 0 | r-0048, r-0049 |
| m6doc | hybridla | 5 | 0 | r-0024..r-0028 |
| m6doc | doclayout-yolo | 1 | 4 | r-0030 (2026, 75.5); E-B2-03 zero-shot r-0600, r-0608 |
| m6doc | rtdetrv2 / docling-heron / aryn-deformable-detr / yolo-doclaynet | 0 | 2 each | E-B2-03 zero-shot (r-0600..r-0611) |
| m6doc | machine-judge-claude | 0 | 2 | B1 audit run |
| m6doc | TransDLANet, ISTR and other M6Doc Table 3 baselines | 73 waiting | 0 | `results/inbox/L-000169.csv` (B1 lead, merged by B1 curate L-000412) |
| d4la | doclayout-yolo | 1 | 4 | r-0029 (2026, 72.4); E-B2-03 zero-shot |
| d4la | rtdetrv2 / docling-heron / aryn-deformable-detr / yolo-doclaynet | 0 | 2 each | E-B2-03 zero-shot (r-0612..r-0623) |
| d4la | mineru2-5 | 3 | 0 | r-0013..r-0015 (PageIoU) |
| d4la | machine-judge-claude | 0 | 2 | B1 audit run |
| publaynet | doclayout-yolo | 1 | 0 | r-0034 (2026, 97.5) |
| publaynet | surya-layout | 10 | 0 | r-1746..r-1755 (README coverage metric, B3 rows) |
| publaynet / docbank | machine-judge-claude | 0 | 2 / 3 | B1 audit run |
| pp-doclayout-dataset | pp-doclayout | 6 | 0 | r-0037..r-0042 (mAP@0.5, private set) |
| hjdataset / prima-lad / indicdlp | doclayout-yolo | 1 / 2 / 1 | 0 | r-0031..r-0033, r-0036 |

- **Same-protocol comparison (E-B2-03):** the DocLayNet ranking does not carry over to M6Doc or D4LA.
  - Heron is last on DocLayNet (68.9) but first zero-shot on M6Doc (32.0) and D4LA (35.4).
  - See `resources/experiments.csv` E-B2-03 and `runs/20261217-experimenter-detectors-same-protocol`.
- **Reported vs reproduced within 1.0 point:** Docling heron on DocLayNet test, 0.699 reported (r-0043) and 68.9 reproduced (r-0189).
- **Reported vs reproduced beyond 1.0 point:** Aryn Deformable DETR on DocLayNet, 57.1 reported (r-1816) and 74.43 reproduced (r-0195). See open question 10.

## Leads

- Open in the queue for B2: 29 leads (25 `read_paper`, 3 `check_code`, 1 `chase_refs`), from L-000191 and L-000372..L-000399. Max hop 2.
- Done for B2: L-000014..L-000017 (seeds), L-000164 (`method/rtdetrv2`), L-000181 (`method/aryn-deformable-detr`); L-000400 and L-000401 dead.
- L-000411 ranked 3 B2 proposals: 2 accept, 1 dead. See `leads/curated/L-000411.jsonl`.
  - Accept p2: L-000164-1, `check_code` `code/lyuwenyu-rt-detr`. Existing E-B2-02/E-B2-04 runs at commit df2a96c8 can fill most of the card.
  - Accept p3: L-000169-3, `read_paper` ISTR (arXiv 2105.00637). Scope is unsure.
  - Dead: L-000181-1, `check_code` `code/fundamentalvision-deformable-detr`, over the GPU budget.
- L-000212 ranked 30 B2 proposals: 28 accept and 2 dead (`leads/curated/L-000212.jsonl`).
- Legacy leads staged in `legacy/leads/B2/`: 12 (6 `read_paper`, 6 `check_code`). They are not released yet (`legacy/released.json`). To release them when the block opens: `python scripts/legacy.py release B2`.
- Legacy documents that bear on this block as a whole (hints only, HANDOVER rule 7.11): `legacy/docs/01_original_prompt/literature_study.md`.

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 |

- None of the finished B2 leads had `params.legacy`: the seeds L-000014..L-000017 and the card-backlog leads L-000164 and L-000181. Their logs say so, so there is no Legacy check table to tally.
- `legacy/mapping.csv` has 14 B2 rows, all `action: lead`, and **0 `hold` rows**. Nothing is waiting for an owner decision.

## Open questions

1. **GPU budget overrun.** B2 GPU use is about 171 GPU-h, against a 40 GPU-h limit (over 400 %).
   - The figure comes from the notes of E-B2-04 in `resources/experiments.csv`: DocLayout-YOLO 68.4 h and RT-DETRv2 102.8 h. The E-B2-01..03 inference runs add a few hours more, which are not summed.
   - The DocStructBench zero-shot DocLayNet run (r-1817..r-1821) used 0.058 GPU-h. It ran as an E-B6-01 add-on and is charged there.
   - The owner chose to keep E-B2-04 running past the cap (2026-12-13 note). Rule 7.7 applies: no new B2 GPU run without an owner decision.
   - For this reason L-000181-1 (Deformable-DETR reference repo: custom CUDA build plus a new GPU probe run) was marked dead. Reopen it if you want the reference implementation checked.
2. **Missing dataset cards.**
   - DocLayNet has 152 rows and no card; L-000009 is open.
   - HJDataset and IndicDLP have rows (r-0031, r-0036) but neither a card nor a lead.
3. **RT-DETRv2 slug: resolved (L-000411).** `method/docling-heron` and `paper/arxiv-2509.11720` now link `method/rtdetrv2`, the slug used by the card and the 40 rows.
4. **DocLayout-YOLO versions and checkpoints.**
   - Rows r-0029..r-0036 are the 2026 version (arXiv 2610.28171).
   - Our reproduced rows r-0191 and r-0193 use the 2024 DocLayNet checkpoint, which has no reported counterpart.
   - r-1817..r-1821 use the 2024 DocStructBench checkpoint zero-shot, with our own class map.
   - All three share `method/doclayout-yolo`; only `conditions` tells them apart. Decide whether the 2024 version needs its own slug (6.1).
5. **Split names in DocLayout-YOLO 2026 rows.** The paper names no evaluation split, only the "# Testing" column of Table S2, p. 17. The rows record `test`.
6. **README vs paper (DocLayout-YOLO 2026).**
   - Model M: the README gives 23.7 M params, 189.8 G FLOPs and 2.8 ms; Table 2 gives 19.7 M, 377.1 G and 3.1 ms.
   - Model L on D4LA: the README gives 72.4; Table 2 gives 72.0.
   - Unresolved (`paper/arxiv-2610.28171`).
7. **PP-DocLayout.** Its only numbers are mAP@0.5 on a private 500-image set; there is no DocLayNet or PubLayNet result to compare. Paper and model pages disagree on the base of PP-DocLayout-M (PicoDet-M vs PicoDet-L).
8. **HybriDLA rows have split `unstated`** (r-0019..r-0028).
9. **PubLayNet download.** That the IBM download links are dead is the owner's statement of 2026-12-17. No citable notice was found (`dataset/publaynet`).
10. **Disagreements over 1 point.**
    - Reported vs reported: none. Groups with the same method, dataset, split and metric differ only by conditions: variant, backbone, score threshold, or precision/recall/F1. Checked over all B2 datasets up to r-1821 on 2026-12-19.
    - **Reported vs reproduced, flagged:** Aryn Deformable DETR on DocLayNet. The model card gives 57.1 box mAP (r-1816); our test run gives 74.43 (r-0195), 17.3 points higher.
    - The card names no split, scorer, IoU range or input size, so the gap cannot be explained from the sources. Possible causes (not checked): a different scorer, a different split, or an earlier checkpoint. The repo history (`method/aryn-deformable-detr` s15) shows weights added 2024-03-19 and README edits up to 2025-08-08.
11. **Block not opened.** B2 is scheduled for Phase 1, but its seeds are done and more than 30 B2 leads are open. If B2 work should wait, filter B2 out of `orchestrate.py run`.
12. **`dataset/docbank` fails `check_cards.py`.**
    - Lines 26, 27, 28 and 38 have no trailing source tag. They hold "local check" measurements placed outside the "Local copy" section.
    - The failure comes from the dataset-agent edit in commit f2b8147 (E-B1-01). The card is B1-led, so L-000411 did not change it. The B1 curate (L-000412) or the dataset agent should move those lines into "Local copy".
13. **ISTR scope.** L-000169-3 was accepted as scope `unsure`. ISTR is general instance segmentation, carded here only as the base of TransDLANet and as an M6Doc baseline.

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | max hop 2 (open leads); seeds hop 0 |
| Papers carded | ≤ 150 | 8 paper cards with B2 (4 seeds, survey 2410.21169, 2407.17140, 2010.04159, 2305.08719); 26 open `read_paper` leads including ISTR; about 23 % of the limit when all are done |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | No B2-only download. B2 runs use DocLayNet 30.01 GB, M6Doc 13.4 GB and D4LA 1.39 GB, about 44.8 GB measured, all counted under B1 in `resources/storage.csv` |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | about 171 GPU-h (E-B2-04: 68.4 + 102.8), **over budget**, with owner approval to continue; the E-B2-04 runs each exceeded 6 h, also with owner approval |
