# 20261216-experimenter-coco-map-behaviour-doclaynet-val

Experiment E-B1-02: DocLayNet validation ground truth scored against damaged copies of itself, 42 conditions.
Scores in table.md and metrics.json; explanation and findings in experiments/E-B1-02/README.md.

No rows in results/results.csv: these are properties of the metric, not results of a method.

## Checks
- Known-answer tests pass (log.txt, first line).
- Same numbers as experiments/E-B2-02/eval_coco.py on two conditions (largest difference 0.0).
- Every box area in val.json equals width x height, so using the box area for the size groups changes nothing.

## Surprises
- AP small moves by 4.5 points between random seeds. AP small of single classes, 3 px jitter, seeds 0/1/2:
  Title 27.3/36.8/15.0, Picture 14.8/38.4/30.6, Formula 9.1/24.2/10.4, Footnote 15.2/5.6/6.9 (2, 5, 10 and 13 small boxes).
  These come from a separate check with the same code, not from metrics.json.
- E-B1-01 (audit of all B1 datasets) is listed as a dependency but is not done; only DocLayNet was needed here.
