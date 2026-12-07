---
artifact: LEGEND governance — ANNEX J · RUNTIME CONTROL PLANE
governance_version: 3.1.1
status: FROZEN
normative: yes
materialized_by: plan
materialized_on: 2026-08-16
materialized_from: operator-supplied annex text, transmitted verbatim
body: GOVERNANCE_v3.1.1.md
plan_defined_parameters: EVENT LEDGER one-writer design, option (a) or (b) (J.1) — see plan_defined_parameters.md
referenced_by: the CLAUDE.md of every worktree (J.0 is the consolidated guarantees table)
---

> **Materialization note (Plan).** The first materialization transcribed the operator’s text verbatim.
> This edition translates its wording. The original is available at Git commit `f6aff4413`. J.0 is the table the body's transversal GUARANTEE rule points
> at: no document and no actor may describe these mechanisms in stronger vocabulary than the
> compensating protocol beside them.

---

## ANNEX J — RUNTIME CONTROL PLANE

### J.0 · Guarantees the system lacks — consolidated normative table **[v3.1.1, E10]**

The CLAUDE.md files reference this table. It lists guarantees absent from the file and worktree-based LEGEND runtime.

| Absent guarantee | Compensating procedure (see G/F/D/R) |
|---|---|
| Atomic task checkout (lock) | Single assigner, claim record and conflict detection (A.3) |
| Exactly-once delivery or guaranteed delivery | ACK, MESSAGE_ID deduplication, resend and DIAGNOSE (B.3, F.4) |
| Transactional workflow state with automatic replay | Documented snapshot and restore (D.4), plus idempotent checkpoint and resume (A.6–A.7) |
| Automatic failure detection and restart | Heartbeat, DOWN and operator reopening (§36 of the body) |
| Runtime-enforced RBAC (interactive actors) | Written authority matrix, audit and event ledger (H.1, J.1) |
| Guaranteed singleton (compare-and-swap) | Lease record, detection of duplicate ACTIVE leases and stop condition (I.3) |

All documents and actors must describe these mechanisms within the limits of their compensating procedures.

### J.1 · ACTIVITY / EVENT LEDGER — strictly append-only **[v3.1.1, E8 with correction]**

Event format.

```
EVENT_ID / timestamp / ACTOR_ID / TASK_ID / EVENT_TYPE / OBJECT / DURABLE_POINTER
CLOSES_EVENT_ID: (closure events only, referencing the opening event they close)
```

Minimum types: `TASK_ASSIGNED, TASK_ACKED, TASK_CLAIMED, TASK_COMPLETE, TASK_CANCELLED, CHECKPOINT_WRITTEN, RESUMED_FROM_MILESTONE, REVIEW_OPENED, REVIEW_CLOSED, WORK_COMMIT, CANDIDATE_CREATED, BATCH_COMMITTED, BATCH_ABORTED, ACTOR_DOWN, ACTOR_ACTIVE, LEASE_ACQUIRED, LEASE_STALE, HUMAN_REQUIRED_OPENED, APPROVAL_RESOLVED, LEARNING_PROMOTED, GOVERNANCE_UPDATED, DISSENT_OPENED, CHALLENGE_ADJUDICATED`.

**Strict append-only behavior.** Existing events are immutable, including when a closure is recorded. The **closure event** links back to the opening event via `CLOSES_EVENT_ID`. A `closed_by` field is permitted only in the **derived or replayed view** built by Plan. “State changes by appending events, never by mutating.”

**Authority.** The consolidated ledger can be replayed to reconstruct the runtime view. In a conflict, **repository state is authoritative**. Use the ledger for audit and analysis.

**Single-writer design (Plan decides).** Either (a) each actor writes events in its own worktree and Plan consolidates them into a derived canonical view, or (b) events are derived from commits and acknowledged messages. Both options require append-only records and prohibit shared multi-writer files.

```
GUARANTEE:  events are immutable and attributed, with outcomes traceable via CLOSES_EVENT_ID. Replay is possible
FAILURE:    missing events (actor crashed before append), delayed consolidation, opening without closure
DETECTION:  compare the ledger with durable state (a gap identifies a missing event)
            → Mirror retrospectively reviews openings whose closure is overdue
RECOVERY:   Plan reconstructs from durable state and marks RECONSTRUCTED
            Reconstructed closure events also carry CLOSES_EVENT_ID
```

Mirror primarily analyzes the laboratory through the ledger, without having to consult 50 chats. Derive the autonomy ledger and review yield from it. Chats remain available for human inspection.

### J.2 · Actor and laboratory state machines

```
ACTOR: BOOTSTRAPPING → ACTIVE ⇄ (IDLE | RUNNING) ; RUNNING → BLOCKED | AWAITING_APPROVAL → ACTIVE
       ACTIVE → DEGRADED (rotation) | DOWN (timeout) | PAUSED (operator) | RETIRED
LAB:   BOOTSTRAP | OPERATIONAL | ORPHAN (cause: orchestrator DOWN) | SUSPENDED
```

ORPHAN is a LAB state. Every transition creates an event (J.1) and updates the durable roster.

### J.3 · HUMAN_APPROVAL_QUEUE **[v3.1.1: detailed outcomes E3 and clause E4]**

```
APPROVAL_ID / REQUESTED_BY (ACTOR_ID) / TYPE (MAJOR | SPEND | DESTRUCTIVE | GOVERNANCE | STRATEGIC)
OBJECT (e.g. CANDIDATE_CONTENT_HASH + BASE_HEAD, spending item, operation)
RATIONALE / REQUESTED_AT
STATE: PENDING | APPROVED | APPROVED_WITH_MODIFICATION | DENIED | REVISION_REQUESTED
RESOLUTION (who, when, notes. For APPROVED_WITH_MODIFICATION, update directive_version on
            the affected task. For DENIED, send the rationale to the requesting actor)
```

Every HUMAN_REQUIRED creates a queue item. The rest of the lab continues. The affected task enters `AWAITING_APPROVAL` with a checkpoint and resumes idempotently (A.5–A.7). DAILY_BRIEF presents `PENDING HUMAN DECISIONS`. REVISION_REQUESTED on a candidate goes to Plan and requires a new hash and new reviews. Approval cites the exact hash (gate 5).

> **APPROVAL ≠ AUTHORIZATION (E4).** Approval authorizes the intent. Execution still requires GATE 0–5, the stop conditions and the authority matrix. A MAJOR approval with a dirty root still means NO BATCH.

### J.4 · COST_POLICY

```
DEFAULT_EXTERNAL_SPEND = 0
paid operation → HUMAN_APPROVAL (TYPE: SPEND) → approved BUDGET_ENVELOPE
BUDGET_ENVELOPE: APPROVAL_ID / scope / cap / validity / recorded spending (J.1 events)
budget exhausted or expired → new approval. All spending stays within the approved envelope
```

The cost stop condition enforces this policy fail-closed.
