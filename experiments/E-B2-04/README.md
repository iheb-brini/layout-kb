# E-B2-04 — Fine-tune one YOLO-family and one DETR-family layout detector on DocLayNet

> **Budget (read first).** Approved by the owner on 2026-11-28 (resources/experiments.csv, row E-B2-04), including
> runs above 6 GPU-hours. Cap for the whole experiment: **40 GPU-hours** on up to 3 A100s sized as 32 GB.
>
> | Run | Epochs | Expected GPU-hours (estimate, UNVERIFIED) |
> | --- | --- | --- |
> | `eval_released.sh` (released DocLayout-YOLO checkpoint, no training) | 0 | ~0.3 |
> | YOLO, `SHORT=1` (first pass) | 15 | ~5.5 |
> | DETR, `SHORT=1` (first pass) | 12 | ~5.5 |
> | YOLO, default (budget) | 40 | ~14 |
> | DETR, default (budget) | 30 | ~13.5 |
> | YOLO, `FULL_RECIPE=1` (published: 500 epochs) | 500 | ~175, **over budget** |
> | DETR, `FULL_RECIPE=1` (COCO 6x: 72 epochs) | 72 | ~32, **most of the budget alone** |
>
> SHORT pass + budget pass + evaluation ≈ 39 GPU-hours. Each run adds ~0.3 GPU-hours of prediction on val + test.
> No download in this pack exceeds 50 GB (DocLayNet itself, 28 GiB, is fetched by the shared script).
>
> **How the estimate was made (UNVERIFIED).** Neither repository publishes training throughput. Assumed with AMP on
> one A100: ~55 img/s for YOLOv10m-doclayout at 1120 px and ~45 img/s for RT-DETRv2-L at 640 px, 69,375 training pages
> per epoch plus a 6,489-page val pass per epoch (both trainers validate every epoch). That gives ~0.36 and ~0.45
> GPU-hours per epoch. **Run `SHORT=1` first:** each run writes `train_gpu_hours_per_epoch` to `metrics.json`; set
> `YOLO_EPOCHS` / `DETR_EPOCHS` for the second pass from the measured value and the remaining budget.

> **Measured on the DGX, 2026-12-11 (A100-SXM4-40GB, shared host).** RT-DETRv2-L, 2 GPUs, total batch 16:
> 0.4583 s/it x 4336 it = 33:07 per epoch, **~1.10 GPU-h/epoch** before validation (estimate above: 0.45).
> DocLayout-YOLO, 3 GPUs, batch 24: 2.04 it/s x 2891 it = ~23.6 min per epoch, **~1.18 GPU-h/epoch** before
> validation (estimate above: 0.36). The SHORT pass alone is therefore ~33 GPU-h, and the default 40 / 30 epoch
> budget pass (~85 GPU-h) does not fit the 40 GPU-h cap. Pick `YOLO_EPOCHS` / `DETR_EPOCHS` from these rates.
> Fixes made on the DGX the same day: pinned `yolov8n.pt` for the AMP check, physical GPU ids for DocLayout-YOLO
> `--device` (see `common.sh`, `YOLO_DEVICES`), `faster-coco-eval==1.7.2` for RT-DETRv2 validation, and
> `--method` / `--split` passed to the scorer.

> **DocLayNet raw archived (2026-12-11), local copy deleted to free disk.** `$DATA_ROOT/doclaynet/raw` (COCO json +
> PNG, 81,224 files, 32,194,069,345 bytes) was streamed as `tar | zstd -1` to Google Drive (folder
> `1m1zdWdA8FZT_UfmqJBpGPvaUM-2_50SO`) in 8 parts, `E-B2-04-doclaynet-raw.tar.zst.part-00` .. `part-07` (7 x 4 GiB +
> 1,508,803,624 bytes; one single-file `rclone rcat` failed twice on a Drive 403 rate limit at the final request).
> Concatenated stream: 31,573,574,696 bytes, md5 `d179c5feb68744a77ea9d9e9d172d06f`; per-part md5s in
> `E-B2-04-doclaynet-raw.tar.zst.parts.md5` (also on Drive and in `$DATA_ROOT/_archives/`). Verified by streaming back:
> 81,227 tar entries, identical names to the local tree. `$DATA_ROOT/doclaynet/yolo` was kept; its image symlinks dangle
> until restore. Restore before running E-B2-04: `python scripts/drive_catalog.py get ds-doclaynet` (streams the
> parts in order and checks the stream md5). Since 2026-12-14 the parts live in Drive folder `datasets/doclaynet/`
> (see `docs/DRIVE_CATALOG.md`).

## Question

Can a reported DocLayNet training result be reproduced from the published recipe (experiments.csv, E-B2-04)?
One YOLO-family and one DETR-family detector are fine-tuned on DocLayNet train and scored with COCO mAP@[.5:.95]
(plus mAP@0.5 and per-class AP) on the DocLayNet **test** split, and also on **val**, because the DocLayout-YOLO paper
evaluates on val (see "Comparability").

## Running

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
cd "$KB_ROOT/experiments/E-B2-04"
bash setup.sh                                   # venvs, code, DocLayNet, YOLO labels, DocLayout-YOLO weights
ACCEPT_RTDETR_WEIGHTS=1 bash setup.sh           # only after you accept the RT-DETR weights licence question below
CUDA_VISIBLE_DEVICES=0,1,2 SHORT=1 bash run.sh  # first pass (~12 GPU-hours total)
CUDA_VISIBLE_DEVICES=0,1,2 bash run.sh          # budget pass, or YOLO_EPOCHS=.. DETR_EPOCHS=.. bash run.sh
```

`STEPS="yolo"` (or `released`, `detr`) runs single steps. The two trainings can also run at the same time on
different GPUs: `CUDA_VISIBLE_DEVICES=0 bash train_yolo.sh` and `CUDA_VISIBLE_DEVICES=1,2 bash train_detr.sh`.
The DETR step needs a GPU count that divides its total batch of 16 (1, 2 or 4). With 3 visible GPUs it uses the first 2
(`total_batch_size % world_size` assert in `rtdetrv2_pytorch/src/core/yaml_config.py`, `get_rank_batch_size`).

## Files

| File | Purpose |
| --- | --- |
| `setup.sh` | Clones both repos at pinned commits into `$DATA_ROOT/_src/`, creates `$DATA_ROOT/_envs/e-b2-04-doclayout-yolo` and `$DATA_ROOT/_envs/e-b2-04-rtdetrv2`, calls `experiments/shared/get_doclaynet.sh`, checks the split sizes, converts the labels, downloads and checks the weights. Safe to re-run. |
| `coco_to_yolo.py` | DocLayNet COCO → YOLO txt in `$DATA_ROOT/doclaynet/yolo/` (images are symlinks), with the 11 classes in DocLayNet `category_id` order. |
| `train_yolo.sh` | DocLayout-YOLO fine-tune, then prediction and scoring on val and test. |
| `train_detr.sh` | RT-DETRv2-L fine-tune, then prediction and scoring on val and test. |
| `eval_released.sh` | Scores the released DocLayout-YOLO DocLayNet checkpoint with the same pipeline (no training). |
| `run.sh` | Calls the three steps; `SHORT=1`, `FULL_RECIPE=1`, `STEPS`, `CUDA_VISIBLE_DEVICES`. |
| `predict_yolo.py`, `predict_detr.py` | Write COCO results JSON (`image_id`, `category_id`, `bbox` xywh, `score`). |
| `runinfo.py` | Writes `config.yaml` and `metrics.json` of a run folder. |
| `common.sh` | Paths, pins, GPU detection, run-folder helpers, scorer call. |

Each run writes `$KB_ROOT/runs/<YYYYMMDD>-experimenter-<method>-doclaynet-train/` (`-eval` for the released check)
with `config.yaml`, `command.txt`, `env.txt`, `log.txt` (head and tail if over 6,000 lines), `metrics.json`,
`notes.md`, plus the small `score_val.json`, `score_test.json` and the per-epoch training table. Method slugs:
`doclayout-yolo`, `rtdetrv2-r50` (with `-short`, `-full` or `-custom` for other schedules) and
`doclayout-yolo-released`. Checkpoints, predictions and full logs stay in `$DATA_ROOT/_checkpoints/E-B2-04/<run-id>/`.

## Data

| Item | Value | Where read |
| --- | --- | --- |
| Dataset | DocLayNet core (PNG 1025×1025 + COCO json) | https://github.com/DS4SD/DocLayNet README, "Download" and "Data format details" |
| Size | 28 GiB (core zip), 80,863 pages | same README, download table |
| Splits | train 69,375 / val 6,489 / test 4,999 (checked by `setup.sh`) | same README, `load_dataset` output |
| Licence | CDLA-Permissive-1.0 | https://github.com/DS4SD/DocLayNet/blob/main/LICENSE (first line) |
| Classes | Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text, Title (ids 1..11) | DocLayout-YOLO `doclayout_yolo/cfg/datasets/doclaynet.yaml` lists the same order as names 0..10; `coco_to_yolo.py` re-reads the order from the json and warns if it differs |

Download is done by `experiments/shared/get_doclaynet.sh` (another pack) into `$DATA_ROOT/doclaynet/raw/`.
`common.sh` looks for `COCO/train.json` up to 4 levels below that and expects `PNG/` beside `COCO/`.
DocLayout-YOLO's own prepared copy (https://huggingface.co/datasets/juliozhao/doclayout-yolo-DocLayNet) is **not** used.

## YOLO family: DocLayout-YOLO (recipe published for DocLayNet)

Chosen because it is the only YOLO-family model we found with a published DocLayNet fine-tuning command,
released checkpoints and a reported number for the same setting.

| Item | Value | Where read |
| --- | --- | --- |
| Code | https://github.com/opendatalab/DocLayout-YOLO, commit `32a8ec276b3d79bf40561c4bc4b8e21ef32ac6fd` (main, 2026-11-28) | GitHub API |
| Code licence | AGPL-3.0 (an Ultralytics fork) | `LICENSE` (first line), `pyproject.toml` `license`, GitHub API `license.spdx_id` |
| Install | `pip install -e .` (README uses `conda create -n doclayout_yolo python=3.10`; we use a venv) | README "1. Environment Setup" |
| Recipe | `python train.py --data doclaynet --model m-doclayout --epoch 500 --image-size 1120 --batch-size 64 --project public_dataset/doclaynet --plot 1 --optimizer SGD --lr0 0.02 --pretrain doclayout_yolo_docsynth300k_imgsz1600.pt` | `assets/script.sh` line 17 ("DocLayNet finetune") |
| Training setup | 8 GPUs, global batch 64 (8 per device), imgsz 1120, lr 0.02 | README "Training and Evaluation" table; paper Sec. 5.3 (8×A100) |
| train.py defaults kept | momentum 0.9, warmup 3 epochs, mosaic 1.0, val every epoch, save_period 10, patience 100, workers 4 | `train.py` argparse |
| Trainer defaults kept | nbs 64 (gradient accumulation to 64), lrf 0.01, weight_decay 5e-4, close_mosaic 10, AMP on, seed 0 | `doclayout_yolo/cfg/default.yaml`; `doclayout_yolo/engine/trainer.py` lines 291 and 306 |
| Init weights | `doclayout_yolo_docsynth300k_imgsz1600.pt`, 162,006,486 B, sha256 `646d269f…d778f`, HF `juliozhao/DocLayout-YOLO-DocSynth300K-pretrain` rev `0280732b…` | HF API `?blobs=true` |
| Released DocLayNet checkpoint | `doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt`, 40,720,310 B, sha256 `0ddfc7f4…1db`, HF `juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained` rev `51b2c54a…` | HF API; README table row "DocLayNet / ✓ pretrained" |
| Weights licence | Both HF model cards say `apache-2.0`, while the code is AGPL-3.0 | HF API `cardData.license` |

What we change (also in each run's `notes.md`): `--data doclaynet_kb` (our conversion, registered as
`doclayout_yolo/cfg/datasets/doclaynet_kb.yaml` in the editable clone), `--project` (checkpoint dir), `--device`
(visible GPUs), `--epoch` (15 / 40 / 500), and `--batch-size` = 8 × GPUs. The trainer accumulates gradients to
`nbs=64` (`accumulate = round(nbs / batch)`, trainer.py line 306), so the effective batch is 64 with 1 or 2 GPUs
and 72 with 3.

AMP check file (checked on the DGX, 2026-12-11): the Ultralytics AMP check loads `yolov8n.pt` from the cwd at
train start (`doclayout_yolo/utils/checks.py`, `check_amp`). The fork's download URL is broken
(`github.com/doclayout_yolo/assets`) and `check_amp` only catches download errors, so without the file the first
SHORT run died with `FileNotFoundError` under DDP. `train_yolo.sh` now uses a pinned file (Ultralytics AGPL-3.0,
research use) and links it into `$SRC_YOLO/yolov8n.pt`:

| Item | Value |
| --- | --- |
| URL | https://github.com/ultralytics/assets/releases/download/v8.1.0/yolov8n.pt |
| Size | 6,534,387 B (GitHub releases API) |
| sha256 | `31e20dde3def09e2cf938c7be6fe23d9150bbbe503982af13345706515f2ef95` (computed 2026-12-11; GitHub lists no digest) |
| Local copy | `$DATA_ROOT/_weights/E-B2-04/yolov8n.pt` |

The file pickles `ultralytics.*` classes that the fork cannot import, so `check_amp` logs "checks skipped" and keeps
`amp=True` (the recipe's setting; same as upstream Ultralytics offline). `train_yolo.sh` exports
`YOLO_AUTOINSTALL=false`, otherwise the fork would `pip install ultralytics` into the environment at that point
(`doclayout_yolo/nn/tasks.py`, `torch_safe_load`). No hyperparameter changes.

## DETR family: RT-DETRv2-L, closest documented COCO recipe (no DocLayNet recipe published)

What we checked:
- The DocLayout-YOLO paper reports DINO-4scale R50 on DocLayNet (mAP 77.7, AP50 93.5, Table 2, https://arxiv.org/abs/2410.12628),
  but gives no DINO hyperparameters for that run.
- https://huggingface.co/Aryn/deformable-detr-DocLayNet (Apache-2.0) states "57.1 box mAP on DocLayNet" with no
  training recipe.
- RoDLA (https://arxiv.org/abs/2403.14442) reports DINO-based models on DocLayNet; we found no public code or
  config for it (UNVERIFIED: only search results were read, not the paper or supplement).
- The Docling layout paper (https://arxiv.org/abs/2509.11720) trains RT-DETR/RT-DETRv2/D-FINE on a larger corpus that
  includes DocLayNet (UNVERIFIED: from search results only), so it would not be a DocLayNet-only recipe.

So we use the official RT-DETRv2 COCO recipe, which takes COCO json directly (no conversion), runs on current
PyTorch without custom CUDA ops, and has a documented fine-tune ("Tuning") command.

| Item | Value | Where read |
| --- | --- | --- |
| Code | https://github.com/lyuwenyu/RT-DETR (`rtdetrv2_pytorch/`), commit `df2a96c8c3a098567a1149bf0248da6efe6d495d` (main, 2026-11-28) | GitHub API |
| Code licence | Apache-2.0 | GitHub API `license.spdx_id` |
| Install | `pip install -r requirements.txt`; torch 2.4 / torchvision 0.19 is the newest pair in the version table | `rtdetrv2_pytorch/README.md`, "Setup" |
| Config | `configs/rtdetrv2/rtdetrv2_r50vd_6x_coco.yml` (RT-DETRv2-L, COCO AP 53.4) | README Model Zoo |
| Recipe values kept | 72 epochs (`epoches`), AdamW lr 1e-4, backbone lr 1e-5, wd 1e-4, betas (0.9, 0.999), no wd on encoder/decoder norms, warm-up 2000 iters, MultiStepLR milestone 1000 (constant LR), EMA 0.9999 (warm-ups 2000), clip 0.1, AMP, total batch 16, train augmentations and multiscale 480–800, input 640×640, 300 queries, sync BN | `configs/rtdetrv2/include/optimizer.yml`, `include/dataloader.yml`, `include/rtdetrv2_r50vd.yml`, `configs/runtime.yml` |
| Command | `torchrun --master_port=9909 --nproc_per_node=N tools/train.py -c <config> -t <checkpoint> --use-amp --seed=0` | README Usage "3. Tuning" |
| Init weights | `rtdetrv2_r50vd_6x_coco_ema.pth`, 172,519,423 B, https://github.com/lyuwenyu/storage/releases/download/v0.1/rtdetrv2_r50vd_6x_coco_ema.pth | README Model Zoo link; size from the GitHub releases API |
| Weights licence | **Unclear**: the `lyuwenyu/storage` repo states no licence (GitHub API `license: null`); the code repo is Apache-2.0. No checksum is published. | GitHub API |

Settings we set ourselves (in the generated `rtdetrv2_r50vd_doclaynet.yml`, copied to each run folder):
1. `num_classes: 12`, `remap_mscoco_category: False`: with remap off the dataset uses `category_id` as the label
   (`src/data/dataset/coco_dataset.py`, `ConvertCocoPolysToMask`), so DocLayNet ids 1..11 need 12 logits (index 0 unused).
2. `epoches`: 12 (SHORT) / 30 (budget) / 72 (full).
3. Augmentation and multiscale stop at the last epoch (`policy.epoch` and `collate_fn.stop_epoch` = epochs − 1),
   as the official 71 of 72.
4. `checkpoint_freq: 100000`: keep only `last.pth` and `best.pth` (`runtime.yml` saves a checkpoint every epoch).
5. `PResNet.pretrained: False`: the backbone comes from the COCO checkpoint, so the separate ImageNet backbone
   download (`src/nn/backbone/presnet.py`) is skipped.
6. Image and annotation paths; GPU count (1, 2 or 4) with the total batch of 16 kept.
7. Input stays 640×640 as in the COCO recipe, although DocLayNet pages are 1025×1025. This is a known weakness for
   small text boxes and is the first thing to change if results are poor (that would be a new, separately named run).

Shape-mismatched weights (the class heads) are skipped on load (`src/solver/_solver.py`, `load_tuning_state` / `_matched_state`).
Checkpoint scored: `best.pth` (best val AP by the trainer's own evaluator), EMA weights, loaded as in
`references/deploy/rtdetrv2_torch.py`.

## Environment

Two venvs, one per method (their pins differ): `$DATA_ROOT/_envs/e-b2-04-doclayout-yolo` and
`$DATA_ROOT/_envs/e-b2-04-rtdetrv2`. Both use `torch==2.4.1 torchvision==0.19.1` from
`https://download.pytorch.org/whl/cu121` (install line from https://pytorch.org/get-started/previous-versions/,
v2.4.1). Set `TORCH_INDEX_URL` for another CUDA build, `PYTHON` for another interpreter (default `python3.10`).
These are new environments; `resources/environments.csv` lists only generic `detect-ultralytics` and
`detect-transformers` rows.

## Evaluation

`predict_yolo.py` / `predict_detr.py` write COCO results JSON for val and test; `../E-B2-02/eval_coco.py` (written by
the E-B2-02 pack) scores them against the official `COCO/<split>.json`. YOLO predictions use imgsz 1120, conf 0.001
and max_det 300 (the Ultralytics validation defaults, `cfg/default.yaml`); DETR predictions keep the top 300 queries.
`metrics.json` keeps the scorer output per split under `scores` and lifts mAP / mAP@0.5 when it finds them.

## Comparability

- DocLayout-YOLO reports DocLayNet mAP 79.7 / AP50 93.4 (with DocSynth300K pretraining; README table) and the paper
  says "DocLayNet validation set is used for evaluation" (arXiv 2410.12628, Sec. 5.1). Compare our **val** score with
  it. The paper lists 69,103 / 6,480 / 4,994 pages, fewer than the official 69,375 / 6,489 / 4,999 we use.
- `eval_released.sh` scores the released checkpoint first, so the gap between "released weights, our pipeline" and
  "our training, our pipeline" separates pipeline differences from training differences (HANDOVER 8.6 step 3).
- For RT-DETRv2 no DocLayNet number exists to reproduce; its result is a measured baseline only.
- Reported numbers are not entered here: they come through `read_paper` leads, and the comparison goes in `notes.md`.

## What success looks like

- Both trainings finish and produce val and test mAP@[.5:.95], mAP@0.5 and per-class AP.
- Released DocLayout-YOLO checkpoint on val within 1.0 point of the reported 79.7 (pipeline check).
- DocLayout-YOLO budget run on val compared against 79.7 under HANDOVER 8.6 tolerances (≤1.0 reproduced, ≤3.0 partly),
  with the shortened schedule stated as the main deviation.

## Disk

Estimates (UNVERIFIED; measure on the first run): YOLO checkpoints ~0.16 GB each (the DocSynth300K training file is
162 MB), `last.pt`, `best.pt` and one every 10 epochs → ~1 GB for 40 epochs, ~0.5 GB for 15, ~8.5 GB for 500.
RT-DETRv2 `last.pth` + `best.pth` hold model, EMA and optimizer state, ~0.7 GB each → ~1.5 GB per run.
Predictions: up to 300 boxes × 11,488 val+test pages → up to ~0.4 GB per run. Plan **~4 GB per pass (both methods)**,
~13 GB for the FULL_RECIPE YOLO run, plus ~10 GB for the two venvs and 0.4 GB of weights. DocLayNet (28 GiB) is
counted by the shared downloader. Nothing large goes into the repository.

## Known risks

- GPU-hour estimates are guesses until the SHORT pass measures them (see top).
- Memory: 8 images per GPU at 1120 px for YOLOv10m and 8 per GPU at 640 px for RT-DETRv2-L are expected to fit in
  32 GB but were not measured (UNVERIFIED). If out of memory: `YOLO_BATCH_PER_GPU=4` (accumulation keeps 64).
- The shortened schedules compress the YOLO linear LR decay and leave `close_mosaic=10` unchanged, so mosaic is off
  for the last 10 of 15 epochs in SHORT.
- `opencv-python` (a DocLayout-YOLO dependency) needs `libGL.so.1`; headless servers may lack it.
- `numpy<2` is pinned by us as a precaution for the older Ultralytics fork (UNVERIFIED need).
- The `eval_coco.py` command line (`--gt --pred --out`) is assumed (UNVERIFIED; `common.sh`, `score_preds`). A scorer
  failure does not lose the run: predictions stay in the checkpoint folder and can be re-scored.
- Our YOLO scoring uses `predict()` one image at a time rather than the trainer's batched rectangular validation, so it
  can differ slightly from the trainer's own val mAP in `train_results.csv`.

## UNVERIFIED items (all also marked in the scripts)

1. GPU-hours per epoch, memory per GPU and checkpoint sizes (estimates above).
2. CLI of `../E-B2-02/eval_coco.py`.
3. Location of COCO/ and PNG/ inside `$DATA_ROOT/doclaynet/raw/` as unpacked by `get_doclaynet.sh` (searched for).
4. `numpy<2` pin; behaviour of the fork's AMP check without internet.
5. Which DocLayNet pages DocLayout-YOLO dropped from its prepared copy.

## Owner decisions

1. **RT-DETRv2 weights licence**: the COCO checkpoint is hosted without a stated licence. Accept it
   (`ACCEPT_RTDETR_WEIGHTS=1 bash setup.sh`) or ask for another DETR choice (for example DINO-4scale R50, which the
   DocLayout-YOLO paper reports on DocLayNet but which needs custom CUDA ops and has no published DocLayNet settings).
2. **Schedule for the second pass** once SHORT has measured GPU-hours per epoch: the default 40 / 30 epochs, or other
   `YOLO_EPOCHS` / `DETR_EPOCHS` values within the remaining budget. The full published 500-epoch YOLO schedule does not
   fit 40 GPU-hours.
3. Whether the YOLO weights (HF cards say Apache-2.0) are treated as AGPL-3.0 like the code.
