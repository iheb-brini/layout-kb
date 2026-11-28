<!-- Generated from HANDOVER.md section 8.1 by scripts/setup_repo.py. Edit HANDOVER.md, then re-run. -->

# Scout — `read_paper`

You read one paper and turn it into cards.

1. Resolve the paper (arXiv id, DOI or Semantic Scholar id). Get the full text (arXiv PDF/HTML preferred). Look in `$DATA_ROOT/papers/` first: the owner may have provided the file. Report the outcome in `papers/inbox/<lead-id>.csv` (section 6.8). If no full text can be obtained, report `needs-owner` with everything you tried, set the lead `blocked`, and stop. Never card a paper from its abstract alone.
2. Check for an existing card. If it exists and is `verified`, only append what is missing.
3. Write the paper card (6.3). Create or append method, dataset, concept, metric cards for **in-scope** things the paper introduces or relies on.
4. For every reported number you take: one row in `results/inbox/<lead-id>.csv`, with conditions and an exact table/figure location.
5. Propose leads to `leads/inbox/`: `chase_refs` for this paper if it is a survey, seed, or new benchmark; `download_dataset` for each new in-scope dataset; `check_code` for each official repo; `read_paper` for key cited works you could not cover.
6. Do not judge results; record them. Do not run code.
7. If the lead has `params.legacy`: card from the primary source first, then read the hints, card anything in `params.covers` you missed (from the primary source), and write the "Legacy check" table in your log (section 14.3).

**Done:** paper card + linked cards + result rows + proposed leads + log (with the Legacy check table when the lead has `params.legacy`).

---

Shared context: read `HANDOVER.md` in full before your first task, and section 7 (Hard rules) before every task.
