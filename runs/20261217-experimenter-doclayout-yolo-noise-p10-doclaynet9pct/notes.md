# 20261217-experimenter-doclayout-yolo-noise-p10-doclaynet9pct

Experiment E-B8-03 (training under injected label noise), noise level **p = 0.10**. DocLayout-YOLO (YOLOv10m-doclayout, DocSynth300K pretrain) fine-tuned on a fixed 9% subset of DocLayNet train (6,244 pages, seed 0, `experiments/E-B8-03/subset_train_9pct_seed0.txt`), best.pt chosen on 1,000 val pages (seed 0), scored on the full DocLayNet test (4,999 pages) with `experiments/E-B2-02/eval_coco.py`.

## Result (DocLayNet test, %)

- mAP@[.5:.95] **63.25**, AP50 81.74, AP75 69.11 (clean run: 64.34 / 82.19 / 71.00; drop 1.09 mAP).
- Per class: Caption 64.5, Footnote 45.1, Formula 58.8, List-item 71.8, Page-footer 52.8, Page-header 61.0, Picture 65.3, Section-header 60.8, Table 73.6, Text 78.8, Title 63.1.
- Best epoch on val-1000: 15 of 15 (val-1000 mAP 66.27, trainer's own validator).

## Label noise actually applied (training labels only)

8,578 of 84,780 boxes corrupted (10.12%): jitter 2,856, drop 2,863, relabel 2,859; 81,917 boxes left. numpy default_rng(0); levels nested. Per class and relabel targets: `noise_counts.json`.

## Setup and differences from the E-B2-04 recipe

- Same command as E-B2-04's 15-epoch run (SGD, lr0 0.02, imgsz 1120, 15 epochs, seed 0, DocSynth300K pretrain), data changed to the subset. One GPU (physical 3), **batch 16**: batch 24 and 20 ran out of memory on one A100-40GB at the first iteration. The trainer accumulates to nbs 64 (accumulate 4; E-B2-04: 3 GPUs x 8 = 24, accumulate 3).
- `ultralytics` 8.4.212 is now in the shared venv (E-B2-03 setup); a PYTHONPATH stub hides it so the fork's AMP check is skipped with amp=True, as in E-B2-04 (see experiments/E-B8-03/README.md).
- Val is 1,000 pages instead of 6,489, used only to pick best.pt. Test prediction: predict_yolo.py, imgsz 1120, conf 0.001, max_det 300.
- DocLayNet from Drive (ds-doclaynet, stream md5 d179c5fe...): train.json sha256 d33686f14d929a97..., test.json sha256 37ccce8c7951dcfd....

## Cost

Training wall time 5505 s on 1 GPU = 1.529 GPU-h (0.1019 per epoch, three runs in parallel on separate GPUs); test prediction + scoring 341 s.

## Surprises / problems

- The trainer's final validation crashes after model.fuse() (G2L_CRM, the known E-B2-04 issue); best.pt and last.pt were saved and all epochs logged (train exit code 1), so the run counts as complete.
- Val-1000 mAP swings hard in mid-training (per epoch: 26, 41, 35, 48, 51, 44, 6, 45, 37, 62, 63, 62, 65, 64, 66), then settles from epoch 10 on as the LR decays; the best epoch is the last one. This is real, not an fp16-validation artefact: the clean run's epoch-7 weights, predicted in fp32 on CPU on 200 val pages, scored 17.4 mAP (trainer's fp16 val on 1,000 pages: 24.9). Likely cause: with 9% of the data the run has only ~1,470 optimizer steps (391 iterations x 15 / accumulate 4) against ~14,500 in E-B2-04, so the EMA (decay 0.9999 x (1 - exp(-updates/2000))) stays close to the raw weights and does not smooth them.
- `OSError: [Errno 16] Device or resource busy: '.nfs...'` tracebacks at epoch 6 (close_mosaic reloads the dataloader) come from multiprocessing temp-dir cleanup on NFS ($TMPDIR under $DATA_ROOT); harmless.
