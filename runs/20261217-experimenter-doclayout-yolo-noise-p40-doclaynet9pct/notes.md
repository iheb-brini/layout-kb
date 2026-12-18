# 20261217-experimenter-doclayout-yolo-noise-p40-doclaynet9pct

**Status: DONE, 15/15 epochs, DocLayNet test mAP 59.67 (AP50 78.15, AP75 65.95; r-0762, r-0763).**
Epochs 1-11 ran on GPU 1 (18:27-19:37); the owner then put E-B8-03 to todo and the run was paused (kill -TERM of its
own process group right after epoch 11's checkpoint). At 22:06 the owner said "use 4,5 for another experiment too
it's free, you can take a short one from the TODO", and the run was resumed from the epoch-11 last.pt on GPU 4
(22:35-23:01, 4 epochs in 0.400 h), then predicted and scored on the 4,999 test pages (23:06). Resume chain:
`$DATA_ROOT/_work/E-B8-03/resume_p40.sh` (Drive restore, `run.sh fetch` re-stream with stream MD5 ok, `run.sh
prepare` re-creating identical noisy labels (73,463 boxes, as before), `RESUME=1 GPU=4 P=40 run.sh train`), log
`$DATA_ROOT/_logs/E-B8-03-resume-p40.log`. Train exit code 1 is the known final-validation crash after
model.fuse() (`'Conv' object has no attribute 'bn'`), as for the other three levels; all epochs and best.pt were
saved. The NFS `.nfs*` "Device or resource busy" tracebacks in the log are dataloader temp-dir cleanup at the
restart and harmless. Val-1000 mAP50-95 for epochs 12-15 (trainer's fp16 validator): 59.4, 61.8, 61.9, 63.8 (mAP50 78.7,
79.9, 80.7, 82.0); epoch 15 is best. Train GPU-h 1.579 in total (both parts). Outputs on Drive:
`experiments/E-B8-03/E-B8-03-p40-final.tar.zst` (final best.pt/last.pt, pred_test.json, score_test.json, full
log); local copies deleted.

The text below was written at the pause and is kept for the record.

Experiment E-B8-03 (training under injected label noise), noise level **p = 0.40**. DocLayout-YOLO
(YOLOv10m-doclayout, DocSynth300K pretrain) fine-tuned on the fixed 9% subset of DocLayNet train (6,244 pages, seed 0,
`experiments/E-B8-03/subset_train_9pct_seed0.txt`), best.pt chosen on 1,000 val pages (seed 0); scored on
the full DocLayNet test with `experiments/E-B2-02/eval_coco.py`, as for the other three levels.

## State at the stop

- Epochs done: 11 of 15 (`train_results.csv`). Val-1000 mAP per epoch (trainer's fp16 validator):
  34.2, 38.0, 42.0, 49.9, 48.6, 45.0, 50.5, 57.7, 49.0, 14.2, 61.0. Epoch 11 is the best so far (best.pt = last.pt).
- Checkpoints: `last.pt` and `best.pt` (end of epoch 11, with optimizer state) in
  `$DATA_ROOT/_checkpoints/E-B8-03/20261217-experimenter-doclayout-yolo-noise-p40-doclaynet9pct/yolov10m-doclayout_e-b8-03-p40_epoch15_imgsz1120_bs16_pretrain_unknown/weights/`,
  archived to Drive in `experiments/E-B8-03/E-B8-03-outputs.tar.zst` (paths relative to $DATA_ROOT). The
  save-period file `epoch10.pt` was not archived; resume does not need it.
- Training time so far: about 4,154 s (launch 18:27:58 to stop 19:37:12) on 1 GPU = 1.15 GPU-h. This is written
  to `train_wall_seconds.txt` in the checkpoint folder, so a resumed run adds its own time.

## Label noise applied (training labels only)

33,765 of 84,780 boxes corrupted (39.83%): jitter 11,147, drop 11,317, relabel 11,301; 73,463 boxes left. numpy default_rng(0); the levels are nested. Details in `noise_counts.json`.

## How to resume (E-B2-04 trainer's resume option: `train.py --pretrain last.pt --resume`)

```bash
export KB_ROOT=/home/ihebri/Projects/post-icdar/layout-kb DATA_ROOT=/home/ihebri/data/layout-kb
R="rclone --drive-root-folder-id 1m1zdWdA8FZT_UfmqJBpGPvaUM-2_50SO"
# 1. checkpoint + noisy label sets back to their original paths (the archive is relative to $DATA_ROOT)
$R copy gdrive:experiments/E-B8-03/E-B8-03-outputs.tar.zst "$DATA_ROOT/_archives/"
zstd -dc "$DATA_ROOT/_archives/E-B8-03-outputs.tar.zst" | tar -xf - -C "$DATA_ROOT"
# 2. images: re-stream DocLayNet and keep the same pages (same seed, same page lists), then rebuild the labels
cd "$KB_ROOT/experiments/E-B8-03"
bash run.sh fetch && bash run.sh prepare
# 3. resume on a free GPU (physical index; the trainer allows a device change on resume). DAY keeps the run id.
RESUME=1 BATCH=16 DAY=20261217 GPU=<free GPU> P=40 bash run.sh train
```

That runs (logged to `command.txt`):
`cd $DATA_ROOT/_src/DocLayout-YOLO; unset CUDA_VISIBLE_DEVICES; python train.py --data e-b8-03-p40 --model m-doclayout
--epoch 15 --image-size 1120 --batch-size 16 --project $DATA_ROOT/_checkpoints/E-B8-03/20261217-experimenter-doclayout-yolo-noise-p40-doclaynet9pct --plot 1 --optimizer SGD
--lr0 0.02 --pretrain <...>/weights/last.pt --device <GPU> --workers 4 --resume`, then the test prediction and scoring.
`run.sh` allows GPUs 1-4 (the owner's list on 2026-12-17); change the `case` line if the allowed GPUs differ.
The run needs about 4 more epochs (~0.5 GPU-h) plus ~6 min of test prediction.

## Setup (same as the other three levels)

Batch 16 on one A100-40GB (24 and 20 ran out of memory); the ultralytics-hiding stub for the AMP check; val-1000 for
checkpoint selection only. See `experiments/E-B8-03/README.md` and the p00 run's notes.md.
