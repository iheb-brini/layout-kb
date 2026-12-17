# 20261217-experimenter-b1-03-machine-judged

E-B1-03 (label-noise sample audit): how often do sampled annotations disagree with the dataset's own guideline?
**Every number here is MACHINE-JUDGED by Claude agents, not judged by the owner.** The README planned manual owner
judging; on 2026-12-17 (~23:15) the owner wrote "run E-B1-03 too" to the progress-coordinator, who relayed it and
suggested this method (agents judge the overlay JPEGs against HOWTO.txt). Rows r-0764 to r-0774.

Tables: `table.md`. Raw numbers: `summary.json`. Every issue: `issues.csv` (template format); every page:
`pages.csv`; the judges' raw verdicts (last line per page wins): `judge/<dataset>_<part>.jsonl`.

## Method

- Sample: the prepared E-B1-03 archive (Drive `experiments/E-B1-03/E-B1-03-sample.tar.zst`, md5 matched), 200 pages
  per dataset, seed 0: PubLayNet val, DocBank test, DocLayNet test, M6Doc test, D4LA test; 15,551 boxes.
- Ten judge agents (claude-opus-5-5), two per dataset: ranks 0-99 and 100-199. Each read the overlay JPEG of every
  page (numbered, class-labelled boxes), checked doubtful boxes in `boxes.csv` or crops of the clean image, and
  recorded every page (clean ones too) through `experiments/E-B1-03/machine_judge/record.py`, which rejects unknown
  types, box numbers not on the page, and wrong_class without a target class.
- Rubric: `experiments/E-B1-03/machine_judge/RUBRIC.md` (HOWTO.txt's 9 types, each dataset's own guideline, flag
  only clear violations, when in doubt do not flag; DocBank judged on class and extent only, because its pages are
  drawings of the tokens).
- Agreement: each judge also re-judged 10 pages of the other half blind (20 double-judged pages per dataset).
- Wall time about 12 minutes (23:25-23:37), CPU only, about 3.0 M subagent tokens in all.

## Results (main judgement, 200 pages per dataset)

| dataset | pages with >=1 issue | 95% CI | issues per 100 boxes | 95% CI |
| --- | ---: | --- | ---: | --- |
| PubLayNet val | 2.5% | 1.1-5.7 | 0.22 | 0.09-0.52 |
| DocBank test | 91.5% | 86.8-94.6 | 45.7 (24.5 without text-inside-figure boxes) | 43.9-47.6 |
| DocLayNet test | 21.0% | 15.9-27.2 | 3.47 | 2.84-4.25 |
| M6Doc test | 8.0% | 5.0-12.6 | 0.33 | 0.21-0.53 |
| D4LA test | 27.0% | 21.3-33.5 | 2.90 | 2.34-3.60 |

The per-box intervals treat boxes as independent; issues cluster on pages, so the real intervals are wider.

## Findings

- **PubLayNet is nearly clean (5 issues in 2,260 boxes).** Its labels come from PMC XML, so classes and extents
  follow the PDF. The few issues: "Table N" labels boxed as title next to their caption, one cut affiliation line,
  one figure box reaching over a page header, one unlabelled "Accepted" date line.
- **DocBank has systematic token-merging artefacts, not random noise.** 183 of 200 pages have an issue. The
  patterns, in both judges' notes: text tokens inside charts and diagrams labelled `paragraph` (600 of 1,292 issues;
  221 flagged wrong_class -> figure, the rest spurious_box), equation numbers and equation fragments labelled
  `paragraph` (92), "Figure N."/"TABLE I" labels split from their caption (84), page numbers labelled `paragraph`
  (55, flagged by one judge only), section numbers split from their titles and display equations inside paragraph
  boxes (should_merge 181, should_split 143). Without the text-inside-figure group it is still 24.5 issues per 100
  boxes. These are consequences of DocBank's weak supervision (token labels from LaTeX colours, boxes merged from
  tokens), so a model trained on it learns them.
- **DocLayNet: 21% of pages have an issue, mostly class confusions around lists.** wrong_class 53 of 91 issues:
  numbered items labelled Text instead of List-item (21) and the reverse (6), Title used for non-titles (5), table
  notes labelled Text instead of Footnote (5), running headers labelled Section-header (3), tables labelled Picture
  (3). Missing boxes (25) are mostly running headers, page numbers and captions on patent and manual pages.
- **D4LA: 27% of pages, wrong_class (47) and split key-value fields (should_merge 12).** Framed headings labelled
  Table, key-value fields labelled ParaText, closings labelled ParaText instead of LetterSign, DocTitle on stamps.
  Both judges noted dataset-wide conventions that read like noise but were left unflagged as systematic: any
  bordered region labelled Table, unruled tables labelled RegionList, e-mail sign-offs labelled OtherText. Counting
  those would add about 10-15 wrong_class issues per 100 pages.
- **M6Doc: 8% of pages, mostly captions labelled paragraph.** Low, but both judges say it is under-counted: dense
  newspaper pages (50-100 boxes) were only checked for large elements, inline formulas are labelled inconsistently
  and were not flagged, and title-level distinctions were left alone by the rubric.

## Judge agreement (20 pages per dataset judged twice, blind)

| dataset | same clean/issue verdict | issues (judge 1 / 2) | Jaccard of (box, type) |
| --- | ---: | ---: | ---: |
| PubLayNet | 20/20 | 0 / 0 | - |
| DocBank | 19/20 | 125 / 147 | 0.27 |
| DocLayNet | 19/20 (kappa 0.90) | 15 / 16 | 0.93 |
| M6Doc | 16/20 (kappa 0.22) | 3 / 3 | 0.20 |
| D4LA | 15/20 (kappa 0.49) | 8 / 10 | 0.38 |

Read the rates with this in mind: DocLayNet and PubLayNet verdicts are stable; for DocBank the page verdict is
stable (almost every page has issues) but the issue *type* depends on the judge (the figure-text habit was recorded
as spurious_box by one and wrong_class by the other; page numbers flagged by one only); M6Doc and D4LA issues are few
and borderline, so the two judges often pick different ones. A human check of a subset would calibrate them.

## Caveats

- Machine judging from overlays at about 600-1,600 px: tags overlap on dense pages, so small cut/loose boxes and
  missing small elements are under-counted (PubLayNet's judge also found its first impressions of box extents were
  often wrong and checked coordinates before flagging). Several pages were partly unreadable (DocBank pages with
  "(cid:NN)" glyph clutter, e.g. ranks 160, 176, 187; photographed M6Doc book pages).
- Some pages were recorded twice after a judge settled a convention (DocLayNet 5, 156; D4LA 22, 25, 49, 51, 80, 116;
  M6Doc 58; DocBank 0, 1); the last verdict counts, as `record.py` intends.
- Two judges reported that a crop helper file in the shared session scratchpad was overwritten by another judge
  (one check showed a page from another document); both re-checked, moved to private subfolders, and state that no
  verdict rests on a wrong image.
- Each dataset is judged against its own guideline as summarised in the rubric from memory of the papers, not from
  the full labelling manuals (DocLayNet's manual, M6Doc's 74-class definitions).

## Data handling

No page images are committed; this folder holds only verdicts, box numbers, annotation ids and short notes. The
local unpacked sample was deleted after aggregation (it stays on Drive).
