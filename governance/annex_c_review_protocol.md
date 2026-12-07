---
artifact: LEGEND governance — ANNEX C · REVIEW PROTOCOL
governance_version: 3.1.1
status: FROZEN
normative: yes
materialized_by: plan
materialized_on: 2026-08-16
materialized_from: operator-supplied annex text, transmitted verbatim
body: GOVERNANCE_v3.1.1.md
---

> **Materialization note (Plan).** The first materialization transcribed the operator’s text verbatim.
> This edition translates its wording. The original is available at Git commit `f6aff4413`.

---

## ANNEX C — REVIEW PROTOCOL

### C.1 · Review Ladder and floors

`R0 · R1 PEER · R2 INDEPENDENT (semi-blind) · R3 TRIADIC · R4 METHOD (Mirror) · R5 CROSS-MODEL (Codex)`.

| Class | Floor |
|---|---|
| Routine L1 observation | R0 |
| Important L2 inference | R1 |
| Inference actionable for therapy | R2 |
| Persistent scientific disagreement | R3 |
| Inference process that changes the method | R4 |
| **Contradiction, correction or replacement of a persisted `verbatim_locator`** | **R4** |
| Specified cross-model cases | R5 |

Review may move upward. Moving below the floor requires a recorded rationale.

> **Row added on 2026-09-10.** The audit covers only the contradicted triples. Its cost is limited by
> how often this occurs, measured at 3 occurrences in eleven waves
> (`disease-models/wwox/analysis/orchestration_reviews/2026-09-09_actor_retrospective.md`
> § 9.1). Readers are most confident when they believe they are correcting a mistake in a
> persisted locator. In the 2026-09-09 sweep, an **incorrect correction of an accurate locator**
> justified from the pixels encountered no gate because the change affected no
> `consolidated baseline` claim, and no auditor was convened. Automated checks caught **zero**
> of the six near misses that almost entered the record (§ 5.2).
> See `.claude/skills/legend-locator-audit/SKILL.md` for the trigger and procedure.

### C.2 · Review format

```
REVIEW_ID / OBJECT (claim id / CANDIDATE_CONTENT_HASH / directive id) / LEVEL / REVIEWER / AUTHOR / ADJUDICATOR
STEELMAN (required, before objections)
EVIDENCE_FOR / EVIDENCE_AGAINST / ALTERNATIVES_CONSIDERED / KEY_OBJECTIONS
VERDICT: CONFIRMED | WEAKENED | REFINED (+REFINED_FORMULATION) | REFUTED
REVIEWER_CONFIDENCE / RESIDUAL_UNCERTAINTY / EVIDENCE_NEEDED
WHAT_WOULD_CHANGE_MY_MIND (required, state what would falsify the finding)
AUTHOR_RESPONSE (required. Silence does not count as acceptance)
```

CONFIRMED means the reviewer found no defect in the available evidence bundle.

### C.3 · Review rules

Only the Orchestrator opens reviews. Rotate reviewers. For important reviews, AUTHOR ≠ REVIEWER ≠ ADJUDICATOR. The reviewer must have contributed no evidence. Hold at most 2 rounds, then adjudicate. Each Scientist can handle one active review at a time. Semi-blind review means `independence by task framing, not by information barrier`. `DISAGREEMENT_UNRESOLVED` is a valid outcome with an explanation.

### C.4 · Review objects

`EVIDENCE → Scientist + Plan/provenance · INFERENCE → peer Scientist · SYSTEM → Mirror`.
