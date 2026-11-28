---
name: Text extraction (words, characters)
type: topic
topic_slug: text_extraction
status: stub
last_updated: 2026-05-11
---

# Topic 04 — Text extraction

## Scope

Sub-line segmentation: word boxes, character segmentation, polygon refinement around tokens. Sits between text line detection (03) and recognition (07). Includes word-spotting datasets and polygon-refinement methods.

## Key questions

- Is word-level segmentation needed as a separate step, or is line→recognition end-to-end sufficient for modern HTR?
- How well do polygon-refinement methods handle Arabic cursive where ligature boundaries are ambiguous?

## Open gaps

- (to be filled as content lands; for now mostly a stub)

## Local notes

Less heavily worked than line detection in the recent literature; many systems jump from lines straight to recognition. Worth a focused survey at some point in M4.
