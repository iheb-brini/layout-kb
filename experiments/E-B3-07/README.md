# E-B3-07 — Very few-shot text-line detection on cluttered Arabic-script pages

> **Budget (read first).** No download: every dataset, environment and weight file is reused from
> E-B3-06 (shared data layer), E-B3-02/E-B3-05 (kraken) and E-B7-04 (U-Net venv, ImageNet encoder).
> GPU: one GPU per job, sized for 32 GB, one job per GPU (`GPUS="0 1 2"`).
> **UNVERIFIED estimate: about 8.9 GPU-hours per dataset as an upper bound (27 jobs, 100 test pages),
> 36 GPU-hours for the four core datasets, about 27 expected** (section "Time"). No single job is
> near 6 GPU-hours. `run.sh` computes the estimate from the real page counts before any GPU work
> and **stops above 40 GPU-hours** unless `APPROVE_OVER_BUDGET=1`. With more than four prepared
> datasets the default grid is over budget: see "What to cut".

## Question

`resources/experiments.csv`, row E-B3-07 (kind `train`, tier T2, approved for the DGX, depends on
the E-B3-06 shared data layer): "With 1, 3 or 5 annotated pages, how much do Kraken fine-tuning,
a connectivity-aware UNet++ and a plain U-Net improve over zero-shot on the same pages?"
Owner's goal (2026-12-02): text-line detection on very hard Arabic-script pages (dense diacritics,
touching lines, curved or multi-oriented lines, marginalia), zero-shot or very small few-shot.

Grid: every prepared dataset × 3 methods × k ∈ {1, 3, 5} × 3 seeded page draws (`s0 s1 s2`, the
draws of `splits.json`), each adapted on its k pages and scored on the dataset's full test split,
the same pages as E-B3-06's zero-shot runs.

## How to run

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
(cd $KB_ROOT/experiments/E-B3-06 && bash setup.sh)     # shared layer + prepared datasets (other pack)
cd $KB_ROOT/experiments/E-B3-07
bash setup.sh                                          # checks only; installs and downloads nothing
GPUS="0" SMOKE=1 bash run.sh                           # 1 dataset, k=1, s0, 3 methods, 3 test pages, minutes
ESTIMATE_ONLY=1 bash run.sh                            # job list + GPU-hour estimate, no GPU work
GPUS="0 1 2" bash run.sh                               # full grid; re-run the same line to resume
```

One job by hand: `CUDA_VISIBLE_DEVICES=4 bash run_one.sh unetpp-cc BADAM 3 s1`.
After the smoke test, set the `SEC_*` speed constants (below) from the smoke runs' `metrics.json`
`timing` and run `ESTIMATE_ONLY=1` again.

**Resume.** A job whose run folder has `metrics.json` with `"status": "complete"` is skipped. An
unfinished job continues in the same run folder: kraken's finished training (`train_done.json`),
the pixel models (`final.pt`, and each UNet++ stage), and every predicted test page are reused from
`$DATA_ROOT/arabic-lines/_work/e-b3-07/<job>/`. A job refuses to resume with other settings
(`knobs.txt`); `OVERWRITE=1` starts again.

### Knobs (environment variables, defaults in brackets)

`run.sh`: `GPUS` [`$CUDA_VISIBLE_DEVICES` or 0], `SMOKE` [0], `SMOKE_DATASET` [first prepared],
`DATASETS` [all prepared datasets listed in `datasets.json`], `METHODS` [`kraken-ft unetpp-cc unet`],
`KS` [`1 3 5`], `SEEDS` [`s0 s1 s2`], `SEEDS_K1/SEEDS_K3/SEEDS_K5` [= SEEDS], `OVERWRITE` [0],
`APPROVE_OVER_BUDGET` [0], `ESTIMATE_ONLY` [0], `RUN_DATE` [today].
Per job (also settable for `run_one.sh`): `VAL_LIMIT` [5], `TEST_LIMIT` [0 = all; breaks
comparability with zero-shot], `KRAKEN_STEPS` [1000], `KRAKEN_QUIT` [fixed], `KRAKEN_EPOCH_PAGES`
[20], `KRAKEN_MIN_STEPS` [300] and `KRAKEN_LAG` [10] (only with `KRAKEN_QUIT=early`),
`KRAKEN_WORKERS` [4], `CHUNK` [50], `UNET_STEPS` [3000], `UNET_VAL_EVERY` [250], `UNETPP_EPOCHS1/2`
[100/100], `UNETPP_PATIENCE1/2` [10/30], `UNETPP_EPOCH_PATCHES` [256], `CC_WORKERS` [4], `MAX_SIDE`
[2048], `EDGE_PX` [1], `PP_EXTRA` [""; extra `postprocess.py lines` options, applied to both pixel
methods], `EXAMPLES` [1], `SCORE_PY` [kraken venv python].
Estimate constants (seconds, UNVERIFIED): `SEC_KRAKEN_STEP` [0.35], `SEC_KRAKEN_EPOCH` [5],
`SEC_KRAKEN_VAL_PAGE` [1.0], `SEC_KRAKEN_TEST_PAGE` [3.7], `SEC_UNET_STEP` [0.16], `SEC_UNETPP_STEP`
[0.15], `SEC_CC_STEP` [0.05], `SEC_PIX_VAL_PAGE` [0.4], `SEC_PIX_TEST_PAGE` [1.5].

## Shared interface (assumed, built in parallel by the E-B3-06 agent)

Coded against the spec given to this pack; `setup.sh` checks that the files exist and otherwise
says to run `experiments/E-B3-06/setup.sh` first. Nothing is written into `experiments/shared/` or
`experiments/E-B3-06/`.

| Item | Assumed | Used by |
| --- | --- | --- |
| `shared/arabic_lines/datasets.json` | list of datasets, read at run time. UNVERIFIED schema: `eb307.py dataset_entries` accepts `{"datasets": [...]}`, a list or a dict; name from `name`/`id`/`slug`/`dataset`; licence from `licence`/`license`(`_id`); entries with `"available": false` skipped | `run.sh`, examples gate |
| `$DATA_ROOT/arabic-lines/<dataset>/` | `images/<page_id>.<ext>`, `gt/<page_id>.xml` (PAGE, TextLine `Coords` + `Baseline`), `splits.json` with `test`, `val`, `fewshot_pool`, `fewshot["1"\|"3"\|"5"]["s0"\|"s1"\|"s2"]`, `difficulty.json` | all |
| `score.py --gt-dir --pred-dir --split-file --out` | UNVERIFIED: scores the pages listed under `test` of the split file, reads `<pred-dir>/<page_id>.xml`, treats a missing prediction as an empty page, writes JSON with an overall section, per-difficulty-bucket and "unseen by kraken default" sections. Run with the kraken venv's python unless `SCORE_PY` is set | `run_one.sh` |

Each job passes score.py a copy of `splits.json` (`splits_run.json`, with `test` cut only when
`TEST_LIMIT` > 0) and a prediction folder holding exactly the test pages. `summarize.py` does not
assume score.py's key names: it finds `overall.*`, a path part containing `bucket`/`difficult`,
and a part containing `unseen` (`SUMMARY_METRICS="a,b"` fixes the columns).

## Data and licences

The data are the shared layer's: same test pages and the shared layer's own seeded few-shot draws
(`fewshot_pool` is disjoint from `test`; `eb307.py jobs` and `setup.sh` check that, and that every
draw has exactly k pages). Licences are those recorded by E-B3-06 in `datasets.json`; this pack
copies nothing into `probe/`. **Example overlays** (3 test pages, GT blue, prediction red) go into
a run folder only when the dataset's licence is stated and has no non-commercial or research-only
term (`eb307.py examples_allowed`): e.g. BADAM (CC-BY-SA-4.0, Zenodo 3274428, as recorded in
`experiments/E-B3-05/README.md`) yes; Muharaf (CC-BY-NC-SA-4.0, same README) and AraMS-28k
(CC BY-NC-SA, `experiments/README.md`, E-B4-03 row) no; unknown licence → no.

Validation: each method selects its checkpoint on the first `VAL_LIMIT` = 5 pages of `val`. That is
annotated data beyond the k pages (decision for the owner, below).

## Method 1 — kraken 7.2, fine-tuned from the default model (`kraken-ft`)

Environment `$DATA_ROOT/_envs/kraken` (E-B3-02; kraken 7.2, Apache-2.0). Commands and settings
are E-B3-05's, which ran on the DGX (`runs/20261129-experimenter-kraken-badam-finetune/command.txt`).

| Fact | Value | Source |
| --- | --- | --- |
| Training command | `ketos -v --config ketos_experiment.yml -d cuda:0 --workers 4 -s <draw> segtrain -i blla.mlmodel -f xml -o <ckpt> -t train.lst -e val.lst` | `experiments/E-B3-05/README.md` "Method and weights"; kraken docs "Fine-tuning" (`--load`), option list |
| Experiment file | written by E-B3-05's `eb305.py expfile` (called by path): class mapping merging every line/region type into the default model's classes, `resize: fail`, `augment: true`, `topline: false`, `lrate 2e-4`, `weight_decay 1e-5`, cosine to `2e-5`, `warmup 200`, `precision 32-true` | `experiments/E-B3-05/eb305.py` `cmd_expfile`; https://kraken.re/7.2/_sources/user_guide/training_segmentation.rst.txt "Experiment Files" |
| Augmentation | on (`augment: true`, `--augment / --no-augment` "Enable image augmentation") | same docs, option list |
| Best model | ketos keeps the 10 best checkpoints by `val_metric` (`ModelCheckpoint(save_top_k=10, monitor='val_metric', mode='max')`) and exports `best_<score>.safetensors`; the pack takes the highest score | `kraken/ketos/segmentation.py` lines 285–299 at tag 7.2; E-B3-05 README |
| Inference | `kraken -I "<dir>/*" -o .json -n --device cuda:0 segment -bl -i best_<score>.safetensors`, then `pagexml.py kraken2page` (`lines[].baseline` → `Baseline`, `lines[].boundary` → `Coords`) | E-B3-05 README; https://kraken.re/7.2/user_guide/inference.html |

**Changes for 1–5 pages (pack's choices).**
1. *Epoch length.* E-B7-04 measured that with 3 pages and 334 epochs kraken spends most of its time
   per epoch, not per step (1,000 steps took 701–3,049 s, `runs/20261129-experimenter-e-b7-04-kraken-*`).
   So each training page is written `ceil(20 / k)` times under different file names (identical
   content, absolute `imageFilename`), giving about 20 page-steps per epoch; with augmentation on,
   each copy is augmented separately (UNVERIFIED: that ketos treats copies as independent samples;
   they are separate files).
2. *Length.* About `KRAKEN_STEPS = 1000` optimiser steps for every k (as E-B7-04's
   `KRAKEN_STEPS`): `epochs = ceil(1000 / (k * ceil(20 / k)))` = 50 for k = 1, 3, 5; `cos_t_max = epochs`;
   validation every epoch (`freq: 1`).
3. *Stopping.* `quit: fixed` with best-checkpoint selection on the validation pages, **not** early
   stopping: in kraken 7.2, `quit: early` sets `max_epochs=-1` (`segmentation.py` line 333), so the
   epoch cap disappears and only `lag` evaluations without gain on `val_mean_iu` end training
   (`kraken/train/blla.py` lines 669–675). That cannot be budgeted. `KRAKEN_QUIT=early` is offered
   (adds `min_epochs`, `lag`; keys = click parameter names, docs note under "Experiment Files").

## Method 2 — connectivity-aware UNet++ (`unetpp-cc`), Sterzinger et al. 2025

Paper: arXiv 2508.19162v1, read by the scout into `cards/methods/connectivity-aware-unetpp.md` and
`cards/papers/arxiv-2508.19162.md` (sections and pages below are the cards' citations).

### The authors' repository cannot be used

Repository https://github.com/RafaelSterzinger/few-shot-tl-seg (redirect from `acpr_few_shot_hist`),
read through the GitHub API on 2026-12-02 at `main` = commit
`a23c73d468b8ae99100ae373f2cf098dfbe1fe4c` (2026-02-11):

| Finding | Where |
| --- | --- |
| **No licence**: API `license: null`, no LICENSE file in the tree, none in the README | `GET /repos/RafaelSterzinger/few-shot-tl-seg`, `git/trees/a23c73d…?recursive=1`, README.md |
| `requirements.txt` is `torch numpy doxapy`, unpinned and incomplete: the code also imports `cv2`, `segmentation_models_pytorch`, `tqdm`, `wandb`, `peft`, `transformers` (main.py, util.py), `albumentations`, `patchify` (data/text_icdar.py) | requirements.txt; main.py lines 1–15; util.py lines 7–8; data/text_icdar.py lines 4–8 |
| The code at HEAD is not the paper's model: `smp.Unet` (not UnetPlusPlus), encoder choices `resnet50`/`resnet101` (default resnet50), plus a LoRA-adapted NVIDIA RADIO model loaded with `trust_remote_code=True` on every run | main.py lines 5, 216–220, 283–284; util.py lines 94–98 |
| Connectivity loss at HEAD uses `beta=0.5`; the paper's chosen setting is beta = 0 | main.py line 74; method card "Key idea" (Sec. 3.2, p. 6; Sec. 5.3) |
| Logs online to the authors' wandb entity unless `--disable_wandb` | main.py line 300 |
| Its notebook says "with the newest version, the fine-tuning is broken" (tested with Python 3.10.16); its first cell clones a private repository with credentials embedded in the URL (not used, not repeated here) | icdar_competition.ipynb cells 0–1 |

So, as the brief allows, **the method is reimplemented minimally from the paper**
(`pixel_train.py --arch unetpp`, `cc_loss.py`); data loading is the pack's. No code was copied
from the repository. Settings that the paper leaves open were *read* from the repository (facts,
not code) and are marked "repo" below.

The connectivity loss is Grim et al. 2025 (arXiv 2501.01022, the paper's ref. [12]); its reference
code https://github.com/AllenNeuralDynamics/supervoxel-loss is MIT (API `license: MIT`, LICENSE,
commit `fbf309abc6042d2585d330b62e6cbfe8f1a9b640`, 2026-04-21). `cc_loss.py` follows its definition
of critical components (`src/supervoxel_loss/loss.py` `get_critical_mask` scaling, `critical_detection_2d.py`)
but is written anew, vectorised with run-length labelling, so that it needs no scipy and runs in
the E-B7-04 venv unchanged.

### Recipe

| Item | Value | Source |
| --- | --- | --- |
| Model | `smp.UnetPlusPlus(encoder_name="resnet34", encoder_weights=None, classes=1)`, encoder filled from E-B7-04's ImageNet file | paper Sec. 3.1, 4.1 (UNet++, ResNet34 ImageNet); smp v0.5.0 `decoders/unetplusplus/model.py`; loading as `experiments/E-B7-04/unet_train.py` |
| Patches | 448 × 448, random rotation [-5°, 5°], shear [-3°, 3°] | paper Sec. 3.1 (card "Inputs / outputs"); repo data/text_icdar.py lines 16–17, 32 |
| Epoch | 256 random patches (= 32 steps of batch 8) | repo data/text_icdar.py line 75 (`4*64`) |
| Optimiser | AdamW lr 3e-4, batch 8, up to 100 epochs per stage | paper Sec. 5.2 (card "Compute") |
| Weight decay, clipping | 0.01; gradient-norm clip 1.0 | repo main.py lines 127–128, 236 |
| Stage 1 | Dice loss on sigmoid output; stop after 10 epochs without validation gain | paper Sec. 3.2, 5.2; repo util.py lines 45–50, main.py line 258 |
| Stage 2 | from best stage-1 model, new optimiser; Dice + 10 × connectivity loss, alpha = 1, beta = 0 (only false merges weighted); patience 30 | paper Sec. 3.2 Eqs. 1–3, Sec. 5.2–5.3; repo main.py lines 124, 258 |
| Final model | best stage-2 checkpoint by validation IoU (the first stage-2 validation is the stage-1 model, so it can be kept) | paper Sec. 5.2 "model selection by validation mean IoU"; repo main.py lines 238–256 |
| Prediction | 448 px patches, stride 112, each weighted by exp(−4(x² + y²)) on [−1, 1]², averaged; threshold 0.5 | paper Sec. 3.1 ("2D Gaussian", stride not stated); repo main.py lines 155, 162–163, 182 |

**Deviations from paper/repository, all deliberate:**
1. Reimplemented (licence), not run from the repository.
2. Components are 8-connected everywhere; the reference code labels with scipy's default
   4-connectivity while walking mistakes with 8 neighbours. 8-connectivity matches the
   post-processing. BCE is computed from logits (`binary_cross_entropy_with_logits`) instead of
   `BCELoss` on probabilities (same value, numerically safer).
3. The affine augmentation is applied to a 1.5× window around the patch, not to the whole page.
   Shear is drawn for x and y separately, as albumentations' `Affine` does for a tuple (UNVERIFIED
   reading of albumentations; the paper does not say which axis).
4. Validation: pooled hard foreground IoU over the validation pages after stitching at stride 224
   (repo: soft IoU averaged over patches, stride 112). Saves about 4× validation time.
5. Input scale: longer page side 2048 px (paper: DIVA-HisDB downsampled ×3; U-DIADS-TL at full
   size) — the same working scale as the U-Net.
6. fp32 as in the repository; patience in "iterations" (paper) read as epochs (repo counts epochs).

## Method 3 — U-Net, E-B7-04 recipe (`unet`)

`pixel_train.py --arch unet`, venv `$DATA_ROOT/_envs/e-b7-04-unet` (torch 2.14.1, torchvision
0.29.1, segmentation-models-pytorch 0.5.0 (MIT), numpy, Pillow — E-B7-04 README "Method 2").
Same recipe as `experiments/E-B7-04/unet_train.py`: `smp.Unet(resnet34)`, ImageNet encoder from
`$DATA_ROOT/_weights/smp-resnet34-imagenet/model.safetensors` (sha256 `6549ccd4…1103e`, pinned in
E-B7-04 `setup.sh`; licence "other", accepted by the owner for E-B7-04), random 768 px crops,
batch 8, AdamW 3e-4, weight decay 1e-4, 100 warm-up steps + cosine, 3,000 steps, bf16 autocast,
BCE + Dice (`smp.losses.DiceLoss(mode="binary")`), brightness/contrast jitter, no flips,
validation every 250 steps, whole-page prediction. Changes: **one output channel** (text-line
mask) instead of three region classes, working scale = longer side 2048 px instead of ×0.5,
selection by pooled line IoU. A separate baseline channel was considered and not used, so that
both pixel methods give the post-processing the same single mask.

## Pixel targets and post-processing (shared by methods 2 and 3)

**Target** (`pixel_train.py rasterize`): union of the GT `TextLine/Coords` polygons at the working
scale; pixels covered by two or more polygons and a 3 px outline (`EDGE_PX=1`) of every polygon
are background, so touching or overlapping lines stay separate components (the overlap problem
the paper names for DIVA-HisDB, Sec. 4.2). A line without `Coords` gets a band from 0.6 of the
median baseline spacing above its baseline to 0.15 below (counted as `fallback_lines_train`).

**Post-processing** (`postprocess.py`, written once, same options for both methods, unit-tested
on synthetic masks in `tests/test_pack.py`): threshold 0.5 → 8-connected components → drop
components below max(40 px, 0.05 × median area) → per component a PCA axis, bins of 20 px along
it; polygon = top/bottom pixel envelope ± 1 px; **baseline** = top + frac × (bottom − top) per bin
(2 %/98 % quantiles, running median over 3 bins, Douglas–Peucker 1 px), with **frac calibrated on
the k training pages** (`postprocess.py calibrate`: where each GT baseline lies between the top and
bottom of its GT polygon, median over lines; default 0.75 if none) → merge end-to-end fragments
whose closest baseline endpoints are ≤ 50 px apart and axes ≤ 15° apart, with ≤ 10 % overlap
along the axis and centroid offset ≤ line height (after the paper's DIVA post-processing,
Sec. 5.1: "within 50 pixels and 15 degrees") → drop lines shorter than 50 px (paper: "segments
shorter than 50 pixels") → baseline points right to left → scale to the full page. Kraken outputs
its own polygons and baselines and is not post-processed.

## Scoring and output

Scoring is entirely the shared `score.py` (cBAD baseline P/R/F, line IoU DR/RA/F, pixel IU,
merges/splits, overall, per difficulty bucket, unseen-by-kraken pages), identical for E-B3-06.
One run folder per job:
`$KB_ROOT/runs/<YYYYMMDD>-experimenter-<method>-<dataset>-k<k>-<seed>[-smoke]/` with
`config.yaml`, `command.txt`, `env.txt` (pip freeze, python, nvidia-smi header, commit, scorer
sha256), `log.txt` (first and last 100 KB if over 200 KB; full log in the work folder),
`metrics.json` (`score` = score.py output verbatim, plus training summaries, timing, peak GPU
memory), `notes.md`, `train_pages.txt`, `eval/score.json`, `gpu_mem.csv`; pixel runs add
`calib.json`, `postprocess_summary.json`; kraken runs `ketos_experiment.yml`,
`model_class_mapping.json`, `model_sha256.txt`; `examples/` only as allowed above.
Checkpoints, probability maps and predictions stay in `$DATA_ROOT/arabic-lines/_work/e-b3-07/`.
Summary folder `<YYYYMMDD>-experimenter-e-b3-07-summary[-smoke]/`: `table.md` (per dataset:
overall table method × k, mean ± population std over draws, E-B3-06 zero-shot rows as k = 0;
per-bucket and unseen tables for the first metric), `metrics.json`, `long.csv`, `jobs.txt`,
`jobs.tsv`, `estimate.txt`, plus config/command/env/log/notes.

## Time (UNVERIFIED) and what to cut

Measured on this DGX by earlier packs: kraken fine-tuning 0.328 s per page-step including
validation and inference 3.7 s per page (BADAM, `runs/20261129-experimenter-kraken-badam-finetune/metrics.json`,
peak 9.4 GB); kraken few-page runs of 1,000 steps 701–3,049 s (E-B7-04, peak ≤ 4.3 GB); E-B7-04
U-Net 3,000 steps 485–569 s (peak ≤ 7.8 GB). Measured here on a workstation CPU: critical masks for
a batch of 8 noisy 448 px patches 0.11 s on one core; labelling a 2048 × 1500 mask 0.13 s;
post-processing 0.43 s per page. Not measured at all: UNet++ step time (assumed 0.15 s, fp32).

Upper bound per job (no early stop in UNet++), 5 validation pages, 100 test pages:

| Method | Train | Test | Per job | 9 jobs (3 k × 3 draws) |
| --- | --- | --- | --- | --- |
| kraken-ft | 1,000 steps × 0.35 s + 50 epochs × 5 s + 50 × 5 val pages × 1 s ≈ 0.24 h | 100 × 3.7 s ≈ 0.10 h | 0.34 h | 3.1 h |
| unet | 3,000 × 0.16 s + 12 × 5 × 0.4 s ≈ 0.14 h | 100 × 1.5 s ≈ 0.04 h | 0.18 h | 1.6 h |
| unetpp-cc | 200 epochs × 32 × 0.15 s + 100 × 32 × 0.05 s + 202 × 5 × 0.4 s ≈ 0.43 h | 0.04 h | 0.47 h | 4.2 h |
| **per dataset** | | | | **8.9 h** |

Four core datasets (BADAM, Muharaf, AraMS-28k, VML-AHTE): **≈ 36 GPU-hours upper bound**,
≈ 27 expected if UNet++ stops after about half its epochs; 108 jobs, about 12 h wall time on
3 GPUs. Every extra dataset adds ≈ 9 h. Test pages scale the inference terms (kraken 3.7 s/page).
GPU memory: expected under 12 GB per job (UNVERIFIED for UNet++).

**What to cut** (largest saving first, none changes the comparison with zero-shot):
`SEEDS_K5="s0"` (−2 h per dataset; k = 5 draws overlap most), `DATASETS="..."` (−9 h each),
`UNETPP_EPOCHS2=50` (−1.0 h per dataset; deviation from the paper), `KRAKEN_STEPS=500`
(−1.1 h per dataset). `TEST_LIMIT` also cuts but breaks the comparison (rows marked `*`).
The B3 block budget is 40 GPU-hours in total (HANDOVER section 9) and E-B3-05, E-B7-04 and E-B3-06
already draw on it: the owner decides how much of it this pack may use.

## What success looks like

- One run folder per job with `"status": "complete"`, `jobs.tsv` all ok, `table.md` filled for
  every prepared dataset, k = 1/3/5 rows with n = 3 next to the E-B3-06 zero-shot rows.
- Smoke test: three `-smoke` folders and a smoke summary in minutes; its `timing` replaces the
  `SEC_*` defaults.
- Comparison with reported numbers (none exist for these datasets at k ≤ 5 in the cards) goes into
  `notes.md` later, from `read_paper` leads.

## Files

| File | Purpose |
| --- | --- |
| `setup.sh` | checks the shared layer, kraken venv + `eb305.py`, E-B7-04 venv + weights (sha256), compiles, runs the unit tests, checks every dataset's draws, writes `readiness.txt` |
| `run.sh` | job list, budget gate, GPU lanes with a shared queue, summary folder |
| `run_one.sh` | one job: page lists, train, predict, PAGE XML, score, run folder; resume |
| `pixel_train.py` | U-Net and UNet++ training and probability maps (E-B7-04 venv) |
| `cc_loss.py` | critical components, Dice and connectivity loss |
| `postprocess.py` | mask → polygons + baselines (identical for both pixel methods); `calibrate` |
| `pagexml.py` | PAGE reader/writer, kraken JSON → PAGE, training copies for ketos, overlays |
| `eb307.py` | datasets.json, page lists, job list, estimate, kraken experiment file, metrics.json, log truncation |
| `summarize.py` | the summary table |
| `tests/test_pack.py` | labelling vs BFS, post-processing on synthetic masks, critical components vs a reference, PAGE round trip |

Checked here: `bash -n` on the three scripts, `python3 -m py_compile` on every Python file, the
unit tests (18 tests, the torch one skipped: no torch on this workstation), and the helper
subcommands plus `summarize.py` on a synthetic dataset and synthetic run folders. Nothing ran on
a GPU; kraken, ketos, smp and score.py were not executed.

## Known risks

- **Shared layer not final**: schema and score.py behaviour are assumptions (table above).
- **Validation pages** are extra annotated data; strict k-shot numbers would need another
  selection rule.
- **Baselines from masks**: the baseline is placed at a calibrated fraction of the predicted line
  height; dense descenders/diacritics below the line bias it. Vertical lines: "down" is chosen
  as the left side; the reading direction of rotated marginalia is not known.
- **Touching lines**: the 3 px outline separates GT polygons in the target, but predicted masks
  that touch still merge into one component; that is exactly what the connectivity loss targets
  and what `merges` in score.py counts.
- **kraken copies**: equal PAGE files under different names; if ketos deduplicated by image the
  epoch would shrink to k steps (it reads each manifest line as one sample; UNVERIFIED).
- **Overfitting at k = 1**: 1,000 kraken steps or 3,000 U-Net steps on one page; selection on the
  validation pages limits the damage.

## UNVERIFIED (check on the DGX)

- The shared interface: `datasets.json` schema, `score.py` arguments, which pages it scores,
  output keys, missing-page handling, its interpreter (`SCORE_PY`).
- All GPU-hours and memory; the `SEC_*` constants (UNet++ step time not measured anywhere).
- kraken: that copies of one page are independent samples; the JSON `boundary` key name
  (`kraken.containers.BaselineLine`; E-B3-02 reads only `baseline`); `min_epochs`/`lag` keys (only
  with `KRAKEN_QUIT=early`).
- UNet++: repository settings (epoch size, weight decay, clipping, stride, Gaussian) may differ from
  what produced the paper's numbers; shear axes; "iterations" = epochs.
- Post-processing thresholds (50 px, 15°, 40 px area, 20 px bins) were set for DIVA-HisDB-like
  scales in the paper, not tuned on Arabic pages.
- That the repository's "fine-tuning is broken" note comes from `random.sample` on a set in the
  bundled loss (removed in Python 3.11); a guess, irrelevant once reimplemented.

## Decisions for the owner

1. **GPU budget.** ≈ 36 GPU-hours (upper bound) for four datasets, close to the whole B3 block
   budget; `run.sh` stops above 40. Approve, or cut (above).
2. **Reimplemented UNet++.** The authors' repository has no licence and its HEAD differs from the
   paper; this pack reimplements from the paper. Alternative: ask the authors for a licence.
3. **Validation pages** (5 per dataset) for checkpoint selection, beyond the k pages. Accept, or
   choose another rule (e.g. last checkpoint; would need a code change).
4. **Datasets.** The default runs every prepared dataset in `datasets.json`; more than four
   exceeds the budget.
5. **Examples** only for datasets with a stated licence without NC/research-only terms.

## Sources

- `experiments/README.md`, `HANDOVER.md` sections 6.6, 7, 8.6, 9, 10; `resources/experiments.csv` row E-B3-07
- `experiments/E-B3-05/README.md`, `eb305.py` (`expfile`, `ckpts`), `run.sh`; `experiments/E-B7-04/README.md`, `unet_train.py`, `setup.sh`
- `runs/20261129-experimenter-kraken-badam-finetune/{metrics.json,command.txt}`; `runs/20261129-experimenter-e-b7-04-*/metrics.json`
- `cards/methods/connectivity-aware-unetpp.md`, `cards/papers/arxiv-2508.19162.md`; https://arxiv.org/abs/2508.19162v1
- https://github.com/RafaelSterzinger/few-shot-tl-seg at `a23c73d468b8ae99100ae373f2cf098dfbe1fe4c` (GitHub API `repos/…`, `git/trees`, `contents/{README.md,requirements.txt,main.py,util.py,data/text_icdar.py,icdar_competition.ipynb,supervoxel_loss/loss.py}`), read 2026-12-02
- https://github.com/AllenNeuralDynamics/supervoxel-loss at `fbf309abc6042d2585d330b62e6cbfe8f1a9b640` — README, LICENSE (MIT), pyproject.toml, `src/supervoxel_loss/loss.py`, `critical_detection_2d.py`; https://arxiv.org/abs/2501.01022
- https://kraken.re/7.2/_sources/user_guide/training_segmentation.rst.txt — Fine-tuning, Experiment Files (keys = click parameter names), option list (`-q/--quit`, `-N`, `--min-epochs`, `--lag`, `-F`, `--augment`, `--resize`, `-i/--load`), read 2026-12-02
- https://kraken.re/7.2/user_guide/inference.html — `segment -bl` (via E-B3-05)
- https://github.com/mittagessen/kraken/tree/7.2 — `kraken/ketos/segmentation.py` lines 118–140, 285–334; `kraken/train/blla.py` lines 669–677; `kraken/configs/vgsl.py` lines 111, 134–135
- https://github.com/qubvel-org/segmentation_models.pytorch/tree/v0.5.0 — `segmentation_models_pytorch/decoders/unetplusplus/model.py`, `__init__.py`, `losses/dice.py`
- https://github.com/pytorch/vision/tree/v0.29.1 — `torchvision/transforms/functional.py` `affine` (line 1135)
