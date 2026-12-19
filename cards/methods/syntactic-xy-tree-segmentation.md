---
id: method/syntactic-xy-tree-segmentation
type: method
title: Syntactic X-Y tree segmentation and labeling with block grammars (SEGLABEL)
aliases: ["SEGLABEL", "block grammars", "syntactic segmentation and labeling", "logical X-Y tree", "profile-string parsing"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20251128074043id_/https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1036&context=csearticles   # s1
    where: "paper/doi-10-1109-34-221173 (Krishnamoorthy, Nagy, Seth & Viswanathan, IEEE TPAMI 15(7), July 1993), Wayback copy of the UNL Digital Commons PDF; printed pp. 737-747 = PDF pp. 2-12. Read in full 2026-12-19."
  - url: https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub2003015.pdf   # s2
    where: "paper/doi-10-1117-12-476326 (Mao, Rosenfeld & Kanungo 2003, Proc. SPIE 5010), author PDF hosted by NLM LHNCBC, 11 PDF pages, locations are PDF pages: Sec. 2 p. 2, Sec. 3 p. 4, Sec. 4 p. 6, Table 1 p. 8, Table 2 p. 9. Read 2026-12-19."
links: [paper/doi-10-1109-34-221173, concept/xy-cut, paper/s2-59683040, concept/physical-and-logical-layout, paper/doi-10-1117-12-476326]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- A rule-based top-down method that segments and labels a binary page image at the same time (Sec. I, p. 737) [s1]
- It recursively parses projection-profile strings of nested blocks with publication-specific context-free grammars (Abstract, p. 737) [s1]
- Output is a labeled X-Y tree whose blocks are logical entities such as title, author, abstract, paragraph and footer (Fig. 1, p. 738; Sec. III, p. 744) [s1]

## Paradigm

- rule-based (syntactic / grammar-based) (Sec. II, pp. 738-743) [s1]

## Inputs / outputs

- Input: a deskewed binary scanned page; specks smaller than a set size are removed first, by connected components or transition segmentation, and restored after analysis (Sec. II-A, p. 739) [s1]
- Input knowledge: one entity grammar per label, i.e. a list of alternative block grammars, written for each publication (Sec. II, "Multiple Interpretations", p. 741) [s1]
- Output: a labeled X-Y tree of rectangular blocks; white spaces are not stored in the tree (Sec. II, p. 740; Fig. 6, p. 744) [s1]

## Key idea (≤5 lines)

- 2-D analysis becomes a tree of 1-D string problems: the thresholded profile of a block (threshold 1/2, so 0 means an all-white row) is parsed to cut it into labeled sub-blocks, each then parsed in the other direction (Sec. I, p. 738; Sec. II, p. 739) [s1]
- Four parsing stages: (1) atoms = run lengths of 1s and 0s binned into classes by length (C); (2) molecules = runs of atoms grouped by regular expressions with a repetition count "valence" (lex); (3) labels by precedence and cardinality (yacc); (4) merge of adjacent same-type entities (Sec. II, p. 739; Fig. 2, p. 740) [s1]
- The label found at one level picks the grammar for the next level; parsing stops at labels with no grammar (terminal blocks) (Sec. II, p. 738; p. 741) [s1]
- If a grammar fails, the next alternative is tried (AND-OR search); SEGLABEL replaces AND by SUM and OR by MAX of labeled area and prunes branches that cannot beat the current best area (branch and bound) (Sec. II, pp. 741-742; Fig. 3, p. 742) [s1]
- Grammars can be written as a parameter table (cut direction, atom length ranges, valences, cardinality, label of node and neighbours) translated automatically to C, lex and yacc (Sec. III, p. 744) [s1]

## Contrast with the transition-cut X-Y tree

- A transition-cut X-Y tree places a cut at every 0-1 and 1-0 transition of the profile, giving lines, words, characters and fragments; it is the same for any page (Sec. III, "X-Y-Tree Statistics", p. 745) [s1]
- The syntactic method instead yields a "logical" X-Y tree whose blocks match meaningful entities, and analysis can stop at any chosen level (p. 745 and footnote 1) [s1]

## Reported results

- Rows in `results/inbox/L-000065.csv` (Table III and Sec. III "Data Compression", p. 745) [s1]
- On 12 IEEE PAMI test pages: 100% of page area labeled on 9 pages, 69-91% on 3, one page failed on residual skew and succeeded after re-scanning (Table III, p. 745) [s1]

## Code / weights

- No code release found; implemented with C, lex, yacc and Unix shell scripts (Sec. II, p. 739; Sec. III, p. 745) [s1]

## Compute

- More than 3 min per new page on a Sun 3/60 with precompiled grammars; Table III gives 3:20 to 24:18 min:sec per page (Sec. III, p. 745) [s1]
- More than 70% of the time is recursive profile extraction and disk access; optimised compilation of the C programs improved performance by 50% (Sec. III, p. 745) [s1]

## Known weaknesses stated

- Extremely sensitive to skew (Sec. II-A, p. 739) [s1]
- Context-free grammars cannot enforce equal lengths across repetitions; a counting mechanism is needed (Sec. II, p. 743) [s1]
- Grammars are publication-specific and slow to write; automation is called essential for wide use (Sec. IV, p. 746) [s1]

## Note added 2026-12-19 (scout, L-000041): as described by Mao, Rosenfeld & Kanungo 2003

- The survey lists it as a grammar-based physical layout method in which users can specify grammars for individual blocks (Sec. 2, p. 2) [s2]
- It states that the parser can fail in the presence of noise, that no parameter estimation is provided, and that no objective function is minimized (Sec. 2, p. 2) [s2]
- It also lists the method among logical structure methods and notes that it does not distinguish physical layout from logical structure (Sec. 3, p. 4) [s2]
- Survey's summary: trained on 21 IBM journal pages, tested on 12 IBM/PAMI pages, metric = % area labeled and missed labels, no comparative evaluation (Table 1, p. 8; Sec. 4, p. 6) [s2]
- The survey's statement that the X-Y tree method has no objective function differs from the TPAMI paper, whose SEGLABEL search maximizes labeled area by branch and bound (survey Sec. 2, p. 2; TPAMI Sec. II, pp. 741-742) [s2] [s1]
