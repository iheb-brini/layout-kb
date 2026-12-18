# E-B1-03 machine judging: rubric for the judge agents

The owner asked to "run E-B1-03 too" (2026-12-17, about 23:15, relayed by the progress-coordinator), so the judging is
done by Claude agents instead of the owner. Every result from this folder is **machine-judged**, never owner-judged.

## What a judge does, per page

1. Look at `overlays/<dataset>/<rank>.jpg` (Read tool). Each box carries `<box_no> <class>` in its top-left tag.
   If tags overlap and a number is unreadable, look up the boxes with
   `grep "^<dataset>,<rank>," boxes.csv` (columns: dataset, rank, page_id, box_no, ann_id, class, x, y, w, h;
   x/y/w/h are in the original image's pixels; the overlay may be scaled).
   `images/<dataset>/<rank>.jpg` is the same page without boxes, if the overlay hides something.
2. Decide the issues on that page against the dataset's own guideline (below), using the 9 types in `HOWTO.txt`.
3. Record the page with `record.py` (one call per page, clean pages too, with `--json '[]'`).

## Rules for all datasets

- **Flag only clear violations.** If a reasonable annotator following the guideline could have drawn it that way,
  it is not an issue. When in doubt, do not flag. Do not flag what the guideline leaves open.
- `loose_box` / `cut_box`: only when clearly visible: more than about 10% extra or missing area, or a whole line,
  word group or graphic part left out or included.
- `missing_box`: an element the guideline says to label has no box. One issue per missing element (give what and
  where in the note). Do not flag missing page headers/footers in PubLayNet (not labelled there).
- `wrong_class`: give the guideline's class in `correct_class`, spelled exactly as the dataset's class list below.
- `should_split` / `should_merge` / `duplicate`: flag on one box; for merge and duplicate, name the other box_no in
  the note.
- Keep notes short (under 15 words). Judge each page on its own; do not rely on other pages.

## Datasets and their guideline (the judging standard)

- **PubLayNet** (Zhong et al., ICDAR 2019, Table I; labels generated automatically from PMC XML). Classes: text,
  title, list, table, figure. `text` includes paragraphs, captions, footnotes, abstract, author and affiliation
  blocks. `title` includes the article title and standalone section/subsection titles. A list (including nested
  lists) is one `list` object. Page headers, footers and page numbers are **not** labelled. Inline section titles
  that run into a paragraph are part of the text.
- **DocBank** (Li et al., COLING 2020; token-level labels from LaTeX, region boxes merged from tokens). Classes:
  abstract, author, caption, date, equation, figure, footer, list, paragraph, reference, section, table, title.
  The page image is a **drawing of the tokens** (text placed at each token box, figures/lines as grey boxes), not
  the real page: judge only class and extent (which tokens a box covers), never pixel tightness.
- **DocLayNet** (Pfitzmann et al., KDD 2022, and its labelling guideline). Classes: Caption, Footnote, Formula,
  List-item, Page-footer, Page-header, Picture, Section-header, Table, Text, Title. Each list item is its own
  `List-item` box; page numbers and running headers/footers are `Page-header`/`Page-footer`; `Title` is only the
  document title; boxes are tight around the content.
- **M6Doc** (Cheng et al., CVPR 2023; 74 fine-grained classes, magazines, newspapers, textbooks, exam papers,
  scientific articles, books, notes). Classes used in the sample: see `record.py` hints or `boxes.csv`. Judge the
  class only when it is clearly wrong for the element (e.g. a paragraph labelled as a title); fine distinctions
  between neighbouring title levels or question-number levels are not issues unless obviously wrong.
- **D4LA** (Da et al., ICCV 2023, Sec. 4; 27 classes on noisy real scans: letters, forms, reports, etc.). Classes:
  Abstract, Author, Catalog, Date, DocTitle, Equation, Figure, FigureName, Footer, LetterDear, LetterHead,
  LetterSign, ListText, Number, OtherText, PageFooter, PageHeader, PageNumber, ParaText, ParaTitle, Reference,
  RegionKV, RegionList, RegionTitle, Table, TableName (plus RegionList etc. as in the paper). Scans are noisy;
  judge content, not scan artefacts.

## Agreement check

Each dataset is split between two judges (ranks 0-99 = part a, 100-199 = part b). Each judge also re-judges 10
pages of the other half (part `xa` = ranks 100-109 judged by judge a, part `xb` = ranks 0-9 judged by judge b),
without seeing the other verdict. These 20 pages per dataset give a judge-agreement figure; the main numbers use
parts a and b only.
