# E-B7-04 — Few-page adaptation on medieval manuscripts (DIVA-HisDB)

**Budget:** download 1.30 GB dataset + 5 MB evaluator files + the U-Net venv's pip packages
(+ 87 MB encoder weights only if you set `ACCEPT_IMAGENET_WEIGHTS=1`). Under the 50 GB limit.
GPU: 1 GPU per run, runs in parallel on up to 3 GPUs (`GPUS="0 1 2"`), sized for 32 GB.
Expected **6–12 GPU-hours for the whole experiment, 33 runs, each under 0.5 GPU-hours**
(UNVERIFIED, see "Time and disk"). No single run is near the 6 GPU-hour limit, so no extra
go-ahead is needed for the budget.

**Before you run, read "Decisions for the owner" at the end.** Two points need you: the
licence conflict between the Zenodo record and the lab page, and the gated ImageNet weights.

## Question

How many annotated pages per manuscript do region and line models need on DIVA-HisDB
(3, 10, all)? Row `E-B7-04` in `resources/experiments.csv` (approved 2026-11-28 for the DGX,
tier T2, depends on the E-B3-02 kraken environment).

For each of the three manuscripts (CB55, CSG18, CSG863) and each training-set size
(3 pages × 3 subset seeds, 10 pages, all 20 training pages):

1. **kraken 7.2** `ketos segtrain`, fine-tuned from kraken's default model, learning main-text,
   comment and decoration regions plus main-text baselines;
2. **U-Net** (`segmentation_models_pytorch`, ResNet-34 encoder), a pixel segmenter for the same
   three classes;
3. plus **kraken's default model without training** (baselines only), the 0-page point.

Regions are scored with the official DIVA LayoutAnalysisEvaluator (pixel IU/F1 per class);
kraken baselines with the cBAD evaluator from E-B3-02.

## How to run

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
cd $KB_ROOT/experiments/E-B3-02 && bash setup.sh   # if not done yet: kraken venv, Java, cBAD jar
cd $KB_ROOT/experiments/E-B7-04
bash setup.sh                                      # add ACCEPT_IMAGENET_WEIGHTS=1 if you accept them
GPUS="0" SMOKE=1 bash run.sh                       # smoke test: CSG18, 3 pages, 3 methods, minutes
GPUS="0 1 2" OVERWRITE=1 bash run.sh               # full experiment, 33 runs on 3 GPUs
```

One run by hand: `CUDA_VISIBLE_DEVICES=1 bash run_one.sh kraken CB55 10 0`
(method `kraken|unet|kraken0`, manuscript, pages `3|10|all` (`0` for kraken0), subset seed).

Knobs for `run.sh`: `GPUS`, `SMOKE`, `METHODS` (default `kraken unet`), `ZERO_SHOT` (default 1),
`MANUSCRIPTS`, `SIZES` (default `3 10 all`), `SEEDS_3` (default `0 1 2`), `OVERWRITE`,
`KRAKEN_STEPS` (1000), `UNET_STEPS` (3000), `UNET_INIT` (`auto` = ImageNet if fetched, or
`random`), `CPU_JOBS` (8 parallel evaluator processes), `EVAL_SPLITS` (`test public_test`).
Setup knobs: `ACCEPT_IMAGENET_WEIGHTS=1`, `ALLOW_CPU=1`, `KEEP_TAR=0`.

The smoke test (`SMOKE=1`) trains kraken for 2 epochs and the U-Net for 60 steps on CSG18,
validates and tests on 2 pages each, scores them with both evaluators, and writes run folders
ending in `-smoke` plus a smoke summary. It checks the whole chain, not the numbers.

Output, one folder per run (HANDOVER 6.6):
`$KB_ROOT/runs/<YYYYMMDD>-experimenter-e-b7-04-<method>-<ms>-n<pages>-s<seed>/` with
`config.yaml`, `command.txt`, `env.txt`, `log.txt`, `metrics.json`, `notes.md`,
`train_pages.txt`, `eval/` (tool output per page), `examples/` (the tool's visualisation of one
test page, downscaled), `gpu_mem.csv`; kraken runs add `ketos_segtrain.yml`, U-Net runs
`train_log.csv`. Plus `<YYYYMMDD>-experimenter-e-b7-04-summary/` with `table.md`,
`metrics.json` (all runs grouped), `jobs.tsv`, `subsets.json`, `dataset_inventory.txt`.
Predictions, checkpoints and the kraken training XML stay in `$DATA_ROOT/diva-hisdb/work/`.

## Files

| File | Purpose |
| --- | --- |
| `setup.sh` | Checks the E-B3-02 kraken venv/Java/cBAD jar (installs nothing there), fetches and self-tests the DIVA evaluator, creates `$DATA_ROOT/_envs/e-b7-04-unet`, optionally fetches the encoder weights, downloads and checks DIVA-HisDB, indexes it, writes subsets and kraken training XML. Idempotent. |
| `run.sh` | Job list, parallel GPU lanes, summary folder. |
| `run_one.sh` | One run: train, predict, score, write the run folder. |
| `diva_data.py` | Indexer, subsets, kraken XML writer, rasteriser, evaluator driver and parser, baseline lists, summary (kraken venv). |
| `diva_metric.py` | Numpy port of the evaluator's metric, used as a cross-check and for U-Net validation. |
| `unet_train.py` | U-Net training and prediction (U-Net venv). |

## Data — DIVA-HisDB

| Fact | Value | Where read |
| --- | --- | --- |
| Record | "DIVA-HisDB: A precisely annotated large dataset of challenging medieval manuscripts", DOI 10.5281/zenodo.19127869, published 2026-03-20, one version (concept record 19127868) | https://zenodo.org/api/records/19127869 (`metadata.title`, `doi`, `publication_date`, `conceptrecid`) |
| Licence (Zenodo) | CC-BY-4.0 | same, `metadata.license.id = cc-by-4.0` |
| File | `DIVAHisDB.tar.gz`, 1,295,308,933 bytes, md5 `23a0e03fa885af887536b7632fe7592d` | same, `files[]` |
| Download URL | `https://zenodo.org/api/records/19127869/files/DIVAHisDB.tar.gz/content` | same, `files[].links.self` |
| Manuscripts | CSG18 (St. Gallen, Cod. Sang. 18, codicological unit 4), CSG863 (Cod. Sang. 863), CB55 (Cologny-Genève, Fondation Martin Bodmer, Cod. Bodmer 55); 150 annotated pages | Zenodo description; lab page (below) |
| Pages and split | "50 pages from each manuscript"; "30 pages/manuscript for training including 10 public-test pages 10 pages/manuscript for validation and 10 pages/manuscript for testing"; the test set was released after the competition as the "private test" | ICDAR2017 competition page, "Description of the Data Set" and News (July 18th); lab page "Download DIVA-HisDB private test" |
| Images | "JPG format, scanned at 600 dpi, RGB color"; the evaluator's sample page is 3328 × 4992 px | competition page; `test/ICDAR2017/e-codices_csg-0863_004_max.jpg` in the evaluator repository |
| Pixel GT classes | blue channel bits: 0x08 main text body, 0x04 decoration, 0x02 comment, 0x01 background (out of page); overlaps allowed except with background; 0x800000 (red bit 7) marks boundary pixels, combined with a class | competition page "Description of the Data Set"; evaluator README "Ground Truth Format" |
| Boundary pixels | background pixels inside a GT polygon; "we accept them to be classified either as belonging to the same class as the polygon, or as background" | competition page "Performance measures"; implemented in `LayoutAnalysisEvaluator.evaluateImages` |
| What the GT looks like | on the evaluator's sample GT page: 0x000001 65.0 %, comment 8.2 % (+7.5 % boundary), main text 5.7 % (+4.5 %), decoration 3.6 % (+4.3 %), small shares of 0x0A/0x0C/0x06/0x0E. So class labels sit on ink pixels, with the rest of each polygon marked as boundary | counted by this pack on `test/ICDAR2017/e-codices_csg-0863_004_max_gt.png` (2026-11-28) |
| Line GT | yes: per manuscript "PAGE XML files for textline segmentation and baseline detection (Task 2 & Task 3)", and for the private test "PAGE XML gt files for Task 2 & Task 3"; Task 2 = "detect the baselines inside a defined TextRegion", Task 3 = "textlines of the main text body". The DIVA line evaluator reads `Page/TextRegion/TextLine/Coords` and comments "there is always only 1 text region" | lab page "Download"; competition page "Result file format"; `ImageLinePageDataset.java` in DIVA-DIA/DIVA_Line_Segmentation_Evaluator |
| GT baselines | "extracted using the tight polygons from the layout ground truth and a binarization method" | competition page "Performance measures" |
| Lab site | https://diuf.unifr.ch/main/hisdoc/diva-hisdb.html did not resolve on 2026-11-28 (DNS); read from the Wayback copy 20250503213901 | — |

Sources used for the pages above: competition page
http://web.archive.org/web/20240420140356/https://diuf.unifr.ch/main/hisdoc/icdar2017-hisdoc-layout-comp.html,
lab page http://web.archive.org/web/20250503213901/https://diuf.unifr.ch/main/hisdoc/diva-hisdb.html.
The DIVA-HisDB paper (Simistira et al., ICFHR 2016, doi 10.1109/ICFHR.2016.0093) was not read
(its PDF is on the unreachable lab host); nothing here comes from it.

### Licence conflict

Zenodo says CC-BY-4.0. The lab page's "Terms of Use" say the dataset "is publicly accessible
and freely available for non-commercial research purposes", and quote e-codices: the images
may be used "for non-commercial purposes (particularly in the areas of education and
research)". This pack is research use, so both allow it, but they differ on commercial use and
redistribution. `setup.sh` downloads the data (the repository record is the source to store,
HANDOVER section 10). Never copy DIVA-HisDB pages into `probe/`. Decision for the owner below.

### Data layout (UNVERIFIED)

The Zenodo record does not list what is inside the tarball, and this pack did not download it.
The lab site shipped `img-<MS>.zip`, `pixel-level-gt-<MS>.zip`, `PAGE-gt-<MS>.zip`,
`PAGE-gt-<MS>-TASK-2.zip` (MS = CB55, CS18, CS863) with folders `training`, `validation`,
`public-test`, and `*-privateTest.zip` files for the test set (lab page links;
`src/get_divahisdb.py` in https://github.com/DIVA-DIA/DIVAHisDB_tools, which also renames
CS18/CS863 to CSG18/CSG863 and strips a `_gt` suffix from private-test GT names). The tarball
is 1.3 GB while the lab files add up to about 0.6 GB, so it may hold more than those files.
`diva_data.py index` therefore extracts any nested zips and reads manuscript and split from
file and folder names (`cb-0055`/`CB55`, `csg-0018`/`CS18`/`CSG18`, `csg-0863`/`CS863`/`CSG863`;
`training`, `validation`, `public-test`, `private`/`test`). It **stops** unless every manuscript
has 20 training and 10 validation pages with image and pixel GT of equal size, and warns if
public-test or test is not 10. If it stops, read `$DATA_ROOT/diva-hisdb/inventory.txt` (folders,
file counts, unclassified files) and adjust `split_of` / `manuscript_of` in `diva_data.py`.
`PAGE-input` XML (the inputs given to Task 2/3 participants) is never used as GT. The indexer
was tested on a synthetic tree in the lab-site layout, not on the real archive.

### Splits used

| Split in this pack | Pages per manuscript | Source folder |
| --- | --- | --- |
| `train` | 20 | `training` |
| `val` | 10 | `validation` (model selection only) |
| `test` | 10 | private test = the competition's test set. **Main number.** |
| `public_test` | 10 | `public-test`, scored as a second held-out set |

"All training pages" = the 20 `training` pages. The competition counted the 10 public-test pages
as training material ("30 pages/manuscript for training including 10 public-test pages"); this
pack keeps them held out instead (decision for the owner).

## Evaluation — regions: DIVA LayoutAnalysisEvaluator (official)

| Fact | Value | Where read |
| --- | --- | --- |
| Repository | https://github.com/DIVA-DIA/DIVA_Layout_Analysis_Evaluator (the competition's link `github.com/DIVA-DIA/LayoutAnalysisEvaluator` redirects there, HTTP 301), master = commit `87a11ede232f8fb490401a382b8764697b65ea8d` (2019-05-17) | competition page "Evaluation tool"; `git log` of a clone, 2026-11-28 |
| Licence | LGPL-3.0 | GitHub API `license.spdx_id` (org repo listing); `LICENSE.md` |
| Tool used | prebuilt `out/artifacts/LayoutAnalysisEvaluator.jar` at that commit, sha256 `a4d807e05ce8f9ee809d01cb089e1d2e50d978e263705b1e445d568634a9d39d`; the same file ships in `DIVAHisDB_tools/src/utils/` (same sha256) | clone, 2026-11-28 |
| Java | class files major version 52 → Java 8+; Java comes from E-B3-02 (`$DATA_ROOT/_envs/kraken/java_path.txt`) | `od` on the jar's classes |
| Command | `java -jar LayoutAnalysisEvaluator.jar -gt <gt.png> -p <prediction.png>`; options `-o/--overlap <original>` (README calls it `--original`), `-out/--outputPath`, `-j/--json`, `-dv/--disableVisualization` | README "Minimal usage"; `LayoutAnalysisEvaluatorTool.java` lines 33–55 |
| Pack call | `java -Xmx6g -Djava.awt.headless=true -Duser.language=en -Duser.country=US -jar <jar> -gt <gt> -p <pred> -dv`, one call per page, 8 in parallel; one extra call with `-o <image> -out <dir>` for the example picture | — |
| Output parsed | `Mean IU (Jaccard index) = %.5f` ("metric used to determine winner in competition"), then `EM=.. HS=.. IU=mean,fw[c0|c1|c2|c3] F1=.. P=.. R=..Freq:[..]` with two decimals, class order background, comment, decoration, main text (bit order) | `LayoutAnalysisEvaluatorTool.java` lines 102–106; `LayoutAnalysisEvaluator.prettyPrint` |
| Metric | per class: IU = TP/(TP+FN+FP), F1, P, R on multi-label pixel vectors; boundary rule as above; number of classes from the highest bit in the GT; means skip NaN classes (`weightedMean`) | `LayoutAnalysisEvaluator.java` `evaluateImages`, `computeJaccard`, `weightedMean` |
| Prediction format | PNG, classes in the blue bits, 0x01 where no class ("the backgound class cannot be merged with other classes") | competition page "Result file format, Task 1" |
| Aggregation over pages | **UNVERIFIED** for the competition. `DIVAHisDB_tools/src/evaluate_algorithm.py` averages the per-page "Mean IU" (`np.mean(scores)`); this pack reports that as the main number (`official_mean_iu_avg_over_pages`), plus the per-class two-decimal values averaged over pages | DIVAHisDB_tools, commit 6b4d3114 |

Self-tests in `setup.sh`: the tool on its own sample GT against itself must print Mean IU 1.00000;
on an all-background prediction the numpy port must match the tool to 1e-4. During runs every page
is scored by both; `port_mismatch_pages` in `metrics.json` must be empty. The port
(`diva_metric.py`) adds pooled per-class IU/F1/P/R with full precision.

Metric slugs (provisional: on 2026-11-28 `cards/metrics/` has no card for the DIVA pixel mean IU
or the cBAD baseline F): `metric/diva-layout-mean-iu`, `metric/cbad-baseline-f`.

## Evaluation — baselines: cBAD evaluator from E-B3-02

The competition scored Task 2 with https://github.com/Transkribus/TranskribusBaseLineMetricTool
(competition page "Evaluation tool"), which now redirects (HTTP 301) to
https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme, the tool E-B3-02 installed
(v0.1.3 jar, LGPL-3.0; facts in `experiments/E-B3-02/README.md`). The pack converts GT baselines
(`TextLine/Baseline`) and kraken's JSON baselines to the tool's txt format, runs
`java -jar <jar> truth.lst reco.lst -no_s`, and parses the output with E-B3-02's
`cbad_eval.py parse`. Two variants: `all` (every predicted baseline) and `region_filtered`
(predicted baselines whose midpoint lies in a GT `TextRegion` polygon, the pack's reading of
Task 2's "inside a defined TextRegion"). Because the line GT covers the main text only,
`region_filtered` is the fairer number. A GT-vs-GT sanity score (20 pages) must read 1.0.

## Method 1 — kraken 7.2 region and baseline training

Environment: `$DATA_ROOT/_envs/kraken` from E-B3-02 (kraken 7.2, Apache-2.0; facts in that
README). Nothing is installed into it.

| Fact | Value | Where read |
| --- | --- | --- |
| Command | `ketos --device cuda:0 --seed <s> --config ketos_segtrain.yml segtrain --load <blla.mlmodel> -t train.lst -e val.lst` | kraken.re/7.2 `user_guide/training_segmentation` ("Fine-tuning", "Experiment Files"); option definitions in `kraken/ketos/segmentation.py` and `kraken/ketos/__init__.py` at tag 7.2 |
| Start model | kraken's shipped default `kraken/blla.mlmodel` (E-B3-02 checks its md5); `--load` accepts it because `load_from_weights` tries every `kraken.loaders` entry point, CoreML included | `kraken/train/base.py` `load_from_weights`; `kraken/models/loaders.py` |
| Output layer | `resize: new` — "Replace the output layer to match exactly the training data classes" | training_segmentation "Fine-tuning" |
| Classes | `line_class_mapping: [['*', 3], ['default', 3]]`, `region_class_mapping: [['maintext', 4], ['comment', 5], ['decoration', 6]]`; the label space "starts from 3" | training_segmentation "Class Mappings" |
| Hyper-parameters | `quit: fixed`, `lrate: 2e-4`, `weight_decay: 1e-5`, `schedule: cosine`, `cos_min_lr: 2e-5`, `warmup: 200`, `augment: true`, `precision: 32-true` — the documented experiment-file example | training_segmentation "Experiment Files" |
| Epochs (deviation) | the example uses 50 epochs (also the `BLLASegmentationTrainingConfig` default). Pack: `epochs = max(50, ceil(KRAKEN_STEPS / pages))`, `KRAKEN_STEPS = 1000`, `cos_t_max = epochs`, so 3 pages → 334 epochs, 10 → 100, 20 → 50: about the same number of optimiser steps for every size | `kraken/configs/vgsl.py` (defaults) |
| Validation | `freq = max(1, epochs // 25)` (`-F`: "If frequency is >1 it must be an integer"); best checkpoint by `val_metric` (= kraken's `val_mean_iu`) is exported as `best_<score>.safetensors` | `segmentation.py` (`ModelCheckpoint(monitor='val_metric')`, `weight_path`); `kraken/train/blla.py` line 427 |
| Training data | PAGE XML (`format_type: page`); region `type` attribute read as the class name; lines are read inside regions | `kraken/lib/xml/page.py` `parse_page` |
| Inference | `kraken -I "<dir>/*.jpg" -o .json -n --device cuda:0 segment -bl -i best.safetensors` (no `-i` for the default model) | kraken.re/7.2 `user_guide/inference`; `kraken/kraken.py` lines 271, 470 |

Training XML (`diva_data.py kraken-xml`): the DIVA PAGE XML for the layout task was not
inspected (not downloaded), so regions are traced from the pixel GT. For each class bit the mask
includes boundary pixels, so its connected components are the rasterised GT polygons; each
component's outer contour (scikit-image `find_contours`, `approximate_polygon` tolerance 1 px,
full resolution, components under 400 px dropped) becomes a `TextRegion type="maintext|comment|decoration"`.
Holes are lost. Filled back in, these polygons score mean IU 0.971 on the evaluator's sample page
(numpy port; 0.948 when traced at 1/2 resolution, 0.898 at 1/4): **the ceiling of kraken's
region representation here.** Baselines come from the line GT; each line goes into the region
containing its midpoint, else the nearest one. Predicted region polygons are filled back into a
pixel-label PNG (Pillow `ImageDraw.polygon`) for the DIVA evaluator.

## Method 2 — pixel segmenter

**dhSegment-torch is not used.** https://github.com/dhlab-epfl/dhSegment-torch (GPL-3.0): last
commit 2023-06-12; its `environment.yml` pins `python=3.10.11`, `pytorch=1.11.0`,
`cudatoolkit=11.3`, `numpy=1.21.0`, and `setup.py` pins `albumentations==0.5.2`,
`jsonnet==0.17.0`, `pretrainedmodels==0.7.4`. That is a 2022 PyTorch through conda. The two open
issues (#15 Mac M1 GPU, #16 a GPU question) do not report a fix. This pack did not try to install
it with a current PyTorch; with those pins it is effectively unmaintained.

**Used instead: U-Net from segmentation_models_pytorch** (`unet_train.py`, recipe in its docstring):

| Item | Value | Where read |
| --- | --- | --- |
| Library | `segmentation-models-pytorch==0.5.0` (2025-04-17; 0.6.0 of 2026-10-26 not used), MIT; requires `torch>=1.8`, `timm>=0.9`, `safetensors>=0.3.1`, `huggingface-hub>=0.24` | https://pypi.org/pypi/segmentation-models-pytorch/0.5.0/json; `LICENSE` at tag v0.5.0 |
| Model | `smp.Unet(encoder_name="resnet34", encoder_weights=None, classes=3)`; the encoder is filled from a local file with `model.encoder.load_state_dict(safetensors.load_file(...))`, which is what smp does after its own download | `segmentation_models_pytorch/decoders/unet/model.py`, `encoders/__init__.py` lines 117–146 at v0.5.0 |
| Venv | `$DATA_ROOT/_envs/e-b7-04-unet`: `torch==2.14.1 torchvision==0.29.1 segmentation-models-pytorch==0.5.0 timm==1.0.30 safetensors==0.8.0 numpy==2.5.4 pillow==12.3.0`, full freeze in `requirements.lock` | PyPI JSON (torchvision 0.29.1 requires `torch>=2.14.0`; torch 2.14.1 wheels cp310–cp314) |
| Targets | 3 sigmoid outputs = comment, decoration, main-text bits incl. boundary pixels (= filled GT polygons, which the evaluator accepts); background = no bit | pack's choice, from the boundary rule |
| Training | page at 0.5 scale, random 768 px crops, batch 8, AdamW 3e-4, weight decay 1e-4, 100 warm-up steps + cosine, 3000 steps for every subset size, bf16 autocast, BCE + Dice (`smp.losses.DiceLoss(mode="multilabel")`), brightness/contrast jitter, no flips; best of 12 validations (port mean IU at 0.5 scale) | pack's recipe |
| Prediction | whole page at 0.5 scale, logits upsampled to full size, threshold 0, background where no class | pack's recipe |

### Weights (gated)

ImageNet weights for the encoder: smp 0.5.0 names `smp-hub/resnet34.imagenet` at revision
`7a57b34f723329ff020b3f8bc41771163c519d0c` (`encoders/resnet.py`); `model.safetensors`,
87,275,112 bytes, sha256 `6549ccd4…1103e` (Hugging Face API `?blobs=true`). Its model card says
`license: other` and points to the torchvision file `resnet34-333f7ec4.pth`. **No clear licence
→ not downloaded unless you set `ACCEPT_IMAGENET_WEIGHTS=1`** (rule 7.5). Without it the U-Net
starts from random init, which will hurt the 3-page setting; `config.yaml` records `unet.init`.
UNVERIFIED: the licence of the torchvision ResNet-34 ImageNet weights.

## Subsets

`diva_data.py subsets` (run by `setup.sh`) writes `$DATA_ROOT/diva-hisdb/subsets/<MS>_n<N>_s<seed>.txt`
from the sorted training keys with `random.Random("E-B7-04/<MS>/seed<s>")`: seed 0 is nested
(3 ⊂ 10 ⊂ all), seeds 1 and 2 draw 3 pages anew. Python's string seeding is stable across
versions, so the files are reproducible; `setup.sh` refuses to overwrite a subset file that differs.
Every run copies its list to `train_pages.txt`, and the summary keeps `subsets.json`. The page keys
are not known before the data is downloaded, so the lists are not in this folder.

## Time and disk

| Item | Estimate | Basis |
| --- | --- | --- |
| Download | 1.30 GB tarball (+ 5 MB evaluator, + 87 MB weights if accepted) | Zenodo; HF API |
| Extracted data | UNVERIFIED, about 1.5–3 GB | archive not listed |
| U-Net venv | UNVERIFIED, several GB (torch CUDA wheels) | — |
| Work (predictions, kraken XML, best weights) | UNVERIFIED, under 5 GB; `KEEP_CKPT=1` keeps kraken's checkpoints | — |
| Free space checked by setup.sh | 15 GB | sum with margin |
| kraken run (one subset) | UNVERIFIED: 0.25–0.5 GPU-hours (≈1000 steps at 1800 px input + about 25 validations of 10 pages + 20 test pages) | no published per-step time for kraken 7.2 on A100 |
| U-Net run | UNVERIFIED: 0.15–0.3 GPU-hours (3000 steps of 8 × 768² crops + 12 validations + 20 full-size predictions) | no measurement |
| kraken0 run | UNVERIFIED: under 0.05 GPU-hours (inference on 20 pages) | E-B3-02 estimate class |
| Scoring | CPU, about 1–2 min per run (20 pages, 8 Java processes, `-Xmx6g` each) | — |
| Whole experiment | 15 kraken + 15 U-Net + 3 kraken0 runs ≈ 6–12 GPU-hours; with `GPUS="0 1 2"` about 2–4 hours wall time | sum |
| GPU memory | UNVERIFIED; expected well under 32 GB for both (batch 1 page for kraken, 8 × 768² bf16 crops for the U-Net); recorded in `gpu_mem.csv` and `metrics.json` | — |
| Smoke test | minutes, well under 0.1 GPU-hours | — |

Each run writes `timing.train_gpu_hours`; after the smoke test and the first full run, correct
the estimates above in `notes.md`.

## What success looks like

- 33 run folders plus a summary; `jobs.tsv` all `ok`; every run's `port_mismatch_pages` empty,
  `pages_scored_by_tool` = 10 per split, line sanity F = 1.0.
- `table.md`: test mean IU per manuscript × method × size, with spread over the three 3-page
  subsets; baseline F for kraken from 0 (default model) to 20 pages.
- Reported numbers (ICDAR 2017 competition, later papers) are compared in `notes.md` afterwards,
  from `read_paper` leads, not entered here.

## Known risks

- **Archive layout unknown** (see "Data layout"). The indexer stops rather than guess.
- **Line GT scope:** main text only, inside one TextRegion; comment lines kraken finds are false
  positives in the `all` variant.
- **kraken region ceiling** of about 0.97 mean IU (one page) from the polygon tracing; holes and
  overlapping same-class polygons are merged.
- **kraken default model and DIVA-HisDB:** E-B3-02 lists the default model's training data
  (six datasets incl. cBAD 2019); whether DIVA-HisDB pages are among them is not known
  (UNVERIFIED), which matters for the 0-page baseline score.
- **Aggregation over pages** for comparison with the competition is UNVERIFIED (see evaluator table).
- **Determinism:** subset seeds are fixed; GPU training is not bitwise reproducible. Three seeds
  only for 3 pages.
- **torch wheel vs DGX driver:** UNVERIFIED; both `setup.sh` checks stop if no GPU is visible.
- **YAML experiment file:** values written as plain decimals (0.0002, not 2e-4), because PyYAML
  reads `2e-4` as a string; whether ketos converts the documented `2e-4` itself was not checked.
- **`ketos` key names** `resize`, `freq`, `format_type` in the experiment file are the click
  parameter names (docs: "The YAML keys correspond to the Python parameter names"); not run here.

## Everything marked UNVERIFIED

Archive layout and extracted size; aggregation used by the competition; torch/driver match; GPU
time and memory per run; the ImageNet weights' licence; whether the kraken default model saw
DIVA-HisDB; whether dhSegment-torch would install with current PyTorch (not tried). None of the
scripts were run: only `bash -n`, `python3 -m py_compile`, and a test of `diva_data.py` /
`diva_metric.py` on a synthetic tree and on the evaluator's sample GT page (the Java tools,
kraken and the U-Net were not executed).

## Decisions for the owner

1. **Licence:** Zenodo CC-BY-4.0 vs lab page "non-commercial research purposes". The pack
   downloads under the Zenodo licence; confirm, or stop before `setup.sh`.
2. **ImageNet encoder weights** (`license: other`): set `ACCEPT_IMAGENET_WEIGHTS=1` to use them;
   otherwise the U-Net trains from scratch (weaker at 3 pages, but licence-clean).
3. **"All" = 20 or 30 pages?** The competition's training material includes the 10 public-test
   pages. The pack uses 20 and keeps public-test held out; say if you want a 30-page point.
4. **GPUs:** experiments/README caps packs at 3 GPUs; the DGX has at least 4. `GPUS` takes any list.
5. **Comparability:** main number = average over the 10 private-test pages of the tool's Mean IU.

## Sources

- https://zenodo.org/api/records/19127869 — title, DOI, licence, file, size, md5, description
- http://web.archive.org/web/20240420140356/https://diuf.unifr.ch/main/hisdoc/icdar2017-hisdoc-layout-comp.html — split, classes, boundary rule, tasks, evaluation tools, result format
- http://web.archive.org/web/20250503213901/https://diuf.unifr.ch/main/hisdoc/diva-hisdb.html — downloads, line GT files, terms of use
- https://github.com/DIVA-DIA/DIVA_Layout_Analysis_Evaluator (commit 87a11ede) — README, `LayoutAnalysisEvaluatorTool.java`, `LayoutAnalysisEvaluator.java`, `LICENSE.md`, jar, `test/ICDAR2017/`
- https://github.com/DIVA-DIA/DIVA_Line_Segmentation_Evaluator (commit b6fc0819) — README, `ImageLinePageDataset.java`
- https://github.com/DIVA-DIA/DIVAHisDB_tools (commit 6b4d3114) — `src/get_divahisdb.py`, `src/evaluate_algorithm.py`, jar copy
- https://api.github.com/orgs/DIVA-DIA/repos — repository licences
- https://github.com/Transkribus/TranskribusBaseLineMetricTool → TranskribusBaseLineEvaluationScheme (redirect), and `experiments/E-B3-02/README.md`
- https://kraken.re/7.2/_sources/user_guide/training_segmentation.rst.txt — segtrain, experiment files, class mappings, fine-tuning
- https://github.com/mittagessen/kraken/tree/7.2 (commit 524733a5) — `kraken/ketos/segmentation.py`, `kraken/ketos/__init__.py`, `kraken/ketos/util.py`, `kraken/configs/vgsl.py`, `kraken/configs/base.py`, `kraken/train/blla.py`, `kraken/train/base.py`, `kraken/lib/xml/page.py`, `kraken/lib/xml/common.py`, `kraken/containers.py`
- https://github.com/dhlab-epfl/dhSegment-torch (commit e1b3d139) — `setup.py`, `environment.yml`, `LICENSE`; https://github.com/dhlab-epfl/dhSegment-torch/issues
- https://github.com/qubvel-org/segmentation_models.pytorch/tree/v0.5.0 — `LICENSE`, `encoders/resnet.py`, `encoders/__init__.py`, `decoders/unet/model.py`
- https://pypi.org/pypi/segmentation-models-pytorch/json, https://pypi.org/pypi/torch/2.14.1/json, https://pypi.org/pypi/torchvision/0.29.1/json — versions and requirements
- https://huggingface.co/api/models/smp-hub/resnet34.imagenet/revision/7a57b34f723329ff020b3f8bc41771163c519d0c?blobs=true and its README.md — weights file, sha256, licence field
