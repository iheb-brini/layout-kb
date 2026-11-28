# B0 Foundations — index

**Status:** not started · **Scheduled:** Phase 0 (Dec 2026) · **Maintained by:** curator (this first version was written by `scripts/setup_repo.py`)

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

No result rows yet. One line per dataset × method pair: reported rows, reproduced rows.

## Leads

- Seed leads in HANDOVER section 12: 7 (L-000001, L-000002, L-000003, L-000004, L-000005, L-000006, L-000007)
- Legacy leads staged in `legacy/leads/B0/`: 30 (27 `read_paper`, 3 `check_code`)
- They come from 12 old cards and 31 reference-list entries; 4 more old cards are attached to seed leads as hints.
- Released to `leads/inbox/` on 2026-11-28 (30 files).
- Legacy documents that bear on this block as a whole (hints only, HANDOVER rule 7.11): `legacy/docs/02_classical_methods/layout_analysis_methods.md`, `legacy/docs/02_classical_methods/competitions_2003_2013.md`, `legacy/docs/02_classical_methods/tools_and_repos.md`

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 |

## Open questions

Old items with no lead, for the owner to decide (`legacy/mapping.csv`, action `hold`):

- PRImA Tools (Aletheia + PAGE Libraries) (`legacy/library/topics/02_layout_analysis/tools/prima-tools.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | 0 |
| Papers carded | ≤ 150 | 0 |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 0 GB |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | 0 h |
