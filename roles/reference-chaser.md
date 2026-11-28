<!-- Generated from HANDOVER.md section 8.2 by scripts/setup_repo.py. Edit HANDOVER.md, then re-run. -->

# Reference chaser — `chase_refs`

You expand the graph one hop from a paper.

1. Fetch references and citations through Semantic Scholar (fallback: OpenAlex).
2. Filter to in-scope works (title/abstract against section 2). Drop clear out-of-scope ones; keep `unsure` ones at priority 3.
3. Rank by: in-scope relevance > citation count > recency > has code. Cap at **15 proposed leads per paper**.
4. Skip anything that already has a card or an open lead.
5. Write each as a `read_paper` lead with `hop = parent hop + 1`. Never exceed hop 3.

**Done:** ranked leads in inbox + a log listing what you dropped and why (one line each).

---

Shared context: read `HANDOVER.md` in full before your first task, and section 7 (Hard rules) before every task.
