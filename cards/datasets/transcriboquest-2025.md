---
id: dataset/transcriboquest-2025
type: dataset
title: "TranscriboQuest 2025: Arabic Team - Segmentation data"
aliases: ["TranscriboQuest 2025", "TranscriboQuest Arabic 2025", "tq2025", "Zenodo 17107061"]
blocks: [B3, B7]
status: found
scope: in
sources:
  - url: https://zenodo.org/records/17107061   # s1
    where: "Zenodo record metadata read through https://zenodo.org/api/records/17107061 on 2026-12-19: title, resource_type dataset, publication_date 2025-09-05, DOI 10.5281/zenodo.17107061, concept DOI 10.5281/zenodo.17062259, license id cc-by-sa-4.0, language ara, seven creators (Barber, Brisville-Fertin, Jones, Kharrat, Rodrigo Gómez, Oubelkhir, Açar), grants EC ATRIUM 101132163 and ANR Biblissima+ ANR-21-ESRE-0005"
  - url: https://zenodo.org/records/17107061   # s2
    where: "Same record, field 'description' (read in full 2026-12-19): first sentence (dataset of the TranscriboQuest Arabic team 2025, segmentation data for Arabic manuscripts with complex layouts), three-item contents list, closing 'Note' (segmentation dataset, lines and zones; not all xmls have corrected transcriptions)"
  - url: https://zenodo.org/records/17107061   # s3
    where: "Same record, API files list 2026-12-19: ten *_alto.zip, smallest gotha_msorienta109_alto.zip 1,644,510 B, largest bnf_arabe1666_alto.zip 63,646,202 B; TranscriboQuest_2025_Arabic_metadata.csv 1,272 B md5 9cd7611057b856f9fa37c1d17871f73f; Transcriboquest-Arabic-documentation.pdf 1,446,113 B md5 f0f9b4c8303426589b55dded88542841; 12 files, 189,747,170 B in total"
  - url: https://zenodo.org/records/17107061/files/Transcriboquest-Arabic-documentation.pdf   # s4
    where: "'TranscriboQuest 2025: Arabic Team, Segmentation Dataset Documentation' (6 pages), read in full 2026-12-19: pp. 1-2 'The Problem Outlined' and 'The Manuscripts' (43 images, 9 manuscripts, c. 1300-1800)"
  - url: https://zenodo.org/records/17107061/files/Transcriboquest-Arabic-documentation.pdf   # s5
    where: "Same PDF, p. 3 'Segmentation Guidelines' and 'Region Annotation' table (four zone types, SegmOnto); pp. 3-4 'Line Annotation' table (eight DefaultLine types by degree of rotation)"
  - url: https://zenodo.org/records/17107061/files/Transcriboquest-Arabic-documentation.pdf   # s6
    where: "Same PDF, p. 5 'Stacked or justified lines', 'Deletions', 'Disclaimer: Transcription and line order', 'Repository Structure'"
  - url: https://zenodo.org/records/17107061/files/TranscriboQuest_2025_Arabic_metadata.csv   # s7
    where: "Metadata CSV (10 data rows, columns call_no, Location, catalogue_url, file_name, folio_count), read in full 2026-12-19; folio_count values 6+2+6+15+2+4+4+2+2+2 = 45; Istanbul row 'Kutuphanesi 2419' has catalogue_url 'unknown'"
  - url: https://creativecommons.org/licenses/by-sa/4.0/   # s8
    where: "Licence deed for the record's license id cc-by-sa-4.0"
  - url: experiments/shared/arabic_lines/datasets.json   # s9
    where: "This repository, entry slug 'tq2025': pages '45 (metadata CSV folio_count)', split 'none: seeded val 4 / pool 10 / test 31', annotation 'line polygons + baselines; block types incl. MarginTextZone, Marginal_Material; line type InterlinearLine', format 'ALTO v4 (eScriptorium export), images in the zips'"
  - url: experiments/shared/arabic_lines/prepare.py   # s10
    where: "This repository, function read_tq2025 (lines 284-297, comment lines 285-287 on ALTO v4 content seen in the files) and DATASETS['tq2025'] (line 61: random split, n_val 4, n_pool 10)"
  - url: runs/20261217-experimenter-oracle-tq2025-zeroshot/metrics.json   # s11
    where: "This repository, E-B3-06 oracle run on the test split: flags.pages 31, flags.gt_lines 1209, flags.gt_baselines_derived 0, flags.gt_pages_polygons_derived 5"
  - url: runs/20261217-experimenter-arabic-lines-zeroshot-summary/notes.md   # s12
    where: "This repository, section '2026-12-17 extension: Agapet and TranscriboQuest 2025': data table row tq2025 (45 pages, 31 test, 1,209 GT lines, CC-BY-SA-4.0), 'Findings and caveats' bullet 'TranscriboQuest is the hardest set after VML-MOC', 'Where the data came from' (owner's Drive copy, md5 match with Zenodo)"
  - url: results/results.csv   # s13
    where: "This repository, results/results.csv as of 2026-12-19: rows whose dataset column is dataset/transcriboquest-2025: r-0548 to r-0552, all kind reproduced, metric/cbad-f-value, split test"
links: [paper/doi-10-5281-zenodo-17107061, metric/cbad-f-value, method/kraken-blla, method/surya, method/doc-ufcn, method/pp-ocrv5-det, method/pp-ocrv5-det-quad, dataset/agapet]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- Segmentation data (zones and lines) for Arabic manuscripts with complex layouts, made by the TranscriboQuest 2025 Arabic team. [s2] [s4]
- Folios were picked for marginal commentary and lines at slants, vertical or upside down, which current line segmenters miss. [s4]
- Each line carries an orientation type (0-315 degrees in 45-degree steps); zones follow SegmOnto. [s5]
- Released on Zenodo (2025-09-05) under CC-BY-SA-4.0 as ALTO XML plus page images, one zip per manuscript. [s1] [s2] [s6]
- Meant for segmentation training or validation; transcription and line order are corrected only on some folios. [s2] [s6]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Handwritten Arabic manuscripts dated c. 1300-1800 with complex layouts (marginal commentary, drafts, notebooks); holdings in Gotha, Berlin, Paris (BnF), Istanbul | [s4] [s7] |
| Pages (train/val/test) | Documentation: 43 images from 9 manuscripts, some images are bifolios. Metadata CSV: 10 manuscripts, folio_count sums to 45. No official split. Our copy: 45 ALTO pages; our seeded split 4 val / 10 pool / 31 test | [s4] [s7] [s9] [s10] |
| Lines | Not stated in the source. Our parse counts 1,209 GT lines on the 31 test pages | [s11] [s12] |
| Classes (exact list) | Zones: MainZone, MarginTextZone, MarginTextZone:heading, QuireMarksZone:catchwords. Lines: DefaultLine (0°), DefaultLine:45, DefaultLine:90, DefaultLine:135, DefaultLine:180, DefaultLine:225, DefaultLine:270, DefaultLine:315 (clockwise rotation from horizontal) | [s5] |
| Annotation format | ALTO XML with page images, one zip per manuscript (image name = XML name). Our copy reads as ALTO v4 eScriptorium export with TextLine baselines and polygons | [s6] [s9] [s10] |
| Licence | Creative Commons Attribution-ShareAlike 4.0 International (CC-BY-SA-4.0), https://creativecommons.org/licenses/by-sa/4.0/ | [s1] [s8] |
| Access | direct (Zenodo, no login) | [s1] [s3] |
| Download URL(s) and size | https://zenodo.org/records/17107061: ten ALTO zips (1.6-63.6 MB each), metadata CSV and documentation PDF; 189,747,170 B for all 12 files | [s3] |
| Official metric + eval script | None defined with the dataset | [s2] [s4] |

## Known issues (label noise, overlaps, leakage)
- Page count differs between sources: the documentation says 43 images from 9 manuscripts, the metadata CSV lists 10 manuscripts with 45 folios. [s4] [s7]
- The record description names the documentation as a `.md` file; the file released is a PDF. [s2] [s3]
- Deletions are annotated as normal lines with the orientation type that fits. [s6]
- Stacked words at line ends get their own line when several words are stacked; one or two stacked characters stay inside the main line's mask. [s6]
- Corrected transcription and line order exist for some folios only. [s2] [s6]
- Type labels seen by our reader (block type Marginal_Material, line type InterlinearLine) are not in the documented type lists; which labels each file uses was not checked here. [s5] [s9] [s10]
- 5 of our 31 test pages have line polygons derived from baselines, so polygon metrics skip them. [s11] [s12]
- The Istanbul manuscript (Kutuphanesi 2419) has no catalogue link in the metadata CSV. [s7]

## Reported results
- No results are reported with the dataset record or its documentation. [s2] [s4]

## Results in this repository
- Reproduced, cBAD F on the 31 test pages, zero-shot (E-B3-06): r-0548 (`method/kraken-blla`), r-0549 (`method/surya`), r-0550 (`method/doc-ufcn`), r-0551 (`method/pp-ocrv5-det`), r-0552 (`method/pp-ocrv5-det-quad`). [s13]
- Best of the five: 0.6688 (kraken-blla, r-0548). [s13]

## Local copy (dataset agent fills)
- Not filled by a dataset agent. E-B3-06 took the ten zips and the CSV from the owner's Drive copy (md5 = Zenodo checksums) into `$DATA_ROOT/arabic-lines/_raw/tq2025` via `experiments/shared/arabic_lines/get_data.sh`, prepared with `prepare.py`. [s9] [s10] [s12]

## Open questions
- Which zone and line type labels the released ALTO files actually use, and how many lines per orientation type.
- Which manuscript the documentation's count of 9 leaves out, against the 10 rows of the metadata CSV.
- Whether a generalised orientation-aware Kraken model trained on this data was released (the documentation says the dataset is part of that effort).
