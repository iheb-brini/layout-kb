# E-B0-02: classical page segmentation scored on PRImA

**Question:** how well do the five classical methods of E-B0-01 (XY-cut, RLSA, Docstrum, Voronoi, whitespace analysis) find the text regions of the PRImA Layout Analysis Dataset, and which kinds of error do they make?

Row `E-B0-02` in `resources/experiments.csv`. The methods are E-B0-01's code, unchanged (`experiments/E-B0-01/`, see its README for every parameter and source), run in both of its settings (`raw`, and `noframe` where large sparse components are dropped first). CPU only.

## Data

PRImA Layout Analysis Dataset: 478 page images (TIFF, about 2200 to 2700 x 3000 to 3500 px) of contemporary documents (Clausner et al. 2011 describe the 2009 competition subset as "scanned magazine and journal pages") with PAGE XML ground truth (schema 2010-03-19, one polygon per region; 8,271 text regions, median 16 per page). Ground truth is paired with images by file name (`N.xml` or `pc-N.xml` for `N.tif`): on 30 pages `Page/@imageFilename` names an older scan file (`mp00145c.tif` ...), and image and XML sizes agree on 473 pages. On 5 they differ by at most 10 px (`gt_size_ok` = 0 in the per-page CSV): on 00000697, 00000705 and 00000768 the text regions fit the ink best with no shift; on 00000673 (image 10 px wider) the best fit is a shift of about 12 px to the right, which the scorer does not correct; 00000272's XML gives -1 for both sizes. Annotation completeness varies: the ground-truth regions hold a median 99.8 % of a page's ink, but under half of it on 8 pages (under 6 % on 00000272, 00000699, 00000826); `table.md` gives the text-view scores without those 8 pages as a sensitivity check.

**Disk:** the 478 TIFFs take 11 GB; `to_png.py` replaces each by a grayscale PNG holding exactly the array that both the methods and the scorer read (`cv2.imread(..., IMREAD_GRAYSCALE)`), checked pixel by pixel before the TIFF is deleted (1.2 GB in all). The original TIFFs stay in the zip on Drive. Downloaded by the owner on 2026-12-16 and kept on our Drive (`datasets/prima/prima-layout-analysis-dataset.zip`, catalogue id `ds-prima-layout`). Antonacopoulos, Bridson, Papadopoulos, Pletschacher (2009), "A realistic dataset for performance evaluation of document layout analysis", Proc. 10th ICDAR, 296-300, https://doi.org/10.1109/ICDAR.2009.271 (not read for this experiment).

**Licence** (`Licence.txt` in the zip): personal research only, no commercial use, no reproduction or redistribution of any part; page images must not be reproduced in any form, not even in publications. So: numbers only. No page image, crop or overlay is written to the repository, the run folder or `examples/`. The predictions (our regions, with PRImA page names and sizes) stay on our private Drive.

## Ground truth classes (decided before scoring)

The methods do not classify regions: every block of ink becomes a region, text or picture. The scorer therefore scores **text regions**, and does not count blocks that sit on non-text content for or against a method.

- **Text view (primary).** References = every `TextRegion`, whatever its `@type` (paragraph, heading, caption, header, footer, page-number, drop-capital, credit, floating, footnote, TOC-entry, other ...). All other regions (`ImageRegion`, `GraphicRegion`, `LineDrawingRegion`, `ChartRegion`, `TableRegion`, `MathsRegion`, `SeparatorRegion`, `NoiseRegion`, `FrameRegion`, ...) form a **don't-care zone** (their union minus the text regions). A predicted region with **half or more of its ink in the don't-care zone, and no significant overlap with any text region (below), is ignored**: not a match, not a false detection, not part of a merge. Every other predicted region is scored, including one on ink outside every ground-truth region (stains, margins: a false detection) and one that holds text together with a picture (a merge). *Change made before the full scoring:* the first version ignored every region with half its ink on non-text; a 10-page check showed that this ignores a whole-page region on a picture-heavy magazine page and so turns its text into misses (XY-cut missed 40 % of text regions). The rule was changed and `test_score.py` got a case for it before any full score was computed. This follows the "full text recognition" scenario of Clausner et al. (2011), where "only text regions are evaluated", without their weights. Tables and maths count as non-text here, because PRImA marks them as their own region types.
- **All-regions view (secondary, class-agnostic).** References = every region except `SeparatorRegion`, `NoiseRegion` and `FrameRegion`; those three form the don't-care zone. This asks how well the methods segment content of any kind, pictures and tables included.
- **Foreground.** All overlaps are counted in **foreground (ink) pixels**: E-B0-01's Sauvola binarisation of the page (its `raw` setting, specks under 4 px dropped). The same mask is used for every method and both settings, so the `noframe` setting is not rewarded for removing ink. Clausner et al. (2011) offer foreground-area errors as an option: "The latter has the advantage that the result is independent of the shape of the regions ... more loosely or closely wrapped". Ground-truth polygons are drawn with margins and our regions are convex hulls of component boxes, so plain area would mostly measure margins. Area IoU is reported too, for the object view only.
- Text regions with no foreground pixel cannot be scored and are left out (counted in `n_ref_empty`). Where two text regions overlap, the later one in the file owns the shared pixels (counted in `ref_overlap_px`).

## Measures (`regionscore.py`)

For page p, C[j, i] is the number of foreground pixels in predicted region j and reference region i; |P_j| and |G_i| are the regions' foreground pixel counts.

- **(a) Pixel view.** P_pix = sum over predictions of the pixels shared with their best reference / all prediction pixels; R_pix = sum over references of the pixels shared with their best prediction / all reference pixels; F1. A merge of two references costs precision, a split of one reference costs recall, and a single region for the whole page gets the share of the largest reference as precision. Also: **mIoU** = mean over references of the best foreground IoU, and **coverage** = share of reference ink inside any kept prediction. Pooled over all pages (sums first, then ratios); the per-page mean F1 is in `metrics.json`.
- **(b) Object view.** One-to-one greedy matching of predictions to references by foreground IoU >= 0.5 (an IoU of exactly 0.5 matches). Precision = matches / kept predictions, recall = matches / scored references, F1; pooled over pages. The same with plain-area IoU is reported as `obj_*_area`.
- **(c) Over- and under-segmentation.** The error types of the PRImA measure as Clausner et al. (2011, section III.B) list them: "Merge: A segmentation result region overlaps more than one ground truth region. Split: A ground truth region is overlapped by more than one segmentation result region. Miss / partial miss: A ground truth region is not or not completely overlapped by a segmentation result region. False detection: A segmentation result region overlaps no ground truth region." Their tool counts any overlap and then weights errors by area and by an evaluation profile. We count, without weights, and only **significant** overlaps, C[j, i] >= 0.1 x min(|P_j|, |G_i|), so that a hull grazing a neighbour's ink is not a merge (the 0.1 is our choice):
  - `split_refs`: references overlapped significantly by two or more predictions (over-segmentation); `split_pieces`: the predictions involved;
  - `merge_preds`: predictions overlapping two or more references significantly (under-segmentation); `merged_refs`: references involved in a merge;
  - `side_merges`: merges that join two references lying side by side (y ranges overlap, x ranges overlap by less than half the narrower width), a geometric stand-in for Clausner et al.'s non-allowable merge ("two (not subsequent) paragraphs of two different columns"), which their tool decides from the reading order;
  - `missed_refs`: references with under 10 % of their ink inside kept predictions; `false_preds`: kept predictions with no significant overlap.
  - `one_region`: pages where the method returned a single region.

`test_score.py` checks these on a made-up two-column page (perfect, collapse, one region per column, a split, ignored and empty predictions, a miss and a false detection).

The official PRImA Layout Evaluation tool (Java) was not used; our numbers are not comparable with its success rates or with the ICDAR competition tables.

## Run

```bash
export KB_ROOT=... DATA_ROOT=...
python scripts/drive_catalog.py get ds-prima-layout --dest $DATA_ROOT/prima    # 3.1 GB zip, extracted
JOBS=8 bash run.sh        # python3 with numpy, scipy, opencv
```

`run.sh` runs the methods (`run_methods.py`, E-B0-01's worker on `*.tif`), scores them (`score_prima.py`) and writes the run folder (`summarize.py`). Predictions go to `$DATA_ROOT/_work/E-B0-02/<setting>/<method>/<page>.json` and `.xml`; restartable.

## Files

| File | What it does |
| --- | --- |
| `to_png.py` | TIFF to identical grayscale PNG, to fit the home quota |
| `run_methods.py` | Runs E-B0-01's five methods on a folder of pages (TIFF or PNG) through E-B0-01's own `run_page`; waits and retries while the disk quota is full |
| `regionscore.py` | The measures above, for one page; pooling over pages. Also used by E-B0-04 |
| `test_score.py` | Known-answer checks of the measures |
| `score_prima.py` | Reads the PRImA PAGE XML, builds the two views, scores every page, setting and method |
| `summarize.py` | `metrics.json`, `table.md`, per-page CSV for the run folder |

## Results

See `runs/20261217-experimenter-classical-segmentation-prima/` (`table.md`, `notes.md`).

## Sources

- Clausner, C., Pletschacher, S., Antonacopoulos, A. (2011). Scenario driven in-depth performance evaluation of document layout analysis methods. Proc. 11th ICDAR, 1404-1408. https://doi.org/10.1109/ICDAR.2011.282. **Read** (PRImA's copy, https://www.primaresearch.org/www/assets/papers/ICDAR2011_Clausner_PerformanceEvaluation.pdf): the merge, split, miss, partial miss and false detection definitions, foreground-area errors, allowable and non-allowable merges, the "full text recognition" profile. The paper gives no overlap threshold and no formula for its success rate (a "non-linear function"), so neither is reproduced.
- Antonacopoulos, A., Pletschacher, S., Bridson, D., Papadopoulos, C. (2009). ICDAR 2009 page segmentation competition. Proc. 10th ICDAR. PRImA copy: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf (cited by Clausner et al. as the source of the PRImA measure; not read, pages and DOI not checked: UNVERIFIED).
- Antonacopoulos et al. (2009), the dataset paper above: DOI and pages checked on its bibliography record (https://bibtex.github.io/ICDAR-2009-AntonacopoulosBPP.html); the paper itself not read, so nothing here relies on it beyond the citation.
- E-B0-01 README for the methods and their sources.
