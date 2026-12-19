# 20261219-experimenter-paddleocr-vl-textbite-subset150-zeroshot

Experiment E-B7-03 (zero-shot transfer). This is an add-on that the owner approved on 2026-12-19 (via the planner). The full-split
PaddleOCR-VL run (`runs/20261128-experimenter-paddleocr-vl-textbite-zeroshot`) was stopped by hand at 141.7 s/page and
never scored. This run scores PaddleOCR-VL on a seeded 150-page subset of the TextBite v1.0.2 test split, with a 6 GPU-h cap.
The three DocLayNet detectors are scored on the same pages in the sibling folders `20261219-experimenter-{doclayout-yolo,docling-heron,aryn-deformable-detr}-textbite-subset150-zeroshot`.

## What was run
- **Subset.** 150 of the 964 test pages, seed 0, using the pack's hash convention (make_splits.py).
  - Pages are ordered by `sha256("test-subset-s0:<NFC file_name>")` and the first 150 are kept (`experiments/E-B7-03/subset.py draw --n 150 --seed 0`).
  - Page list: `subset_pages.json`. The sha256 of the sorted list is `6ba31f54c8265173...`.
  - 22 of the 150 pages are handwritten (185 of 964 in the full split). They hold 2,758 GT boxes.
- **Images.** The subset's original JPEGs were taken from Drive `datasets/textbite/textbite-test-v1.0.2.tar.zst` (stream md5 matches the ledger).
  - They are CRC-32 checked against the Zenodo zip listing: 150/150 ok.
  - They live in `$DATA_ROOT/textbite/raw/v1.0.2/images/`, which E-B4-03 also fills.
- **Predictor.** The same as E-B7-03 job.sh: `experiments/E-B6-01/paddleocrvl_infer.py --pipeline-version v1 --device gpu:0`.
  - Orientation and unwarping are off. The pipeline keeps its default thresholds.
  - `PADDLE_PDX_CACHE_HOME=$DATA_ROOT/_weights/paddlex_cache` and `PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True`.
  - The boxes scored are `layout_det_res.boxes` (PP-DocLayoutV2, after its per-class thresholds and NMS). The VLM stage also runs.
  - The effective PaddleX config is in `paddlex_pipeline_config.yaml`. It is byte-identical to E-B4-03's config for its TextBite run.
- **Environment.** Rebuilt for this run with `E-B6-01/setup.sh` (`SKIP_ODB=1 PADDLE_CUDA=cu126`).
  - Versions: paddleocr 3.7.0, paddlex 3.7.2, paddlepaddle-gpu 3.2.1, the same as the 2026-11-28 env.
  - Weights: PaddleOCR-VL@dae29965, PP-DocLayoutV2@b7366822, both sha256-checked by setup.sh. Details in `env.txt`.
- **Sharding.** Six processes, one physical GPU each (GPUs 1, 2, 3 only). First pass: 3 shards of 41/41/40 pages. Second pass: 3 shards of 10/9/9 pages.
  - Page lists are in hash order, round-robin. Commands are in `command.txt`; times are in `timing.json`.
  - The second pass ran the 28 pages that E-B4-03 had also predicted. The first plan was to reuse E-B4-03's boxes for them to save GPU time. The measured speed made that unnecessary, so **all 150 pages were predicted in this run**.
- **Scoring.** `views.py named-from-paddle`, then `views.py build --source pp-doclayoutv2` with `mapping_textbite.json`, then `E-B2-02/eval_coco.py`.
  - The mapping is our own table, not an official one.
  - The scorer is pycocotools COCOeval bbox with default parameters (maxDets 100). Values are in %.
  - This is the same view and scorer as the E-B7-03 detector rows r-0287/r-0288, r-0311/r-0312 and r-0315/r-0316.

## Cost
- **3.500 GPU-h** (12,601 GPU-seconds: the sum of the wall time of the 6 shard processes, model load included). The cap was 6 GPU-h.
- Wall clock 4,724 s (00:46 to 02:05, 2026-12-19).
- Speed: 150/150 pages ok, 0 failed. Mean 83.5 s/page, median 77.3 s/page. These are chunk means, because paddleocrvl_infer.py times chunks of up to 16 pages.
  - That is faster than the 141.7 s/page of the 16 pages on 2026-11-28 and the 144.9 s/page of E-B4-03 (2026-11-29). The cause is not known: same versions and config, but other jobs shared the machine then.
- Peak GPU memory (whole device, nvidia-smi, sampled once a minute): 24,331 MiB on GPU 1, 20,987 on GPU 2, 19,669 on GPU 3.

## Results (values in %; the mapped view is primary)
All four methods on the same 150 pages:

| Method | mapped mAP | mapped AP50 | AP75 | AP text | AP title | AP page-number | AR100 | agnostic mAP | agnostic AP50 | mapped pred boxes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **paddleocr-vl (this run)** | **19.85** | **37.72** | 14.26 | 25.19 | 8.15 | 26.21 | 34.85 | 17.38 | 25.27 | 4,332 |
| doclayout-yolo | 12.02 | 22.82 | 10.12 | 25.73 | 7.34 | 3.01 | 29.96 | 16.87 | 25.78 | 17,225 |
| docling-heron | 12.69 | 20.32 | 12.17 | 26.31 | 9.77 | 2.00 | 35.63 | 17.75 | 25.20 | 40,090 |
| aryn-deformable-detr | 8.65 | 17.60 | 6.75 | 16.18 | 6.17 | 3.61 | 23.68 | 10.97 | 18.99 | 12,342 |

- PaddleOCR-VL has the best mapped mAP (+7.2 over heron). Almost all of the gap is page-number (26.2 vs 2-4 AP).
  - PP-DocLayoutV2 has a `number` class, and its `header`/`footer` boxes are mapped to null.
  - The DocLayNet models only have Page-header/Page-footer, which our table maps to page-number, so their running heads count as false positives (owner decision 3 in the README).
  - On text and title, PaddleOCR-VL is level with heron and DocLayout-YOLO.
- In the mapping-free agnostic view, PaddleOCR-VL (17.38) is level with heron (17.75) and DocLayout-YOLO (16.87).
  - It does this with far fewer boxes, because its layout stage keeps only boxes above 0.4-0.5 (README risk 6), which caps its recall.
- One page has no mapped PaddleOCR-VL box (149 of 150 pages with mapped predictions; 150 of 150 in the agnostic view).

## Comparison with the full test split (r-0285..r-0326)
- No full-split PaddleOCR-VL number exists (the 2026-11-28 run was stopped unscored).
- The detectors' full-split rows are reproduced exactly from their saved predictions (see the sibling folders):
  - DocLayout-YOLO 10.19 / 22.30 (r-0311/r-0312);
  - heron 10.58 / 18.93 (r-0315/r-0316);
  - Aryn 8.07 / 17.08 (r-0287/r-0288).
- On this subset the detectors score 0.6-2.1 mAP higher than on the full split. The subset is somewhat easier (fewer handwritten pages). Compare the four methods on the subset with each other, not with the full-split rows.

## Supplementary check, no GPU (`supplementary_eb403_sample225.json`)
E-B4-03 ran the same PaddleOCR-VL pipeline on its own 225-page TextBite test sample (lowest SHA-1 of `textbite/<page_id>`).
Its raw JSON is on Drive (`experiments/_shared/predictions-2026-12-01.tar.zst`). Scored the same way on those 225 pages (4,138 GT boxes, 38 handwritten), mapped mAP / AP50:

| Method | mAP | AP50 |
| --- | --- | --- |
| paddleocr-vl | 17.91 | 35.30 |
| doclayout-yolo | 9.88 | 20.69 |
| docling-heron | 9.76 | 17.10 |
| aryn-deformable-detr | 7.97 | 16.53 |

The ranking and the size of the PaddleOCR-VL lead hold on this second, independent sample. On it the detectors are close to their full-split numbers.

**Determinism.** 32 pages are in both samples. On all 32 pages, this run and E-B4-03 give the same number of boxes with the same labels. Coordinates are identical on 24 pages; 12 of 732 boxes differ by 1 px, and scores by at most 0.02. That is GPU-level noise. Details are in `merge_report.json`. No E-B4-03 output was used for this run's scores.

## Deviations from the E-B7-03 protocol
- The run covers a 150-page seeded subset of the test split, not all 964 pages. The approved add-on asked for this because of the cost.
- The work was split across 6 processes on 3 GPUs (job.sh runs one process on one GPU). Same command and settings per process; the shards' raw JSON was merged before scoring.
- Only the mapped and agnostic views are computed (TextBite has no agnostic-blocks view).
- The run folder was written by hand-run scripts, not by job.sh, so it has no `log.txt`. The shard logs are in `$DATA_ROOT/_preds/E-B7-03/20261219-experimenter-paddleocr-vl-textbite-subset150-zeroshot/shard*.log`.

## Files
- Predictions and logs: `$DATA_ROOT/_preds/E-B7-03/20261219-experimenter-paddleocr-vl-textbite-subset150-zeroshot/`.
  - `paddle_shard0..5/` raw JSON and Markdown, merged into `paddle/raw_json`.
  - `eb403_reused/` holds the 32 E-B4-03 pages used for the determinism check only.
  - Also `named.json`, `views/` and the GPU samples.
- Working files (subset GT, page lists, scripts): `$DATA_ROOT/_work/E-B7-03-subset150/`.

## Archive

Predictions, views, shard outputs, work files and logs: Drive `experiments/E-B7-03/E-B7-03-subset150-outputs.tar.zst` (md5 78beba458e20bf93c26fe023772ec320, 1390 files, paths relative to DATA_ROOT). Local copies deleted 2026-12-19. Result rows r-1012 to r-1019.


Result ids renumbered at merge into main on 2026-12-19 (r-0796..r-0803 on the DGX became r-1012..r-1019; the B0 curation had already used r-0796..r-1011).
