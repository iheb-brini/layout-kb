# B2 Region detection — index

**Status:** not started · **Scheduled:** Phase 1 (Jan-Mar 2027) · **Maintained by:** curator (this first version was written by `scripts/setup_repo.py`)

## Scope

- Covers: CNN and DETR-family detectors, YOLO variants, document backbones (DiT, LayoutLMv3), DocLayout-YOLO, HybriDLA
- Datasets to start from: DocLayNet, M6Doc, D4LA
- Metrics: COCO mAP@[.5:.95]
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
- Legacy leads staged in `legacy/leads/B2/`: 12 (6 `read_paper`, 6 `check_code`)
- They come from 14 old cards and 0 reference-list entries; 0 more old cards are attached to seed leads as hints.
- Release when the block opens: `python scripts/legacy.py release B2`
- Legacy documents that bear on this block as a whole (hints only, HANDOVER rule 7.11): `legacy/docs/01_original_prompt/literature_study.md`

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 |

## Open questions

None recorded yet.

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | 0 |
| Papers carded | ≤ 150 | 0 |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 0 GB |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | 0 h |
