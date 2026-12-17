# Notes — E-B5-02: TEDS vs GriTS on the E-B5-01 predictions (20,000 PubTables-1M test tables)

## Result

Means (same 20,000 tables, same predicted and GT cells, same cell text):

| Tables | TEDS | TEDS-Struct | GriTS_Top | GriTS_Con | GriTS_Loc | AccCon |
| --- | --- | --- | --- | --- | --- | --- |
| simple (9,480) | 0.9909 | 0.9923 | 0.9949 | 0.9939 | 0.9922 | 0.9535 |
| complex (10,520) | 0.9648 | 0.9676 | 0.9765 | 0.9778 | 0.9675 | 0.7163 |
| all (20,000) | 0.9772 | 0.9793 | 0.9853 | 0.9854 | 0.9792 | 0.8287 |

Per-table agreement (all 20,000 tables; 95% bootstrap CI):

| Pair | Spearman | Kendall tau-b | Pearson | Without tables perfect on both (Spearman / Kendall, n) |
| --- | --- | --- | --- | --- |
| TEDS vs GriTS_Con | 0.971 [0.967, 0.975] | 0.950 [0.940, 0.959] | 0.954 | 0.880 / 0.737 (3,611) |
| TEDS-Struct vs GriTS_Top | 0.976 [0.972, 0.979] | 0.956 [0.948, 0.965] | 0.961 | 0.893 / 0.752 (3,550) |
| TEDS vs GriTS_Top | 0.968 | 0.947 | 0.956 | 0.882 / 0.737 |
| TEDS vs GriTS_Loc | 0.950 | 0.920 | 0.937 | 0.841 / 0.686 |
| (reference) TEDS vs TEDS-Struct | 0.992 | 0.985 | 0.987 | 0.972 / 0.922 |
| (reference) GriTS_Top vs GriTS_Con | 0.983 | 0.965 | 0.957 | 0.907 / 0.785 |

## Findings

1. **Strong rank agreement, inflated by the ceiling.** ~82% of tables are perfect under both metrics
   (TEDS = 1 for 81.9%, GriTS_Con = 1 for 82.9%). Over all tables Spearman is 0.97–0.98; on the 3,6k tables
   where at least one metric is below 1, Spearman falls to 0.88 (content) / 0.89 (topology) and Kendall to
   0.74 / 0.75. On simple tables alone the imperfect-table correlation is lower (Spearman ~0.79–0.80).
2. **TEDS is systematically harsher, never more lenient on perfection.** Mean TEDS is 0.008 below
   GriTS_Con (TEDS-Struct 0.006 below GriTS_Top). 186 tables have GriTS_Con = 1 but TEDS < 1 (down to 0.73),
   148 have GriTS_Top = 1 but TEDS-Struct < 1; the converse never happens (0 tables). GriTS_Con exceeds TEDS
   by > 0.05 on 1,171 tables, TEDS exceeds GriTS_Con by > 0.05 on 26.
3. **Main cause of disagreement: column-header (functional-analysis) errors.** TEDS puts header rows in
   `<thead>`; GriTS ignores headers. 144 of the 148 "GriTS_Top perfect, TEDS-Struct not" tables (and 144 of the
   186 for content) have a different number of header rows in prediction and GT. On the 414 tables with the
   right grid shape but a wrong header-row count, TEDS is 0.829 vs GriTS_Con 0.927 (TEDS-Struct 0.835 vs
   GriTS_Top 0.920). The 579 header-mismatch tables (2.9%) carry 33% of the total TEDS-below-GriTS_Con gap.
   Example: `PMC6111317_table_0` (2x4 grid, both shapes right, header rows GT 2 / pred 1): TEDS 0.250,
   GriTS_Con 0.676.
4. **Missing or extra rows/columns cost TEDS more than GriTS.** Grid shape wrong in rows only (922 tables):
   TEDS 0.810 vs GriTS_Con 0.870; columns only (170): 0.805 vs 0.864. With exactly one row off (621 tables) the
   mean loss is 0.095 for TEDS-Struct vs 0.068 for GriTS_Top (ratio 1.40); one column off (151): 0.163 vs 0.122
   (ratio 1.33). Both metrics charge more for a column error than a row error here (tables have fewer columns
   than rows, so a column holds more cells); the TEDS/GriTS ratio is similar for rows and columns on these real
   errors. Example: `PMC3485977_table_0` (GT 9x10, pred 5x10, 35 spanning cells): TEDS 0.293, GriTS_Con 0.692.
5. **Where TEDS is higher than GriTS.** Rare (26 tables > 0.05) and content-driven: same topology
   (TEDS-Struct = GriTS_Top = 1) but cell text slotted differently, which TEDS scores with character
   Levenshtein inside each `td` and GriTS_Con with per-cell LCS similarity in a 2D alignment, e.g.
   `PMC5087559_table_0` (5x2): TEDS 0.563, GriTS_Con 0.337; `PMC4737242_table_0` (2x2): 0.775 vs 0.588.
   Topology cases where TEDS-Struct > GriTS_Top involve many merged/split rows, e.g. `PMC4652684_table_2`
   (GT 14x8, pred 4x8): TEDS-Struct 0.471, GriTS_Top 0.257 (likely because the tree edit can re-match whole `tr` nodes,
   while GriTS aligns the grids cell by cell; not verified table by table).
6. **Model ranking is unchanged by the metric at this level**: simple > complex under every metric, and the
   complex-vs-simple gap is 0.026 for TEDS vs 0.016 for GriTS_Con (TEDS separates them more, partly through
   header errors, which are more common in complex tables).

## Comparison with the papers

- **PubTables-1M paper (arXiv 2110.00061v3):** no TEDS anywhere; TSR is reported with AccCon, GriTS and AdjCon
  (Table 4). Nothing to compare directly.
- **GriTS paper (arXiv 2203.12555v3), Sec. 2 / Tab. 1:** TEDS evaluates "content & function" (it includes
  header, i.e. functional analysis), GriTS only structure. Finding 3 is that effect measured on real
  predictions: header-row errors are the largest single source of TEDS–GriTS disagreement (33% of the gap from
  2.9% of tables).
- **GriTS paper Sec. 4, Fig. 3–4:** on synthetic corruptions of 44,381 PubTables-1M test tables without spanning
  cells, TEDS_Con (headers removed) responds differently to missing rows than to missing columns, GriTS does not.
  On real TATR errors (finding 4) both metrics penalise one missing/extra column more than one row, and the
  TEDS/GriTS loss ratio is close for rows (1.40) and columns (1.33); real errors are not the controlled
  "half the rows vs half the columns" setting, so this neither confirms nor refutes the paper's asymmetry. A
  direct check would rescore with headers removed (TEDS_Con) and synthetic deletions; not done here.
- The GriTS paper reports no per-table correlation between TEDS and GriTS; the rank correlations above are new.

## Setting

- Predictions: E-B5-01 structure run (`structure-part-*.jsonl`), the 20,000 tables of its seeded GriTS subset;
  GriTS values are TATR's own (`src/grits.py` via `src/eval.py`).
- TEDS: PubTabNet `src/metric.py` @ `8ffde90` unchanged (`TEDS(structure_only=False/True)`), apted 1.0.3,
  Distance 0.1.3, lxml 6.2.1. HTML from `teds_vs_grits.py cells_to_html` (thead = column-header rows, td with
  colspan/rowspan, escaped text). No empty predictions or empty GT tables in the subset.
- CPU only, 8 processes; 5,364 s wall (42,770 CPU-s, ~2.1 s per table).
- `analyze.py`: scipy spearmanr / kendalltau (tau-b) / pearsonr; bootstrap 1,000 resamples (Kendall: 200
  resamples of 5,000 tables), seed 0.

## Files

`metrics.json` (all pairs for all/simple/complex, disagreement counts, error types, top examples), `table.md`,
`log.txt`, `command.txt`, `env.txt`, `config.yaml`. Per-table scores (`per_table.jsonl`) are in Drive
`experiments/E-B5-02/E-B5-02-outputs.tar.zst`.
