# E-B5-03 — Historical tables on GloSAT (Table Transformer, zero-shot and fine-tuned)

> **Budget.** No gate is crossed: download **2.5 GB** (GloSAT `datasets.zip` 1.93 GB + 5 TATR weight files
> 0.58 GB + ResNet-18 45 MB), **about 2 GPU-hours for everything (UNVERIFIED estimate)**, one GPU per step,
> well under 32 GB. Approved for the DGX on 2026-11-28 (`resources/experiments.csv`, row E-B5-03).
> Run `SMOKE=1` first: every run writes its wall time as `gpu_hours` in `metrics.json`.

## Question

What do the released Table Transformer (TATR) weights score on GloSAT historical tables, and how much does
fine-tuning on GloSAT's training split add? (experiments.csv, E-B5-03, kind `compare`.)

## Running

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
cd "$KB_ROOT/experiments/E-B5-03"
bash setup.sh                          # venv, code, weights, GloSAT, conversion, strict weight check
CUDA_VISIBLE_DEVICES=0 SMOKE=1 bash run.sh   # short check of every step, run folders end in -smoke
CUDA_VISIBLE_DEVICES=0 bash run.sh           # all four steps, default schedule
```

Steps (`STEPS=...`): `det-zeroshot`, `str-zeroshot` (one run per structure model), `det-ft`, `str-ft`.
`src/main.py` trains on one GPU only (no distributed code in it), so with two GPUs run two shells:
`CUDA_VISIBLE_DEVICES=0 STEPS="det-zeroshot det-ft" bash run.sh` and
`CUDA_VISIBLE_DEVICES=1 STEPS="str-zeroshot str-ft" bash run.sh`.
Other knobs: `EPOCHS` (default 20, the configs' value), `STR_MODELS`, `STR_INIT` (default `v1.1-all`),
`NUM_WORKERS` (4), `TATR_EVAL=0`, `POOL` (CPU processes for GriTS), `EDGE_TOL` (see "Structure ground truth";
changing it needs `rm $DATA_ROOT/glosat/prepared/.ok` and `bash setup.sh`).

## Files

| File | Purpose |
| --- | --- |
| `setup.sh` | Creates `$DATA_ROOT/_envs/tatr`, clones both repositories at pinned commits into `$DATA_ROOT/_src/`, downloads and checks weights and GloSAT, extracts `datasets/Train` and `datasets/Test`, checks file counts, runs `prepare_glosat.py`, and loads every checkpoint with `strict=True`. Stops on any failure. Safe to re-run. |
| `common.sh` | Paths, commits, weight revisions, crop margins. |
| `prepare_glosat.py` | GloSAT → COCO json (detection GT), TATR VOC layouts for training, per-table structure GT, `splits.json`, `stats.json`. |
| `predict_detection.py` | TATR detection → COCO results JSON, plus GloSAT-style ICDAR XML for GloSAT's own scorer. |
| `predict_structure.py` | TATR structure on ground-truth table crops → objects and cells (repository post-processing). |
| `score_grits.py` | GriTS_Top / GriTS_Loc with TATR's `src/grits.py`; writes predicted cells as GloSAT ICDAR XML. |
| `runinfo.py` | `config.yaml`, `metrics.json`, per-epoch table from the training log. |
| `run.sh` | The four steps; one run folder each. |

Detection is scored with the shared scorer `experiments/E-B2-02/eval_coco.py` (pycocotools COCOeval bbox,
default parameters), called by path.

## Data: GloSAT Historical Measurement Table Dataset

| Item | Value | Where read (2026-11-28) |
| --- | --- | --- |
| Record | Zenodo 10.5281/zenodo.5363457, version 1, published 2021-09-01, creators S. E. Middleton, J. Ziomek | https://zenodo.org/api/records/5363457 |
| Files (3) | `datasets.zip` 1,929,000,920 B, md5 `eaa0fc13767862b752604bb91210e98e`; `models.zip` 3,271,985,790 B, md5 `170318fe6ebc0353c82e1cc1269540ec`; `LICENSE` 2,044 B, md5 `a23038c94120c4eb1f5297ad0fee49d6` (total 5.20 GB, as in `resources/storage.csv`) | same API record, `files` |
| Downloaded here | `datasets.zip` and `LICENSE` only. `models.zip` holds the authors' CascadeTabNet/MMDetection checkpoints (`cascadetabnet_epoch_14.pth`, `model_*_GloSAT.pth`, `model_*_ICDAR.pth`, `model_*_both.pth`, `hrnetv2_w32-dc9eeb4f.pth`, `README.md`) and is not needed. | zip central directory (see note) |
| Licence | Zenodo metadata `bsd-3-clause-attribution`. The record's `LICENSE` file is BSD-3-Clause text with an added clause 3: publications using the data must acknowledge the University of Southampton and cite the HIP-2021 paper. **Conflict:** the GitHub README badge (added in 2025) says CC BY 4.0. Both allow research use with attribution; the Zenodo `LICENSE` file is the one recorded. | API `metadata.license`; `https://zenodo.org/api/records/5363457/files/LICENSE/content`; https://github.com/stuartemiddleton/glosat_table_dataset README line 2 |
| Images | 500 scanned pages from ship logs and land station records (UK Met Office, US NOAA, weatherrescue.org), 9 sources, 710 tables, 573 headers | GitHub README table; HIP-2021 paper Table 1 |
| `datasets.zip` contents | `datasets/Train/` and `datasets/Test/`, each with `JPEGImages/`, `ImageSets/{train,test}set.txt`, and `Coarse/` and `Fine/` with `ICDAR/`, `Transkribus/`, `VOC_with_headercells/`, `VOC_without_headercells/`; `datasets/GloSAT_dataset_{coarse,fine}/<source>.zip` (the same data per source, 9 zips each); `datasets/README.md` | zip central directory; `datasets/README.md` |
| Official split | **Train 371 pages, Test 129 pages** ("Train/Test split used for HIP 2021 paper"). The paper says 75/25 and "129 test, 371 train". | `datasets/README.md`; HIP-2021 paper Sec. 4 and Table 2 |
| Split quirks | `Test/JPEGImages/257.jpg` (512,935 B) and `Train/JPEGImages/257.jpg` (626,259 B) are different images with the same name, so this pack names pages `test-<n>` / `train-<n>`. `Test/Fine/` has 128 files: page 257 has no Fine (individual-cell) annotation. | zip central directory |
| Val | GloSAT has none; `src/main.py` needs one for training. Seeded carve-out: `random.Random(0).sample` of 10% of the Train stems (37 pages), written to `$DATA_ROOT/glosat/prepared/splits.json` and copied into every run folder. Used only for the trainer's per-epoch AP; the scored checkpoint is the last epoch. | this pack |

Note on how the contents were verified: the zip index was read without downloading the archive, with HTTP
range requests on the zip central directory (≈0.6 MB), plus the 1 kB `datasets/README.md`, the two
`ImageSets` lists and a few annotation files; images were not fetched.

### Annotation format

- **ICDAR** (`<document type=...><table type=...><Coords points=.../><cell start-row end-row start-col end-col [header="true"]><Coords/>`):
  cTDaR-19 schema extended with `header`, page type and table style (HIP-2021 paper Sec. 3). `end-row` /
  `end-col` are exclusive (GloSAT `dla/src/xml_utils.py` `xml_add_cell`; confirmed on `Test/Coarse/ICDAR/0.xml`,
  where a 1×1 cell has `end = start + 1` and the cells tile the grid with no overlap).
- **VOC** classes `full_table`, `table_body`, `cell`, `header`, `heading` (repository README "change default
  classes"; `datasets/README.md`). The VOC `<size>` is wrong (1000×1000 for a 2211×2870 page), so this pack reads
  image sizes from the JPEG files.
- **Transkribus** PAGE XML (`TableRegion`, `TableCell row col rowSpan colSpan`), no text (`TextEquiv` absent).
- **Coarse vs Fine**: Fine = one cell per value; Coarse = "coarse segmentation cells" that group several rows
  of values following the ruling lines (HIP-2021 paper Sec. 3, Fig. 3).
- **No cell text anywhere** (ICDAR, VOC and PAGE files hold boxes only).

### GloSAT's own evaluation protocol

From the HIP-2021 paper (https://www.southampton.ac.uk/~sem03/HIP_2021.pdf, Sec. 4) and the repository README:
- Table structure: cTDaR-19 **weighted-average F1** over IoU {0.6, 0.7, 0.8, 0.9}, weights = IoU (paper eq. 1),
  on cell boxes, without the cTDaR track-B adjacency/blank-cell rules; plus a **row/col F1** on ruling lines
  (match if within d = 20% of the mean cell width/height). Reported with and without automatic table detection
  ("table provided" vs "table detected").
- Table detection: precision/recall/F1 from `dla/src/eval_ICDAR.py --IoU_threshold 0.1` (README "Infer and evaluate").
- Scripts: `dla/src/eval_ICDAR_wF1.py`, `eval_rows_n_cols_only.py`, `eval_ICDAR.py`. Their argparse order is
  `gt output`; the README examples pass the result folder first. This pack follows the argparse names.
  `eval_ICDAR_wF1.py` does not reset its counts between IoU levels (it accumulates TP/FP/FN over the four
  levels before each F1); kept as written.

This pack's primary metrics are COCO mAP (detection) and GriTS (structure). GloSAT's own metrics are run on the
same predictions with GloSAT's scripts as a secondary view (`glosat_protocol` in `metrics.json`), so the
comparison with the numbers GloSAT reports can be made in `notes.md` through `read_paper` leads.

## Method and weights

| Item | Value | Where read |
| --- | --- | --- |
| Code | https://github.com/microsoft/table-transformer, commit `16d124f616109746b7785f03085100f1f6247575` (main, 2023-09-07; repository archived) | GitHub API |
| Code licence | MIT | GitHub API `license.spdx_id`, `LICENSE` |
| Detection weights | `pubtables1m_detection_detr_r18.pth`, 115,341,438 B, sha256 `531980d1…4e4d208`, HF `bsmock/tatr-pubtables1m-v1.0` rev `ecadece2…` | table-transformer README "Pre-trained Model Weights"; HF API `?blobs=true` |
| Structure weights | v1.0 `pubtables1m_structure_detr_r18.pth` (same repo, sha256 `8df69515…ba39d5`); v1.1 `TATR-v1.1-{All,Pub,Fin}-msft.pth` from `bsmock/TATR-v1.1-{All,Pub,Fin}` (revs `30e6112e…`, `865c1f9c…`, `07b1843f…`; sha256 `9213f2dc…`, `8147ced2…`, `4cf858f8…`) | same README table; HF API |
| Weights licence | MIT for all four HF repos | HF API `cardData.license`; model cards "License: MIT" |
| Training data of weights | detection and v1.0/v1.1-Pub: PubTables-1M; v1.1-Fin: FinTabNet.c; v1.1-All: both | README; model cards |
| Architecture | DETR, ResNet-18 backbone; 15 queries (detection), 125 (structure) | `src/detection_config.json`, `src/structure_config.json` |
| Input size | detection: longest side 800 (`MaxResize(800)`); structure: longest side 1000 (`MaxResize(1000)`); ImageNet mean/std | `src/inference.py` `detection_transform`, `structure_transform` |
| Crop margin (structure) | v1.1: 5 px ("trained to work best on tightly cropped table images (5 pixels or less)"); v1.0 and fine-tuned: 10 px (`src/inference.py` `objects_to_crops` default) — **UNVERIFIED** that 10 px matches v1.0 training | v1.1 model cards; `src/inference.py` |
| ImageNet ResNet-18 | `detr/models/backbone.py` builds the backbone with `pretrained=True`, so torchvision fetches `resnet18-f37072fd.pth` every time a model is built; `setup.sh` fetches it once into `$DATA_ROOT/_weights/torch` and checks the sha256 prefix | torchvision v0.14.1 `models/resnet.py` |

Not used: the Hugging Face Transformers conversions `microsoft/table-transformer-detection`,
`microsoft/table-transformer-structure-recognition` and `microsoft/table-transformer-structure-recognition-v1.1-{all,pub,fin}`
(all MIT, HF API). The task asks for the repository's training command and GriTS code, which work on the
`.pth` files. Their `preprocessor_config.json` differs from the repository for v1.1 (`longest_edge` 800 instead of
`MaxResize(1000)`); this pack follows the repository.

Safety check added: `src/main.py get_model` loads only the checkpoint keys whose names and shapes match and
ignores the rest silently. `tatr_common.load_model` (used for all predictions and by `setup.sh`) loads with
`strict=True`, so a wrong checkpoint fails instead of running with random heads.

### 1. Detection (step `det-zeroshot`, and `det-ft` after training)

- Ground truth: the table boxes (`<table><Coords>`) of `Test/Coarse/ICDAR` (129 pages; the Fine files have the
  same tables), COCO json with one category `table`.
- Predictions: all 15 queries per page, score = best non-"no object" class probability (as
  `detr/models/detr.py PostProcess`, which the repository's own COCO evaluation uses). TATR's two classes
  `table` and `table rotated` are both mapped to `table` (GloSAT has no rotated class).
- Scored: COCO mAP@[.5:.95], mAP@.5, mAP@.75 with `../E-B2-02/eval_coco.py`. Secondary: GloSAT
  `eval_ICDAR.py` P/R at IoU 0.1 and 0.5 on boxes with score ≥ 0.5 (`src/inference.py detection_class_thresholds`);
  cross-check: the repository's `python main.py --mode eval --data_type detection ...` on the same test pages.

### 2. Structure (step `str-zeroshot` for v1.0, v1.1-All, v1.1-Pub, v1.1-Fin; `str-ft` after training)

Input: ground-truth table box + margin, cropped from the page ("table provided", as GloSAT's "No automated table
detection" rows and as TATR's PubTables-1M structure evaluation on table crops).
Objects → cells with the repository's `src/eval.py objects_to_cells` (class thresholds 0.5,
`src/postprocess.py`), without words.

**Structure ground truth (what can be mapped).** GloSAT's logical row/column numbers cannot be used as they are:
in the Fine files header cells and body cells are numbered independently (e.g. `Test/Fine/ICDAR/0.xml`, third
table: header columns 11–14, body columns 0–3, and overlapping row numbers; in a sample of 28 tables on 15 pages,
20 Fine tables had such clashes and 0 Coarse tables). `prepare_glosat.py` therefore rebuilds the grid from the cell boxes:
all cell edges closer than `EDGE_TOL` = 15 px are one row/column boundary (header and body edges of the same
ruling line differ by up to ~9 px on page 0; 20 px starts merging real rows). On the sample this gave grids with
no holes and no overlaps, and the same column count from the Fine and the Coarse cells for 26 of 28 tables.
This procedure is the pack's own; its counts go to `stats.json` (`data_stats.json` in each run folder).

| TATR class (`src/main.py get_class_map`) | From GloSAT | Note |
| --- | --- | --- |
| `table` | grid extent | |
| `table row`, `table column` | one per rebuilt grid row / column, full table width / height | |
| `table column header` | top block of rows whose every slot is a `header="true"` cell | GloSAT headers are column headers (paper Fig. 2) |
| `table spanning cell` | every cell spanning >1 grid row or column | grid-aligned box |
| `table projected row header` | **cannot be mapped**: GloSAT has no such label | never in GT; predictions of it still pass through TATR post-processing |

**What is scored.**
- **GriTS_Top** and **GriTS_Loc** (TATR `src/grits.py`, mean over tables, also "simple"/"complex" as in
  `src/eval.py compute_metrics_summary`), against the Fine cells (primary; 128 test pages) and the Coarse cells
  (secondary; 129 pages; Coarse cells merge text rows, so TATR, which predicts one row per text line, is expected
  to score low by construction). GriTS_Loc compares predicted cell boxes with the annotated cell boxes.
- **GriTS_Con is not computed**: GloSAT has no cell text, so it would compare empty strings.
- Also reported: the same summary on tables whose rebuilt grid covers ≥ 90% of the table box
  (`summary_grid_coverage_ge_0.9`); some Fine tables are annotated only partly (e.g. page 0, fourth table: header
  cells only).
- Secondary: GloSAT `eval_ICDAR_wF1.py` and `eval_rows_n_cols_only.py` on the predicted cells. Their row/col F1 reads
  the ICDAR `start-row`/`start-col` numbers, so with GloSAT's own Fine numbering it is below 1 even for a perfect
  copy of the ground truth (row F1 0.945, col F1 0.994 on the 3 sample test pages); treat it as GloSAT's view, not as ground truth.
- Cross-check: the repository's `python main.py --mode eval --data_type structure ... --table_words_dir <empty word lists>`
  on the converted test crops (10 px margin for all models). Here the ground-truth cells also pass through TATR
  post-processing, which differs from the primary GriTS above.

### 3. Fine-tuning (steps `det-ft`, `str-ft`)

Command, from the table-transformer README ("Model Training"; "Fine-tuning and Other Model Training Scenarios":
`--model_load_path` plus `--load_weights_only`), run in `src/`:

```bash
python main.py --data_type detection --config_file detection_config.json --data_root_dir $DATA_ROOT/glosat/prepared/tatr_det \
  --model_load_path <pubtables1m_detection_detr_r18.pth> --load_weights_only --model_save_dir <ckpt> \
  --epochs 20 --checkpoint_freq 20 --num_workers 4 --device cuda
python main.py --data_type structure --config_file structure_config.json --data_root_dir $DATA_ROOT/glosat/prepared/tatr_str \
  --model_load_path <TATR-v1.1-All-msft.pth> --load_weights_only --model_save_dir <ckpt> \
  --epochs 20 --checkpoint_freq 20 --num_workers 4 --device cuda
```

- Hyperparameters stay those of the configs: AdamW lr 5e-5, backbone lr 1e-5, weight decay 1e-4, batch 2,
  StepLR every epoch ×0.9, clip 0.1, seed 42, 20 epochs; the repository's train augmentations
  (`src/table_datasets.py get_detection_transform` / `get_structure_transform`). Changed: `--num_workers 4`
  (config 1; loader speed only), `--checkpoint_freq` = epochs (keeps only the last per-epoch file).
- Data layout as `src/main.py get_data` expects: `<root>/{train,val,test}/*.xml`, `<root>/images/*.jpg`,
  `<root>/{split}_filelist.txt`. Detection: whole pages, one `table` box per table. Structure: Fine cells only,
  table crops with a 40 px margin (training crops again with `TightAnnotationCrop` 10 or 30 px).
- The 20-epoch schedule was set for PubTables-1M (≈460k pages); on 334 GloSAT pages it is ~3,300 steps. Longer
  schedules: `EPOCHS=N` (run name gets `-e<N>`).
- `SMOKE=1`: 1 epoch on 16 train / 8 val images (`--train_max_size`, `--val_max_size`), predictions on 10 test pages.
- Scored checkpoint: `model_<epochs>.pth` (last epoch), with the same pipeline as zero-shot (fine-tuned structure
  model with a 10 px margin).

## Environment

`$DATA_ROOT/_envs/tatr`, Python 3.10, pip versions taken from `environment.yml` at the pinned commit
(conda file: python 3.10.9, pytorch 1.13.1, torchvision 0.14.1, numpy 1.24.2, pandas 1.5.3, scikit-learn 1.2.1,
scipy 1.10.1, scikit-image 0.20.0, matplotlib 3.7.0, Pillow 9.4.0, Cython 0.29.33, tqdm 4.65.0,
editdistance 0.6.2, PyMuPDF 1.21.1, pycocotools 2.0.6). Deviations: venv instead of conda (no Docker/conda rule);
`pycocotools==2.0.7` (2.0.6 has no wheel on PyPI, only an sdist); `packaging==23.0` added (imported by
`detr/util/misc.py`). torch 1.13.1 from PyPI is the CUDA 11.7 build (its requirements list `nvidia-*-cu11`
11.7 wheels, PyPI JSON); other builds via `TORCH_INDEX_URL` + `TORCH_PINS`, e.g.
`--extra-index-url https://download.pytorch.org/whl/cu116` (https://pytorch.org/get-started/previous-versions/, v1.13.1).
`environment.yml` says `cudatoolkit==11.8.0` with pytorch 1.13.1; that pairing is not used here.

## Outputs

Run folders `$KB_ROOT/runs/<YYYYMMDD>-experimenter-<name>/` with `config.yaml`, `command.txt`, `env.txt`,
`log.txt`, `metrics.json`, `notes.md`, plus `data_stats.json`, `splits.json`, scorer outputs, GloSAT script outputs
and (training runs) `train_epochs.json` and the config used. Names: `tatr-det-pub1m-glosat`,
`tatr-str-{v1.0,v1.1-all,v1.1-pub,v1.1-fin}-glosat`, `tatr-det-ft-glosat`, `tatr-str-ft-v1.1-all-glosat`.
Metric keys: detection `coco-map`, `coco-map-50`, `coco-map-75` (percent, from the shared scorer); structure
`grits-top`, `grits-loc` (fraction 0–1; slugs not yet in `cards/metrics/`, the curator maps them).
Predictions stay in `$DATA_ROOT/_preds/E-B5-03/`, checkpoints in `$DATA_ROOT/_checkpoints/E-B5-03/`.

## Expected GPU-hours (UNVERIFIED)

No throughput was measured. Guesses for one A100: zero-shot detection on 129 pages plus the cross-check
≈ 0.05 h; each zero-shot structure model ≈ 0.1–0.3 h of wall time (GPU time is small; GriTS on large grids runs on
CPU); detection fine-tune 20 epochs × 334 pages ≈ 0.3–0.5 h; structure fine-tune 20 epochs × ~470 crops ≈
0.4–0.6 h. **Total ≈ 2 GPU-hours** (range 1–3). Memory: DETR-R18 at batch 2 and ≤1,100 px is expected to need a
few GB (UNVERIFIED). Disk: ≈ 10 GB (venv ≈ 5 GB with the CUDA libraries, data 2.9 GB, prepared crops ≈ 0.3 GB,
weights 0.6 GB, checkpoints ≈ 1 GB).

## What success looks like

- All four steps finish; `metrics.json` holds COCO mAP for both detection runs and GriTS_Top/Loc (Fine and Coarse)
  for five structure models; `stats.json` shows few dropped cells and few partly annotated tables.
- The fine-tuned runs change the score by a measured amount against their zero-shot start points, on the same
  test pages and scorer.

## Known risks

- Grid rebuild: tables with skewed or hand-drawn ruling lines may get extra or merged rows at 15 px; check
  `data_stats.json` (`cells_collapsed_by_tol`, `fine_vs_coarse_same_n_cols_*`) before trusting GriTS.
- Header/body numbering clash in GloSAT Fine files affects GloSAT's own row/col metric (see above).
- Test set is small (129 pages, ~180 tables expected); differences of one or two points may be noise.
- 125 structure queries may be fewer than the objects of very large tables (`tables_with_more_than_125_structure_objects`).
- Page images are large scans (e.g. 2211×2870); TATR resizes to 800 (detection) / 1000 (structure) longest side.
- GloSAT pages come from 9 sources; the repository's split script (`construct_VOC.py`) samples 75% of each
  source, while the val carve-out here is not stratified by source.

## UNVERIFIED

- GPU-hours, memory and disk numbers above.
- That the four structure checkpoints load into the model built from `src/structure_config.json` (checked by
  `setup.sh` with `strict=True` before anything runs; if a v1.1 file fails, its config differs and that model is skipped).
- The 10 px crop margin for v1.0 and the fine-tuned model; the input size the v1.1 models were trained at
  (repository `MaxResize(1000)` vs HF `longest_edge` 800).
- Whether pycocotools 2.0.7 vs 2.0.6 changes any number (not expected).
- Whether TATR's `main.py --mode eval` runs cleanly on this data (it is a cross-check; failures are logged, not fatal).
- The 15 px edge tolerance was chosen on 15 pages whose annotation files were fetched for inspection (4 test,
  11 train; tried 8, 12, 15, 20 px), not on the full set.

## Decisions for the owner

1. **Licence wording**: Zenodo/LICENSE say BSD-3-Clause with an attribution clause, the GitHub README badge says
   CC BY 4.0. Both permit this use; any publication must cite the HIP-2021 paper (LICENSE clause 3). Download is on.
2. **Primary structure ground truth**: Fine cells (individual values) are primary, Coarse secondary. Swap if the
   B5 report cares about GloSAT's coarse "semantic" cells.
3. **Grid rebuild** instead of GloSAT's own row/column numbers (needed because of the numbering clash); accept or
   ask for another rule.
4. **Fine-tuning schedule**: the configs' 20 epochs (≈3,300 steps). Longer runs (`EPOCHS=100`) fit the budget.
5. **Structure init** for fine-tuning: v1.1-All (default) or v1.0 (`STR_INIT=v1.0`).
6. **Scored checkpoint**: the last epoch (no model selection on test; val is only logged).

## Sources

- GloSAT record: https://zenodo.org/api/records/5363457 (metadata, files, checksums, licence id); LICENSE:
  https://zenodo.org/api/records/5363457/files/LICENSE/content
- GloSAT code: https://github.com/stuartemiddleton/glosat_table_dataset (commit `5cb52d2abbdf09a3a2430c4c42fbec8e550627c5`):
  README (split, scripts, classes), `dla/src/xml_utils.py`, `construct_VOC.py`, `eval_ICDAR.py`, `eval_ICDAR_wF1.py`,
  `eval_rows_n_cols_only.py`
- GloSAT paper: Ziomek and Middleton, HIP-2021, preprint https://www.southampton.ac.uk/~sem03/HIP_2021.pdf (Sec. 3–4,
  Tables 1–2, eq. 1). Later paper listed in the GloSAT README (not read): https://doi.org/10.1007/s10032-025-00562-6
- TATR: https://github.com/microsoft/table-transformer (commit `16d124f6…`): README, `environment.yml`,
  `src/main.py`, `src/eval.py`, `src/grits.py`, `src/postprocess.py`, `src/inference.py`, `src/table_datasets.py`,
  `src/*_config.json`, `detr/models/backbone.py`, `detr/models/detr.py`, `docs/INFERENCE.md`
- Weights: https://huggingface.co/bsmock/tatr-pubtables1m-v1.0, https://huggingface.co/bsmock/TATR-v1.1-All,
  https://huggingface.co/bsmock/TATR-v1.1-Pub, https://huggingface.co/bsmock/TATR-v1.1-Fin (HF API `?blobs=true` for sizes and sha256)
- GriTS: Smock et al., https://arxiv.org/abs/2203.12555 (implementation: `src/grits.py` above)
- torch 1.13.1: https://pypi.org/project/torch/1.13.1/ (JSON API), https://pytorch.org/get-started/previous-versions/
- torchvision ResNet-18 URL: https://github.com/pytorch/vision/blob/v0.14.1/torchvision/models/resnet.py
