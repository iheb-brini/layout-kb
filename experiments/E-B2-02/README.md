# E-B2-02 — Released DocLayNet weights on the DocLayNet test split

**Budget check:** download stays under 50 GB (default val+test: 4.15 GB data + ~0.4 GB weights + ~15 GB of pip wheels); GPU time per run is well under 6 GPU-hours (estimate below). No extra go-ahead needed under `experiments/README.md`.

| | |
| --- | --- |
| Experiment | `E-B2-02` in `resources/experiments.csv` (approved 2026-11-28, machine DGX, class M) |
| Question | Do released weights give the reported DocLayNet mAP within 1.0 point? (HANDOVER 8.6.5) |
| Metric | COCO box mAP@[.5:.95], mAP@0.5, per-class AP. pycocotools `COCOeval`, default parameters, one scorer (`eval_coco.py`) for every method |
| GPU | 1 GPU per method, < 8 GB expected (UNVERIFIED: not measured). Three methods can run on three GPUs at once |
| Time | UNVERIFIED estimate: 5–20 min per method on one A100 for 4,999 test pages (fp32); about 1 GPU-hour for everything, including the extra val run for DocLayout-YOLO |
| Disk | Default `DOCLAYNET_SPLITS=val,test`: 4,152,165,663 bytes download, 4,971,893,524 on disk (test only: 1,902,584,342 / 2,580,180,072), measured with `doclaynet_zip.py plan` on 2026-11-28. 3 method venvs ~15 GB (UNVERIFIED: torch CUDA wheels about 5 GB each), weights 0.38 GB, predictions ~0.5 GB under `$DATA_ROOT/_preds/` |

## How to run

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
cd $KB_ROOT/experiments/E-B2-02
bash setup.sh                          # venvs, weights (sha256-checked), DocLayNet val+test
SMOKE=20 bash run.sh                   # optional: 20 pages per method, run folders end in -smoke
bash run.sh                            # all three methods, one after the other, on cuda:0
# or in parallel, one GPU each:
CUDA_VISIBLE_DEVICES=0 METHODS=doclayout-yolo       bash run.sh
CUDA_VISIBLE_DEVICES=1 METHODS=aryn-deformable-detr bash run.sh
CUDA_VISIBLE_DEVICES=2 METHODS=docling-heron        bash run.sh
# 4th method (added later; not in the default METHODS):
METHODS=yolo-doclaynet DOCLAYNET_SPLITS=test bash setup.sh
CUDA_VISIBLE_DEVICES=0 METHODS=yolo-doclaynet       bash run.sh
```

Output: `$KB_ROOT/runs/<YYYYMMDD>-experimenter-<method>-doclaynet/` with `config.yaml`, `command.txt`, `env.txt`, `log.txt`, `metrics.json` (test first; every scored split under `splits`), `metrics_<split>.json`, `predict_stats_<split>.json`, `notes.md`. Predictions stay in `$DATA_ROOT/_preds/E-B2-02/` (too large for the repo). Delete the `-smoke` folders before committing.

## Data: DocLayNet v1.0

| Fact | Value | Where it was read |
| --- | --- | --- |
| Official download | `https://codait-cos-dax.s3.us.cloud-object-storage.appdomain.cloud/dax-doclaynet/1.0.0/DocLayNet_core.zip` (PNG + COCO), `.../DocLayNet_extra.zip` (PDF + JSON, not needed) | https://github.com/DS4SD/DocLayNet README, "Download" table |
| Stated size | core "28 GiB", extra "7.5 GiB" | same table |
| Measured size | core zip: 30,012,083,650 bytes (HTTP `Content-Length`, 2026-11-28). Extracted: 32,328,767,897 bytes (PNG/ 31,663,998,667 + COCO/ 664,769,230). Test PNGs alone: 1,806,533,969 bytes; test subset incl. all COCO json: 1,902,584,342 bytes download / 2,580,180,072 on disk; val+test: 4,152,165,663 / 4,971,893,524. Extra zip: 8,008,878,198 bytes | HTTP HEAD on the URLs above and the zip central directory, read with range requests on 2026-11-28 |
| Splits | train 69,375 / val 6,489 / test 4,999 pages (80,863); test has 66,531 boxes; 11 categories, ids 1–11: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text, Title. Pages are 1025×1025 PNG | `COCO/*.json` inside the core zip (read 2026-11-28); counts agree with the HF loader output shown in the GitHub README |
| Licence | CDLA-Permissive-1.0 | https://github.com/DS4SD/DocLayNet/blob/main/LICENSE |
| Checksums | none published (the S3 ETag is a multipart ETag, not an MD5) | GitHub README; HTTP headers |
| HF mirror | `docling-project/DocLayNet` holds only a loader script (4 files) that points at the same zip. `docling-project/DocLayNet-v1.1` / `-v1.2` are later re-releases as parquet, **not** the v1.0 split the papers report on | https://huggingface.co/api/datasets/docling-project/DocLayNet (and -v1.1, -v1.2) |

`resources/storage.csv` has DocLayNet at 30 GB "estimate"; the measured value is 30.0 GB download (27.95 GiB) and 32.3 GB extracted. Updating that row is left to the owner/curator.

Downloader: `experiments/shared/get_doclaynet.sh` (shared with E-B2-04). `DOCLAYNET_SPLITS=all` downloads the full zip with `curl -C -` (resumable), checks the exact byte size, unzips (CRC-checked), verifies, and deletes the zip unless `KEEP_ZIP=1` (peak disk ~62 GB). Any subset (`test`, `val,test`, ...) is fetched member by member from the same zip with HTTP range requests (`shared/doclaynet_zip.py`, CRC32 checked per file, resumable); the COCO json of all three splits is always fetched. Verification: image count per split, 11 categories, every referenced PNG present. Over 50 GB stops unless `ALLOW_OVER_50GB=1` (no option of this script reaches it). The range mode was tested on 2026-11-28 by extracting three members; a full subset run was not done here.

## Methods

Chosen: three released checkpoints trained or fine-tuned on DocLayNet, with weights at a pinned Hugging Face revision and sha256, a documented class mapping, and a licence that allows evaluation. They cover three env families: Ultralytics-fork YOLO, Deformable DETR, RT-DETRv2.

### 1. DocLayout-YOLO, DocSynth300K-pretrained, fine-tuned on DocLayNet (`doclayout-yolo`)

| | |
| --- | --- |
| Weights | https://huggingface.co/juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained, file `doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt`, revision `51b2c54a642013022382c3d2bd76e84b07656b4a`, sha256 `0ddfc7f4…7ccfb1db`, 40,720,310 bytes (HF API) |
| Weights licence | apache-2.0 (model card metadata, same page) |
| Code | https://github.com/opendatalab/DocLayout-YOLO (commit `32a8ec27` on main, 2025-04-14); PyPI `doclayout-yolo==0.0.4` ("pip install doclayout-yolo" for inference, README "Installation"). **Licence AGPL-3.0** (GitHub licence field; `pyproject.toml`), an Ultralytics fork. Using it for internal evaluation does not trigger AGPL obligations; distributing modified code or offering it as a network service would |
| Class mapping | `doclayout_yolo/cfg/datasets/doclaynet.yaml`: 0 Caption … 10 Title, same order as DocLayNet ids 1–11. `predict.py` maps by name and stops on any mismatch. UNVERIFIED: that the checkpoint's stored `names` equal this yaml (weights not opened here); checked at run time |
| Eval setting | imgsz 1120 (README table "Training and Evaluation"; arXiv 2410.12628 Sec. 5.3 "longer side is resized to 1120"). conf 0.001, iou 0.7, max_det 300: values for val mode in `doclayout_yolo/cfg/default.yaml`. The authors' eval command is `python val.py --data doclaynet --model checkpoint.pt --device 0 --batch-size 64` (`assets/script.sh`), which needs their 29.7 GB YOLO-format copy (`juliozhao/doclayout-yolo-DocLayNet`, `doclaynet.tar.gz` 29,687,045,911 bytes); we predict on the official PNGs instead |
| Reported | README table: DocLayNet, pretrained ✓, AP50 93.4, mAP 79.7. **On the validation split**: arXiv 2410.12628 Sec. 5.1 "DocLayNet validation set is used for evaluation", with a 69,103/6,480/4,994 split (differs from the official 69,375/6,489/4,999). So `run.sh` also scores official val for this method |

### 2. Aryn Deformable DETR trained on DocLayNet (`aryn-deformable-detr`)

| | |
| --- | --- |
| Weights | https://huggingface.co/Aryn/deformable-detr-DocLayNet, `model.safetensors`, revision `d5503a90ae08dd43565de6984a5dd7924cad2400`, sha256 `e3861d34…7ded06809`, 164,653,696 bytes |
| Licence | apache-2.0 (model card metadata). Code: Hugging Face Transformers, Apache-2.0 |
| Class mapping | `config.json` `id2label`: 0 N/A (dropped), 1 Caption … 11 Title, identical to DocLayNet ids |
| Eval setting | `preprocessor_config.json`: shortest_edge 800, longest_edge 1333, mean 0 / std 1. Inference code from the model card "How to use" (`AutoImageProcessor`, `DeformableDetrForObjectDetection`, `post_process_object_detection`). We use threshold 0.0 (the card's 0.7 is for display) and `top_k` 100 (processor default, transformers v4.57.6 `image_processing_deformable_detr.py`). Loaded with `use_pretrained_backbone=False` so timm does not fetch ImageNet weights; all weights come from the safetensors file (check `log.txt` for missing-key warnings) |
| Reported | Model card "Evaluation results": "57.1 box mAP on DocLayNet". Split and scorer not stated |

### 3. Docling `heron` layout model, RT-DETRv2 (`docling-heron`)

| | |
| --- | --- |
| Weights | https://huggingface.co/docling-project/docling-layout-heron, `model.safetensors`, revision `8f39ad3c0b4c58e9c2d2c84a38465abf757272d8`, sha256 `00333a43…c7929e0c`, 171,658,996 bytes |
| Licence | apache-2.0 (model card metadata). Code: Transformers (`RTDetrV2ForObjectDetection`), Apache-2.0 |
| Class mapping | Model card `classes_map` and `config.json`: 0–10 = the 11 DocLayNet classes in DocLayNet order; 11–16 (Document Index, Code, Checkbox-Selected, Checkbox-Unselected, Form, Key-Value Region) have no DocLayNet-v1 class and are dropped (count in `predict_stats_test.json`) |
| Eval setting | `preprocessor_config.json`: resize 640×640, rescale 1/255, no normalisation. Inference code from the model card "Inference code example". Threshold 0.0, matching the "all scores, no post-processing" row of arXiv 2509.11720 Table 3 |
| Reported | arXiv 2509.11720 Table 3, DocLayNet (11 classes), COCO tools: 0.699 (direct, all scores), 0.660 (score > 0.5), 0.564 (docling post-processing). Training corpus "unifies a post-processed version of the DocLayNet" plus other sets (Data section); exclusion of DocLayNet test pages is not stated |

### 4. hantian YOLO26-L on DocLayNet (`yolo-doclaynet`, added 2026-12-01)

| | |
| --- | --- |
| Weights | https://huggingface.co/hantian/yolo-doclaynet, file `yolo26l-doclaynet.pt`, revision `49b97586dbd3bdae169e8f5e165710d0facf5f1e`, sha256 `073e3622…2cc0a15cc2ce95b`, 53,098,213 bytes (HF API `?blobs=true`, 2026-12-01) |
| Licence | **AGPL-3.0** (model card metadata). The owner accepted it on 2026-12-01: all use is research, no licence gate. Code: Ultralytics (AGPL-3.0) |
| Why this size | Best released model by the repo's reported test mAP50-95: YOLO26-L 0.82 (the X model, 0.819, is sold separately) |
| Class mapping | Repo `convert_dataset.py`: YOLO class = DocLayNet `category_id - 1`, names Caption … Title. `predict.py` maps by name and stops on any mismatch |
| Eval setting | imgsz 1024: `train.py` default; Ultralytics stores it in the checkpoint and the repo's `eval.py` (`model.val(split="test")`) reuses it. conf 0.001, iou 0.7, max_det 300: Ultralytics val defaults. Package `ultralytics==8.4.212` (PyPI 2026-11-13; YOLO26 needs 8.4.x) |
| Reported | Repo README (https://github.com/ppaanngggg/yolo-doclaynet), "Detailed Model Performance Metrics": YOLO26 Large, 24.8M params, mAP50-95 **0.82 on the DocLayNet test split**, Ultralytics validator on the author's YOLO-format labels (boxes divided by 1025). Single-author release, no paper |

### Checked and not chosen

- (Added later as method 4, see above.) `hantian/yolo-doclaynet` (https://huggingface.co/hantian/yolo-doclaynet, YOLOv8/10/11/12/26 on DocLayNet, **AGPL-3.0 weights**, reports Ultralytics mAP50-95 on the test split in https://github.com/ppaanngggg/yolo-doclaynet README "Detail Results"). A good fourth run (Ultralytics, test split); left out to keep 3 methods and because it is a single-author release rather than a paper's. Easy to add as a 4th `case` if the owner wants it.
- LayoutParser / Detectron2 model zoo, DiT and LayoutLMv3 official checkpoints: no DocLayNet-trained official weights found (official releases are PubLayNet). The many community LayoutLMv3/LiLT "DocLayNet" checkpoints on HF are token/line classifiers or tests, not box detectors with a stated eval. So no Detectron2 run in this pack; `detect-detectron2` from the experiments row is not used.
- DocLayNet paper baselines (Mask R-CNN, Faster R-CNN, YOLOv5): no weights linked from https://github.com/DS4SD/DocLayNet.

## Environments and pins

One venv per method under `$DATA_ROOT/_envs/` plus one scorer venv, so every method is scored by the same pycocotools build.

| venv | packages | source of the pin |
| --- | --- | --- |
| `E-B2-02-scorer` | pycocotools==2.0.11, numpy==1.26.4 | PyPI (latest pycocotools on 2026-11-28) |
| `E-B2-02-doclayout-yolo` | torch==2.5.1, torchvision==0.20.1, doclayout-yolo==0.0.4, numpy==1.26.4, huggingface-hub==0.36.2 | PyPI; doclayout-yolo requires torch>=2.0.1 |
| `E-B2-02-aryn-deformable-detr` | torch 2.5.1, transformers==4.57.6, timm==1.0.19, huggingface-hub==0.36.2, pillow==11.3.0 | transformers 4.57.6 metadata: huggingface-hub>=0.34,<1.0; timm<=1.0.19 |
| `E-B2-02-docling-heron` | torch 2.5.1, transformers==4.57.6, huggingface-hub==0.36.2, pillow==11.3.0 | heron `config.json` written by transformers 4.53.0.dev0 |
| `E-B2-02-yolo-doclaynet` | torch 2.5.1, ultralytics==8.4.212, numpy==1.26.4, huggingface-hub==0.36.2 | YOLO26 support starts in Ultralytics 8.4 |

torch 2.5.1 is chosen on purpose: torch 2.6 changed the `torch.load` default to `weights_only=True`, which older Ultralytics forks do not expect (UNVERIFIED for this fork; avoided rather than tested).

## UNVERIFIED (check on the DGX)

- The DGX NVIDIA driver supports the PyPI torch 2.5.1 wheel (CUDA 12.4 build). If not, set `TORCH_INDEX_URL=https://download.pytorch.org/whl/cu118` (or the matching index) before `setup.sh`.
- `doclayout-yolo` pulls `opencv-python`, which needs `libGL.so.1`. If `import doclayout_yolo` fails with that error, install `libgl1` (system) or replace with `opencv-python-headless` in that venv and note it in `notes.md`.
- numpy 2 compatibility of the DocLayout-YOLO fork (pinned to 1.26.4 instead).
- The DocLayout-YOLO checkpoint's class names (checked at run time).
- Aryn model loads with no missing keys when `use_pretrained_backbone=False` (look in `log.txt`).
- GPU memory, runtime and venv sizes in the table at the top.
- Predictions use `model.predict` per image (letterbox) rather than the fork's batched `val` (rect batches); small differences against the authors' validator are expected and belong in `notes.md`.

## What success looks like

Three run folders with `metrics.json`. Then, for each method, compare with its reported row (after a `read_paper` lead has put that row in `results.csv`): within 1.0 point = reproduced, within 3.0 = partly, else not (HANDOVER 8.6.5). Only heron's reported number is on the same split and scorer type (test, COCO tools); DocLayout-YOLO's is on val with a different split and scorer, Aryn's has no stated split. Write that in `notes.md`.

## Owner decisions

1. Add `hantian/yolo-doclaynet` (AGPL weights) as a 4th method? **Decided 2026-12-01: yes** (zero-shot inference, research use; YOLO26-L).
2. Heron may have seen DocLayNet test pages in training (not stated). Accept as is, or ask the docling authors?
3. `resources/storage.csv` DocLayNet row: change 30 GB "estimate" to the measured 30.0 GB download / 32.3 GB extracted.
