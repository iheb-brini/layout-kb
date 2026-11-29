# 20261129-experimenter-tatr-str-ft-v1.1-all-glosat

Experiment E-B5-03 (historical tables on GloSAT). Method: TATR structure fine-tuned on GloSAT train (Fine cells) from v1.1-all, 20 epochs.
Val = seeded 10% of the official Train folder (trainer's own per-epoch AP only); the last epoch is scored.

## Known differences from reported settings (written before the run)
- Structure is run on ground-truth table crops (GloSAT 'table provided' setting). The GriTS ground truth comes from GloSAT cell boxes with the row/column grid rebuilt from geometry (prepare_glosat.py, edge tolerance 15 px); GloSAT has no projected-row-header label and no cell text, so GriTS_Con is not reported. GloSAT's own metrics (cTDaR weighted-average F1 over IoU 0.6-0.9, row/col F1) are computed with its scripts as a secondary view.

## Result vs reported
Measured (Fine cells, 176 tables on 128 test pages, GT table crops): GriTS_Top 0.8996, GriTS_Loc 0.6253 (simple 0.9781 / complex 0.8579 Top; Top precision 0.934, recall 0.881). Coarse cells (177 tables): GriTS_Top 0.6504, GriTS_Loc 0.4513. GloSAT protocol: cTDaR weighted-avg F1 0.279 (Fine) / 0.261 (Coarse); row/col F1 0.450/0.717 (Fine), 0.487/0.717 (Coarse). Against its zero-shot start point (tatr-str-v1.1-all-glosat): GriTS_Top +0.3124, GriTS_Loc +0.3392 (Fine); -0.0328 / +0.1052 (Coarse).
No reported number to compare with: `results/results.csv` has no GloSAT or TATR-on-GloSAT row and the pack README quotes none; GloSAT's HIP-2021 numbers come through a read_paper lead (`glosat_protocol` in metrics.json is the comparable view).

## Surprises / problems
- Setup: `api/records/5363457/files/<name>/content` returned HTTP 403 from the DGX twice (11:14, 11:19 CET); no workaround tried. The owner placed `datasets.zip` by hand (md5 eaa0fc13767862b752604bb91210e98e) and `LICENSE` was fetched from `https://zenodo.org/records/5363457/files/LICENSE?download=1` (md5 ok); setup.sh then found both and skipped the download. Logs: `$DATA_ROOT/setup-E-B5-03.{quota-fail,zenodo403-1,zenodo403-2}.log`, final `$DATA_ROOT/setup-E-B5-03.log`.
- Environment: torch 1.13.1+cu117 from PyPI (pack default) runs on the DGX driver 555.42 (CUDA 12.5); no cu12x build exists for 1.13.1 and none was needed.
- Pack fix in run.sh `tatr_eval` (cross-check only): TATR `src/eval.py` forks a `multiprocessing.Pool` for GriTS after CUDA and DataLoader threads exist; in the first smoke run the forked workers deadlocked (all in futex_wait, ~0 s CPU, >3 min, GPU idle). `main.py` is now started unchanged under the `spawn` start method (`python -c 'multiprocessing.set_start_method("spawn"); runpy.run_path("main.py")'`), and the structure cross-check gets `--eval_step 1000000` so one pool is spawned at the end instead of one per batch (~8 s each). The hung smoke attempt is in `$DATA_ROOT/_smoke_runs/E-B5-03/attempt1-forkhang/`. Primary scores (predict_*.py, score_grits.py, eval_coco.py) are not affected.
- Hardware: one A100-SXM4-40GB (physical GPU 1). `gpu_hours` = wall time of the step; the GPU was idle most of it (structure steps are dominated by CPU GriTS, GloSAT's single-threaded scripts and the TATR cross-check).
- GPU memory: torch max allocated 0.33 GB in prediction; peak memory on GPU 1 over the whole E-B5-03 session by nvidia-smi (5 s samples, 11:49-13:37 CET): 6099 MiB, reached at 13:07 during the structure fine-tune (str-ft window peak 6,099 MiB; det-ft window 3,337 MiB; zero-shot steps 3,417 MiB incl. the cross-check).
- Timing: wall 2428 s (0.674 GPU-hours as written by run.sh).
- Training: 20 epochs x 242 batches (484 Fine-cell table crops, batch 2), ~0.10 s/it, ~25 s/epoch + val; val AP (50 carved-out tables) 0.429 after epoch 1 -> 0.506 at epoch 20 (best 0.510); the last epoch is scored with a 10 px margin. Checkpoint folder ~440 MB.
- Trained on Fine cells only, so the Coarse-cell GriTS change is a by-product, not a target (Coarse GriTS_Top drops slightly, Coarse GriTS_Loc rises).
- Caveat: Train and Test come from the same 9 sources (official split); the gain says little about unseen archives.
- Cross-check (repository `main.py --mode eval`, 10 px margin for every model, GT cells passed through TATR post-processing): GriTS_Top 0.8879, GriTS_Loc 0.6257 on 176 tables, vs 0.8996 / 0.6253 here (crop margin 10 px).
- Empty predictions: 0; predicted-grid holes: 0.
- Data quality (`data_stats.json`, Fine test): 176 tables, 92,716 cells; 2,329 cell edges merged by the 15 px tolerance; 24 tables with grid overlaps (8,815 overlapping slots) and 22 with holes (395 slots); 1 table whose grid covers <90% of its box; 25 tables need more than 125 structure objects (TATR's query count), which caps recall on those tables by construction. `summary_grid_coverage_ge_0.9` differs from the full summary by <0.002.
