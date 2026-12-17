# E-B0-01: classical page segmentation on the probe set

**Question:** what do XY-cut, RLSA, Docstrum, Voronoi and whitespace analysis produce on the same 60 pages?

Row `E-B0-01` in `resources/experiments.csv`. Five reference implementations, written for this experiment, run on the 60 probe pages (`probe/`). The probe set has **no ground truth**, so the output is a set of overlays and counts to look at, not scores. E-B0-02 scores the same code on PRImA. CPU only; no GPU would help (every method is a sequence of small, branching steps).

## Run

```bash
export KB_ROOT=... DATA_ROOT=...
JOBS=8 bash run.sh          # python3 with numpy, scipy, opencv-python; about 15 minutes on the loaded DGX
python test_methods.py      # known-answer checks alone, a few seconds
```

Outputs go to `$DATA_ROOT/_work/E-B0-01/full/<setting>/<method>/<page>.json` and `.xml` (PAGE 2019, one `TextRegion` per region, `TextLine`s for Docstrum), overlays to `.../<setting>/overlays/`. The run folder gets tables, per-page CSVs and six example sheets.

## Files

| File | What it does |
| --- | --- |
| `common.py` | Shared preprocessing (binarisation, components, scale), region helpers, JSON and PAGE XML writers |
| `xycut.py`, `rlsa.py`, `docstrum.py`, `voronoi.py`, `whitespace.py` | One method each: `segment(page) -> (regions, lines, info)`, settings in `PARAMS` |
| `run_all.py` | Runs methods over a folder of pages, one process per page, time limit per method, restartable |
| `draw.py` | Overlays and side-by-side sheets |
| `test_methods.py` | Known-answer checks: helpers, and every method on a made-up two-column page |
| `summarize.py` | Tables, metrics.json and examples for the run folder |

## Shared preprocessing (`common.py`)

Every method gets the same binary image and the same scale estimate, so differences come from the methods.

- **Binarisation:** Sauvola (k = 0.2, R = 128, window 2 % of the longer page side, at least 15 px), plus a global ceiling: pixels lighter than 95 % of the page's 99th-percentile grey stay white. Checked by eye on three hard pages (stained gazette, faint handwriting, cursive invoice).
- **Components:** 8-connected; components under 4 px are specks and dropped (IPOL's default border length N = 4 is the closest published value).
- **Scale h**, the typical character height: the median of component heights weighted by the square root of their area, over components no taller than 5 % of the page. An unweighted mode or median gave 5 to 7 px on handwriting, where dots and broken strokes outnumber letters; the weighted median gives word heights there (about 30 px on the Newton page, 84 px on the large hand of the food notebook, both checked by eye) and the same 12 to 18 px as before on printed pages. **Every size threshold below is a multiple of h.** This is our choice: the papers give pixel values for one resolution, and the probe pages range from 960 to 3000 px wide.
- **Small regions:** any region whose longer side is under 0.5 h is dropped, for every method alike (counted in the outputs).
- **Two settings.** `raw`: as above. `noframe`: also drops components that span at least half the page in both directions while inking less than 15 % of their box: printed frames, drawing borders, page edges of photographed sheets. Real pipelines remove these first; the methods themselves do not, and on framed pages one such component swallows the page.

## Methods

Each was written from the original method as described below. Only the Voronoi method's paper, through its 2026 IPOL re-implementation, was read in full for this experiment; the other papers are not open and were not read, so their factors are our reading and marked UNVERIFIED. No code from other implementations was used. The legacy cards (`legacy/library/topics/02_layout_analysis/methods/`) were hints only (HANDOVER rule 7.11).

### XY-cut (`xycut.py`)

Recursive X-Y cut on component boxes (Nagy and Seth 1984; the box-projection form of Ha, Phillips and Haralick 1995). In each zone, the component boxes are projected on both axes; the widest empty gap, in either direction, is cut if it is at least 1.2 h wide (vertical cut) or 1.5 h high (horizontal cut); when both qualify, the larger gap relative to its threshold wins. Zones with no such gap are blocks; the order of the leaves is the method's reading order (top before bottom, left before right), stored as `order`.

The horizontal limit was first 1.0 h; on the 5 development pages it cut every line of report-07 (wide line spacing) and was raised to 1.5 h. Values UNVERIFIED against the 1995 paper.

### RLSA (`rlsa.py`)

Run-length smoothing (Wong, Casey and Wahl 1982): white runs no longer than C_h between ink pixels of a row are filled; the same for columns with C_v; the two results are ANDed; a second row smoothing with C_a; each connected component of the result is a block. C_h = 300, C_v = 500, C_a = 30 px at 240 dpi as widely quoted (paper not read: UNVERIFIED), converted to 17.1 h, 28.6 h and 1.7 h by taking h = 17.5 px at 240 dpi (the probe-set papers, mostly 10 pt type at 200 dpi, give h = 14 to 15 px). Runs touching the page edge are not filled. The 1982 block classification (text, picture, rule) is not done.

### Docstrum (`docstrum.py`)

O'Gorman 1993. Components taller than 3 h or wider than 15 h are set aside as regions of kind `large`. For the rest: the 5 nearest neighbours of each centroid; the skew is the peak of the neighbour-angle histogram; within-line spacing d_w and between-line spacing d_b are the peaks of the distance histograms of pairs within 30 degrees of the skew and of its perpendicular. Text lines are the transitive closure of along-line pairs closer than 3 d_w, with a least-squares fit through their centroids. Lines join into blocks when their directions differ by under 30 degrees, they are less than 1.3 d_b apart perpendicular to the lines, and they overlap along the line direction or their ends are less than 3 d_w apart. k = 5 and the 30 degree sectors follow O'Gorman as usually described; the factors 3, 1.3 and 3 are UNVERIFIED.

### Voronoi (`voronoi.py`)

Area Voronoi diagram (Kise, Sato and Iwata 1998), exactly as specified in Gardella and Ramirez, IPOL 2026 (sections 3.2 to 3.7, algorithms 2 to 7), which was read for this experiment:

- border points of each component (ink minus its 3x3 erosion); all are kept (rho = 1, which IPOL reports as often better), unless a page has more than 400,000, when a fixed-seed random share is kept (recorded per page as `rho_used`);
- the point Voronoi diagram, used through its dual: Delaunay edges between points of different components are the ridges of the area Voronoi diagram;
- per pair of neighbouring components, D = shortest such edge and A = ratio of their areas;
- histogram of D (1 px bins, mean over 2w+1 = 5 bins), the two largest peaks v1 < v2, T1 = v1, T2 = the first T > v2 where the histogram falls to 0.34 of its value at v2 (linear interpolation);
- a ridge is deleted, joining its two components, when D < T1 or D / T2 + A / 40 < 1.

Regions are the groups of components joined by deleted ridges. IPOL instead removes, repeatedly, ridges with a free end (the loop condition) and keeps the closed boundaries. A ridge with a free end cannot separate the components on its two sides, which are joined around that end, so in our reading both give the same groups; this was not checked against IPOL's code. Region outlines are convex hulls of the members' boxes, not the Voronoi boundaries.

### Whitespace analysis (`whitespace.py`)

Breuel 2002. Maximal empty rectangles among the component boxes, inside the box around all ink, found by branch and bound: the bound with the largest area is taken from a queue; if no obstacle lies inside it, it is a whitespace rectangle and becomes an obstacle itself; otherwise the obstacle nearest its centre splits it into four. Only rectangles that can separate layout parts are kept: gutters at least 1.2 h wide and 6 h high, gaps at least 1.5 h high and 8 h wide (our values; the paper gives the algorithm, not these limits; the gap height was raised from 1.0 h with XY-cut's). Search stops after 400 rectangles or 400,000 queue steps. Blocks are the components in each connected part of the search area outside the kept rectangles. Breuel's later steps (constrained line finding, reading order) are not part of this experiment.

## Results (2026-12-17)

600 page-method runs, none failed, 14 minutes with 8 processes. Full notes: `runs/20261217-experimenter-classical-segmentation-probe/notes.md`; tables: `table.md`; six side-by-side sheets: `examples/`.

| Method (`noframe`) | Regions per page, median (min to max) | Pages with one region | Seconds per page, median (max) |
| --- | --- | ---: | --- |
| XY-cut | 4 (1 to 114) | 24 (33 in `raw`) | 0.00 (0.0) |
| RLSA | 67.5 (3 to 406) | 0 | 0.6 (2.1) |
| Docstrum | 123 (18 to 1099), 460 lines | 0 | 0.25 (2.0) |
| Voronoi | 42.5 (5 to 689) | 0 | 14.8 (41.8) |
| Whitespace | 4 (1 to 26) | 14 (29 in `raw`) | 21.8 (86.8) |

- On born-digital papers and reports, XY-cut, Voronoi and whitespace give paragraph-level blocks; RLSA and Docstrum mostly give lines.
- The top-down methods (XY-cut, whitespace) collapse to one region on almost every handwritten page and old print: any component that spans a gap (frame, rule, page edge) stops them.
- Voronoi swallows pages that have a frame or dark backdrop; Docstrum's spacing estimates fail on handwriting and Arabic script (skew read as vertical on 9 pages).
- The `noframe` filter also removes table rulings and, on two pages, parts of pictures.

## Known limits

- No ground truth: nothing here says which method is right on a page, only what each returned.
- All thresholds are multiples of one scale estimate per page. A page with two very different text sizes (titles, notes) is treated at one scale.
- No text / non-text classification: pictures, rules and drawings become regions like text does (Docstrum alone sets large components apart).
- Parameters were chosen once, from the papers where possible, and adjusted only where written above, after looking at 5 development pages (paper-02, print-07, handwriting-05, report-07, drawing-05) and 2 more for the frame filter (drawing-01, print-01). They were not tuned on the other pages.

## Sources

- Probe set: `probe/README.md`, `probe/manifest.csv` (licence and source of every page).
- Wong, K. Y., Casey, R. G., Wahl, F. M. (1982). Document analysis system. IBM Journal of Research and Development 26(6), 647-656. https://doi.org/10.1147/rd.266.0647 (not read; values as widely quoted).
- Nagy, G., Seth, S. (1984). Hierarchical representation of optically scanned documents. Proc. 7th ICPR, 347-349 (not read).
- Ha, J., Haralick, R. M., Phillips, I. T. (1995). Recursive X-Y cut using bounding boxes of connected components. Proc. 3rd ICDAR, 952-955 (not read).
- O'Gorman, L. (1993). The document spectrum for page layout analysis. IEEE TPAMI 15(11), 1162-1173. https://doi.org/10.1109/34.244677 (not read).
- Kise, K., Sato, A., Iwata, M. (1998). Segmentation of page images using the area Voronoi diagram. CVIU 70(3), 370-382. https://doi.org/10.1006/cviu.1998.0684 (not read; followed through IPOL).
- Gardella, M., Ramirez, I. (2026). Voronoi diagrams for page segmentation. Image Processing On Line 16, 113-137. https://doi.org/10.5201/ipol.2026.591 (read: low-resolution PDF, https://www.ipol.im/pub/art/2026/591/article_lr.pdf).
- Breuel, T. M. (2002). Two geometric algorithms for layout analysis. Document Analysis Systems V, LNCS 2423, 188-199. https://doi.org/10.1007/3-540-45869-7_23 (not read).
- Sauvola, J., Pietikainen, M. (2000). Adaptive document image binarization. Pattern Recognition 33(2), 225-236. https://doi.org/10.1016/S0031-3203(99)00055-2.
