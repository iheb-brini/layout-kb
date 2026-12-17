# Notes — E-B5-01 detection: released TATR on PubTables-1M test (full split)

## Result

| Metric | Reproduced | Paper, Table 3 (TD, DETR) | README (released weights) |
| --- | --- | --- | --- |
| AP | 0.9707 | 0.966 | 0.970 |
| AP50 | 0.9950 | 0.995 | 0.995 |
| AP75 | 0.9892 | 0.988 | 0.989 |
| AR (AR@100) | 0.9855 | 0.981 | 0.985 |

- **Reproduced.** The released detection checkpoint matches the README numbers to the third decimal (AP
  0.971 vs 0.970, AP50 and AP75 equal, AR 0.986 vs 0.985 as printed by `main.py`) and is slightly above the
  paper's Table 3 (AP +0.005, AR +0.005, AP50/AP75 within 0.001). The README row describes the released
  weights; the paper's model is an earlier training run, so a small gap with the paper is expected.
- 57,125 test pages, 68,037 GT tables: 67,584 `table` and 453 `table rotated` (on 450 pages). The repository's
  COCO AP is the mean over the two classes: `table` AP 0.9759 / AP50 0.9901, `table rotated` AP 0.9654 /
  AP50 1.000 (from the same COCOeval). Medium-size tables (COCO area 32²–96² px; few) score much lower: AP 0.584,
  AR 0.637; there are no small ones.
- AR1 0.902: one query per page gets 90% recall; pages with several tables need more.

## Setting

- `src/main.py --mode eval --data_type detection` at `16d124f`, unchanged `detection_config.json`, batch 2
  (loader batch 4), 6 DataLoader workers, `MaxResize 800`, all 15 queries scored. Weights
  `pubtables1m_detection_detr_r18.pth` (sha256 `531980d1…4e4d208`, HF `bsmock/tatr-pubtables1m-v1.0` @
  `ecadece2`, restored from Drive `m-tatr`).
- torch 2.4.1+cu121 instead of the pinned 1.13.1 (see pack README). `spawn` start method.
- GPU 3 only (A100-SXM4-40GB): memory rose from the idle 425 MiB context to 1,071 MiB on GPU 3; the other
  GPUs were unchanged by this job. Wall time 1,305 s (0.36 GPU-hours) including 3 min of data indexing.

## Files

- `metrics.json` (all 12 COCO numbers, per-class AP, what `main.py` printed), `table.md`, `log.txt`
  (full repository output), `command.txt`, `env.txt`, `config.yaml`.
- Every prediction (15 per page, labels, scores, page-pixel boxes) is in `detection-coco-preds.jsonl` inside
  Drive `experiments/E-B5-01/E-B5-01-outputs.tar.zst`.
- Smoke run (200 pages, repository `--test_max_size 200`): `runs/20261217-experimenter-table-transformer-pubtables-detection-smoke`
  (AP 0.971, 26 s).
