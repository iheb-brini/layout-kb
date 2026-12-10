# E-B3-06 — Zero-shot text-line detection on cluttered Arabic-script pages

> **Budget (all UNVERIFIED estimates, not measured).**
>
> **GPU time.** About 2–6.5 GPU-hours in total, spread over 45–54 jobs (5 GPU methods, plus the CPU `oracle`, × 9 datasets). No single job should exceed about 1 GPU-hour.
> - Total test pages: about 1,250. That is 849 for the ungated datasets, AraMS-28k test books (page count UNVERIFIED, guessed ≤ 400), and 123 more for MAKHZAN if you approve it.
> - Assumed cost: 4–17 s of GPU time per page across all methods, plus about 0.5 h of model loading.
>
> **GPUs.** One GPU per job, sized for 32 GB:
> - Surya at `DETECTOR_BATCH_SIZE=36` uses about 16 GB (surya README, 440 MB per batch item).
> - The others are expected to need far less (UNVERIFIED).
> - Run `GPUS=0 LIMIT=5 bash run.sh` first; each run's `metrics.json` records `timing` and peak GPU memory.
>
> **Downloads.** This pack's own downloads are under 1 GB of weights plus the torch/Paddle wheels (several GB, UNVERIFIED). The data comes from the shared layer: 19.9 GB, or 26 GB with MAKHZAN (`experiments/shared/arabic_lines/README.md`).
>
> **Approval.** `resources/experiments.csv` row E-B3-06 was approved for the DGX, class S.

## Question

How well do off-the-shelf line detectors find text lines on hard Arabic-script pages without any training? The answer is reported overall and per kind of clutter: line density, touching lines, curvature, orientation spread and marginal share. Each kind is computed from the GT and bucketed low / mid / high.

## How to run

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
(cd $KB_ROOT/experiments/E-B3-02 && bash setup.sh)             # kraken 7.2 venv, Java, cBAD jar
bash $KB_ROOT/experiments/shared/arabic_lines/get_data.sh        # datasets (ACCEPT_ARAMS=1 for AraMS-28k)
cd $KB_ROOT/experiments/E-B3-06
bash setup.sh                                                    # venvs + weights; METHODS="..." for a subset
GPUS=0 LIMIT=5 bash run.sh                                       # smoke test: 5 test pages per dataset
GPUS="0 1 2" bash run.sh                                         # full run, one job per GPU at a time
```

**Knobs.**
- `METHODS` (default `oracle kraken surya paddle paddle-quad docufcn`).
- `DATASETS` (default: every prepared dataset).
- `GPUS` (physical ids).
- `LIMIT`, `OVERWRITE`.
- `CHUNK` (kraken pages per call, 50).
- `PADDLE_LIMIT_SIDE_LEN` (2048).
- `DETECTOR_BATCH_SIZE` (Surya, 36).

`run_one.sh <method> <dataset>` runs a single pair; `run.sh` calls it.

**Output per pair.** Each pair writes `$KB_ROOT/runs/<YYYYMMDD>-experimenter-<method>-<dataset>-zeroshot[-limN]/` with:
- `config.yaml`, `command.txt`, `env.txt`.
- `log.txt`: head and tail kept when over 200 KB; the full log stays in the work folder.
- `metrics.json`: from `score.py`, plus `timing` and `peak_gpu_memory_used_mib_all_processes`.
- `notes.md`, `cbad_eval.txt`, `gpu_mem.csv`.
- `examples/`: 3 overlays (GT blue, prediction red), on the pages with the highest GT `touching_rate`. Only for datasets whose licence allows redistribution, and never for Muharaf, AraMS-28k, MAKHZAN, Surya or `oracle`.

Predictions stay in `$DATA_ROOT/_preds/E-B3-06/<method>/<dataset>/` (`page/*.xml`, kraken's raw JSON, cBAD work files).

`summarize.py` writes `$KB_ROOT/runs/<date>-experimenter-arabic-lines-zeroshot-summary/`:
- `summary.md`: overall table, `blla_trained=false` table, and one table per tag × bucket. Cells read cBAD F / line IoU / line FM.
- `summary.csv`: the long format, with every metric for every method × dataset × group.

## Data and scoring

Datasets, splits, difficulty tags, derived geometry and metrics are those of the shared layer. Its `README.md` and `datasets.json` hold every licence, size and source.

**Datasets in this pack.**
- Kept: BADAM, Muharaf (approved, NC), VML-AHTE, VML-MOC, RASM2018+2019, Agapet, TranscriboQuest 2025.
- Gated: AraMS-28k (`ACCEPT_ARAMS=1`, approved, NC) and OpenITI MAKHZAN (`ACCEPT_MAKHZAN=1`, **your decision**, NC).
- Dropped: KHATT, HPMD, UrduDoc, IRHAS.
- Not implemented (image rights): RASAM, TariMa, Baybars, Iskandar.

**What is scored.** The test split of each dataset, using:
- cBAD P/R/F (E-B3-02's evaluator).
- Line IoU, DR/RA/FM at 0.75 (FEST definitions in `cards/metrics/line-iou.md` and `line-f-measure.md`).
- Pixel IU.
- Merge and split counts.

**Groups reported.** Overall, `blla_trained == false`, and per difficulty bucket.

**Flags.**
- *Polygon-only methods (Surya, PaddleOCR, Doc-UFCN).* `score.py` derives their baselines with `polygon_lower_quarter_v1` and flags this in `metrics.json` `flags.pred_baselines_derived*` (shown as `*` in the summary).
- *The `oracle` method.* It is GT polygons without baselines, so its cBAD F is the ceiling of that rule on each dataset. Compare polygon-only methods against it, not against 1.0. On two TranscriboQuest pages the ceiling was 0.81.
- *Datasets without GT baselines (AHTE, MOC, RASM).* Their GT baselines are derived by the same rule (`†` in the summary). cBAD there compares rule against rule for polygon-only methods; read polygon metrics first.
- *BADAM.* Its GT has baselines only, so polygon metrics are not computed (`–`).

## Methods

Facts were checked 2026-12-02. An entry is *kept* only if its weights are released under a licence that allows this research use.

### Kept

| Method | Version / weights | Code licence | Weights licence | Output | Environment |
| --- | --- | --- | --- | --- | --- |
| **kraken `segment -bl`** (default blla model) | kraken 7.2, `kraken/blla.mlmodel` in the wheel (md5 `f3d933d0…`) | Apache-2.0 | Apache-2.0 (model card) | baselines + boundary polygons (native JSON → PAGE by `infer.py kraken-json`) | `$DATA_ROOT/_envs/kraken` (E-B3-02) |
| **Surya line detection** | `surya-ocr==0.17.1` (PyPI 2026-01-30), detector `s3://text_detection/2025_05_07` (`model.safetensors` 76,930,732 B, models.datalab.to) | **GPL-3.0-or-later** (LICENSE at v0.17.1; PyPI) | **modified AI Pubs Open RAIL-M** (`MODEL_LICENSE`): free for research and personal use; the revenue/funding limits (> $2M) do not apply to research use; §8 share-alike covers **Output** | 4-point quads per line | `$DATA_ROOT/_envs/surya-0.17.1`, torch 2.7.1+cu118 |
| **PaddleOCR text detection** (`paddle`, `paddle-quad`) | `paddleocr==3.7.0`, `paddlepaddle-gpu==3.2.1`, `PP-OCRv5_server_det` from HF @ `ca867c89…` (`inference.pdiparams` 87,932,887 B, sha256 `183146fe…`) | Apache-2.0 | apache-2.0 (HF card) | `paddle-quad`: shipped quads. `paddle`: same weights with `box_type: poly` in `inference.yml` PostProcess (UNVERIFIED by running) | E-B6-01's `vlm-parser-paddleocr-vl` if it imports `TextDetection`, else `$DATA_ROOT/_envs/paddleocr-det` (cu118 index) |
| **Doc-UFCN generic-historical-line** (extra 2024–2026-capable line model; library 2023) | `doc-ufcn==0.1.9`, HF `Teklia/doc-ufcn-generic-historical-line` @ `3338539e…` (`model.pth` 49,198,561 B, sha256 `b5d0659a…`) | BSD-3-Clause | MIT (HF card) | contour polygons per line (input resized to 768 px) | `$DATA_ROOT/_envs/doc-ufcn-0.1.9`, torch 2.1.0+cu121 (doc-ufcn pins it; Python 3.10 only) |
| `oracle` (reference, CPU) | GT polygons, baselines removed | — | — | polygons | kraken venv |

**Notes on the kept methods.**
- **Surya: why 0.17.1.** 0.24.0, the latest, has no line detector: it removed torch and `surya_detect`. 0.23.0 runs detection through an auto-started local server. 0.17.1 is the last torch-only release; its detector checkpoint is the same `2025_05_07` as 0.23.0's (settings.py in both).
- **Surya: how it is run.** `infer.py` calls `DetectionPredictor()(images)` in chunks of 8 pages. The `surya_detect` CLI would load every image of a folder at once (`scripts/config.py`).
- **Surya: output licence.** Because of §8, Surya's predicted geometry is kept out of `runs/`: no overlays. `metrics.json` holds numbers only.
- **Surya: transformers.** Pinned `<5` (UNVERIFIED that 0.17.1 needs it; 0.23.0 moved to transformers ≥ 5.12.1).
- **PaddleOCR: resolution.** `limit_side_len 2048` with `limit_type max` is our choice. The model's own default resizes the long side to 960 (`inference.yml`, `DetResizeForTest`), which is coarse for manuscript pages.
- **PaddleOCR: Arabic.** PaddleOCR documents Arabic support for recognition only. Detection is used here as script-agnostic (not claimed by the docs).
- **Doc-UFCN: training data.** Its card lists 10 historical datasets, including Bozen, cBAD 2017/2019, DIVA-HisDB, HORAE and ScribbleLens. None of the named ones is Arabic. Four are unnamed, so overlap with our test pages is unlikely but UNVERIFIED.

### Dropped

| Method | Why |
| --- | --- |
| **Hi-SAM** (ymy-k/Hi-SAM, code Apache-2.0) | **The weights have no stated licence** (README). The official copies are OneDrive share links, which need a manual download. The README targets PyTorch 1.10 / CUDA 11.1. Line output exists only as word masks grouped per line (`demo_amg.py`), so it needs post-processing. It was trained on HierText / CTW1500 scene and document text. An unofficial HF mirror (`creative-graphic-design/hi-sam-checkpoints`) is tagged apache-2.0 by its uploader, not by the authors. Can be reconsidered if the authors state a weights licence. |
| PERO-OCR layout model | Weights on Nextcloud with no licence and no training-data list. |
| Loghi laypa | Weights on SURFdrive with no licence; Docker-oriented pipeline. |
| SeamFormer | Indic palm-leaf weights only (wrong domain). |
| Riksarkivet yolov9 lines | AGPL-3.0; trained on Swedish records only; needs regions first. |

### Contamination

- **kraken.** The default model was trained on Muharaf pages (53 of 66 Muharaf test pages; E-B3-05), so Muharaf's overall kraken score is contaminated. Read the `blla_trained=false` row instead.
- **Baybars.** Its Arabic pages are in kraken's training lists too. It is not among our datasets.
- **The other methods.** Surya, PaddleOCR and Doc-UFCN publish no Arabic training data. Whether they saw any test page is UNVERIFIED.

## What success looks like

- One run folder per method × dataset, with `flags.pred_missing_pages == 0` and `cbad_evaluator.status == ok`.
- `oracle` rows with line IoU = 1.0. This checks the scorer on the full data.
- The summary table shows, per bucket, where each method breaks: merges on high `touching_rate`, misses on high `orientation_spread` and `marginal_share`.

## Known risks

- **Wheels and the driver (CUDA 12.5).**
  - kraken 7.2 needs torch ≥ 2.9; E-B3-02's setup decides its wheel.
  - Surya uses cu118. Doc-UFCN uses cu121.
  - Paddle uses cu118 by default, while E-B6-01 defaulted to cu126. A reused env is kept only if `paddle.utils.run_check()` passes.
- **Very large pages.** RASM TIFFs are about 40 Mpx. kraken and Surya resize internally. Paddle is capped by `limit_side_len`. Doc-UFCN works at 768 px, so thin Arabic lines may merge.
- **Binarised pages.** AHTE and MOC images are 1-bit PNG; all adapters convert them to RGB.
- **VML-MOC annotates side notes only.** Main-text lines a method finds count as false positives (RA, precision).
- **Agapet completeness.** If some Agapet pages are not fully segmented (UNVERIFIED), precision there is underestimated.

## UNVERIFIED (check on the DGX)

- GPU-hours, memory and per-page speed: measure them with `LIMIT=5`.
- The PaddleX `box_type: poly` edit, and Paddle reading the model from `model_dir` without downloading.
- That Surya 0.17.1 works with transformers 4.x and that `DetectionPredictor` returns polygons in original image coordinates.
- That the Doc-UFCN 0.1.9 `predict` output is (x, y). Read from `prediction.py`, not run.
- That kraken's JSON `boundary` key is filled for every line. Lines without one get a band polygon, marked derived and counted.
- AraMS-28k page counts.

## Decisions for the owner

1. **OpenITI MAKHZAN** (CC-BY-NC-SA-4.0, 6.1 GB). It is the only Persian and Ottoman source: 123 test pages. Approve with `ACCEPT_MAKHZAN=1`.
2. **Surya output licence.** The weights licence's share-alike covers outputs. The pack keeps Surya predictions out of `runs/`. Confirm this, or drop Surya with `METHODS=...`.
3. **Image-rights datasets.** RASAM, TariMa, Baybars and Iskandar have open GT but third-party images (IIIF) with unstated rights. They are not implemented. Say if you want a gated loader.
4. **Hi-SAM.** It stays out until the authors state a weights licence.

## Sources

- **kraken.**
  - https://pypi.org/pypi/kraken/json
  - https://kraken.re/7.2/user_guide/inference.html (CLI)
  - https://zenodo.org/records/22879549 (default model, licence, lists)
  - `experiments/E-B3-02/README.md`, `experiments/E-B3-05/README.md`
- **Surya.**
  - https://pypi.org/pypi/surya-ocr/0.17.1/json (GPL-3.0-or-later, `torch<3,>=2.7.0`, `transformers>=4.56.1`, upload 2026-01-30)
  - https://github.com/datalab-to/surya/tree/v0.17.1: `LICENSE`, `MODEL_LICENSE` (Attachment A §2(a–b), §8), `README.md` (`DETECTOR_BATCH_SIZE`, 440 MB per item), `surya/settings.py` (`DETECTOR_MODEL_CHECKPOINT`, `MODEL_CACHE_DIR`), `surya/common/s3.py` (`check_manifest`), `surya/detection/__init__.py`, `surya/scripts/detect_text.py`, `surya/scripts/config.py`
  - https://github.com/datalab-to/surya/releases/tag/v0.24.0 and https://github.com/datalab-to/surya/blob/v0.24.0/pyproject.toml (no detector)
  - https://models.datalab.to/text_detection/2025_05_07/manifest.json
  - https://download.pytorch.org/whl/cu118/torch/ (torch-2.7.1+cu118-cp310)
- **PaddleOCR.**
  - https://github.com/PaddlePaddle/PaddleOCR/blob/v3.7.0/docs/version3.x/module_usage/text_detection.en.md (API, result keys)
  - `paddleocr/_models/_text_detection.py` @ v3.7.0 (constructor arguments)
  - PaddleX 3.7.2 `paddlex/inference/models/text_detection/predictor.py` and `processors.py` (box_type from `inference.yml`, `DBPostProcess` quad/poly)
  - https://huggingface.co/api/models/PaddlePaddle/PP-OCRv5_server_det/revision/ca867c897ecbca8873081573a802ad70d499cb94?blobs=true (files, licence)
  - `experiments/E-B6-01/setup.sh` (Paddle wheel index)
- **Doc-UFCN.**
  - https://pypi.org/pypi/doc-ufcn/0.1.9/json (`requires_python >=3.10,<3.11`, `torch ==2.1.0`)
  - wheel `doc_ufcn-0.1.9-py3-none-any.whl` (sha256 `1013426d…`): `doc_ufcn/models.py`, `main.py` (`DocUFCN`, `load`, `predict`), `prediction.py`
  - https://huggingface.co/api/models/Teklia/doc-ufcn-generic-historical-line/revision/3338539ef366fa0d963e87de675bc431183a7c80?blobs=true (MIT, files)
  - the model card (training data)
- **Hi-SAM.** https://github.com/ymy-k/Hi-SAM (README, LICENSE, `requirements.txt`, `demo_amg.py`, `hi_sam/modeling/build.py`) at commit `69009434`.
- **Metrics.** `cards/metrics/line-iou.md`, `cards/metrics/line-f-measure.md`; Transkribus evaluator `Metric_BL_run.java` @ 7a2c86a (per-page rows).
