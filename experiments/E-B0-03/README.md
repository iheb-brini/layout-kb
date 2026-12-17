# E-B0-03: layout stage of open OCR engines on the probe set

**Question:** what do the page segmentation stages of Tesseract, OCRopus and Gamera return on the 60 probe pages, and how does that compare with E-B0-01's classical methods (region counts, one-region collapse, time per page)?

Row `E-B0-03` in `resources/experiments.csv`. The probe set (`probe/`) has **no ground truth**: the outputs are counts, overlays and agreement between methods, not scores. CPU only, at most 7 processes with one thread each.

## Run

```bash
export KB_ROOT=... DATA_ROOT=...
bash setup.sh            # environments under $DATA_ROOT/_envs/e-b0-03 (about 3 GB, 15 to 20 minutes: Gamera and Python 2.7 compile)
JOBS=7 bash run.sh       # about 10 minutes on the loaded DGX (ocropy is half of it)
```

Outputs go to `$DATA_ROOT/_work/E-B0-03/full/<engine>/<page>.json` and `.xml` (PAGE 2019), Tesseract's TSV as `<page>.tsv`, overlays to `.../overlays/`. The run folder `runs/20261217-experimenter-ocr-engine-layout-probe/` gets the tables, per-page CSV and six example sheets. JSON fields follow E-B0-01 (`regions` with `kind`, `bbox`, `polygon`; `lines` with `region`; `seconds`; `h`; `extra`).

## Engines and what ran

| Engine id | Software | What is called | Output |
| --- | --- | --- | --- |
| `tesseract-psm1`, `tesseract-psm3` | Tesseract 5.5.4 (leptonica 1.87.0) bundled in the tesserocr 2.13.0 wheel; model `eng` and `osd` from tessdata_fast commit 87416418 | `PyTessBaseAPI(psm=AUTO_OSD / AUTO)`, `AnalyseLayout()` (timed: the layout stage alone), then `Recognize()` + `GetTSVText()` (the `tesseract IMG out tsv` output, saved; timed apart) | blocks with Tesseract's PolyBlockType (text, heading, caption, table, image, horizontal / vertical line...), text lines; paragraph counts from the TSV |
| `ocropy-default`, `ocropy-nocheck` | OCRopus `ocropy`, last commit fe78a04 (2020-12-03), on CPython 2.7.18 built from source | `ocropus-nlbin` (defaults), then `ocropus-gpageseg` as shipped, and with `-n --minscale 1 --maxlines 100000` (page checks off) | text lines only (from `0001.pseg.png`); no blocks |
| `kraken-legacy` | kraken 7.3 (torch 2.14 CPU) | `kraken.binarization.nlbin()` + `kraken.pageseg.segment()`, defaults: kraken's Python 3 port of ocropus-nlbin / gpageseg | text lines only |
| `gamera-xycut`, `gamera-rlsa`, `gamera-bbox`, `gamera-kise` | Gamera 4.1.0 (PyPI sdist, compiled here) | `to_onebit()` (Otsu), then `projection_cutting()`, `runlength_smearing()`, `bbox_merging()`, `kise_block_extraction()`, all with their defaults | segments (bounding boxes); no lines |

**Install routes, all without root:**

- Tesseract: no system binary (`which tesseract` empty, no sudo). The tesserocr wheel ships libtesseract, so `pip install tesserocr` is enough; the API gives the same layout, TSV and hOCR as the CLI.
- OCRopus: `ocropy` is Python 2 only (implicit relative imports, `scipy.misc.imsave`; it fails at import under Python 3). CPython 2.7.18 was compiled into `$DATA_ROOT/_envs` (about 5 minutes; no `_ssl`, which is not needed), and the last Python 2.7 wheels (numpy 1.16.6, scipy 1.2.3, matplotlib 2.2.5, Pillow 6.2.2, lxml 4.9.2) were fetched by the Python 3 pip and installed offline. It then runs unchanged. kraken's legacy segmenter is the maintained Python 3 port of the same code and was run next to it.
- Gamera: Gamera 4 supports Python 3 and builds from the PyPI sdist with `--no-build-isolation` and setuptools < 70 (5 minutes). Without libpng / libtiff headers it cannot read image files, so pages go in through `numpy_io.from_numpy`. **One patch:** `kise_block_extraction` fails under Python 3 as shipped (`distances[len(distances) / 20: ...]`, a float slice index, a Python 2 leftover); `setup.sh` changes the two `/` to `//` on that line, nothing else.

## Shared post-processing (`finish.py`)

So that counts compare with E-B0-01: the page scale h is computed with E-B0-01's own code (`common.load_page`, `raw` setting); regions whose longer side is under 0.5 h are dropped for every engine (E-B0-01's `MIN_REGION_SIDE_H`), and lines are re-pointed. Lines are not filtered. PAGE XML: Tesseract's block types map to `TextRegion` (with `type` paragraph / heading / caption / floating), `TableRegion`, `ImageRegion`, `SeparatorRegion`, `MathsRegion`, `NoiseRegion`; a non-text block that holds text lines (Tesseract tables) is written as a `TextRegion type="other"` so its `TextLine`s stay valid; the engine type is kept in `custom`. Engines without blocks get one `TextRegion` per line.

## Files

| File | What it does |
| --- | --- |
| `setup.sh` | Builds the four environments (see above), pins versions, checks the tessdata and Python 2.7 checksums |
| `tess_layout.py` | Tesseract layout stage (+ TSV) per page, PSM 1 or 3 |
| `ocropy_layout.py` | Drives the Python 2.7 ocropy CLI from Python 3, reads the line labels back from `pseg.png` |
| `kraken_layout.py` | kraken legacy nlbin + segment |
| `gamera_layout.py` | Gamera's four page segmentation plugins |
| `finish.py` | Shared size filter, PAGE XML, `summary.csv` |
| `summarize.py` | Tables, metrics.json, agreement with E-B0-01, example sheets |
| `run.sh` | All of the above; overlays with E-B0-01's `draw.py`; E-B0-01's XY-cut and Voronoi re-run on the six example pages for the sheets |

## Results (2026-12-17)

Full tables: `runs/20261217-experimenter-ocr-engine-layout-probe/table.md`; notes: `notes.md` there.

| Engine | Pages run | Regions per page, median (min to max) | Collapsed (one region) | Page swallowed (one box over 80 % of the page) | Lines per page, median | s / page, median (max) |
| --- | ---: | --- | ---: | ---: | ---: | --- |
| Tesseract PSM 3 | 60 | 33.5 (2 to 390); text blocks 18 | 0 | 11 (image blocks) | 51.5 | 0.42 (5.3) |
| Tesseract PSM 1 | 60 | 33.5 (2 to 390) | 0 | 11 | 51.5 | 0.68 (5.3) |
| ocropy, as shipped | 33 (27 refused) | - | - | - | 71 | 3.9 (14.9) + nlbin 8.2 |
| ocropy, checks off | 60 | - | - | - | 84 | 7.2 (83.7) + nlbin 8.2 |
| kraken legacy | 55 (5 refused) | - | - | - | 79 | 3.5 (26.6) + nlbin 3.3 |
| Gamera X-Y cut | 60 | 7 (1 to 211) | 15 | 28 | - | 0.03 (0.09) |
| Gamera RLSA | 60 | 104 (4 to 1771) | 0 | 19 | - | 0.08 (0.21) |
| Gamera bbox merging | 60 | 6 (1 to 441) | 23 | 25 | - | 0.19 (5.0) |
| Gamera Kise | 58 (2 failed) | 29.5 (1 to 350) | 1 | 24 | - | 1.07 (42.7) |
| *E-B0-01 XY-cut (raw)* | 60 | 1 (1 to 40) | 33 | | | 0.00 |
| *E-B0-01 Voronoi (raw)* | 60 | 41.5 (5 to 564) | 0 | | | 15.9 (39.9) |
| *E-B0-01 Docstrum (raw)* | 60 | 123 | 0 | | 460.5 | 0.19 (2.3) |

- **Tesseract** is the only engine here that labels its blocks (text, heading, caption, table, image, separator) and the only one that never collapses; on handwriting and dense drawings it calls the page an image instead (11 pages swallowed by an image or table block, 4 pages with no text line). Separators are most of its blocks (2,500 of 4,200). PSM 1 and PSM 3 differ on 5 pages only.
- **OCRopus** as shipped refuses 27 of 60 pages (mostly "too many connected components", a check sized for 300 dpi book pages). With the checks off it returns lines on every page; kraken's port gives the same line counts (Spearman 0.98, median ratio 1.00) but its version of the refusal check labels the white background instead of the ink (`morph.label(1 - binary)` after `binary` was inverted to ink = 1; ocropy labels the ink) and refuses only 5 pages, all also refused by ocropy. It has no `--minscale` or `--maxlines` refusal.
- **Gamera** gives E-B0-01-like results with its own thresholds: its X-Y cut collapses on 15 pages (E-B0-01: 33) because its column gap is 7 median component heights instead of a box-gap test; its Kise implementation crashes on two handwritten pages (only one peak in the distance histogram).

## Known limits

- No ground truth; nothing here says which engine is right on a page.
- Default settings everywhere, no tuning. Tesseract used the English model on every page (Arabic, Fraktur, Cherokee pages included); layout analysis does not use the language model, but paragraphs from the TSV come after recognition.
- Times are not like for like: Tesseract's include its own binarisation; ocropy's are whole CLI processes (interpreter start, writing line images); the others are the segmentation call alone. The machine load was 25 to 33 on 48 cores.
- Region counts mix nesting: Gamera's bbox merging and Kise return boxes that can contain other boxes; Tesseract returns separators as blocks. The "page swallowed" column is there for that reason.

## Sources

- Probe set: `probe/README.md`, `probe/manifest.csv`.
- Tesseract: https://github.com/tesseract-ocr/tesseract (Apache-2.0); tesserocr 2.13.0, https://pypi.org/project/tesserocr/ (MIT); models https://github.com/tesseract-ocr/tessdata_fast (Apache-2.0). Smith, R. (2009). Hybrid page layout analysis via tab-stop detection. ICDAR 2009, 241-245, https://doi.org/10.1109/ICDAR.2009.257 (not read).
- OCRopus: https://github.com/tmbdev/ocropy (Apache-2.0), commit fe78a044691d06f769dafa5876ad552caba36c95. Breuel, T. M. (2008). The OCRopus open source OCR system. Proc. SPIE 6815, https://doi.org/10.1117/12.783598 (not read).
- kraken 7.3: https://pypi.org/project/kraken/ (Apache-2.0), `kraken/pageseg.py` (Copyright 2015 Benjamin Kiessling, 2014 Thomas M. Breuel), read for this experiment.
- Gamera 4.1.0: https://pypi.org/project/gamera/ (GPL-2.0), `gamera/plugins/pagesegmentation.py` docstrings read for this experiment. Droettboom, M., MacMillan, K., Fujinaga, I. (2003). The Gamera framework for building custom recognition systems. Symposium on Document Image Understanding Technologies (not read).
- Python 2.7.18: https://www.python.org/ftp/python/2.7.18/Python-2.7.18.tgz (sha256 da3080e3...a814).
- E-B0-01: `experiments/E-B0-01/README.md`, `runs/20261217-experimenter-classical-segmentation-probe/`.
