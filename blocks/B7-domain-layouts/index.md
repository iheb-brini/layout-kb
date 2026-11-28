# B7 Domain layouts — index

**Status:** not started · **Scheduled:** Phase 3 (Jul-Sep 2027) · **Maintained by:** curator (this first version was written by `scripts/setup_repo.py`)

## Scope

- Covers: Engineering drawings; handwritten/historical pages
- Datasets to start from: Public drawing and historical-page datasets
- Metrics: Per-class AP, task F1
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
- Legacy leads staged in `legacy/leads/B7/`: 18 (16 `read_paper`, 2 `check_code`)
- They come from 19 old cards and 0 reference-list entries; 0 more old cards are attached to seed leads as hints.
- Release when the block opens: `python scripts/legacy.py release B7`
- Legacy documents that bear on this block as a whole (hints only, HANDOVER rule 7.11): `legacy/docs/01_original_prompt/complex_historical_datasets.md`, `legacy/docs/01_original_prompt/layout_analysis_datasets.md`, `legacy/docs/01_original_prompt/missing_script_datasets.md`

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 |

## Open questions

Old items with no lead, for the owner to decide (`legacy/mapping.csv`, action `hold`):

- eScriptorium (`legacy/library/topics/07_htr_ocr/tools/escriptorium.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)
- OCR-D (`legacy/library/topics/07_htr_ocr/tools/ocr-d.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)
- Transkribus (`legacy/library/topics/07_htr_ocr/tools/transkribus.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | 0 |
| Papers carded | ≤ 150 | 0 |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 0 GB |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | 0 h |
