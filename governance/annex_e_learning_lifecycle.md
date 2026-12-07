---
artifact: LEGEND governance — ANNEX E · LEARNING LIFECYCLE
governance_version: 3.1.1
status: FROZEN
normative: yes
materialized_by: plan
materialized_on: 2026-08-16
materialized_from: operator-supplied annex text, transmitted verbatim
body: GOVERNANCE_v3.1.1.md
plan_defined_parameters: role-specific ACTIVE_LESSONS size budgets (E.5) — see plan_defined_parameters.md
---

> **Materialization note (Plan).** The first materialization transcribed the operator’s text verbatim.
> This edition translates its wording. The original is available at Git commit `f6aff4413`. Where the annex delegates a value to Plan, that value is
> defined in [`plan_defined_parameters.md`](plan_defined_parameters.md) and never inline here.

---

## ANNEX E — LEARNING LIFECYCLE

### E.1 · State machine

`OBSERVED → LOCAL → PROVISIONAL → VALIDATING → PROMOTED | REJECTED | SUPERSEDED | EXPIRED`

### E.2 · LEARNING_INDEX (Plan maintains the record and Mirror curates its evidence)

```
LEARNING_ID / ORIGIN_ACTOR / FIRST_OBSERVED / LAST_OBSERVED / EVIDENCE_COUNT
CONFIRMATION_CLASSES: {actor, session, class} where class ∈ ORIGINAL_OBSERVATION | REPLICATION | EXPOSURE_AFTER_BROADCAST
SCOPE / STATUS / OWNER / AFFECTED_WORKFLOW / EXPIRY_OR_REVIEW_DATE
```

Only ORIGINAL_OBSERVATION and REPLICATION count in full. BEST_PRACTICE_CANDIDATE requires ≥2 confirmations in those two classes or 1 confirmation with Mirror validation. If a similar entry exists, record the confirmation and its class. Mirror adjudicates conflicts and gives the rationale for marking an entry SUPERSEDED.

### E.3 · PROVISIONAL_OPERATIONAL_PRACTICE

`PRACTICE_ID / HYPOTHESIS / APPLIES_TO / STARTED / EVIDENCE_EXPECTED / SUCCESS_CRITERION / FAILURE_CRITERION / EXPIRY / ROLLBACK`. At expiry, record `PROMOTE | REJECT | EXTEND_WITH_REASON`. Provisional status is time-limited.

### E.4 · Change isolation (VALIDATING only)

Preregister `prediction / metric / falsifier / rollback`. LOCAL findings can arise spontaneously.

### E.5 · Active-learning compression, guarantees and budget **[v3.1.1, E9]**

`RAW ARCHIVE → Mirror clustering → ACTIVE LESSONS → role-specific subset → rehydration`.

The guarantees are (1) a **lossless RAW archive** that preserves the original records during clustering, and (2) a **`derived_from: [LEARN-###, …]`** field for every ACTIVE_LESSON so that Mirror preserves the original history. Plan sets a size budget for each role-specific subset. If the subset exceeds the budget, Mirror compresses or demotes lessons and preserves the RAW archive. Material changes to clustering or selection count as MIRROR_METHOD_CHANGE (G.2).

```
GUARANTEE:  actor context does not silently grow back. Provenance remains traceable
FAILURE:    a narrow budget excludes useful lessons. Compression may lose nuance
DETECTION:  repeated errors on learned patterns (Mirror retrospectives) or requests from actors
RECOVERY:   Plan recalibrates the budget or Mirror revises the subset (via G.2 for material changes)
```

### E.6 · Session Learning Record

`Session / Date / ACTOR_ID / Role / Task(id+ver+gen)` + `WORK COMPLETED / PROBLEMS / SOLUTION / LEARNING / MICRO-UPGRADE / IMPACT / CLASSIFICATION / SCOPE / EVIDENCE / LEARNING_ID (+CONFIRMATION_CLASS)`. Persist via WORK_COMMIT at milestone granularity (A.7).
