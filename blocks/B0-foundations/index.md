# B0 Foundations — index

**Status:** in progress (27 papers carded, 81 cards, 20 verified; experiments E-B0-01 to E-B0-04 done) · **Scheduled:** Phase 0 (Dec 2026) · **Maintained by:** curator · **Last curated:** 2026-12-19 (L-000458)

## Scope

- Covers: Physical vs logical layout; XY-cut, RLSA, Docstrum, Voronoi, whitespace analysis; PAGE-XML and ALTO; vector-text vs scanned PDFs
- Datasets to start from: PRImA Layout Analysis Dataset
- Metrics: Region overlap, PRImA scores
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

From `python3 scripts/check_cards.py --block B0` on 2026-12-19 (L-000458): 81 cards, all pass.

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 27 | 23 | 4 | 0 | 0 |
| dataset | 8 | 3 | 5 | 0 | 0 |
| method | 20 | 20 | 0 | 0 | 0 |
| concept | 13 | 6 | 7 | 0 | 0 |
| metric | 13 | 9 | 4 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |

- paper: `paper/arxiv-2410.21169`, `paper/doi-10-1006-cviu-2001-0933`, `paper/doi-10-1007-3-540-45869-7-23`, `paper/doi-10-1016-j-patcog-2016-10-023`, `paper/doi-10-1109-34-221173`, `paper/doi-10-1109-34-910877` (verified), `paper/doi-10-1109-cvpr-1994-323855`, `paper/doi-10-1109-icdar-1995-602059`, `paper/doi-10-1109-icdar-1995-602119`, `paper/doi-10-1109-icdar-2003-1227629`, `paper/doi-10-1109-icdar-2003-1227750`, `paper/doi-10-1109-icdar-2007-4377117`, `paper/doi-10-1109-icdar-2007-4377121`, `paper/doi-10-1109-icdar-2009-257`, `paper/doi-10-1109-icdar-2009-271` (verified), `paper/doi-10-1109-icdar-2009-275` (verified), `paper/doi-10-1109-icdar-2009-288`, `paper/doi-10-1109-icdar-2011-282`, `paper/doi-10-1109-icpr-2006-934` (verified), `paper/doi-10-1109-tpami-2010-194`, `paper/doi-10-1117-12-476326`, `paper/doi-10-1142-9789812830968-0030`, `paper/doi-10-1145-3355610`, `paper/doi-10-1147-rd-266-0647`, `paper/doi-10-5201-ipol-2026-591`, `paper/s2-10885035`, `paper/s2-59683040`
- dataset: `dataset/icdar2003-page-segmentation-competition`, `dataset/icdar2007-page-segmentation-competition`, `dataset/icdar2009-page-segmentation-competition` (verified), `dataset/prima-lad` (verified), `dataset/regim-official-complex-documents`, `dataset/uw-i` (verified), `dataset/uw-ii` (verified), `dataset/uw-iii` (verified)
- method: `method/area-voronoi-segmentation`, `method/bbox-projection-layout-extraction`, `method/constrained-line-finding`, `method/dice`, `method/fraunhofer-newspaper-segmenter`, `method/icdar2003-psc-dan`, `method/icdar2003-psc-isi`, `method/icdar2003-psc-oce`, `method/icdar2007-psc-besus`, `method/icdar2007-psc-tsinghua1`, `method/icdar2007-psc-tsinghua2`, `method/oriented-whitespace-rectangles`, `method/projection-profile` (B3-led), `method/regim-enis-page-segmentation`, `method/rlsa`, `method/syntactic-xy-tree-segmentation`, `method/tesseract-tab-stop-layout`, `method/white-tile-region-classification`, `method/whitespace-cover-branch-and-bound`, `method/xy-cut`
- concept: `concept/docstrum` (verified), `concept/document-layout-types`, `concept/document-parsing`, `concept/interval-region-representation`, `concept/layout-analysis-strategy` (verified), `concept/page-xml` (verified), `concept/physical-and-logical-layout` (verified), `concept/pixel-label-segmentation-image`, `concept/rlsa` (verified), `concept/skew-estimation`, `concept/voronoi-page-segmentation` (verified), `concept/whitespace-analysis` (verified), `concept/xy-cut`
- metric: `metric/area-overlap-match-cost`, `metric/correct-segmentation-rate`, `metric/f-measure`, `metric/frequency-weighted-iou`, `metric/match-table-f-measure` (verified), `metric/ocr-zoning-cost`, `metric/pixel-correspondence-errors` (verified), `metric/pixel-f1`, `metric/precision`, `metric/prima-measure` (verified), `metric/recall`, `metric/region-f1-iou50`, `metric/textline-accuracy` (verified)
- code: none yet (`check_code` leads wait for the code agent; `code/ipol-2026-591` accepted in L-000089)
- New since L-000129 (card-backlog leads L-000147 to L-000189): `dataset/icdar2007-page-segmentation-competition`, `dataset/regim-official-complex-documents`, `method/xy-cut`, `method/icdar2007-psc-besus`, `-tsinghua1`, `-tsinghua2`, `method/regim-enis-page-segmentation`, `metric/correct-segmentation-rate`, `metric/f-measure`, `metric/precision`, `metric/recall`, `metric/pixel-f1`, `metric/region-f1-iou50`, `paper/doi-10-1109-icdar-2007-4377121`, `paper/doi-10-1109-icdar-2009-288`. `dataset/uw-ii` was verified by another curator run (L-000209).
- New since L-000410: `paper/doi-10-1147-rd-266-0647` and `method/rlsa` (L-000190, Wong, Casey & Wahl 1982); `method/projection-profile` (L-000202, a B3 card that also lists B0). Verified by other curator runs: `metric/match-table-f-measure` (L-000454), `dataset/icdar2009-page-segmentation-competition` (L-000456).
- Duplicates: none found in L-000458 (81 B0 cards compared by slug, title and aliases against all non-dead cards of every type). Matches are deliberate pairs: `concept/rlsa` / `method/rlsa` (alias "smearing"), `concept/xy-cut` / `method/xy-cut`, paper/method and paper/dataset pairs for the same work, and `metric/f-measure` / `metric/line-f-measure` (shared alias, different measures).
- Duplicates: none found in L-000410. `concept/xy-cut` and `method/xy-cut` share four aliases, but the pair is a deliberate concept/method split (the method card says so), like `concept/voronoi-page-segmentation` and `method/area-voronoi-segmentation`. `metric/f-measure` (generic) and `metric/match-table-f-measure` (MatchScore EDM/SM) are different measures.

Verification so far: 20 cards checked. L-000061: 3 verified, 2 fixed and left `found` (`concept/whitespace-analysis`, `concept/page-xml`). L-000089: 5 verified (`concept/layout-analysis-strategy`, `concept/physical-and-logical-layout`, `concept/docstrum`, `concept/rlsa`, `dataset/uw-iii`). L-000129: 5 verified (`paper/doi-10-1109-icpr-2006-934`, `metric/pixel-correspondence-errors`, `concept/voronoi-page-segmentation`, `paper/doi-10-1109-34-910877`, `metric/textline-accuracy`). L-000410: 3 verified (`concept/whitespace-analysis` and `concept/page-xml`, the two L-000061 re-checks, and `paper/doi-10-1109-icdar-2009-275`); 2 fixed and left `found` (`dataset/uw-i`, `metric/match-table-f-measure`). L-000458: 1 verified (`dataset/uw-i`, re-check); 4 fixed and left `found` (`paper/doi-10-1147-rd-266-0647`, `method/rlsa`, `concept/xy-cut`, `metric/f-measure`). Details in `logs/curator/`.

## Coverage (datasets × methods)

From `results/results.csv` on 2026-12-19 (r-0001 to r-1974). B0 datasets plus the classical methods on other sets. Rows r-1336 to r-1758 and r-1816 to r-1974 hold no B0 dataset or method (checked in L-000458); r-1759 to r-1815 were merged in L-000410.

| Dataset | Method | Reported rows | Reproduced rows | Row ids |
| --- | --- | ---: | ---: | --- |
| dataset/prima-lad | method/xy-cut-segmentation (no card under this slug; see method/xy-cut) | 0 | 4 | r-0580, r-0581, r-0590, r-0591 |
| dataset/prima-lad | method/rlsa | 0 | 4 | r-0582, r-0583, r-0592, r-0593 |
| dataset/prima-lad | method/docstrum (no card; see concept/docstrum) | 0 | 4 | r-0584, r-0585, r-0594, r-0595 |
| dataset/prima-lad | method/voronoi-segmentation (no card; see method/area-voronoi-segmentation) | 0 | 4 | r-0586, r-0587, r-0596, r-0597 |
| dataset/prima-lad | method/whitespace-analysis-breuel (no card) | 0 | 4 | r-0588, r-0589, r-0598, r-0599 |
| dataset/prima-lad | method/doclayout-yolo (B2 card) | 2 | 0 | r-0032, r-0033 |
| dataset/prima-lad | three unnamed methods, survey Table 4 (secondary) | 3 | 0 | r-0917, r-0922, r-0923 |
| dataset/icdar2009-page-segmentation-competition | method/dice | 9 | 0 | r-0937 to r-0939, r-0955 to r-0958, r-0971, r-0972 |
| dataset/icdar2009-page-segmentation-competition | method/fraunhofer-newspaper-segmenter | 9 | 0 | r-0940 to r-0942, r-0959 to r-0962, r-0973, r-0974 |
| dataset/icdar2009-page-segmentation-competition | method/regim-enis-page-segmentation | 9 | 0 | r-0943 to r-0945, r-0963 to r-0966, r-0975, r-0976 |
| dataset/icdar2009-page-segmentation-competition | method/tesseract-tab-stop-layout | 9 | 0 | r-0946 to r-0948, r-0967 to r-0970, r-0977, r-0978 |
| dataset/icdar2009-page-segmentation-competition | method/abbyy-finereader-engine-8-1 (no card) | 5 | 0 | r-0949 to r-0951, r-0979, r-0980 |
| dataset/icdar2009-page-segmentation-competition | method/ocropus-0-3-1 (no card) | 5 | 0 | r-0952 to r-0954, r-0981, r-0982 |
| dataset/icdar2009-page-segmentation-competition | method/abbyy-finereader-engine-9 (no card) | 4 | 0 | r-0933 to r-0936 |
| dataset/icdar2007-page-segmentation-competition | 9 methods (4 ICDAR2009 entries, 2 commercial/open engines, 3 ICDAR2007 entries), ICDAR2009 PSC report | 27 | 0 | r-0983 to r-1009 |
| dataset/icdar2007-page-segmentation-competition | method/tesseract-tab-stop-layout, method/icdar2007-psc-besus, -tsinghua1, -tsinghua2, Smith 2009 Table 1 | 80 | 0 | r-1020 to r-1099 |
| dataset/icdar2007-page-segmentation-competition | method/icdar2007-psc-besus, -tsinghua1, -tsinghua2, ICDAR2007 PSC report Figs. 3-4 (`metric/match-table-f-measure`: EDM per entity and SM) | 15 | 0 | r-1759 to r-1773 |
| dataset/regim-official-complex-documents | method/regim-enis-page-segmentation, Benjelil et al. 2009 Tables 1-4 (`metric/recall`, `metric/precision`, `metric/correct-segmentation-rate`) | 33 | 0 | r-1774 to r-1806 |
| dataset/regim-official-complex-documents | method/gabor-filter-bank-texture-segmentation (no card), Benjelil et al. 2009 Table 4 (CSR) | 9 | 0 | r-1807 to r-1815 |
| dataset/icdar2003-page-segmentation-competition | method/icdar2003-psc-dan, -oce, -isi | 18 | 0 | r-1100 to r-1117 |
| dataset/uw-iii | method/whitespace-cover-branch-and-bound | 1 | 0 | r-0932 |
| dataset/uw-iii (978-page UW-I subset, 100 train / 878 test) | method/xy-cut, method/docstrum, method/area-voronoi-segmentation, Caere, ScanSoft (last two no card), Mao & Kanungo 2001 Tables 1 and 3 (`metric/textline-accuracy`, time per page) | 13 | 0 | r-1158 to r-1170 |
| dataset/uw-iii (same 978-page subset) | method/xy-cut after 7 border-noise cleanups (20 rows), method/docstrum and method/area-voronoi-segmentation (4 rows, quoted from Shafait et al. 2008), Shafait & Breuel 2011 Tables III and IV (textline error rate) | 24 | 0 | r-1185 to r-1208 |
| dataset/uw-iii (878 test pages) | 7 border-noise removal methods (no cards), Shafait & Breuel 2011 Table I (noise ratio, page contents removal) | 14 | 0 | r-1171 to r-1184 |
| dataset/uw-iii (all 1600 pages) | method/bbox-projection-layout-extraction, Liang, Phillips & Haralick 2001 (`metric/area-overlap-match-cost` and its match rates) | 36 | 0 | r-1209 to r-1244 |
| dataset/uw-iii (all 1600 pages) | method/xy-cut, whitespace analysis (no card), method/docstrum, method/area-voronoi-segmentation, method/constrained-line-finding, smearing (now `method/rlsa`, r-1280 to r-1286), Shafait et al. ICPR 2006 Tables 1-3 (`metric/pixel-correspondence-errors`, counts) | 70 | 0 | r-1245 to r-1314 |
| dataset/uw-iii | method/oriented-whitespace-rectangles | 2 | 0 | r-1010, r-1011 |
| dataset/uw-iii | method/voronoi-plus-plus, one unnamed method (survey, secondary) | 2 | 0 | r-0929, r-0930 |
| dataset/uw-i | unnamed Ha 1995 bounding-box projection (survey, secondary) | 1 | 0 | r-0931 |
| private test pages (Krishnamoorthy et al. 1993, no card) | method/syntactic-xy-tree-segmentation | 26 | 0 | r-1127 to r-1152 |
| private page sets (no cards) | 6 logical-structure methods, Mao et al. 2003 survey Table 1 (secondary) | 9 | 0 | r-1118 to r-1126 |
| private page sets (no cards) | Le et al. 1995 (4 classifiers), Tsujimoto & Asada 1992, Cattoni et al. 1998 (secondary) | 5 | 0 | r-1153 to r-1157 |
| private page sets (no cards) | 8 skew, segmentation and logical-layout methods quoted by Haralick 1994 (secondary) | 21 | 0 | r-1315 to r-1335 |
| dataset/read-bad | method/docstrum, method/rlsa (B3 experiment) | 0 | 6 | r-0780, r-0781, r-0783, r-0784, r-0786, r-0787 |
| B4 reading-order sets (TextBite, OCR-D DTA, AraMS-28k, OmniDocBench v1.5) | method/xy-cut, our reading-order rule on GT boxes (E-B4-03), ordering only | 0 | 9 | r-0217, r-0218, r-0225, r-0226, r-0233, r-0234, r-0556 to r-0558 |

- Reported and reproduced rows never share a protocol here: E-B0-02 (r-0580 to r-0599) uses our own scorer (object F1 at region IoU 0.5, pixel F1), not the PRImA tool, on the PRImA dataset; the reported PRImA-measure rows are on the ICDAR2009/2007/2003 competition sets. Nothing to compare yet.
- No reported row exists for a classical method on PRImA with the PRImA measure: still nothing to reproduce against.
- E-B0-01, E-B0-03 and E-B0-04 (probe set) wrote no result rows: no ground truth on the probe set.
- UW-III now has three reported protocols for the classical methods: textline accuracy on the 978-page subset (Mao & Kanungo 2001; Shafait & Breuel 2011), pixel-correspondence counts on all 1600 pages (Shafait et al. 2006), and area-overlap match rates on all 1600 pages (Liang et al. 2001). No reproduced UW-III row exists: UW-III has no local copy and no primary source for access (L-000074 found none online).
- L-000129 check (same 978-page subset, same 100/878 split, error = 1 - accuracy): test X-Y cut 17.08 (Mao & Kanungo, r-1162) vs 17.1 (Shafait & Breuel Table IV, r-1204) and 16.6 (Table III "No cleanup", r-1186); Docstrum 5.91 vs 6.0; Voronoi 5.40 vs 5.5; train Docstrum 5.00 vs 4.3, Voronoi 4.74 vs 4.7. All within 1 point except the next item.
- **Flagged, > 1 point:** X-Y cut **training** error on the 100 UW-III training pages: 14.71% (Mao & Kanungo 2001 Table 1, r-1168) and 14.7% (Shafait & Breuel 2011 Table IV, r-1203) vs 13.6% (Shafait & Breuel 2011 Table III, "No cleanup", r-1185): 1.1 points. The 2011 paper itself has both values for X-Y cut with no cleanup: Table III 13.6/16.6 (train/test), Table IV 14.7/17.1, and gives no reason (manuscript p. 6). The Table IV pair equals Mao & Kanungo's 14.71/17.08 rounded, and Table III uses 7 starting points instead of 6 (Sec. V-B, p. 5). The Table IV caption only says the Docstrum and Voronoi rows come from ref. [10], so it is not proven that the X-Y cut row was quoted from Mao & Kanungo. Unexplained; for the owner.
- L-000410 check: the 15 new ICDAR2007 rows (r-1759 to r-1773) use `metric/match-table-f-measure` (the 2007 MatchScore EDM/SM), while r-0983 to r-1009 use `metric/prima-measure` (2009 version) and r-1020 to r-1099 Smith's PRImA metric and F-Measure. Different metrics on the same set, so nothing is flagged. Within the REGIM rows, Table 2 and Table 4 repeat the sp3 level-2 CSR values (94.16, 96.46, 89.70) identically. No new disagreement over 1 point.
- L-000458 check: no B0 result rows arrived (the only B0 inbox file, `results/inbox/L-000190.csv`, was header only: Wong et al. 1982 report no number). Nothing new to compare.
- Older checks: L-000089: Smith 2009 Table 1 (r-1020 to r-1099) repeats the ICDAR2009 PSC Fig. 6 values for the same four methods on the ICDAR2007 set; matching columns agree within 0.3 (Text and Overall: Tesseract 72.1/72.06, 68.4/68.44; Besus 37.4/37.68, 35.9/35.85; TH1 76.1/76.12, 67.6/67.59; TH2 72.9/72.93, 65.7/65.70). Smith's Noise/Sep/Image columns have no counterpart in the Fig. 6 'Non-text' column. Tsujimoto & Asada 94 of 106 appears twice from two surveys (r-1118, r-1157) with the same value. Earlier checks (L-000061) also found no disagreement.

## Leads

- Seeds (HANDOVER section 12): L-000001, L-000002, L-000003, L-000007 done; L-000005, L-000006 open; L-000004 (Docstrum) blocked, `needs-owner`.
- Curated 2026-12-19 (L-000030): 30 legacy proposals, 27 accepted, 3 dead.
- Curated 2026-12-19 (L-000061): 27 proposals, 27 accepted, 0 dead.
- Curated 2026-12-19 (L-000089, `leads/curated/L-000089.jsonl`): 39 proposals from L-000039, L-000040, L-000041, L-000062, L-000064, L-000065, L-000067 and L-000073; 39 accepted (4 at priority 1, 13 at 2, 22 at 3), 0 dead. 34 `read_paper`, 3 `chase_refs`, 1 `check_code`, 1 `download_dataset`. 9 of them are hop 3, the limit: their children must be dropped.
- Curated 2026-12-19 (L-000410, `leads/curated/L-000410.jsonl`): 8 proposals from L-000147, L-000165, L-000166, L-000167 and L-000184 (all hop 1); 7 accepted (1 at priority 2, 6 at 3), 1 dead (L-000184-1, script identification, out of scope). 6 `read_paper`, 1 `download_dataset`.
- Curated 2026-12-19 (L-000458, `leads/curated/L-000458.jsonl`): 1 proposal (L-000190-1, Abele, Wahl & Scherl 1981, the earlier RLSA use cited by Wong et al. 1982; hop 1), accepted at priority 3, 0 dead.
- Queue before the L-000458 apply: 63 open and 18 blocked B0 `read_paper` leads, 8 open `chase_refs`, 4 `check_code`, 3 `download_dataset`. Blocked: L-000004, L-000031, L-000033, L-000063, L-000066, L-000068 to L-000072, L-000075, L-000090, L-000092, L-000093, L-000099, L-000100, L-000102, L-000163.
- Queue before the L-000410 apply: 58 open and 18 blocked B0 `read_paper` leads, 8 open `chase_refs`, 4 `check_code`, 2 `download_dataset`. Blocked: L-000004, L-000031, L-000033, L-000063, L-000066, L-000068 to L-000072, L-000075, L-000090, L-000092, L-000093, L-000099, L-000100, L-000102, L-000163.
- Curated 2026-12-19 (L-000129, `leads/curated/L-000129.jsonl`): 16 proposals from L-000074, L-000091, L-000094, L-000095 and L-000096; 14 accepted (1 at priority 1, 6 at 2, 7 at 3), 2 dead (L-000094-3 duplicates open L-000117; L-000091-3 chase_refs dropped for budget). 13 `read_paper`, 1 `chase_refs` (L-000094-1, the 2016 survey). 9 of the accepted are hop 3.
- Queue before the L-000129 apply: 44 open and 17 blocked B0 `read_paper` leads, 7 open `chase_refs`, 4 `check_code`, 2 `download_dataset`. Blocked: L-000004, L-000031, L-000033, L-000063, L-000066, L-000068 to L-000072, L-000075, L-000090, L-000092, L-000093, L-000099, L-000100, L-000102 (paper access; see `papers/access.csv`).
- Earlier (L-000089) state: before that apply: 25 open and 10 blocked B0 `read_paper` leads, 4 open `chase_refs`, 3 `check_code`, 1 `download_dataset`. Blocked: L-000004, L-000031, L-000033, L-000063, L-000066, L-000068 to L-000072 (all paper access). The `check_code` and `download_dataset` leads wait for the code and dataset agents (Phase 1).

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 done + 3 blocked | 199 | 94 | 48 | 43 | 14 |

No lead with `params.legacy` finished since L-000089, so the tally is unchanged (checked 2026-12-19, L-000410: the B0 leads done since then, L-000147 to L-000189, are card-backlog leads without hints, and their logs say so; L-000458: the only B0 lead done since, L-000190, had no hints, per `logs/scout/L-000190.md`). Seed L-000005 (same paper, with hints) is still open; its Legacy check is still owed.

| Lead | Status | Claims | agree | disagree | not in source | unreachable |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| L-000003 (Nagy & Seth 1984) | done | 13 | 2 | 5 | 5 | 1 |
| L-000032 (PRImA dataset 2009) | done | 17 | 7 | 6 | 4 | 0 |
| L-000034 (Breuel 2002) | done | 17 | 10 | 2 | 5 | 0 |
| L-000035 (Clausner 2011) | done | 16 | 7 | 4 | 5 | 0 |
| L-000036 (Ha et al. 1995) | done | 19 | 6 | 7 | 6 | 0 |
| L-000037 (ICDAR2009 PSC) | done | 22 | 15 | 3 | 4 | 0 |
| L-000038 (Breuel 2003) | done | 20 | 11 | 4 | 5 | 0 |
| L-000039 (Smith 2009, tab-stops) | done | 18 | 9 | 2 | 7 | 0 |
| L-000040 (ICDAR2003 PSC) | done | 17 | 6 | 10 | 1 | 0 |
| L-000041 (Mao et al. 2003 survey) | done | 12 | 9 | 2 | 1 | 0 |
| L-000004 (Docstrum) | blocked | 9 | 5 | 1 | 0 | 3 |
| L-000031 (six-algorithm benchmark) | blocked | 10 | 3 | 1 | 0 | 6 |
| L-000033 (Kise Voronoi) | blocked | 9 | 4 | 1 | 0 | 4 |

- Tallied from the "Legacy check" tables in `logs/scout/<lead>.md`; qualified verdicts (e.g. "agree (partly)", "disagree (winner)") are counted under their first word.
- On the 185 claims with a reachable source, legacy agrees on 94 (51%); 48 disagree and 43 are not in the primary source. L-000040 is the worst so far: 10 of 17 claims disagree (authors, among others).
- `params.covers` of L-000039, L-000040, L-000041: each entry was carded (scout logs).

## Open questions

Old items with no lead, for the owner to decide (`legacy/mapping.csv`, action `hold`):

- PRImA Tools (Aletheia + PAGE Libraries) (`legacy/library/topics/02_layout_analysis/tools/prima-tools.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)

`params.covers` entries that produced no card:

- `method: Projection Profiles` (L-000003): the 1984 paper does not use the term. Proposal L-000003-2 (Ha et al. 1995, bounding-box projection) was accepted at priority 3 to find a primary source.
- Blocked leads, covers pending the owner's papers: the six-algorithm benchmark paper (L-000031), the Docstrum paper (L-000004), the Kise Voronoi paper (L-000033). L-000033-1 (IPOL 2026, open access) was accepted at priority 1 as an open route to the Voronoi method.

Raised by the curator:

- Result ids without cards (L-000030, still open; `method/rlsa` now has a card, L-000190): r-0580 to r-0599 use `method/xy-cut-segmentation`, `method/rlsa`, `method/docstrum`, `method/voronoi-segmentation`, `method/whitespace-analysis-breuel`. The cards now are `concept/xy-cut`, `concept/rlsa`, `concept/docstrum`, `concept/voronoi-page-segmentation` and `method/whitespace-cover-branch-and-bound`. Results are never rewritten; the owner should say whether method cards with the row slugs are wanted, or whether `method/whitespace-analysis-breuel` is the same as `method/whitespace-cover-branch-and-bound` (an alias would then be added).
- New metric slugs without cards in merged rows: `metric/f-measure`, `metric/success-rate`, `metric/iou`, `metric/unstated` (survey Table 4, r-0913 to r-0931), and three free-text metrics marked "(no metric card)" (r-0932, r-1010, r-1011). Units `count` and `seconds` (r-0932, r-1010, r-1011) are outside the pct/fraction pair of HANDOVER 6.4; r-1010 and r-1011 hold the values "<1" and "<8".
- `dataset/icdar2007-page-segmentation-competition` (27 rows) has no card; `dataset/icdar2009-page-segmentation-competition` vs `dataset/prima-lad`: the 2009 PSC says its set was selected from the PRImA dataset, but the card relation (subset) is not written down yet.
- PRImA dataset size and licence: the 2009 paper gives 1240 images, the 2019 survey 305 pages, `resources/storage.csv` 478 TIFF pages in the owner's copy with the note "Personal research only". The card records no licence: the source of that note is needed (rule 7.5).
- `dataset/prima-layout` is linked from `paper/arxiv-2509.12965` (B3) as "PrimaLayout" and listed as an alias on `dataset/prima-lad`. Not merged: that report may mean a model trained on PRImA rather than the dataset. The B3 curator should check.
- `concept/whitespace-analysis` and `concept/page-xml` failed one line each in verification (venue not on the preprint; "LNCS" not in the cited reference); fixed, left `found` for a re-check.
- `concept/whitespace-analysis` and `concept/page-xml`: re-checked in L-000410, both `verified` (resolved).
- Paper access: L-000004 (Docstrum, DOI 10.1109/34.244677), L-000031, L-000033, L-000063, L-000066, L-000068 to L-000072 are blocked for full text (see `papers/access.csv`).
- Added in L-000089:
  - `paper/doi-10-1117-12-476326` (Mao et al. 2003) cites "Sec. 2, p. 1" on several lines; in the cited PDF Sec. 2 starts on PDF p. 2. Fixed in the two concept cards verified in L-000089; the paper card needs the same fix at its next verification.
  - Free-text values in method/dataset/metric columns (no slug): r-1118 to r-1126, r-1127 to r-1152 (dataset and metric), r-1153 to r-1157. New units outside pct/fraction: `count`, `count (of 106 documents)`, `seconds`, `ratio (x:1)`; r-1118 holds the value "94/106". New metric slugs without cards: `metric/recall`, `metric/precision` (plus `metric/f-measure`, already listed).
  - Method slugs without cards from Smith 2009 Table 1: `method/icdar2007-psc-besus`, `method/icdar2007-psc-tsinghua1`, `method/icdar2007-psc-tsinghua2` (80 rows with Tesseract, r-1020 to r-1099). `dataset/icdar2007-page-segmentation-competition` still has no card, now with 107 rows.
  - Smith 2009 does not say which PRImA-measure version it uses (2007 or 2009); its values match the ICDAR2009 PSC Fig. 6 (2009 version) within 0.3, which suggests the 2009 version but does not prove it.
  - Tsujimoto & Asada: the same 94/106 result is attributed to the 1990 ICPR paper by Mao et al. (r-1118) and to the 1992 Proc. IEEE paper by Cattoni et al. (r-1157). Leads L-000041-4 and L-000073-5 should settle which paper reports it.
  - `concept/voronoi-page-segmentation` and `method/area-voronoi-segmentation` share the aliases "area Voronoi diagram segmentation" and "Kise Voronoi". Not duplicates (a family and one algorithm, linked both ways), but the alias overlap can mislead a search before carding.
  - Proposal L-000062-1 uses the slug `code/ipol-2026-591`: the code is not on GitHub, so HANDOVER 6.1 (`code/<github-owner>-<repo>`) has no rule for it. Accepted as proposed; the owner may want a rule for non-GitHub code.
  - `dataset/uw-iii` still has no primary source (lead L-000074 open); all its facts come from papers that use it.
- Added in L-000129:
  - X-Y cut training-error disagreement on UW-III, 13.6% vs 14.71%/14.7% (r-1185 vs r-1168, r-1203): see Coverage.
  - Tsujimoto & Asada 94/106 now appears three times: r-1118 (Mao et al. 2003, credited to 1990), r-1157 (Cattoni et al. 1998, credited to 1992), r-1328 (Haralick 1994, credited to 1990). Two of three surveys say 1990. Still open; L-000041-4 and L-000073-5 should settle it.
  - Free-text method values (no slug) in new rows: Caere, ScanSoft (r-1164 to r-1167), 7 border-noise cleanups (r-1171 to r-1184), whitespace analysis Baird 1994 and smearing (r-1252 to r-1300, r-1280 to r-1286), and the Haralick 1994 secondary rows (r-1315 to r-1335). Units outside pct/fraction: `count`, `seconds`, `degrees`, `minutes of arc`, `per image (mean)`, `count of N images/pages`. Free-text metrics: textline error rate, border noise ratio, page contents removal, segmented-zone count, the area-overlap match rates.
  - UW-III user manual (Phillips 1996, accepted as L-000074-3 at priority 3) has no known online copy; it is likely `needs-owner`. It is the only primary source for UW-III classes, size and licence.
  - Latifi 1996 (L-000096-4, permutation-based reading-order evaluation) was accepted in B0 at priority 3 although it is mainly B4. `apply` cannot change a lead's block; the owner may move it.
  - `paper/doi-10-1109-34-910877` lists `leads/inbox/L-000091-3.json` (chase_refs) under "Leads raised"; that proposal is now dead (budget). The card line is a record of what the scout proposed, not a wrong claim.

- Added in L-000410:
  - Legacy lead L-000052 (read_paper "Page Segmentation Competition", 2007) is still open, but its paper is now carded as `paper/doi-10-1109-icdar-2007-4377121` (L-000147). Only the orchestrator or owner can change a queued lead: run it as an append-only legacy check, or mark it dead as a duplicate.
  - `dataset/uw-i`: curator L-000209 removed the reference numbers [29], [30] from the Haralick 1994 line, saying the reference list is unnumbered. It is numbered ([1] to [37], PDF pp. 5-6); only the in-text citations are author-year. Fixed back; the card stays `found` for one more check.
  - `metric/match-table-f-measure`: the 2019 survey's printed Eq. (4) has R_j, like the 2003 report, not R_i as the card said; fixed. The 2007 report's Eq. (1) has R_i.
  - `metric/correct-segmentation-rate`: Benjelil et al. 2009 print CSR = (p.r)/(p+r), which gives about half of P and R. The reported CSR values are within 0.55 points of 2pr/(p+r) but not equal to it (e.g. P 92.33, R 94.83, CSR 93.44 vs 93.56; r-1774 to r-1776). The journal version (lead L-000184-2, accepted) may settle it.
  - `method/gabor-filter-bank-texture-segmentation` (r-1807 to r-1815) has no card; lead L-000184-3 (Jain & Bhattacharjee 1992) was accepted to find its source.
  - ICDAR2007 set, ranking depends on the metric: the 2007 report's SM puts BESUS first (55.75 vs TH2 55.46, TH1 51.75; r-1771 to r-1773), the 2009 report's PRImA measure puts BESUS last of the three (Overall 35.85 vs TH1 67.59, TH2 65.70; r-1001 to r-1009). Different metrics, not a disagreement under the 1-point rule; worth a line in the report.
  - Proposal L-000147-1 (download the ICDAR2007 set) may overlap open L-000076 (`dataset/prima-lad`): the 2009 report says the PSC sets come from the PRImA dataset. The dataset agent should check before downloading.

- Added in L-000458:
  - Seed L-000005 ("Document analysis system", Wong, Casey & Wahl 1982, with `params.legacy` hints for RLSA) is still open, but its paper is now carded as `paper/doi-10-1147-rd-266-0647` with `method/rlsa` (L-000190, no hints). As with L-000052: run it as an append-only Legacy check, or mark it dead as a duplicate (owner or orchestrator).
  - RLSA origin: Wong et al. 1982 say one of the authors used an RLSA earlier [6, 7] (Wahl, Abele, Scherl 1981; p. 649). The 2019 survey's "first introduced by Wahl et al. 1982" and Wong et al. 1982 itself are therefore not the first use. Lead L-000190-1 (ref [7], 1981 Scandinavian Conference on Image Analysis) was accepted at p3 and will probably need the owner's copy.
  - Our RLSA implementation (`experiments/E-B0-01/rlsa.py`) does not fill white runs touching the page edge, but the 1982 paper's own example does (p. 649). The reproduced rows r-0582, r-0583, r-0592, r-0593, r-0781, r-0784, r-0787 measure our implementation as configured; this is a protocol difference to state in the report, not an error in the rows.
  - `concept/xy-cut`: the 2019 survey's ref [74] (bounding-box projection variant) is "Document page decomposition by the bounding-box project", 3rd ICDAR 1995, pp. 1119-1122, not the pp. 952-955 "Recursive X-Y cut" paper the card had linked it to. Fixed on the card; open lead L-000081 targets the pp. 1119-1122 paper.
  - `metric/f-measure` now has 58 rows (15 Doc-UFCN rows from B3, r-1684 to r-1740); the "F-measure" of those rows is not checked to be the same computation as the ICDAR2009 PSC Fig. 3 or Smith 2009 values.

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | 3 (9 of the 14 leads accepted in L-000129 are hop 3; their children must be dropped). L-000410 and L-000458 proposals are all hop 1. |
| Papers carded | ≤ 150 | 27 (18%) |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 3.1 GB (PRImA, owner download, measured, `resources/storage.csv`) |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | 0 h (E-B0-01 to E-B0-04 are tier T0, no GPU, per `resources/experiments.csv`) |

If every open, blocked and newly accepted `read_paper` lead is carded: 27 + 63 + 18 + 1 = 109 papers, 73% of the limit (80% = 120) (L-000458; L-000410 projected 108). 8 `chase_refs` leads are still open and could add up to 120 proposals (15 each), so their output must be accepted selectively: drop hop-4 items and priority-3 items first (as in L-000129). Downloads: no B0 dataset card records a measured local copy beyond PRImA, so `resources/storage.csv` is unchanged.
