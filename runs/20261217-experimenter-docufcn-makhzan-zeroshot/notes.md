# E-B3-06 — docufcn on makhzan (zero-shot, test split)

## What was run
- Method: see config.yaml; inference adapter experiments/E-B3-06/infer.py; commands in command.txt.
- Data: $DATA_ROOT/arabic-lines/makhzan (experiments/shared/arabic_lines/prepare.py); split `test`, 123 pages.
- Scoring: experiments/shared/arabic_lines/score.py; definitions in metrics.json `definitions`.

| group | pages | cBAD F | line IoU | line FM | pixel IU | merges/100 GT | splits/100 GT |
| --- | --- | --- | --- | --- | --- | --- | --- |
| overall | 123 | 0.6979 | 0.0115 | 0.0069 | 0.4685 | 1.8979 | 18.3913 |
| blla_trained false | 123 | 0.6979 | 0.0115 | 0.0069 | 0.4685 | 1.8979 | 18.3913 |

Per difficulty bucket: metrics.json `by_bucket`; all runs side by side: the summary table (summarize.py).

## Flags
- Predicted baselines derived from polygons: 4209 of 4209 lines
  (rule polygon_lower_quarter_v1). cBAD numbers with derived baselines measure the rule as much as the method.
- GT baselines derived from polygons: 0 of 2213 lines (dataset has none).
- GT pages with derived polygons (polygon metrics skipped): 0.
- Pages without a prediction file: 0. cBAD evaluator: ok.

## Deviations and things to check
- Zero-shot: no tuning of thresholds on these datasets; every method runs with its shipped or stated defaults
  (README "Methods").
- `blla_trained false` excludes pages the kraken default model saw in training (only Muharaf has such pages).

## Comparison with reported numbers (fill in later from read_paper leads)
| metric | ours | reported | source (url#where) | comment |
| --- | --- | --- | --- | --- |
