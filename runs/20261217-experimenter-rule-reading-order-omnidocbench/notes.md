# E-B4-01 run notes — rule-based reading order on OmniDocBench v1.5 (2026-12-17)

## What ran

- `experiments/E-B4-01/run.sh` on the DGX: CPU only, one process, 37 s wall time.
- Input: all 1,355 pages of OmniDocBench v1.5. The page images were not used.
- Rules: the E-B4-03 rules `naive`, `xycut` and `columns`, imported unchanged.
- Metrics: E-B4-03 `ro_metrics.py` / `score.py`, plus the OmniDocBench v1.5 toolkit's reading-order convention (`odb_official.py`).
- The protocol (which blocks take part, ties, missing orders, the three views) was fixed in `config.yaml` and the pack README before scoring.
- Data: from Drive `datasets/omnidocbench/omnidocbench.tar.zst`. The stream md5 was `fff12b193b5f33924d1160a1ed79ac62`, matching `UPLOAD.tsv`. `OmniDocBench.json` md5 is `726dd261…`.
- Toolkit: `opendatalab/OmniDocBench` @ `59b103c4` (head of `v1_5` on 2026-12-17).

## Views (see README "Protocol")

| View | Blocks | Pages scored |
| --- | --- | --- |
| `content` (primary) | 22,966 ordered content blocks (no furniture or masks) | 1,305 pages with ≥ 2 blocks |
| `text` | 18,542 toolkit text blocks (text_block, title, code_txt, code_txt_caption, reference) | 1,209 pages with ≥ 2 blocks |
| `official` | the same predictions as `text`, with truncated pieces merged into 17,376 units (1,111 merged) | 1,290 pages with ≥ 1 unit, as the toolkit counts them |

The toolkit cross-check ran the toolkit's own `get_order_paired` with `Levenshtein==0.25.1` on all 3,870 page × rule pairs. The largest difference from `odb_official.py` was 0.0.

Data checks (`data_stats.json`):
- no `ignore=true` blocks;
- no tied orders;
- every null-order block is furniture or a mask;
- 8 `table_mask` blocks that have an order were dropped by the furniture/mask rule;
- 1 page has no ordered block (a lone header);
- no invalid prediction rows.

## Results (macro means over pages)

| Rule | content τ ↑ | content NED ↓ | content exact ↑ | text τ ↑ | text NED ↓ | official Read-Order Edit ↓ |
| --- | --- | --- | --- | --- | --- | --- |
| naive | 0.784 | 0.335 | 0.455 | 0.763 | 0.324 | 0.284 |
| xycut | **0.926** | **0.130** | **0.634** | 0.911 | 0.132 | 0.119 |
| columns | 0.910 | 0.170 | 0.628 | **0.928** | **0.123** | **0.111** |

The breakdowns by data_source, layout and language are in `table.md`.

Paired bootstrap of columns − xycut (1,000 resamples over pages, seed 0):

| Metric | Difference | 95% CI |
| --- | --- | --- |
| content τ | −0.016 | −0.026…−0.006 |
| content NED | +0.041 | +0.027…+0.055 |
| text NED | −0.010 | −0.025…+0.006 |
| official Edit | −0.008 | −0.021…+0.005 |

## Findings

1. **XY-cut is the best rule on all content blocks.** Its τ is 0.926 and its NED 0.130. Column grouping wins only once figures, tables, captions and equations are removed. On the content view, `columns` is significantly worse than `xycut`. On the toolkit's text-only blocks the two tie: both CIs cover 0 (official Edit 0.111 vs 0.119).
2. **The layout type decides the winner.**
   - Single column: every rule is close to perfect (xycut official Edit 0.007).
   - Double column: `columns` 0.049 vs `xycut` 0.339 official Edit (content τ 0.945 vs 0.795).
   - XY-cut cuts horizontal bands first. Side-by-side paragraphs that leave a common horizontal gap are therefore read across both columns. This mechanism is inferred from the rule, not measured page by page.
   - Newspapers and `other_layout` favour `xycut` (newspaper official Edit 0.232 vs 0.395).
3. **The hardest page types:**
   - newspapers (naive official Edit 0.822, best 0.232);
   - exam papers (best 0.184);
   - magazines (best 0.129).
   PPT slides, notes and books are almost solved by any rule (≤ 0.05 for xycut/columns).
4. **Rules on GT boxes are still worse than the best end-to-end parsers.** The best rule scores 0.111 under the toolkit convention with an oracle match. The toolkit README (v1_5, "Comprehensive evaluation … on OmniDocBench (v1.5)") lists Read Order Edit 0.026–0.05 for the top specialised VLMs, for example:
   - PaddleOCR-VL-1.5: 0.042;
   - MinerU2.5: 0.044;
   - PP-StructureV3: 0.073.
   Those parser numbers also include detection and matching errors, so the gap in ordering skill is at least that large. The rules beat older pipeline tools: Marker-1.8.2 0.250, MinerU2-pipeline 0.225, Mathpix 0.165. These are reported numbers, not reproduced here.
5. **Compared with the historical sets (E-B4-03):**
   - OmniDocBench sits between OCR-D-DTA (naive τ 0.886, mostly single column, where naive is best) and TextBite (naive τ 0.369, columns best).
   - The naive order is a weak baseline here (τ 0.784), because 51 % of the pages (687 of 1,355) are not single column.

## Which number is which

| Name | Where | Definition |
| --- | --- | --- |
| `content τ` / `content NED` / `text NED` | `metrics.json` `views.content` / `views.text` | **Our E-B4-03 convention**: NED = Levenshtein on the GT chain / chain length; pages with < 2 blocks are not scored. |
| `official Read-Order Edit` | `metrics.json` `views.official` | **Toolkit convention**: truncated pieces are merged; Levenshtein(sorted GT orders, predicted) / max(len); mean over pages with ≥ 1 unit, one-unit pages counted as 0. |

The official number can be put next to the published parser "Read Order Edit" column. Remember that it is an oracle-match number. A merged truncated unit is placed at the earliest predicted position of its pieces; this is our only adaptation.

## Caveats

- The rule constants (1.6 / 0.3) come from E-B4-03 and were not tuned on OmniDocBench.
- The `content` view includes figures and tables. Their position relative to text (for example, a caption above or below) is an annotation convention, and the rules have no way to learn it.
- `per_page.csv` has one row per page × rule. It holds page ids and attributes only (no text, no images).

## Outputs and clean-up

- The run folder is about 0.7 MB.
- The work files (`$DATA_ROOT/_preds/E-B4-01/…`: prepared boxes, orders, per-page JSONL) were 11 MB, under the 20 MB archive threshold. They were deleted because `run.sh` rebuilds them in under a minute; the per-page scores are kept in `per_page.csv`.
- The extracted `OmniDocBench.json`, the toolkit checkout and the `e-b4-01-check` venv were deleted after the run. The data is on Drive (`ds-omnidocbench`).
