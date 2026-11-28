# E-B3-02 — Kraken baseline segmentation out of the box

**Budget:** download 4.19 GB dataset + about 47 MB JRE (only if no Java on the DGX) + the pip
packages. Under the 50 GB limit. GPU: 1 GPU, class S (expected well under 1 GPU-hour; see
"Time and disk"). No owner go-ahead beyond the existing approval is needed for the budget.

## Question

What does kraken's default baseline segmentation model score on the cBAD 2017 test split
(baseline P, R, F with the competition's evaluation tool), and what does it produce on a few
pages?

Row in `resources/experiments.csv`: E-B3-02, approved 2026-11-28 for the DGX. The row says tier
T1; the DGX is T2 in `resources/machines.csv`. `config.yaml` records `tier: T2`. The probe set
(`probe/pages/`) was empty when this pack was written, so "a few pages" are three test pages per
track; `run.sh` also segments any probe pages present at run time.

## How to run

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
cd $KB_ROOT/experiments/E-B3-02
bash setup.sh                                   # idempotent; re-run to resume a broken download
CUDA_VISIBLE_DEVICES=0 LIMIT=20 OVERWRITE=1 bash run.sh   # dry run, 20 pages per track
CUDA_VISIBLE_DEVICES=0 OVERWRITE=1 bash run.sh            # full run (re-uses the 20 predictions)
```

Knobs: `DEVICE` (default `cuda:0`), `TRACKS` (default `simple complex`), `LIMIT`, `CHUNK`,
`OVERWRITE`; for setup `ALLOW_CPU=1`, `KEEP_ZIP=0` (delete the zip after checks).

Output: `$KB_ROOT/runs/<YYYYMMDD>-experimenter-kraken-cbad2017/` with `config.yaml`,
`command.txt`, `env.txt`, `log.txt`, `metrics.json`, `notes.md`, `eval/` (full evaluator output,
per-page P/R/F), `examples/` (kraken PAGE XML and overlays, GT blue, prediction red),
`gpu_mem.csv`. Predictions stay in `$DATA_ROOT/cbad-2017/work/kraken-7.2/` (not copied back).

## Data — cBAD 2017 (READ-ICDAR2017-cBAD)

| Fact | Value | Where read |
| --- | --- | --- |
| Record | ScriptNet: ICDAR 2017 Competition on Baseline Detection in Archival Documents (cBAD), DOI 10.5281/zenodo.1491441 | https://zenodo.org/api/records/1491441 (`metadata.title`, `doi`) |
| Licence | CC-BY-SA-4.0 | same, `metadata.license.id = cc-by-sa-4.0` |
| File | `READ-ICDAR2017-cBAD-dataset-v4.zip`, 4,192,982,772 bytes, md5 `5004e86616187cae3f2d177baaabbfe4` | same, `files[]` |
| Download URL | `https://zenodo.org/api/records/1491441/files/READ-ICDAR2017-cBAD-dataset-v4.zip/content` | same, `files[].links.self` |
| Versions | v4 = 1491441 (this file). v3 = record 1208366 (`READ-ICDAR2017-cBAD-dataset-v3.zip`), which the description calls "the version of the cBad competition". v4 "contains also the page region and in case of a double-page the page split as separator". Older records 835441 and 257972 (the latter has "Test ... - Clean" tarballs) | `https://zenodo.org/api/records?q=conceptrecid:746925&all_versions=true`; description of 1491441 |
| Content | 2035 annotated pages from 9 archives; Track A (Simple, text regions given), Track B (Complex, page area only); images + PAGE XML with regions and baselines | description of 1491441 |
| Layout inside the zip | four top-level folders: `Train-Baseline Competition - Simple Documents`, `Train-Baseline Competition - Complex Documents`, `Test-Baseline Competition - Simple Documents`, `Test-Baseline Competition - Complex Documents`; each holds one folder per collection (e.g. `ABP_FirstTestCollection`, `BHIC_Akten`, `UCL_Bentham_SetP`) with images (`.jpg`/`.JPG`) and `page/<same stem>.xml` | zip central directory, read with HTTP range requests on 2026-11-28 (no data downloaded) |
| Counts (images / PAGE XML) | Test Simple 539/539, Test Complex 1010/1010, Train Simple 216/216, Train Complex 270/270; total 2035 images; 4,255,260,448 bytes uncompressed | same |
| Test ground truth | **Public in v4.** Test PAGE XML files contain `TextLine/Baseline` elements (checked on `Test-.../Simple Documents/ABP_FirstTestCollection/page/M_Aigen_am_Inn_007_0021.xml` and `Test-.../Complex Documents/ABP_FirstTestCollection/page/M_Freyung_011_0731.xml`; `LastChange` 2018-09/2018-11) | single entries fetched by byte range on 2026-11-28 |
| Namespace quirk | v4 GT declares `xmlns="https://schema.primaresearch.org/PAGE/gts/pagecontent/2013-07-15"` (https, not http) | same files |

Competition site named in the record: https://scriptnet.iit.demokritos.gr/competitions/5/ (lab
page, not used as a source).

## Method and weights — kraken

| Fact | Value | Where read |
| --- | --- | --- |
| Release | kraken **7.2**, uploaded to PyPI 2026-11-20 (7.1.1 on 2026-09-04) | https://pypi.org/pypi/kraken/json (`info.version`, `releases`) |
| Licence (code) | Apache-2.0 | PyPI `license_expression`; https://github.com/mittagessen/kraken/blob/7.2/LICENSE |
| Python | docs: "any python interpreter between 3.10 and 3.13"; PyPI: `requires_python >=3.10,<3.15` (7.2 release notes: "Python 3.14 support has been enabled"). Pack uses 3.12 if present, else 3.13/3.11/3.10 | https://kraken.re/7.2/getting_started.html (Installation); PyPI JSON; https://github.com/mittagessen/kraken/releases/tag/7.2 |
| Install | `pip install kraken` in a venv (pack pins `kraken==7.2`); torch is a dependency `torch<=2.14,>=2.9.0` | getting_started.html "Installation using pip"; PyPI `requires_dist` |
| Default model | `kraken/blla.mlmodel` ships inside the package; `segment -bl` without `-i/--model` uses it (`SEGMENTATION_DEFAULT_MODEL = resources.files(APP_NAME).joinpath('blla.mlmodel')`). No separate download | https://github.com/mittagessen/kraken/blob/7.2/kraken/kraken.py lines 58 and 494-496; https://kraken.re/7.2/user_guide/inference.html "Models" ("kraken includes a default model for baseline segmentation (enabled via segment -bl)") |
| Default model in 7.2 | New "BLLA base model" (commit 96316a0fd5, 2026-09-21), 5,047,641 bytes, md5 `f3d933d00dba8b47bbc2f11804cd32f0`, licence Apache-2.0 on its card | https://zenodo.org/records/22879549 (API `metadata.license`, `files[]`); 7.2 release notes "Highlights" |
| Model training data | ~11,200 training pages from six datasets incl. **cBAD 2019** (10.5281/zenodo.3568023: 2,582 train pages); earlier default was "trained on cBAD 2019 alone" | model card, "Training Data" |
| CLI used | `kraken -I "<glob>" -o .json -n --device cuda:0 segment -bl`; single page `kraken -i in.jpg out.json -n --device cuda:0 segment -bl`; `-x` for PAGE XML | inference.html "Global I/O Options", "Output Serialization", "Segmentation", "Performance Tuning"; option definitions in kraken.py lines 271-299 and 470-480 |
| Output names with `-I`/`-o` | `Path(in_file).with_suffix(suffix)`, so `a.jpg` → `a.json` (the docs example says the suffix is appended; the code replaces it) | kraken.py line 361 |
| GPU flag | `--device cuda:N` (global option, before the subcommand); precision default 32-bit | inference.html "Performance Tuning"; kraken.py lines 299-302 |

Why native JSON and not PAGE XML for scoring: kraken's `pagexml` template writes a `TextLine`
only `{% if line.boundary %}` (https://github.com/mittagessen/kraken/blob/7.2/kraken/templates/pagexml
line 2), so a baseline whose polygon could not be computed would vanish. The native output is
`json.dump(dataclasses.asdict(res))` (kraken.py line 181) and keeps every `lines[].baseline`.
If the JSON smoke test fails, `run.sh` falls back to `-x` and logs it as a deviation.

## Evaluation — TranskribusBaseLineEvaluationScheme

| Fact | Value | Where read |
| --- | --- | --- |
| Repository | https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme, last commit 7a2c86abcb (2020-04-17, "0.1.5") | GitHub API `commits` |
| Scheme description | arXiv 1705.03311 (linked from the README) | README.md |
| Licence | LGPL-3.0 | GitHub API `license.spdx_id`; `LICENSE` in the repository |
| Tool used | prebuilt `TranskribusBaseLineEvaluationScheme_v0.1.3.tar.gz` in the repository root (README: "For a standalone jar ... download tool"); sha256 `7b19183c…fd153`; jar `TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar` sha256 `ede5b057…df440` | README.md; file fetched and listed 2026-11-28 |
| Why not build | `mvn install` needs the PRImA libraries from `http://dbis-halvar.uibk.ac.at/artifactory/libs-release/` (pom.xml `<repositories>`), not checked; the prebuilt jar avoids it | pom.xml |
| Java | jar class files go up to major version 52 → **Java 8 or newer** (README says "Java >= version 7", which is the compiler target in pom.xml). Manifest: `Build-Jdk: 1.8.0_121`, `Main-Class: eu.transkribus.baselineevaluationscheme.Metric_BL_run` | jar inspected 2026-11-28 |
| Run | `java -jar <jar> truth.lst reco.lst -no_s`; `.lst` = one file path per line, same order in both; each file a `.txt` (one baseline per line, `x1,y1;x2,y2;...`) or PAGE XML | `HowTo.txt` in the tarball; `Metric_BL_run.java` `help()` and `run()` |
| Options used | `-no_s` (do not write `evaluation_<date>.txt`), `-r` only for the variant below; tolerance `minT`/`maxT` left at -1 ("dynamic calculation") | `Metric_BL_run.java` lines 45-54 |
| Output parsed | `Avg (over pages) P value`, `Avg (over pages) R value`, `Resulting F_1 value` (F from the averaged P and R), `N out of M GT-HYPO pairs loaded without errors`; pages that fail to load are skipped from the averages | `Metric_BL_run.java` lines 287-289; shipped `evaluation_2017_06_07_at_09_38_14.txt` |
| Self-test | setup.sh runs the shipped example and expects `Resulting F_1 value: 0.8058` as in the shipped output | tarball |

Input choice: both GT and predictions are converted to the tool's `.txt` format by
`cbad_eval.py`. Reason: the jar's PRImA reader bundles PAGE schemas 2009–2016 only
(`*_pagecontent.xsd` in the jar), kraken writes the 2019-07-15 schema, and the v4 GT uses an
`https://` namespace that differs from the `http://` one in the tool's own example XML.

Metric slugs (provisional, `cards/metrics/` is empty): `metric/cbad-baseline-p`,
`metric/cbad-baseline-r`, `metric/cbad-baseline-f`, unit fraction.

## What run.sh does

1. Writes `env.txt` and `config.yaml`, starts an `nvidia-smi` memory log.
2. Smoke test on one page (native JSON; falls back to PAGE XML).
3. Per track (`simple` = Track A, `complex` = Track B): build a work folder (image symlinks named
   `<collection>__<stem>`, GT txt), segment in chunks of 100 pages (a page that fails is retried
   alone, then scored as empty and listed in `failed_pages_<track>.txt`), convert, evaluate.
4. Sanity check: GT vs GT on 20 pages must give 1.0.
5. Track A variant **`simple_region_UNVERIFIED`**: truth from GT PAGE XML (namespace rewritten
   to `http://` in a copy) with `-r` ("only evaluate hypo polygons if they are (partly) contained
   in region polygon"). UNVERIFIED: whether the 2017 competition scored Track A with `-r`, and
   whether the jar parses the rewritten XML (if `eval/simple_region.txt` shows "Error loading"
   for most pages, ignore the variant).
6. Three example pages per track and any probe pages: kraken PAGE XML + overlay JPEG.
7. `metrics.json` and `notes.md` (with an empty table for reported numbers).

## Time and disk

| Item | Estimate | Basis |
| --- | --- | --- |
| Download | 4.19 GB zip | Zenodo file size |
| Extracted data | 4.26 GB | sum of uncompressed sizes in the zip directory |
| Venv | UNVERIFIED: several GB (torch with CUDA wheels) | not measured |
| JRE (fallback only) | 47 MB download | Adoptium API package size |
| Predictions + work | UNVERIFIED: under 1 GB | not measured |
| Free space checked by setup.sh | 25 GB | sum above with margin |
| GPU time | UNVERIFIED: 1549 test pages; no per-page figure is published for 7.2 on A100. The 7.2 release notes say GPU now gives "significant speedup over CPU-only inference". Expect class S (< 1 GPU-hour); the `LIMIT=20` dry run gives the real rate in `metrics.json` (`timing`) | release notes 7.2 |
| GPU memory | UNVERIFIED; recorded as `peak_gpu_memory_used_mib_all_processes` | — |
| Evaluator | minutes on CPU, `-Xmx8g` | — |

## What success looks like

- `metrics.json` has P, R, F for both tracks with `pages_loaded == pages_total`, and the sanity
  rows read 1.0.
- `examples/` shows plausible baselines on six test pages.
- Comparison with reported cBAD 2017 numbers is done later in `notes.md`, from `read_paper` leads.

## Known risks

- **Possible train/test overlap.** The default model was trained on cBAD 2019 (model card). Both
  cBAD datasets come from READ archives; the 2019 record says its 3021 pages are "newly created"
  but this pack did not check whether any cBAD 2017 test page appears in cBAD 2019. File names
  cannot settle it (the model's `train.lst` uses renamed files such as `cbad/.../cPAS-2658.xml`).
  Treat the score as possibly optimistic until checked.
- **v4 vs v3.** The competition used v3 (record 1208366); v4 changed GT (page regions, page-split
  separators, `LastChange` dates in 2018). Numbers may differ from those in the competition paper.
- **Default model moved in 7.2.** Results apply to kraken 7.2's model only; kraken ≤ 7.1.1 ships
  the older cBAD-2019-only model. setup.sh checks the md5 against the model card.
- **torch / driver.** UNVERIFIED: that the PyPI torch wheel selected by pip runs on the DGX
  driver; setup.sh stops if `torch.cuda.is_available()` is false.
- **Temurin licence.** UNVERIFIED (not stated on https://adoptium.net/temurin/ when checked).
  Only matters if the DGX has no Java 8+.
- **Kraken's own cBAD metric.** `ketos segtest` implements "kraken's adaptation of the cBAD
  baseline evaluation metric" (model card, "Evaluation"); not used here, numbers are from the
  original Java tool.

## Sources

- https://zenodo.org/api/records/1491441 — title, licence, file, size, md5, description
- https://zenodo.org/api/records?q=conceptrecid:746925&all_versions=true — versions v1–v4
- https://zenodo.org/api/records/3568023 — cBAD 2019 record (CC-BY-4.0, 3021 pages); note:
  `resources/storage.csv` lists 3374806 for cBAD 2019, the model card points to 3568023
- https://pypi.org/pypi/kraken/json — version, Python range, licence, dependencies
- https://kraken.re/7.2/_sources/getting_started.rst.txt — install, Python versions
- https://kraken.re/7.2/_sources/user_guide/inference.rst.txt — CLI options
- https://github.com/mittagessen/kraken/blob/7.2/kraken/kraken.py — default model, options, output naming
- https://github.com/mittagessen/kraken/blob/7.2/kraken/templates/pagexml — TextLine condition
- https://github.com/mittagessen/kraken/releases/tag/7.2 — release notes
- https://zenodo.org/records/22879549 — default model card, md5, training data, licence
- https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme — README, pom.xml,
  `src/main/java/eu/transkribus/baselineevaluationscheme/Metric_BL_run.java`, `util/Util.java`,
  `TranskribusBaseLineEvaluationScheme_v0.1.3.tar.gz` (HowTo.txt, example output)
- https://api.adoptium.net/v3/assets/latest/17/hotspot?architecture=x64&image_type=jre&os=linux&vendor=eclipse — JRE URL, size, sha256
