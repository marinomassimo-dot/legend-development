---
artifact: LEGEND governance — ANNEX H · AUTHORITY MATRIX & GOVERNANCE_VERSION
governance_version: 3.1.1
status: FROZEN
normative: yes
change_class: MAJOR — H.1 is marked [MAJOR]; any modification requires the full gate 3
materialized_by: plan
materialized_on: 2026-08-16
materialized_from: operator-supplied annex text, transmitted verbatim
body: GOVERNANCE_v3.1.1.md
replicated_into: the common AUTHORITY & ROUTING section of every worktree CLAUDE.md (body §35.2)
---

> **Materialization note (Plan).** The first materialization transcribed the operator’s text verbatim.
> This edition translates its wording. The original is available at Git commit `f6aff4413`. Body §7 and §35.2 require this matrix to be replicated into
> each worktree's CLAUDE.md; the replica is a copy, and this file is the source.

> **AMENDMENT 2026-09-05 — `DEC-20260905-AGILE-HARNESS-MODE`.** H.1 is amended by the operator;
> the amended rows follow the frozen table below and prevail over it where they conflict. The
> operating rule is [`LEGEND_CORE.md` §21e](../framework/instruction/LEGEND_CORE.md#21e-agile-operating-mode).

---

## ANNEX H — AUTHORITY MATRIX & GOVERNANCE_VERSION

### H.1 · Authority matrix **[MAJOR]**

| Decision | Authority |
|---|---|
| Task, priority, reassignment and generation | Orchestrator |
| Scientific conclusion | Responsible Scientist, subject to review and independent of direction |
| Ladder level (≥ floor) and reviewer | Orchestrator |
| Structural integration and candidate | Plan |
| Rejection on provenance or schema grounds | Plan (INTEGRATION_BLOCK) |
| Epistemic or method review | Mirror |
| Uncertain MAJOR classification | Mirror (fail-closed) |
| CANONICAL_BATCH_COMMIT | Orchestrator (unique holder of the ACTIVE lease) |
| WORK_COMMIT | Each actor, on their own branch, at milestone granularity |
| Spending, MAJOR approval and governance | Operator |
| Overall strategy | Operator |
| Routine HUMAN_REQUIRED classification | Orchestrator |
| Challenge adjudication | Orchestrator, with rationale |
| APPLICABLE_GOVERNANCE_FINGERPRINT composition [v3.1.1] | Plan (governed change) |
| Learning lifecycle | Mirror for epistemic curation, Plan for durable records |
| Changes to Mirror's rubric or methods | Requires independent validation (G.2) |
| Promotion from BOOTSTRAP_CONTROLLER to Orchestrator | Annex I protocol, which requires recorded designation |

> **AMENDMENT 2026-09-05 — `DEC-20260905-AGILE-HARNESS-MODE` (operator decision, H.1 rows
> “Spending, MAJOR approval and governance” and “Overall strategy”).** The table above is
> the frozen text. The rows below **replace** the corresponding rows above wherever they
> conflict. The operating rule is
> [`framework/instruction/LEGEND_CORE.md` §21e AGILE OPERATING MODE](../framework/instruction/LEGEND_CORE.md#21e-agile-operating-mode).
>
> | Decision | Authority (as amended 2026-09-05) |
> |---|---|
> | Structural integration and candidate | The **author** lands their own task branch on `main` at task end. Harness Engineering (`plan`) lands harness changes at T0. INTEGRATION_CANDIDATE is optional |
> | CANONICAL_BATCH_COMMIT | The holder of the `BATCH_COMMIT` task, under `LINT`, one batch at a time, independent of the lease |
> | WORK_COMMIT | Every actor, on their task branch **or directly on `main`**, at milestone granularity |
> | Landing on `main` (merge of own branch) | The author, without a Mirror, HUMAN_APPROVAL or gate precondition |
> | Harness changes (framework/, governance/, roles/, scripts/, .claude/, deployment/, BOOTSTRAP.md, CLAUDE.md, AGENTS.md) | Harness Engineering (`plan`), at T0, or anyone it assigns |
> | Weekly harness scouting (GitHub, Hugging Face, Nature portfolio) | Junior Harness Engineer (`junior-harness`) proposes. Harness Engineering decides ADOPT / TRIAL / WATCH / REJECT |
> | Worktree provisioning and clean removal, and `git branch -d` of a merged branch | Every actor, for their own worktree and branches |
> | Spending, MAJOR approval and governance | The operator retains authority over spending and the matters RESERVED in §21d. Harness changes are outside MAJOR approval |
> | Epistemic or method review | Mirror, **ex post and on request**. Review is outside the prerequisites |

### H.2 · GOVERNANCE_VERSION and fingerprint **[v3.1.1]**

The current version is **3.1.1**. A macro-upgrade increments the version and sends GOVERNANCE_UPDATE, which requires an ACK. A mismatch suspends assignments in the affected area. At rehydration, state the version and verify the fingerprint. `GOVERNANCE_VERSION` supports global audit. `APPLICABLE_GOVERNANCE_FINGERPRINT` determines resume compatibility for each actor or task class (composition is set by Plan, schema in A.6). Use the `Governance version ACK` and `Fingerprint` columns in the inventory.
