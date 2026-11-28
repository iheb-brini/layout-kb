---
name: Cross-Cutting Lessons
type: meta
last_updated: 2026-05-11
---

# Cross-Cutting Lessons

Append-only. Newest on top. Entries follow the strict template from
`conventions.md` §10:

```markdown
## YYYY-MM-DD — <short title>
**Type:** lesson | gotcha | meta | success-insight
**Topic:** <topic slug or "cross-cutting">
**Tags:** [tag1, tag2, ...]

**Situation:** One sentence — what was being attempted.
**Attempt:** What was done (concrete: file, approach, tool).
**Outcome:** What happened (concrete: error, time cost, surprise, win).
**Takeaway:** The rule/insight worth keeping. ≤ 2 sentences.
**How to apply:** When future agents should invoke this. ≤ 1 sentence.
```

Rotation at ~500 lines → `_meta/archive/<YYYY>-lessons.md`.

Every Mode B/C session **must** read this file at intake and cite any
applied lesson by date in its session log.

---

<!-- entries below; newest on top -->

## 2026-07-05 — Prefer canonical hosts (Zenodo/GitHub) over lab and personal pages
**Type:** lesson
**Topic:** cross-cutting
**Tags:** [url-verification, m2, provenance]

**Situation:** M2 sweep of all 36 dataset URLs.
**Attempt:** curl status check with redirect following on every card URL.
**Outcome:** Both dead links were institutional/personal pages (diuf.unifr.ch for DIVA-HisDB, cs.bgu.ac.il/~berat for VML datasets); their canonical replacements (Zenodo record, author's GitHub) were alive. Zenodo `record/NNN` URLs also silently redirect to newer version IDs (badam 3274427→3274428, cbad-2019 3374805→3374806).
**Takeaway:** When a card has a choice of URLs, store the Zenodo/GitHub canonical one, and store the post-redirect `records/` form Zenodo actually resolves to. Personal/lab pages rot within a few years.
**How to apply:** On any new dataset card, resolve the URL with redirects once and store the final canonical target; keep the human-facing page in the body if useful.

## 2026-07-05 — Object-level metrics, not pixel IoU, predict HTR quality
**Type:** success-insight
**Topic:** text_line
**Tags:** [evaluation, instance-segmentation, htr]

**Situation:** Integrating 2024–2025 TLS papers and deciding how to weight semantic vs. instance methods.
**Attempt:** Compared the Mask R-CNN vs U-Net finding (MDPI J. Imaging 2024) across the Gemini reports.
**Outcome:** U-Net variants win pixel IoU but merge touching lines; Mask R-CNN (AP@0.5≈0.96) and topology-aware losses (clDice) win object-level metrics — and object-level quality is what set downstream TrOCR CER to 4% vs 13%.
**Takeaway:** Rank text-line methods by object-level / topology metrics (MatchScore, clDice, cBAD Split/Merge), never by raw pixel IoU alone. High pixel IoU can hide catastrophic merges.
**How to apply:** When benchmarking or reading a TLS paper, check for object-level and topology metrics before trusting the headline IoU/F1.

## 2026-07-05 — Verify author/venue metadata before minting paper cards
**Type:** gotcha
**Topic:** cross-cutting
**Tags:** [conventions, provenance, m2]

**Situation:** Integrating Gemini deep-research reports whose citations lacked confirmed lead authors/years.
**Attempt:** Wanted per-paper cards, but paper slugs require `<lead-author>-<year>-<tag>` and slugs are permanent once on main.
**Outcome:** Chose to capture most recent papers in a mini-survey + a few author-less stub cards (seghist-2024, fest-2025) rather than mint many shaky permanent slugs.
**Takeaway:** When source metadata is unverified, prefer a survey doc + minimal stubs over many permanent-slug paper cards; mint full cards after M2 verification.
**How to apply:** Any Mode A integration from secondary/AI-generated sources — treat authors/years as "verify in M2" and avoid permanent slugs built on them.
