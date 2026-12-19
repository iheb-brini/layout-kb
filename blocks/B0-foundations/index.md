# B0 Foundations — index

**Status:** in progress (24 papers carded, 63 cards, 13 verified; experiments E-B0-01 to E-B0-04 done) · **Scheduled:** Phase 0 (Dec 2026) · **Maintained by:** curator · **Last curated:** 2026-12-19 (L-000129)

## Scope

- Covers: Physical vs logical layout; XY-cut, RLSA, Docstrum, Voronoi, whitespace analysis; PAGE-XML and ALTO; vector-text vs scanned PDFs
- Datasets to start from: PRImA Layout Analysis Dataset
- Metrics: Region overlap, PRImA scores
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

From `python3 scripts/check_cards.py --block B0` on 2026-12-19 (L-000129): 63 cards, all pass.

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 24 | 21 | 3 | 0 | 0 |
| dataset | 6 | 4 | 2 | 0 | 0 |
| method | 13 | 13 | 0 | 0 | 0 |
| concept | 13 | 8 | 5 | 0 | 0 |
| metric | 7 | 4 | 3 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |

- paper: `paper/arxiv-2410.21169`, `paper/doi-10-1006-cviu-2001-0933`, `paper/doi-10-1007-3-540-45869-7-23`, `paper/doi-10-1016-j-patcog-2016-10-023`, `paper/doi-10-1109-34-221173`, `paper/doi-10-1109-34-910877` (verified), `paper/doi-10-1109-cvpr-1994-323855`, `paper/doi-10-1109-icdar-1995-602059`, `paper/doi-10-1109-icdar-1995-602119`, `paper/doi-10-1109-icdar-2003-1227629`, `paper/doi-10-1109-icdar-2003-1227750`, `paper/doi-10-1109-icdar-2007-4377117`, `paper/doi-10-1109-icdar-2009-257`, `paper/doi-10-1109-icdar-2009-271` (verified), `paper/doi-10-1109-icdar-2009-275`, `paper/doi-10-1109-icdar-2011-282`, `paper/doi-10-1109-icpr-2006-934` (verified), `paper/doi-10-1109-tpami-2010-194`, `paper/doi-10-1117-12-476326`, `paper/doi-10-1142-9789812830968-0030`, `paper/doi-10-1145-3355610`, `paper/doi-10-5201-ipol-2026-591`, `paper/s2-10885035`, `paper/s2-59683040`
- dataset: `dataset/icdar2003-page-segmentation-competition`, `dataset/icdar2009-page-segmentation-competition`, `dataset/prima-lad` (verified), `dataset/uw-i`, `dataset/uw-ii`, `dataset/uw-iii` (verified)
- method: `method/area-voronoi-segmentation`, `method/bbox-projection-layout-extraction`, `method/constrained-line-finding`, `method/dice`, `method/fraunhofer-newspaper-segmenter`, `method/icdar2003-psc-dan`, `method/icdar2003-psc-isi`, `method/icdar2003-psc-oce`, `method/oriented-whitespace-rectangles`, `method/syntactic-xy-tree-segmentation`, `method/tesseract-tab-stop-layout`, `method/white-tile-region-classification`, `method/whitespace-cover-branch-and-bound`
- concept: `concept/docstrum` (verified), `concept/document-layout-types`, `concept/document-parsing`, `concept/interval-region-representation`, `concept/layout-analysis-strategy` (verified), `concept/page-xml`, `concept/physical-and-logical-layout` (verified), `concept/pixel-label-segmentation-image`, `concept/rlsa` (verified), `concept/skew-estimation`, `concept/voronoi-page-segmentation` (verified), `concept/whitespace-analysis`, `concept/xy-cut`
- metric: `metric/area-overlap-match-cost`, `metric/frequency-weighted-iou`, `metric/match-table-f-measure`, `metric/ocr-zoning-cost`, `metric/pixel-correspondence-errors` (verified), `metric/prima-measure` (verified), `metric/textline-accuracy` (verified)
- code: none yet (`check_code` leads wait for the code agent; `code/ipol-2026-591` accepted in L-000089)

Verification so far: 15 cards checked. L-000061: 3 verified, 2 fixed and left `found` (`concept/whitespace-analysis`, `concept/page-xml`). L-000089: 5 verified (`concept/layout-analysis-strategy`, `concept/physical-and-logical-layout`, `concept/docstrum`, `concept/rlsa`, `dataset/uw-iii`). L-000129: 5 verified (`paper/doi-10-1109-icpr-2006-934`, `metric/pixel-correspondence-errors`, `concept/voronoi-page-segmentation`, `paper/doi-10-1109-34-910877`, `metric/textline-accuracy`); two got fixes the source supports (a reference page, a reference number). Details in `logs/curator/`.

## Coverage (datasets × methods)

From `results/results.csv` on 2026-12-19 (r-0001 to r-1335). B0 datasets plus the classical methods on other sets.

| Dataset | Method | Reported rows | Reproduced rows | Row ids |
| --- | --- | ---: | ---: | --- |
| dataset/prima-lad | method/xy-cut-segmentation (no card) | 0 | 4 | r-0580, r-0581, r-0590, r-0591 |
| dataset/prima-lad | method/rlsa (no card; see concept/rlsa) | 0 | 4 | r-0582, r-0583, r-0592, r-0593 |
| dataset/prima-lad | method/docstrum (no card; see concept/docstrum) | 0 | 4 | r-0584, r-0585, r-0594, r-0595 |
| dataset/prima-lad | method/voronoi-segmentation (no card; see method/area-voronoi-segmentation) | 0 | 4 | r-0586, r-0587, r-0596, r-0597 |
| dataset/prima-lad | method/whitespace-analysis-breuel (no card) | 0 | 4 | r-0588, r-0589, r-0598, r-0599 |
| dataset/prima-lad | method/doclayout-yolo (B2 card) | 2 | 0 | r-0032, r-0033 |
| dataset/prima-lad | three unnamed methods, survey Table 4 (secondary) | 3 | 0 | r-0917, r-0922, r-0923 |
| dataset/icdar2009-page-segmentation-competition | method/dice | 9 | 0 | r-0937 to r-0939, r-0955 to r-0958, r-0971, r-0972 |
| dataset/icdar2009-page-segmentation-competition | method/fraunhofer-newspaper-segmenter | 9 | 0 | r-0940 to r-0942, r-0959 to r-0962, r-0973, r-0974 |
| dataset/icdar2009-page-segmentation-competition | method/regim-enis-page-segmentation (no card) | 9 | 0 | r-0943 to r-0945, r-0963 to r-0966, r-0975, r-0976 |
| dataset/icdar2009-page-segmentation-competition | method/tesseract-tab-stop-layout | 9 | 0 | r-0946 to r-0948, r-0967 to r-0970, r-0977, r-0978 |
| dataset/icdar2009-page-segmentation-competition | method/abbyy-finereader-engine-8-1 (no card) | 5 | 0 | r-0949 to r-0951, r-0979, r-0980 |
| dataset/icdar2009-page-segmentation-competition | method/ocropus-0-3-1 (no card) | 5 | 0 | r-0952 to r-0954, r-0981, r-0982 |
| dataset/icdar2009-page-segmentation-competition | method/abbyy-finereader-engine-9 (no card) | 4 | 0 | r-0933 to r-0936 |
| dataset/icdar2007-page-segmentation-competition (no card) | 9 methods (4 ICDAR2009 entries, 2 commercial/open engines, 3 ICDAR2007 entries), ICDAR2009 PSC report | 27 | 0 | r-0983 to r-1009 |
| dataset/icdar2007-page-segmentation-competition (no card) | method/tesseract-tab-stop-layout, method/icdar2007-psc-besus, -tsinghua1, -tsinghua2 (last three no card), Smith 2009 Table 1 | 80 | 0 | r-1020 to r-1099 |
| dataset/icdar2003-page-segmentation-competition | method/icdar2003-psc-dan, -oce, -isi | 18 | 0 | r-1100 to r-1117 |
| dataset/uw-iii | method/whitespace-cover-branch-and-bound | 1 | 0 | r-0932 |
| dataset/uw-iii (978-page UW-I subset, 100 train / 878 test) | method/xy-cut, method/docstrum, method/area-voronoi-segmentation, Caere, ScanSoft (last two no card), Mao & Kanungo 2001 Tables 1 and 3 (`metric/textline-accuracy`, time per page) | 13 | 0 | r-1158 to r-1170 |
| dataset/uw-iii (same 978-page subset) | method/xy-cut after 7 border-noise cleanups (20 rows), method/docstrum and method/area-voronoi-segmentation (4 rows, quoted from Shafait et al. 2008), Shafait & Breuel 2011 Tables III and IV (textline error rate) | 24 | 0 | r-1185 to r-1208 |
| dataset/uw-iii (878 test pages) | 7 border-noise removal methods (no cards), Shafait & Breuel 2011 Table I (noise ratio, page contents removal) | 14 | 0 | r-1171 to r-1184 |
| dataset/uw-iii (all 1600 pages) | method/bbox-projection-layout-extraction, Liang, Phillips & Haralick 2001 (`metric/area-overlap-match-cost` and its match rates) | 36 | 0 | r-1209 to r-1244 |
| dataset/uw-iii (all 1600 pages) | method/xy-cut, whitespace analysis (no card), method/docstrum, method/area-voronoi-segmentation, method/constrained-line-finding, smearing (see concept/rlsa), Shafait et al. ICPR 2006 Tables 1-3 (`metric/pixel-correspondence-errors`, counts) | 70 | 0 | r-1245 to r-1314 |
| dataset/uw-iii | method/oriented-whitespace-rectangles | 2 | 0 | r-1010, r-1011 |
| dataset/uw-iii | method/voronoi-plus-plus, one unnamed method (survey, secondary) | 2 | 0 | r-0929, r-0930 |
| dataset/uw-i | unnamed Ha 1995 bounding-box projection (survey, secondary) | 1 | 0 | r-0931 |
| private test pages (Krishnamoorthy et al. 1993, no card) | method/syntactic-xy-tree-segmentation | 26 | 0 | r-1127 to r-1152 |
| private page sets (no cards) | 6 logical-structure methods, Mao et al. 2003 survey Table 1 (secondary) | 9 | 0 | r-1118 to r-1126 |
| private page sets (no cards) | Le et al. 1995 (4 classifiers), Tsujimoto & Asada 1992, Cattoni et al. 1998 (secondary) | 5 | 0 | r-1153 to r-1157 |
| private page sets (no cards) | 8 skew, segmentation and logical-layout methods quoted by Haralick 1994 (secondary) | 21 | 0 | r-1315 to r-1335 |
| dataset/read-bad | method/docstrum, method/rlsa (B3 experiment) | 0 | 6 | r-0780, r-0781, r-0783, r-0784, r-0786, r-0787 |

- Reported and reproduced rows never share a protocol here: E-B0-02 (r-0580 to r-0599) uses our own scorer (object F1 at region IoU 0.5, pixel F1), not the PRImA tool, on the PRImA dataset; the reported PRImA-measure rows are on the ICDAR2009/2007/2003 competition sets. Nothing to compare yet.
- No reported row exists for a classical method on PRImA with the PRImA measure: still nothing to reproduce against.
- E-B0-01, E-B0-03 and E-B0-04 (probe set) wrote no result rows: no ground truth on the probe set.
- UW-III now has three reported protocols for the classical methods: textline accuracy on the 978-page subset (Mao & Kanungo 2001; Shafait & Breuel 2011), pixel-correspondence counts on all 1600 pages (Shafait et al. 2006), and area-overlap match rates on all 1600 pages (Liang et al. 2001). No reproduced UW-III row exists: UW-III has no local copy and no primary source for access (L-000074 found none online).
- L-000129 check (same 978-page subset, same 100/878 split, error = 1 - accuracy): test X-Y cut 17.08 (Mao & Kanungo, r-1162) vs 17.1 (Shafait & Breuel Table IV, r-1204) and 16.6 (Table III "No cleanup", r-1186); Docstrum 5.91 vs 6.0; Voronoi 5.40 vs 5.5; train Docstrum 5.00 vs 4.3, Voronoi 4.74 vs 4.7. All within 1 point except the next item.
- **Flagged, > 1 point:** X-Y cut **training** error on the 100 UW-III training pages: 14.71% (Mao & Kanungo 2001 Table 1, r-1168) and 14.7% (Shafait & Breuel 2011 Table IV, r-1203) vs 13.6% (Shafait & Breuel 2011 Table III, "No cleanup", r-1185): 1.1 points. The 2011 paper itself has both values for X-Y cut with no cleanup: Table III 13.6/16.6 (train/test), Table IV 14.7/17.1, and gives no reason (manuscript p. 6). The Table IV pair equals Mao & Kanungo's 14.71/17.08 rounded, and Table III uses 7 starting points instead of 6 (Sec. V-B, p. 5). The Table IV caption only says the Docstrum and Voronoi rows come from ref. [10], so it is not proven that the X-Y cut row was quoted from Mao & Kanungo. Unexplained; for the owner.
- Older checks: L-000089: Smith 2009 Table 1 (r-1020 to r-1099) repeats the ICDAR2009 PSC Fig. 6 values for the same four methods on the ICDAR2007 set; matching columns agree within 0.3 (Text and Overall: Tesseract 72.1/72.06, 68.4/68.44; Besus 37.4/37.68, 35.9/35.85; TH1 76.1/76.12, 67.6/67.59; TH2 72.9/72.93, 65.7/65.70). Smith's Noise/Sep/Image columns have no counterpart in the Fig. 6 'Non-text' column. Tsujimoto & Asada 94 of 106 appears twice from two surveys (r-1118, r-1157) with the same value. Earlier checks (L-000061) also found no disagreement.

## Leads

- Seeds (HANDOVER section 12): L-000001, L-000002, L-000003, L-000007 done; L-000005, L-000006 open; L-000004 (Docstrum) blocked, `needs-owner`.
- Curated 2026-12-19 (L-000030): 30 legacy proposals, 27 accepted, 3 dead.
- Curated 2026-12-19 (L-000061): 27 proposals, 27 accepted, 0 dead.
- Curated 2026-12-19 (L-000089, `leads/curated/L-000089.jsonl`): 39 proposals from L-000039, L-000040, L-000041, L-000062, L-000064, L-000065, L-000067 and L-000073; 39 accepted (4 at priority 1, 13 at 2, 22 at 3), 0 dead. 34 `read_paper`, 3 `chase_refs`, 1 `check_code`, 1 `download_dataset`. 9 of them are hop 3, the limit: their children must be dropped.
- Curated 2026-12-19 (L-000129, `leads/curated/L-000129.jsonl`): 16 proposals from L-000074, L-000091, L-000094, L-000095 and L-000096; 14 accepted (1 at priority 1, 6 at 2, 7 at 3), 2 dead (L-000094-3 duplicates open L-000117; L-000091-3 chase_refs dropped for budget). 13 `read_paper`, 1 `chase_refs` (L-000094-1, the 2016 survey). 9 of the accepted are hop 3.
- Queue before the L-000129 apply: 44 open and 17 blocked B0 `read_paper` leads, 7 open `chase_refs`, 4 `check_code`, 2 `download_dataset`. Blocked: L-000004, L-000031, L-000033, L-000063, L-000066, L-000068 to L-000072, L-000075, L-000090, L-000092, L-000093, L-000099, L-000100, L-000102 (paper access; see `papers/access.csv`).
- Earlier (L-000089) state: before that apply: 25 open and 10 blocked B0 `read_paper` leads, 4 open `chase_refs`, 3 `check_code`, 1 `download_dataset`. Blocked: L-000004, L-000031, L-000033, L-000063, L-000066, L-000068 to L-000072 (all paper access). The `check_code` and `download_dataset` leads wait for the code and dataset agents (Phase 1).

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 done + 3 blocked | 199 | 94 | 48 | 43 | 14 |

No lead with `params.legacy` finished since L-000089, so the tally is unchanged (checked 2026-12-19, L-000129).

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

- Result ids without cards (L-000030, still open): r-0580 to r-0599 use `method/xy-cut-segmentation`, `method/rlsa`, `method/docstrum`, `method/voronoi-segmentation`, `method/whitespace-analysis-breuel`. The cards now are `concept/xy-cut`, `concept/rlsa`, `concept/docstrum`, `concept/voronoi-page-segmentation` and `method/whitespace-cover-branch-and-bound`. Results are never rewritten; the owner should say whether method cards with the row slugs are wanted, or whether `method/whitespace-analysis-breuel` is the same as `method/whitespace-cover-branch-and-bound` (an alias would then be added).
- New metric slugs without cards in merged rows: `metric/f-measure`, `metric/success-rate`, `metric/iou`, `metric/unstated` (survey Table 4, r-0913 to r-0931), and three free-text metrics marked "(no metric card)" (r-0932, r-1010, r-1011). Units `count` and `seconds` (r-0932, r-1010, r-1011) are outside the pct/fraction pair of HANDOVER 6.4; r-1010 and r-1011 hold the values "<1" and "<8".
- `dataset/icdar2007-page-segmentation-competition` (27 rows) has no card; `dataset/icdar2009-page-segmentation-competition` vs `dataset/prima-lad`: the 2009 PSC says its set was selected from the PRImA dataset, but the card relation (subset) is not written down yet.
- PRImA dataset size and licence: the 2009 paper gives 1240 images, the 2019 survey 305 pages, `resources/storage.csv` 478 TIFF pages in the owner's copy with the note "Personal research only". The card records no licence: the source of that note is needed (rule 7.5).
- `dataset/prima-layout` is linked from `paper/arxiv-2509.12965` (B3) as "PrimaLayout" and listed as an alias on `dataset/prima-lad`. Not merged: that report may mean a model trained on PRImA rather than the dataset. The B3 curator should check.
- `concept/whitespace-analysis` and `concept/page-xml` failed one line each in verification (venue not on the preprint; "LNCS" not in the cited reference); fixed, left `found` for a re-check.
- `concept/whitespace-analysis` and `concept/page-xml` are still waiting for that re-check.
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

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | 3 (9 of the 14 leads accepted in L-000129 are hop 3; their children must be dropped) |
| Papers carded | ≤ 150 | 24 (16%) |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 3.1 GB (PRImA, owner download, measured, `resources/storage.csv`) |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | 0 h (E-B0-01 to E-B0-04 ran on CPU, tier T0) |

If every open, blocked and newly accepted `read_paper` lead is carded: 24 + 44 + 17 + 13 = 98 papers, 65% of the limit. After the L-000129 apply 8 `chase_refs` leads are open (7 + L-000094-1), able to add up to 120 proposals (15 each). Together that passes the 80% mark (120 papers). L-000129 dropped one chase for this reason; the next curator should accept chase output selectively and drop hop-4 and priority-3 items first.
