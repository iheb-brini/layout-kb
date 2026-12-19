---
id: metric/pixel-f1
type: metric
title: "Pixel F1 (foreground-pixel best-match precision and recall of regions)"
aliases: ["pixel F1", "Pixel F1", "pix_F1", "foreground (ink) pixel F1", "pixel view F1"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/2027_icpr06PixAccRep_FsDkTmb.pdf
    where: "s1: paper/doi-10-1109-icpr-2006-934 (Shafait, Keysers, Breuel, ICPR 2006), author PDF, sha256 f3e2e7e5272dc0f81f64612bad8dfc616b6d23852737ddf3ef92008fcb81c324, 4 pages read in full 2026-12-19 (PDF pages): Abstract p. 1; Sec. 2 pp. 1-2; Sec. 3 p. 2 (pixel-correspondence graph, w_i/P, t_r, t_a)"
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2011_Clausner_PerformanceEvaluation.pdf
    where: "s2: paper/doi-10-1109-icdar-2011-282 (Clausner, Pletschacher, Antonacopoulos, ICDAR 2011), authors' copy, pp. 1404-1408 read in full 2026-12-19: Sec. I p. 1404 (pixel vs geometry comparison); Sec. III.B p. 1405 (precision, recall, F-measure); Sec. III.C p. 1406 (foreground area)"
  - url: experiments/E-B0-02/README.md
    where: "s3: repository file at commit fcd1a88 (2026-12-17): 'Text view (primary)' L19, 'Foreground' L21, empty and overlapping references L22, C[j, i] definition L26, '(a) Pixel view' L28, PRImA tool not used L39"
  - url: experiments/E-B0-02/regionscore.py
    where: "s4: repository file at commit fcd1a88: docstring L13-18; ref_labels L56-69; score_page L72-149 (C[j,i] L101, ignore rule L104-107, valid refs L116, pix_tp_p and pix_tp_r L122-123); _f1 L179-180; aggregate L183-206 (pooled pix_P, pix_R, pix_F1 L187-190, pix_F1_page_mean L197-205)"
  - url: runs/20261217-experimenter-classical-segmentation-prima
    where: "s5: our run (experiment E-B0-02): table.md 'Text view (primary)' tables (columns 'Pixel P', 'Pixel R', 'Pixel F1'), 'Ranking (text view)', 'Sensitivity: incompletely annotated pages'; metrics.json results['<setting>/<method>/text'] keys pix_F1 and pix_F1_page_mean"
  - url: results/results.csv
    where: "s6: rows with metric = metric/pixel-f1 (10 rows on 2026-12-19, all reproduced): r-0581, r-0583, r-0585, r-0587, r-0589, r-0591, r-0593, r-0595, r-0597, r-0599"
links:
  - paper/doi-10-1109-icpr-2006-934
  - paper/doi-10-1109-icdar-2011-282
  - metric/pixel-correspondence-errors
  - metric/prima-measure
  - metric/region-f1-iou50
  - metric/f-measure
  - metric/precision
  - metric/recall
  - dataset/prima-lad
  - method/xy-cut-segmentation
  - method/rlsa
  - method/docstrum
  - method/voronoi-segmentation
  - method/whitespace-analysis-breuel
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Origin

- No external paper defines this exact measure. It is this repository's own "pixel view" score, written for experiment E-B0-02. [s3] [s4]
- Its overlap count follows Shafait et al. (2006): a bipartite pixel-correspondence graph whose edge weight is "the number of foreground pixels in the intersection" of a hypothesis segment and a ground-truth segment (Sec. 3, p. 2). [s1]
- Shafait et al. define, per node, w_i / P as "the fraction of pixels overlapping with each of its corresponding nodes" (Sec. 3, p. 2); this metric credits each region with its largest such overlap. [s1] [s4]
- Shafait et al. use the graph for error counts (over-, under-segmentation, misses, false alarms), not for a precision, recall or F1 (Sec. 3, p. 2). [s1]
- Counting foreground pixels only follows Clausner et al. (2011): area-based errors "either by using the whole involved area or only the foreground area", the latter "independent of the shape of the regions" (Sec. III.C, p. 1406). [s2]
- Clausner et al. also evaluate "precision, recall and F-measure" but give no formula for them (Sec. III.B, p. 1405). [s2]
- The E-B0-02 README cites Clausner et al. (2011) for the foreground choice; it does not cite Shafait et al. [s3]

## Definition

- Inputs per page: a foreground mask (ink pixels), reference polygons G_i, predicted polygons P_j. [s4]
- C[j, i] = number of foreground pixels inside both prediction j and reference i; |P_j| and |G_i| = foreground pixels inside each region. [s3] [s4]
- Pixel precision P_pix = Σ_j max_i C[j, i] / Σ_j |P_j|, over kept predictions. [s3] [s4]
- Pixel recall R_pix = Σ_i max_j C[j, i] / Σ_i |G_i|, over references with at least one foreground pixel. [s3] [s4]
- Pixel F1 = 2 · P_pix · R_pix / (P_pix + R_pix); F1 = 0 when P_pix + R_pix = 0. [s4]
- Pooling: the four sums are added over all pages first, then P, R and F1 are computed (micro average). This pooled value is the one in results.csv. [s4] [s6]
- A per-page mean F1 (`pix_F1_page_mean`, macro average) is also computed, in metrics.json only. [s4] [s5]
- Value is a fraction from 0 to 1 in every row of results.csv. [s6]

## Conditions in E-B0-02 (all 10 rows)

- Data: all 478 PRImA Layout Analysis Dataset pages; text view: references are every `TextRegion` (8,271), whatever its subtype. [s3] [s6]
- Foreground: E-B0-01's Sauvola binarisation of the page (setting `raw`, specks under 4 px dropped), one mask shared by every method and both settings. [s3]
- Don't-care zone: all non-text regions minus the text regions. A prediction with half or more of its ink there, and no significant overlap (C[j, i] ≥ 0.1 · min(|P_j|, |G_i|)) with any text region, is ignored: it enters neither sum. [s3] [s4]
- Where two references overlap, the later one in the file owns the shared pixels; references with no foreground pixel are left out. [s3] [s4]

## Reference implementation

- `score_page` (per-page counts `pix_tp_p`, `pred_fg`, `pix_tp_r`, `ref_fg`) and `aggregate` (pooled `pix_P`, `pix_R`, `pix_F1`) in experiments/E-B0-02/regionscore.py. [s4]
- `regionscore.py` is also used by experiment E-B0-04 (PDF vector text blocks as reference). E-B0-04 has no `metric/pixel-f1` rows in results.csv. [s4] [s6]
- Not an official scorer: the PRImA Layout Evaluation tool was not used, and the README says the numbers are "not comparable" with its success rates or the ICDAR competition tables. [s3]

## Known pitfalls

- Not one-to-one. Several predictions can credit the same reference, so a split costs recall, not precision; a merge costs precision, not recall. A single whole-page region gets the share of the largest reference as precision. [s3]
- So methods that merge score high recall and low precision: on PRImA, text view, `raw`, XY-cut has pixel P 0.265, R 0.986, F1 0.418. [s5]
- Methods that split score the reverse: RLSA has pixel P 0.705, R 0.380, F1 0.494 (`raw`). [s5]
- Ranking differs from object F1: in `raw`, pixel F1 ranks RLSA second (voronoi > rlsa > docstrum > whitespace > xycut), object F1 ranks it last (voronoi > xycut > whitespace > docstrum > rlsa). [s5]
- Pooled and per-page mean values differ: RLSA `raw` pooled 0.494, per-page mean 0.396; Voronoi `raw` pooled 0.599, per-page mean 0.633. Say which one is meant. [s5]
- Background pixels never count, so loose or tight region margins do not change the score; it depends on the binarisation instead. [s2] [s3]
- The score depends on the don't-care rule. The README records that rule was changed after a 10-page check and before the full scoring. [s3]
- Incomplete ground truth lowers precision: 8 pages hold under half their ink in ground-truth regions; without them, pixel F1 rises by 0.002 to 0.008 (e.g. Voronoi `raw` 0.599 to 0.607). [s5]
- Another pixel-based measure of the same family counts errors, not F1: see `metric/pixel-correspondence-errors` (Shafait et al.). Do not compare the two. [s1]

## Which datasets use it

- PRImA Layout Analysis Dataset (`dataset/prima-lad`), text view, 10 reproduced rows. [s6]
- Setting `raw`: r-0581 (XY-cut 0.418), r-0583 (RLSA 0.494), r-0585 (Docstrum 0.492), r-0587 (Voronoi 0.599), r-0589 (whitespace 0.437). [s6]
- Setting `noframe`: r-0591 (XY-cut 0.458), r-0593 (RLSA 0.477), r-0595 (Docstrum 0.530), r-0597 (Voronoi 0.647), r-0599 (whitespace 0.473). [s6]
- No reported (paper) rows use it. [s6]

## Open questions

- Is there a document-analysis paper that defines precision and recall as best-match foreground-pixel shares of regions? None was identified for this card; the measure is cited here as the repository's own.
- "Pixel F1" is used in other work for per-class pixel labelling scores (for example DIVA-HisDB evaluation); this card did not check those definitions, so the name may clash.
- The all-regions view of E-B0-02 also reports pixel F1 (table.md), but those values are not in results.csv.
