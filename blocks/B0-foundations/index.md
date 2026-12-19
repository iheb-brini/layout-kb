# B0 Foundations — index

**Status:** in progress (16 papers carded, 47 cards, 8 verified; experiments E-B0-01 to E-B0-04 done) · **Scheduled:** Phase 0 (Dec 2026) · **Maintained by:** curator · **Last curated:** 2026-12-19 (L-000089)

## Scope

- Covers: Physical vs logical layout; XY-cut, RLSA, Docstrum, Voronoi, whitespace analysis; PAGE-XML and ALTO; vector-text vs scanned PDFs
- Datasets to start from: PRImA Layout Analysis Dataset
- Metrics: Region overlap, PRImA scores
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

From `python3 scripts/check_cards.py --block B0` on 2026-12-19 (L-000089): 47 cards, all pass.

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 16 | 15 | 1 | 0 | 0 |
| dataset | 5 | 3 | 2 | 0 | 0 |
| method | 11 | 11 | 0 | 0 | 0 |
| concept | 11 | 7 | 4 | 0 | 0 |
| metric | 4 | 3 | 1 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |

- paper: `paper/arxiv-2410.21169`, `paper/doi-10-1007-3-540-45869-7-23`, `paper/doi-10-1109-34-221173`, `paper/doi-10-1109-icdar-1995-602059`, `paper/doi-10-1109-icdar-2003-1227629`, `paper/doi-10-1109-icdar-2003-1227750`, `paper/doi-10-1109-icdar-2007-4377117`, `paper/doi-10-1109-icdar-2009-257`, `paper/doi-10-1109-icdar-2009-271` (verified), `paper/doi-10-1109-icdar-2009-275`, `paper/doi-10-1109-icdar-2011-282`, `paper/doi-10-1117-12-476326`, `paper/doi-10-1145-3355610`, `paper/doi-10-5201-ipol-2026-591`, `paper/s2-10885035`, `paper/s2-59683040`
- dataset: `dataset/icdar2003-page-segmentation-competition`, `dataset/icdar2009-page-segmentation-competition`, `dataset/prima-lad` (verified), `dataset/uw-i`, `dataset/uw-iii` (verified)
- method: `method/area-voronoi-segmentation`, `method/constrained-line-finding`, `method/dice`, `method/fraunhofer-newspaper-segmenter`, `method/icdar2003-psc-dan`, `method/icdar2003-psc-isi`, `method/icdar2003-psc-oce`, `method/oriented-whitespace-rectangles`, `method/syntactic-xy-tree-segmentation`, `method/tesseract-tab-stop-layout`, `method/whitespace-cover-branch-and-bound`
- concept: `concept/docstrum` (verified), `concept/document-layout-types`, `concept/document-parsing`, `concept/layout-analysis-strategy` (verified), `concept/page-xml`, `concept/physical-and-logical-layout` (verified), `concept/rlsa` (verified), `concept/skew-estimation`, `concept/voronoi-page-segmentation`, `concept/whitespace-analysis`, `concept/xy-cut`
- metric: `metric/frequency-weighted-iou`, `metric/match-table-f-measure`, `metric/ocr-zoning-cost`, `metric/prima-measure` (verified)
- code: none yet (`check_code` leads wait for the code agent; `code/ipol-2026-591` accepted in L-000089)

Verification so far: 10 cards checked. L-000061: 3 verified, 2 fixed and left `found` (`concept/whitespace-analysis`, `concept/page-xml`). L-000089: 5 verified (`concept/layout-analysis-strategy`, `concept/physical-and-logical-layout`, `concept/docstrum`, `concept/rlsa`, `dataset/uw-iii`); three got location fixes only. Details in `logs/curator/`.

## Coverage (datasets × methods)

From `results/results.csv` on 2026-12-19 (r-0001 to r-1157). B0 datasets plus the classical methods on other sets.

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
| dataset/uw-iii | method/oriented-whitespace-rectangles | 2 | 0 | r-1010, r-1011 |
| dataset/uw-iii | method/voronoi-plus-plus, one unnamed method (survey, secondary) | 2 | 0 | r-0929, r-0930 |
| dataset/uw-i | unnamed Ha 1995 bounding-box projection (survey, secondary) | 1 | 0 | r-0931 |
| private test pages (Krishnamoorthy et al. 1993, no card) | method/syntactic-xy-tree-segmentation | 26 | 0 | r-1127 to r-1152 |
| private page sets (no cards) | 6 logical-structure methods, Mao et al. 2003 survey Table 1 (secondary) | 9 | 0 | r-1118 to r-1126 |
| private page sets (no cards) | Le et al. 1995 (4 classifiers), Tsujimoto & Asada 1992, Cattoni et al. 1998 (secondary) | 5 | 0 | r-1153 to r-1157 |
| dataset/read-bad | method/docstrum, method/rlsa (B3 experiment) | 0 | 6 | r-0780, r-0781, r-0783, r-0784, r-0786, r-0787 |

- Reported and reproduced rows never share a protocol here: E-B0-02 (r-0580 to r-0599) uses our own scorer (object F1 at region IoU 0.5, pixel F1), not the PRImA tool, on the PRImA dataset; the reported PRImA-measure rows are on the ICDAR2009/2007/2003 competition sets. Nothing to compare yet.
- No reported row exists for a classical method on PRImA with the PRImA measure: still nothing to reproduce against.
- E-B0-01, E-B0-03 and E-B0-04 (probe set) wrote no result rows: no ground truth on the probe set.
- Disagreements > 1 point on the same method, dataset, split and conditions: none. L-000089 check: Smith 2009 Table 1 (r-1020 to r-1099) repeats the ICDAR2009 PSC Fig. 6 values for the same four methods on the ICDAR2007 set; matching columns agree within 0.3 (Text and Overall: Tesseract 72.1/72.06, 68.4/68.44; Besus 37.4/37.68, 35.9/35.85; TH1 76.1/76.12, 67.6/67.59; TH2 72.9/72.93, 65.7/65.70). Smith's Noise/Sep/Image columns have no counterpart in the Fig. 6 'Non-text' column. Tsujimoto & Asada 94 of 106 appears twice from two surveys (r-1118, r-1157) with the same value. Earlier checks (L-000061) also found no disagreement.

## Leads

- Seeds (HANDOVER section 12): L-000001, L-000002, L-000003, L-000007 done; L-000005, L-000006 open; L-000004 (Docstrum) blocked, `needs-owner`.
- Curated 2026-12-19 (L-000030): 30 legacy proposals, 27 accepted, 3 dead.
- Curated 2026-12-19 (L-000061): 27 proposals, 27 accepted, 0 dead.
- Curated 2026-12-19 (L-000089, `leads/curated/L-000089.jsonl`): 39 proposals from L-000039, L-000040, L-000041, L-000062, L-000064, L-000065, L-000067 and L-000073; 39 accepted (4 at priority 1, 13 at 2, 22 at 3), 0 dead. 34 `read_paper`, 3 `chase_refs`, 1 `check_code`, 1 `download_dataset`. 9 of them are hop 3, the limit: their children must be dropped.
- In the queue before this apply: 25 open and 10 blocked B0 `read_paper` leads, 4 open `chase_refs`, 3 `check_code`, 1 `download_dataset`. Blocked: L-000004, L-000031, L-000033, L-000063, L-000066, L-000068 to L-000072 (all paper access). The `check_code` and `download_dataset` leads wait for the code and dataset agents (Phase 1).

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 done + 3 blocked | 199 | 94 | 48 | 43 | 14 |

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

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | 3 (9 accepted L-000089 leads are hop 3; the L-000073-1 chase will create more hop-3 leads) |
| Papers carded | ≤ 150 | 16 (11%) |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 3.1 GB (PRImA, owner download, measured, `resources/storage.csv`) |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | 0 h (E-B0-01 to E-B0-04 ran on CPU, tier T0) |

If every open, blocked and newly accepted `read_paper` lead is carded: 16 + 25 + 10 + 34 = 85 papers, 57% of the limit. 7 `chase_refs` leads are open after this apply (4 + 3), able to add up to 105 proposals (15 each). The 80% mark (120 papers) can now be reached: the next curator should accept chase output selectively (priority 3 items first to drop).
