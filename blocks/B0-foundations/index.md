# B0 Foundations — index

**Status:** in progress (9 papers carded, 31 cards; experiments E-B0-01 to E-B0-04 done) · **Scheduled:** Phase 0 (Dec 2026) · **Maintained by:** curator · **Last curated:** 2026-12-19 (L-000061)

## Scope

- Covers: Physical vs logical layout; XY-cut, RLSA, Docstrum, Voronoi, whitespace analysis; PAGE-XML and ALTO; vector-text vs scanned PDFs
- Datasets to start from: PRImA Layout Analysis Dataset
- Metrics: Region overlap, PRImA scores
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

From `python3 scripts/check_cards.py --block B0` on 2026-12-19: 31 cards, all pass.

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 9 | 8 | 1 | 0 | 0 |
| dataset | 4 | 3 | 1 | 0 | 0 |
| method | 5 | 5 | 0 | 0 | 0 |
| concept | 10 | 10 | 0 | 0 | 0 |
| metric | 3 | 2 | 1 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |

- paper: `paper/arxiv-2410.21169`, `paper/doi-10-1007-3-540-45869-7-23`, `paper/doi-10-1109-icdar-1995-602059`, `paper/doi-10-1109-icdar-2003-1227629`, `paper/doi-10-1109-icdar-2009-271` (verified), `paper/doi-10-1109-icdar-2009-275`, `paper/doi-10-1109-icdar-2011-282`, `paper/doi-10-1145-3355610`, `paper/s2-59683040`
- dataset: `dataset/icdar2009-page-segmentation-competition`, `dataset/prima-lad` (verified), `dataset/uw-i`, `dataset/uw-iii`
- method: `method/constrained-line-finding`, `method/dice`, `method/fraunhofer-newspaper-segmenter`, `method/oriented-whitespace-rectangles`, `method/whitespace-cover-branch-and-bound`
- concept: `concept/docstrum`, `concept/document-layout-types`, `concept/document-parsing`, `concept/layout-analysis-strategy`, `concept/page-xml`, `concept/physical-and-logical-layout`, `concept/rlsa`, `concept/voronoi-page-segmentation`, `concept/whitespace-analysis`, `concept/xy-cut`
- metric: `metric/frequency-weighted-iou`, `metric/match-table-f-measure`, `metric/prima-measure` (verified)
- code: none yet (three `check_code` leads wait for the code agent)

Verification so far: 5 cards checked in L-000061; 3 verified, 2 fixed and left `found` (`concept/whitespace-analysis`, `concept/page-xml`). Details in `logs/curator/L-000061.md`.

## Coverage (datasets × methods)

From `results/results.csv` on 2026-12-19 (r-0001 to r-1011). B0 datasets plus the classical methods on other sets.

| Dataset | Method | Reported rows | Reproduced rows | Row ids |
| --- | --- | ---: | ---: | --- |
| dataset/prima-lad | method/xy-cut-segmentation (no card) | 0 | 4 | r-0580, r-0581, r-0590, r-0591 |
| dataset/prima-lad | method/rlsa (no card; see concept/rlsa) | 0 | 4 | r-0582, r-0583, r-0592, r-0593 |
| dataset/prima-lad | method/docstrum (no card; see concept/docstrum) | 0 | 4 | r-0584, r-0585, r-0594, r-0595 |
| dataset/prima-lad | method/voronoi-segmentation (no card) | 0 | 4 | r-0586, r-0587, r-0596, r-0597 |
| dataset/prima-lad | method/whitespace-analysis-breuel (no card) | 0 | 4 | r-0588, r-0589, r-0598, r-0599 |
| dataset/prima-lad | method/doclayout-yolo (B2 card) | 2 | 0 | r-0032, r-0033 |
| dataset/prima-lad | three unnamed methods, survey Table 4 (secondary) | 3 | 0 | r-0917, r-0922, r-0923 |
| dataset/icdar2009-page-segmentation-competition | method/dice | 9 | 0 | r-0937 to r-0939, r-0955 to r-0958, r-0971, r-0972 |
| dataset/icdar2009-page-segmentation-competition | method/fraunhofer-newspaper-segmenter | 9 | 0 | r-0940 to r-0942, r-0959 to r-0962, r-0973, r-0974 |
| dataset/icdar2009-page-segmentation-competition | method/regim-enis-page-segmentation (no card) | 9 | 0 | r-0943 to r-0945, r-0963 to r-0966, r-0975, r-0976 |
| dataset/icdar2009-page-segmentation-competition | method/tesseract-tab-stop-layout (no card) | 9 | 0 | r-0946 to r-0948, r-0967 to r-0970, r-0977, r-0978 |
| dataset/icdar2009-page-segmentation-competition | method/abbyy-finereader-engine-8-1 (no card) | 5 | 0 | r-0949 to r-0951, r-0979, r-0980 |
| dataset/icdar2009-page-segmentation-competition | method/ocropus-0-3-1 (no card) | 5 | 0 | r-0952 to r-0954, r-0981, r-0982 |
| dataset/icdar2009-page-segmentation-competition | method/abbyy-finereader-engine-9 (no card) | 4 | 0 | r-0933 to r-0936 |
| dataset/icdar2007-page-segmentation-competition (no card) | 9 methods (4 ICDAR2009 entries, 2 commercial/open engines, 3 ICDAR2007 entries) | 27 | 0 | r-0983 to r-1009 |
| dataset/uw-iii | method/whitespace-cover-branch-and-bound | 1 | 0 | r-0932 |
| dataset/uw-iii | method/oriented-whitespace-rectangles | 2 | 0 | r-1010, r-1011 |
| dataset/uw-iii | method/voronoi-plus-plus, one unnamed method (survey, secondary) | 2 | 0 | r-0929, r-0930 |
| dataset/uw-i | unnamed Ha 1995 bounding-box projection (survey, secondary) | 1 | 0 | r-0931 |
| dataset/read-bad | method/docstrum, method/rlsa (B3 experiment) | 0 | 6 | r-0780, r-0781, r-0783, r-0784, r-0786, r-0787 |

- Reported and reproduced rows never share a protocol here: E-B0-02 (r-0580 to r-0599) uses our own scorer (object F1 at region IoU 0.5, pixel F1), not the PRImA tool, on the PRImA dataset; the reported PRImA-measure rows are on the ICDAR2009/2007 competition sets. Nothing to compare yet.
- No reported row exists for a classical method on PRImA with the PRImA measure: still nothing to reproduce against.
- E-B0-01, E-B0-03 and E-B0-04 (probe set) wrote no result rows: no ground truth on the probe set.
- Disagreements > 1 point on the same method, dataset, split and conditions: none. Rows within one source differ only by region type, profile or weighting. Survey rows that repeat primary rows agree (r-0901/r-0001, r-0904/r-0002, r-0909 to r-0912 / r-0067 to r-0070, MinerU2.5 survey rows / r-0008, r-0009).

## Leads

- Seeds (HANDOVER section 12): L-000001, L-000002, L-000003, L-000007 done; L-000005, L-000006 open; L-000004 (Docstrum) blocked, `needs-owner`.
- Curated 2026-12-19 (L-000030): 30 legacy proposals, 27 accepted, 3 dead. Of those, L-000032 and L-000034 to L-000038 are done; L-000031 (six-algorithm benchmark) and L-000033 (Kise Voronoi) are blocked, `needs-owner`.
- Curated 2026-12-19 (L-000061, `leads/curated/L-000061.jsonl`): 27 proposals from the B0 scout and chaser leads, 27 accepted (3 at priority 1, 14 at 2, 10 at 3), 0 dead. 21 `read_paper`, 5 `chase_refs`, 1 `download_dataset`. Applied by `scripts/orchestrate.py apply`.
- Open in the queue before this apply: 18 `read_paper` and 3 `check_code` B0 leads. The `check_code` and `download_dataset` leads wait for the code and dataset agents (Phase 1).

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 7 done + 3 blocked | 152 | 70 | 34 | 34 | 14 |

| Lead | Status | Claims | agree | disagree | not in source | unreachable |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| L-000003 (Nagy & Seth 1984) | done | 13 | 2 | 5 | 5 | 1 |
| L-000032 (PRImA dataset 2009) | done | 17 | 7 | 6 | 4 | 0 |
| L-000034 (Breuel 2002) | done | 17 | 10 | 2 | 5 | 0 |
| L-000035 (Clausner 2011) | done | 16 | 7 | 4 | 5 | 0 |
| L-000036 (Ha et al. 1995) | done | 19 | 6 | 7 | 6 | 0 |
| L-000037 (ICDAR2009 PSC) | done | 22 | 15 | 3 | 4 | 0 |
| L-000038 (Breuel 2003) | done | 20 | 11 | 4 | 5 | 0 |
| L-000004 (Docstrum) | blocked | 9 | 5 | 1 | 0 | 3 |
| L-000031 (six-algorithm benchmark) | blocked | 10 | 3 | 1 | 0 | 6 |
| L-000033 (Kise Voronoi) | blocked | 9 | 4 | 1 | 0 | 4 |

- Tallied from the "Legacy check" tables in `logs/scout/<lead>.md`; qualified verdicts (e.g. "agree (partly)", "disagree (winner)") are counted under their first word.
- On the 138 claims with a reachable source, legacy agrees on 70 (51%); 34 disagree and 34 are not in the primary source.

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
- L-000004 (Docstrum, DOI 10.1109/34.244677), L-000031 and L-000033 need the owner to provide the papers.

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | 2 (accepted leads up to hop 2; L-000037-1 chase will create hop 3) |
| Papers carded | ≤ 150 | 9 (6%) |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 3.1 GB (PRImA, owner download, measured, `resources/storage.csv`) |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | 0 h (E-B0-01 to E-B0-04 ran on CPU, tier T0) |

If every open and newly accepted `read_paper` lead is carded: 9 + 18 + 21 = 48 papers, 32% of the limit. The 5 accepted `chase_refs` leads can add up to 75 more proposals (15 each), which would pass the 80% mark (120 papers) only if nearly all are accepted.
