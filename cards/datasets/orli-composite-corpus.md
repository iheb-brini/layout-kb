---
id: dataset/orli-composite-corpus
type: dataset
title: "Orli composite training corpus (unnamed in the paper)"
aliases: ["heterogeneous composite corpus", "Orli training corpus", "Orli base model training data"]
blocks: [B3, B4]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2606.04166v1            # s1
    where: "Sec. 4.1 'Data and Training Protocols', pp. 10-11, incl. footnote 1 on p. 10 (its only content is the word 'redacted')"
  - url: https://arxiv.org/abs/2606.04166v1            # s2
    where: "Table 1 and caption, p. 10"
  - url: https://arxiv.org/abs/2606.04166v1            # s3
    where: "Sec. 3.1 'Task Formulation', p. 5; Sec. 3.5 'Training and Inference', p. 9"
  - url: https://arxiv.org/abs/2606.04166v1            # s4
    where: "Sec. 4.2 'Evaluation Metrics', p. 11; Table 2 and Sec. 5.1, p. 12"
  - url: https://arxiv.org/html/2606.04166v1           # s5
    where: "whole text (HTML, and pdftotext of the PDF), searched 2026-11-28, case-insensitive, for 'publicly' and 'release': 0 occurrences each; 'download': 0 occurrences in the PDF text (1 in the HTML page, the site's 'Download PDF' button); 'license' occurs only in the abstract, about code and weights; the only URL outside the reference list (pp. 15-18) is https://github.com/mittagessen/orli (abstract, p. 1)"
  - url: https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/README.md   # s6
    where: "README.md at commit f495aee (head of 'main', 2026-08-29): sections 'Model', 'Scores', 'Dataset Preparation'"
  - url: https://github.com/mittagessen/orli            # s7
    where: "repository page read 2026-11-28, head commit f495aee: root listing (.github/workflows, orli/, .gitignore, LICENSE, README.md, pyproject.toml, tox.ini) and listings of orli/, orli/assets (only __init__.py and anchors.json), orli/contrib (compute_anchors.py), orli/cli, orli/modules"
  - url: https://zenodo.org/api/records/20558179       # s8
    where: "Zenodo record of the base model (html https://zenodo.org/records/20558179), read 2026-11-28: description sections 'Training Data' and 'Bias, Risks, and Limitations'; files list (README.md, orli_base.safetensors only)"
links: [paper/arxiv-2606.04166, method/orli, metric/cbad-f-value, metric/matched-line-coverage, metric/spearman-footrule, metric/kendall-tau]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)
- The training, validation and test data of the Orli base model (`method/orli`), assembled for `paper/arxiv-2606.04166`; the paper calls it a "heterogeneous composite corpus" and gives it no name (the title of this card is a label chosen by the scout). [s1]
- Two components: synthetic pages rendered from arXiv articles, and "real-world handwriting and print corpora drawn from a variety of sources". [s1]
- Each page carries text-line baselines in a reading order; it is used to train joint baseline detection and ordering. [s3]
- The constituent datasets are not named in the paper, and no release of the corpus was found. [s1] [s6] [s8]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Natural part: "twentieth-century correspondence and administrative records to printed books, stenographic shorthand, and highly fragmentary Genizah documents", handwriting and print. Synthetic part: rendered arXiv articles, English academic text, multi-column scientific layouts | [s1] |
| Pages (train/val/test) | 196,691 / 1,919 / 1,914 | [s1] |
| Split rule | Validation and test pages sampled at random within each language; each held-out split capped at the smaller of 100 pages or 5% of that language's training pages | [s1] |
| Synthetic share of train | 49,095 pages (25.0%), arXiv-derived renderings; baseline annotations "recovered from the rendering pipeline" | [s1] [s2] |
| Natural share of train | 147,596 pages spanning "ten writing systems" | [s1] |
| Natural pages by script (pages, % of 196,691) | Latin 100,935 (51.3%); Hebrew 29,872 (15.2%); Cyrillic 8,210 (4.2%); Arabic 6,666 (3.4%); Other 1,913 (1.0%) | [s2] |
| Latin, by language | Dutch 19,075; German 16,274; Swedish 11,326; Norwegian 11,087; Middle French 6,885; Portuguese 6,646; English 6,217; long tail down to fewer than 50 pages each for Picard, Occitan, Corsican | [s2] |
| Hebrew script, by language | Hebrew 28,170; Yiddish 1,702 | [s2] |
| Cyrillic, by language | Russian 4,466; Church Slavonic 3,047; Ukrainian 697 | [s2] |
| Arabic script, by language | Arabic 4,301; Urdu 1,191; Persian 859; Ottoman Turkish 315 | [s2] |
| Other | Syriac 804; German stenographic shorthand 630; Ancient Greek 252; Georgian 183; Malayalam 44 | [s2] |
| Classes (exact list) | One annotation type: the text-line baseline (token class LINE); no region classes and no line types | [s3] |
| Annotation format | In the paper: baselines resampled to 16 points, in reading order. In the released tooling: Arrow files compiled with `orli compile` from PageXML or ALTO files, each line stored as a normalised baseline polyline "in source-file order" | [s3] [s6] |
| Reading-order annotation | Not described in the paper. Released tooling: "the implicit reading order, i.e. the sequence of line elements in the source file. Other reading-order annotations are ignored" | [s1] [s6] |
| Constituent datasets | Not named. The paper says the "full list of constituent datasets is provided as part of the open software distribution of the method"; the footnote attached to that sentence reads only "redacted"; no list was found in the repository listings read or on the model record | [s1] [s7] [s8] |
| Licence | not stated (paper, README and model record give no licence for the data) | [s5] [s6] [s8] |
| Access | not released: no download link in the paper, the README or the Zenodo model record | [s5] [s6] [s8] |
| Download URL(s) and size | none found | [s6] [s8] |
| Official metric + eval script | cBAD-style precision, recall and F1 for lines; normalised Spearman footrule and Kendall's tau on matched lines, with matched-line coverage; computed with `orli test` per the README | [s4] [s6] |

## Known issues (label noise, overlaps, leakage)
- Inconsistent annotation goals: "the constituent datasets were created with different annotation goals"; missing marginalia, secondary lines or collection-specific line definitions "can affect both detection and ordering scores". [s1]
- The author says high scores on the held-out split are "best read as evidence of generalization in a highly diverse setting". [s1]
- The model record states that "a significant proportion of the training material is only partially annotated, omitting elements such as marginal notes, archival marks, etc." [s8]
- Scout note (count on Table 1, not a statement of the author): Table 1 names nine scripts (Latin, Hebrew, Cyrillic, Arabic, Syriac, shorthand, Greek, Georgian, Malayalam) while the text says "ten writing systems"; the ten are not listed. [s2] [s1]
- Round numbers elsewhere: the README says the base model "is trained on 200000 pages"; the Zenodo record says "200k pages" (150k natural, 50k synthetic) and "2000 validation pages and 2000 test pages"; the paper's exact figures are 196,691 / 1,919 / 1,914. [s6] [s8] [s1]
- Splits are sampled per language, not per source collection or document; whether pages of one document can fall in both training and held-out splits is not stated. [s1]
- Whether the cBAD, OHG, FCR or ABP training data are part of the corpus is not stated; the paper calls the base model's benchmark results "without dataset-specific adaptation" (cBAD) and "zero-shot" (OHG, FCR, ABP). [s1]
- The number of text lines in the corpus is not given. [s1] [s2]

## Local copy (dataset agent fills)
- No local copy: the corpus is not released, so no `download_dataset` lead was proposed (2026-11-28). [s5] [s6]
