# E-B3-04 — Do pixel-level and object-level metrics rank methods the same way?

**Kind:** rescoring study. CPU only, no training, no GPU. Approved by the owner on 2026-12-17.
**Budget:** about 25 GB streamed from Drive (two E-B3-07 tar.zst archives read once, only ~190 MB of
members written to disk) plus about 720 MB of range reads from the E-B7-04 zip; at most 8 processes;
wall time about 1.5 h on the loaded DGX, most of it Drive transfer. No venv (system `python3` has numpy,
scipy, Pillow, shapely; Java 11 for the cBAD jar of E-B3-02).

## Question

Row E-B3-04: when the same predictions are scored with a pixel metric and with an object metric (line or
region), do the two views put the methods in the same order? Where they disagree, why (merged lines,
broken lines, thin baselines versus blobs)?

## Predictions reused (nothing re-predicted)

| Source | Datasets | Items ranked | Pages |
| --- | --- | --- | --- |
| E-B7-04 (`runs/20261129-experimenter-e-b7-04-*`, Drive `experiments/E-B7-04/E-B7-04-diva-hisdb-work-2026-11-29.zip`) | DIVA-HisDB CB55, CSG18, CSG863 | regions: kraken and U-Net × {n3 s0/s1/s2, n10, all} = 10 runs per manuscript; lines: kraken0 (default model) + kraken × 5 = 6 runs | the 10 private-test pages per manuscript (E-B7-04's main split) |
| E-B3-07 (`runs/2026121?-experimenter-{kraken-ft,unet,unetpp-cc}-<ds>-k?-s?`, Drive `experiments/E-B3-07/*.tar.zst`) | BADAM, Muharaf, AraMS-28k, VML-AHTE | 3 methods × k ∈ {1,3,5} × 3 seeds = 27 runs per dataset | each dataset's full test split, as scored by E-B3-07 |
| E-B3-06 zero-shot (`runs/20261211-experimenter-<m>-<ds>-zeroshot`), same pages | same four | docufcn, kraken, paddle, paddle-quad, surya (oracle left out: it is derived from the GT) | same |

Nothing was dropped: every E-B7-04 region and line run and every E-B3-07 job is scored. Public-test pages of
DIVA-HisDB (E-B7-04's second held-out set) are not used.

## Definitions (fixed before computing)

### Regions (DIVA-HisDB)

* **Pixel, primary — `pix_official_mean_iu`:** the official DIVA LayoutAnalysisEvaluator "Mean IU" (4 classes
  incl. background, boundary rule), averaged over the 10 test pages. Reused from E-B7-04 `metrics.json`
  (`regions.test.official_mean_iu_avg_over_pages`); recomputed per page with E-B7-04's numpy port
  (`diva_metric.py`) as a cross-check.
* **Pixel, foreground — `pix_fg_iou`:** port confusion counts pooled over pages, IoU per class, mean over
  comment, decoration, main text.
* **Object — `obj_region_f1@0.5`:** a region is an 8-connected component of one class bit (blue channel) with
  area ≥ 400 px; in the GT the bit includes boundary pixels, so components are the filled GT polygons
  (E-B7-04 `trace_regions` reads them the same way); in the prediction PNG they are kraken's filled polygons
  or the U-Net's blobs. One-to-one greedy matching by IoU, match if IoU ≥ 0.5; counts pooled over pages;
  P = TP/N_pred, R = TP/N_gt, F1 per class; macro mean over the three classes. Also at IoU ≥ 0.75.
* Diagnostics: merges (a predicted region covering ≥ 50 % of each of ≥ 2 GT regions), splits (a GT region
  containing ≥ 50 % of each of ≥ 2 predicted regions), predicted/GT region count.

### Lines (DIVA-HisDB kraken runs and all E-B3-07 / E-B3-06 runs)

All from the shared scorer `experiments/shared/arabic_lines/score.py` (the one E-B3-06/07 used), so the
values for E-B3-07 are read from the existing `eval/score.json` per-page entries and re-aggregated with the
scorer's own `aggregate()`; for DIVA the kraken JSON is converted to PAGE XML (`diva_lines.py`) and scored
with the same `score.py`.

* **Pixel, polygons — `pix_poly_iou`:** union of filled line polygons as masks, TP/(TP+FP+FN) pooled over
  pages. Only on pages whose GT has real polygons (none for BADAM; 53 of 314 AraMS pages; all of Muharaf,
  VML-AHTE, DIVA).
* **Pixel, baselines — `pix_bl_cov_f_all`** (new here, `baseline_cov.py`): every baseline sampled every 1 px;
  tolerance t = max(3 px, 0.25 × page line spacing), spacing = median nearest-neighbour distance between GT
  baseline midpoints (`alines.page_line_spacing`); P = share of predicted baseline points within t of a GT
  baseline point, R = share of GT points within t of a predicted point, pooled over pages, F = 2PR/(P+R). No
  line identity: merged or broken lines cost nothing as long as the ink baseline is covered. Also at 0.1 and
  0.5 × spacing. All pages.
* **Object, baselines — `obj_cbad_f_all` / `obj_cbad_f_poly`:** cBAD baseline F (Transkribus
  BaseLineEvaluationScheme v0.1.3, E-B3-02's jar, P and R averaged over pages, F from them), on all pages
  or restricted to the polygon pages (same pages as `pix_poly_iou`).
* **Object, polygons — `obj_liu`:** FEST line IoU: a pred/GT pair matches if pixel precision and recall are
  both > 0.75, one-to-one greedy, TP/(TP+FP+FN), pooled. (`obj_fm`, DR/RA F-measure at IoU ≥ 0.75, also kept.)
* Diagnostics from the scorer: merges and splits per 100 GT lines (≥ 50 % coverage rules), predicted/GT lines.
* DIVA lines use the `region` variant (predicted lines whose baseline midpoint lies in the GT text region,
  E-B7-04's `region_filtered`); the line GT covers the main text only.

### Ranking comparison

Per dataset (each DIVA manuscript is its own dataset) and per pair (pixel metric, object metric):
Kendall tau-b and Spearman rho over the items, discordant pairs ("rank swaps": pairs the two views order
differently, ties skipped), top-1 agreement, largest rank shift. Item sets: `configs` (method × size, few-shot
seeds averaged: 6 per DIVA manuscript for regions, 6 for lines; 9 per Arabic dataset), `runs` (every run:
10 / 6 / 27), `configs+zero-shot` (9 + 5 for the Arabic datasets). Swap diagnosis: in each discordant pair,
whether the item the pixel view prefers has more merges, more splits, more predicted objects per GT object.

Primary pairs: regions `pix_official_mean_iu` vs `obj_region_f1@0.5`; DIVA lines `pix_poly_iou` vs
`obj_cbad_f_all`; Arabic lines `pix_poly_iou` vs `obj_cbad_f_poly` (same pages). Secondary pairs hold the
geometry fixed so that only the granularity changes: polygons (`pix_poly_iou` vs `obj_liu`) and baselines
(`pix_bl_cov_f_all` vs `obj_cbad_f_all`; the only pair available for BADAM).

## How to run

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
bash experiments/E-B3-04/run.sh                         # fetch, score, compare (≈1.5 h, mostly transfer)
STAGES="regions lines bcov compare" bash run.sh          # again without fetching
```

Knobs: `WORKERS` (8), `WORK` (`$DATA_ROOT/_tmp/e-b3-04`), `RUN_DATE`, `PY`, `STAGES`.
Output: `runs/<RUN_DATE>-experimenter-pixel-vs-object-metrics/` (`table.md`, `metrics.json`,
`scores_long.csv` per run, `per_method.csv` per configuration, `rank_comparison.csv`, `swaps.csv`, plus
config/command/env/log/notes). Bulky intermediate outputs (per-page CSV and JSON, DIVA PAGE XML and cBAD
inputs) go to the Drive archive `experiments/E-B3-04/E-B3-04-outputs.tar.zst`. No page image is written
anywhere (Muharaf and AraMS are NC-licensed; DIVA-HisDB's lab terms say research use).

## Files

| File | Purpose |
| --- | --- |
| `run.sh` | stages fetch → regions → lines → bcov → compare |
| `fetch_zip.py` | members of a zip on Drive by coalesced range reads (CRC-checked), no full download |
| `fetch_eb307.sh` | streams the two E-B3-07 tar.zst archives through `zstd \| tar` and keeps only predictions, GT and split files; checks the stream md5 against the catalogue |
| `diva_regions.py` | per (run, page, class): port pixel counts and region components, matching, merges/splits |
| `diva_lines.py` | kraken JSON → PAGE XML (all / region variants), DIVA GT XML with the index's page size |
| `baseline_cov.py` | baseline pixel coverage P/R (uses `score.py`'s prediction reader) |
| `compare.py` | collects all views, rankings, Kendall/Spearman, swaps, `table.md` |

## Known limits

* The polygon pixel IoU on DIVA lines compares kraken's generous line boundaries with tight ink polygons;
  it measures shape convention as much as quality (see notes in the run folder).
* BADAM has no GT polygons, so only the baseline pair is available there.
* AraMS polygon metrics rest on 53 pages; VML-AHTE has 10 test pages.
* Few-shot runs within one method often differ by less than the seed spread; swaps between near-equal items
  are reported but say little. `swaps.csv` keeps the margins.
