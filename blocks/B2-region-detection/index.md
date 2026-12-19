# B2 Region detection — index

**Status:** not opened by the owner (Phase 1, Jan-Mar 2027). The four seed papers are carded and B2 experiments E-B2-01..04 are done. · **Maintained by:** curator · **Last curate:** L-000457, 2026-12-19

## Scope

- Covers: CNN and DETR-family detectors, YOLO variants, document backbones (DiT, LayoutLMv3), DocLayout-YOLO, HybriDLA
- Datasets to start from: DocLayNet, M6Doc, D4LA
- Metrics: COCO mAP@[.5:.95]
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

There are 29 cards with `B2` in `blocks`. Cards shared with other blocks are counted here too. `scripts/check_cards.py --block B2`: 29 pass, 0 fail.

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 8 | 4 | 4 | 0 | 0 |
| dataset | 7 | 2 | 5 | 0 | 0 |
| method | 10 | 1 | 9 | 0 | 0 |
| concept | 0 | 0 | 0 | 0 | 0 |
| metric | 4 | 2 | 2 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |

- **paper:**
  - `paper/arxiv-2503.17213` (PP-DocLayout, verified)
  - `paper/arxiv-2610.28171` (DocLayout-YOLO 2026, verified)
  - `paper/arxiv-2509.11720` (Docling layout models, verified L-000411)
  - `paper/arxiv-2511.19919` (HybriDLA, verified L-000457)
  - `paper/arxiv-2407.17140` (RT-DETRv2)
  - `paper/arxiv-2010.04159` (Deformable DETR)
  - `paper/arxiv-2305.08719` (M6Doc; shared with B1)
  - `paper/arxiv-2410.21169` (survey; B0 seed)
- **dataset:**
  - `dataset/d4la` (verified L-000457)
  - `dataset/canonical-doclaynet` (verified L-000457)
  - `dataset/m6doc` (verified)
  - `dataset/publaynet` (verified)
  - `dataset/docbank` (verified)
  - `dataset/meshlayout-1m`
  - `dataset/pp-doclayout-dataset`
- **method:**
  - `method/doclayout-yolo` (verified)
  - `method/pp-doclayout` (verified)
  - `method/docling-heron` (verified L-000411)
  - `method/rtdetrv2` (verified L-000411)
  - `method/aryn-deformable-detr` (verified L-000411)
  - `method/hybridla` (verified L-000457)
  - `method/yolo-doclaynet` (verified L-000457; carded by L-000191)
  - `method/pp-doclayoutv2` (verified; shared with B6 and B4)
  - `method/pp-doclayoutv3` (verified; shared with B6 and B4)
  - `method/transdlanet`
- **metric:**
  - `metric/coco-map` (verified)
  - `metric/coco-ap50` (verified L-000411)
  - `metric/coco-ap75` (B1-led, checked by L-000456, still found)
  - `metric/coco-ar` (B1-led, checked by L-000456, still found)
- **Missing cards** that B2 result rows or links already use:
  - Datasets:
    - `dataset/doclaynet` (more than 170 rows): open lead L-000009 (B1).
    - `dataset/hjdataset` and `dataset/indicdlp`: no lead.
    - `dataset/doclaynet-v2` (proprietary, 2 rows): no lead.
  - Methods:
    - `method/istr`: accepted in L-000411 (L-000169-3).
    - `method/rt-detr`, `method/d-fine`, `method/pp-picodet`, `method/yolov12`, `method/dlaformer` and `method/rodla`: leads accepted in L-000212.
    - The M6Doc paper baselines (r-1822..r-1894: Faster R-CNN, Cascade R-CNN, HTC, SOLOv2, QueryInst and others) have no method cards; they are B1 rows and only TransDLANet is carded.
  - Code: there are no code cards yet. Open `check_code` leads: L-000375 (`code/opendatalab-doclayout-yolo`), L-000376 (`code/docling-project-docling`), L-000399 (`code/paddlepaddle-paddlex`), L-000438 (`code/lyuwenyu-rt-detr`); `code/freeocr-ai-yolo-doclaynet` accepted in L-000457.

## Coverage (datasets × methods)

Rows in `results/results.csv` on 2026-12-19, up to r-1974. Reproduced counts include the degraded-input, label-noise and short-training runs of E-B2-04, E-B8-01 and E-B8-03.

| Dataset | Method | Reported | Reproduced | Main source / run |
| --- | --- | ---: | ---: | --- |
| doclaynet | doclayout-yolo | 1 | 85 | r-0035 (2026 version, 82.3); r-0191 released 2024 DocLayNet checkpoint 76.28 test; r-1817..r-1821 DocStructBench checkpoint zero-shot (30.60 all 11 classes, 37.40 on 9 mapped classes); E-B2-04 / E-B8 runs |
| doclaynet | rtdetrv2 | 0 | 36 | E-B2-04 (76.29 test, r-0491..r-0494), E-B8 degraded runs |
| doclaynet | docling-heron | 8 | 3 | r-0043.. (0.699 test, direct-th0); r-0189 68.9 |
| doclaynet | hybridla | 5 | 0 | r-0019..r-0023 (split unstated) |
| doclaynet | aryn-deformable-detr | 1 | 3 | r-1816 model card 57.1 (split unstated); r-0195 74.43 test |
| doclaynet | yolo-doclaynet | 16 | 3 | r-1959..r-1974 README (YOLO26 n/s/m/l/x overall and YOLO26-L per class; L 0.82 is r-1962); r-0199 77.31 test |
| doclaynet | mineru2-5 | 3 | 0 | r-0016..r-0018 (PageIoU, val) |
| doclaynet | surya | 2 | 0 | r-1744, r-1745 (B3 rows) |
| doclaynet | machine-judge-claude | 0 | 2 | B1 audit run |
| doclaynet | paddleocr-vl-1-5 | 0 | 3 | r-1929..r-1931 zero-shot test (B1/B6 rows) |
| doclaynet / publaynet / docbank | transdlanet and M6Doc-paper baselines (Faster R-CNN, Mask R-CNN, VSR, YOLOv5) | 15 | 0 | r-1856..r-1894, cross-dataset rows of arXiv 2305.08719 |
| doclaynet-v2 (proprietary) | docling-heron | 2 | 0 | r-0050, r-0051 |
| canonical-doclaynet | docling-heron | 2 | 0 | r-0048, r-0049 |
| m6doc | hybridla | 5 | 0 | r-0024..r-0028 |
| m6doc | doclayout-yolo | 1 | 4 | r-0030 (2026, 75.5); E-B2-03 zero-shot r-0600, r-0608 |
| m6doc | rtdetrv2 / docling-heron / aryn-deformable-detr / yolo-doclaynet | 0 | 2 each | E-B2-03 zero-shot (r-0600..r-0611) |
| m6doc | machine-judge-claude | 0 | 2 | B1 audit run |
| m6doc | transdlanet | 26 | 0 | arXiv 2305.08719; TransDLANet Table 3 mAP 64.5 is r-1854 |
| m6doc | 16 other M6Doc-paper baselines (ISTR, QueryInst, Cascade R-CNN, SOLOv2 ...) | 32 | 0 | r-1822..r-1893 (merged by B1 curate L-000412) |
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
- **Reported vs reproduced beyond 1.0 point:**
  - Aryn Deformable DETR on DocLayNet, 57.1 reported (r-1816) and 74.43 reproduced (r-0195). See open question 10.
  - YOLO26-L (yolo-doclaynet) on DocLayNet test, 0.82 reported (r-1962) and 77.31 reproduced (r-0199), 4.69 points. Different scorer and box conversion. See open question 14.

## Leads

- Open in the queue for B2: 30 leads (25 `read_paper`, 4 `check_code`, 1 `chase_refs`). Max hop 2.
- Done for B2: L-000014..L-000017 (seeds), L-000164 (`method/rtdetrv2`), L-000181 (`method/aryn-deformable-detr`), L-000191 (`method/yolo-doclaynet`), curates L-000212 and L-000411. Dead: L-000400, L-000401, L-000440.
- L-000457 ranked 1 B2 proposal (`leads/curated/L-000457.jsonl`; `apply --dry-run`: accept 1, dead 0):
  - Accept p3: L-000191-1, `check_code` `code/freeocr-ai-yolo-doclaynet` (AGPL-3.0). Repo facts and scripts can be filled at T0 from the E-B2-02/E-B2-03 runs. Running `eval.py` against the README 0.82 needs a GPU, so it needs an approved experiment (open question 1).
- L-000411 ranked 3 B2 proposals: 2 accept and 1 dead. L-000212 ranked 30: 28 accept and 2 dead.
- Legacy leads staged in `legacy/leads/B2/`: 12 (6 `read_paper`, 6 `check_code`). They are not released yet (`legacy/released.json`). To release them when the block opens: `python scripts/legacy.py release B2`.
- Legacy documents that bear on this block as a whole (hints only, HANDOVER rule 7.11): `legacy/docs/01_original_prompt/literature_study.md`.

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 |

- None of the finished B2 leads had `params.legacy`: the seeds L-000014..L-000017 and the card-backlog leads L-000164, L-000181 and L-000191. Their logs say so, so there is no Legacy check table to tally.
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
    - Reported vs reported: none. Groups with the same method, dataset, split, metric and conditions never differ by more than 1 point. Checked over all of `results/results.csv` up to r-1974 on 2026-12-19 (L-000457).
    - **Reported vs reproduced, flagged:** Aryn Deformable DETR on DocLayNet. The model card gives 57.1 box mAP (r-1816); our test run gives 74.43 (r-0195), 17.3 points higher.
    - The card names no split, scorer, IoU range or input size, so the gap cannot be explained from the sources. Possible causes (not checked): a different scorer, a different split, or an earlier checkpoint. The repo history (`method/aryn-deformable-detr` s15) shows weights added 2024-03-19 and README edits up to 2025-08-08.
11. **Block not opened.** B2 is scheduled for Phase 1, but its seeds are done and more than 30 B2 leads are open. If B2 work should wait, filter B2 out of `orchestrate.py run`.
12. **`dataset/docbank` check: resolved.** The card now passes `check_cards.py` and is `verified` (B1 curate).
13. **ISTR scope.** L-000169-3 was accepted as scope `unsure`. ISTR is general instance segmentation, carded here only as the base of TransDLANet and as an M6Doc baseline.
14. **YOLO26-L README vs our run (flagged, L-000457).** README 0.82 mAP50-95 on DocLayNet test (r-1962) vs our 77.31 (r-0199), 4.69 points.
    - The README number comes from `eval.py`, which is Ultralytics `model.val` on the author's YOLO labels (every box divided by a fixed 1025). Ours is pycocotools on the official COCO test file, with per-image `model.predict`.
    - The README "All" row counts 66,454 test boxes; the official COCO test file has 66,531.
    - The difference in scorer and labels is a likely cause but is not tested. The accepted `check_code` lead (L-000191-1) can test it, but running `eval.py` needs a GPU experiment approved by the owner.
15. **HybriDLA baseline wording.** On p. 5 the paper says DLAFormer was "retrained in the same setting". Appendix B (p. 11) says its code was not released and only its published number is compared. The `paper/arxiv-2511.19919` card follows the appendix.

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | max hop 2 (open leads); seeds hop 0 |
| Papers carded | ≤ 150 | 8 paper cards with B2 (4 seeds, survey 2410.21169, 2407.17140, 2010.04159, 2305.08719); 25 open `read_paper` leads including ISTR; about 22 % of the limit when all are done |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | No B2-only download. B2 runs use DocLayNet 30.01 GB, M6Doc 13.4 GB and D4LA 1.39 GB, about 44.8 GB measured, all counted under B1 in `resources/storage.csv` |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | about 171 GPU-h (E-B2-04: 68.4 + 102.8), **over budget**, with owner approval to continue; the E-B2-04 runs each exceeded 6 h, also with owner approval |
