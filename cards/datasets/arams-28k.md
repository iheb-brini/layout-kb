---
id: dataset/arams-28k
type: dataset
title: AraMS-28k
aliases: ["AraMS-28k (full annotation release)", "Archatext/AraMS-28k", "doi:10.5281/zenodo.22095333", "AraMS"]
blocks: [B3, B4, B7]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2608.26921v1
    where: "s1: arXiv PDF v1 (27 Aug 2026), 17 pages, read in full 2026-12-19: Abstract p. 1; Sec. 1 pp. 1-2; Sec. 2 and Table 1 pp. 2-3; Sec. 3.1 pp. 3-4; Sec. 3.2-3.3 pp. 4-6; Sec. 3.4 p. 6; Sec. 4 and Table 2 pp. 6-9; Sec. 5 p. 9; Table 3 and 'Supported tasks' p. 10; Sec. 7 Limitations p. 12; Data availability p. 13; Table 6 and Datasheet summary p. 15; App. C pp. 16-17, Table 7 p. 17"
  - url: https://github.com/ArchaText/AraMS-28k-Dataset/blob/6041ed249ee596349c262a52b2c1497fa35cda6d/README.md
    where: "s2: README.md at commit 6041ed2 (2026-09-01): lines 9-21 (overview, data on Hugging Face), 36-48 (statistics table), 69-85 (download and SHA-256 checksums), 114-129 (line record example), 226-230 (licence). Fetched 2026-12-19"
  - url: https://github.com/ArchaText/AraMS-28k-Dataset/blob/6041ed249ee596349c262a52b2c1497fa35cda6d/splits/splits.json
    where: "s3: splits/splits.json at commit 6041ed2, whole file (book-level train/val/test lists). Fetched 2026-12-19"
  - url: https://github.com/ArchaText/AraMS-28k-Dataset/blob/6041ed249ee596349c262a52b2c1497fa35cda6d/DATASHEET.md
    where: "s4: DATASHEET.md at commit 6041ed2: line 38 (selection), 53-55 (missing information), 58 (reading order), 60-66 (splits), 112 (timeframe), 134 (polygon-to-rectangle), 179 (no commercial use), 197-201 (licence). Fetched 2026-12-19"
  - url: https://huggingface.co/api/datasets/Archatext/AraMS-28k
    where: "s5: HF API, sha 23ef0913232cec0a0c23bde075e5e5c005acab55 (lastModified 2026-09-01): cardData.license 'cc-by-nc-sa-4.0', gated false, siblings (.gitattributes, AraMS-28k.zip, README.md, SHA256SUMS.txt, insertion_anchor_example.png). Fetched 2026-12-19; re-checked by curator L-000416 2026-12-19"
  - url: https://zenodo.org/records/22095333
    where: "s6: Zenodo record, via https://zenodo.org/api/records/22095333: doi 10.5281/zenodo.22095333, version v1.0, publication_date 2026-08-25, license cc-by-nc-sa-4.0, file AraMS-28k.zip 2,042,258,305 bytes md5 9895f9148c74fcf9604fd3be12a4f5bf. Fetched 2026-12-19"
  - url: https://api.github.com/repos/ArchaText/AraMS-28k-Dataset
    where: "s7: GitHub API repo record ('license': null) and git tree of main at 6041ed2 (no LICENSE file; top-level entries: .gitignore, DATASHEET.md, README.md, SHA256SUMS.txt, assets/, configs/, requirements.txt, schema/, scripts/, splits/). Fetched 2026-12-19"
  - url: results/results.csv
    where: "s8: rows with dataset = dataset/arams-28k, read 2026-12-19: r-0231..r-0238, r-0401..r-0403, r-0409..r-0411, r-0418..r-0420, r-0426..r-0428, r-0434..r-0436, r-0442..r-0459, r-0569, r-0794, r-0795 (44 rows, all kind = reproduced)"
  - url: runs/20261201-experimenter-reading-order-historical-layoutreader/notes.md
    where: "s9: section 'arams (gold, line)' lines 26-34 (313 pages scored) and lines 43-53 (owner approval of ACCEPT_ARAMS=1 on 2026-12-01; restore from Drive archive, 3,940 files)"
  - url: runs/20261211-experimenter-kraken-arams-zeroshot/notes.md
    where: "s10: lines 5 (split test, 314 pages), 16-19 (GT baselines derived from polygons: 0 of 6995 lines, 'dataset has none'; 261 GT pages with derived polygons)"
  - url: experiments/shared/arabic_lines/datasets.json
    where: "s11: entry slug 'arams': files[0] (HF URL pinned at 23ef0913, bytes 2042258305, sha256 376c1e19...), format ('per-book *_unified.json line records'), raw_dir"
links: [paper/arxiv-2608.26921, dataset/muharaf, method/kraken-blla, method/layoutreader, method/xy-cut, method/top-to-bottom-order, method/column-aware-order, method/doc-ufcn, method/pp-ocrv5-det, method/surya, metric/cbad-f-value, metric/line-iou, metric/line-f-measure, metric/kendall-tau, metric/reading-order-edit-distance]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A line-level dataset of historical Arabic manuscripts: 14 books, 3,043 pages, 28,600 annotated text lines (27,971 main-text, 629 margin) (Abstract, p. 1). [s1]
- 13 books are hand-copied manuscripts in Naskh, Ruq'ah and Maghrebi scripts; one (book_10) is a lithographed printed edition (Sec. 3.1, p. 3). [s1]
- Every line is labelled main or margin; margin lines with an unambiguous attachment point carry an insertion anchor, the index of the main-text line after which they are read (Sec. 1, p. 2; Sec. 4, p. 8). [s1]
- Built with the RefLAM pipeline: line segmentation by a model trained on Muharaf, multimodal-LLM OCR, alignment to independent reference transcriptions, then human review of every line (Sec. 3.2, p. 4). [s1]
- Introduced by arXiv 2608.26921 (paper/arxiv-2608.26921); data hosted on Hugging Face and archived on Zenodo (App. C.3, p. 17). [s1]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Historical Arabic manuscripts on medicine, Islamic jurisprudence, Peripatetic philosophy and theology; page images from public online manuscript repositories (e.g. alukah.net) (Sec. 3.1, p. 3); per-book subject and century (8th-16th c. CE) in Table 6, p. 15 | [s1] |
| Pages (train/val/test) | 3,043 pages in total (Table 3, p. 10). Splits are by book: train 9 books / 19,739 lines, val 2 books / 1,486 lines, test 3 books / 6,746 lines (Sec. 5, p. 9). Books: train book_27, book_10, book_12, book_16, book_17, book_19, book_20, book_24, book_21; val book_06, book_11; test book_09, book_03, book_05 (splits.json). Page counts per split are not stated; from the Table 6 rows (p. 15) the test books have 172 + 95 + 46 = 313 pages | [s1][s3] |
| Classes (exact list) | Text lines only, `line_type` = `main` or `margin` (Table 2, p. 7); margin lines with a confident `margin_anchor.line`: 189 of 629 (Sec. 4, p. 8; Table 3, p. 10) | [s1] |
| Annotation format | One JSON record per line: ids (`line_uid`, `book_id`, `page_id`, `page_image`, `line_idx`, `line_type`, `split`), `text` (`gt_raw`, `gemini_raw`, `gt_normalized`, `confidence`), `geometry` (`baseline`, `boundary_polygon`, `bounding_box` {x, y, w, h}, each nullable), `margin_anchor` (`before`, `after`, `line`, `rotation`), `review` flags (Table 2, p. 7). Paper layout: `images/{book_id}/...jpg`, `annotations/{book_id}.jsonl`, `splits/`, `schema/line_record.schema.json` (App. C.1, p. 16). No PAGE-XML or COCO file is described | [s1] |
| Licence | CC BY-NC-SA 4.0, https://creativecommons.org/licenses/by-nc-sa/4.0/ (Abstract, p. 1; README lines 226-230; HF cardData.license; Zenodo license id). Reference transcriptions may carry independent copyright where derived from a modern critical edition (Datasheet summary, p. 15) | [s1][s2][s5][s6] |
| Access | Direct: HF dataset not gated; Zenodo record public | [s5][s6] |
| Download URL(s) and size | https://huggingface.co/datasets/Archatext/AraMS-28k (AraMS-28k.zip, HF sha 23ef0913); Zenodo https://doi.org/10.5281/zenodo.22095333, AraMS-28k.zip 2,042,258,305 bytes, md5 9895f9148c74fcf9604fd3be12a4f5bf; sha256 376c1e19bf04d678f1052505e45e805dd2753ea182cb146614a546027925fa55 (README lines 82-85). Paper Table 7 gives about 2.05 GB (p. 17) | [s1][s2][s5][s6] |
| Official metric + eval script | Only for HTR: CER on main-text lines against `gt_normalized`, test split (Sec. 6, p. 10). For layout analysis and reading-order recovery the authors "define no evaluation protocol or baseline" (Sec. 5 'Supported tasks', p. 10). No eval script for layout in the repository tree | [s1][s7] |

### Composition details
- Two construction phases: page-validated (PV) 7 books, 548 pages, 11,438 main lines, every line inspected by two reviewers; line-validated (LV) 7 books, 2,495 pages, keeping only main lines with perfect alignment to the reference (Sec. 3.3, pp. 4-6). [s1]
- Only the 548 PV pages carry every line on the page; LV pages hold only the reference-verified subset of their lines, so they are not exhaustive detection ground truth (Sec. 5 'Supported tasks', p. 10). [s1]
- All 629 margin lines are in PV books; LV books have no margin lines recorded ('—' in Table 6, p. 15). [s1]
- All three test books are PV, one per hand-copied script: book_03 Maghrebi, book_05 Ruq'ah, book_09 Naskh (Sec. 5, p. 9; Table 4, p. 11). [s1]
- Average lines per page: 20.9 in PV books, 6.6 in LV books, 9.2 overall (Table 6, p. 15). [s1]
- Reading order: `line_idx` is the zero-based top-to-bottom index on the page; within a page it gives the reading order of main-text lines (Table 2, p. 7; DATASHEET line 58). [s1][s4]
- A curated list of 177 naturally degraded lines from book_09 is shipped as `real_damage_lines.txt` (Sec. 5, p. 10). [s1]
- A companion release AraMS-28k-HTR holds cropped line images with `.gt.txt` targets, about 2.42 GB, DOI 10.5281/zenodo.21499649 (App. C.2, p. 16; Table 7, p. 17). [s1]

## Known issues (label noise, overlaps, leakage)
- LV statistics come from a subset filtered by OCR/reference agreement, plausibly biased toward cleaner scans and more regular hands (Sec. 3.3, p. 6; Limitations, p. 12). [s1]
- About 70% of margin lines (440 of 629) have a null anchor by design (Sec. 4, p. 8; DATASHEET line 54). [s1][s4]
- Margin lines are about 2.2% of all lines (629 of 28,600) (Limitations, p. 12). [s1]
- One test book per script: per-script results may reflect book-specific traits (Limitations, p. 12). [s1]
- Baseline and boundary polygon are null for about 2% of main lines, concentrated in book_27, which are stored as axis-aligned boxes (DATASHEET lines 55 and 134). [s4]
- Our E-B3-06 run notes say "GT baselines derived from polygons: 0 of 6995 lines (dataset has none)" and "GT pages with derived polygons (polygon metrics skipped): 261" of the 314 test pages (run notes lines 16-19). The first note contradicts itself; see Open questions (curator L-000409). [s10]
- Test-split size disagrees between sources: 6,746 lines in the paper (Sec. 5, p. 9) and 6,744 in the datasheet, which says 2 main lines were held out of all splits (DATASHEET lines 60-66). [s1][s4]
- Test-page count disagrees between our own runs: 313 pages scored in E-B4-03, 314 in E-B3-06. [s9][s10]
- File layout differs between sources: the paper names `annotations/{book_id}.jsonl` and `splits/{train,val,test}_books.txt` (App. C.1, p. 16); the repository has `splits/splits.json`; our pinned zip holds per-book `*_unified.json` files (datasets.json `format`). [s1][s3][s11]
- The README example record uses `layout.insertion_anchor` and `line_uid` `..._L000` (README lines 114-129), while the paper and schema use `margin_anchor` and `..._L0000` (Sec. 4, p. 6; Table 2, p. 7). [s1][s2]
- The datasheet says "See `LICENSE`", but the repository has no LICENSE file and GitHub reports no licence for it (DATASHEET line 198). [s4][s7]
- Construction time: "approximately one week" in the paper (Sec. 3.4, p. 6) and "approximately one month" in the datasheet (line 112). [s1][s4]

## Reproduced results in this knowledge base
- 44 rows of results/results.csv use this dataset, all `reproduced`; none is a reported number from the paper. [s8]
- Reading order on ground-truth lines (E-B4-03, split `all` in the rows, 313 pages scored): r-0231..r-0236 (top-to-bottom, XY-cut, column-aware rules; Kendall tau and edit distance). [s8][s9]
- LayoutReader port on the same pages: r-0237, r-0238 (2026-12-01 run, superseded) and r-0794, r-0795 (2026-12-19 fixed run). [s8]
- Zero-shot text-line detection on the test split (E-B3-06): Doc-UFCN r-0401..r-0403, kraken blla r-0409..r-0411, PP-OCRv5 det r-0418..r-0420, PP-OCRv5 det quad r-0426..r-0428, Surya r-0434..r-0436 (cBAD F, line IoU, line F-measure). [s8][s10]
- Few-shot line segmentation (E-B3-07, 1/3/5 training pages): kraken blla fine-tuned r-0442..r-0447, connectivity-aware UNet++ r-0448..r-0453, U-Net ResNet-34 r-0454..r-0459. [s8]
- Pixel-vs-object metric agreement on 53 test pages with GT polygons: r-0569. [s8]
- The owner approved research use under CC BY-NC-SA 4.0 (`ACCEPT_ARAMS=1`) on 2026-12-01 (run notes lines 43-44). [s9]

## Local copy (dataset agent fills)
- Not filled by this lead. Experiment packs download to `$DATA_ROOT/arams-28k/raw` from the pinned HF zip (datasets.json); the 2026-12-01 run restored it from the owner's Drive archive (3,940 files). No COCO or PAGE-XML conversion exists yet.

## Open questions
- E-B3-06 run notes: "0 of 6995 lines" had GT baselines derived from polygons, yet the same line says the dataset has none. Whether the test split carries annotated baselines (the paper's schema has a nullable `geometry.baseline`, Table 2, p. 7) decides whether the cBAD rows r-0401, r-0409, r-0418, r-0426, r-0434 score against annotated or derived baselines. An earlier version of this card read the note as "no GT baselines"; L-000409 removed that reading. Also unexplained: why 261 of 314 test pages (all page-validated books) have derived polygons.
- Exact page counts per split (train, val) are not published; the 313 vs 314 test-page difference between our runs is unexplained.
- Which 2 main lines are held out of all splits (the datasheet points to a release changelog that was not found in the repository).
- Per-source access terms in `manifest.json` (Sec. 3.1) were not read; it is not in the GitHub tree.
