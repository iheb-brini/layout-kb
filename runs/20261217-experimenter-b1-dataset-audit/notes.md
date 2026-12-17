# Notes: E-B1-01 dataset audit, 2026-12-17

Pack: `experiments/E-B1-01/` (README has the method, findings and limits). The tables are in `table.md`; the numbers, with per-class detail, are in `metrics.json`.

## What was done

- **Downloads** (owner's "smaller parts" scope):
  - PubLayNet validation: 8 parquet files, 3,440,885,401 B, from the community HF copy pinned at `4bfc1ae3`.
  - DocBank `MSCOCO_Format_Annotation.zip` + `DocBank_500K_txt.zip`: 3,376,741,712 B, HF `liminghao1630/DocBank` pinned at `783cc735`.
  - Every sha256 equals the HF LFS pin. The files were uploaded unchanged to Drive `datasets/PubLayNet/` and `datasets/DocBank/`, then deleted locally.
- **DocLayNet, M6Doc and D4LA** were read from their Drive archives without unpacking images:
  - DocLayNet: the first tar member of part-00, by streaming.
  - M6Doc and D4LA: zip range reads.
  - The DocLayNet `test.json` sha256 equals E-B8-03's copy. The D4LA and M6Doc counts equal their cards (29,524 and 70,866 boxes).
- **The audit is structural only.** Label correctness is E-B1-03, judged manually by the owner.

## Headline findings

1. DocBank test is not document-disjoint from train: 43,994 / 50,000 test pages (88.0 %) come from papers that also have pages in train, and 31.4 % from papers in valid. File names never repeat, so the split is by page. DocLayNet and D4LA show no shared documents.
2. DocBank boxes:
   - 2,686 are zero-width or zero-height (0.40 %);
   - 18 pages are empty;
   - text inside figures is labelled `paragraph`: 109,201 paragraph boxes lie inside figure boxes;
   - 39 % of boxes are under 0.1 % of the page.
3. The manual sets are clean structurally.
   - DocLayNet: 18 Picture boxes stick out by 1.1-2.5 px; 5 empty pages.
   - M6Doc: 2 near-duplicates; formulas inside paragraphs by design.
   - D4LA: nothing.
4. PubLayNet val: 26 flat table/figure boxes (height ≤ 0.5 px); otherwise clean.
5. Class overlap: DocLayNet as the pivot.
   - PubLayNet expresses 5 of 11 classes, DocBank 9, D4LA 10, M6Doc 11.
   - Boxes without a counterpart: 11.2 % for M6Doc, 13.0 % for D4LA.
   - "list" means a whole list in PubLayNet, DocBank and M6Doc, and one item in DocLayNet.
6. Licence flags:
   - DocBank: the json says CC BY-NC-ND 4.0, the README says Apache-2.0, and it asks for no re-distribution.
   - M6Doc: CC BY-NC-ND 4.0, and the full zip is encrypted (password from the authors).

## Not checked, and why

- PubLayNet leakage: the train split is out of scope.
- M6Doc leakage: `M6Doc.zip` (the only copy of the train/val json) is ZipCrypto-encrypted. `M6Doc_test.zip` is not encrypted but holds only the test set, and only 2,723 of its 2,724 images (`0202_0000_0016.jpg` is missing).

## Operational notes

- The shared rclone Google client (no own client_id in rclone.conf) hit 403 "Queries per minute" errors while other uploads ran.
- **Uploads:** with `--drive-chunk-size 256M`, the last chunk of each file was resent every ~16 s and refused, so no file finished in 30 minutes.
  - Two attempts stalled this way: first at 76 %, then, with `--tpslimit 1 --transfers 2`, at 34 %. The 6.6 GB already sent were thrown away.
  - With `--drive-chunk-size 8M --tpslimit 1 --transfers 1` (the workaround noted on 2026-12-16), each file went through in about a minute.
  - So the uploads deviate from the requested 256M chunk size. The md5 check is unaffected.
- **Range reads for E-B1-03:** one `rclone cat` per read (about 3 API calls each) was throttled as well.
  - A single `rclone serve http` process with cached folder listings did better, but still slowly.
  - In the end, D4LA.zip (1.39 GB) and M6Doc_test.zip (4.03 GB) were downloaded whole, at about 75-95 MB/s with md5 = Drive. The sampled images were read from them, and each zip was deleted right after.
- No Errno 122. Peak local use was about 7 GB (the two raw downloads) plus the sample folder.
