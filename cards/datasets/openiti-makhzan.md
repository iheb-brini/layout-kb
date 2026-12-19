---
id: dataset/openiti-makhzan
type: dataset
title: "OpenITI MAKHZAN"
aliases: ["MAKHZAN", "OpenITI Makhzan", "makhzan", "Zenodo 19861912"]
blocks: [B3, B7]
status: found
scope: in
sources:
  - url: https://openhumanitiesdata.metajnl.com/articles/465/files/6a1569f24d58d.pdf   # s1
    where: "Data paper, J. Open Humanities Data 12: 69 (DOI 10.5334/johd.465), read in full 2026-12-19: p. 1 abstract; p. 2 Table 1 (208 documents by language and type); pp. 2-3 Sec. (2) dataset description (Zenodo 10.5281/zenodo.19861912, version 2026.1.2, formats png or jpg / xml / alto, licence CC BY-NC-SA, creation 2019-07-01 to 2025-05-01)"
  - url: https://openhumanitiesdata.metajnl.com/articles/465/files/6a1569f24d58d.pdf   # s2
    where: "Same PDF, pp. 3-5 Sec. (3) 'Method': eScriptorium workflow, ALTO XML export, Source 1 ACDC (Table 2 p. 4: training 400 pages / 70 manuscripts; evaluation 123 pages / 80 manuscripts / 14 script types), 'Specificities and limitations' (p. 4), Source 2 Research (p. 5, 974 pages), Urdu print (p. 5), 'Transcribed and empty lines' (p. 5)"
  - url: https://openhumanitiesdata.metajnl.com/articles/465/files/6a1569f24d58d.pdf   # s3
    where: "Same PDF, p. 6 Table 3 (page images by language and type) and Table 4 (page images by script and language)"
  - url: https://openhumanitiesdata.metajnl.com/articles/465/files/6a1569f24d58d.pdf   # s4
    where: "Same PDF, p. 9 Sec. (5) limitations paragraph (Segmentation Complete subsets 123 + 74 + 95 = 292 pages; no region-level labelling); p. 10 'Data accessibility statement'; pp. 6-8 Sec. (4) transcription normalisation"
  - url: https://zenodo.org/records/19861912   # s5
    where: "Zenodo record via https://zenodo.org/api/records/19861912, read 2026-12-19: title OpenITI MAKHZAN, resource_type dataset, version 2026.1.2, publication_date 2026-04-28, DOI 10.5281/zenodo.19861912, license id cc-by-nc-sa-4.0, access_right open; files OpenITI-Makhzan_Data_2026-1-2.zip 6,109,859,716 B md5 347a06a5714091665b7292775840a0f0; OpenITI-Makhzan_ReleaseNotes_2026-1-2.pdf 86,921 B md5 490b22ec83b5e445c191c0bf671233e5; OpenITI-Makhzan_Metadata_2026-1-2.tsv 568,495 B md5 26e448803e90274a228ebee2a9df7e96"
  - url: https://zenodo.org/records/19861912/files/OpenITI-Makhzan_ReleaseNotes_2026-1-2.pdf   # s6
    where: "Release notes ver. 2026.1.2 (2 pages, md5 490b22ec... matches the record), read in full 2026-12-19: p. 1 'Dataset Contents' (1,497 page images, 208 documents, three sources) and 'Metadata Column Changes' (Transcribed / Total Lines Count definitions, 270 pages with empty lines, LANG='mul'); p. 2 'Dataset Source', 'Segmentation Complete' (292 pages), metadata cleanup"
  - url: https://zenodo.org/records/19861912/files/OpenITI-Makhzan_Metadata_2026-1-2.tsv   # s7
    where: "Metadata TSV (md5 26e44880... matches the record), counted 2026-12-19: 1,497 rows, 208 distinct Doc ID; column 'Dataset Source' Research 974 / ACDC-Training 400 / ACDC-Evaluation 123; column 'Segmentation Complete' TRUE on 292 rows (ACDC-Evaluation 123, Research 169), blank on 1,205"
  - url: https://creativecommons.org/licenses/by-nc-sa/4.0/   # s8
    where: "Licence deed for the record's license id cc-by-nc-sa-4.0"
  - url: runs/20261217-experimenter-arabic-lines-zeroshot-summary/notes.md   # s9
    where: "This repository, section '2026-12-17: OpenITI MAKHZAN (9th dataset)': Data paragraph (owner's Drive copy, zip and TSV md5 match Zenodo pins; 218 of 1,497 parts used: 123 test + 95 pool; 2,213 GT lines on test; no overlays because non-commercial), Scores and By-language tables"
  - url: experiments/shared/arabic_lines/prepare.py   # s10
    where: "This repository, function read_makhzan (lines 301-333): test = 'Dataset Source' ACDC-Evaluation; pool = Segmentation Complete TRUE, Type manuscript, Dataset Source Research; ALTO v4 per <DocID>_<DocPartID>.xml; DATASETS['makhzan'] (line 63) split 'official', redistributable False"
  - url: results/results.csv   # s11
    where: "This repository, results/results.csv as of 2026-12-19: rows with dataset dataset/openiti-makhzan: r-0575 to r-0579, all kind reproduced, metric/cbad-f-value, split test"
links: [paper/doi-10-5334-johd-465, metric/cbad-f-value, method/kraken-blla, method/surya, method/doc-ufcn, method/pp-ocrv5-det, method/pp-ocrv5-det-quad]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- OCR/HTR ground truth from the Open Islamicate Texts Initiative: 1,497 page images from 208 documents in Arabic, Persian, Ottoman Turkish, Urdu, Malay, Javanese and Baleybelen. [s1] [s3] [s6]
- 200 manuscripts and 8 printed Urdu books (printed 1921-1990), together spanning 900 CE to 1990, from 30 repositories. [s1] [s2]
- Every page has manual line segmentation and transcription made in eScriptorium, exported as ALTO XML. [s2]
- Built for text recognition; 292 pages with complete line segmentation are named by the authors as usable for line segmentation. [s4]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Arabic-script manuscripts (1,423 pages) and scribal (kātib) offset-printed Urdu books (74 pages); scripts include naskh (989 pages), nastaliq (286), Eurabic (100), Maghribi (45), Ta'liq (26) and others | [s2] [s3] |
| Pages (train/val/test) | No official train/val/test split. Three subsets by 'Dataset Source': ACDC-Training 400, ACDC-Evaluation 123, Research 974 (total 1,497). Line segmentation complete on 292 pages (ACDC-Evaluation 123, Urdu print 74, Research manuscripts 95). Our E-B3-06 test split = ACDC-Evaluation (123 pages, 2,213 GT lines) | [s2] [s4] [s6] [s7] [s9] [s10] |
| Classes (exact list) | No region classes: "No subset includes region-level labeling". Line level only (ALTO TextLine with transcription; empty TextLines exist) | [s4] [s6] |
| Annotation format | ALTO XML per page with images (png or jpg), plus a metadata TSV; our copy reads ALTO v4 with a METS.xml per document | [s1] [s5] [s10] |
| Licence | Creative Commons Attribution-NonCommercial-ShareAlike 4.0 (CC BY-NC-SA 4.0), https://creativecommons.org/licenses/by-nc-sa/4.0/ | [s4] [s5] [s8] |
| Access | direct (Zenodo, access_right open, no login) | [s5] |
| Download URL(s) and size | https://zenodo.org/records/19861912: data zip 6,109,859,716 B, release notes 86,921 B, metadata TSV 568,495 B (md5 in sources) | [s5] |
| Official metric + eval script | None defined with the dataset | [s1] [s4] |

## Known issues (label noise, overlaps, leakage)
- Outside the 292 "Segmentation Complete" pages, usually only the main text body is segmented (no marginalia, interlinear text, catchwords), so those pages under-count lines for segmentation use. [s2] [s4]
- 270 pages contain segmented but untranscribed lines; filter on Transcribed Lines Count = Total Lines Count for full transcriptions. [s2] [s6]
- Most Research-source pages were vetted only once ("relatively less reliable"); the 'Category' column records single or double vetting. [s2]
- Transcription normalisation varies between transcribers (e.g. Yāʾ, Hamza, Gāf handling). [s4]
- ACDC-Training holds many copies of five texts (e.g. Gulistān: 17 manuscripts, 157 pages), so random page splits within it would share texts and hands. [s2]
- Language is tagged per document or page, not per line; 8 documents are multi-language (LANG="mul"). [s6]
- Non-commercial licence: E-B3-06 made no example overlays from this data. [s9]

## Reported results
- The data paper reports no model scores. [s4]

## Results in this repository
- Reproduced, cBAD F on the 123 ACDC-Evaluation pages, zero-shot (E-B3-06): r-0575 (`method/kraken-blla`), r-0576 (`method/surya`), r-0577 (`method/doc-ufcn`), r-0578 (`method/pp-ocrv5-det`), r-0579 (`method/pp-ocrv5-det-quad`). [s11]
- Per-language and secondary metrics (line IoU, line FM, pixel IoU) are in the summary run notes. [s9]

## Local copy (dataset agent fills)
- Not filled by a dataset agent. E-B3-06 took the zip and TSV from the owner's Drive copy (md5 = Zenodo checksums) into `$DATA_ROOT/arabic-lines/makhzan` via `experiments/shared/arabic_lines/get_data.sh` (ACCEPT_MAKHZAN=1) and `prepare.py`. [s9] [s10]

## Open questions
- `prepare.py` comments call the Zenodo record "gated"; the API on 2026-12-19 reports access_right open. Which is current for the DGX download path?
- Whether the 95 Research "Segmentation Complete" manuscript pages share documents with ACDC-Evaluation (leakage check not done).
- Release-to-release changes: the record's version note mentions 2025.1.2 while the file is 2026.1.2; earlier versions were not compared.
