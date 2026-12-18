# B0 Foundations — index

**Status:** in progress (seed papers not yet carded; experiments E-B0-01 to E-B0-04 done) · **Scheduled:** Phase 0 (Dec 2026) · **Maintained by:** curator · **Last curated:** 2026-12-19 (L-000030)

## Scope

- Covers: Physical vs logical layout; XY-cut, RLSA, Docstrum, Voronoi, whitespace analysis; PAGE-XML and ALTO; vector-text vs scanned PDFs
- Datasets to start from: PRImA Layout Analysis Dataset
- Metrics: Region overlap, PRImA scores
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 0 | 0 | 0 | 0 | 0 |
| dataset | 0 | 0 | 0 | 0 | 0 |
| method | 0 | 0 | 0 | 0 | 0 |
| concept | 0 | 0 | 0 | 0 | 0 |
| metric | 0 | 0 | 0 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |

## Coverage (datasets × methods)

From `results/results.csv` on 2026-12-19. No B0 card exists yet, so the method and dataset ids below have no card behind them (the `card` column of r-0580 to r-0599 is empty).

| Dataset | Method | Reported rows | Reproduced rows | Row ids |
| --- | --- | ---: | ---: | --- |
| dataset/prima-lad | method/xy-cut-segmentation | 0 | 4 | r-0580, r-0581, r-0590, r-0591 |
| dataset/prima-lad | method/rlsa | 0 | 4 | r-0582, r-0583, r-0592, r-0593 |
| dataset/prima-lad | method/docstrum | 0 | 4 | r-0584, r-0585, r-0594, r-0595 |
| dataset/prima-lad | method/voronoi-segmentation | 0 | 4 | r-0586, r-0587, r-0596, r-0597 |
| dataset/prima-lad | method/whitespace-analysis-breuel | 0 | 4 | r-0588, r-0589, r-0598, r-0599 |
| dataset/prima-lad | method/doclayout-yolo (B2 card) | 2 | 0 | r-0032, r-0033 |
| dataset/read-bad | method/docstrum (B3 experiment) | 0 | 3 | r-0780, r-0783, r-0786 |

- The reproduced PRImA rows (E-B0-02) use our own scorer (object F1 at region IoU 0.5, pixel F1), not the PRImA evaluation tool, and are not comparable with the reported mAP rows.
- No reported row exists for any classical method on PRImA: nothing to reproduce against yet.
- E-B0-01, E-B0-03 and E-B0-04 (probe set) wrote no result rows: no ground truth on the probe set.
- Disagreements > 1 point on the same method, dataset, split and conditions: none (r-0032/r-0033 differ in backbone).

## Leads

- Seed leads in HANDOVER section 12: 7 (L-000001, L-000002, L-000003, L-000004, L-000005, L-000006, L-000007)
- Legacy leads staged in `legacy/leads/B0/`: 30 (27 `read_paper`, 3 `check_code`)
- They come from 12 old cards and 31 reference-list entries; 4 more old cards are attached to seed leads as hints.
- Released to `leads/inbox/` on 2026-11-28 (30 files).
- Legacy documents that bear on this block as a whole (hints only, HANDOVER rule 7.11): `legacy/docs/02_classical_methods/layout_analysis_methods.md`, `legacy/docs/02_classical_methods/competitions_2003_2013.md`, `legacy/docs/02_classical_methods/tools_and_repos.md`

## Leads

- Curated 2026-12-19 (L-000030, `leads/curated/L-000030.jsonl`): 30 legacy proposals, 27 accepted (5 at priority 1, 7 at 2, 15 at 3), 3 dead (1 duplicate, 2 out of scope). Applied to the queue by `scripts/orchestrate.py apply`.
- Seeds: L-000001, L-000002, L-000003, L-000005, L-000006, L-000007 open; L-000004 (Docstrum, O'Gorman 1993) blocked, paper paywalled, `needs-owner`.
- The three `check_code` leads (Tesseract, OCRopus, Gamera) wait for the code agent (Phase 1, HANDOVER 14.5); their probe run exists (E-B0-03).

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | 5 | 1 | 0 | 0 |

- The 6 claims come from L-000004 (blocked, metadata only, checked against Crossref): title, author, year, venue, volume/pages agree; the legacy DOI 10.1109/34.244675 disagrees (Crossref: 10.1109/34.244677). Content claims wait for the full text.
- `params.covers` with no card yet: all of them (no lead with hints has finished). Listed again once leads close.

## Open questions

Old items with no lead, for the owner to decide (`legacy/mapping.csv`, action `hold`):

- PRImA Tools (Aletheia + PAGE Libraries) (`legacy/library/topics/02_layout_analysis/tools/prima-tools.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)

Raised by the curator (L-000030):

- Results r-0580 to r-0599 (E-B0-02) and the E-B0-01 implementations refer to method/xy-cut-segmentation, method/rlsa, method/docstrum, method/voronoi-segmentation, method/whitespace-analysis-breuel and dataset/prima-lad, none of which has a card. The E-B0-01 notes say only Voronoi was checked against its paper; the other methods' parameters are unverified until the seed papers are carded.
- Slug check for when the cards are written: the rows use `method/xy-cut-segmentation`, `method/voronoi-segmentation`, `method/whitespace-analysis-breuel`, `dataset/prima-lad`; HANDOVER 6.1 examples use `concept/xy-cut`. The scout and curator should pick one id per thing and keep the row ids in line.
- L-000004 (Docstrum) needs the owner to provide the paper (DOI 10.1109/34.244677, key `the-document-spectrum-for-page-layout-analysis`).
- No B0 card exists, so no verification sample was possible in this run.

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | 1 (legacy proposals, hop 1) |
| Papers carded | ≤ 150 | 0 |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 3.1 GB (PRImA, owner download, measured, `resources/storage.csv`) |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | 0 h (E-B0-01 to E-B0-04 ran on CPU, tier T0) |

Accepted leads if all are carded: 6 open seeds + 24 accepted `read_paper` leads = 30 papers, 20% of the 150 limit.
