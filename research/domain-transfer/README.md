# Domain transfer in document layout analysis

**Question:** what happens to layout analysis when the documents change, and what helps? The changes covered are:
- historical to modern and industrial documents;
- printed to handwritten;
- one language or script to another;
- simple to complex layouts (single or multi-column, tables, reading order);
- clean to degraded pages, and whether restoration helps.

**Status:** first version complete, 2026-11-29. Synthesis in `report.md`; checks in `verification.md`.

## Files

| File | Content |
| --- | --- |
| `report.md` | The synthesis: findings per axis, results tables, tools, open questions |
| `sections/<axis>.md` | One researched section per axis, each with its own reference list |

## Rules for every section

These follow `HANDOVER.md` section 7.

- **Sourced claims.** Every factual sentence and every number ends with a reference tag, for example `[Pfitzmann 2022, Table 3]`. Each tag points to an entry in the section's reference list. An entry gives the full title, the authors, the venue and year, and a URL (arXiv, DOI or official page). The tag itself, or a column of the table, gives the exact location: table, figure, section or page.
- **No source, no claim.** Never guess a number, id, year or author. Resolve ids through arXiv, Crossref, Semantic Scholar or OpenAlex.
- **Report numbers as printed,** with the conditions that change them: training data, test data, backbone, input size, metric and split. A cross-domain number is only meaningful next to the in-domain number from the same paper and setup. Report the drop, and say how it was computed.
- **Do not compare across papers as if they were one experiment.** Different papers use different splits, class mappings and metrics; say so where it matters.
- **The `legacy/` folder is a hint, never a source.** The knowledge base's own `cards/` and `results/results.csv` can point you to papers, but cite the paper itself. The repository's own measured results (`kind = reproduced` in `results/results.csv`, with a `runs/` folder) may be cited as "this repository, `runs/<id>`".
- **Plain language.** No adjectives like "state-of-the-art" without the metric and dataset next to them.
