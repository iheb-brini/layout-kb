# E-B5-02 — TEDS vs GriTS on the same Table Transformer predictions (PubTables-1M test)

> **Budget.** CPU only, 8 processes, after E-B5-01. Approved for the DGX on 2026-12-17 (owner, batch 2).
> TEDS (full + structure-only) cost 2.1 CPU-s per table on the DGX (20,000 tables: 5,364 s wall with 8
> processes; smoke: 200 tables, 137 s with 4 processes).

## Question

On the same predictions (E-B5-01: released TATR v1.0 on PubTables-1M test), how well do TEDS and GriTS agree per
table (Spearman, Kendall), and where and why do they disagree? How does this compare with the GriTS paper's own
TEDS-vs-GriTS discussion?

## Running

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
bash "$KB_ROOT/experiments/E-B5-02/run.sh"     # needs the E-B5-01 structure run (structure-part-*.jsonl)
```

`run.sh` clones PubTabNet at the pinned commit, installs `apted`, `Distance`, `lxml` into the E-B5-01 venv,
runs `teds_vs_grits.py` (TEDS per table) and `analyze.py` (correlations, disagreements). `SUBSET=N` scores a
seeded random subset; `POOL` sets the number of processes (default 8).

## Files

| File | Purpose |
| --- | --- |
| `teds_vs_grits.py` | Cells to HTML (same function for GT and prediction), TEDS and TEDS-Struct with the reference `TEDS` class, per-table record with TATR's GriTS values and grid shapes. |
| `analyze.py` | Means; Spearman / Kendall tau-b / Pearson for each metric pair (all, simple, complex; and without the tables that are perfect on both); bootstrap CIs; error types; largest disagreements (ids only). |
| `run.sh` | Setup + both scripts; writes the run folder. |

## Sources

| Item | Value | Where read (2026-12-17) |
| --- | --- | --- |
| TEDS | Zhong, ShafieiBavani, Jimeno Yepes, "Image-based table recognition: data, model, and evaluation", ECCV 2020 (arXiv 1911.10683). Reference code `ibm-aur-nlp/PubTabNet` `src/metric.py` (class `TEDS`, `structure_only` flag for TEDS-Struct) @ `8ffde9024bd331f5a61c3c549fdf30dd3c3e43a5`, Apache-2.0 | https://github.com/ibm-aur-nlp/PubTabNet |
| TEDS requirements | `apted`, `distance`, `lxml`, `tqdm` (`src/requirements.txt`); installed apted 1.0.3, Distance 0.1.3, lxml 6.2.1 | same |
| GriTS | TATR `src/grits.py` @ `16d124f`; per-table values produced in E-B5-01 by `src/eval.py eval_tsr_sample` | E-B5-01 README |
| GriTS paper | Smock, Pesala, Abraham, "GriTS: Grid table similarity metric for table structure recognition", ICDAR 2023, arXiv 2203.12555v3: Tab. 1 and Sec. 2 (TEDS evaluates content and function, tree of HTML tags); Sec. 4, Fig. 3 and Fig. 4 (TEDS_Con, i.e. TEDS with header information removed, responds differently to missing rows than to missing columns; GriTS does not); 44,381 PubTables-1M test tables without spanning cells, synthetic corruptions of the GT | https://arxiv.org/abs/2203.12555v3, pp. 3-5, 10-12 |
| PubTables-1M paper | arXiv 2110.00061v3 does not use or discuss TEDS (no occurrence of "TEDS"; TSR metrics are AccCon, GriTS and AdjCon) | paper text |

## Method

- **Same predictions, same text.** GT and predicted cells are the ones `src/eval.py` builds (E-B5-01
  `structure-part-*.jsonl`): cell text is slotted from the PubTables-1M table words for both, so TEDS and
  GriTS_Con see identical strings. Only the tables E-B5-01 scored with GriTS are used (its fixed random subset).
- **HTML.** `cells_to_html`: rows that contain a column-header cell go to `<thead>`, the others to `<tbody>`;
  each cell is one `<td>` at its first row, ordered by first column, with `colspan` / `rowspan` when it spans;
  text HTML-escaped. This mirrors PubTabNet's HTML (all cells are `td`, header rows in `thead`). Projected row
  headers are ordinary full-width `td` cells.
- **TEDS vs TEDS-Struct.** `TEDS(structure_only=False)` compares cell text with normalised Levenshtein distance;
  `structure_only=True` compares tags, colspan and rowspan only. Both still see `thead` vs `tbody`, i.e. TATR's
  column-header (functional analysis) prediction, which GriTS ignores.
- **Empty prediction.** `TEDS.evaluate` returns 0.0 when the predicted HTML is empty (reference behaviour); TATR
  produced no cells for such a table, and GriTS also gives 0 there.
- **Pairs.** Main pairs: TEDS vs GriTS_Con (both content-aware) and TEDS-Struct vs GriTS_Top (both topology).
  Spearman and Kendall tau-b (ties at 1.0 are frequent) from `scipy.stats`; 95% CIs from table bootstrap.

## Outputs

Run folder `runs/20261217-experimenter-teds-vs-grits-pubtables`. Per-table scores (`per_table.jsonl`) go to
Drive `experiments/E-B5-02/E-B5-02-outputs.tar.zst` and are deleted locally.
