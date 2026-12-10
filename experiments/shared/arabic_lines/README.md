# Shared layer: Arabic-script text-line datasets and scoring

Data preparation and scoring for text-line detection on hard Arabic-script pages: dense diacritics, touching lines, curved or rotated lines, marginalia. It is used by E-B3-06 (zero-shot) and E-B3-07 (few-shot). Facts were checked on 2026-12-02. Each dataset's facts, with their sources, are in `datasets.json`.

> **Budget.** Downloads total about 19.9 GB without OpenITI MAKHZAN:
> - RASM 9.34 GB, BADAM 4.65, Muharaf 3.04, AraMS-28k 2.04, Agapet 0.53, TranscriboQuest 0.19, VML-AHTE 0.05, VML-MOC 0.03.
> - BADAM, Muharaf and AraMS-28k are shared with E-B3-05 and E-B4-03; if those packs already downloaded them, they are reused, not fetched again.
> - MAKHZAN adds 6.11 GB and is gated.
>
> Peak disk is about 2× the downloads while `KEEP_ARCHIVES=1`. Preparation runs on CPU only.

## How to run

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
(cd $KB_ROOT/experiments/E-B3-02 && bash setup.sh)          # kraken venv (numpy, Pillow), Java, cBAD jar
bash $KB_ROOT/experiments/shared/arabic_lines/get_data.sh     # download + prepare.py for every ungated dataset
ACCEPT_ARAMS=1 DATASETS=arams bash .../get_data.sh            # AraMS-28k (approved, CC BY-NC-SA)
ACCEPT_MAKHZAN=1 DATASETS=makhzan bash .../get_data.sh        # only after the owner decides (CC-BY-NC-SA)
```

- **Hand-placed files.** Every download also accepts a file you save by hand at the path the script prints. Zenodo sometimes answers HTTP 403 to the DGX. The script checks the size, plus md5/sha256 where a checksum is published. Where none is published, the sha256 of the first copy is stored next to the file and checked on later runs.
- **Tests.** `python -m unittest discover -s tests` (21 tests, synthetic pages, no data needed).

## Interface (what E-B3-06 and E-B3-07 rely on)

### Preparing a dataset

`prepare.py <dataset> --out $DATA_ROOT/arabic-lines/<dataset>` writes:

| Path | Content |
| --- | --- |
| `images/<page_id>.<ext>` | Symlink to the original image; extension lower-cased. Formats: jpg/jpeg/png/tif. AHTE and MOC are 1-bit PNG; RASM and BnF Arabe 76 are TIFF. |
| `gt/<page_id>.xml` | PAGE 2019-07-15. Lines are in `TextRegion r_main` (`paragraph`) and `r_marginal` (`marginalia`, only where the dataset labels margins). Each `TextLine` has `Coords` and `Baseline`. Derived geometry is marked in `TextLine/@custom` as `derived {baseline:polygon_lower_quarter_v1;}` or `derived {polygon:baseline_band_v1;}`. |
| `splits.json` | See below. |
| `difficulty.json` | See below. |
| `prep_summary.json` | Counts, number of derived baselines and polygons, `gt_polygons`, `gt_baselines`, rules, thresholds, seed strings, tag distributions, `redistributable_examples`, `blla_trained_test_pages`. |

**`splits.json`** has exactly these keys:

```
{"test": [...], "fewshot_pool": [...], "fewshot": {"1": {"s0": [...], "s1": [...], "s2": [...]}, "3": {...}, "5": {...}}, "val": [...]}
```

- `test`, `fewshot_pool` and `val` are disjoint (asserted).
- `fewshot[k][s]` is a draw of k pages from `fewshot_pool` with `random.Random("<dataset>|fewshot|k=<k>|<s>|v1")`. The draws are independent; they are not nested.

**`difficulty.json`** maps each test `page_id` to its tags, all computed from GT only:

- The five tags: `line_density`, `touching_rate`, `curvature`, `orientation_spread`, `marginal_share`.
- `bucket`: `{tag: low|mid|high|na}`.
- `blla_trained`, `blla_split`.
- Extras: `n_lines`, `page_height`, `touching_rate_all_pairs`, `spacing_over_thickness`, `marginal_share_gt`, `interlinear_share_gt`, `baselines_annotated`, `polygons_annotated`.

### Scoring

`score.py --gt-dir D/gt --pred-dir P --split-file D/splits.json --out metrics.json [--pages test]` scores predictions given as PAGE XML `<page_id>.xml`. A missing prediction file counts as an empty page.

Extra options:
- `--limit N`: the first N sorted ids.
- `--exclude ids.txt`: for example, the few-shot training pages.
- `--no-cbad`.
- `--java`, `--cbad-jar`: default to E-B3-02's files under `$DATA_ROOT/_envs/kraken`.
- `--work`.

`metrics.json` contains:
- `aggregate.overall` and `aggregate.blla_trained_false`.
- `by_bucket[tag][low|mid|high|na]`.
- `per_page`.
- `flags`: counts of derived baselines and polygons, and missing predictions.
- `definitions`.
- `cbad_evaluator`.

Metric keys use the slugs of `cards/metrics/`: `metric/cbad-baseline-{p,r,f}`, `metric/line-iou`, `metric/detection-rate`, `metric/recognition-accuracy`, `metric/line-f-measure`, `metric/pixel-iou`. Each polygon metric also has an `@page_mean` variant.

### Library

`alines.py` holds the shared code: PAGE and ALTO readers, the PAGE writer, rasterisation, the derived-geometry rules and the tags. It needs only numpy and Pillow.

## Datasets

| Dataset | Status | Licence | Test / pool / val pages | GT geometry | Redistributable overlays |
| --- | --- | --- | --- | --- | --- |
| BADAM (Zenodo 3274428) | kept | CC-BY-SA-4.0 | 80 / 310 / 10 | baselines only; polygons derived, so no polygon metrics | yes |
| Muharaf PAGE (Zenodo 21453896) | kept (approved) | CC-BY-NC-SA-4.0 | 66 / 1100 / 50 (authors' set0) | polygons + baselines | **no** |
| AraMS-28k (HF, pinned) | `ACCEPT_ARAMS=1` (approved) | CC BY-NC-SA 4.0 | 3 test books / 9 / 2 (page counts UNVERIFIED) | polygons + baselines (nullable) | **no** |
| VML-AHTE (GitHub, MIT) | kept | MIT | 10 / 18 / 2 | polygons; baselines derived | yes |
| VML-MOC (Zenodo 3559101) | kept | CC-BY-4.0 | 10 / 18 / 2 | polygons of side notes only; baselines derived | yes |
| RASM2018+2019 (BL, DOI 10.23636/1135) | kept | Public Domain Mark 1.0 | 90 / 20 / 10 (seeded) | polygons + marginalia regions; baselines derived | yes |
| Agapet (Zenodo 15473122, 2025) | kept | CC-BY-4.0 | 562 / 20 / 10 (seeded) | polygons + baselines | yes |
| TranscriboQuest 2025 Arabic (Zenodo 17107061) | kept | CC-BY-SA-4.0 | 31 / 10 / 4 (seeded) | ALTO polygons + baselines, margin and interlinear labels | yes |
| OpenITI MAKHZAN (Zenodo 19861912) | **`ACCEPT_MAKHZAN=1`, owner decision** | CC-BY-NC-SA-4.0 | 123 / 95 / 10 (val drawn from pool) | ALTO polygons + baselines | **no** |

**Why each dataset is in or out.** Datasets that were dropped or gated without an implementation are listed in `datasets.json` under `dropped`.
- **VML-MOC is kept.** The original BGU host is dead, but the authors' Zenodo record 3559101 (CC-BY-4.0) is an official copy. It is the dataset linked in the 2025 review (`cards/papers/doi-10-1007-s10032-025-00526-w.md`, Table 2, row 17).
- **VML-AHTE and VML-MOC share source pages.** Never train on one and test on the other.
- **RASM needs no registration.** Its PRImA page points to the British Library deposit, which is public domain.
- **KHATT is dropped.** It is modern handwriting with no page-level line geometry, and access is by request under a no-redistribution licence.
- **RASAM, TariMa, Baybars and Iskandar are gated but not implemented.** The ground truth is open, but the images come from third-party IIIF servers with unstated or unevaluated rights. In addition, Baybars appears in kraken's training list.
- **HPMD, UrduDoc and IRHAS are dropped.** HPMD is NC with box-only lines; UrduDoc is modern print under a licence agreement; IRHAS is out of scope and has conflicting licences.

**Raw locations.**
- BADAM and Muharaf use `$DATA_ROOT/badam/raw` and `$DATA_ROOT/muharaf-pagexml/{raw,split}`, the same paths and pins as E-B3-05.
- AraMS-28k uses `$DATA_ROOT/arams-28k/raw`, as in E-B4-03.
- Everything else goes to `$DATA_ROOT/arabic-lines/_raw/<dataset>`.

**Split rules (version v1).**
- When a dataset has an official split, it is used. Official train becomes `fewshot_pool`; official val becomes `val`. If there is no official val, `val_from_pool` pages are drawn out of the pool with the seed `<ds>|val|v1`.
- Without an official split, the sorted ids are shuffled with `random.Random("<ds>|split|v1")`. The first `n_val` go to val, the next `n_pool` to the pool, and the rest to test.
- Pages without an image or without lines are dropped and counted.

**Which pages the kraken default model saw (`blla_trained`).**
- `blla_trained` is true when the page's path in kraken's naming (`muharaf/<stem>.xml`) is in the train.lst of the kraken 7.2 default model (Zenodo 22879549).
- These are the same lists and pins E-B3-05 uses, stored in `$DATA_ROOT/_weights/kraken-7.2-blla-lists`.
- The lists' top-level folders are batches, baybars, bdd, cbad, muharaf, greek, french and a few others (read 2026-12-02). Of the datasets kept here, only Muharaf appears (53 of 66 test pages, per E-B3-05).
- UNVERIFIED: that the renamed folders (`bdd`, `french`, …) hold none of these pages.

## Derived geometry (documented rules)

Derived geometry is recorded per line in `@custom`, counted in `prep_summary.json`, and counted again in `metrics.json` `flags`.

### `polygon_lower_quarter_v1`: polygon → baseline

Used for GT without baselines (AHTE, MOC, RASM; AraMS lines with a null baseline) and for polygon-only predictions.

1. Rasterise the polygon. The principal axis (PCA) of its pixels is taken as the line direction, oriented to +x.
2. Thickness h = pixel count / length. Cut the line into K = clamp(round(length/h), 2, 32) bins along the axis.
3. In each bin, take the 5th and 95th percentiles of the across-axis coordinate. The baseline point sits at 75% of the way from top to bottom; the end points are extended to the ends of the line.
4. Points run left to right. E-B3-05's reading of the evaluator code says the cBAD metric does not depend on direction (UNVERIFIED by test).

**How good is this rule?** The E-B3-06 `oracle` method feeds the GT polygons back without baselines. Its cBAD F is the best any polygon-only method can reach under this rule. On two TranscriboQuest pages, with the evaluator jar run locally, it gave F 0.81 (P 0.80, R 0.74 with a 3-px shift). So cBAD numbers for polygon-only methods partly measure this rule.

### `baseline_band_v1`: baseline → polygon

Used for BADAM GT and for predicted lines that have no polygon.

- s = median distance between neighbouring baseline midpoints on the page.
- The band runs from 0.6·s above the baseline to 0.2·s below it, in image y.
- Pages whose GT polygons are derived get no polygon metrics and no `touching_rate`.

### Bounding box (AraMS-28k only)

Where `boundary_polygon` is null, the line's `bounding_box` is used as its polygon and marked `derived {polygon:bounding_box;}`.

## Difficulty tags (GT only; `alines.difficulty`)

| Tag | Definition | Buckets: low / mid / high |
| --- | --- | --- |
| `line_density` | lines per 1000 px of page height (as specified; depends on scan resolution — see `spacing_over_thickness` for a resolution-free extra) | < 6 / 6–12 / ≥ 12 |
| `touching_rate` | rule `neighbour_pairs_k2_v1`: each line is paired with its 2 nearest lines (polygon centroids). The value is the share of those pairs whose rasterised polygons touch or overlap (1-px dilation). `touching_rate_all_pairs` gives the literal share over all pairs | < 0.10 / 0.10–0.30 / ≥ 0.30 |
| `curvature` | rule `mean_chord_deviation_v1`: each baseline is resampled to 32 points; mean perpendicular distance to its chord ÷ chord length; mean over lines | < 0.005 / 0.005–0.02 / ≥ 0.02 |
| `orientation_spread` | rule `axial_circular_std_v1`: circular std of baseline chord angles on doubled angles, halved, in degrees (so left-to-right and right-to-left count the same) | < 3° / 3–10° / ≥ 10° |
| `marginal_share` | rule `main_block_v1` (below) | < 0.05 / 0.05–0.20 / ≥ 0.20 |

**`main_block_v1`.**
1. Reference lines are those with chord ≥ 0.5 × the median chord, and angle within 15° of the median axial angle.
2. The main block spans x from P10 of their left edges to P90 of their right edges. It spans y from the min top to the max bottom of the reference lines whose centre lies in that x range. It is padded by the median line thickness.
3. A line is marginal if its centroid lies outside the block, or if its angle differs from the median by more than 20°.
4. Where the dataset labels margins (RASM, AraMS, TranscriboQuest, MAKHZAN), `marginal_share_gt` is given too. Interlinear notes are not caught by the geometric rule; TranscriboQuest and MAKHZAN give `interlinear_share_gt`.

**Thresholds** are fixed choices made before seeing any data; they are not calibrated. `prep_summary.json` has each dataset's tag distribution. Changing the thresholds means bumping the rule names in `alines.py` and re-running `prepare.py --overwrite`.

**Tags measured on sample pages.** One page each, 2026-12-02, from files read during the check:
- An AHTE page: 23 lines, touching_rate 0.13, curvature 0.005.
- A TranscriboQuest page: 75 lines, orientation_spread 23°, marginal_share 0.39.
- A MAKHZAN page: touching_rate 0.54, marginal_share 0.20.

## Metrics (`score.py`)

| Metric | Definition used | Source |
| --- | --- | --- |
| cBAD baseline P / R / F | Transkribus BaseLineEvaluationScheme v0.1.3, run exactly as E-B3-02 runs it: txt input, `-no_s`, dynamic tolerance. P and R are averaged over pages; F is computed from the averaged P and R. Per-page values are parsed from the "Pagewise evaluation" rows. Bucket rows re-average the per-page P and R | E-B3-02 README "Evaluation"; `Metric_BL_run.java` lines 260–289 @ 7a2c86a |
| line IoU (LIU) | A predicted line and a GT line match if both pixel precision and pixel recall exceed 0.75. Matching is one-to-one, greedy by IoU. LIU = TP/(TP+FP+FN). Lines are filled polygons | `cards/metrics/line-iou.md` (FEST, arXiv 2509.12965v1 Sec. 4) |
| DR / RA / FM | MatchScore = \|G∩R\|/\|G∪R\| on pixel sets; one-to-one match if ≥ 0.75. DR = M/N1, RA = M/N2, FM = 2·DR·RA/(DR+RA) | `cards/metrics/line-f-measure.md` (FEST Eqs. 2–3) |
| pixel IU | TP/(TP+FP+FN) over pixels of the union of line polygons | `cards/metrics/line-iou.md` (PIU companion) |
| merges / splits | A merge is a predicted line that holds ≥ 50% of each of ≥ 2 GT lines. A split is a GT line that holds ≥ 50% of each of ≥ 2 predicted lines. Both are also given per 100 GT lines | our definition |

- **Aggregation.** Polygon metrics are pooled over pages; `@page_mean` gives the mean of per-page values. FEST does not state its aggregation (both cards).
- **Masks.** The cards define LIU and PIU on pixel masks, and FEST uses ink-level masks. Here a line mask is the filled polygon, so the values are not comparable to FEST numbers.

## UNVERIFIED

- AraMS-28k page counts; AHTE and MOC script period; the introducing paper of AHTE.
- Agapet: that every line on a page is segmented; marginal labels.
- RASM: which pages belonged to which competition split; the TIFF variants Pillow can open (16-bit or multi-page TIFF would need conversion).
- That the kraken lists' renamed folders hold none of these pages.
- That the cBAD metric does not depend on direction (code reading only).
