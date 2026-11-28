# E-B7-03 — Modern layout detectors on historical pages (HORAE-LSv2, TextBite)

> **Budget (read first).** Downloads: HORAE-LSv2 1.53 GB, TextBite v1.0.2 11.29 GB (coco/ and images/ only,
> by range requests; the test part is shared with E-B4-03), both under the 50 GB per-dataset limit. GPU: about **7 GPU-hours** for the whole default plan (22 runs, every run under
> 2 GPU-hours), **14 GPU-hours** with a 2x safety margin, so it stays under the 40 GPU-hour cap.
> All estimates are UNVERIFIED (see "GPU budget"). The 4 GPUs run one job each; wall time is about 2–3 h.
> **Licence gate:** the HORAE-LSv2 images keep the terms of each holding library. Their download waits
> for `ACCEPT_HORAE_IMAGES=1` (see "Licences").
> **Prerequisites:** this pack reuses the environments and weights of E-B2-02, E-B2-04 and E-B6-01 and
> builds none of its own. `setup.sh` stops and names the `setup.sh` to run if one is missing.

Row `E-B7-03` in `resources/experiments.csv`: approved 2026-11-28, machine DGX, tier T2, class L.

## Question

How well do DocLayNet-trained detectors and PaddleOCR-VL's layout stage transfer zero-shot to
historical pages (HORAE-LSv2 books of hours, TextBite Czech prints and manuscripts)? How many
annotated training pages (10, 50, all) does a DocLayout-YOLO fine-tune need on each dataset?

## Quick start (DGX)

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
# once, if not done yet: the three earlier packs (only their environments and weights are needed)
bash $KB_ROOT/experiments/E-B2-02/setup.sh
bash $KB_ROOT/experiments/E-B2-04/setup.sh
PADDLE_CUDA=cu126 bash $KB_ROOT/experiments/E-B6-01/setup.sh   # may stop at its OmniDocBench gate: that is fine here
cd $KB_ROOT/experiments/E-B7-03
ACCEPT_HORAE_IMAGES=1 bash setup.sh      # data, COCO conversion, splits, training copies (~18 GB free needed for TextBite)
DRY_RUN=1 bash run.sh                    # print the job plan per GPU
SHORT=1 bash run.sh                      # smoke test: 20 test pages per zero-shot run, 3-epoch n10 fine-tune
bash run.sh                              # everything (22 runs)
python3 summarize.py                     # result table from the run folders
```

`run.sh` options (environment variables):
- `STEPS="zeroshot finetune"`, `DATASETS="horae-lsv2 textbite"`
- `ZS_METHODS="doclayout-yolo aryn-deformable-detr docling-heron paddleocr-vl"`
- `SIZES="n10 n50 all"`, `DRAWS="d0 d1 d2"`
- `INIT=doclaynet|docsynth`, `GPUS="0 1 2 3"`, `DRY_RUN=1`

Single jobs: `CUDA_VISIBLE_DEVICES=0 bash job.sh zs:docling-heron:textbite` or
`CUDA_VISIBLE_DEVICES=1 bash job.sh ft:horae-lsv2:n50:d1`. `job.sh` also takes
`EPOCHS`, `VAL_PERIOD`, `YOLO_BATCH`, `LAYOUT_THRESHOLD` and `SMOKE_LIMIT`.

Each job writes `$KB_ROOT/runs/<YYYYMMDD>-experimenter-<name>/`:
- `config.yaml`, `command.txt`, `env.txt`, `log.txt`, `metrics.json`, `notes.md` (HANDOVER 6.6)
- `score_<view>.json` per view, `view_stats.json`, the mapping JSON
- fine-tuning runs also keep `train_results.csv` and `dataset.yaml`

Names: `<method>-<dataset>-zeroshot` and `doclayout-yolo-ft-<init>-<dataset>-<n10|n50|all>-<d0|d1|d2>`,
with `-smoke` for `SHORT=1`. Delete the `-smoke` folders before committing. Predictions, checkpoints
and full logs stay in `$DATA_ROOT/_checkpoints/E-B7-03/<run-id>/`.

## Files

| File | Purpose |
| --- | --- |
| `setup.sh` | Checks the three earlier packs, downloads both datasets (HORAE md5 from Zenodo; TextBite member by member with CRC-32), converts them to COCO, applies the committed splits, writes the predictor inputs and the YOLO training copies |
| `run.sh` | Builds the job list and spreads it over the GPUs longest-first, then prints `summarize.py` |
| `job.sh` | One run on one GPU: predict, build views, score, then write the run folder |
| `common.sh` | Paths and checks. It sources `E-B2-04/common.sh` for the YOLO env, clone, weights and log helpers |
| `prep_data.py` | Unzip, HORAE CSV → COCO, TextBite → plain COCO, apply splits, pseudo-GT and page list for the reused predictors, YOLO copies, labels and per-run trees |
| `make_splits.py` | How `splits/*.json` were made (seeded, hash-ordered). Not run by `setup.sh` |
| `splits/horae-lsv2.json`, `splits/textbite.json` | The fixed splits and training subsets, committed |
| `mapping_horae-lsv2.json`, `mapping_textbite.json` | Class mapping tables (below). `setup.sh` checks they list every source label |
| `views.py` | Predictions → named boxes → mapped / agnostic / native COCO views. `check-mapping` |
| `summarize.py` | Table of all E-B7-03 run folders, with mean and min–max over draws |

Reused by path, not copied:
- `E-B2-02/predict.py` (three detectors) and `E-B2-02/eval_coco.py` (the scorer for every view)
- `E-B2-04/train.py` recipe via the DocLayout-YOLO clone, `E-B2-04/predict_yolo.py`, `E-B2-04/runinfo.py`, `E-B2-04/common.sh`
- `E-B6-01/paddleocrvl_infer.py`, and `E-B6-01/convert_to_omnidocbench.py` (`load_raw`, `LABEL_MAP`)
- `E-B4-03/textbite_zip.py` (`central_directory`, `fetch`): TextBite range download into E-B4-03's folder `$DATA_ROOT/textbite/raw/v1.0.2/`, so both packs score the same files
- `experiments/shared/doclaynet_zip.py`: only used here, offline, to list the remote zips

## Data

### HORAE-LSv2

| Fact | Value | Where read |
| --- | --- | --- |
| Record | Zenodo 16919911, "HORAE-LSv2. Layout Segmentation Dataset for Medieval Books of Hours (Version 2)", v2.0, 2025-08-21, DOI 10.5281/zenodo.16919911 (latest version of concept 16919910) | https://zenodo.org/api/records/16919911 |
| Files | `images.zip` 1,528,196,957 B (md5 9a6b73e3…f9404), `metadata.zip` 3,892,857 B (md5 a4de7cc2…dde5), `labels.zip` 464,808 B, `extras.zip` 2,258,980 B, `README.md` 17,640 B. Download URL `https://zenodo.org/api/records/16919911/files/<key>/content` (`links.self`) | same API JSON |
| Licence | Record: `cc-by-4.0`. README "License": annotations CC BY 4.0. "Images: Individual images retain their original institutional licenses." (BnF Gallica, BVMM/IRHT, Harvard, Stanford, …) | API JSON; record `README.md` |
| Content | 555 JPEGs (`images.zip` lists 555 members, no folder); `HORAE_LSv2_elements.csv` 22,964 rows, `;`-separated, **cp1252** (not UTF-8); polygon `[[x,y],…]` in absolute pixels | zip central directories read with HTTP range requests, and `metadata.zip` (3.9 MB) read on 2026-11-28 |
| Classes (`type_arkindex`) | single_page 852, text 896, text_line 13,879, rubrication 1,224, miniature 159, initial 3,542, decoration 2,412 (sub-classes in `class_name`, kept as attributes) | README "Annotation Types and Classes"; counts match the CSV |
| Matching | 546 page names in the CSV; 542 match an image (after NFC normalisation). 4 CSV names have no image, e.g. `…0020_lat_0020_p_046_049.jpg` vs image `…p_046-049.jpg`. 13 images have no annotation (bindings, fly leaves, 3 near-misses). Not guessed: those 17 pages are left out | `prep_data.py horae` run on the metadata, 2026-11-28 |
| After conversion | 542 pages, 22,711 boxes (18 degenerate polygons dropped, 19 clipped to the image) | same |
| Official split | **None in the files.** The README lists `metadata/train.csv, val.csv, test.csv`, but `metadata.zip` holds only `HORAE_LSv2_elements.csv`, `HORAE_LSv2_image_data.csv` and `labels.txt`. `extras.zip` has no split either | `metadata.zip`, `extras.zip` listings |
| Not used | `labels.zip` (545 YOLO files, a different 14-class ontology in `labels.txt` that includes "transfert" and "marginal medallion"); the CSV is the primary format per the README | `labels.txt` in `metadata.zip`; README "Data Format" |

### TextBite

| Fact | Value | Where read |
| --- | --- | --- |
| Record | **Zenodo 15746283, v1.0.2, 2025-06-26** (concept 15057330, latest version). It is the record the dataset's GitHub README "Download" table links, and the one E-B4-03 uses. The experiments row was approved with v1.0.1 (15113923, 2025-03-31); see "v1.0.1 vs v1.0.2" | https://zenodo.org/api/records/15746283, `/api/records/15746283/versions`; https://github.com/DCGM/textbite-dataset README at `a2359835` |
| File used | `textbite-dataset.zip` 11,699,948,641 B (md5 883ffea9f869c21644b95db4820c340d). Not downloaded whole: `prep_data.py textbite-fetch` reads its central directory and fetches `coco/dev.json`, `coco/test.json` and the 8,449 images (11,289,141,891 B compressed) with HTTP range requests through `E-B4-03/textbite_zip.py`. Every member is CRC-32 checked and the archive size is checked against the API; a whole-file md5 is not possible this way. `textbite-test-labels.zip` and `models.zip` are not needed | API JSON; central directory read 2026-11-28 |
| Licence | `cc-by-4.0` (record). Code repository: MIT | API JSON; https://github.com/DCGM/textbite-dataset (GitHub API `license.spdx_id`) |
| Content | v1.0.2: `{coco/dev.json, coco/test.json, images/ (8,449 JPG, 11,630,225,231 B), alto/, pagexml/}` (v1.0.1 had the same under a `textbite-dataset/` folder). Only `coco/` and `images/` are fetched | zip central directory (range requests), 2026-11-28 |
| Format | Extended COCO: one box per region, plus a top-level `relations` list linking the boxes of one segment (reading order). Converted to plain COCO: relations dropped (v1.0.2: 26,799 in dev, 4,113 in test, counted) | README of the GitHub repo "Overview"; `coco/*.json` read 2026-11-28 |
| Classes | `title`, `text`, `page-number`. v1.0.2: 0 title, 1 text, 2 page-number in both files. (v1.0.1's `test.json` had the ids in another order, with the same names on the same boxes.) `prep_data.py textbite` maps by name to 1 text, 2 title, 3 page-number, so either version gives the same COCO | `coco/dev.json`, `coco/test.json` of 15746283 and of 15113923 |
| Counts | dev 7,485 pages (918 handwritten), 119,062 boxes; test 964 pages (185 handwritten), 16,397 boxes (text 9,498, title 6,213, page-number 686) | same files |
| Official split | dev / test (the record and the paper, arXiv 2503.16664 Sec. 3: "The test subset contains 964 pages, of which 185 are handwritten") | Zenodo description; https://arxiv.org/abs/2503.16664 |
| v1.0.1 vs v1.0.2 | The same 25,349 files (top folder removed in v1.0.2); only `coco/dev.json` and `coco/test.json` differ by CRC. `test.json`: only category ids renumbered; images, boxes and relations identical. `dev.json`: same pages, boxes, class names and handwritten flags; 3 fewer relations (26,799 vs 26,802), which this pack drops anyway. After our conversion both versions give identical COCO, so `splits/textbite.json` holds for both | `coco/*.json` of both records, read 2026-11-28 |

Also see `cards/datasets/textbite.md`. The TextBite paper says the libraries make most documents
"publicly accessible for personal and research use" (Sec. 3.1), while the record states CC BY 4.0.

## Licences

| Item | Licence | Source |
| --- | --- | --- |
| HORAE-LSv2 annotations | CC BY 4.0 | Zenodo record 16919911 and its README "License" |
| HORAE-LSv2 images | **Per institution**, "users should verify specific image rights via provided IIIF URLs" | README "License" |
| TextBite | CC BY 4.0 | Zenodo record 15746283 (also 15113923) |
| Weights and code | As recorded by the earlier packs: DocLayout-YOLO code AGPL-3.0 with weights tagged apache-2.0; Aryn and heron apache-2.0; PaddleOCR-VL and PP-DocLayoutV2 apache-2.0 | `E-B2-02/README.md`, `E-B2-04/README.md`, `E-B6-01/README.md` |

Rule 7.5: the HORAE image terms are not one clear licence, so `setup.sh` downloads `images.zip` only
with `ACCEPT_HORAE_IMAGES=1`. Use is internal evaluation. No page of either dataset goes into `probe/`
or into a run folder (run folders hold metrics, page names and small JSONs only).

## Splits (fixed, committed in `splits/`)

`make_splits.py` wrote both files on 2026-11-28. It orders by `sha256("<tag>:<name>")`, not by
`random`, so the order does not depend on the Python version. `setup.sh` applies them and never
regenerates them.

- **HORAE-LSv2:** a manuscript-grouped split. The group is the file-name prefix before the folio
  part, following the README naming `{country}_{city}_{institution}_{shelfmark}_{folio}.jpg`. The rule
  gives 320 groups; the README counts 334 sources. Groups are filled in hash order into test
  (≥ 20 % of pages), then val (≥ 10 %), and the rest goes to train. Result: **train 378, val 55,
  test 109** pages. The test pages hold 4,366 boxes; one page has more than 100 GT boxes.
- **TextBite:** test is the official `test.json` (964 pages). val has 200 handwritten + 800 printed
  dev pages, which matches the sizes of the paper's validation set: "1,000 images (200 handwritten)",
  arXiv 2503.16664 Sec. 4. That page list is not published. train = dev minus val = **6,485** pages,
  and a sha256 of the train list is stored.
- **Training subsets:** `n10` and `n50` come in three draws `d0–d2`. For each draw the train pages
  are ordered by `sha256("subset-s0-d<d>:<name>")` and the first 10 or 50 are taken, so n10 ⊂ n50
  within a draw. `all` is the whole train split.

## Methods

### 1. Zero-shot transfer (no training)

| Method | Env, weights, predictor (all from the earlier pack) | Settings |
| --- | --- | --- |
| `doclayout-yolo` | `E-B2-02-doclayout-yolo`, released DocLayNet checkpoint, `E-B2-02/predict.py` | imgsz 1120, conf 0.001, iou 0.7, max_det 300 |
| `aryn-deformable-detr` | `E-B2-02-aryn-deformable-detr`, `Aryn/deformable-detr-DocLayNet` | conf 0.0, top 100 |
| `docling-heron` | `E-B2-02-docling-heron`, `docling-project/docling-layout-heron` | conf 0.0, max 300 |
| `paddleocr-vl` | `vlm-parser-paddleocr-vl`, PaddleOCR-VL + PP-DocLayoutV2, `E-B6-01/paddleocrvl_infer.py` | pipeline `v1`, orientation and unwarping off, pipeline default thresholds |

The detector settings are the same values as in `E-B2-02/run.sh` `method_settings()`; their sources
are in `E-B2-02/README.md`. `predict.py` names classes against a GT, so `setup.sh` writes a
DocLayNet-space copy of each test GT (same images, the 11 DocLayNet categories, no boxes). The
PaddleOCR-VL boxes are `layout_det_res.boxes`, the layout stage after its own thresholds and NMS, as
in E-B6-01. The full pipeline runs, so the VLM stage is included in the time. Prediction runs on the
original images.

### 2. Data-efficiency curve: DocLayout-YOLO fine-tuning

- Recipe and environment are E-B2-04's: the venv `e-b2-04-doclayout-yolo`, the clone at
  `32a8ec27`, and `train.py` with `--model m-doclayout --image-size 1120 --plot 1 --optimizer SGD
  --lr0 0.02` (DocLayout-YOLO `assets/script.sh` line 17, as `E-B2-04/train_yolo.sh`). Other
  `train.py` defaults are kept: momentum 0.9, warm-up 3 epochs, mosaic 1.0, patience 100, workers 4.
  The trainer accumulates gradients to nbs 64.
- **Start weights** (`INIT`):
  - `doclaynet` (default): the released DocLayNet checkpoint `doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt`, the same model as the zero-shot run.
  - `docsynth`: `doclayout_yolo_docsynth300k_imgsz1600.pt`, the `--pretrain` of the published DocLayNet command.
  - Both files are E-B2-04's, checked by sha256.
- **What changes from E-B2-04** (each run's `config.yaml` records it):
  - `--data` is a per-run tree registered in the clone's `cfg/datasets/` as `e-b7-03_<run>.yaml` (as E-B2-04 registers `doclaynet_kb`) and removed after training.
  - One GPU and `--batch-size 8` (E-B2-04: 8 per GPU).
  - The epochs and `--val-period` below.
  - `cwd` is the run's checkpoint folder.

| Size | Epochs | Val every | Images seen | Why |
| --- | --- | --- | --- | --- |
| n10 | 400 | 20 epochs | 4,000 | The fork warms up for at least 100 iterations (`trainer.py` line 331) and then steps the optimizer every 8 batches of 8 (nbs 64), so tiny sets need many epochs |
| n50 | 200 | 10 | 10,000 | same |
| all, HORAE (378) | 100 | 2 | 37,800 | |
| all, TextBite (6,485) | 40 | 1 | 259,400 | TextBite's YOLOv11 baseline stopped once val had not improved for 20 epochs (arXiv 2503.16664 Sec. 4.1); total epochs not stated |

The fork also validates in each of the last 10 epochs (`trainer.py` line 429). `best.pt` (the best
val fitness) is scored. Training uses resized copies, longest side 1600 px (`prep_data.py
yolo-images`), so the 5000–8000 px HORAE JPEGs are not decoded at full size every epoch. The trainer
resizes to 1120 anyway, so only the decode time changes. Prediction on the test split uses
`E-B2-04/predict_yolo.py` on the original images: imgsz 1120, conf 0.001, max_det 300.

The fine-tuned model learns all dataset classes: 7 for HORAE (including text_line and single_page),
3 for TextBite.

## Class mapping (ours, not official)

Model label lists:
- DocLayNet's 11 classes (all three E-B2-02 detectors output them after `predict.py`, which drops heron's 6 extra classes).
- PP-DocLayoutV2's 25 labels (`PP-DocLayoutV2/inference.yml`, as listed in `E-B6-01/convert_to_omnidocbench.py`).

The JSON files are the authority; the tables restate them. A list target copies the box once per
class, so a generic "Picture" box competes in each of those classes' AP. Boxes mapped to null count
only in the agnostic views.

**HORAE-LSv2** (mapped classes: text, rubrication, miniature, initial, decoration; text_line and
single_page have no model counterpart at that granularity):

| HORAE class | DocLayNet | PP-DocLayoutV2 |
| --- | --- | --- |
| text | Text, List-item | text, abstract, content, reference, reference_content, vertical_text, aside_text |
| rubrication | Title, Section-header | doc_title, paragraph_title |
| miniature, initial, decoration (each) | Picture | image, chart, seal |
| (null) | Caption, Footnote, Formula, Page-header, Page-footer, Table | header(_image), footer(_image), number, footnote, algorithm, table, formulas, figure_title, vision_footnote |

**TextBite** (mapped classes: text, title, page-number; running headers and footers are not
annotated, arXiv 2503.16664 Sec. 3.2):

| TextBite class | DocLayNet | PP-DocLayoutV2 |
| --- | --- | --- |
| text | Text, List-item, Caption, Footnote | text, abstract, content, reference, reference_content, vertical_text, aside_text, footnote, figure_title, vision_footnote |
| title | Title, Section-header | doc_title, paragraph_title |
| page-number | Page-header, Page-footer | number |
| (null) | Formula, Picture, Table | header(_image), footer(_image), image, chart, seal, algorithm, table, formulas |

DocLayNet has no page-number class. Page-header and Page-footer → page-number is a guess that also
counts running heads as false positives. The alternative is null (owner decision 3).

## Evaluation

Every view is scored by `E-B2-02/eval_coco.py` (pycocotools COCOeval bbox, default parameters,
maxDets 100, values in %). It is the same scorer as E-B2-02, E-B2-04 and every run here. Views
(`views.py build`):

| View | GT | Predictions | Runs |
| --- | --- | --- | --- |
| `mapped` | only the mapped classes | mapped by the table | all (primary) |
| `agnostic` | every box, one class "region" | every box, "region" | all |
| `agnostic-blocks` | HORAE without text_line and single_page | all boxes (fine-tuned: without its own text_line/single_page boxes) | HORAE |
| `native` | all dataset classes | the fine-tuned model's classes | fine-tuning |

`agnostic` is the literal "all classes merged" request. On HORAE it is dominated by 2,683 text-line
GT boxes that no layout detector predicts, so `agnostic-blocks` is the region-level comparison. The
same views are computed for zero-shot and fine-tuned models, so the curve and the zero-shot points
share one axis.

`metrics.json` holds the scorer output of each view under `scores.<view>` (`coco-map`,
`coco-map-50`, `coco-map-75`, `per_class_ap`). It also records train pages, draw, epochs, wall
seconds and `gpu_hours`. TextBite's official metric is a pixel Rand index over text pixels
(`cards/metrics/pixel-rand-index.md`); it is not computed here. The paper's Table 2 also gives box
mAP for its YOLOv11 detector (split not checked). Comparing with it is for `notes.md` after a
`read_paper` lead, not this pack.

## GPU budget (UNVERIFIED estimates)

Assumptions:
- Training at ~55 img/s at 1120 px on one A100 (E-B2-04's own UNVERIFIED assumption).
- Validation at ~100 img/s, plus ~10 s per validation pass.
- `predict_yolo.py` at 5–10 img/s on full-size pages.
- E-B2-02 predictors at 10–20 img/s.
- PaddleOCR-VL at 2.7–8 s/page (E-B6-01 estimates 1–3 h for 1,355 pages).

| Run | Runs | GPU-h each | GPU-h total |
| --- | --- | --- | --- |
| zero-shot detector, HORAE test (109 pages) | 3 | ~0.05 | 0.15 |
| zero-shot detector, TextBite test (964) | 3 | ~0.1 | 0.3 |
| zero-shot PaddleOCR-VL, HORAE | 1 | 0.1–0.25 | 0.25 |
| zero-shot PaddleOCR-VL, TextBite | 1 | 0.7–2.1 | 2.1 |
| fine-tune HORAE n10 / n50 (3 draws each) | 6 | 0.1 / 0.15 | 0.75 |
| fine-tune HORAE all | 1 | ~0.4 | 0.4 |
| fine-tune TextBite n10 / n50 (3 draws each; val 1,000 pages dominates) | 6 | ~0.25 | 1.5 |
| fine-tune TextBite all | 1 | ~1.6 | 1.6 |
| **Total (default)** | 22 | | **~7 (≤ 14 with 2x margin)** |
| `SHORT=1` smoke | 10 | | ~0.3–0.5 |
| optional second curve `INIT=docsynth` | 14 | | +4.3 |

Every run writes its measured `gpu_hours`; `run.sh` prints its own per-GPU estimate before starting.
If the measured numbers come out much higher, cut in this order:
1. draws `d1 d2` (`DRAWS=d0`, saves ~1.5 h)
2. PaddleOCR-VL on TextBite (`ZS_METHODS` without it, saves up to 2.1 h)
3. fewer TextBite-all epochs (`EPOCHS=20 bash job.sh ft:textbite:all:d0`)

GPU memory: one job per GPU. YOLOv10m at batch 8 / 1120 px is expected to fit in 32 GB (E-B2-04,
UNVERIFIED). The detectors and PaddleOCR-VL need far less (E-B2-02, E-B6-01).

## Disk

| Item | Size |
| --- | --- |
| HORAE | `images.zip` 1.53 GB kept, plus 1.54 GB extracted, plus ~0.3 GB training copies (UNVERIFIED) |
| TextBite | no zip on disk; images 11.63 GB + coco 0.04 GB in `$DATA_ROOT/textbite/raw/v1.0.2/` (shared with E-B4-03, which needs the 964 test images only), plus ~4–5 GB training copies (UNVERIFIED) |
| Peak | ~17 GB for TextBite (`setup.sh` checks for 18 GB free), ~3.4 GB for HORAE |
| Final | ~17 GB |
| Per run | up to ~0.2 GB of predictions and checkpoints (YOLO `best.pt`/`last.pt` ~0.16 GB each, E-B2-04) under `$DATA_ROOT/_checkpoints/E-B7-03/` |

## What success looks like

- 22 run folders with `status: done` and `mapped`, `agnostic` (and `agnostic-blocks` / `native`) scores.
- The `summarize.py` table gives, per dataset, the zero-shot mAP of 4 methods and the fine-tuned mAP
  at 10 / 50 / all pages, with the spread over 3 draws.
- `view_stats.json` shows no unknown labels, and every view has predictions, or the empty one is explained.

## Known risks

1. **The mapping decides the mapped score.** Both tables are our own. The agnostic views are mapping-free.
2. **HORAE grouping is approximate**, so pages of one manuscript may land in two splits (320 groups vs 334 sources).
3. **maxDets 100:** pages with more than 100 GT boxes are capped by the shared scorer: 1 HORAE test page in the
   agnostic view, a few TextBite pages (26 of 7,485 dev pages have more than 100 boxes). The scorer is kept
   unchanged for comparability.
4. **No class-agnostic NMS:** in the agnostic views, overlapping boxes of different predicted classes stay as
   duplicates, which costs precision. This is a property of the "merge all classes" protocol.
5. **heron's 6 extra classes** (Form, Key-Value Region, …) are dropped by `E-B2-02/predict.py` before any view.
6. **PaddleOCR-VL thresholds:** its layout stage keeps only boxes above its per-class thresholds (0.4–0.5),
   which lowers COCO mAP compared with low-threshold detectors (E-B6-01 risk 3). `LAYOUT_THRESHOLD=0.05` would
   show the ceiling (UNVERIFIED that a float is accepted).
7. **EXIF orientation:** cv2 (YOLO) applies it, PIL (HF processors) does not. The converters count images with
   an orientation tag other than 1 (`exif_orientation_not_1` in `convert_stats*.json`). If that count is not 0,
   check those pages.
8. **Small-data schedule:** n10 / n50 epochs are our choice, not a published recipe; `train_results.csv` shows
   whether val mAP had flattened.
9. **Implicit download:** the fork's AMP check fetches `yolov8n.pt` (Ultralytics, AGPL) into each run's
   checkpoint folder (E-B2-04 README).
10. `experiments/README.md` says packs use at most 3 GPUs. This pack uses up to 4, one independent job each,
    as the owner's DGX allows. Set `GPUS="0 1 2"` to keep to 3.

## UNVERIFIED (also marked in the scripts where they act)

- All GPU-hours, img/s, memory and training-copy sizes above.
- That the fork's `check_file` finds `e-b7-03_<run>.yaml` in `cfg/datasets/`, as E-B2-04 relies on for `doclaynet_kb`.
- That the fork transfers the 11-class DocLayNet checkpoint into a 7- or 3-class head (the standard
  Ultralytics behaviour when `data` has another `nc`). Check the first lines of `log.txt` for the transfer count.
- That the HORAE CSV `width`/`height` equal the JPEG sizes. `setup.sh` measures this and drops mismatched pages.
- That Zenodo keeps answering range requests with 206 for the TextBite archive (it did on 2026-11-28).
- That `paddleocrvl_infer.py`'s `input_path` naming works with the HORAE file names, which hold non-ASCII
  characters (é, è, É). `views.py named-from-paddle` stops on any mismatch.

## What was tested here (no GPU, no dataset images)

- `bash -n` on all shell scripts and `python3 -m py_compile` on all Python files.
- `prep_data.py horae` and `textbite` on the real `metadata.zip` CSV and the real `coco/dev.json` /
  `test.json`, read on 2026-11-28 (image checks skipped). These runs gave the counts above and the
  committed split files.
- `apply-split`, `pseudo-gt`, `pagelist`, `yolo-images`, `yolo-labels` and `yolo-set` on that output,
  with blank stand-in images.
- `views.py` and `E-B2-02/eval_coco.py` (pycocotools 2.0.11) on synthetic predictions for all three sources.
- `job.sh` end to end for one zero-shot and one fine-tuning job, with stub predictors and trainer, in a
  scratch copy of the repository. This produced complete run folders.
- `run.sh DRY_RUN=1`, with and without `SHORT=1`.
- `prep_data.py textbite-fetch` against the live v1.0.2 archive: central directory read through `E-B4-03/textbite_zip.py`, and the size gate refusing a wrong expected size. No image was fetched.

## Owner decisions

1. **HORAE images:** accept the per-institution image terms for internal research use (`ACCEPT_HORAE_IMAGES=1`)?
2. **TextBite version:** the pack uses v1.0.2 (15746283, latest, linked by the GitHub README, the same as
   E-B4-03). The approved row named v1.0.1 (15113923); after conversion both give identical COCO. Note the
   change in `resources/experiments.csv` if wanted.
3. **Mapping choices:** DocLayNet Page-header/Page-footer → TextBite page-number (or null), and Picture → all
   three HORAE decoration classes (or miniature only).
4. **Start weights:** `INIT=doclaynet` (default) only, or also the `docsynth` curve (+4.3 GPU-h)?
5. **Splits:** our HORAE split is not the authors' (theirs is not in the files). Ask the authors for
   `train/val/test.csv` if a comparable split matters.

## Sources

- Zenodo API, read 2026-11-28:
  - https://zenodo.org/api/records/16919911 (files, md5, licence, description)
  - https://zenodo.org/api/records/15113923, https://zenodo.org/api/records/15746283 and `/api/records/15746283/versions`
- HORAE-LSv2 `README.md` from the record (md5 066c9514…179a): "Dataset Structure", "Annotation Types and
  Classes", "Data Format", "Technical Notes", "License".
- HORAE-LSv2 `metadata.zip` and `extras.zip` contents, and the `images.zip` listing; TextBite zip listings
  (HTTP range requests with `experiments/shared/doclaynet_zip.py` `RangeFile`).
- `experiments/E-B4-03/textbite_zip.py` and `E-B4-03/README.md` (TextBite v1.0.2 layout and range download; used by path, not edited).
- TextBite paper: https://arxiv.org/abs/2503.16664 (Sec. 3, 3.2, 4, 4.1). Repository:
  https://github.com/DCGM/textbite-dataset at `a2359835` (README; `baselines/yolo.py`).
- DocLayout-YOLO at `32a8ec276b3d79bf40561c4bc4b8e21ef32ac6fd`: `train.py` (arguments, `name`,
  `data=f'{args.data}.yaml'`), `doclayout_yolo/engine/trainer.py` lines 306 (accumulate), 331 (warm-up),
  429 (validation schedule), and `doclayout_yolo/cfg/default.yaml` (nbs 64, val_period, close_mosaic 10).
- Earlier packs: `experiments/E-B2-02/README.md`, `E-B2-04/README.md`, `E-B6-01/README.md`, and their scripts named above.
- `cards/datasets/textbite.md` (scout card, 2026-11-28).
