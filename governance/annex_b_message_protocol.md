---
artifact: LEGEND governance — ANNEX B · MESSAGE PROTOCOL
governance_version: 3.1.1
status: FROZEN
normative: yes
materialized_by: plan
materialized_on: 2026-08-16
materialized_from: operator-supplied annex text, transmitted verbatim
body: GOVERNANCE_v3.1.1.md
plan_defined_parameters: ACK timeout (B.3); HEARTBEAT cadence (B.3) — see plan_defined_parameters.md
---

> **Materialization note (Plan).** The first materialization transcribed the operator’s text verbatim.
> This edition translates its wording. The original is available at Git commit `f6aff4413`. Where the annex delegates a value to Plan, that value is
> defined in [`plan_defined_parameters.md`](plan_defined_parameters.md) and never inline here.

---

## ANNEX B — MESSAGE PROTOCOL

### B.1 · Envelope

`MESSAGE_ID / TASK_ID / ACTOR_ID (identity) / FROM (runtime reference, routing) / TO (reference) / TYPE / STATE_CHANGE: yes|no / DURABLE_POINTER`.

### B.2 · Message types

```
TASK_ASSIGNMENT · TASK_ACK · TASK_CLAIM · STATUS_UPDATE · BLOCKER · TASK_COMPLETE · TASK_CANCEL · HANDOFF
DISSENT · ORCHESTRATOR_CHALLENGE
REVIEW_REQUEST · REVIEW_OPENED · REVIEW_RESULT · UNRESOLVED_CONFLICT
SESSION_LEARNING · GOVERNANCE_UPDATE · HUMAN_REQUIRED · OPERATOR_OVERRIDE · HEARTBEAT
```

### B.3 · Reliability

`STATE_CHANGE: yes` requires an ACK within the timeout set by Plan. A missing ACK triggers a resend, deduplicated by MESSAGE_ID. A second failure triggers BLOCKER.

```
GUARANTEE:  delivery of a state-changing message requires an ACK
FAILURE:    ACK sent but work never started (observed classes: truncated turn, permission prompt). Duplicates after resending
DETECTION:  HEARTBEAT without TASK_CLAIM/STATUS within the window. Deduplicate using MESSAGE_ID
RECOVERY:   DIAGNOSE (Annex F.4). Classify runtime failures as technical failures
```

Each actor sends HEARTBEAT to the Orchestrator at the fixed cadence set by Plan. This drives the DOWN timeout. Record BROADCAST receipts in the roster. Affected areas require an ACK before assignment.

### B.4 · Anti-flooding

Send messages for state changes, decisions, blockers, review outcomes and learning. Keep routine discussion local. In an authorized interaction (§20.3), actors can talk directly. Send only the opening, outcome or unresolved conflict to the Orchestrator.

### B.5 · A2A mapping **[v3.1.1, E5b — interoperability]**

```
ASSIGNED≈submitted · IN_PROGRESS≈working · AWAITING_APPROVAL/BLOCKED≈input-required ·
COMPLETE≈completed · CANCELLED≈canceled · REJECTED(ACK)≈rejected · (failure→failed via RETRY_POLICY on_exhaust)
```

This mapping documents correspondence for future interoperability. Keep using the established LEGEND terms.
