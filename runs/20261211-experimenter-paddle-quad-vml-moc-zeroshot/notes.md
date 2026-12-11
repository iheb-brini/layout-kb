# E-B3-06 — paddle-quad on vml-moc (zero-shot, test split)

## What was run
- Method: see config.yaml; inference adapter experiments/E-B3-06/infer.py; commands in command.txt.
- Data: $DATA_ROOT/arabic-lines/vml-moc (experiments/shared/arabic_lines/prepare.py); split `test`, 10 pages.
- Scoring: experiments/shared/arabic_lines/score.py; definitions in metrics.json `definitions`.

| group | pages | cBAD F | line IoU | line FM | pixel IU | merges/100 GT | splits/100 GT |
| --- | --- | --- | --- | --- | --- | --- | --- |
| overall | 10 | 0.5381 | 0.0000 | 0.0000 | 0.3462 | 2.2082 | 3.1546 |
| blla_trained false | 10 | 0.5381 | 0.0000 | 0.0000 | 0.3462 | 2.2082 | 3.1546 |

Per difficulty bucket: metrics.json `by_bucket`; all runs side by side: the summary table (summarize.py).

## Flags
- Predicted baselines derived from polygons: 432 of 432 lines
  (rule polygon_lower_quarter_v1). cBAD numbers with derived baselines measure the rule as much as the method.
- GT baselines derived from polygons: 634 of 634 lines (dataset has none).
- GT pages with derived polygons (polygon metrics skipped): 0.
- Pages without a prediction file: 0. cBAD evaluator: ok.

## Deviations and things to check
- Zero-shot: no tuning of thresholds on these datasets; every method runs with its shipped or stated defaults
  (README "Methods").
- `blla_trained false` excludes pages the kraken default model saw in training (only Muharaf has such pages).

## Comparison with reported numbers (fill in later from read_paper leads)
| metric | ours | reported | source (url#where) | comment |
| --- | --- | --- | --- | --- |
