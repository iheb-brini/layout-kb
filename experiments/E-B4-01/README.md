# E-B4-01 — rule-based reading order on OmniDocBench v1.5

This pack is row `E-B4-01` in `resources/experiments.csv` (approved by the owner on 2026-12-17, machine DGX, CPU only).

## Question

The input is an OmniDocBench v1.5 page with its ground-truth (GT) layout blocks. How well do the E-B4-03 rules (`naive`, `xycut`, `columns`) recover the annotated reading order? Because the GT blocks are given, detection and recognition errors are kept out.

The pack reuses E-B4-03 without copying it:
- `experiments/E-B4-03/ro_rules.py` for the rules;
- `ro_metrics.py` and `score.py` for the metrics;
- `ro_data.shuffled` for the leak-guard shuffle.

The only new code reads OmniDocBench and computes the toolkit's own reading-order convention.

## Quick start (DGX, CPU)

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
python scripts/drive_catalog.py get ds-omnidocbench --dest $DATA_ROOT    # -> $DATA_ROOT/omnidocbench/raw/v1_5/OmniDocBench.json
# optional cross-check against the toolkit's own function:
git clone https://github.com/opendatalab/OmniDocBench $DATA_ROOT/_src/odb-toolkit && git -C $DATA_ROOT/_src/odb-toolkit checkout 59b103c4
python3 -m venv $DATA_ROOT/_envs/e-b4-01-check && $DATA_ROOT/_envs/e-b4-01-check/bin/pip install Levenshtein==0.25.1 rapidfuzz==3.9.7
cd $KB_ROOT/experiments/E-B4-01
TOOLKIT_SRC=$DATA_ROOT/_src/odb-toolkit PY_CHECK=$DATA_ROOT/_envs/e-b4-01-check/bin/python bash run.sh
```

Only the 65 MB `OmniDocBench.json` is needed; the page images are not used. Without `TOOLKIT_SRC`/`PY_CHECK` everything runs on the standard library (`/usr/bin/python3`, 3.9+). The full run takes about a minute on one core.

**Outputs**

`runs/<YYYYMMDD>-experimenter-rule-reading-order-omnidocbench/` holds:
- `config.yaml`, `command.txt`, `env.txt`, `log.txt`, `data_stats.json`;
- `metrics.json`: all three views, overall and by `data_source`, `layout` and `language`, with pooled values;
- `table.md`;
- `per_page.csv`: one row per page × rule;
- `notes.md`.

The work files (prepared pages, orders, per-page JSONL) go to `$DATA_ROOT/_preds/E-B4-01/<run-id>/`. They hold boxes and ids only: no text and no images.

## Data

- **OmniDocBench v1.5**: 1,355 pages, HF `opendatalab/OmniDocBench` branch `v1_5` (rev `91fe284b`, as in E-B6-01).
- It is fetched from Drive `datasets/omnidocbench/omnidocbench.tar.zst` (md5 `fff12b19…`).
- Licence: research-only, non-commercial terms (see E-B6-01). No page images go into the repository.
- `OmniDocBench.json` has `layout_dets` per page. Each block has `category_type`, `poly`, `ignore`, `order` and `anno_id`, and sometimes a `merge_list` of sub-blocks. `extra.relation` holds `parent_son` and `truncated` links.
- `page_info.page_attribute` gives:
  - `data_source` (9 page types);
  - `layout` (`single_column`, `double_column`, `three_column`, `1andmore_column`, `other_layout`);
  - `language`;
  - `special_issue`.

What the JSON holds (measured 2026-12-17, before scoring):

| Item | Count |
| --- | --- |
| blocks | 27,376 |
| blocks with `order` = null | 4,402: header 1,573, page_number 922, abandon 674, footer 615, text_mask 481, page_footnote 113, table_mask 18, need_mask 6. All are furniture or masks |
| blocks with `ignore` = true | 0 |
| pages with two blocks sharing an `order` | 0 |
| `order` | starts at 1 on every page. Top-level orders plus `merge_list` sub-orders form exactly 1…N (the sub-blocks use up order numbers, so the top-level orders have gaps on 277 pages) |
| `truncated` relations | 1,166, all between text_block/reference blocks that have an order |
| pages without any ordered block | 1 (`notes_f7f010b7…_5.jpg`, a single header) |

## How the official toolkit scores reading order (v1_5 @ `59b103c4`)

The toolkit is GitHub `opendatalab/OmniDocBench`, branch `v1_5`; this commit is still its head on 2026-12-17. It is the end-to-end evaluation, `configs/end2end.yaml`, `reading_order: Edit_dist`:

1. **Truncated blocks are merged** (`dataset/end2end_dataset.py`, `get_page_elements`): blocks joined by `truncated` relations become one unit. The unit takes the `order` and category of its first member by order. `merge_list` in the JSON is not used.
2. **Only text blocks count** (`process_get_matched_elements`):
   - `gt_mix` takes the text categories, sorted by `order`;
   - it is matched to the parser's Markdown blocks;
   - `filtered_out_ignore` then removes figure/table captions and footnotes, code_algorithm(+caption), header, footer, page_footnote, page_number and equation_caption.
   - What remains is text_block, title, code_txt, code_txt_caption and reference.
   - Display formulas, tables and figures do not take part.
3. **Per-page edit** (`get_order_paired`):
   - `gt = sorted(order of every unit)`;
   - `pred` = the orders of the matched units, sorted by their character position in the parser output;
   - `edit = Levenshtein(gt, pred) / max(len(gt), len(pred))`.
   - Unmatched GT units therefore count as deletions.
   - A unit with `order` 0 or null is dropped (`if item.get('order')`); none occurs in v1.5.
4. **Aggregation** (`metrics/cal_metric.py` `Edit_dist`, `tools/generate_result_tables.ipynb`):
   - the leaderboard's "Read Order Edit" is `ALL_page_avg`, the mean of the page edits over pages with at least one unit (a one-unit page counts with edit 0);
   - per attribute (`metrics/show_result.py` `get_page_split`), it is the mean over the pages of that `data_source`, `layout` or `language`.
5. The `ignore` flag is not read anywhere in v1_5.

## Protocol (fixed before any score was computed)

**Blocks that take part.** A block takes part if all three hold:
- `order` is an int;
- `ignore` is false;
- its category is not furniture or a mask (`abandon`, `header`, `footer`, `page_number`, `page_footnote`, `text_mask`, `table_mask`, `need_mask`).

In v1.5 this drops exactly the null-order blocks, plus 8 `table_mask` blocks that do have an order. `merge_list` children are not separate blocks: the parent is the unit, as in the toolkit.

**Missing orders and ties.**
- A block with no order is not scored and is not given to the rules.
- Blocks that share an `order` would form an unordered group: no GT relation between them, and their group gives no edit-distance chain (E-B4-03 `from_tree`). This case does not occur in v1.5.

**Three views, the same rules and the same metric code:**

| View | Blocks | Truncated pieces | Metric |
| --- | --- | --- | --- |
| `content` (**primary**) | all taking-part blocks: text, titles, figures, tables, captions, footnotes, display equations, code | separate blocks | E-B4-03 Kendall tau, tau distance, edit distance, exact rate |
| `text` | only the toolkit's reading-order categories (text_block, title, code_txt, code_txt_caption, reference) | separate blocks | E-B4-03 metrics |
| `official` | same blocks and the **same predictions** as `text` | merged into units | toolkit "Read Order Edit" (step 3–4 above) |

- The rules see only the blocks of their view.
- For `official` a merged unit is placed at the **earliest** predicted position of its members. This is our only adaptation: a parser emits a merged paragraph once.
- The match is an **oracle** (every GT unit is matched). Published parser numbers also contain detection and matching errors, so `official` is the ordering error alone. It can be put next to a parser's Read Order Edit, but it is not the same experiment.

**Difference between the E-B4-03 edit distance and the toolkit's.**
- Ours divides by the chain length and skips pages with fewer than 2 blocks.
- The toolkit divides by `max(len(gt), len(pred))`; with an oracle match this is the same length.
- The toolkit counts one-block pages (edit 0), and it merges truncated pieces.
- So `text` NED and `official` differ only by those pages and by the merge.

**Rules.**
- `naive`, `xycut` and `columns` from E-B4-03, unchanged (constants 1.6 / 0.3).
- No `-rtl` variants: the pages are English and Chinese, left to right.
- Boxes are the axis-aligned hull of `poly`, in image pixels.
- Items are shuffled per page (E-B4-03 seed) and ids are never used, so ties are broken by the shuffled position.

**Checks.**
- `test_odb.py` (6 tests) plus the 31 E-B4-03 tests run in `run.sh`.
- With `TOOLKIT_SRC` and `PY_CHECK` set, `odb_official.py` runs the toolkit's own `get_order_paired` (extracted with `ast` from the checkout; nothing else of the toolkit is imported) and `Levenshtein==0.25.1` on every page. It records the largest difference from our value in `metrics.json` (`views.official.toolkit_crosscheck`).

## Results

Run `runs/20261217-experimenter-rule-reading-order-omnidocbench/` (2026-12-17). The breakdowns by `data_source`, `layout` and `language` are in its `table.md`; findings and caveats are in its `notes.md`. Macro means over pages:

| Rule | content τ ↑ | content NED ↓ | text τ ↑ | text NED ↓ | official Read-Order Edit ↓ (oracle match) |
| --- | --- | --- | --- | --- | --- |
| naive | 0.784 | 0.335 | 0.763 | 0.324 | 0.284 |
| xycut | 0.926 | 0.130 | 0.911 | 0.132 | 0.119 |
| columns | 0.910 | 0.170 | 0.928 | 0.123 | 0.111 |

The toolkit cross-check (its own `get_order_paired` with `Levenshtein` 0.25.1) gave a largest difference of 0.0 over 3,870 page × rule pairs.

## Sources

- Toolkit `https://github.com/opendatalab/OmniDocBench` @ `59b103c4b47d3a01fada83491585d6512a40c0bc` (branch `v1_5`). Files read:
  - `dataset/end2end_dataset.py`;
  - `utils/match_quick.py` (`gt_position`, the ignore list);
  - `utils/match.py`;
  - `metrics/cal_metric.py` (`call_Edit_dist`);
  - `metrics/show_result.py` (`get_page_split`);
  - `task/end2end_run_eval.py`;
  - `configs/end2end.yaml`;
  - `tools/generate_result_tables.ipynb`;
  - `README.md` (the "Read Order Edit" column; JSON format, where `order` is described as "Reading order").
  - The toolkit licence is Apache-2.0 (E-B6-01 README). No toolkit file is copied into this repository.
- `experiments/E-B6-01/README.md` for the dataset pin and licence.
- `experiments/E-B4-03/README.md` for the rules, the metrics and the leak guard.
