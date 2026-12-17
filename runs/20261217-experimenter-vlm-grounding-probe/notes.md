# E-B6-02 probe: grounding prompt on Qwen2.5-VL-7B-Instruct and InternVL3-8B, 60 probe pages

## What was run
- One grounding prompt per page (`experiments/E-B6-02/prompts.py`, id `e-b6-02-v1`) asking for every layout element
  with one of the ten OmniDocBench layout classes, each model in its documented output format
  (Qwen: JSON `bbox_2d` in resized-input pixels; InternVL: `<ref>`/`<box>` in 0–1000). bf16, greedy,
  `max_new_tokens` 4096, batch 1, GPU 2 (A100 40 GB). Zero-shot. No ground truth: nothing is scored.
- Weights: `Qwen/Qwen2.5-VL-7B-Instruct@cc594898`, `OpenGVLab/InternVL3-8B@853e3a79`.
- Tables: `table.md`; per page: `per-page.csv`; numbers: `metrics.json`; overlays: `examples/` (credits in
  `examples/README.md`). Raw answers are in the Drive archive `experiments/E-B6-02/E-B6-02-outputs.tar.zst`.

## Results
| | Qwen2.5-VL-7B | InternVL3-8B |
| --- | ---: | ---: |
| documented format parsed whole (`ok`) | 35 / 60 | 1 / 60 |
| salvaged (cut off, broken JSON, or another format) | 25 | 57 |
| unparsable | 0 | 2 |
| pages at the 4096-token cap | 24 | 5 |
| labels from the fixed list | 100 % | 92.3 % |
| boxes per page, median (min–max) | 24 (1–122) | 5 (0–22) |
| s / page, median (max); total GPU-s | 25.0 (135); 3404 | 5.2 (123); 1267 |
| peak memory (torch reserved, MiB) | 16,858 | 21,542 |

## Surprises / problems
- **Qwen2.5-VL loops.** 24 of 60 pages (40 %) run into the token cap: after the real elements it keeps emitting the
  same box shifted down by a fixed step, far past the page bottom (e.g. `print-06-gartenlaube`, y up to 16,000 px on
  a 1,456 px input). Clipping drops these (1,496 degenerate boxes), but the loop costs ~115 s per page; forms
  (median 119 s) and reports (78 s) are the worst. Element granularity is often the **text line**, not the block
  (e.g. `report-07-fed-tables`: 44 boxes, mostly one per line), and lines drift downward against the page.
- **Qwen once broke its own JSON** (`paper-08`: `{"bbox_2d":="bbox_2d": [...]`); regex salvage recovered all 14 elements.
- **InternVL3 ignores the `<ref>`/`<box>` format** asked for in the prompt (documented in the InternVL docs) and
  instead copies the shape of the label list: `- text: [x1, y1, x2, y2]` lines. Seen in the 4-page smoke test before the
  full runs; the pre-registered prompt was kept and `parse_vlm.parse_label_lines` was added (counted as `salvaged`).
  It also emits placeholder boxes `[0, 0, 0, 0]` for classes it does not see (dropped), coordinates above 1000
  (`paper-03`: `[50, 110, 9900, 8850]`; clipped), reversed corners (48), a misspelt label `isolateate_formula`
  (45 boxes, dropped as unknown: no post-hoc synonym added), and once printed the field text instead of numbers
  (`form-03-irs-1099misc`, unparsable). Boxes are coarse (median 5 per page): one big `text` box for a whole column.
- Overlays (`examples/`): Qwen finds figures and tables roughly in place but tables/captions are often a few lines off;
  InternVL boxes are mostly not aligned with page content.
- Both models: `formula_caption`, `table_footnote` and `isolate_formula` are almost never produced.

## Verdict for the probe
Neither model gives layout boxes usable as is. Qwen2.5-VL follows the output format and the label list well but
localises at line level with drift and loops on dense pages; InternVL3-8B does not follow the grounding format and
its boxes are coarse and often wrong.
