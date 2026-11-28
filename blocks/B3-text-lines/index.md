# B3 Text lines and baselines — index

**Status:** not started · **Scheduled:** Phase 2 (Apr-Jun 2027) · **Maintained by:** curator (this first version was written by `scripts/setup_repo.py`)

## Scope

- Covers: Line/baseline segmentation, historical pages, coupling to HTR
- Datasets to start from: cBAD / READ-BAD, DIVA-HisDB
- Metrics: Baseline P/R/F, pixel IoU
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

No result rows yet. One line per dataset × method pair: reported rows, reproduced rows.

## Leads

- Seed leads in HANDOVER section 12: 0
- Legacy leads staged in `legacy/leads/B3/`: 52 (47 `read_paper`, 5 `check_code`)
- They come from 55 old cards and 19 reference-list entries; 0 more old cards are attached to seed leads as hints.
- Release when the block opens: `python scripts/legacy.py release B3`
- Legacy documents that bear on this block as a whole (hints only, HANDOVER rule 7.11): `legacy/docs/02_classical_methods/text_line_methods.md`, `legacy/docs/01_original_prompt/text_line_detection_2024_2025.md`, `legacy/library/topics/03_text_line_detection/surveys/recent-2024-2025.md`, `legacy/docs/01_original_prompt/comprehensive_literature_review.md`

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 |

## Open questions

Old items with no lead, for the owner to decide (`legacy/mapping.csv`, action `hold`):

- Recent Text Line Segmentation (2024–2025) (`legacy/library/topics/03_text_line_detection/surveys/recent-2024-2025.md`): mini-survey has no card type; its papers are covered by their own leads. Curator may read it as a hint for the block index
- DIVA Tools (`legacy/library/topics/02_layout_analysis/tools/diva-tools.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | 0 |
| Papers carded | ≤ 150 | 0 |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 0 GB |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | 0 h |
