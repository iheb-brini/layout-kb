# 20261217-experimenter-doclayout-yolo-noise-p00-doclaynet9pct

Experiment E-B8-03 (training under injected label noise), noise level **p = 0.00**. DocLayout-YOLO (YOLOv10m-doclayout, DocSynth300K pretrain) fine-tuned on a fixed 9% subset of DocLayNet train (6,244 pages, seed 0, `experiments/E-B8-03/subset_train_9pct_seed0.txt`), best.pt chosen on 1,000 val pages (seed 0), scored on the full DocLayNet test (4,999 pages) with `experiments/E-B2-02/eval_coco.py`.

## Result (DocLayNet test, %)

- mAP@[.5:.95] **64.34**, AP50 82.19, AP75 71.00.
- Per class: Caption 63.1, Footnote 45.1, Formula 60.1, List-item 74.3, Page-footer 53.6, Page-header 63.4, Picture 66.1, Section-header 62.2, Table 75.2, Text 80.2, Title 64.5.
- Best epoch on val-1000: 15 of 15 (val-1000 mAP 67.30, trainer's own validator).

## Label noise actually applied (training labels only)

0 of 84,780 boxes corrupted (0.00%): jitter 0, drop 0, relabel 0; 84,780 boxes left. numpy default_rng(0); levels nested. Per class and relabel targets: `noise_counts.json`.

## Setup and differences from the E-B2-04 recipe

- Same command as E-B2-04's 15-epoch run (SGD, lr0 0.02, imgsz 1120, 15 epochs, seed 0, DocSynth300K pretrain), data changed to the subset. One GPU (physical 1), **batch 16**: batch 24 and 20 ran out of memory on one A100-40GB at the first iteration. The trainer accumulates to nbs 64 (accumulate 4; E-B2-04: 3 GPUs x 8 = 24, accumulate 3).
- `ultralytics` 8.4.212 is now in the shared venv (E-B2-03 setup); a PYTHONPATH stub hides it so the fork's AMP check is skipped with amp=True, as in E-B2-04 (see experiments/E-B8-03/README.md).
- Val is 1,000 pages instead of 6,489, used only to pick best.pt. Test prediction: predict_yolo.py, imgsz 1120, conf 0.001, max_det 300.
- DocLayNet from Drive (ds-doclaynet, stream md5 d179c5fe...): train.json sha256 d33686f14d929a97..., test.json sha256 37ccce8c7951dcfd....

## Cost

Training wall time 5476 s on 1 GPU = 1.521 GPU-h (0.1014 per epoch, three runs in parallel on separate GPUs); test prediction + scoring 337 s.

## Surprises / problems

- The trainer's final validation crashes after model.fuse() (G2L_CRM, the known E-B2-04 issue); best.pt and last.pt were saved and all epochs logged (train exit code 1), so the run counts as complete.
- Val-1000 mAP swings hard in mid-training (per epoch: 37, 44, 49, 4, 55, 51, 25, 12, 62, 60, 63, 64, 66, 66, 67), then settles from epoch 10 on as the LR decays; the best epoch is the last one. This is real, not an fp16-validation artefact: the clean run's epoch-7 weights, predicted in fp32 on CPU on 200 val pages, scored 17.4 mAP (trainer's fp16 val on 1,000 pages: 24.9). Likely cause: with 9% of the data the run has only ~1,470 optimizer steps (391 iterations x 15 / accumulate 4) against ~14,500 in E-B2-04, so the EMA (decay 0.9999 x (1 - exp(-updates/2000))) stays close to the raw weights and does not smooth them.
- `OSError: [Errno 16] Device or resource busy: '.nfs...'` tracebacks at epoch 6 (close_mosaic reloads the dataloader) come from multiprocessing temp-dir cleanup on NFS ($TMPDIR under $DATA_ROOT); harmless.
