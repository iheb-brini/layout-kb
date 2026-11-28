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
