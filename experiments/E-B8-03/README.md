# E-B8-03: training under injected label noise

**Question:** how much does DocLayNet test mAP drop when a layout detector is trained on noisy boxes, and which
classes suffer most?

Row `E-B8-03` in `resources/experiments.csv`. The owner approved option **A, "9% subset"**, on 2026-12-17. This
README fixes the design before any training run (written 2026-12-17, before the first launch).

## Design (fixed before training)

| Item | Choice |
| --- | --- |
| Detector | DocLayout-YOLO (YOLOv10m-doclayout) from the DocSynth300K pretrain weights, as in E-B2-04 |
| Training data | fixed random 9% of DocLayNet train: `round(0.09 x 69,375)` = **6,244 pages**, `numpy.random.default_rng(0).choice` over the images sorted by id, without replacement. List: `subset_train_9pct_seed0.txt` |
| Validation | fixed random **1,000** of the 6,489 DocLayNet val pages, drawn the same way (seed 0). Used only for the trainer's checkpoint selection (`best.pt`). List: `subset_val_1000_seed0.txt` |
| Test | the full DocLayNet test split, 4,999 pages, scored with `../E-B2-02/eval_coco.py` (pycocotools COCO mAP@[.5:.95], AP50, AP75, per-class AP), the scorer of every DocLayNet row |
| Runs | 4: clean (p = 0), p = 0.10, p = 0.20, p = 0.40 |
| Noise | training labels only, never val or test (`noise.py`, below) |

### Recipe

The E-B2-04 DocLayout-YOLO 15-epoch recipe (`../E-B2-04/train_yolo.sh`,
`runs/20261213-experimenter-doclayout-yolo-short-doclaynet-train/`), unchanged except for the data:
`train.py --model m-doclayout --epoch 15 --image-size 1120 --batch-size 24 --optimizer SGD --lr0 0.02
--pretrain doclayout_yolo_docsynth300k_imgsz1600.pt --workers 4 --plot 1`, trainer defaults otherwise (seed 0,
deterministic, momentum 0.9, warmup 3 epochs, mosaic 1.0, close_mosaic 10, nbs 64, val every epoch, AMP).
DocLayout-YOLO commit `32a8ec27`, venv `$DATA_ROOT/_envs/e-b2-04-doclayout-yolo` (torch 2.4.1+cu121).

- **One GPU per run.** Batch 24 if it fits one A100-40GB, else the largest that fits (recorded in `config.yaml`).
  E-B2-04 used 3 GPUs x 8. The trainer accumulates gradients to nbs = 64 either way.
- **Budget.** E-B2-04 took 68.4 GPU-h for 15 epochs on 69,375 pages (4.56 GPU-h/epoch), so 9% should be about
  6 GPU-h per run. The first epoch of the first run is timed; if a run would exceed 6 GPU-h, the epochs are cut
  proportionally for **all four** runs (same schedule everywhere) and noted here. Below 8 epochs the experiment stops.
- **GPUs:** physical 1, 3, 4 (owner, 2026-12-17; three runs in parallel), the fourth on whichever frees first, or on
  GPU 2 once E-B6-02 has left it. The fork's
  `select_device` overwrites `CUDA_VISIBLE_DEVICES` with the device string, so training runs with
  `CUDA_VISIBLE_DEVICES` unset and `--device <physical index>`.
- **Test prediction:** `../E-B2-04/predict_yolo.py` (imgsz 1120, conf 0.001, max_det 300) on `best.pt`.

### Noise model (`noise.py`)

Each training box is corrupted independently with probability p; the corruption type is uniform over

- **jitter:** each edge moves by U(-0.25, 0.25) x box width (left/right edges) or box height (top/bottom edges),
  then the box is clipped to the page. The box keeps at least half its width and height;
- **drop:** the box is removed;
- **relabel:** the class becomes a uniformly random *other* DocLayNet class (10 choices).

`numpy.random.default_rng(0)`. For every box (annotations sorted by image id, then id) the same random numbers are
drawn whatever p is: one uniform u (corrupt if u < p), the type, four edge shifts and the new class. The noise levels
are therefore **nested**: a box corrupted at p = 0.10 is corrupted the same way at 0.20 and 0.40. The corrupted
COCO json is converted to YOLO txt labels with `../E-B2-04/coco_to_yolo.py`; realised counts per type and per
class go to each run folder (`noise_counts.json`). `test_noise.py` checks rate, type balance, edge bounds, clipping,
nesting and repeatability on a synthetic set.

Expected effect of each type, to read the results: *drop* turns real regions into background (missed-box
pressure, lower recall); *relabel* teaches class confusion, hardest on rare classes whose few clean boxes are
outnumbered by boxes relabelled *into* them; *jitter* mostly costs high-IoU precision (AP75, mAP) and little AP50.

## What happened at launch (2026-12-17, recorded before any result)

- **Data:** the 8 parts streamed in 21 min; stream md5 `d179c5feb68744a77ea9d9e9d172d06f` matches the catalogue.
  Kept 12,243 PNGs (6,244 train + 1,000 val + 4,999 test), 4.9 GB with labels. The subset train has 84,780 boxes,
  val-1000 15,367, test 66,531. sha256 of the original jsons: train `d33686f1...`, val `eacd2ba2...`, test `37ccce8c...`
  (full values in `$DATA_ROOT/_work/E-B8-03/doclaynet9/fetch_stats.json`, copied into each run's notes).
- **Batch 16, not 24.** Batch 24 and batch 20 ran out of memory on the first iteration of a single A100-40GB
  (`torch.OutOfMemoryError`, ~39 GB in use); batch 16 trains (40.1 GB reserved). The trainer accumulates to nbs = 64:
  accumulate = 4, effective batch 64 (E-B2-04: 24 x 3 = 72) and weight decay x 1.0 (E-B2-04: x 1.125). Same for all four runs.
- **Schedule kept at 15 epochs.** First epoch of the clean run, alone on GPU 1: 5 min 40 s training + ~1.5 min
  setup/val, about 8 min per epoch, so ~2.1 GPU-h per run, far below the 6 GPU-h cap. No cut.
- **AMP check.** Since 2026-12-17 the shared venv also holds `ultralytics` 8.4.212 (installed by
  `experiments/E-B2-03/setup_shared_env.sh`). With it, the fork's `check_amp()` unpickles `yolov8n.pt` and crashes
  (`TypeError: BaseModel.predict() got an unexpected keyword argument 'visualize'`). `run.sh` puts a stub
  `ultralytics` package first on `PYTHONPATH` that raises `ModuleNotFoundError`, which restores the E-B2-04 path
  exactly ("checks skipped", `amp=True`) without touching the shared venv.
- **GPUs.** Owner's change during setup: GPUs 1, 3, 4 (not 5). Clean on 1, p = 0.10 on 3, p = 0.20 on 4; p = 0.40
  on the first of them to free (or on 2 once E-B6-02 has left it).

## Data

From Drive (catalogue id `ds-doclaynet`, `datasets/doclaynet/E-B2-04-doclaynet-raw.tar.zst.part-00..07`,
31.6 GB, stream md5 `d179c5feb68744a77ea9d9e9d172d06f`). The parts are streamed in order through `zstd -d` into
`fetch_subset.py`, which reads the three COCO json files (first in the tar), draws the subsets and keeps only the
PNGs of subset-train, val-1000 and all of test (about 12,200 pages, 4-5 GB). Nothing else is written to disk.

## Run

```bash
export KB_ROOT=... DATA_ROOT=...
bash run.sh fetch                 # stream the parts, write the subset jsons, PNGs and page lists
bash run.sh prepare               # noise.py for p = 0, .1, .2, .4 -> YOLO labels; registers the dataset yamls
GPU=1 P=00 bash run.sh train      # one run: train, predict test, score; P in 00 10 20 40
bash run.sh summary               # table.md + plot in runs/<day>-experimenter-label-noise-summary/
```

`EPOCHS=` overrides the schedule (used for all four runs if the budget forces a cut), `BATCH=` the batch,
`RESUME=1` resumes an interrupted run from its `last.pt` (trainer `--resume`).

## Files

| File | Purpose |
| --- | --- |
| `fetch_subset.py` | tar-stream reader: subset jsons, PNGs, page lists |
| `subset_train_9pct_seed0.txt`, `subset_val_1000_seed0.txt` | the fixed page lists (PNG file names) |
| `noise.py` | label-noise model (COCO json in, COCO json out, counts) |
| `test_noise.py` | checks of the noise model (`python test_noise.py`) |
| `run.sh` | fetch, prepare, train + predict + score one run, summary |
| `summary.py` | table and plot over the four runs |
