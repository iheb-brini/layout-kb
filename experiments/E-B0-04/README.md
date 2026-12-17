# E-B0-04: PDF vector text against image-based layout on born-digital pages

**Question:** on born-digital PDFs, how much of the layout can be read straight from the PDF (text with boxes, PyMuPDF's blocks, tables), how well does it line up with what image-based methods find on the rendered page, and where does it fail?

Row `E-B0-04` in `resources/experiments.csv`. CPU only.

## Data

The 26 probe pages that have a PDF (`probe/pdf/`, column `pdf` in `probe/manifest.csv`): 10 arXiv papers (CC BY or CC0), 10 US federal reports and 6 blank US federal forms (public domain in the US). Each PDF is the single source page; the probe image is that page rendered by `probe/build_probe.py` with PyMuPDF at 200 dpi (`get_pixmap(dpi=200, annots=False)`). The other 34 probe pages are scans or photographs with no PDF, so they have no text layer at all.

## Tools

- **PyMuPDF 1.28.2** (`pymupdf`, MuPDF 1.28.2; AGPL-3.0 or commercial, https://pymupdf.readthedocs.io): `page.get_text("words")`, `page.get_text("dict")` for text blocks, lines and image blocks (no sorting, so blocks come in content-stream order), `page.find_tables()` with its default "lines" strategy, `page.get_texttrace()` for render modes and unmapped characters, `page.get_drawings()`.
- **pdfplumber 0.11.10** (MIT, https://github.com/jsvine/pdfplumber, on pdfminer.six 20260107): `extract_words()`, `extract_text_lines()`, `find_tables()` with default settings ("lines" strategy for both directions). No block level.
- **Image-based layout:** the five E-B0-01 methods (XY-cut, RLSA, Docstrum, Voronoi, whitespace analysis), their code and parameters unchanged, run with E-B0-01's `run_all.py` on the same 26 probe images, in both settings (`raw`, `noframe`).

Both libraries are installed in a small venv (`$DATA_ROOT/_envs/vectortext`, with the system numpy, scipy and OpenCV); `run.sh` makes it if missing and pins the versions above. PyMuPDF prints a hint about the optional `pymupdf_layout` package; it was not used.

## Alignment

PDF coordinates are points (1/72 inch) with the origin at the top left in both libraries' word and line output (PyMuPDF converts from PDF's bottom-left origin itself; pdfplumber reports `top`/`bottom` from the top). None of the 26 pages is rotated, every mediabox starts at (0, 0) and equals the cropbox. So image pixels = points x s with s = image width / page width = 200/72 = 2.7778 (2.7779 to 2.7789 on 5 pages whose width in points times 200/72 is not a whole number of pixels, e.g. A4: 595.3 pt -> 1653.6 px, rounded to 1654). Checked three ways (`compare.py`, `alignment`):

1. rendering each PDF again at 200 dpi gives an image of exactly the probe image's size on 26 of 26 pages, phase correlation finds no shift over 0.5 px, and the mean absolute grey difference is 0.25 to 1.95 levels (JPEG);
2. x and y scales agree on every page;
3. for each PyMuPDF word, the ink found within 6 px of its box: the median left and right margins between ink and box are 0.36 and 0.38 px (ink just inside the box). Within 1 px on both sides on 19 pages; on the others neighbouring ink (dense form fields, table cells) falls into the grown box. Top and bottom margins are larger, as expected: PyMuPDF word boxes span the font's ascender to descender.

pdfplumber's boxes land in the same frame (same x coordinates); its word boxes are shorter (from the font size, not the ascender and descender), so its words are matched to PyMuPDF's by mutual centre containment, not IoU.

## Measures (`compare.py`)

- **Text layer:** characters, words, lines per library; characters by render mode (fill, stroke, invisible = OCR layers), with opacity 0, U+FFFD or no Unicode; pages with no characters (scanned-in pages).
- **Coverage of image ink by vector text.** Ink = E-B0-01's Sauvola binarisation of the probe image. *Text-like ink* = ink in connected components no taller than 3 h and no wider than 15 h (h = E-B0-01's character height estimate; the same limits as Docstrum's "large component" split), which leaves out rules, frames and most of pictures. Reported: share of text-like ink inside the union of PyMuPDF word boxes (+2 px), the same outside PyMuPDF image blocks, the share of the uncovered text-like ink that lies in image blocks, and the share of all ink inside word boxes.
- **Block agreement.** PyMuPDF's text blocks as the reference (they are what the PDF producer and PyMuPDF's grouping give, **not ground truth**), scored with E-B0-02's `regionscore.py`: pixel P / R / F1 and mIoU on ink pixels, one-to-one matches at IoU >= 0.5 (object F1), splits, merges, side-by-side merges. A predicted region with half or more of its ink outside every text block (a figure, a rule) is ignored. Also the ratio of region count to block count per page and its Spearman correlation across pages. Docstrum's text lines are scored against PyMuPDF's lines (`docstrum-lines`).
- **Reading order sanity.** PyMuPDF's lines and blocks in content-stream order (`sort=False`): *up-left jumps* (the next line starts more than 2 line heights higher and further left: a column change goes up and right, so this is the stream jumping back), and Kendall tau-b between the stream order of the text blocks and (a) a plain top-to-bottom, left-to-right sort, (b) the XY-cut reading order (`noframe`) of the region holding most of each block. No reading-order ground truth exists for the probe set: these say where the stream order and geometry disagree, not which is right.
- **Tables:** tables found by each library; agreement between them (IoU >= 0.5); pages whose manifest features mention a table and whether a table was found there; per method, regions with at least half their box inside each PyMuPDF table and regions straddling its edge.
- **Multi-column pages** (7 whose manifest features say "2 columns"): the above split by page type, and lines wider than 60 % of the page (a text line joined across the gutter).

## Run

```bash
export KB_ROOT=... DATA_ROOT=...
JOBS=8 bash run.sh        # about 4 minutes with 8 processes; needs python3 with numpy, scipy, opencv
```

Writes `$DATA_ROOT/_work/E-B0-04/{vector,classical,compare}` and the run folder `runs/<date>-experimenter-vector-text-probe/` (tables, per-page CSVs, `metrics.json`, four example overlays in `examples/` with credits).

## Files

| File | What it does |
| --- | --- |
| `extract.py` | PyMuPDF and pdfplumber output per page, in probe-image pixels |
| `compare.py` | Alignment checks, coverage, block agreement (with `experiments/E-B0-02/regionscore.py`), reading order, tables |
| `summarize.py` | `metrics.json`, `table.md` and the example overlays |
| `run.sh` | All steps, including the E-B0-01 methods on the 26 pages |

## Results

`runs/20261217-experimenter-vector-text-probe/` (`table.md`, `notes.md`).

## Sources

- PyMuPDF documentation, text extraction and `find_tables`: https://pymupdf.readthedocs.io/en/latest/ (version 1.28.2 installed from PyPI; behaviour described here was checked on the outputs, not taken from the docs).
- pdfplumber README: https://github.com/jsvine/pdfplumber (table settings defaults: "lines" strategy).
- E-B0-01 README for the image-based methods; E-B0-02 README for the region measures.
- Probe set: `probe/README.md`, `probe/manifest.csv` (licence and source of every page).
