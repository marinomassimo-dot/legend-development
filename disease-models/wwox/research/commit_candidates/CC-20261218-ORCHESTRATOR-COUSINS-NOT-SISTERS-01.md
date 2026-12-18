# COMMIT CANDIDATE — CC-20261218-ORCHESTRATOR-COUSINS-NOT-SISTERS-01

**Actor:** `orchestrator` (IT 58) · **Task:** ORCH-ROADMAP-IT59-20261119 (ADV-639, item 1; decided by ADV 2026-12-18 after ADV-637) · **Date:** 2026-12-18 · **State:** NOT APPLIED until `BATCH_20261218_003` writes its disposition below.

> Public, disease-level, de-identified. Nothing here is medical advice.

## 1 · CHANGE CLASS
**MINOR, no version bump.** A known factual error carried by two current-file sentences. `paper_registry_current` (the Johannsen record) and `claim_registry_current` state that the two homozygous donors are **cousins, daughters of two distinct consanguineous unions, not sisters** (intake wave 12, `CC-20261004W12-A-Q230P-01`, blind audit 2026-10-04, which also measured zero occurrences of the word sister in the article). Two sentences in two other files kept the earlier wording. No claim, status or number changes.

| File, record | Old (verbatim) | New |
|---|---|---|
| `therapeutic_hypotheses_ledger_current.md`, `HYP-20260709-08` | `fibroblasts of two sisters homozygous for the variant at Gln230` | `fibroblasts of two cousins homozygous for the variant at Gln230` |
| `discovery_ledger_current.md`, `DL-THER-106` | `the Q230P sisters, recorded here as` | `the Q230P cousins, recorded here as` |

Other occurrences of the word in historical working documents (intake waves, dossiers, audits, a final report) are dated records of what was written then and are not edited. Other uses of «sister» in the current files refer to different families.

## 2 · Consumer
The two records. Dependants to regenerate on landing: pathograph surfaces (`pathograph.py --verify`).

## BATCH DISPOSITION — `BATCH_20261218_003` (2026-12-18, ACTOR_ID `orchestrator`, MANUAL, mandate IT59, ADV-639), append-only

**Status:** PROPAGATED (MINOR, WM_v7.29 preserved)

Two record-scoped replace-within ops exactly as in section 1; nothing else changed.
