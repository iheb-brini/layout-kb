# Run packs

One folder per approved experiment from `resources/experiments.csv`. The owner runs each pack on the machine it was approved for. The results come back to this repository as ordinary run folders (HANDOVER section 6.6).

## Running a pack on the DGX

```bash
git clone <this repository> layout-kb    # or pull the branch that holds the pack
cd layout-kb
export KB_ROOT=$PWD
export DATA_ROOT=/path/with/space/for/datasets   # outside the repository
cd experiments/<id>
bash setup.sh        # creates the environment and downloads data; safe to re-run
bash run.sh          # runs the experiment; writes $KB_ROOT/runs/<run-id>/
```

Then copy or commit `runs/<run-id>/` back. Do not copy datasets, weights or predictions larger than a few MB; the run folder keeps only metrics, logs, configs and a few examples.

Pick the GPU with `CUDA_VISIBLE_DEVICES`. Each pack says how many GPUs and how much memory it needs. Packs are sized for 32 GB per GPU and at most 3 GPUs.

## What every pack contains

| File | Purpose |
| --- | --- |
| `README.md` | Question, data (source URL, licence, size, each with where it was read), method and weights (source, licence), GPU need, time estimate, what success looks like, known risks. Every fact has a source URL. |
| `setup.sh` | Creates a venv at `$DATA_ROOT/_envs/<env>` (no Docker), installs pinned packages, downloads data to `$DATA_ROOT/<dataset-slug>/raw/` and weights to `$DATA_ROOT/_weights/`, verifies checksums or file counts. Idempotent. Stops with a clear message on any failure. |
| `run.sh` | Runs the experiment, writes `$KB_ROOT/runs/<YYYYMMDD>-<agent>-<short-name>/` with `config.yaml`, `command.txt`, `env.txt` (pip freeze, python version, `nvidia-smi` header, code commit), `log.txt`, `metrics.json`, `notes.md`. |
| `*.py` (optional) | Small helpers, for example a metric script or a format converter. |

`set -euo pipefail` in every script. Paths come only from `KB_ROOT` and `DATA_ROOT`.

## Rules the packs follow

- **Licences first** (HANDOVER rule 7.5). The README records each dataset's and each set of weights' licence with the page it was read on. Anything without a clear licence is marked and its download is commented out until the owner confirms.
- **No guessed commands, URLs or flags.** Every command comes from the tool's own documentation or repository, cited in the README with the file or page. Anything that could not be confirmed is marked `UNVERIFIED` in the script with a comment saying what to check.
- **Reported numbers are not entered here.** A pack measures. Reported numbers come from papers through `read_paper` leads, and the comparison is made in `notes.md` afterwards.
- **Budgets.** Over 50 GB of download, or over 6 GPU-hours for one run, is stated at the top of the README and needs the owner's explicit go-ahead.

## Before you run: the four packs (2026-11-28)

Suggested order, cheapest first. Each step also warms up the environment for the next.

| Order | Pack | GPUs | Estimate | Download | Gate you must open first |
| --- | --- | --- | --- | --- | --- |
| 1 | [E-B3-02](E-B3-02/README.md) Kraken on cBAD 2017 | 1 | under 1 GPU-hour | 4.19 GB | none |
| 2 | [E-B2-02](E-B2-02/README.md) three released detectors on DocLayNet | 1 | about 1 GPU-hour in total | 4.2 GB (val + test) | none |
| 3 | [E-B6-01](E-B6-01/README.md) PaddleOCR-VL layout stage on OmniDocBench v1.5 | 1 | 1–3 GPU-hours | 3.6 GB | **OmniDocBench is research-only, non-commercial, with no licence file.** The download in `setup.sh` section 4 stays commented out until you uncomment it. |
| 4 | [E-B2-04](E-B2-04/README.md) fine-tune DocLayout-YOLO and RT-DETRv2 on DocLayNet | 2–3 | short pass about 11 GPU-hours (5.5 per method) | full DocLayNet, 30 GB (about 62 GB peak disk) | The RT-DETRv2 COCO checkpoint has no stated licence: set `ACCEPT_RTDETR_WEIGHTS=1` to allow it. Start with `SHORT=1`. |

All estimates are the pack agents' guesses: none of these packs has run yet. Run each one with `LIMIT=20` (where offered) first to measure speed and memory.

Points the pack agents could not settle, for you to decide:
- **E-B3-02:** Kraken 7.2's default model was trained partly on cBAD 2019, which may overlap the cBAD 2017 test pages, so the score may be optimistic. The pack uses cBAD v4 on Zenodo; the 2017 competition used v3 (record 1208366).
- **E-B2-02:** the Docling "heron" model's paper does not say whether DocLayNet test pages were kept out of training. A fourth method, `hantian/yolo-doclaynet` (AGPL weights), could be added.
- **E-B6-01:** the mapping from PaddleOCR-VL's 25 layout labels to OmniDocBench's 10 classes is the agent's own; it is listed in the README. The official config's `refernece` typo is kept for comparability.
- **E-B2-04:** the full DocLayout-YOLO schedule (500 epochs, about 175 GPU-hours) does not fit the 40 GPU-hour budget; the pack offers a short and a default pass instead. With 3 GPUs the DETR step uses 2.
- **All:** the torch/Paddle CUDA wheels must match the DGX driver; every `setup.sh` stops if the GPU is not visible.

## Historical-document packs (2026-11-28)

Five more packs, for historical pages. They reuse the environments, models and scorers of the first four: run the first four packs' `setup.sh` first (each new `setup.sh` checks and says which one is missing).

| Pack | What it measures | Data | GPU estimate (UNVERIFIED) | Gates you must open |
| --- | --- | --- | --- | --- |
| [E-B3-05](E-B3-05/README.md) | Kraken baselines, zero-shot and fine-tuned, across scripts | cBAD 2019, BADAM, Muharaf, DIVA-HisDB | 15–39 h in total; zero-shot under 1 h | `APPROVE_OVER_6H=1` for the cBAD 2019 and Muharaf fine-tunes, or `EPOCHS=20 VAL_LIMIT=150` |
| [E-B7-03](E-B7-03/README.md) | DocLayNet detectors and PaddleOCR-VL zero-shot on old pages, then DocLayout-YOLO with 10 / 50 / all pages | HORAE-LSv2, TextBite v1.0.2 | about 7 h (14 with margin) | `ACCEPT_HORAE_IMAGES=1` (images keep each library's terms) |
| [E-B7-04](E-B7-04/README.md) | Kraken region model and a U-Net with 3 / 10 / all pages per manuscript, DIVA evaluator | DIVA-HisDB | 6–12 h | `ACCEPT_IMAGENET_WEIGHTS=1` for a pre-trained U-Net encoder |
| [E-B5-03](E-B5-03/README.md) | Table Transformer detection (COCO mAP) and structure (GriTS), zero-shot and fine-tuned | GloSAT | about 2 h | none |
| [E-B4-03](E-B4-03/README.md) | Reading order from ground-truth regions: rules, LayoutReader port, PaddleOCR-VL | OCR-D-LAYOUT-GT-DTA, TextBite v1.0.2, cBAD 2019 (silver) | rules on CPU; 1.5–4.5 h for PaddleOCR-VL | `ACCEPT_ARAMS=1` (Arabic, CC BY-NC-SA), `ACCEPT_LAYOUTREADER_NC=1` (non-commercial port) |

Some packs spread jobs over 4 GPUs; set `GPUS="0 1 2"` (or `CUDA_VISIBLE_DEVICES`) to use fewer.

Known issues found while writing them:
- **Kraken's default model saw most cBAD 2019 test pages** (1,268 of 1,511) and 53 of 66 Muharaf set0 test pages during training. E-B3-05 flags those scores and also scores only the unseen pages.
- **Licence conflicts:** DIVA-HisDB is CC-BY-4.0 on Zenodo but "non-commercial research only" on the lab page; GloSAT is BSD-3-Clause with attribution on Zenodo but CC BY 4.0 on GitHub (both allow this use; cite the HIP-2021 paper).
- **Muharaf's reading order is generated by a geometric sort**, not annotated, so E-B4-03 does not use it.
- **HJDataset's reading order is generated by rules and it has no licence**, so it is not used.

## Hard Arabic-script text lines (2026-12-02)

Owner's focus: text-line detection on cluttered Arabic-script pages, zero-shot or with very few pages. Both packs share one data and scoring layer, [`shared/arabic_lines/`](shared/arabic_lines/README.md): `get_data.sh` downloads and prepares every dataset into the same PAGE XML format with fixed test pages, few-shot draws (1 / 3 / 5 pages × 3 seeds), and clutter tags per test page (line density, touching lines, curvature, orientation spread, marginal lines); `score.py` gives cBAD baseline F, line-IoU detection rate / recognition accuracy / F-measure, pixel IU and merge/split counts, overall, per clutter bucket, and on pages Kraken's default model never saw.

| Pack | What it measures | GPU estimate (UNVERIFIED) | Gates |
| --- | --- | --- | --- |
| [E-B3-06](E-B3-06/README.md) zero-shot | Kraken `blla`, Surya 0.17.1 line detector, PaddleOCR PP-OCRv5 detector (polygon and quad), Doc-UFCN historical-line model, plus a ground-truth "oracle" ceiling | 2–6.5 h in total | `ACCEPT_ARAMS=1` (approved), `ACCEPT_MAKHZAN=1` (OpenITI MAKHZAN, CC-BY-NC-SA, Persian/Ottoman: needs your decision) |
| [E-B3-07](E-B3-07/README.md) very few-shot | Kraken fine-tuned from `blla`, a UNet++ with the connectivity-aware loss (rebuilt from the paper: the authors' repository has no licence), and the E-B7-04 U-Net, on 1 / 3 / 5 pages | about 27 h for four datasets; stops above 40 h unless `APPROVE_OVER_BUDGET=1` | Choose the datasets with `DATASETS=`; all nine would be about 80 h |

Datasets: BADAM, Muharaf, VML-AHTE, VML-MOC, RASM2018/2019, Agapet, TranscriboQuest 2025 Arabic; gated AraMS-28k and OpenITI MAKHZAN. Dropped: KHATT (no page-level line geometry, request-only), and datasets whose page images have no stated rights.

Notes: Surya's weights licence has a share-alike clause on outputs, so Surya predictions are not committed to `runs/`. Polygon-only methods are scored on baselines derived from their polygons; the oracle shows that rule alone caps cBAD F at about 0.81 on the pages checked, so those cBAD numbers are flagged.
