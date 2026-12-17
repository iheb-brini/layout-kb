# E-B6-01 — layout stage of PaddleOCR-VL on OmniDocBench

> **Budget:** about 3.6 GB of downloads (dataset 1.26 GB, weights 2.36 GB) plus the two Python environments. Expected 1–3 GPU-hours on one A100, class M. Both are under the 50 GB / 6 GPU-hour limits, so no budget go-ahead is needed.
> **Licence gate (HANDOVER rule 7.5):** the OmniDocBench terms say research-only, non-commercial use, and there is no licence file. The dataset download in `setup.sh` is **commented out until the owner confirms** (see [Licences](#licences)).

Row `E-B6-01` in `resources/experiments.csv`. This pack covers one parser (PaddleOCR-VL) on one benchmark (OmniDocBench v1.5). The probe set is not part of this pack.

## Question

Which layout boxes does the layout stage of PaddleOCR-VL produce on OmniDocBench? What COCO mAP do they get under the official OmniDocBench layout-detection evaluation? What end-to-end metrics does the full parser reach in the same run?

## Quick start (DGX)

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
cd $KB_ROOT/experiments/E-B6-01
PADDLE_CUDA=cu126 bash setup.sh          # pick cu118 / cu126 / cu129 to match the driver's CUDA version
GPU_ID=0 LIMIT=20 bash run.sh            # smoke test: 20 pages, folder ...-smoke20
GPU_ID=0 bash run.sh                     # full run: 1355 pages
```

Options for `run.sh`, all set through the environment:
- `GPU_ID` (default 0)
- `LIMIT` (0 means all pages)
- `LAYOUT_THRESHOLD` (empty keeps the pipeline defaults)
- `SKIP_E2E=1`
- `RESUME=1` (continue an interrupted run; pages already predicted are skipped)
- `RUN_ID` (name of the run to continue; needed when a `RESUME=1` call starts on a later day than the run, because the default run id carries today's date)

Outputs:
- `$KB_ROOT/runs/<YYYYMMDD>-experimenter-paddleocrvl-omnidocbench/` contains `config.yaml`, `command.txt`, `env.txt`, `log.txt`, `metrics.json`, `notes.md`, `layout_metrics.json`, `e2e_metric_result.json`, `conversion_stats.json`, the filled toolkit configs, `paddlex_pipeline_config.yaml`, `gpu_mem_baseline.csv`, and `examples/` (3 pages: GT boxes in green, PaddleOCR-VL boxes in red).
- Large outputs (raw JSON, Markdown, cropped images, per-sample toolkit results) go to `$DATA_ROOT/omnidocbench/preds/<run-id>/` and are not copied back.

## Data: OmniDocBench v1.5

| Fact | Value | Where it was read |
| --- | --- | --- |
| Source | Hugging Face dataset `opendatalab/OmniDocBench`, branch `v1_5`, revision `91fe284bbfacfa687959ae3eb00846ca852aa907` | `https://huggingface.co/api/datasets/opendatalab/OmniDocBench/refs` (branches main, v1_5, v1_0) |
| Pages | 1355 images (981 .jpg, 374 .png) + `OmniDocBench.json` | `https://huggingface.co/api/datasets/opendatalab/OmniDocBench/tree/91fe284bbfacfa687959ae3eb00846ca852aa907/images` (paginated listing) |
| Size | images 1,190,209,678 B; `OmniDocBench.json` 65,539,013 B (sha256 `90a4cf46…a51c`, LFS oid) | same tree API, `expand=true` |
| Paper | arXiv 2412.07626 | `https://arxiv.org/abs/2412.07626` |
| Licence | none stated; research-only, non-commercial terms (see below) | dataset card and toolkit README |

Why v1.5 and not the current `main` (v1.6/v1.7, 1651 pages, 1,446,322,066 B of images at revision `aa1ee96d…`):
- The layout-detection evaluation (`task/detection_eval.py`, `dataset/detection_dataset.py`, `configs/layout_detection.yaml`) exists only on toolkit branches `v1_5` and `v1_0`.
- On `main`, the code was refactored into `src/`, and the only evaluation task registered there is `end2end_eval` (`src/core/pipeline_eval.py` line 14). `main` has no detection dataset and no COCODet metric (`src/metrics/cal_metric.py` registers TEDS, BLEU, METEOR, Edit_dist and CDM only).
- The `main` README itself links its "Layout Detection" section to the `v1_5` branch files.
- The PaddleOCR-VL paper reports OmniDocBench v1.5 (Table 2) and v1.0 (Table 3), not v1.6. Source: `https://arxiv.org/html/2510.14528`, section 4.1.

So the pack pins toolkit commit `59b103c4b47d3a01fada83491585d6512a40c0bc` (the head of branch `v1_5` on 2026-11-28) and the matching dataset branch `v1_5`.

### Licences

| Item | Licence | Where it was read |
| --- | --- | --- |
| OmniDocBench **data** | **No licence.** The HF API has no licence tag (`cardData` is null). The dataset card says "The dataset is for research purposes only and not for commercial use." | `https://huggingface.co/datasets/opendatalab/OmniDocBench/raw/main/README.md` (line 288), and the same text under "Copyright Statement" in `https://github.com/opendatalab/OmniDocBench/blob/main/README.md` |
| OmniDocBench **toolkit code** | Apache-2.0 | GitHub API `repos/opendatalab/OmniDocBench` (`license.spdx_id`) and the `LICENSE` file |
| PaddleOCR-VL weights | Apache-2.0 | `https://huggingface.co/api/models/PaddlePaddle/PaddleOCR-VL` (`cardData.license`); `LICENSE` file in the repo |
| PP-DocLayoutV2 weights | Apache-2.0 | `https://huggingface.co/api/models/PaddlePaddle/PP-DocLayoutV2` (`cardData.license`) |
| PaddleOCR / paddleocr package | Apache-2.0 | GitHub API `repos/PaddlePaddle/PaddleOCR`; PyPI `paddleocr` metadata |

**Owner decision:** the data is research-only and has no licence file, so rule 7.5 applies. To approve, uncomment the block in `setup.sh` section 4 and re-run `setup.sh`. Never copy any of these pages into `probe/`.

## Method and weights: PaddleOCR-VL

- **Paper:** arXiv 2510.14528. The released pipeline has two stages: **PP-DocLayoutV2** (layout detection and reading order), then **PaddleOCR-VL-0.9B** (recognition of each block). Source: HF model card `https://huggingface.co/PaddlePaddle/PaddleOCR-VL`, "Usage" and the architecture paragraph.
- **Pipeline version:** PaddleOCR 3.7.0 offers `pipeline_version` `"v1"`, `"v1.5"` and `"v1.6"`, and the default is `"v1.6"`. This pack sets **`v1`**, the model in the paper. Source: `https://github.com/PaddlePaddle/PaddleOCR/blob/v3.7.0/paddleocr/_pipelines/paddleocr_vl.py` lines 25–26 and 89–98. In the PaddleX pipeline config `paddlex/configs/pipelines/PaddleOCR-VL.yaml`, `v1` uses layout model `PP-DocLayoutV2` and VL model `PaddleOCR-VL-0.9B` with `backend: native`.
- **Install without Docker:** the steps follow `https://github.com/PaddlePaddle/PaddleOCR/blob/main/docs/version3.x/pipeline_usage/PaddleOCR-VL.en.md`, section 1.2.
  - Create a venv.
  - `python -m pip install paddlepaddle-gpu==3.2.1 -i https://www.paddlepaddle.org.cn/packages/stable/cu126/`
  - `python -m pip install -U "paddleocr[doc-parser]"` (this pack pins `==3.7.0`).
  - The doc states Python 3.9–3.13 and NVIDIA compute capability ≥ 7.0 with CUDA ≥ 11.8 for the PaddlePaddle engine.
  - The Paddle wheel bundles CUDA and cuDNN: `https://github.com/PaddlePaddle/docs/blob/develop/docs/install/pip/linux-pip_en.md`, line 5.
  - The wheel index lists `paddlepaddle_gpu-3.2.1-cp310` for cu118, cu126 and cu129: `https://www.paddlepaddle.org.cn/packages/stable/<cu>/paddlepaddle-gpu/`.
- **Weights:** both repos are pinned and downloaded with `huggingface_hub.snapshot_download`. PaddleX downloads the same repos by default (`paddlex/inference/utils/official_models.py`, `_HuggingFaceModelHoster`).
  - `PaddlePaddle/PaddleOCR-VL@dae2996584399c9fb7eabfeecf8acd2c7cae95b7` → `$DATA_ROOT/_weights/PaddleOCR-VL`. Size 2,144,163,958 B. `model.safetensors` is 1,917,255,968 B, sha256 `3085f104…5de8`.
  - `PaddlePaddle/PP-DocLayoutV2@b73668227b14316a38f8b345d6b474e4f1f0b84d` → `$DATA_ROOT/_weights/PP-DocLayoutV2`. Size 213,773,841 B. `inference.pdiparams` sha256 `45404a84…869a`, identical to `PaddleOCR-VL/PP-DocLayoutV2/inference.pdiparams`.
  - They are passed as `vl_rec_model_dir` and `layout_detection_model_dir`. Both parameters are in the v3.7.0 constructor and in the doc's parameter table.
  - `PADDLE_PDX_CACHE_HOME` points the PaddleX cache to `$DATA_ROOT/_weights/paddlex_cache` (`paddlex/utils/cache.py` line 29).
  - `PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True` skips the hoster connectivity check (`official_models.py`).
- **Layout boxes:** each page result holds `layout_det_res.boxes` with `cls_id`, `label`, `score` and `coordinate=[x1,y1,x2,y2]`. These are the layout stage's output after its own per-class thresholds (0.4–0.5) and NMS, before the VLM. Field names come from the "default output" example in `PaddleOCR-VL.en.md`. `paddleocrvl_infer.py` saves each page with the documented `res.save_to_json` and `res.save_to_markdown`.
- **Settings:** document orientation and unwarping are off, so the page geometry matches the GT image.
- **Recipe:** there is no official recipe that turns PaddleOCR-VL output into OmniDocBench layout input. The OmniDocBench repo's `tools/model_infer/PaddleOCR_img2md.py` covers PP-StructureV3 only, and a code search of PaddleOCR and PaddleX found only benchmark tables. The conversion here is our own.

### Class mapping: PP-DocLayoutV2 → OmniDocBench layout classes (ours, not official)

The PP-DocLayoutV2 labels come from `label_list` in `PP-DocLayoutV2/inference.yml` of the PaddleOCR-VL HF repo. The evaluation classes and the GT mapping come from the v1_5 `configs/layout_detection.yaml`.

| OmniDocBench eval class | PP-DocLayoutV2 labels |
| --- | --- |
| title | doc_title, paragraph_title |
| text | text, abstract, content, reference, reference_content, vertical_text |
| abandon | header, header_image, footer, footer_image, number, footnote, aside_text |
| figure | image, chart, seal, algorithm (GT `code_txt` maps to figure) |
| figure_caption / table_caption | figure_title: table_caption if the nearest table is nearer than the nearest figure, else figure_caption |
| table | table |
| table_footnote | vision_footnote when nearer a table; otherwise dropped (figure_footnote is not evaluated) |
| isolate_formula | display_formula |
| formula_caption | formula_number |
| (dropped) | inline_formula (span level) |

The map is stored in every run's `config.yaml`. Changing it changes the result, so treat it as part of the method.

## Evaluation

Layout uses the official toolkit, branch v1_5 (`odb_layout_eval.py`, run inside the checkout):
- `pdf_validation.py` builds `DATASET_REGISTRY.get(dataset_name)(cfg)`. For `detection_eval`, `task/detection_eval.py` calls `dataset.coco_det_metric(predictions=…, groundtruths=…)` and only prints the result. The helper makes the same two calls and also writes JSON.
- The metric is `mmeval.COCODetection(metric=['bbox'], classwise=True)` (`dataset/detection_dataset.py`). It reports `bbox_mAP` (IoU 0.50:0.95), `_50`, `_75`, size buckets, and per-class `bbox_<class>_precision`, all as fractions.
  - mmeval defaults to `proposal_nums=(1, 10, 100)`, so at most 100 boxes per page count. Source: `https://github.com/open-mmlab/mmeval/blob/v0.2.1/mmeval/metrics/coco_detection.py`.
- The run scores all pages, then each `data_source` separately through the config's `filter` field, as in the README's per-page-type table. That table is on OmniDocBench v1.0, so it is **not** directly comparable to this run.
- Config file `layout_detection.yaml` is the official file with three changes:
  - loader `detection_dataset` instead of `detection_dataset_simple_format`, because the simple loader appends `.jpg` to every image name and 374 of the v1.5 images are `.png`;
  - path placeholders;
  - an identity `pred_cat_mapping`.
- GT and predictions are both in image pixels. In the toolkit demo GT, 10 of 18 pages have `page_info` width and height swapped relative to the image, while every polygon fits the image. So no rescaling is applied, and `conversion_stats.json` counts `size_equal`, `size_swapped` and `size_other`.

End-to-end uses `pdf_validation.py` with `end2end.yaml`: the v1_5 file with `quick_match`, but without CDM.
- It reports text, formula, table and reading-order edit distance, plus table TEDS.
- The leaderboard "Overall" needs formula CDM (TeX Live, ImageMagick 7 and Ghostscript; see the toolkit README "Environment Setup and Running"). This pack does not compute it.
- Markdown files are named `<image name without extension>.md`, as `dataset/end2end_dataset.py` line 165 expects.

## GPU, time, disk

| Item | Estimate | Basis |
| --- | --- | --- |
| GPUs | 1 (any of the 2–3) | The pipeline runs on one device |
| VRAM | **UNVERIFIED**; expected far below 32 GB. Weights are 1.92 GB (VLM) + 0.21 GB (layout). | `run.sh` samples whole-GPU `nvidia-smi` memory every 5 s and writes the peak to `metrics.json` |
| Inference time | **UNVERIFIED**: about 1–3 h for 1355 pages with the native backend | The paper's Table 13 gives 1.3453 pages/s with the vLLM backend (1.1115 with SGLang, 1.6184 with FastDeploy) on one A100, OmniDocBench v1.0, batches of 512. The native backend is meant "for rapid validation" (`PaddleOCR-VL.en.md`, section 2), so expect it to be slower. Run `LIMIT=20` first and extrapolate from `s_per_page_mean`. |
| Eval time (CPU) | **UNVERIFIED**: minutes for layout; possibly 10–60 min for the end-to-end quick_match on 1355 pages | none |
| Disk | data 1.26 GB + weights 2.36 GB + predictions < 1 GB (**UNVERIFIED**) + two venvs, a few GB each (**UNVERIFIED**) | HF tree sizes above |

## What success looks like

- `metrics.json` has `layout.all.coco-map` for all 1355 pages, with `runtime.pages_failed = 0`, `conversion.input_path_mismatch = 0` and `conversion.size_other = 0` (or explained in `notes.md`).
- It also has per-class AP, per-`data_source` mAP, the end-to-end edit distances and TEDS, and peak GPU memory.
- `examples/` holds 3 pages, and boxes visibly line up with GT.
- Reported numbers are compared in `notes.md` afterwards, only through `read_paper` leads.

## Known risks

1. **Class mapping is ours.** In particular, `figure_title` has no figure/table split in PP-DocLayoutV2, so a proximity rule decides. Captions can be misassigned.
2. **Official GT-mapping typo.** The official config maps `refernece: text`. GT blocks typed `reference` therefore fall outside the evaluation classes, while predicted `reference*` blocks count as `text`, which creates false positives on reference pages. The official file is kept unchanged for comparability. **Owner decision:** keep it, or also run with `reference: text`.
3. **Threshold.** The pipeline's per-class thresholds (0.4–0.5) remove low-score boxes, which lowers COCO mAP compared with a low-threshold detector evaluation. A second run with `LAYOUT_THRESHOLD=0.05 SKIP_E2E=1` would show the detector's ceiling (**UNVERIFIED** that a global float is accepted; the doc says "Any value between 0-1"). It also changes which blocks the VLM reads, so the end-to-end score from that run is not the parser's.
4. **Old toolkit pins.** v1_5 `requirements.txt` pins old packages (numpy 1.24.4, scikit-learn 1.1.2, pycocotools 2.0.7 and others) and the README asks for Python 3.10. Keep `PYTHON_BIN=python3.10`.
5. **CUDA wheel vs driver.** `PADDLE_CUDA` must not exceed the driver's CUDA version shown by `nvidia-smi`. The exact driver minimum per wheel is **UNVERIFIED**.
6. **`maxDets=100`.** Dense newspaper pages with more than 100 boxes are truncated by the toolkit's metric. This is a property of the official evaluation and is noted, not changed.

## UNVERIFIED items (also marked in the scripts)

- Peak VRAM, pages/s with the native backend, and the CPU time of the evaluation (measured by the run).
- `res.get("input_path")` on a PaddleX result object. There is a fallback to input order, and the converter re-checks the name.
- That `save_to_json` writes the same `layout_det_res` structure as the documented printed output. The converter accepts both `{"res": {...}}` and the bare form.
- Whether `pip install -r requirements.txt` at v1_5 resolves on the DGX's Python 3.10.
- Driver compatibility for the chosen `PADDLE_CUDA`.

## What was tested here (no GPU)

On the local workstation (Python 3.11, unpinned packages), against toolkit commit `59b103c4` and its demo data (18 pages):
- `convert_to_omnidocbench.py`, `odb_layout_eval.py`, `visualize.py` and the end-to-end step (`pdf_validation.py` with `end2end.yaml`) all ran on synthetic PaddleOCR-VL-shaped predictions made from the demo GT.
- The `metrics.json` and `config.yaml` blocks of `run.sh` also ran.
- `bash -n setup.sh run.sh` passes.
- Nothing that needs Paddle or a GPU was run.

## Sources

- OmniDocBench toolkit README (main): `https://github.com/opendatalab/OmniDocBench/blob/main/README.md`. Sections "Updates", "Environment Setup and Running", "Layout Detection" and "Copyright Statement".
- Toolkit v1_5 files at `59b103c4b47d3a01fada83491585d6512a40c0bc`:
  - `configs/layout_detection.yaml`
  - `configs/end2end.yaml`
  - `dataset/detection_dataset.py`
  - `dataset/end2end_dataset.py`
  - `task/detection_eval.py`
  - `task/end2end_run_eval.py`
  - `pdf_validation.py`
  - `requirements.txt`
  - `utils/ocr_utils.py` (`poly2bbox`)
  - `demo_data/omnidocbench_demo/OmniDocBench_demo.json`
- Toolkit main: `src/core/pipeline_eval.py`, `src/metrics/cal_metric.py`, `tools/model_infer/PaddleOCR_img2md.py`.
- HF dataset: `https://huggingface.co/datasets/opendatalab/OmniDocBench`. API endpoints: `/api/datasets/opendatalab/OmniDocBench`, `/refs`, `/commits/main`, `/tree/<rev>`.
- PaddleOCR-VL paper: `https://arxiv.org/abs/2510.14528` (HTML version: section 4.1, Tables 2–3, section 4.3, Table 13).
- HF model cards and APIs: `https://huggingface.co/PaddlePaddle/PaddleOCR-VL` (revision `dae29965…`) and `https://huggingface.co/PaddlePaddle/PP-DocLayoutV2`.
- PaddleOCR docs: `https://github.com/PaddlePaddle/PaddleOCR/blob/main/docs/version3.x/pipeline_usage/PaddleOCR-VL.en.md`.
- PaddleOCR source at tag v3.7.0:
  - `https://github.com/PaddlePaddle/PaddleOCR/blob/v3.7.0/paddleocr/_pipelines/paddleocr_vl.py`
  - `paddleocr/_pipelines/base.py`
  - `paddleocr/_common_args.py`
- PaddleX (develop):
  - `paddlex/configs/pipelines/PaddleOCR-VL.yaml`
  - `paddlex/inference/utils/official_models.py`
  - `paddlex/utils/cache.py`
- PaddlePaddle pip guide: `https://github.com/PaddlePaddle/docs/blob/develop/docs/install/pip/linux-pip_en.md`. Wheel index: `https://www.paddlepaddle.org.cn/packages/stable/cu126/paddlepaddle-gpu/`.
- PyPI: `https://pypi.org/pypi/paddleocr/json` (3.7.0 uploaded 2026-06-11; it requires `paddlex[genai-client,ocr]>=3.7.0,<3.8.0` for the `doc-parser` extra) and `https://pypi.org/pypi/mmeval/0.2.1/json`.
- mmeval: `https://github.com/open-mmlab/mmeval/blob/v0.2.1/mmeval/metrics/coco_detection.py`.

## Part 2: three more parsers (layout stage only), added 2026-12-10

Runs the layout stage of **MinerU2.5**, **dots.ocr** and **GLM-OCR** on the same 1355 OmniDocBench v1.5 pages and scores
them with the same toolkit config as PaddleOCR-VL above. Zero-shot inference only; no end-to-end parsing (layout is the
question of this experiment, and full parsing would cost far more GPU time).

```bash
bash setup_parsers.sh                                  # PARSERS="mineru dots glmocr" by default
PARSER=glmocr GPU_ID=0 LIMIT=20 bash run_parsers.sh    # smoke test
PARSER=glmocr GPU_ID=0 bash run_parsers.sh             # all 1355 pages; same for mineru, dots
```

| Parser | What is run | Code / weights (pinned) | Licence |
| --- | --- | --- | --- |
| MinerU2.5 | Stage I only: `MinerUClient.batch_layout_detect` (prompt "Layout Detection:", page stretched to 1036x1036), transformers back end | `mineru-vl-utils==2.0.10` (= git `b76a3cc0`); `opendatalab/MinerU2.5-2509-1.2B@1aa090b4` | weights AGPL-3.0 (HF card), library Apache-2.0 |
| dots.ocr | `prompt_layout_only_en`, HF transformers back end, greedy, `max_new_tokens` 8192 | code read at `studio-dots-ai/dots.ocr@c3084bd`; `dots-studio/dots.ocr@c0111ce6` saved as `_weights/DotsOCR` (no period: README) | MIT + dots.ocr licence agreement |
| GLM-OCR | layout stage = PP-DocLayoutV3 with GLM-OCR's own config (threshold 0.3, NMS, merge modes) and `apply_layout_postprocess`; the VLM is not started | `glmocr==0.1.5` (= git `0288f96`); `PaddlePaddle/PP-DocLayoutV3_safetensors@e4f489dc` | Apache-2.0 |

Sources: `mineru_vl_utils/mineru_client.py` (L848-890, `_convert_bbox` L151-160, `prepare_for_layout` L293-298, `parse_layout_output` L300-343);
`dots_ocr/utils/prompts.py` L23, `layout_utils.py` `post_process_cells` L146-189, `image_utils.py` `smart_resize` L29-63, `parser.py` L62-117;
`glmocr/layout/layout_detector.py` L80-95 and L289-418, `glmocr/utils/layout_postprocess_utils.py` L179-407, `glmocr/config.yaml` L176-310.

Environments (driver 555 = CUDA 12.5, so no CUDA 13 torch from PyPI):
- `_envs/vlm-parser-hf5` (MinerU2.5 and GLM-OCR): torch 2.14.1 + torchvision 0.29.1 from the cu126 index, transformers 5.20.2,
  accelerate 1.15.0 (newest releases for Python 3.10).
- `_envs/vlm-parser-dots`: torch 2.6.0 cu124, transformers 4.51.3 (pinned by dots.ocr; newer versions break its remote
  processor code), qwen_vl_utils 0.0.14, flash-attn 2.7.4.post1 prebuilt wheel (upstream pins 2.8.0.post2, but its torch2.6 cxx11abiFALSE wheel is built with the new C++ ABI and fails to import against torch 2.6.0+cu124: undefined symbol c10::Error). Without flash-attn the vision tower falls
  back to eager attention and can run out of memory; use `DOTS_ATTN=sdpa` then.

Differences between parsers that affect the score (all in each run's `config.yaml` and `notes.md`):
- **Scores.** MinerU2.5 and dots.ocr give no per-box confidence, so every box gets 1.0 and COCO AP has no ranking inside a
  page. PP-DocLayoutV2/V3 boxes keep their detector score. This favours the detectors in mAP.
- **Class maps are ours** (`convert_parsers.py`). GLM-OCR reuses the PaddleOCR-VL map (same 25 labels). dots.ocr has the 11
  DocLayNet classes: no formula-number class (formula_caption AP is 0) and one `Footnote` class (table footnote if right
  below a table, else abandon). MinerU2.5 wrappers (`list`, `image_block`, `equation_block`) are dropped when their parts
  are also output.
- **GLM-OCR keeps 'abandon' labels.** GLM-OCR drops headers and footers before its VLM; here they are kept because
  `abandon` is an evaluation class.
- **dots.ocr output** is parsed as JSON; if that fails (for example a truncated answer), complete `{"bbox", "category"}`
  elements are salvaged by regex. `conversion_stats.json` counts both cases and the pages that hit the token cap.

Outputs: `runs/<date>-experimenter-{mineru2-5,dots-ocr,glm-ocr}-omnidocbench/` (same files as part 1, minus the
end-to-end ones); raw page JSON in `$DATA_ROOT/omnidocbench/preds/<run-id>/raw/`.

## Part 3: the four parsers on the 60 probe pages (no ground truth), added 2026-12-17

Runs PaddleOCR-VL, MinerU2.5, GLM-OCR and dots.ocr on the 60 pages of `probe/` (6 categories x 10: paper, report,
form, print, handwriting, drawing). Nothing is scored, because the probe has no ground truth. Each page records the boxes,
the raw labels, the reading-order rank, the seconds and the peak VRAM. Batch size is 1 for every parser.

```bash
SKIP_ODB=1 bash setup.sh                                   # PaddleOCR-VL venv + weights, no OmniDocBench
SKIP_ODB=1 PARSERS="mineru glmocr" bash setup_parsers.sh   # or PARSERS=dots
GPU_ID=1 PARSERS=paddleocrvl PAGES="paper-02-astro-figure-table handwriting-03-quran-folio print-07-al-ahram" \
  WORK=$DATA_ROOT/_work/E-B6-01-probe-smoke bash run_probe.sh                      # smoke test
GPU_ID=1 PARSERS=paddleocrvl RUN_DIR=$KB_ROOT/runs/<date>-experimenter-vlm-parsers-probe bash run_probe.sh
```

- `probe_infer.py` runs one parser. It reuses the classes in `parsers_infer.py` and the PaddleOCR-VL settings of
  `paddleocrvl_infer.py`. It writes one JSON per page and can resume.
- `probe_report.py` writes `per-page.csv`, `metrics.json`, `table.md` and `examples/` (2x2 sheets).
- `run_probe.sh` stops before each parser unless the GPU is idle (at most 1024 MiB used, 0 % utilisation, 3 samples).
- With little disk, each environment was installed, run and deleted in turn. `env.txt` therefore has one section per
  call. The environment versions are those of the part 1 and part 2 runs, pinned with pip constraint files taken from
  their `env.txt`.
- What each parser runs:
  - PaddleOCR-VL: the **full** pipeline. PP-DocLayoutV2 finds the layout and its order, then PaddleOCR-VL-0.9B reads
    each block. Its time therefore includes text recognition.
  - The other three: the layout stage only, as in part 2.

Result: `runs/20261217-experimenter-vlm-parsers-probe/` (`table.md`). All four parsers finished all 60 pages with no
failure. Times exclude model load. Peak VRAM is for the whole process.

| Parser | s / page (median, max) | Total | Peak VRAM | Boxes / page (median, max) | Pages with an order |
| --- | ---: | ---: | ---: | ---: | ---: |
| PaddleOCR-VL (full pipeline) | 39.0, 369 | 71 min | 15.2 GB | 11.5, 186 | 44 / 60 |
| MinerU2.5 (Stage I) | 7.7, 131 | 11 min | 3.2 GB | 12, 273 | 60 / 60 |
| GLM-OCR (layout stage) | 0.13, 1.1 | 10 s | 1.5 GB | 8.5, 155 | 60 / 60 |
| dots.ocr (layout only) | 13.5, 190 | 24 min | 11.5 GB | 14, 210 | 60 / 60 |

What the boxes show. These come from counts and from looking at the sheets; nothing here is scored.

- **Forms and handwritten pages become one big table.** This counts boxes that are not an image and cover at least
  half the page:
  - PaddleOCR-VL: 13 pages. All are tables except 2 text boxes (Lincoln letter, food notebook). They include 4 IRS/GSA
    forms, the Kingston invoice and the Qur'an folio.
  - GLM-OCR: 9 pages.
  - MinerU2.5: 7 pages.
  - dots.ocr: 4 pages. It splits forms into fields instead: 25.5 boxes per form page against 4-9.5 for the others.
- **PaddleOCR-VL gives no order on 16 pages.** `block_order` is set only for text-like blocks. Pages that hold only
  tables, charts or images have no order; GLM-OCR and the two VLMs order every page.
- **Right-to-left reading.** On the Al-Ahram page (Arabic, 3 columns), only dots.ocr starts at the right-hand column
  (first box at x = 0.89 of the width; Spearman rho(order, x) = -0.44). PaddleOCR-VL (0.82), MinerU2.5 (0.39) and
  GLM-OCR (0.30) start at the left column. On the Qur'an folio, all three that give an order read the lines top to
  bottom.
- **Time.**
  - PaddleOCR-VL's time follows the amount of text, since it reads every block: 124 s median on old prints, up to
    369 s for a 186-block newspaper page, but under 1 s on drawings with one image box.
  - dots.ocr's time grows with the number of boxes it writes (6629 new tokens on the Santa Fe newspaper page). No page
    reached the 8192-token cap, and every answer parsed as JSON.
  - GLM-OCR is a detector only, about 0.13 s per page.
- **Empty pages.** PaddleOCR-VL found no box on `drawing-08-steam-engine`. The other three found 2 each.
- **Label sets differ.** The labels are raw; no class mapping is applied. GLM-OCR and PaddleOCR-VL share most PP-DocLayout
  labels, but PaddleOCR-VL also outputs 204 `inline_formula` boxes. MinerU2.5 uses its own set (`image_caption`,
  `page_number` and others), and dots.ocr uses the 11 DocLayNet classes.

GPU use:
- PaddleOCR-VL, MinerU2.5 and GLM-OCR ran on GPU 1.
- dots.ocr ran on GPU 5 (same A100-SXM4 40 GB), because another user's job took GPU 1.
- In total, about 2 GPU-hours including smoke tests and model loads.

Outputs:
- Per-page JSON, overlays, PaddleOCR-VL raw JSON and Markdown, and logs are on Drive in
  `experiments/E-B6-01/E-B6-01-probe-outputs.tar.zst`
  (100 MB, md5 `e490e414c87f4147b0240921eb44c3e6`,
  https://drive.google.com/file/d/1j-8oaXIJpYm17ZoRkjLV4kwb2e37i5LJ/view).
