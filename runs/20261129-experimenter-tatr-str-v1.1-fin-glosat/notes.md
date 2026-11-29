# 20261129-experimenter-tatr-str-v1.1-fin-glosat

Experiment E-B5-03 (historical tables on GloSAT). Method: released TATR structure weights v1.1-fin, zero-shot, crop margin 5 px.


## Known differences from reported settings (written before the run)
- Structure is run on ground-truth table crops (GloSAT 'table provided' setting). The GriTS ground truth comes from GloSAT cell boxes with the row/column grid rebuilt from geometry (prepare_glosat.py, edge tolerance 15 px); GloSAT has no projected-row-header label and no cell text, so GriTS_Con is not reported. GloSAT's own metrics (cTDaR weighted-average F1 over IoU 0.6-0.9, row/col F1) are computed with its scripts as a secondary view.

## Result vs reported
Measured (Fine cells, 176 tables on 128 test pages, GT table crops): GriTS_Top 0.6883, GriTS_Loc 0.2746 (simple 0.8033 / complex 0.6273 Top; Top precision 0.918, recall 0.605). Coarse cells (177 tables): GriTS_Top 0.5408, GriTS_Loc 0.1913. GloSAT protocol: cTDaR weighted-avg F1 0.037 (Fine) / 0.034 (Coarse); row/col F1 0.285/0.274 (Fine), 0.290/0.271 (Coarse).
No reported number to compare with: `results/results.csv` has no GloSAT or TATR-on-GloSAT row and the pack README quotes none; GloSAT's HIP-2021 numbers come through a read_paper lead (`glosat_protocol` in metrics.json is the comparable view).

## Surprises / problems
- Setup: `api/records/5363457/files/<name>/content` returned HTTP 403 from the DGX twice (11:14, 11:19 CET); no workaround tried. The owner placed `datasets.zip` by hand (md5 eaa0fc13767862b752604bb91210e98e) and `LICENSE` was fetched from `https://zenodo.org/records/5363457/files/LICENSE?download=1` (md5 ok); setup.sh then found both and skipped the download. Logs: `$DATA_ROOT/setup-E-B5-03.{quota-fail,zenodo403-1,zenodo403-2}.log`, final `$DATA_ROOT/setup-E-B5-03.log`.
- Environment: torch 1.13.1+cu117 from PyPI (pack default) runs on the DGX driver 555.42 (CUDA 12.5); no cu12x build exists for 1.13.1 and none was needed.
- Pack fix in run.sh `tatr_eval` (cross-check only): TATR `src/eval.py` forks a `multiprocessing.Pool` for GriTS after CUDA and DataLoader threads exist; in the first smoke run the forked workers deadlocked (all in futex_wait, ~0 s CPU, >3 min, GPU idle). `main.py` is now started unchanged under the `spawn` start method (`python -c 'multiprocessing.set_start_method("spawn"); runpy.run_path("main.py")'`), and the structure cross-check gets `--eval_step 1000000` so one pool is spawned at the end instead of one per batch (~8 s each). The hung smoke attempt is in `$DATA_ROOT/_smoke_runs/E-B5-03/attempt1-forkhang/`. Primary scores (predict_*.py, score_grits.py, eval_coco.py) are not affected.
- Hardware: one A100-SXM4-40GB (physical GPU 1). `gpu_hours` = wall time of the step; the GPU was idle most of it (structure steps are dominated by CPU GriTS, GloSAT's single-threaded scripts and the TATR cross-check).
- GPU memory: torch max allocated 0.33 GB in prediction; peak memory on GPU 1 over the whole E-B5-03 session by nvidia-smi (5 s samples, 11:49-13:37 CET): 6099 MiB, reached at 13:07 during the structure fine-tune (str-ft window peak 6,099 MiB; det-ft window 3,337 MiB; zero-shot steps 3,417 MiB incl. the cross-check).
- Timing: wall 902 s (0.251 GPU-hours as written by run.sh).
- v1.1-Fin (FinTabNet only) is the best zero-shot model on Fine cells but the worst on Coarse cells, and has the longest step (GriTS on its denser grids).
- Cross-check (repository `main.py --mode eval`, 10 px margin for every model, GT cells passed through TATR post-processing): GriTS_Top 0.6572, GriTS_Loc 0.2634 on 176 tables, vs 0.6883 / 0.2746 here (crop margin 5 px).
- GriTS_Top precision is much higher than recall: the predicted grids miss many of the Fine rows/columns (under-segmentation; part of it is the 125-query cap on the 25 largest tables). Cause not analysed further.
- GloSAT's cTDaR weighted F1 is very low for the zero-shot models: it needs cell-box IoU >= 0.6 per cell against tens of thousands of small Fine cells, and its script accumulates TP/FP/FN over the four IoU levels (README). Treat it as GloSAT's view only.
- Empty predictions: 0; predicted-grid holes: 0.
- Data quality (`data_stats.json`, Fine test): 176 tables, 92,716 cells; 2,329 cell edges merged by the 15 px tolerance; 24 tables with grid overlaps (8,815 overlapping slots) and 22 with holes (395 slots); 1 table whose grid covers <90% of its box; 25 tables need more than 125 structure objects (TATR's query count), which caps recall on those tables by construction. `summary_grid_coverage_ge_0.9` differs from the full summary by <0.002.
