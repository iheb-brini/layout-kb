# 20261216-experimenter-doclayout-yolo-released-doclaynet-degraded

Experiment E-B8-01, small version: doclayout-yolo-released on 500 DocLayNet test pages, clean and under 15 degradations.
Scores in table.md and metrics.json; comparison of the three models in experiments/E-B8-01/README.md, section Results.
Result rows r-0495..r-0510.

## Checks
- Clean RT-DETRv2 boxes score 77.81, the same as the original full-test predictions cut to these 500 pages.
- The script's clean YOLO boxes are identical to predict_yolo.py on 16 pages.

## Surprises / problems
- Another user started jobs on GPUs 1-5 at 09:54, so part of the run shared its GPUs. Speed is affected, scores are not.
- run.sh first stopped after scoring (nvidia-smi | head under pipefail); fixed and rerun on the finished predictions. log.txt is the first run's.
