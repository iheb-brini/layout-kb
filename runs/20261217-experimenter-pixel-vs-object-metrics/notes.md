# E-B3-04 notes — pixel-level vs object-level rankings

Rescoring only (CPU, 2026-12-17, about 45 min wall time, most of it Drive transfer). Definitions:
`experiments/E-B3-04/README.md`. Numbers: `table.md`, `rank_comparison.csv`, `per_method.csv` (per
configuration, seeds averaged), `scores_long.csv` (per run), `swaps.csv` (every discordant pair with margins and
merge/split rates). No page images are written anywhere.

## Checks

* DIVA region pixel counts: the numpy port reproduces the official tool's per-page Mean IU on all 300
  run-pages (max |port − tool| = 5e-6).
* DIVA lines: the shared `score.py` cBAD F on the region-filtered kraken lines equals E-B7-04's
  `lines.test.region_filtered.F` for all 18 runs (to the 4th decimal).
* E-B3-07 / E-B3-06: values re-aggregated from the stored per-page `score.json` with the scorer's own
  `aggregate()`; every run of a dataset covers the same pages (BADAM 80, Muharaf 66, AraMS 314 with 53 polygon
  pages, VML-AHTE 10, DIVA 10 per manuscript).
* Stream md5 of both E-B3-07 archives matched the catalogue. 4 prediction files of
  `kraken-ft-badam-k5-s1` were lost to "Disk quota exceeded" (another job filled the home quota) and were
  re-streamed and size-checked before scoring; the first baseline-coverage pass stopped on the empty file
  rather than scoring it.
* Baseline-coverage tolerance: Kendall tau (configs) vs cBAD at 0.1 / 0.25 / 0.5 × line spacing:
  AraMS 0.89/1.00/1.00, BADAM 0.94/0.94/0.94, Muharaf 1.00/0.94/0.89, VML-AHTE 1.00/1.00/0.83,
  DIVA CB55 1/1/1, CSG18 1/1/1, CSG863 0.67/0.67/0.67. The conclusion does not depend on the tolerance.

## Primary comparison (configs = method × size, seeds averaged)

| dataset | pixel metric | object metric | n | tau-b | rho | discordant | top-1 pixel / object |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DIVA CB55 regions | official mean IU | region F1@0.5 | 6 | 1.00 | 1.00 | 0/15 | unet-nall / unet-nall |
| DIVA CSG18 regions | official mean IU | region F1@0.5 | 6 | 0.87 | 0.94 | 1/15 | unet-n10 / unet-nall |
| DIVA CSG863 regions | official mean IU | region F1@0.5 | 6 | 0.87 | 0.94 | 1/15 | unet-nall / unet-nall |
| DIVA CB55 lines | polygon pixel IoU | cBAD F | 4 | −0.33 | −0.40 | 4/6 | kraken0 / kraken-n10 |
| DIVA CSG18 lines | polygon pixel IoU | cBAD F | 4 | 0.67 | 0.80 | 1/6 | kraken-nall / kraken-n10 |
| DIVA CSG863 lines | polygon pixel IoU | cBAD F | 4 | 1.00 | 1.00 | 0/6 | kraken-nall / kraken-nall |
| Muharaf | polygon pixel IoU | cBAD F (same pages) | 9 | 0.06 | −0.05 | 17/36 | unet-k5 / kraken-ft-k1 |
| AraMS-28k (53 polygon pages) | polygon pixel IoU | cBAD F (same pages) | 9 | 0.22 | 0.20 | 14/36 | kraken-ft-k1 / kraken-ft-k1 |
| VML-AHTE | polygon pixel IoU | cBAD F | 9 | 0.00 | −0.35 | 18/36 | unetpp-cc-k5 / kraken-ft-k5 |
| BADAM (no GT polygons) | baseline pixel coverage | cBAD F | 9 | 0.94 | 0.98 | 1/36 | kraken-ft-k3 / kraken-ft-k3 |

Same geometry, only the granularity changes:

| dataset | baselines: coverage F vs cBAD F (tau, configs) | polygons: pixel IoU vs FEST line IoU (tau, configs) |
| --- | --- | --- |
| Muharaf | 0.94 | 0.39 |
| AraMS-28k | 1.00 | 0.37 |
| VML-AHTE | 1.00 | 0.94 |
| BADAM | 0.94 | — |
| DIVA CB55 / CSG18 / CSG863 lines | 1.00 / 1.00 / 0.67 | undefined: line IoU is 0 for every run |

With the five E-B3-06 zero-shot models added (14 items) the polygon-pixel vs cBAD tau is −0.08 (Muharaf),
0.52 (AraMS), −0.21 (VML-AHTE), the baseline pair 0.89 / 0.96 / 0.74 / 0.78 (BADAM).

## Findings

1. **For text lines on the Arabic pages the two views do not rank the same methods.** Polygon pixel IoU puts
   the pixel models first (U-Net k5 on Muharaf, UNet++-cc k5 on VML-AHTE); cBAD puts kraken fine-tuning first
   (and, with zero-shot added, paddle/paddle-quad). Kendall tau is about zero on Muharaf (0.06) and VML-AHTE
   (0.00), 0.22 on AraMS; half the pairs swap. Example, VML-AHTE: UNet++-cc k5 has pixel IoU 0.752 vs
   kraken-ft k5 0.683, but cBAD F 0.569 vs 0.895.
2. **Why: merged lines.** In the discordant pairs the item the pixel view prefers has more merges in 18/18
   (VML-AHTE), 14/14 (AraMS) and 16/17 (Muharaf) of the config pairs, and 141/142, 100/110, 166/186 of the run
   pairs. The pixel models glue neighbouring lines into blobs: VML-AHTE U-Net/UNet++ ≈ 22 merges per 100 GT
   lines and 0.5 predicted lines per GT line; AraMS UNet++-cc k3 7.7 merges per 100 and 0.41 predicted lines
   per GT line, with pixel IoU 0.744 but cBAD F 0.18. A blob covering two lines still scores its pixels; it
   yields one baseline for two GT lines, which cBAD counts as a miss.
3. **It is the geometry (filled polygons vs thin baselines), not the object matching, that splits the views.**
   A pixel-level baseline metric with no line identity (baseline coverage) ranks the methods almost exactly
   like cBAD: tau 0.94–1.00 on all four Arabic datasets and on two of three DIVA manuscripts. Holding the
   polygon geometry fixed, pixel IoU vs FEST line IoU agrees only partly (0.37–0.39 on Muharaf/AraMS, 0.94 on
   VML-AHTE), because line IoU also punishes merges but is near zero for most pixel-model runs (AraMS U-Net
   line IoU ≤ 0.003), so its order among them is noise. The few baseline-pair swaps go the other way: the
   pixel-preferred item has *more* predicted lines per GT line (BADAM 29/34 run pairs, VML-AHTE 23/23):
   duplicate or broken baselines that lie on the ink cost nothing in coverage but lower cBAD precision.
4. **Regions on DIVA-HisDB mostly agree.** Official mean IU vs region F1@0.5: tau 1.00 / 0.87 / 0.87 on
   configs, 0.82 / 0.64 / 0.69 on runs. U-Net is above kraken under both views (region F1 0.21–0.73 vs
   0.08–0.34; kraken matches no region at IoU 0.75), with one exception: on CSG863 the 3-page U-Net (mean IU
   0.765 vs 0.600) ties with kraken-n10 on region F1 (0.209 vs 0.212). The other swaps are within one method
   between close sizes or seeds, and the pixel-preferred run then has more splits (CSG863 7/7 run pairs, CSG18 7/8): the
   U-Net fragments regions (CSG863 n3: 39 splits per 100 GT regions, 3 predicted regions per GT region), which
   costs object F1 but few pixels. Only top-1 change: CSG18, unet-n10 by mean IU (0.897 vs 0.885), unet-nall
   by region F1 (0.726 vs 0.691). Note that DIVA "regions" are per-class connected components of the GT
   (e.g. 26 main-text components on one CSG18 page), close to line or block level, not page-level zones.
5. **Polygon pixel IoU for DIVA lines measures the polygon convention.** kraken's line boundaries are generous
   bands; the DIVA GT line polygons are tight around the ink. Pixel IoU stays at 0.29–0.43 for every run, FEST
   line IoU is 0 for all 18 runs, and on CB55 pixel IoU even ranks the untrained default model first while cBAD
   ranks it last of four (tau −0.33). Baseline metrics (coverage, cBAD) agree with each other there.

Practical reading: report a baseline or object metric next to pixel IoU whenever methods produce different
output types (blobs vs polylines); a pixel IoU gap between a pixel model and kraken says little about
line detection quality. For DIVA region segmentation the official mean IU is a fair proxy for the object view
at the method level, but not for small differences between sizes or seeds.

## Limits

* Few-shot seeds differ by more than many configs (e.g. Muharaf kraken-ft k1/k3/k5 are within 0.01 cBAD);
  swaps between such items say little. `swaps.csv` has the margins.
* AraMS polygon metrics rest on 53 pages, VML-AHTE on 10, DIVA on 10 per manuscript.
* BADAM has no GT polygons: only the baseline pair exists there.
* DIVA region matching uses connected components ≥ 400 px; touching GT polygons of the same class merge into
  one component (as in E-B7-04's polygon tracing).
* Kendall tau on 4–6 items has wide uncertainty (p-values in `rank_comparison.csv`).
