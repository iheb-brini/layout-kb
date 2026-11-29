# E-B6-01 PaddleOCR-VL layout stage on OmniDocBench v1.5

## What was run
- PaddleOCR 3.7.0, pipeline_version v1 (PP-DocLayoutV2 + PaddleOCR-VL-0.9B), native backend, one GPU.
- Layout boxes = `layout_det_res` (layout stage, before the VLM), mapped to the 10 OmniDocBench layout classes
  with the map in config.yaml (ours, not official). Scored with the OmniDocBench v1_5 toolkit `detection_eval` (COCODet).
- End-to-end: toolkit `end2end_eval`, quick_match, without CDM.

## Result (fractions)
- pages evaluated: 1355; layout mAP@[.5:.95] = 0.4985808143111989; mAP@.5 = 0.6284217055676978
- pages failed in inference: 0; mean s/page: 35.884
- peak GPU memory used (MiB, whole GPU): 30815

## Differences from the paper / toolkit defaults
- The toolkit's layout table in its README is on OmniDocBench v1.0; this run uses v1.5 (1355 pages).
- The PP-DocLayoutV2 -> OmniDocBench class map is our choice; captions are split into figure/table by proximity.
- Formula CDM and the leaderboard Overall are not computed.

## Result vs reported
Reported rows in results/results.csv (kind `reported`, from read_paper lead L-000012, arXiv 2510.14528v4 Table 2, OmniDocBench v1.5, 1,355 pages):
- r-0002 Reading Order Edit 0.043. Ours: 0.046 (`end2end.reading-order-edit-distance`, page average). +0.003 worse, close to the reported value.
- r-0001 Overall 92.86. Not comparable: Overall needs formula CDM, which this pack does not install (`end2end.overall` = null).
- Text edit, formula edit and table TEDS are not carded as reported rows, so they are not compared here. Ours: text edit 0.0453, formula edit (not CDM) 0.1891, table TEDS 0.8769 (structure-only 0.9168), table edit 0.0727.
- Layout mAP: the paper reports no layout-detection number for PP-DocLayoutV2 (cards/methods/pp-doclayoutv2.md), so 0.4986 has nothing to compare against. It also depends on our class map (config.yaml).
No results.csv rows were added by this run; that is the curator's step.

## Surprises / problems
- Layout AP by class (all pages): table 0.924, text 0.692, figure 0.664, isolate_formula 0.630, table_footnote 0.530, title 0.466, abandon 0.350, table_caption 0.271, formula_caption 0.247, figure_caption 0.212. Captions are the weakest. They come from our proximity split of `figure_title` into figure_caption / table_caption, so part of this is our mapping, not the model.
- By source: research_report 0.700 and academic_literature 0.625 are best; note 0.375 (text 0.191) and newspaper 0.417 are worst.
- 8,540 boxes dropped by the map: 8,142 `inline_formula` (span level, not an eval class) and 398 `vision_footnote` boxes nearer a figure than a table (figure_footnote is not evaluated).
- Conversion: 1,355/1,355 pages with predictions and Markdown, 0 input-path mismatches, image size equals GT page size on all 1,355 pages.
- Speed: mean 35.9 s/page (timings.jsonl, per-process). Dense newspaper pages took up to 167 s; slides about 5 s. The layout stage is fast; the time is the VLM recognising each region one after another (native backend, no vLLM/FastDeploy serving). The paper's 1.1-1.6 pages/s uses batched serving backends, so it is not comparable.
- GPU budget: the README estimated 1-3 GPU-hours. The run used about 13.5 summed process-hours (48,622 s over 1,355 pages), wall clock 2026-11-28 21:17 to 2026-11-29 02:16 with up to four processes. The owner approved going past 6 GPU-hours on a 7.5 h estimate; a later question about ~11-12 h was not answered before the run finished.
- In addition, about 5 GPU-hours on GPU 3 were wasted on 2026-11-29 02:17-07:14: the scoring call `RESUME=1 run.sh` started after midnight, so run.sh built a new run id with the new date, found no predictions and started inference again. It was stopped at 736 pages; its folders were moved to $DATA_ROOT/_aborted_runs/E-B6-01/ (not used here). run.sh now takes `RUN_ID` and refuses `RESUME=1` for a run that does not exist.

## Deviations from the pack (all edits in experiments/E-B6-01/)
- Paddle build: `PADDLE_CUDA=cu118`, chosen to stay below the driver's CUDA 12.5 (driver 555.42.02); the README quick start shows cu126.
- setup.sh line 45 and run.sh line 73: `nvidia-smi | head` -> `sed -n` (exit 141, SIGPIPE under pipefail on the 8-GPU DGX).
- setup.sh section 4: the licence-gated dataset download was uncommented after the owner confirmed research-only use (2026-11-28).
- setup.sh: `snapshot_download(local_dir=...)` replaced by a file-by-file downloader that checks size and LFS sha256. Reason: Errno 36, the `<file>.<sha>.incomplete` temp names of long OmniDocBench image names exceed 255 bytes.
- setup.sh: sentencepiece pinned to 0.2.2. 0.2.3's `_pb2` needs protobuf 7, but Paddle 3.2.1 keeps protobuf 6.33.4 and PaddleOCR-VL crashed with a protobuf VersionError.
- convert_to_omnidocbench.py lines 88 and 161: `glob.escape` around the page folder. 4 page names contain `[...]`, which glob reads as a character class; without the fix those pages would have been scored as empty.
- run.sh: new `RUN_ID` option and a RESUME guard (see above).
- Run history: part 1 (one process, GPU 3) stopped at page 176 on "Disk quota exceeded" on /home and was resumed with RESUME=1 (part 2 reached 272 pages). The remaining pages were then split into per-GPU GT lists ($DATA_ROOT/omnidocbench/shards/: gpu0 310 pages in 12,010 s, gpu1 309 in 11,670 s, gpu3a 208 in 9,102 s, gpu3b 208 in 9,767 s; GPU 3 ran two processes with `FLAGS_gpu_memory_limit_mb` caps). GPUs 0 and 1 were shared with another session's E-B7-03 training. Shard outputs were merged into the main prediction folder (no name collisions), then scored once with `RESUME=1 RUN_ID=20261128-experimenter-paddleocrvl-omnidocbench` on 2026-11-29 07:15-07:24.
- `peak_used_during_inference` (30,815 MiB) is from the single-process parts; the shards were not sampled by run.sh, and the GPUs were shared, so it is not a clean per-process figure.
