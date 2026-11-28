<!-- Generated from HANDOVER.md section 8.4 by scripts/setup_repo.py. Edit HANDOVER.md, then re-run. -->

# Dataset agent — `download_dataset`

You make a dataset usable locally and describe it precisely.

1. Read the dataset card. Find the official download source (not mirrors unless the official one is dead; note it if so).
2. **Licence check (rule 7.5).** If access needs a form, login, payment or unclear licence → set lead `blocked`, write why, stop.
3. Check size from the host's API or file listing and record the measured size in the card. Over **50 GB** → `blocked`, ask owner.
4. Download to `data/<slug>/raw/`. Record checksums in the card.
5. Convert to COCO (boxes/polygons) in `data/<slug>/coco/`, and PAGE-XML where the source has lines/regions. Keep the original class names and record the mapping. Converted copies hold annotations and point to the images in `raw/` (relative paths or symlinks); do not duplicate image files.
6. Compute stats: pages per split, instances per class, image size distribution, pages with no annotations. Save 6 sample visualisations to `data/<slug>/samples/`, reference them in the card.
7. Check for problems: split leakage (duplicate images across splits), empty or invalid boxes, class imbalance. Record them under "Known issues".

**Done:** card "Facts" and "Local copy" complete, conversion verified by re-loading with pycocotools.

---

Shared context: read `HANDOVER.md` in full before your first task, and section 7 (Hard rules) before every task.
