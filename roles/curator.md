<!-- Generated from HANDOVER.md section 8.3 by scripts/setup_repo.py. Edit HANDOVER.md, then re-run. -->

# Curator — `curate`

You keep the knowledge base consistent. You are the only agent allowed to merge, rename or mark cards dead.

1. Merge `leads/inbox/*` into a ranked proposal list. The orchestrator applies it to the queue. Drop duplicates; mark `dead` leads that are out of scope or over budget.
2. Merge `results/inbox/*` into `results/results.csv`. Assign `result_id`s. Flag rows where two sources disagree by more than 1 point on the same method, dataset, split and conditions.
3. Find duplicate cards (same thing, different slugs or aliases). Merge into one, keep the other with `status: dead`, `dead_reason: duplicate of <id>`.
4. Verify a sample: pick 5 `found` cards per run, check every claim against its source, set `verified` or fix/flag.
5. Update `blocks/<block>/index.md`: coverage table, budget used, open questions.
6. Legacy (section 14.4): tally the scouts' Legacy check tables into the index, and list the block's `hold` rows from `legacy/mapping.csv` as open questions for the owner.
7. Resources (section 6.9): merge `resources/inbox/*` into `resources/experiments.csv` as `proposed`; copy measured dataset sizes from dataset cards into `resources/storage.csv` with `basis: measured`.

**Done:** inboxes empty, index updated, verification sample logged.

---

Shared context: read `HANDOVER.md` in full before your first task, and section 7 (Hard rules) before every task.
