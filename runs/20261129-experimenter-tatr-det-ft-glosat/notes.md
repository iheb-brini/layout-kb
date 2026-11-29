# 20261129-experimenter-tatr-det-ft-glosat

Experiment E-B5-03 (historical tables on GloSAT). Method: TATR detection fine-tuned on GloSAT train from the PubTables-1M weights, 20 epochs.
Val (for the trainer's per-epoch AP only) = seeded 10% of the official Train folder; the last epoch is scored.

## Known differences from reported settings (written before the run)
- TATR detection classes 'table' and 'table rotated' are both scored as GloSAT 'table'. GloSAT's own table-detection numbers use P/R/F1 at IoU 0.1 (repo README, eval_ICDAR.py); COCO mAP is this pack's primary metric. Input: MaxResize(800) as src/inference.py.

## Result vs reported
Measured (same 129 test pages and scorer): COCO mAP 96.64, mAP@.5 98.88, mAP@.75 98.88; vs zero-shot tatr-det-pub1m-glosat +63.27 mAP, +52.61 mAP@.5. GloSAT eval_ICDAR.py (score >= 0.5): F1 1.000 at IoU 0.1, 0.994 at IoU 0.5.
No reported number to compare with: `results/results.csv` has no GloSAT or TATR-on-GloSAT row and the pack README quotes none; GloSAT's HIP-2021 numbers come through a read_paper lead (`glosat_protocol` in metrics.json is the comparable view).

## Surprises / problems
- Setup: `api/records/5363457/files/<name>/content` returned HTTP 403 from the DGX twice (11:14, 11:19 CET); no workaround tried. The owner placed `datasets.zip` by hand (md5 eaa0fc13767862b752604bb91210e98e) and `LICENSE` was fetched from `https://zenodo.org/records/5363457/files/LICENSE?download=1` (md5 ok); setup.sh then found both and skipped the download. Logs: `$DATA_ROOT/setup-E-B5-03.{quota-fail,zenodo403-1,zenodo403-2}.log`, final `$DATA_ROOT/setup-E-B5-03.log`.
- Environment: torch 1.13.1+cu117 from PyPI (pack default) runs on the DGX driver 555.42 (CUDA 12.5); no cu12x build exists for 1.13.1 and none was needed.
- Pack fix in run.sh `tatr_eval` (cross-check only): TATR `src/eval.py` forks a `multiprocessing.Pool` for GriTS after CUDA and DataLoader threads exist; in the first smoke run the forked workers deadlocked (all in futex_wait, ~0 s CPU, >3 min, GPU idle). `main.py` is now started unchanged under the `spawn` start method (`python -c 'multiprocessing.set_start_method("spawn"); runpy.run_path("main.py")'`), and the structure cross-check gets `--eval_step 1000000` so one pool is spawned at the end instead of one per batch (~8 s each). The hung smoke attempt is in `$DATA_ROOT/_smoke_runs/E-B5-03/attempt1-forkhang/`. Primary scores (predict_*.py, score_grits.py, eval_coco.py) are not affected.
- Hardware: one A100-SXM4-40GB (physical GPU 1). `gpu_hours` = wall time of the step; the GPU was idle most of it (structure steps are dominated by CPU GriTS, GloSAT's single-threaded scripts and the TATR cross-check).
- GPU memory: torch max allocated 0.27 GB in prediction; peak memory on GPU 1 over the whole E-B5-03 session by nvidia-smi (5 s samples, 11:49-13:37 CET): 6099 MiB, reached at 13:07 during the structure fine-tune (str-ft window peak 6,099 MiB; det-ft window 3,337 MiB; zero-shot steps 3,417 MiB incl. the cross-check).
- Timing: wall 522 s (0.145 GPU-hours as written by run.sh).
- Training: 20 epochs x 167 batches (334 pages, batch 2), 20 epochs logged, ~0.115 s/it, ~20 s/epoch + val; val AP (37 carved-out Train pages) 0.876 after epoch 1 -> 0.928 at epoch 20 (best 0.929); the last epoch is scored. Checkpoint folder 439 MB (`model.pth` with optimizer state + `model_20.pth`).
- Most of the gain is already there after one epoch (val AP 0.876), which suggests (not tested) that much of the zero-shot gap is class/score calibration (half the confident zero-shot boxes are `table rotated`) rather than localisation.
- Caveat: Train and Test come from the same 9 sources (official split), so near-identical page layouts appear on both sides; the score says little about unseen archives.
- Cross-check (`main.py --mode eval`): AP 0.958, close to this pack's score.
