---
artifact: LEGEND governance — ANNEX F · CHALLENGE & DISSENT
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

## ANNEX F — CHALLENGE & DISSENT

### F.1 · Severity

`ADVISORY (comply and record) | MATERIAL (communicate first. On timeout, follow the original directive and record the outcome) | GOVERNANCE_BLOCK (stop and escalate)`.

### F.2 · ORCHESTRATOR_CHALLENGE

`CHALLENGE_ID / TASK_ID / DIRECTIVE_ID / ISSUE / EVIDENCE / RISK / ALTERNATIVE / SEVERITY`. The adjudicator must record the rationale for `ACCEPT | MODIFY | OVERRIDE_WITH_RATIONALE | ESCALATE`.

### F.3 · Lifecycle

`OPEN → ACCEPTED | OVERRIDDEN → VALIDATED_LATER | INVALIDATED_LATER → PROMOTED_TO_LEARNING | CLOSED`. Mirror asks which classes of dissent Orchestrator tends to OVERRIDE that are then VALIDATED_LATER. Mirror assesses the history without exercising a prior veto.

### F.4 · Non-compliance and DIAGNOSE

```
ACKed instruction not executed
        ↓
DIAGNOSE (required):
  1. delivery/runtime failure? (truncated turn, permission prompt, crash, degraded session)
  2. context failure? (incomplete rehydration, stale generation, incompatible checkpoint [v3.1.1])
  3. task contract ambiguity? (unverifiable acceptance criteria or INTERACTION_MODE inconsistent
     with expected behavior [v3.1.1])
  4. actual refusal?
        ↓
Only (4), repeated after clarification → NON_COMPLIANT → HUMAN_REQUIRED
(1)-(3) → technical recovery or clarification of the contract
```
