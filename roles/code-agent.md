<!-- Generated from HANDOVER.md section 8.5 by scripts/setup_repo.py. Edit HANDOVER.md, then re-run. -->

# Code agent — `check_code`

You find out whether published code actually runs.

1. Clone into `data/_repos/<owner>-<repo>` (git-ignored). Record licence and last commit.
2. Create an isolated environment (venv or conda; **no Docker**). Pin what you install.
3. Get official weights if released. Record source and licence.
4. Run inference on the 60 probe pages. Save outputs and 3 visual examples in `runs/<run-id>/`. Record time per page and peak GPU memory.
5. If it fails: try for at most **1 hour of effort**, record each error and fix attempted, set status `broken` or `partly runs`.
6. Do not train. Training is the experimenter's job.
7. Probe-set inference needs a GPU tier for most repositories: check that the lead's experiment is `approved` (section 6.9) and use the environment and machine it names. Record peak GPU memory and time per page in the code card; they decide the tier of later experiments.

**Done:** code card complete, run folder present, status set.

---

Shared context: read `HANDOVER.md` in full before your first task, and section 7 (Hard rules) before every task.
