# 20261219-experimenter-paddleocr-vl-textbite-zeroshot-full

Experiment E-B7-03 (zero-shot transfer). This run scores PaddleOCR-VL zero-shot on the **full TextBite v1.0.2 test split (964 pages)**, so it can be compared with the full-split DocLayNet detector rows (Aryn, DocLayout-YOLO, heron). The owner approved it directly on 2026-12-19.

The 2026-11-28 full-split run (`runs/20261128-experimenter-paddleocr-vl-textbite-zeroshot`) was stopped unscored. The 150-page subset run (`runs/20261219-experimenter-paddleocr-vl-textbite-subset150-zeroshot`) came first; its predictions are reused here.

## What was run
- **Pages.** All 964 test pages (`splits/textbite.json`, official `coco/test.json`), with 16,397 GT boxes.
  - **150 pages are reused** from the subset150 run: same versions, settings and weights, already shown there to match an independent E-B4-03 run to within 1 px.
  - **814 pages were predicted here.** The plan is in `page_plan.json`.
- **Images.** Drive `datasets/textbite/textbite-test-v1.0.2.tar.zst`; the stream md5 `20019cf1…` matches the ledger.
  - All 964 JPEGs are CRC-32 checked against the Zenodo zip listing: 0 bad.
  - The test COCO files come from the `coco.zip` inside that archive. Their CRCs match the Drive `datasets/textbite/coco.zip` listing (test.json `f44cdee2`).
- **Predictor.** The same command and settings as the subset150 run and E-B7-03 job.sh: `experiments/E-B6-01/paddleocrvl_infer.py --pipeline-version v1 --device gpu:0`.
  - Orientation and unwarping are off; the pipeline keeps its default thresholds.
  - `PADDLE_PDX_CACHE_HOME=$DATA_ROOT/_weights/paddlex_cache`, `PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True`.
  - The boxes scored are `layout_det_res.boxes`. The full pipeline runs, VLM stage included.
  - `paddlex_pipeline_config.yaml` is byte-identical across all 51 jobs and identical to the subset150 run's.
  - The working-tree `paddleocrvl_infer.py` had an uncommitted change by another session: a new `--layout-only` flag, added before this run started. The change is additive and was not used here; without the flag the code path is unchanged. Its sha256 is in `env.txt`.
- **Environment.** Rebuilt with `E-B6-01/setup.sh` (`SKIP_ODB=1 PADDLE_CUDA=cu126`).
  - `pip freeze` is identical to the subset150 run's `env.txt` (117 packages): paddleocr 3.7.0, paddlex 3.7.2, paddlepaddle-gpu 3.2.1.
  - Weights: PaddleOCR-VL@dae29965, PP-DocLayoutV2@b7366822, both sha256-checked.
- **Scheduling.** The 814 pages were split into 51 jobs of up to 16 pages, in the same `sha256("test-subset-s0:<name>")` order. Each job ran as one predictor process.
  - Worker slots claimed jobs from a queue, on physical GPUs 0-3 only. GPUs 4-7 were not used.
  - Most of the time there was one slot per GPU.
  - A second slot per GPU was tried: GPU 1 from 14:20, GPUs 0, 2 and 3 from 14:43. It was stopped from 14:56; the last second-slot job ended at 15:58.
    - Reason 1, process-hours: with two processes on one GPU, each process ran at 129.5 s/page instead of 88.5 s/page alone. Device throughput rose about 27 %, but process-hours rose about 46 %.
    - Reason 2, memory: device memory reached 38.7-40.2 GB of 40 GB on all four GPUs. There was no OOM.
- **Budget watchdog.** It would stop new jobs at 24.0 process-hours and kill at 24.9. It never fired.
- **Scoring.**
  1. Merge the raw JSON: 150 reused + 814 new = 964 pages, 0 missing.
  2. `views.py named-from-paddle`, then `views.py build --source pp-doclayoutv2` with `mapping_textbite.json` (our own table, not official).
  3. `E-B2-02/eval_coco.py` (pycocotools COCOeval bbox, default parameters, maxDets 100). Values are in %.
  - This is the same view and scorer as the detector rows from `runs/20261128-experimenter-{aryn-deformable-detr,doclayout-yolo,docling-heron}-textbite-zeroshot`.

## Cost (the 814 pages predicted here)
- 814/814 pages ok, 0 failed. All 51 jobs exited with code 0, and no job log has an error.
- **Process-hours: 22.92** (82,527 s, the sum of the 51 predictor process wall times, model load included). The cap was 25.
- **Device-hours: 19.39** (per GPU, the time with at least one of our processes on it: GPU 0 18,769 s, GPU 1 16,789 s, GPU 2 16,577 s, GPU 3 17,660 s).
- Wall clock 18,769 s (14:20 to 19:33).
- Speed: mean 100.7 s/page, median 96.4 s/page (chunk means). That is 88.5 s/page for jobs alone on a GPU (558 pages) and 129.5 s/page for jobs sharing a GPU (256 pages).
- Peak memory, sampled every 30 s by nvidia-smi:
  - one process: 30,582 MiB;
  - whole device: GPU 0 38,747, GPU 1 39,849, GPU 2 38,859, GPU 3 40,199 MiB, all during the two-slot period.
- Including the 150 reused pages (3.50 h in the subset150 run, one process per GPU), the 964 pages cost **26.42 process-hours / 22.89 device-hours**.

## Results (full test split, 964 pages; values in %; the mapped view is primary)

| Method | mapped mAP | mapped AP50 | AP75 | AP text | AP title | AP page-number | AR100 | agnostic mAP | agnostic AP50 | mapped pred boxes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **paddleocr-vl (this run)** | **18.97** | **37.15** | 14.06 | 20.78 | 8.90 | 27.23 | 36.54 | 15.69 | 23.94 | 30,577 |
| docling-heron (r-0315/16 run) | 10.58 | 18.93 | 9.73 | 18.19 | 11.17 | 2.40 | 35.51 | 13.60 | 21.45 | 253,754 |
| doclayout-yolo (r-0311/12 run) | 10.19 | 22.30 | 7.79 | 17.88 | 8.05 | 4.63 | 30.25 | 13.20 | 21.22 | 115,681 |
| aryn-deformable-detr (r-0287/88 run) | 8.07 | 17.08 | 6.17 | 12.86 | 7.03 | 4.32 | 22.35 | 9.73 | 16.20 | 78,593 |

- PaddleOCR-VL leads on the mapped view by +8.4 mAP / +14.9 AP50 over the best detector, as on the subset (+7.2 mAP).
  - Most of the lead is page-number (27.2 vs 2-5 AP). PP-DocLayoutV2 has a `number` class, and its `header`/`footer` boxes are mapped to null.
  - The DocLayNet models only have Page-header/Page-footer, which our table maps to page-number, so their running heads count as false positives (owner decision 3 in the README).
  - It is also ahead on text (20.8 vs 12.9-18.2). On title it sits between the detectors (8.9 vs 7.0-11.2).
- On the mapping-free agnostic view it also leads (15.69 vs 9.73-13.60), with far fewer boxes. Its layout stage keeps only boxes above 0.4-0.5 (README risk 6).
- 963 of 964 pages have at least one mapped PaddleOCR-VL box; all 964 have at least one box in the agnostic view.
- Full split vs subset150: PaddleOCR-VL scores 18.97 / 37.15 here and 19.85 / 37.72 on the subset. The detectors are also 0.6-2.1 mAP higher on the subset, which is somewhat easier (14.7 % handwritten pages vs 19.2 %).

## Check
The subset150 pages, taken from the merged predictions here and scored the same way, give **19.85 / 37.72** (mapped mAP / AP50) and 17.38 / 25.27 (agnostic). These are identical to the subset150 run (`check_subset150_score_*.json`).

## Deviations from the E-B7-03 protocol
- The work was split into 51 processes (16-page jobs) on 4 GPUs instead of one `job.sh` process on one GPU. Up to 2 processes shared a GPU for about 1.5 h. Same command and settings in every process; the raw JSON was merged before scoring.
- 150 of the 964 pages are the subset150 run's predictions, not re-predicted.
- Only the mapped and agnostic views are computed (TextBite has no agnostic-blocks view).
- The run folder was written by hand-run scripts (`$DATA_ROOT/_work/E-B7-03-full/`), not by job.sh, so it has no `log.txt`. The per-job logs are in the predictions folder.

## Files
- Predictions: `$DATA_ROOT/_preds/E-B7-03/20261219-experimenter-paddleocr-vl-textbite-zeroshot-full/`.
  - `jobs/jobNNN/` holds raw JSON and Markdown per job; `jobs/jobNNN.log` and `jobs/jobNNN.command.txt` the log and command.
  - `paddle/raw_json` holds all 964 pages merged.
  - Also `named.json`, `views/`, `check_subset150/`, `jobs.tsv` and the GPU samples.
- Scripts (queue worker, watchdog, scoring): `$DATA_ROOT/_work/E-B7-03-full/`.

## Archive
- Drive `experiments/E-B7-03/E-B7-03-paddleocr-vl-full-outputs.tar.zst` (53.8 MB, md5 649e70e9dfc5726074109ca26a2c537c, catalogue id `exp-E-B7-03-paddleocr-vl-full`): 3448 files, the predictions folder, `_work/E-B7-03-full` and the three `_logs/E-B7-03-full-*` files, paths relative to DATA_ROOT, no images.
- Result rows: `results/inbox/20261219-experimenter-paddleocr-vl-textbite-zeroshot-full.csv` (4 rows, ids assigned by the curator).
- Local copies, the env, the weights and the restored TextBite data were deleted after the md5 check (2026-12-19).
