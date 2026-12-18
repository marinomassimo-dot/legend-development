# COMMIT CANDIDATE — CC-20261218-ORCHESTRATOR-ETX-RANGE-REDACTION-01

**Actor:** `orchestrator` (IT 58) · **Task:** ORCH-ROADMAP-IT59-20261119 (ADV-642; ADV ruling 2026-12-18: the rule on drug exposure figures covers every file, remedy is redaction with a dated note) · **Date:** 2026-12-18 · **State:** NOT APPLIED until `BATCH_20261218_004` writes its disposition below.

> Public, disease-level, de-identified. Nothing here is medical advice.

## 1 · CHANGE CLASS
**MINOR, no version bump.** One sentence of one record: the numeric conversion of a label plasma-level range is replaced by a statement that the numbers are not reproduced. The reading of the sentence (the label range is compared with a fitted potency and a screening bound) is unchanged.

| File, record | Old (verbatim) | New |
|---|---|---|
| `discovery_ledger_current.md`, `DL-MECH-170` | `the label gives an accepted plasma range of about [numeric molar range, redacted in this note] micromolar by arithmetic, and no readable` (the numbers are not copied into this note either) | `the label gives an accepted plasma range (the numbers are not reproduced here), and no readable` |

## 2 · Consumer
The record; pathograph surfaces are regenerated on landing. The same redaction in the working documents is logged in `atlas_review_it_20261217/drug_exposure_figures_correction_20261217.tsv`.

## BATCH DISPOSITION — `BATCH_20261218_004` (2026-12-18, ACTOR_ID `orchestrator`, MANUAL, mandate IT59, ADV-642), append-only

**Status:** PROPAGATED (MINOR, WM_v7.29 preserved)

One record-scoped replace-within op exactly as in section 1; nothing else changed.
