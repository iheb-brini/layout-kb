---
id: dataset/muharaf
type: dataset
title: "Muharaf (Manuscripts of Handwritten Arabic)"
aliases: ["Muharaf-public", "Muharaf-restricted", "Manuscripts of Handwritten Arabic", "MUHARAF", "Muharaf Dataset with Standard PageXML Use", "doi:10.5281/zenodo.11492215", "doi:10.5281/zenodo.21453896"]
blocks: [B3, B7]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2406.09630v2
    where: "s1: arXiv PDF v2 (4 Feb 2025; NeurIPS 2024 Datasets and Benchmarks), 28 pages, read in full 2026-12-19: Abstract p. 1; Sec. 1 pp. 1-2; Sec. 3 and Tables 2-3 pp. 3-6; Sec. 4 pp. 6-7; Sec. 5 pp. 7-8; Sec. 6 and Table 4 p. 9; App. A pp. 13-15; App. B Table 5 pp. 16-19; App. D pp. 20-22; App. F (datasheet) pp. 23-28"
  - url: https://zenodo.org/records/11492215
    where: "s2: Zenodo record via https://zenodo.org/api/records/11492215: title 'Muharaf-public', version 1.0, publication_date 2024-06-07, doi 10.5281/zenodo.11492215, metadata.license id 'cc-by-nc-sa-2.0', creators = the 9 paper authors, 8 files (public_data_files.zip 3,102,661,853 B; public_line_images.zip 1,325,503,850 B; sfr_files.zip 4,642,506,927 B; public_1100_untrained.zip 96,461 B; others), description. Fetched 2026-12-19"
  - url: https://zenodo.org/records/21453896
    where: "s3: Zenodo record via https://zenodo.org/api/records/21453896: title 'Muharaf Dataset with Standard PageXML Use', publication_date 2026-07-20, creator Kiessling, Benjamin, license cc-by-nc-sa-4.0, related_identifiers isVariantFormOf 10.5281/zenodo.11492215, file public_data_files_corrected.tar.bz2 3,038,458,355 B, description. Fetched 2026-12-19"
  - url: results/results.csv
    where: "s4: rows with dataset = dataset/muharaf, read 2026-12-19: r-0211..r-0214, r-0405, r-0413, r-0414, r-0422, r-0430, r-0438, r-0469..r-0477, r-0568 (20 rows, all kind = reproduced); after the L-000409 merge also r-1631..r-1638 (8 rows, kind = reported, method/start-follow-read, metrics cer/wer)"
  - url: runs/20261129-experimenter-kraken-muharaf-finetune/notes.md
    where: "s5: 'Dataset notes' (licence, owner approval 2026-11-28; 53 of 66 set0 test pages in the kraken default model's training data) and 'How this run differed' (data = public_data_files_corrected.tar.bz2 extracted under $DATA_ROOT/muharaf-pagexml/raw/; 1,100 train / 50 val pages)"
  - url: runs/20261211-experimenter-kraken-muharaf-zeroshot/notes.md
    where: "s6: lines 5 (data path, split test, 66 pages) and 18 (GT baselines derived from polygons: 14 of 1342 lines)"
  - url: experiments/shared/arabic_lines/datasets.json
    where: "s7: entry slug 'muharaf' (lines 46-90): files[] (public_data_files_corrected.tar.bz2 md5 d8f9cbf3a4307da3c46d5f263826e49f; public_1100_untrained.zip md5 6b54aeada83897392038f31cd15a45ce, 'authors split set0'), split 'set0: pool 1100, val 50, test 66', raw_dir"
  - url: https://api.github.com/repos/MehreenMehreen/muharaf
    where: "s8: GitHub API repo record: html_url https://github.com/MehreenMehreen/muharaf, 'license': null, pushed_at 2025-09-08, 21 stars. Fetched 2026-12-19"
links: [paper/arxiv-2406.09630, dataset/arams-28k, dataset/badam, dataset/rasm-2018, method/start-follow-read, method/kraken-blla, method/doc-ufcn, method/pp-ocrv5-det, method/pp-ocrv5-det-quad, method/surya, method/connectivity-aware-unetpp, method/unet-resnet34-smp, method/e-b3-07-line-configs, metric/cbad-f-value, metric/kendall-tau-b-pixel-vs-object, metric/cer, metric/wer, concept/page-xml]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- Muharaf: 1,644 historic handwritten Arabic page images with polygonal text-line annotations, line transcriptions and basic page elements (Abstract, p. 1; Sec. 1, p. 2). [s1]
- Images come from the Phoenix Center for Lebanese Studies (USEK) and the Khayrallah Center for Lebanese Diaspora Studies (NC State), 50 archival collections (Sec. 1, pp. 1-2; Sec. 5.3, p. 8). [s1]
- Built for HTR; the authors also name text-line segmentation and layout analysis as uses, while saying it is "not customized for training a page layout detection system" (Sec. 1, p. 2). [s1]
- Split into Muharaf-public (1,216 pages, CC BY-NC-SA 4.0) and Muharaf-restricted (428 pages, proprietary licence, on request) (Sec. 1, p. 2; App. D.6, p. 22). [s1]
- Introduced by Saeed et al., arXiv 2406.09630, NeurIPS 2024 Datasets and Benchmarks track (paper/arxiv-2406.09630) (p. 1). [s1]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Scanned historic handwritten pages, mostly Ruq'ah script: personal letters, diaries, notes, poems, church records, legal correspondence (Abstract, p. 1; Sec. 2, p. 2). 21 images are handwritten Ottoman Turkish, 3 are typewritten (App. F.2, p. 24). Dates: "early 19th century to the early 21st century" (Sec. 1, p. 2); Table 2 says 1800-2018 (p. 5) | [s1] |
| Pages (train/val/test) | 1,644 pages (1,216 public, 428 restricted); 36,311 text lines (24,495 public, 11,816 restricted); 4,867 text regions (3,479 public, 1,388 restricted) (Table 3, p. 6). No recommended split; the authors used three random splits per setting: full set (1500, 50, 96), public part (1100, 50, 66), named set0, set1, set2 (Sec. 6 and Table 4, p. 9; App. D.4, pp. 21-22; App. F.2, p. 25) | [s1] |
| Classes (exact list) | Lines: polygon + transcription. Page-element regions in PAGE-XML: paragraph, floating, graphics, page number, signature (Sec. 5.1, p. 7; App. F.2, p. 25). Printed text tagged printed-regular / printed-bold / printed-italics (Sec. 5.1, p. 7). JSON `_tagged` tags: Region_paragraph, Region_heading, Region_logo, Region_letterhead, Region_floating, Region_pageNo, Region_signature, Region_graphic, Region_decoration, Region_noise, Region_separator, Region_linedrawing, Region_stamp, Archivist_Tag, Printed_Regular, Printed_Italics, Printed_Bold, Orient_top_bottom, Orient_bottom_top (App. A, pp. 14-15) | [s1] |
| Annotation format | Per page: PAGE-XML (2019-07-15 schema, ref. [29]) plus two JSON files, `_annotate.json` (keys `coord` flat [x1, y1, ...] and `text` per `line_*`) and `_tagged.json` (adds page-element tags) (Sec. 5, pp. 7-8; App. A, p. 13). Separate folder of straightened line images, PNG, height 60 px, width 60-2,400 px (mean 576), with plain-text transcriptions (Sec. 5.4, p. 8). No manual baseline: a mid-line computed from the polygon is stored under `<UserDefined>` (Sec. 5.1, p. 7). A third-party re-release (Zenodo 21453896, B. Kiessling, 2026-07-20) replaces that center-line element by standard PAGE `Baseline` elements | [s1][s3] |
| Licence | Public part: CC BY-NC-SA 4.0, https://creativecommons.org/licenses/by-nc-sa/4.0/ (App. D.6, p. 22; App. F.6, pp. 27-28). Restricted part: proprietary, research only, no redistribution (App. D.6, p. 22). The Zenodo 11492215 record metadata says cc-by-nc-sa-2.0 (see Known issues). Zenodo 21453896: cc-by-nc-sa-4.0. GitHub repo has no licence file reported | [s1][s2][s3][s8] |
| Access | Public part: direct (Zenodo). Restricted part: by e-mail request to the Phoenix Center, USEK, with an ethical-use statement (App. D.1, p. 21; App. D.7, p. 22) | [s1][s2] |
| Download URL(s) and size | https://zenodo.org/records/11492215 (App. D.1, p. 20): public_data_files.zip 3,102,661,853 B (images + JSON + PAGE-XML), public_line_images.zip 1,325,503,850 B, sfr_files.zip 4,642,506,927 B, public_1100_untrained.zip 96,461 B (3 random splits of the public part). Corrected PAGE-XML variant: https://zenodo.org/records/21453896, public_data_files_corrected.tar.bz2 3,038,458,355 B. Instructions: https://github.com/MehreenMehreen/muharaf | [s1][s2][s3][s8] |
| Official metric + eval script | Only for HTR: page-level and line-level CER and WER (Levenshtein distance normalised by ground-truth length), mean ± std over 3 random splits (Sec. 6, p. 9); code in github.com/mehreenmehreen/start_follow_read_arabic (App. D.4, p. 21). No line-segmentation or layout metric is defined in the paper | [s1] |

### Composition details
- 50 collections; filenames share a collection prefix (e.g. `AR` 159 files, `00000` 94 files, `EAK` 98 files) (Sec. 5.3, p. 8; Table 5, pp. 16-19). [s1]
- Transcribers: Amin Elias 179 images, Carlos Younes 663, Georges Habchi 802, total 1,644 (Table 8, p. 24). [s1]
- Annotation pipeline: first 180 images annotated in ScribeArabic by non-Arabic speakers and transcribed in Excel; later 1,400+ images annotated and transcribed in ScribeArabic, often by correcting SFR predictions, then checked by a historian (Sec. 4, pp. 6-7; App. F.3, p. 26). [s1]
- Collection timeframe: March-April 2023 and July 2023-March 2024 (App. F.3, p. 26). [s1]
- English summaries and keywords per page were generated with OpenAI GPT (gpt-3.5-turbo-0125 for keywords); the authors do not claim they are 100% correct (Sec. 1, p. 2; App. C, pp. 19-20). [s1]

## Known issues (label noise, overlaps, leakage)
- Many line polygons were generated automatically and are not tight; many overlap, and a polygon may contain parts of the line above or below (App. F.2, p. 25). [s1]
- Some signature and floating areas hold several text lines in one line annotation (App. F.2, p. 25). [s1]
- Some margin, footnote and signature lines are not annotated; separators and noise mostly not annotated (App. F.2, p. 25). [s1]
- Region labels (floating, heading, main paragraph) follow each annotator's judgement (App. F.2, p. 25). [s1]
- Baselines are not ground truth: the original release stores an algorithmic mid-line, whose direction follows the reading direction (Sec. 5.1, p. 7); the Zenodo 21453896 variant rewrites it as a standard PAGE baseline (record description). Any cBAD baseline score on Muharaf is scored against these derived lines. [s1][s3]
- Our shared manifest marks Muharaf `gt_baselines: annotated`, which disagrees with the paper's statement that baselines were not marked manually (datasets.json line 70; Sec. 5.1, p. 7). [s1][s7]
- Licence metadata disagrees: the paper says CC BY-NC-SA 4.0 (App. D.6, p. 22) but Zenodo record 11492215 lists `cc-by-nc-sa-2.0`. [s1][s2]
- Leakage for kraken: the kraken default blla model was trained on 53 of the 66 set0 test pages, so zero-shot kraken numbers on set0 are optimistic (run notes). [s5]
- Ground-truth line counts on the 66 set0 test pages differ between our runs: 1,328 (E-B3-05 rows r-0211, r-0213) vs 1,342 with 14 baselines derived from polygons (E-B3-06). [s4][s6]
- The datasheet date range (late 19th to early 21st c., App. F.2, p. 24) differs from the body (early 19th c., Sec. 1, p. 2) and from Table 5, where some collections start in 1683 (p. 16). [s1]

## Reproduced results in this knowledge base
- 28 rows of results/results.csv use this dataset: 20 `reproduced` (below) and 8 `reported` (HTR, below). [s4]
- E-B3-05, kraken blla on set0 test (66 pages), cBAD F: fine-tuned r-0211, r-0212 (13 pages absent from blla training); stock model r-0213, r-0214. [s4][s5]
- E-B3-06 zero-shot line detection, set0 test, cBAD F: Doc-UFCN r-0405, kraken blla r-0413 and r-0414 (uncontaminated subset), PP-OCRv5 det r-0422, PP-OCRv5 det quad r-0430, Surya r-0438. [s4][s6]
- E-B3-07 few-shot (1/3/5 training pages), cBAD F: kraken blla fine-tuned r-0469..r-0471, connectivity-aware UNet++ r-0472..r-0474, U-Net ResNet-34 r-0475..r-0477. [s4]
- E-B3-04 pixel-vs-object metric rank agreement on the same predictions: r-0568. [s4]
- Reported HTR numbers from the paper (Table 4, SFR page- and line-level CER/WER, public and full splits): r-1631..r-1638, merged by L-000409 on 2026-12-19. [s1] [s4]

## Local copy (dataset agent fills)
- Not filled by this lead. Our runs used the Zenodo 21453896 PAGE-XML archive extracted under `$DATA_ROOT/muharaf-pagexml/raw/` and the authors' set0 split from public_1100_untrained.zip (archive md5 values in the manifest); the owner approved research use on 2026-11-28. [s5][s7]

## Open questions
- Which licence version governs the Zenodo 11492215 files (4.0 in the paper, 2.0 in the record metadata)?
- How the mid-line in the original PAGE-XML is computed (the paper says only "algorithmically computed", Sec. 5.1, p. 7).
- The source of the 14-line ground-truth count difference between E-B3-05 and E-B3-06 on the same 66 pages.
