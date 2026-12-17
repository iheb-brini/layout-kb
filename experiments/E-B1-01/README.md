# E-B1-01: download, convert and audit the B1 datasets

**Question** (resources/experiments.csv): pages per split, instances per class, leakage and empty boxes for each dataset. Datasets: PubLayNet, DocBank, DocLayNet, M6Doc, D4LA.

**Scope** (owner, 2026-12-17: "smaller parts only"):
- PubLayNet: the validation split only.
- DocBank: annotations without images.
- DocLayNet, M6Doc and D4LA are already on Drive. They are audited from their COCO json only: the json members are streamed and no image is unpacked.

CPU and network only.

Run folder: `runs/20261217-experimenter-b1-dataset-audit/` (`table.md` holds all tables).

## Run

```bash
export DATA_ROOT=... KB_ROOT=...
bash setup.sh   # venv $DATA_ROOT/_envs/e-b1-01 (numpy, pillow, pyarrow); PubLayNet val + DocBank annotations, sha256-checked
bash run.sh     # extract -> audit -> leakage -> report; about 10 minutes, most of it Drive reads
```

`run.sh` reads `datasets/doclaynet/E-B2-04-doclaynet-raw.tar.zst.part-00`, `datasets/M6Doc/M6Doc_test.zip`, `datasets/M6Doc/M6Doc.zip` (central directory only) and `datasets/D4LA/D4LA.zip` through the rclone remote `gdrive:`.

Uploading the raw downloads and the outputs (done 2026-12-17; md5 compared with `rclone lsf --format psh --hash MD5`):

```bash
R="rclone --drive-root-folder-id 1m1zdWdA8FZT_UfmqJBpGPvaUM-2_50SO --drive-chunk-size 8M --tpslimit 1 --transfers 1 --low-level-retries 200"
$R copy $DATA_ROOT/publaynet/raw gdrive:datasets/PubLayNet --include '*.parquet'   # files unchanged as downloaded
$R copy $DATA_ROOT/docbank/raw   gdrive:datasets/DocBank   --include '*.zip'
$R copy $DATA_ROOT/_archives/E-B1-01-outputs.tar.zst gdrive:experiments/E-B1-01/   # tar of $DATA_ROOT/_work/E-B1-01 (pages/, audit/, logs/)
```

`--drive-chunk-size 256M` stalled on 2026-12-17: Drive refused the last chunk with quota (403) errors and rclone resent it again and again. 8M chunks went through.

## Data

| Dataset | Split audited | Read from | Licence (where read) |
| --- | --- | --- | --- |
| PubLayNet | validation, 11,245 pages | HF `creative-graphic-design/PubLayNet` @ `4bfc1ae3`, `data/validation-*.parquet`, 3,440,885,401 B. IBM's tarballs are dead | Annotations CDLA-Permissive-1.0; images under the PMC OA terms ([LICENSE.md](https://github.com/ibm-aur-nlp/PubLayNet/blob/a9a8113e2336612e33eb4e49113e03137dd817af/LICENSE.md)) |
| DocBank | test, 50,000 pages | HF `liminghao1630/DocBank` @ `783cc735`, `MSCOCO_Format_Annotation.zip` (`500K_test.json`; train and valid for counts and leakage) + `DocBank_500K_txt.zip` (E-B1-03 only) | Apache-2.0 ([README](https://github.com/doc-analysis/DocBank/blob/7078c6e62a88898416893761563344ecce0a62aa/README.md) news, HF card). The COCO json still declares CC BY-NC-ND 4.0, and the README says "Please DO NOT re-distribute our data" |
| DocLayNet | test, 4,999 pages | Drive `datasets/doclaynet/…part-00`: the first tar member, `doclaynet/raw/COCO/test.json`, sha256 `37ccce8c…4fe1` (= E-B8-03's copy) | CDLA-Permissive-1.0 (`cards/datasets/canonical-doclaynet.md`) |
| M6Doc | test, 2,724 pages | Drive `datasets/M6Doc/M6Doc_test.zip`: member `M6Doc_test/instances_test2017.json` (range reads) | CC BY-NC-ND 4.0 (`resources/drive_catalog.yaml`, M6Doc README) |
| D4LA | test, 2,224 pages | Drive `datasets/D4LA/D4LA.zip`: member `D4LA/json/test.json` (range reads) | Apache-2.0 (`cards/datasets/d4la.md`) |

## Method

1. `extract.py` writes one common file per dataset: pages with `[x, y, w, h, class, ann_id]` boxes, taken as stored.
2. `audit.py` counts:
   - pages, boxes, classes, boxes per page, box area relative to the page, empty pages;
   - degenerate boxes (w or h < 1 px) and out-of-page boxes (an edge > 1 px outside);
   - duplicates (same class, IoU > 0.95);
   - different-class pairs with IoU > 0.5, and pairs where one box lies > 90 % inside the other.
3. `leakage.py` counts test pages whose file name, or source document, also appears in another split. Source document: DocBank arXiv id + TeX name; DocLayNet `doc_name`.
4. `report.py` writes `table.md` and `metrics.json`, including the class-overlap table.
   - PubLayNet and DocBank mappings: `publaynet_to_doclaynet.json`, `docbank_to_doclaynet.json`, new here.
   - M6Doc and D4LA mappings: `../E-B2-03/m6doc_to_doclaynet.json`, `../E-B2-03/d4la_to_doclaynet.json`, unchanged.
5. `drivezip.py` holds the Drive reads: zip range reads (as in `scripts/drive_catalog.py`) and the first members of a tar.zst stream.

## Results (2026-12-17)

| Dataset | Pages | Boxes | Classes | Boxes/page (mean) | Empty pages | Degenerate | Out of page | Duplicates | Diff.-class IoU>0.5 | Test pages from documents also in train |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PubLayNet val | 11,245 | 120,761 | 5 | 10.7 | 0 | 26 | 0 | 0 | 0 | not checked |
| DocBank test | 50,000 | 673,303 | 13 | 13.5 | 18 | 2,686 | 0 | 0 | 457 | **43,994 (88.0 %)** |
| DocLayNet test | 4,999 | 66,531 | 11 | 13.3 | 5 | 0 | 18 | 0 | 0 | 0 |
| M6Doc test | 2,724 | 70,866 | 74 (+ unused `_background_`) | 26.0 | 0 | 0 | 0 | 2 | 89 | not checked (encrypted) |
| D4LA test | 2,224 | 29,524 | 27 | 13.3 | 0 | 0 | 0 | 0 | 0 | 0 |

### Findings

1. **DocBank's splits are by page, not by paper.** 88 % of the test pages come from a paper that also has pages in train. A DocBank test score is not a score on unseen documents. DocLayNet (split by `doc_name`) and D4LA have no shared file names or documents.
2. **DocBank has the most box defects:**
   - 2,686 boxes (0.4 %) are zero-width or zero-height lines, mostly `paragraph`;
   - 18 pages have no box at all;
   - 109,201 `paragraph` boxes lie inside `figure` boxes, because text inside figures (axis labels, legends) is labelled paragraph.
   A detector trained on it learns text-in-figure as paragraphs.
3. **DocBank has the smallest boxes:**
   - 39 % of its boxes cover under 0.1 % of the page; the next highest is M6Doc at 17.5 %, the others 1.4-8.4 %;
   - the median shorter side is 18 px, against 28-64 px elsewhere (on about 1000-px-high pages).
4. **The three manual sets have no structural errors.**
   - DocLayNet: 18 Picture boxes stick out of the page by 1.1-2.5 px, and 5 test pages are empty.
   - M6Doc: 2 near-duplicates.
   - D4LA: none.
   - Their different-class overlaps are by design: M6Doc formulas inside paragraphs (3,906), D4LA numbers inside tables (30).
5. **PubLayNet (automatic) is clean except for 26 flat boxes** (22 tables, 4 figures, height 0-0.5 px). Its 5 classes fold DocLayNet's Caption, Footnote and Text into `text`, and Title and Section-header into `title`. Headers, footers and formulas are not labelled.
6. **Class overlap** (`table.md` section 5): the label sets reach different numbers of the 11 DocLayNet classes.
   - PubLayNet: 5. DocBank: 9 (no Footnote, no Page-header). D4LA: 10 (no Footnote). M6Doc: all 11.
   - Without a counterpart: 11.2 % of M6Doc boxes (question numbers, underscores, `section`, brackets…) and 13.0 % of D4LA boxes (RegionKV, RegionList).
   - `list` means a whole list in PubLayNet, DocBank and M6Doc, but one item in DocLayNet and D4LA's ListText.
7. **Licences:**
   - DocBank's COCO json still carries CC BY-NC-ND 4.0, although the README moved to Apache-2.0, and it asks for no re-distribution. Keep it private.
   - M6Doc is CC BY-NC-ND, and its full release is password-protected.
   - PubLayNet images follow the PMC OA terms.
8. **DocBank counts check out against the README.** Pages per class in test equal the README's test row except paragraph (49,761 vs 49,762).

## Limits

- PubLayNet leakage was not checked, because the train split is out of scope. M6Doc leakage was not checked, because the train/val json are only in the encrypted `M6Doc.zip`.
- The audit finds structural defects only. Whether a box has the right class or extent is E-B1-03's manual check.
- DocLayNet `doc_name` is the source PDF. Near-duplicate documents under different names would not be found.
- The degenerate and out-of-page thresholds (1 px) and the overlap thresholds are our choice.
