# E-B3-05 — Text lines across scripts on historical pages

> **Muharaf licence (read first).** Muharaf is **CC-BY-NC-SA-4.0** (non-commercial). The owner approved
> **research use only** on 2026-11-28 (`resources/experiments.csv`, row E-B3-05). Its pages, overlays and
> predictions stay under `$DATA_ROOT`; nothing from it goes into `probe/` or into a run folder's `examples/`.
>
> **Budget.** Downloads: 13.7 GB in total (cBAD 2019 4.67, BADAM 4.65, Muharaf 3.04, DIVA-HisDB 1.30 GB, plus
> about 0.6 MB of split lists), under the 50 GB limit. GPU: one A100 (32 GB assumed) per run.
>
> | Run (one GPU each) | Train / val pages | UNVERIFIED: expected GPU-hours |
> | --- | --- | --- |
> | zero-shot, all four datasets together | none (1,791 test pages) | under 1 |
> | fine-tune cBAD 2019, 50 epochs | 755 / 755 | 6.3–15.7, **over 6** |
> | fine-tune BADAM, 50 epochs | 288 / 32 | 1.7–4.2 |
> | fine-tune Muharaf, 50 epochs | 1,100 / 50 | 6.3–15.6, **over 6** |
> | fine-tune DIVA-HisDB, 50 epochs | 60 / 30 (UNVERIFIED: counts) | 0.4–1.0 |
> | inference of the four fine-tuned models | — | under 1 |
>
> Total 15–39 GPU-hours, against the B3 block budget of 40 GPU-hours (HANDOVER section 9). The cBAD 2019 and
> Muharaf fine-tunes are likely above 6 GPU-hours each and need the owner's explicit go-ahead: `run.sh` stops
> before any GPU work unless `APPROVE_OVER_6H=1`, or `EPOCHS` / `VAL_LIMIT` bring the estimate under 6 hours.
>
> **How the estimate was made (UNVERIFIED: assumption, not measured).** No training throughput was found in the kraken 7.2 docs or on the model card. Assumed 0.4–1.0 s per
> training page per epoch (one page per step: segtrain has no batch-size option) and 0.2–0.5 s per validation
> page per epoch (ketos validates every epoch, `-F` default 1.0). `run.sh` uses the upper values for its gate.
> **Run the smoke test first**; it writes `timing.seconds_per_page_step_incl_val` to `metrics.json`, then set
> `SEC_PER_TRAIN_PAGE` (and `SEC_PER_VAL_PAGE`) from it.

## Question

How far does kraken's default baseline model go on cBAD 2019 (Latin script), BADAM and Muharaf (Arabic
script) and DIVA-HisDB (medieval Latin), and how much does fine-tuning per dataset add?
(`resources/experiments.csv`, E-B3-05, kind `compare`, tier T2, approved 2026-11-28 for the DGX,
depends on E-B3-02.)

Two settings per dataset, one run folder each:
1. **zeroshot** — kraken 7.2 `segment -bl` with the stock model on the test split.
2. **finetune** — `ketos segtrain --load <stock model>` on the training split, then the same scoring.

Scoring for both: the Transkribus BaseLineEvaluationScheme (cBAD metric), baseline P, R, F, exactly as
in E-B3-02.

## Reuse of E-B3-02 (not duplicated)

| What | Where E-B3-02 put it | How this pack uses it |
| --- | --- | --- |
| kraken 7.2 venv (torch, ketos) | `$DATA_ROOT/_envs/kraken` | sourced by both scripts |
| Java path | `$DATA_ROOT/_envs/kraken/java_path.txt` | evaluator runs |
| Evaluator jar v0.1.3 | `$DATA_ROOT/_envs/kraken/tools/TranskribusBaseLineEvaluationScheme_v0.1.3/` | sha256 re-checked by setup.sh |
| `cbad_eval.py` | `experiments/E-B3-02/cbad_eval.py` | `eb305.py` imports its PAGE/JSON readers and txt writer by path; `run.sh` calls its `parse` and `overlay` subcommands |

`setup.sh` checks all of these and, if one is missing, stops and tells you to run
`experiments/E-B3-02/setup.sh` first. Nothing is installed into the venv by this pack.

## How to run

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
(cd $KB_ROOT/experiments/E-B3-02 && bash setup.sh)      # once, if not done yet
cd $KB_ROOT/experiments/E-B3-05
bash setup.sh                                          # idempotent; DATASETS="badam diva" for a subset

# 1. smoke test: 10 pages per split, 1 epoch, all four datasets, both settings, one GPU
CUDA_VISIBLE_DEVICES=0 LIMIT=10 EPOCHS=1 bash run.sh

# 2. zero-shot on everything (cheap)
CUDA_VISIBLE_DEVICES=0 SETTINGS=zeroshot bash run.sh

# 3. fine-tuning, one dataset per GPU in parallel (cBAD 2019 and Muharaf need APPROVE_OVER_6H=1)
CUDA_VISIBLE_DEVICES=0 DATASETS=cbad2019 SETTINGS=finetune APPROVE_OVER_6H=1 bash run.sh > ft-cbad.out 2>&1 &
CUDA_VISIBLE_DEVICES=1 DATASETS=badam    SETTINGS=finetune bash run.sh > ft-badam.out 2>&1 &
CUDA_VISIBLE_DEVICES=2 DATASETS=muharaf  SETTINGS=finetune APPROVE_OVER_6H=1 bash run.sh > ft-muharaf.out 2>&1 &
CUDA_VISIBLE_DEVICES=3 DATASETS=diva     SETTINGS=finetune bash run.sh > ft-diva.out 2>&1 &
wait
```

Run at most one `run.sh` per dataset at a time (they share that dataset's work folder). Four parallel
fine-tunes use four GPUs; `experiments/README.md` sizes packs for at most 3, so with 3 GPUs start DIVA-HisDB
after BADAM.

Knobs (all environment variables, defaults in brackets): `DATASETS` [all four], `SETTINGS`
[`zeroshot finetune`], `DEVICE` [`cuda:0`], `LIMIT` [0 = all; pages per split], `EPOCHS` [50],
`VAL_LIMIT` [0 = whole validation split; else a seeded sample], `WORKERS` [8], `SEED` [42], `CHUNK` [50],
`APPROVE_OVER_6H` [0], `SEC_PER_TRAIN_PAGE` [1.0], `SEC_PER_VAL_PAGE` [0.5], `REUSE_MODEL` [1],
`OVERWRITE` [0]; setup: `DATASETS`, `KEEP_ARCHIVES` [1], `ALLOW_CPU` [0].

Output per dataset and setting: `$KB_ROOT/runs/<YYYYMMDD>-experimenter-kraken-<dataset>-<setting>[-lim…]/`
with `config.yaml`, `command.txt`, `env.txt`, `log.txt`, `metrics.json`, `notes.md`, `eval/` (evaluator
output, per-page P/R/F), `splits/` (page keys used), `prepare_summary.json`, `gpu_mem.csv`, `examples/`
(three overlays, GT blue, prediction red; not for Muharaf); fine-tune runs add `ketos_experiment.yml`,
`model_class_mapping.json`, `checkpoints.json`, `model_sha256.txt`. Smoke runs get a `-lim…` suffix.
Predictions, checkpoints and weights stay in `$DATA_ROOT/<slug>/work/e-b3-05/`.

## Data

Sizes, checksums, licences and file names below were read from the Zenodo API on 2026-11-28. Archive layouts
were read without downloading the data: zip central directory and tar headers by HTTP range requests, and the
first ~40 MB of the DIVA-HisDB tar.gz.

### cBAD 2019 (`cbad2019`)

| Fact | Value | Where read |
| --- | --- | --- |
| Record | "ICDAR 2019 Competition on Baseline Detection (cBAD)", DOI 10.5281/zenodo.3568023 | https://zenodo.org/api/records/3568023 |
| Licence | CC-BY-4.0 | same, `metadata.license.id = cc-by-4.0` |
| File | `READ-ICDAR2019-cBAD-dataset.zip`, 4,667,928,667 bytes, md5 `17f28f57b1239af40a8ef7cd80101059`; 4,749,623,582 bytes unpacked | same, `files[]`; zip central directory |
| Content | 3021 pages from seven European archives, baselines manually annotated | record description |
| Layout | `train/`, `eval/`, `test/`, each `<stem>.jpg` + `page/<stem>.xml`; 755 / 755 / 1511 pages | zip central directory |
| Split | **official**: train 755, eval (used as validation) 755, test 1511 | folder names in the release |
| Test GT | public: `test/page/cPAS-0003.xml` has 33 `TextLine` with 33 `Baseline` | entry read by range request |
| Format | PAGE 2013-07-15, `https://` namespace (as cBAD 2017 v4), lines have `Coords` + `Baseline`, region type in `custom` | same file |

### BADAM (`badam`)

| Fact | Value | Where read |
| --- | --- | --- |
| Record | "Baseline Detection in Arabic-script Manuscripts Dataset (BADAM)", version 1.0, DOI 10.5281/zenodo.3274428 | https://zenodo.org/api/records/3274428 |
| Licence | CC-BY-SA-4.0 (record; `badam/LICENSE` in the tar is the CC BY-SA 4.0 text). The paper says "CC-BY-SA 2.0"; the record and the file inside the release are used | record `metadata.license`; tar entry `badam/LICENSE`; arXiv 1907.04041 section 2.2 |
| File | `badam.tar`, 4,645,529,600 bytes, md5 `02b9f8fbc1077e0c2d23bb1304c4931f` | record `files[]` |
| Content | 400 pages, 42 manuscripts from QDL, Walters, Beinecke, UPenn | arXiv 1907.04041 section 2.2 |
| Layout | `badam/{train,val}/<collection>/[<manuscript>/]<id>.plain.{xml,png,path}` (UPenn pages have no manuscript folder); `.path` is kraken's legacy JSON baseline format, not used | tar headers; `-f` help text in `kraken/ketos/segmentation.py` ("JSON `.path` files containing the baseline information") |
| Split | **predefined**: the paper's "predefined random split into a 320 page training set and a 80 page test set". In the tar the 80 pages are in `badam/val/` (no `test/` folder): `val/` is used as **test**. No validation split is provided, so validation = a seeded 10% of train (`SEED=42`): 288 train / 32 val, written to `splits/{train,val}.txt` | arXiv 1907.04041 section 2.2; all tar headers (train 320 / val 80 pages, each `.xml` + `.png` + `.path`) |
| Format | PAGE 2013-07-15 (`https://` namespace), written by kraken; `TextLine` has only `Baseline` (no `Coords`); one full-page `TextRegion id='primary'`; baselines run in writing direction (right to left) | `badam/train/beinecke/arabic_mss_suppl_210/1241146.plain.xml`, read by range request |
| Defects handled | the `Metadata` block is not well-formed XML (`</LastChange>…</Created>`) and `imageFilename` names the `.path` file, not the image. `eb305.py prepare` writes a copy with a minimal valid `Metadata` and the absolute PNG path | same file |

### Muharaf, PAGE XML version (`muharaf`)

| Fact | Value | Where read |
| --- | --- | --- |
| Record | "Muharaf Dataset with Standard PageXML Use", DOI 10.5281/zenodo.21453896, published 2026-07-20, creator Kiessling, `isVariantFormOf` 10.5281/zenodo.11492215 | https://zenodo.org/api/records/21453896 |
| Licence | **CC-BY-NC-SA-4.0**; research use approved by the owner 2026-11-28 | same, `metadata.license.id`; experiments.csv |
| File | `public_data_files_corrected.tar.bz2`, 3,038,458,355 bytes, md5 `d8f9cbf3a4307da3c46d5f263826e49f` | same, `files[]` |
| What changed | the original's proprietary centre-line element replaced by standard `Baseline` "in the left-hand side is up format" | record description |
| Layout | flat `muharaf/<stem>.xml` + image (`.JPG` / `.jpg` seen) | first ~3.6 MB of the archive, decompressed in memory |
| Format | PAGE 2019-07-15, `TextLine` with `Coords`, `Baseline`, `TextEquiv`; typed regions (`paragraph`, `page-number`, `signature-mark`, `GraphicRegion`) | `muharaf/BEK2A_05_03v.xml` |
| Split | **authors' split, set0**: 1100 train / 50 valid / 66 test pages, from `trials/public_1100_untrained/set0/pretrain_{train,valid,test}_1150.json` in `public_1100_untrained.zip` (96,461 bytes, md5 `6b54aeada83897392038f31cd15a45ce`) of Muharaf-public. The record calls these "3 different random splits ... to reproduce the experiments reported in the paper"; set0 is the first. Page stem = image file name in the second element of each JSON pair | https://zenodo.org/api/records/11492215 (description, `files[]`; licence there `cc-by-nc-sa-2.0`); JSON entries read by range request |
| Stems match | the 1216 set0 stems equal the 1216 Muharaf stems in the default model's lists | compared 2026-11-28 |

### DIVA-HisDB (`diva`)

| Fact | Value | Where read |
| --- | --- | --- |
| Record | "DIVA-HisDB: A precisely annotated large dataset of challenging medieval manuscripts", DOI 10.5281/zenodo.19127869, published 2026-03-20 | https://zenodo.org/api/records/19127869 |
| Licence | CC-BY-4.0 | same, `metadata.license.id` |
| File | `DIVAHisDB.tar.gz`, 1,295,308,933 bytes, md5 `23a0e03fa885af887536b7632fe7592d` | same, `files[]` |
| Content | 150 pages of CSG18, CSG863, CB55; made for the ICDAR 2017 competition on layout analysis of medieval manuscripts | record description |
| Layout | a mirror of the old HisDoc website (`hisdoc/...`); data are nested zips under `hisdoc/sites/diuf.unifr.ch.main.hisdoc/files/uploads/diva-hisdb/hisdoc/`, e.g. `private-test/PAGE-gt-CB55-privateTest.zip`, `private-test/all-privateTest.zip` (holds `pixel-level-gt-*`, `img-*`, `PAGE-input-*` zips) | tar headers in the first ~40 MB |
| **Baseline GT** | **yes.** Private-test PAGE GT has one `Baseline` per `TextLine` (CB55 0019r: 29/29, CSG18 048: 26/26, CSG863 004: 25/25). Each baseline is a two-point line (e.g. `1319,4783 3172,4792`); line `Coords` are detailed contour polygons. No derivation from polygons is needed | `PAGE-gt-{CB55,CSG18,CSG863}-privateTest.zip`, first file each |
| Format | PAGE 2013-07-15 (`http://` namespace), one `TextRegion id="region_textline"` (main text block) per page | same |
| Split | test = **private test** (10 pages counted in the CB55 zip; setup.sh requires 10 for each manuscript), the ICDAR 2017 competition's test set (UNVERIFIED: that the competition scored on it; check the competition paper, DOI 10.1109/ICDAR.2017.223). train = training, val = validation. UNVERIFIED: 20 training and 10 validation pages per manuscript, and the zip names for those splits (`PAGE-gt-<MS>-<split>.zip`, `img-<MS>-<split>.zip` assumed from the private-test names). `eb305.py unpack-diva` finds the zips by that pattern, maps the split token (`private` → test, `public` → public test, `valid` → val, `train` → train), writes `page_counts.json` and stops if the private test is incomplete. The public test is not used | |

The old site (`diuf.unifr.ch/main/hisdoc/…`) did not resolve on 2026-11-28; the Zenodo record is the source.
The group page https://www.unifr.ch/inf/diva/en/research/software-data/diva-hisdb.html describes the dataset
and links to the dead site.

### Conversion to the evaluator's input

`eb305.py prepare` (per dataset, into `$DATA_ROOT/<slug>/work/e-b3-05/prep-<tag>/`):
1. Writes a copy of every used GT PAGE file with `imageFilename` set to the absolute image path (kraken
   resolves it relative to the XML file, `kraken/lib/xml/page.py` line 87; cBAD's images are one folder
   above `page/`, DIVA's are in a separate zip). BADAM copies also get the Metadata repair above.
   These copies are the ketos manifests' entries (`train.lst`, `val.lst`, one XML path per line, the format of
   the default model's own `train.lst`).
2. For the test split: image symlinks, GT baselines as evaluator txt (one baseline per line,
   `x1,y1;x2,y2;...`, the format from `Metric_BL_run.java` `help()`, written by E-B3-02's `write_txt`),
   a namespace-normalised XML copy for the `-r` variant, and `manifest.tsv`.
3. Writes `splits/{train,val,test}.txt` (page keys) and contamination subsets (below).

`eb305.py convert` turns kraken's native JSON (`lines[].baseline`, E-B3-02's reader) into the same txt.
Baseline direction is left as is: the metric counts polyline points within a tolerance using absolute
distances (`Metric_BL_eval.java` `cntRelHits`, `Util.java` `calcTols` lines 489–556 at commit 7a2c86a), so a
right-to-left baseline scores like its reverse (reading of the code, not tested).

## Contamination of the zero-shot model

The default model card (https://zenodo.org/records/22879549, "Training Data") lists cBAD 2019 (2,582 train
pages) and Muharaf (record 11492215, 1,011 train pages) among its training data, and deposits
`train.lst` / `val.lst` / `test.lst` (md5 `4a1459d4…`, `bc1ef5af…`, `165ebaa4…`). Comparing them with the
splits above (2026-11-28):

| Dataset test split | pages | in model's train.lst | in val.lst | in test.lst |
| --- | --- | --- | --- | --- |
| cBAD 2019 test | 1511 | **1268** | 124 | 119 |
| Muharaf set0 test | 66 | **53** | 7 | 6 |
| BADAM, DIVA-HisDB | — | not in the lists (no `badam`, `codices`, `csg`, `cb55` path) | | |

So the zero-shot `test` score on cBAD 2019 and Muharaf is **contaminated** and reported only with that flag
(`notes.md` says so). `run.sh` also scores two subsets of each test split: `test_blla_heldout_test` (pages in
the model's test.lst) and `test_blla_not_trained` (pages not in its train.lst; val pages were seen for model
selection only). For Muharaf it adds `blla_test_all`: all 104 Muharaf pages of the model's own test split,
the cleanest zero-shot number for that dataset (zero-shot only, as 93 of them are in set0 train).

## Method and weights

| Fact | Value | Where read |
| --- | --- | --- |
| kraken | 7.2, Apache-2.0, installed by E-B3-02 | E-B3-02 README; https://pypi.org/pypi/kraken/json |
| Default model | `kraken/blla.mlmodel` shipped in the wheel, md5 `f3d933d00dba8b47bbc2f11804cd32f0`, Apache-2.0, "Region and line types in the training dataset have been merged into single classes" | https://zenodo.org/records/22879549 |
| Zero-shot command | `kraken -I "<glob>" -o .json -n --device cuda:0 segment -bl` (as E-B3-02) | https://kraken.re/7.2/user_guide/inference.html; `kraken/kraken.py` |
| Fine-tuned inference | the same with `segment -bl -i <best_….safetensors>` (`-i, --model`: "Baseline/region detection model(s) to use") | `kraken/kraken.py` line 470 at tag 7.2 |
| Fine-tune command | `ketos -v --config ketos_experiment.yml -d cuda:0 --workers 8 -s 42 segtrain -i blla.mlmodel -f xml -o <dir> -t train.lst -e val.lst` | docs "Fine-tuning" (`ketos segtrain --load existing_model.safetensors -t … -e …`), "Experiment Files" (`ketos --config experiment.yml segtrain`), option list; global options in `kraken/ketos/__init__.py` (`-d/--device`, `--workers`, `-s/--seed`, `--config`, `-v`) |
| Hyperparameters | `quit: fixed`, `epochs: 50`, `lrate: 2e-4`, `weight_decay: 1e-5`, `schedule: cosine`, `cos_t_max: 50` (set to `EPOCHS`), `cos_min_lr: 2e-5`, `warmup: 200`, `augment: true`, `topline: false`, `weights_format: safetensors`, `precision: 32-true`. These are the segtrain experiment-file example in the docs; epochs/lrate/weight decay/cos values are also segtrain's code defaults | https://kraken.re/7.2/_sources/user_guide/training_segmentation.rst.txt ("Experiment Files"); `kraken/configs/vgsl.py` lines 134–139 |
| Unchanged defaults | optimizer AdamW, gradient clip 1.0, batch 1 page, validation every epoch (`-F 1.0`), `--resize fail`, top-10 checkpoints by `val_metric`, best converted to `best_<score>.safetensors` | `kraken/configs/base.py` lines 360–369; `kraken/ketos/segmentation.py` lines 293, 369 |
| Class mapping | every line type and every region type in the data is merged into the stock model's own class(es): `'*'` → its first class, plus its own names explicitly, read from the model with `kraken.models.load_models` (`eb305.py expfile`, saved to `model_class_mapping.json`). With `resize: fail`, ketos aborts if names differ (`_fit_class_mapping`, `kraken/train/blla.py` line 84) | docs "Class Mappings" (`'*'` semantics, "make sure to also define a specific entry"); `kraken/ketos/util.py` `_create_class_map` |
| Baseline position | `topline: false` (baseline) for all four: cBAD and DIVA mark baselines, BADAM's paper describes baseline annotation, Muharaf's record says "baseline elements" | docs "Baseline Position" |
| Manifests | one PAGE path per line, `-f xml` ("all data is extracted from xml files containing both baselines and a link to source images") | segtrain option help; model card ("Each line is the path of a PAGE or ALTO file") |

The model card's own training run (AdamW 2e-4, weight decay 1e-5, clip 1.0, cosine to 2e-5, **2,000** warmup
steps, 20 epochs from scratch on 11,271 pages) is not used: the docs' fine-tuning example is the documented
recipe. `--load` "only restores the model weights and starts a fresh training run" and "The learning rate
schedule is reset" (docs "Fine-tuning", "Resuming Training").

## Evaluation

Same tool, version, options and parsing as E-B3-02 (its README, section "Evaluation"): txt input, dynamic
tolerance, `-no_s`, P and R averaged over pages, F from the averaged P and R. Rows in `metrics.json`:
`test` (full test split), `test_blla_heldout_test`, `test_blla_not_trained` (cBAD 2019, Muharaf),
`blla_test_all` (Muharaf zero-shot), `test_region_UNVERIFIED` (DIVA-HisDB: truth from PAGE XML with `-r`,
"only evaluate hypo polygons if they are (partly) contained in region polygon"; kraken also finds lines in
glosses and margins, which the GT does not annotate), and `sanity_*` (GT against itself, must be 1.0).
Metric slugs as in E-B3-02 (`metric/cbad-baseline-{p,r,f}`, provisional).

## Time and disk

| Item | Estimate | Basis |
| --- | --- | --- |
| Downloads | 13.7 GB | Zenodo `files[].size` |
| Unpacked | cBAD 2019 4.75 GB; BADAM ~4.6 GB (tar); Muharaf UNVERIFIED: ~3 GB (bzip2 of JPEGs); DIVA-HisDB UNVERIFIED: ~2.6 GB (tar plus nested zips unpacked again) | zip directory; tar size |
| Free space wanted | up to 38 GB with all archives kept (`KEEP_ARCHIVES=0` frees 13.7 GB after checks) | sum with margin |
| Zero-shot GPU time | UNVERIFIED: under 1 GPU-hour for 1,791 pages (E-B3-02 estimated the same for 1,549 cBAD 2017 pages) | E-B3-02 README |
| Fine-tune GPU time | see the table at the top | assumption, not measured |
| GPU memory | UNVERIFIED: blla is a small VGSL network fed one page scaled to 1,800 px height (`spec` `[1,1800,0,3 …]`, `kraken/configs/vgsl.py` line 128), expected far below 32 GB; recorded as `peak_gpu_memory_used_mib` | — |

## What success looks like

- Eight run folders (4 datasets × 2 settings), each with `pages_loaded == pages_total` and sanity rows at 1.0.
- For cBAD 2019 and Muharaf, the clean subsets are reported next to the contaminated full-test number.
- Comparison with reported numbers is added later in `notes.md` from `read_paper` leads.

## UNVERIFIED (check on the DGX)

- UNVERIFIED: GPU-hours and memory (everything in "Time and disk"); the smoke test measures them.
- UNVERIFIED: that `ketos segtrain -i` accepts the shipped CoreML `blla.mlmodel` (the loader tries every format,
  `kraken/models/loaders.py` `load_models`; not run here) and that `load_models(...)[0].user_metadata`
  holds `class_mapping` (`eb305.py expfile` stops with the keys it found if not).
- UNVERIFIED: DIVA-HisDB train/validation page counts and zip names; that the ICDAR 2017 competition's test was the
  private test; that its line GT excludes glosses on all pages (only one page per manuscript was read).
- UNVERIFIED: Muharaf, number of PAGE files in the corrected archive (setup.sh requires at least 1216); unpacked size.
- UNVERIFIED: BADAM, that every XML has the same Metadata defect (the repair is a regex over the whole block, so other
  forms are also replaced); prepare stops if any copy still fails to parse.
- UNVERIFIED: the `-r` region variant (inherits E-B3-02's status).
- UNVERIFIED: direction independence of the metric (code reading only).
- UNVERIFIED: that the torch wheel in E-B3-02's venv suits the DGX driver (E-B3-02 checks CUDA).

## Decisions for the owner

1. **Go-ahead for runs above 6 GPU-hours** (cBAD 2019 and Muharaf fine-tunes at 50 epochs), or a cheaper
   setting such as `EPOCHS=20 VAL_LIMIT=150` for cBAD 2019 (≈ 4.6 GPU-hours at the upper speed). The whole
   experiment may use most of B3's 40 GPU-hours.
2. **Muharaf split.** The pack uses the authors' set0 split; 53 of its 66 test pages were in the default model's
   training data, so its zero-shot number is not clean, and set0 test is small (66 pages). Alternative: use
   the 104 Muharaf pages of the model's own test.lst as test for both settings and train on the rest.
3. **cBAD 2019 validation.** The official eval split (755 pages) is used for validation every epoch; that is
   up to a third of the run time. `VAL_LIMIT=150` would sample it.
4. **Four GPUs.** Running all four fine-tunes at once uses 4 GPUs; `experiments/README.md` says packs use at
   most 3.
5. **Muharaf overlays** are kept out of the repository (non-commercial licence). Confirm, or allow a few in
   `runs/`.

## Known risks

- Zero-shot contamination on cBAD 2019 and Muharaf (above).
- DIVA-HisDB baselines are straight two-point lines and the GT covers main-text lines only; kraken's
  curved baselines and its gloss lines are scored against that.
- BADAM's PNGs are large (≈ 20 MB, e.g. 3568 × 4755 px); data loading may dominate training time
  (`WORKERS`).
- torch/driver compatibility is E-B3-02's (its setup.sh checks CUDA).
- Kraken's own `ketos segtest` metric ("kraken's adaptation of the cBAD baseline evaluation metric", model card)
  is not used; all numbers come from the Java tool.

## Sources

- https://zenodo.org/api/records/3568023 — cBAD 2019: title, licence, file, size, md5, description
- https://zenodo.org/api/records/3274428 — BADAM: title, licence, file, size, md5, HAL link
- https://arxiv.org/abs/1907.04041 — BADAM paper, section 2.2 (400 pages, predefined 320/80 split, licence wording)
- https://zenodo.org/api/records/21453896 — Muharaf PAGE XML: licence, file, description
- https://zenodo.org/api/records/11492215 — Muharaf-public: split files, licence of that record
- https://zenodo.org/api/records/19127869 — DIVA-HisDB: licence, file, description
- https://www.unifr.ch/inf/diva/en/research/software-data/diva-hisdb.html — DIVA group page
- https://zenodo.org/records/22879549 — kraken default model card, train/val/test lists, md5
- https://kraken.re/7.2/_sources/user_guide/training_segmentation.rst.txt — segtrain: fine-tuning, class
  mappings, baseline position, experiment files, option list
- https://kraken.re/7.2/user_guide/inference.html — `kraken … segment -bl`
- https://github.com/mittagessen/kraken/tree/7.2 — `kraken/ketos/segmentation.py`, `kraken/ketos/__init__.py`,
  `kraken/ketos/util.py`, `kraken/configs/base.py`, `kraken/configs/vgsl.py`, `kraken/train/blla.py`,
  `kraken/lib/xml/page.py`, `kraken/models/loaders.py`, `kraken/kraken.py`, `experiments/segmentation.yaml`
- https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme (commit 7a2c86a) —
  `Metric_BL_eval.java`, `util/Util.java`; tool setup and options: `experiments/E-B3-02/README.md`
