# B8 Robustness and explainability — index

**Status:** not opened (Phase 4, Oct-Nov 2027), but three B8 experiments ran early with owner approval · **Maintained by:** curator · **Last curate:** L-000213, 2026-12-19

## Scope

- Covers: Degradation, domain shift, label noise, attribution maps for layout models
- Datasets to start from: PureDocBench, perturbed copies of B1 sets
- Metrics: Score drop under shift
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

No card lists `B8` in its `blocks` field (checked 2026-12-19).

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 0 | 0 | 0 | 0 | 0 |
| dataset | 0 | 0 | 0 | 0 | 0 |
| method | 0 | 0 | 0 | 0 | 0 |
| concept | 0 | 0 | 0 | 0 | 0 |
| metric | 0 | 0 | 0 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |

Cards from other blocks used by the B8 result rows:
- `method/doclayout-yolo` (B2)
- `dataset/doclaynet` (no card yet; open lead L-000009)
- `metric/coco-map` and `metric/coco-ap50`
- `method/rtdetrv2` has 31 B8 rows but **no card** (see B2 index, open question 3).

## Coverage (datasets × methods)

Rows in `results/results.csv` on 2026-12-19. All B8 rows are `reproduced`, and there are **0 reported B8 rows**: no B8 paper is carded yet. Every row is on our own perturbed or noise-trained copies of DocLayNet. Degradation levels are ours (`experiments/E-B8-01/degrade.py`), not a published benchmark.

| Dataset (condition) | Method (checkpoint) | Reported | Reproduced | Rows / run |
| --- | --- | ---: | ---: | --- |
| doclaynet test, 500 pages, 5 degradations × 3 levels + clean (E-B8-01 small) | doclayout-yolo (released) | 0 | 16 | r-0495..r-0510 · runs/20261216-experimenter-doclayout-yolo-released-doclaynet-degraded |
| same | doclayout-yolo (ours, E-B2-04) | 0 | 16 | r-0511..r-0526 · runs/20261216-experimenter-doclayout-yolo-ours-doclaynet-degraded |
| same | rtdetrv2 R50 (ours, E-B2-04) | 0 | 16 | r-0527..r-0542 · runs/20261216-experimenter-rtdetrv2-r50-ours-doclaynet-degraded |
| doclaynet test, 500 pages, 4 combined degradations × 3 levels (E-B8-01 follow-up) | doclayout-yolo (released) | 0 | 15 | r-1336..r-1350 · runs/20261219-experimenter-doclayout-yolo-released-doclaynet-degraded-ext |
| same | doclayout-yolo (ours) | 0 | 15 | r-1351..r-1365 · runs/20261219-experimenter-doclayout-yolo-ours-doclaynet-degraded-ext |
| same | rtdetrv2 R50 (ours) | 0 | 15 | r-1366..r-1380 · runs/20261219-experimenter-rtdetrv2-r50-ours-doclaynet-degraded-ext |
| doclaynet test, trained on 9% train subset with 0/10/20/40% box noise (E-B8-03) | doclayout-yolo (ours, 15 epochs) | 0 | 8 (4 mAP + 4 AP50) | r-0756..r-0763 · runs/20261217-experimenter-doclayout-yolo-noise-p{00,10,20,40}-doclaynet9pct |
| probe set, attribution maps (E-B8-02) | doclayout-yolo (released), rtdetrv2 (ours) | 0 | 0 | No ground truth, so no result rows · runs/20261217-experimenter-attribution-maps-probe |

Total: 101 reproduced rows, 0 reported.
- Disagreement check (HANDOVER 8.3 step 2): there are no reported B8 rows, so no pair can disagree. The E-B8-01 rows use a 500-page subset, and their conditions say they are not comparable with full-test rows.

## Leads

- Seed leads (HANDOVER section 12): PureDocBench `arxiv-2605.07492` arrived as inbox proposal `find-2025-13`.
- Ranked in L-000213 (`leads/curated/L-000213.jsonl`): 7 accepted, 0 dead.
  - p1: PureDocBench.
  - p2: Real5-OmniDocBench (2603.04205), SFDLA (2503.18742), SegClarity (DOI 10.3390/jimaging11120424), LED Benchmark (2507.23295).
  - p3: Stability of Four Document Segmentation Algorithms (DOI 10.1109/das.2016.25), DocPTBench (2511.18434).
- Related lead in another block: RoDLA (arXiv 2403.14442) is accepted under B2 (L-000014-3, from L-000212). The L-000212 curator log marks it as also relevant to B8. Its content is not carded or checked yet.
- Legacy leads staged in `legacy/leads/B8/`: 2 `read_paper` (SDADDS-Guelma; the fire-damaged manuscripts paper), both scope `unsure`. Not released (`legacy/released.json`). Release with `python scripts/legacy.py release B8` when the block opens.

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 |

- No B8 lead is in `leads/done.jsonl`, so there is no Legacy check table to tally.
- `legacy/mapping.csv` has 3 B8 rows, all `action: lead` (scope `unsure`), and **0 `hold` rows**. Nothing is waiting for an owner decision.

## Open questions

1. **Experiments ahead of literature.** B8 has 101 reproduced rows but no carded paper, method, dataset or metric card. No published "score drop under shift" figure exists in the base yet to compare against. The PureDocBench lead (p1) should come first when B8 opens.
2. **`method/rtdetrv2` has no card**, although 31 B8 rows (and 40 B2 rows) use it. The slug clash `rtdetrv2` vs `rt-detrv2` is open in the B2 index.
3. **`dataset/doclaynet` has no card**, although every B8 row is on DocLayNet (lead L-000009 is open).
4. **Degradation protocol is ours.** The E-B8-01 levels (`experiments/E-B8-01/degrade.py`) are not tied to a published benchmark. Once PureDocBench, Real5-OmniDocBench or RoDLA are carded, decide whether to rerun on a published perturbation set (if one is released).
5. **No metric card for "score drop under shift"**, the block's named metric. The E-B8-01 rows state the drop in `conditions` ("drop from clean N points").
6. **E-B8-02 has no ground-truth score.** The probe set has no annotations, so the attribution results (EigenCAM lift and pointing, decoder attention) are in the experiment notes only, not in `results.csv`. A rerun on annotated DocLayNet pages would give rows.
7. **E-B8-01 full grid is still open** (`resources/experiments.csv`, T3, over the 40 GPU-h block budget on one GPU).
8. **SDADDS-Guelma** has a `measured` row in `resources/storage.csv` (12.83 GB, Zenodo record 10896124). It is scope `unsure` and there is no card yet. Its legacy lead is staged, not released.

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | hop 2 (deepest accepted proposal, L-000094-5) |
| Papers carded | ≤ 150 | 0 |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 0 GB new. The runs reuse the B2 DocLayNet copy; E-B8-03 re-streamed its 9% subset from Drive |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | about 8.6 GPU-h (about 21 %); details below |

GPU-hours by experiment:
- E-B8-01 small: about 1.5 GPU-h, the sum of the per-level seconds in the three `log.txt` files (1972 + 2252 + 1078 s).
- E-B8-01 follow-up: 0.41 GPU-h (run notes).
- E-B8-02: about 0.08 GPU-h (5 min, run notes).
- E-B8-03: about 6.2 GPU-h of training plus about 0.4 GPU-h of prediction (`runs/20261217-experimenter-label-noise-summary`).
- No run exceeded 6 GPU-h.
