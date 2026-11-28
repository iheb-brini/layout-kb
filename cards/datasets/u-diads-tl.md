---
id: dataset/u-diads-tl
type: dataset
title: U-DIADS-TL
aliases: ["Uniud - Document Image Analysis DataSet - Text Line version", "UDIADS-TL", "FEST competition dataset"]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2509.12965v1            # s1
    where: "Sec. 2 Dataset, pp. 2-3; Fig. 1 and caption, p. 3 (FEST competition report)"
  - url: https://arxiv.org/abs/2509.12965v1            # s2
    where: "Sec. 4 Evaluation Protocol, pp. 12-13, Eqs. (1)-(3); Table 1 p. 12; Table 2 p. 14"
  - url: https://arxiv.org/abs/2509.12965v1            # s3
    where: "Sec. 1 Introduction, p. 2; Sec. 3, paragraphs 'DIA-Group' (p. 8), 'BBA' (p. 10), 'GPI' (p. 11) and 'LDLD' (pp. 11-12)"
  - url: https://sites.google.com/view/avml-lab-udiadstl/home          # s4
    where: "U-DIADS-TL web site, page 'Home', read 2026-11-28: top menu (links 'Download', 'Paper', 'Challenges', 'Authors'), intro paragraph, section 'Description', sample-image captions, section 'Citation' (embedded BibTeX), contact line"
  - url: https://sites.google.com/view/avml-lab-udiadstl/home          # s5
    where: "U-DIADS-TL web site, pages 'Home', 'Challenges' and 'Authors', page text searched 2026-11-28 for 'licence', 'license', 'creativecommons', 'CC BY', 'terms of use', 'copyright', 'redistribut', 'non-commercial', 'research purposes': 0 occurrences"
  - url: https://ai4ch.uniud.it/udiadstl/U-DIADS-TL.zip                # s6
    where: "HTTP HEAD request only (nothing downloaded), 2026-11-28: status 200 without login, Content-Type application/zip, Content-Length 38746396, Last-Modified Tue, 10 Nov 2026 10:03:38 GMT. This is the target of the 'Download' menu link of the U-DIADS-TL web site"
  - url: https://sites.google.com/view/avml-lab-fest-icdar2025/data    # s7
    where: "FEST competition website, page 'Data', section 'Dataset' and link 'Download dataset: U-DIADS-TL web site', read 2026-11-28"
  - url: https://sites.google.com/view/avml-lab-fest-icdar2025/rules   # s8
    where: "FEST competition website, page 'Rules', sections 'Evalutation' and 'Data argumentation and additional datasets', read 2026-11-28"
  - url: https://api.crossref.org/works/10.1007/s10032-026-00585-7     # s9
    where: "Crossref record read 2026-11-28: title 'U-DIADS-TL: a novel dataset for text line segmentation in historical manuscripts', IJDAR vol. 29, pp. 647-658, published 2026-04-18, authors Zottin, De Nardin, Piciarelli, Foresti, article licence URL https://creativecommons.org/licenses/by/4.0"
  - url: https://zenodo.org/api/records?q=%22U-DIADS-TL%22&size=5      # s10
    where: "Zenodo record search for the exact phrase 'U-DIADS-TL', 2026-11-28: 0 hits"
  - url: https://arxiv.org/html/2508.19162v1                          # s11
    where: "Sterzinger, Lin, Sablatnig, 'Few-Shot Connectivity-Aware Text Line Segmentation in Historical Documents', Sec. 4.1 'U-DIADS-TL' (only this section was read for this card, 2026-11-28)"
links: [paper/arxiv-2509.12965, paper/doi-10-1007-s10032-026-00585-7, paper/arxiv-2508.19162, metric/line-iou, metric/pixel-iou, metric/line-f-measure, dataset/u-diads-bib]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)
- A text line segmentation dataset of 84 colour page images from three historical manuscripts (Latin 2, Latin 14396, Syriaque 341), 28 pages each, with pixel-level line ground truth. [s1]
- Built at the University of Udine by computer scientists and humanities scholars, and described on its web site as "specifically developed for studying few-shot learning". [s1] [s4]
- It is the dataset of the ICDAR 2025 FEST competition, where only three annotated images per manuscript form the training set. [s1]
- Its own paper is Zottin, De Nardin, Piciarelli, Foresti, "U-DIADS-TL: a novel dataset for text line segmentation in historical manuscripts", IJDAR 2026, DOI 10.1007/s10032-026-00585-7; that paper was not read for this card (see Known issues). [s9] [s4]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Handwritten historical manuscripts: Latin 2, Latin 14396, Syriaque 341. The report says they differ in layout complexity, degradation and alphabet. The web site describes them as "Latin and Syriac Bibles published between the 6th and 12th centuries A.D.", images collected from the Gallica digital library (Bibliothèque nationale de France): the Second Bible of Charles the Bald (Latin 2), Genesis-Kings, the First Volume (Latin 14396), the Old Testament in the Syriac Peshitta version (Syriaque 341) | [s1] [s4] |
| Pages (train/val/test) | 84 pages; per manuscript 28 = 3 train / 10 validation / 15 test. Summed over the three manuscripts this is 9 / 30 / 45 (scout arithmetic) | [s1] [s4] |
| Text lines (train/val/test) | Latin 2: 2,741 lines = 317 / 955 / 1,469. Latin 14396: 2,183 lines = 232 / 785 / 1,166. Syriaque 341: 4,836 lines = 463 / 1,747 / 2,626. (Web site only; the competition report gives no line counts) | [s4] |
| Classes (exact list) | Two "mutually exclusive" classes: background, text lines. Each text line is a separate instance ("each color denotes a distinct text line segmentation instance") | [s1] |
| Annotation format | One pixel-level ground-truth mask per page, PNG, same resolution as the image. The web site adds: page images are JPEG at 1344x2016 pixels, and the ground truth is "provided both as polygon-based annotations in COCO format and at the pixel level" | [s1] [s4] |
| Licence | Not stated. No licence or terms of use appear on the U-DIADS-TL web site. The competition report and the competition website call it "a proprietary collection" / "a proprietary dataset" of the University of Udine. The web site asks that publications using the data cite the IJDAR paper | [s5] [s1] [s7] [s4] |
| Access | Direct: the 'Download' menu entry of the web site points to a zip file that answers HTTP 200 without login or form | [s4] [s6] |
| Download URL(s) and size | https://ai4ch.uniud.it/udiadstl/U-DIADS-TL.zip , 38,746,396 bytes (Content-Length of a HEAD request, about 38.7 MB; file last modified 10 Nov 2026). Not downloaded. No Zenodo record found | [s6] [s10] |
| Official metric + eval script | FEST ranking metric: Line IU averaged over the three manuscripts (`metric/line-iou`); also reported: Pixel IU (`metric/pixel-iou`), Detection Rate, Recognition Accuracy and F-measure at MatchScore threshold 75% (`metric/line-f-measure`). All are computed per manuscript. The competition rules mention a Python evaluation script provided by the organisers; no link to it is present in the HTML of the Rules page | [s2] [s8] |

## Few-shot protocol (FEST)
- Participants received 13 annotated images per manuscript: 3 form the training set, "The remaining ten could be used for validation". [s1]
- "An additional 15 test images per manuscript were kept private and used for the final evaluation"; participants received the test images without ground truth. [s1] [s2]
- Competition rules: any data augmentation is allowed; external public data may be used for pre-training if declared at submission; altering the train/validation/test split is forbidden, "In particular, it's strictly forbidden to use the validation images as a part of the training set". [s8]
- The report characterises the labels as "fine-grained, noise-free", with "non-ambiguous class regions, multi-column layouts, and heterogeneously oriented text lines". [s1]

## Reported results on it
- FEST final ranking (private test set, average of the three manuscripts): PERO Line IU 0.961, SRCB 0.924, CV-Group 0.897, GPI 0.856; 11 teams in total. [s2]
- Organisers' baselines, per manuscript (Latin 2 / Latin 14396 / Syriaque 341), Line IU: FCN 0.45 / 0.49 / 0.08, PSPNet 0.40 / 0.52 / 0.02, DeepLabV3+ 0.53 / 0.58 / 0.22. [s2]
- Full tables and conditions: `paper/arxiv-2509.12965` and `results/inbox/L-000027.csv`. [s2]

## Known issues (label noise, overlaps, leakage)
- No licence is stated on the official pages, and the organisers call the collection "proprietary"; under rule 7.5 a download needs the owner's decision. [s5] [s1]
- Whether the public zip contains the ground truth of the 15 test pages per manuscript is not known: the report says the test images "were kept private" for the competition, while the web site describes all three subsets and gives test line counts; the zip was not opened. [s1] [s4] [s6]
- **Sources disagree on the size.** The FEST report and the official web site give 84 images (28 per manuscript, 3 / 10 / 15); another paper that uses the dataset, arXiv 2508.19162 (`paper/arxiv-2508.19162`), states "105 high-resolution color images" with "3 pages for training, 10 for validation, and 22 for testing" per manuscript, and calls U-DIADS-TL "a subset of the larger U-DIADS-Bib". Neither the FEST report nor the web site says that U-DIADS-TL is a subset of U-DIADS-Bib, and no source read here explains the 84 versus 105 difference. [s1] [s4] [s11]
- The web site says "the images of the four manuscripts" and then lists three; its sample captions read "Latin 143962" where the text says "Latin 14396". [s4]
- The zip's Last-Modified date (10 Nov 2026) is later than the competition (2025) and the dataset paper (April 2026); whether the content changed between versions is not known. [s6] [s9]
- With 3 training pages per manuscript the dataset has few pages by design; the web site gives 317, 232 and 463 training lines for the three manuscripts. [s4]
- One FEST team (LDLD) states that it could not use the FEST training and validation sets for its instance segmentation stage "Due to the lack of appropriate ground truth"; another (BBA) notes "there are no explicit paragraph annotations". [s3]
- One FEST team (GPI) describes the ground-truth labelling criterion as including "the full spatial extent of character shapes". [s3]
- One FEST team (DIA-Group) gives the original resolution as 1344x2016, which agrees with the web site. [s3] [s4]
- The dataset paper (IJDAR 2026) was not read: link.springer.com answered both the article page and the PDF URL with a JavaScript "Client Challenge" page on 2026-11-28. Annotation procedure, page selection and any licence statement in that paper are therefore not recorded here; a `read_paper` proposal for it exists (`leads/inbox/find-hist-7.json`). [s9]

## Local copy (dataset agent fills)
- None. Nothing was downloaded by this lead; proposed lead `leads/inbox/L-000027-1.json` (`download_dataset`). [s6]
