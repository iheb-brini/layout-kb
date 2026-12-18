# E-B6-02: grounding prompt on general VLMs, OmniDocBench v1.5 layout (400-page subset)

## What was run
- Qwen2.5-VL-7B-Instruct (`@cc594898`) and InternVL3-8B (`@853e3a79`), bf16, greedy, `max_new_tokens` 4096,
  batch 1, one A100 40 GB (GPU 2). One grounding prompt per page asks for every layout element with one of the
  ten OmniDocBench layout classes (`experiments/E-B6-02/prompts.py`, id `e-b6-02-v1`). Zero-shot.
- **Pages: fixed random subset of 400 of the 1,355 pages** (seed 0, stratified by `data_source`; `select_pages.py`).
  Reason: the Qwen smoke test (20 pages) gave 32 s/page, i.e. ~12 GPU-hours for all pages, over the 6-hour limit.
  Real cost on the 400 pages: Qwen 20,301 GPU-s (5.6 h), InternVL 9,377 GPU-s (2.6 h).
- Scoring: official toolkit v1_5 (`59b103c4`) `detection_eval` / COCODet via `experiments/E-B6-01/odb_layout_eval.py`
  and `layout_detection.yaml` (same config as E-B6-01). Every VLM box has score 1.0.
- The four E-B6-01 parsers were re-scored on the same 400 pages from their stored predictions
  (`layout_metrics_eb601-*.json`), so the comparison is like for like. Their 400-page mAPs are within 1.5 points of
  their 1,355-page values (e.g. PaddleOCR-VL 46.9 vs 49.9, dots.ocr 37.6 vs 38.9).
- Files: `table.md` (all numbers), `metrics.json`, `layout_metrics_<model>.json` (+ per data_source),
  `conversion_stats_<model>.json`, `layout_detection_*.yaml`, `config.yaml`, `env.txt`, `command.txt`, `log.txt`.
  Raw answers, page lists, GT subset and prediction JSONs: Drive `experiments/E-B6-02/E-B6-02-outputs.tar.zst`.

## Result (400 pages, %)
| Method | mAP | AP50 | AP75 |
| --- | ---: | ---: | ---: |
| Qwen2.5-VL-7B-Instruct | 3.5 | 5.4 | 3.6 |
| InternVL3-8B | 0.2 | 0.8 | 0.1 |
| GLM-OCR layout (E-B6-01) | 48.5 | 60.1 | 53.0 |
| PaddleOCR-VL layout (E-B6-01) | 46.9 | 58.9 | 51.3 |
| dots.ocr layout prompt (E-B6-01) | 37.6 | 48.5 | 41.2 |
| MinerU2.5 Stage I (E-B6-01) | 37.1 | 48.5 | 41.0 |

Per-class AP and per-`data_source` mAP: `table.md`. Qwen's best class is table (16.8 AP); its best source is book (11.5).

## Diagnostics (computed from the toolkit's loaded GT and predictions; not toolkit metrics)
| | GT boxes | pred boxes | recall@IoU0.5, same class | recall@0.5, any class | pred. precision@0.5, any class |
| --- | ---: | ---: | ---: | ---: | ---: |
| Qwen2.5-VL | 8,068 | 11,691 | 0.128 | 0.194 | 0.135 |
| InternVL3 | 8,068 | 3,096 | 0.019 | 0.029 | 0.082 |
| PaddleOCR-VL (E-B6-01) | 8,068 | 9,388 | 0.770 | 0.856 | 0.736 |
| dots.ocr (E-B6-01) | 8,068 | 9,125 | 0.759 | 0.812 | 0.718 |

So the gap is localisation, not the tied scores and not mainly the labels: even ignoring the class, only 19 % (Qwen)
and 3 % (InternVL) of GT blocks are hit at IoU 0.5. Ranking boxes by output order instead of a flat 1.0
(sensitivity rows in `table.md`) moves Qwen only from 3.5 to 3.9 mAP and InternVL from 0.2 to 0.4.

## Surprises / problems
- **Qwen2.5-VL follows the format** (281/400 parsed whole; labels from the list 99.7 %; only `formula` used as a
  synonym, 34 times) but **118/400 pages hit the 4096-token cap**, nearly all repetition loops that walk boxes down past
  the page (7,406 boxes dropped as degenerate after clipping; 836 exact duplicates dropped). Newspapers: every page
  loops, mAP 0.1. Element granularity is mostly the text line, while OmniDocBench GT is block level (e.g. a whole
  exam question with its options), and boxes drift downward over a page. Visual check: on clean single-column or
  two-column pages (e.g. an academic page) its boxes are close to GT.
- **InternVL3-8B does not use its documented `<ref>`/`<box>` format** for this task: 7/400 pages parse whole,
  335 only through the `label: [box]` line salvage, 58 are unparsable (mixtures such as `-title</ref>[[248, 1, 751, 388]]</box>`
  without opening tags, letters in place of numbers, character-by-character loops to the token cap). These were not
  salvaged further, to avoid tuning the parser on the test pages. Boxes are coarse (median 5 per page), often
  `[0, 0, 0, 0]` placeholders, page-sized, or outside 0–1000.
- Scores: VLMs give no confidence, so all boxes are 1.0; the sensitivity check above shows this is not what drives the
  low numbers here.
- Subset, not all 1,355 pages: the numbers are not directly comparable with r-0393..r-0400 (all pages); the same-page
  E-B6-01 rows in `table.md` are.

## Verdict
No. With one grounding prompt per page, neither general VLM returns usable layout boxes on OmniDocBench: Qwen2.5-VL-7B
reaches 3.5 mAP and InternVL3-8B 0.2 mAP, against 37–49 mAP for the layout stages of the four VLM parsers on the same
pages. Qwen at least follows the output contract and finds tables and figures roughly; the main failures are
line-level granularity, drift and repetition loops on dense pages.
