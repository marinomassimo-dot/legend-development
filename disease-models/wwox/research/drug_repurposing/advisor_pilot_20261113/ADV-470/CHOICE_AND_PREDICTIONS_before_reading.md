# ADV-470 · choice of the benzodiazepine-site dossier and predictions, fixed BEFORE any dossier is read

Written 2026-12-04, SCI window (no mandate bound), own worktree. At this moment no SCI_CODEX dossier, receipt or support file has been opened. Inputs used: the assignment, ADV-469's result and choice file, `ADV-464/COVERAGE_TABLE.md` section 4, and name-level file counts on `main` (which files mention a compound; nothing about what a dossier concludes).

## The three

1. **Flunarizine** and 2. **Tiratricol**: named by the assignment (118 and 115 files on `main` mention them by name: decision-relevant).
3. **Nitrazepam** (my choice among clorazepate, nitrazepam, progabide). Reason: main carries a GABA-A subtype line (`gabaa_subtype_adv004_20261114/`) and several `view/` cards that name nitrazepam (69 files by name, against 19 for clorazepate and 7 for progabide), so a verdict on it can change a current comparison. Progabide (7 files, none substantive) is the fragile-looking alternative and is kept for the next batch.

## Predictions (before any value)

- Coverage: ADV-469 reached 4-10 of 10-12 cited sources per dossier at abstract or open-full-text depth. Prediction for this batch with the coverage target explicit: I reach all or all-but-two cited sources in about half of the dossiers; unreached sources, where any, are closed full texts or non-PubMed items (label, regulatory or textbook entries). Expected unreached per dossier: 0-3; the dossier with the most old (pre-2000) or non-English sources is expected to have the most (nitrazepam).
- Fidelity: zero FAILS again (explanation A, faithful carry). Where something fails, I expect it in a ratio, a species/unit label, or the replay not equal to the printed table, not in an identifier.
- Support files: replay equals the printed table in at least two of three; a mismatch would more likely come from rounding than from a different value.

Two explanations of the outcome and their observables:
- A. Producer-checked dossiers carry sources faithfully. Observable: every PMID/DOI resolves to the stated paper; every recomputed ratio equals the printed one; replay output equals the table.
- B. Summariser drift, or a replay written to fit the table. Observable: at least one identifier resolves to a different paper, a species or model label is misstated, a ratio does not recompute from all source rows, or the replay does not equal the table.
Counterexample to A: any of those B observables. Counterexample to B: all identifiers resolve, every recomputable figure matches, replays equal tables.

## Comparator and method (fixed)

Comparator for every carried number: the primary source's own table/figure row, with sheet or panel, row, species and replicate unit written beside it. Read the branch `codex/sci-trigonelline-20261202` read-only (archive into a private temp folder, scripts kept elsewhere, Python with -I). Per dossier: list of every cited source with identifiers resolved (PMID, DOI, PMC id) and a reached/unreached column with a reason; per claim REPRODUCES / FAILS / NOT CHECKABLE with the source row beside it; unstated limits; omitted arms; support files opened (pretest, access table, source values, derived table, replay) and replay vs. printed table. No dose, concentration, exposure or occupancy figure is written anywhere; no individual-level detail; no integration; SCI_CODEX not contacted; ledger and its branches untouched.
