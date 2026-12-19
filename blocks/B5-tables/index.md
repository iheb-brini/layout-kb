# B5 Tables — index

**Status:** in progress (cards and runs exist ahead of the Phase 2 schedule) · **Scheduled:** Phase 2 (Apr-Jun 2027) · **Maintained by:** curator · **Last curate:** L-000453, 2026-12-19

## Scope

- Covers: Table detection and structure recognition
- Datasets to start from: PubTables-1M, PubTabNet, FinTabNet
- Metrics: TEDS, GriTS
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 6 | 3 | 3 | 0 | 0 |
| dataset | 4 | 3 | 1 | 0 | 0 |
| method | 4 | 3 | 1 | 0 | 0 |
| concept | 1 | 0 | 1 | 0 | 0 |
| metric | 14 | 8 | 6 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |
| **total** | **29** | **17** | **12** | **0** | **0** |

Cards whose `blocks` include B5 (some are shared with B0, B1, B2, B6, B7):

**Papers**
- `paper/arxiv-2110.00061` PubTables-1M (Smock, Pesala, Abraham; CVPR 2022 per the repository README) — verified (L-000208)
- `paper/arxiv-2203.12555` GriTS (Smock, Pesala, Abraham; ICDAR 2023 per the repository README) — verified (L-000453)
- `paper/doi-10-1145-2361354-2361365` Göbel, Hassan, Oro, Orsi, DocEng 2012, table evaluation methodology (adjacency relations) — verified (L-000453; carded by L-000194)
- `paper/doi-10-1145-3476887-3476890` GloSAT (HIP 2021) — found
- `paper/arxiv-2610.17448` TableVision, verified structure from historical tables — found
- `paper/arxiv-2410.21169` Document Parsing Unveiled (survey, B0 seed) — found

**Datasets**
- `dataset/pubtables-1m` — found (test split local, 15 GB; checked L-000413: two fixes, see its Open questions)
- `dataset/glosat` — verified (by curator L-000416; Local copy not filled; licence stated three ways)
- `dataset/tablevision-reader-benchmark`, `dataset/tablevision-wisconsin-test-bed` — found (no public download located)

**Methods**
- `method/table-transformer` (TATR) — verified (L-000413)
- `method/cascadetabnet` — found (written from the GloSAT paper only; checked L-000208, see Open questions)
- `method/glosat-dbscan-postprocessing` — found (checked L-000208, see Open questions)
- `method/tablevision` — found

**Concepts**
- `concept/table-canonicalization` — verified (L-000208)

**Metrics**
- `metric/teds-s` — verified (L-000208)
- `metric/teds` — verified (L-000413; still rests on the survey only, primary paper is lead L-000280)
- `metric/grits-top` — verified (L-000413)
- `metric/grits-con` — verified (L-000453; carded by L-000193)
- `metric/acc-con` — verified (L-000453; carded by L-000192)
- `metric/adj-con` — verified (L-000453; carded by L-000194)
- `metric/grits-loc` — found (checked L-000413: one inference moved to Open questions)
- `metric/ctdar-weighted-f1` — found (L-000188; competition paper closed access)
- `metric/glosat-row-f1`, `metric/glosat-col-f1` — found (checked L-000208, see Open questions)
- `metric/glosat-table-f1-iou-50` — found (carded by L-000205)
- `metric/numbers-in-correct-cell` — found
- `metric/coco-ap75`, `metric/coco-ar` — found (B1/B2 cards that also list B5; used by the PubTables-1M detection rows)

**Code:** none yet. Proposed: `code/microsoft-table-transformer` (p1), `code/stuartemiddleton-glosat-table-dataset` (p3), `code/xavctn-img2table` (p3), all accepted by L-000208; `code/cndplab-founder-ctdar-measurement-tool` (p3) accepted by L-000413.

**Slugs used by B5 result rows with no card:** `dataset/ctdar-2019` (no lead left, see Open questions 10), `method/faster-rcnn`, `method/amazon-textract`, `method/doctr`, and the TableVision metrics `metric/county-columns-exact`, `metric/exact-total-released-columns`, `metric/accepted-sum-official-agreement`, `metric/exact-state-share`.

## Coverage (datasets × methods)

Rows of `results/results.csv` on a B5 dataset (`pubtables-1m`, `glosat`, `ctdar-2019`, `tablevision-reader-benchmark`, `tablevision-wisconsin-test-bed`) or with a table-structure metric (`teds`, `teds-s`) on any dataset, counted on 2026-12-19 by L-000453 (file up to r-1938; L-000453 merged no rows). The OmniDocBench, Real5-OmniDocBench and XDocParse TEDS rows are end-to-end parser scores (B6) and are listed here because they use a B5 metric.

Rows: 281 (216 reported, 65 reproduced). New since L-000413: r-1904, r-1905, r-1910, r-1913, r-1916, r-1919, r-1922 (PaddleOCR-VL-1.5 report, merged by a B6 curate)

| Dataset | Method | Reported | Reproduced | Metrics |
| --- | --- | ---: | ---: | --- |
| dataset/ctdar-2019 | method/cascadetabnet | 4 | 0 | ctdar-weighted-f1 |
| dataset/ctdar-2019 | method/glosat-dbscan-postprocessing | 12 | 0 | ctdar-weighted-f1, glosat-col-f1, glosat-row-f1 |
| dataset/glosat | method/cascadetabnet | 4 | 0 | ctdar-weighted-f1 |
| dataset/glosat | method/glosat-dbscan-postprocessing | 17 | 0 | ctdar-weighted-f1, glosat-col-f1, glosat-row-f1 |
| dataset/glosat | method/table-transformer | 0 | 36 | coco-ap50, coco-map, ctdar-weighted-f1, glosat-table-f1-iou-50, grits-loc, grits-top |
| dataset/omnidocbench | method/dots-ocr | 2 | 0 | teds |
| dataset/omnidocbench-v1-5 | method/deepseek-ocr | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/deepseek-ocr-2 | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/dolphin | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/dolphin-1-5 | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/dots-ocr | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/firered-ocr | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/gemini-2-5-pro | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/gemini-3-0-pro | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/glm-ocr | 5 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/gpt-4o | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/gpt-5-2 | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/internvl3-5-241b | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/internvl3-76b | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/mineru2-5 | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/mineru2-vlm | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/mistral-ocr | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/monkeyocr-3b | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/monkeyocr-pro-1-2b | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/monkeyocr-pro-3b | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/nanonets-ocr-s | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/ocrflux-3b | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/ocrverse | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/olmocr-7b | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/paddleocr-vl | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/paddleocr-vl-1-5 | 4 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/points-reader | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/qwen2-5-vl-72b | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/qwen3-vl-235b | 2 | 0 | teds, teds-s |
| dataset/omnidocbench-v1-5 | method/qwen3-vl-2b | 2 | 0 | teds, teds-s |
| dataset/pubtables-1m | method/faster-rcnn | 23 | 0 | acc-con, adj-con, coco-ap50, coco-ap75, coco-ar, coco-map, grits-con, grits-loc, grits-top |
| dataset/pubtables-1m | method/table-transformer | 73 | 29 | acc-con, adj-con, coco-ap50, coco-ap75, coco-ar, coco-map, grits-con, grits-loc, grits-top, teds, teds-s |
| dataset/real5-omnidocbench | method/paddleocr-vl-1-5 | 5 | 0 | teds |
| dataset/tablevision-reader-benchmark | method/amazon-textract | 2 | 0 | numbers-in-correct-cell |
| dataset/tablevision-reader-benchmark | method/doctr | 2 | 0 | numbers-in-correct-cell |
| dataset/tablevision-reader-benchmark | method/tablevision | 6 | 0 | county-columns-exact, exact-total-released-columns, numbers-in-correct-cell |
| dataset/tablevision-wisconsin-test-bed | method/tablevision | 2 | 0 | accepted-sum-official-agreement, exact-state-share |
| dataset/xdocparse | method/dots-ocr | 1 | 0 | teds |

Reported and reproduced side by side on the same dataset:
- PubTables-1M, Table Transformer: paper Table 3-4 rows (r-0692 to r-0714), GriTS paper Table 2 per-epoch GriTS_Con rows of the authors' own training run (r-1895 to r-1902, merged L-000413) and README checkpoint rows (r-0715 to r-0726) against our runs with the released v1.0 weights (r-0727 to r-0755; runs `20261217-experimenter-table-transformer-pubtables-detection`, `-structure`; structure rows r-0735 to r-0749 are a seeded subset).
- GloSAT: reported rows are CascadeTabNet and CascadeTabNet + DBSCAN post-processing (GloSAT paper, r-1547 to r-1583); our rows are Table Transformer (runs `20261129-experimenter-tatr-*-glosat`). Different methods, so no reproduction of the paper's numbers yet.

## Leads

- Done since L-000413: L-000192 (`metric/acc-con`), L-000193 (`metric/grits-con`), L-000194 (`metric/adj-con` + paper card `paper/doi-10-1145-2361354-2361365`), L-000205 (`metric/glosat-table-f1-iou-50`). None wrote result rows. L-000446 (arXiv 1911.10683) was marked dead.
- Queue (open, B5): L-000280 to L-000296, L-000444 (Göbel et al. DocEng 2012, accepted by L-000413), L-000445 (`check_code` cTDaR tool). **L-000444 now duplicates the existing verified card `paper/doi-10-1145-2361354-2361365`** (see Open questions 15).
- L-000453 ranked 4 inbox proposals (all from L-000194): 4 accepted, 0 dead (`leads/curated/L-000453.jsonl`; log `logs/curator/L-000453.md`).
- Done since L-000208: L-000175 (`metric/grits-loc` + paper card `paper/arxiv-2203.12555`), L-000176 (`metric/grits-top`), L-000188 (`metric/ctdar-weighted-f1`; competition paper needs-owner).
- Queue (open, B5, from L-000208): L-000280 to L-000296 (17 leads; L-000280 = Zhong et al. ECCV 2020, PubTabNet + TEDS, resolved by the L-000175 scout to arXiv 1911.10683).
- L-000413 ranked 3 inbox proposals: 2 accepted, 1 dead (`leads/curated/L-000413.jsonl`; log `logs/curator/L-000413.md`).
- L-000208 ranked 19 inbox proposals: 17 accepted, 2 dead (`leads/curated/L-000208.jsonl`; log `logs/curator/L-000208.md`).
- Legacy leads staged in `legacy/leads/B5/`: 9 (B5 not released). Two will be duplicates when released: `legacy-B5-glosat` (now `dataset/glosat` + `paper/doi-10-1145-3476887-3476890`) and `legacy-B5-pubtables-1m-...` (now `paper/arxiv-2110.00061` + `dataset/pubtables-1m`).
- Legacy documents that bear on this block as a whole (hints only, HANDOVER rule 7.11): `legacy/docs/01_original_prompt/datasets_and_tools.md`

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 |

- None of the ten finished B5 `read_paper` leads (L-000026, L-000148, L-000157, L-000175, L-000176, L-000188, L-000192, L-000193, L-000194, L-000205) had `params.legacy`. No `params.covers` entries to account for. B5 legacy leads are still unreleased (`legacy/released.json`).
- `legacy/mapping.csv` rows with `action: hold` for B5: **none** (all 10 B5 rows are `action: lead`).

## Open questions

1. **Disagreements > 1 point:** none in the formal sense (same method, dataset, split and conditions). L-000453: no B5 rows merged; the new PaddleOCR-VL-1.5 TEDS / TEDS-S rows r-1904 / r-1905 (92.76 / 95.79, OmniDocBench v1.5, arXiv 2601.21957 Table 2) equal the survey copies r-0906 / r-0907 exactly. L-000413: the 8 rows (r-1895 to r-1902, GriTS paper Table 2) are per-epoch checkpoints of a separate training run on the entire test set; the epoch-20 value (0.9850) is 0.04 points from the PubTables-1M paper's DETR all-tables GriTS_Con (r-0712, 0.9846) and equals the README value (r-0724, 0.9850). Earlier: the DETR-NC rows (r-1502 to r-1531) are a different training set from the DETR rows r-0700 to r-0714.
2. **Paper vs README for the same model (informational, different conditions):** PubTables-1M test, all tables, AccCont 0.8138 in the paper (r-0710, DETR, Table 4) vs 0.8243 in the README for the released TATR-v1.0 checkpoint (r-0726): 1.05 points on a 0-100 scale. The README rows are a re-trained released checkpoint, not the paper's run, so this is not counted as a disagreement; GriTSTop differs by 0.04 points (r-0711 vs r-0723).
3. **GloSAT row/col F1 tolerance:** the paper (p.5) sets d to 20% of "the average width/height of table's cells" without saying which applies to rows; the reference script uses a band-IoU rule (half-width = table height or width /(n+2)/5, IoU > 0.5). Which rule produced Table 2 is not stated (cards `metric/glosat-row-f1`, `metric/glosat-col-f1`).
4. **GloSAT post-processing eps:** the paper says eps = half the average cell width/height; the released scripts call DBSCAN with a fixed eps = 0.02 on table-normalised coordinates (card `method/glosat-dbscan-postprocessing`).
5. **GloSAT citation slip:** the GloSAT paper cites CascadeTabNet as [9] (Sec. 2) and as [7] (Sec. 4; [7] is TableBank). The card follows the reference list (arXiv 2004.12629). The accepted CascadeTabNet lead (L-000157-3) should settle the method card.
6. **GloSAT licence:** BSD (paper), BSD-3-Clause with attribution (LICENSE, Zenodo) or CC BY 4.0 (README badge). Owner decision before any copy goes into `probe/` (card `dataset/glosat`).
7. **TEDS definition:** `metric/teds` and `metric/teds-s` rest on a survey (verified against it); what size(T) counts, the cell-content edit cost and page aggregation must come from the ECCV 2020 PubTabNet paper (open lead L-000280, p1; arXiv 1911.10683).
8. **GloSAT aggregated rows** (GloSAT + cTDaR B1 + B2, Table 2) were not written as result rows: they mix datasets and have no single dataset id (scout L-000157). Owner: decide whether an aggregate dataset slug is wanted.
9. **TableVision data:** no public download or licence located for either TableVision dataset; the download lead (L-000026-1, p3) is expected to block.
10. **cTDaR 2019:** `dataset/ctdar-2019` is used by 16 rows and still has no card. L-000188 carded only the metric (from the competition website); the competition paper (DOI 10.1109/ICDAR.2019.00243) is closed access and reported `needs-owner` in `papers/inbox/L-000188.csv`. L-000157-4 was marked dead as a duplicate of L-000188, so no open lead will card the dataset. Owner: provide the paper, then reopen a `read_paper` lead for it (or a `download_dataset` lead for `dataset/ctdar-2019`).
11. **cTDaR measurement tool licence:** `code/cndplab-founder-ctdar-measurement-tool` (accepted p3, L-000188-1) has no LICENSE file and GitHub reports none; the code agent must escalate under rule 7.5 before cloning.
12. **GriTS_Loc pitfall (L-000413):** whether GriTS_Loc needs GT and predicted boxes in one coordinate frame and how much it depends on box tightness is not stated by the paper or code; moved from the card's Known pitfalls to its Open questions.
13. **PubTables-1M words archive:** the 947,642-member count of `Structure_Table_Words.tar.gz` was a local check with no cited run or log; moved to the card's Open questions (L-000413).
14. **`include_rect` IoU:** TATR's `src/grits.py` divides by the enclosing rectangle, not the union (cards `metric/grits-top`, `metric/grits-loc`, verified against the code and PyMuPDF docs). Whether other toolkits computing GriTS do the same is unchecked; values may not be comparable across implementations.
15. **Duplicate open lead L-000444 (owner):** it reads Göbel et al., DocEng 2012, which L-000194 has already carded (`paper/doi-10-1145-2361354-2361365`, verified by L-000453). The curator cannot edit the queue: mark L-000444 dead as a duplicate, or let the scout only append to the card.
16. **AdjCon aggregation:** the DocEng 2012 paper gives precision and recall for one table (Fig. 1) and no dataset aggregation; TATR averages per-table F-scores. How the ICDAR 2013 competition aggregated is open until its report is read (accepted lead L-000194-1, closed access, likely needs-owner).
17. **DocEng 2012 dataset counts:** the text says 59 excerpts / 117 tables, Table 1 sums to 62 excerpts / 112 tables; the paper does not explain the difference (card `paper/doi-10-1145-2361354-2361365`).
18. **Proto-links citation:** the DocEng 2012 paper attributes proto-links to Hurst ICDAR 2003 (ref. [7], Sec. 2) and to Hurst's 2000 PhD thesis (ref. [6], Sec. 3.2). The accepted Hurst lead (L-000194-3) should check both.
19. **GriTS_Con / AccCon implementation:** TATR's `lcs_similarity` uses `difflib.SequenceMatcher.get_matching_blocks()` (autojunk on), not an exact LCS. Whether this lowers GriTS_Con, or makes identical long strings fail AccCon, is unchecked (cards `metric/grits-con`, `metric/acc-con`). TATR's GriTS_Con and AccCon take cell text from the PDF words, not OCR, so they are not comparable with OCR-based values.

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | max hop 3 (L-000074-5, DFKI-TGT-2010, accepted at p3); all other accepted proposals hop ≤ 2 (L-000413: 2 and L-000453: 4 accepted, all hop 1) |
| Papers carded | ≤ 150 | 6 (one shared with B0): 4 % |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | about 17 GB: PubTables-1M test split 15 GB on the server (card `dataset/pubtables-1m`); GloSAT `datasets.zip` 1.93 GB used by E-B5-03 but not recorded in the card's Local copy. Full PubTables-1M is 117 GB (over the 50 GB per-dataset limit; only the test split was approved) |
| GPU | ≤ 40 GPU-h total, ≤ 6 h per run | about 3.1 GPU-h (8 %): E-B5-03 GloSAT runs 1.57 (sum of the seven `20261129-experimenter-tatr-*` notes: 0.145, 0.018, 0.674, 0.137, 0.181, 0.251, 0.167); E-B5-01 PubTables-1M detection 0.36 and structure 1.11 GPU phase, smoke runs < 0.05. E-B5-02 (TEDS vs GriTS) was CPU only. No new B5 run since L-000208 (checked again by L-000453). Source: `notes.md` of each run |
