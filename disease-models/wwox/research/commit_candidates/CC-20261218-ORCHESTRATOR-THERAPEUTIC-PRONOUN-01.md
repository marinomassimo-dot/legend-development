# COMMIT CANDIDATE — CC-20261218-ORCHESTRATOR-THERAPEUTIC-PRONOUN-01

**Actor:** `orchestrator` (IT58) · **Task:** ORCH-ROADMAP-IT59-20261119 (ADV-634 item 1, from the ADV-633 result) · **Date:** 2026-12-18 · **State:** NOT APPLIED. Apply in the next `BATCH_COMMIT` that touches `therapeutic_hypotheses_ledger_current.md`; do not open a batch for this alone.

> Public, disease-level, de-identified. Nothing here is medical advice.

## 1 · CHANGE CLASS
**MINOR, no version bump, translation correction only.** One word in one line. No status, grade, belief, premise, count or WM block changes.

## 2 · Why
The Italian original of the line said "nella sua coorte", which is gender-neutral. The English translation landed on 2026-12-18 (`f9cae080a`) says "in his WWOX-DEE cohort", which assigns a gender to the author of the cited paper (Oliver 2023); the author's pronouns are stated nowhere in the repository, and the cohort belongs to the study. Found by the ADV-633 fidelity sample (`advisor_pilot_20261113/ADV-633/ADV-633_result.md`, item 1; pair `therapeutic#7`). It is the only such phrase in the five translated state files (grep of "in/of/from his/her ... WWOX, cohort, series, paper, data": 1 after the landing, 0 before).

## 3 · The edit
* File: `disease-models/wwox/research/therapeutic_hypotheses_ledger_current.md`, line 196 at `f9cae080a` (section `HYP-20260709-01`, bullet "HONEST COUNTERWEIGHT (2026-07-09c)"). Locate by the quoted text, not the line number.
* Old: `reports that in his WWOX-DEE cohort the **ketogenic diet was attempted in 3 patients`
* New: `reports that in its WWOX-DEE cohort the **ketogenic diet was attempted in 3 patients`
* Vehicle: `python3 framework/scripts/record_scoped_edit.py replace-within` on that record (read its `--help` for the record address), in the batch's ops list; then `legend_lint.py .`. No dated line is needed inside the ledger because the change is a translation correction; the batch disposition names this candidate.

## 4 · Consumer
Readers of `HYP-20260709-01`. No claim wording, no ranking and no view page changes (the line is not copied into a card).

## BATCH DISPOSITION — `BATCH_20261218_001` (2026-12-18, ACTOR_ID `orchestrator`, MANUAL, mandate IT59, ADV-635), append-only

**Status:** PROPAGATED (MINOR, WM_v7.29 preserved)

Edits as written in the candidate; the wording of the candidate was applied through record-scoped replace-within, no status change.
