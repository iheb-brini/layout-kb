# E-B1-03 Label-noise sample audit (preparation)

**Question** (resources/experiments.csv): how often do sampled annotations disagree with the dataset's own guidelines?

**Status 2026-12-17:** sample and viewer prepared by the dataset agent (CPU only). The judging was planned as manual and the owner's; on 2026-12-17 the owner asked to "run E-B1-03 too", so it was **machine-judged** by Claude agents (`machine_judge/`: rubric, per-page recorder, aggregation). Results: `runs/20261217-experimenter-b1-03-machine-judged` (r-0764 to r-0774), labelled machine-judged. The viewer below still works for an owner check of the same pages.

## What was prepared

- **200 pages per dataset, seed 0,** from the same split that E-B1-01 audited: PubLayNet validation (11,245 pages), DocBank test (50,000), DocLayNet test (4,999), M6Doc test (2,723 of 2,724; see below), D4LA test (2,224). In total 1,000 pages.
  - Sampling (`sample.py`): pages sorted by their dataset id; `numpy.random.default_rng(0).choice(n, 200, replace=False)`, sorted.
- **A static viewer** (`viewer/`): no server and no network; works when opened from disk. It records issues per box or per page in the browser and exports them as CSV in the template format.
- **Overlay JPEGs:** every page with numbered, class-labelled boxes, for use without the viewer.
- **CSV forms:**
  - `issues_template.csv`: one row per issue.
  - `pages_template.csv`: one row per page; built from the sample, so it exists only in the archive.
  - `boxes.csv`: every sampled box; archive only.

The page images are licensed (PMC OA, RVL-CDIP, M6Doc CC BY-NC-ND, and so on). They are kept only in the archive on Drive, never in the repository. The repository holds the code, the viewer and the header-only issue template.

## Where the images come from

| Dataset | Image source | Note |
| --- | --- | --- |
| PubLayNet val | local HF parquet `image` column (E-B1-01 download) | original JPEG bytes |
| DocBank test | **drawn from `DocBank_500K_txt/<page>.txt`** | Page images are out of the owner's scope ("annotations only"). The drawing puts each token's text at its box and draws `##LTFigure##`/`##LTLine##` graphics as grey boxes, with coordinates scaled from 0-1000 to the COCO page size. Checked on sample pages: the COCO boxes line up with the drawn tokens. The drawing lets you judge class and extent, not pixel tightness. |
| DocLayNet test | `$DATA_ROOT/_work/E-B8-03/doclaynet9/PNG` (E-B8-03's local copy of all 4,999 test PNGs, read only) | Fallback: stream `datasets/doclaynet/*.part-*` as in `experiments/E-B8-03/fetch.sh` and pass `DOCLAYNET_PNG`. |
| M6Doc test | Drive `datasets/M6Doc/M6Doc_test.zip`, members `M6Doc_test/test2017/<file>`: by range reads, or (`--m6doc-zip`, used on 2026-12-17 because the Drive API quota made range reads slow) from a whole local copy that is deleted afterwards | The full release `M6Doc.zip` is **encrypted** (ZipCrypto; the password comes from the authors with the licence). `M6Doc_test.zip` holds 2,723 of the 2,724 test images; `0202_0000_0016.jpg` is missing, so the pool is 2,723 pages. |
| D4LA test | Drive `datasets/D4LA/D4LA.zip`, members `D4LA/test_images/<file>`: by range reads, or from a local copy (`--d4la-zip`, used on 2026-12-17) | |

## How the owner judges

1. Get the archive from Drive `experiments/E-B1-03/E-B1-03-sample.tar.zst` (753,572,466 B, md5 `320a6fad287a281500c097aebdf474d3`, https://drive.google.com/file/d/1FqkcR85o8ljtB8rVaUGkQXKw2vnETnAd/view; 2,013 files) and unpack it: `zstd -dc E-B1-03-sample.tar.zst | tar -xf -`. This gives a folder `E-B1-03/`.
2. Open `E-B1-03/index.html` in a browser.
3. Pick a dataset and step through the pages with the arrow keys.
   - Click a box, then press 1-9 for the issue type. For `wrong_class` (1), pick the correct class and press "Add issue".
   - "Missing box" records an issue that has no box.
   - Tick "Page reviewed" for clean pages.
4. Progress is saved in the browser. "Export CSV" downloads `issues.csv` and `pages.csv`; "Import CSV" restores an exported `issues.csv`.

The issue types, and the guideline to judge each dataset against, are in `HOWTO.txt` (copied into the archive):

| Key | Issue type |
| --- | --- |
| 1 | `wrong_class` |
| 2 | `loose_box` |
| 3 | `cut_box` |
| 4 | `missing_box` |
| 5 | `spurious_box` |
| 6 | `should_split` |
| 7 | `should_merge` |
| 8 | `duplicate` |
| 9 | `other` |

Suggested outcome per dataset:
- the share of pages with at least one issue;
- issues per 100 boxes, by type;
- 95 % Wilson intervals (200 pages gives about ±7 points at 50 %).

## Files

| File | Purpose |
| --- | --- |
| `sample.py` | draws the sample, fetches or draws the images, writes `data/*.js`, overlays and CSVs |
| `viewer/index.html`, `viewer/viewer.js`, `viewer/viewer.css` | the viewer, copied into the sample folder |
| `issues_template.csv` | header of the issue form (`dataset, rank, page_id, box_no, ann_id, class, issue_type, correct_class, note`) |
| `HOWTO.txt` | instructions and issue types, copied into the sample folder |
| `run.sh` | runs `sample.py`, archives the folder (zstd, verified by file count), uploads it to Drive `experiments/E-B1-03/` |

Run: `DATA_ROOT=... bash experiments/E-B1-03/run.sh`. It needs E-B1-01 to have run first, because it reads `$DATA_ROOT/_work/E-B1-01/pages/*.json`.
