---
artifact: LEGEND governance — ANNEX A · TASK CONTRACT
governance_version: 3.1.1
status: FROZEN
normative: yes
materialized_by: plan
materialized_on: 2026-08-16
materialized_from: operator-supplied annex text, transmitted verbatim
body: GOVERNANCE_v3.1.1.md
plan_defined_parameters: RETRY_POLICY on_exhaust default (A.1); APPLICABLE_GOVERNANCE_FINGERPRINT
  composition (A.6) — see plan_defined_parameters.md
---

> **Translation note (2026-12-06, operator order).** This file was translated into English in place.
> The Italian original, including the text "exactly as supplied" that the note below refers to,
> stays in git history at commit `28613dd37`.

> **Materialization note (Plan).** The text below is the annex exactly as supplied. Nothing was
> added, summarized or reordered. Where the annex delegates a value to Plan, that value is
> defined in [`plan_defined_parameters.md`](plan_defined_parameters.md) and never inline here.

---

## ANNEX A — TASK CONTRACT

### A.1 · TASK_ASSIGNMENT **[v3.1.1: +INTERACTION_MODE, +RETRY_POLICY, +MILESTONE_PLAN]**

```
TASK_ID / DIRECTIVE_VERSION (increments on every change, incl. OPERATOR_OVERRIDE with origin: OPERATOR)
GENERATION (increments on every reassignment) / OWNER (ACTOR_ID) / PRIORITY
OBJECTIVE / SCOPE / ACCEPTANCE_CRITERIA (verifiable) / DEPENDENCIES
CONTEXT_POLICY: SOURCE_FIRST | QUESTION_DRIVEN | SYNTHESIS | EXPLICIT_OPERATOR_REQUEST   [2026-09-26]
REVIEW_REQUIREMENT (Ladder floor, Annex C)
INTERACTION_MODE: AUTONOMOUS_COMPLETE | QUESTIONS_ALLOWED | SINGLE_TURN        [E6]
RETRY_POLICY: max_attempts / retryable error classes /
              on_exhaust: REASSIGN | PARK | ESCALATE (default defined by Plan) [E7]
MILESTONE_PLAN: the expected durable milestones of the task — each with the verifiable
                durable evidence it must leave (receipt, output, registry,
                checkpoint). Defines the granularity of WORK_COMMIT and idempotence [E2]
DELIVERABLE (artifact + worktree/branch) / CURRENT_STATE (durable pointer)
INTERNAL_EDGES: the relations among the members of the lot, resolved BEFORE the assignment   [2026-09-10]
```

**`INTERNAL_EDGES`** — a lot whose members cite one another, or share a container, an author or
a reagent, is to be read as one set and **declared as such at M0, not discovered at M5**. The
sharpest `compression` finding of the 2026-09-09 sweep exists only because two papers
happened to fall in the same wave, and the reader *"stava per scrivere il primo dossier come se stesse in
piedi da solo"* [was about to write the first dossier as if it stood on its own]. Baseline: **0 contracts out of 3** carried the block, while at least **4 real edges**
existed. It is generated with a single query over data the dispatch already has:

```bash
python3 framework/scripts/lot_internal_edges.py --from-contract <contratto> --json
```

The block also names the members that are **not screenable**: a paper whose reference list is not
deposited does not "cite nothing", and collapsing the two states is the worst error class that
this repository has measured. A `SAME_CONTAINER` edge is not decoration — the introduction by
an editor **does not cite** the chapter it introduces, and a detector based on citations alone
would report 3 edges out of 4 while looking complete.

**`CONTEXT_POLICY`** — mandatory when the task sends a reader to a full text: it states what
the reader keeps of LEGEND's prior knowledge while reading. Values and semantics are those
of [`fulltext_read_receipt.md` § *Before reading: context policy*](../framework/protocols/fulltext_read_receipt.md#before-reading-context-policy),
only recalled here. A contract that states LEGEND's current answer is `QUESTION_DRIVEN`,
never `SOURCE_FIRST`. The slot exists because the M1 audit (2026-09-26,
[`m1_adoption_audit_20260926.md`](design_records/m1_adoption_audit_20260926.md)) found the
declaration in **0/42** sessions: the rule said *"nello `SCOPE` del contratto"* [in the `SCOPE` of the contract], but the
contract had no place to write it.

### A.1b · WAVE_n_RESULT — and the two keys that §21c produces **[added 2026-09-10]**

A task that unfolds over several waves writes the state of each one in its own contract. Every
`WAVE_n_RESULT` mandatorily carries, even when they are empty:

```
WAVE_n_RESULT:
  ...                        (outcome, sources closed, artifacts, commits)
  DEFAULTS_TAKEN: [ { condition, default_taken, why_safe, what_would_have_differed }, ... ]
  STOP_LOG:       [ { reason_class: 1|2|3, asked, waited, outcome, question? }, ... ]
```

**This line does not modify §21c**, which is reserved to the operator and stays intact: the STOP POLICY
already requires both to be recorded. Only *where* they land changes. On 2026-09-09 the safe
default mechanism held for ten unattended hours across eleven waves, and the next day a grep
over the whole repository found `DEFAULTS_TAKEN` in **two** files: the brief that imposes it and a
commit candidate. All the rest lived in the final messages to the coordinator, that is, in transcripts.
The task contract is instead the surface that the actor already writes at every wave and that survives
the death of the session — three waves out of eleven were terminated by rate limits and their
contracts remained readable.

Intended side effect: the number of defaults taken per wave becomes measurable, and **an actor
that declares zero defaults after ten unattended hours becomes visible as the anomaly it
probably is.**

Measure: `python3 framework/scripts/attribution_census.py --queue`. Baseline as of 2026-09-10:
**0 waves out of 11** carry the two keys.

### A.1c · AUTHORISED_QUEUE — the mandate as a schema, not prose **[added 2026-09-30]**

A multi-objective mandate (a goal, a roadmap, a work queue) lives in the contract of the task that
executes it, in a block whose key starts with `AUTHORISED_QUEUE`. No second registry. The block is
machine-readable: `framework/scripts/mandate_continuity.py` derives from it the continuity verdict
of `cross_session_transport.md` §12.

```
AUTHORISED_QUEUE_<date>:
  MANDATE_STATE: OPEN | COMPLETE | PAUSED | CANCELLED        (absent = OPEN)
  OBJ_<id>:
    order: <integer>
    steps:
      - step: <text>
        status: TODO | IN_PROGRESS | DONE | BLOCKED
        evidence: <durable pointer>       required when DONE
        blocker: <named impediment>       required when BLOCKED
        unblock: <what dissolves it>      recommended when BLOCKED
```

Reading rules, each one where the 2026-09-14 queue closed itself: a bare-string step is
unreconciled and counts `TODO`; a `BLOCKED` step without a named blocker is not blocked; a `DONE`
step without an evidence pointer holds the session for the pointer, not for the work
(`EVIDENCE_PENDING`); an objective with no `steps` list makes the record `MALFORMED`, never empty
or complete; every `OPEN` block binds and their steps add up; `MANDATE_STATE: COMPLETE` against
executable, unevidenced or blocked steps is `INCONSISTENT_COMPLETE`; `PAUSED` and `CANCELLED` are
the operator's and release against any state. The verdict is `CONTINUE` while a step is `TODO` or
`IN_PROGRESS`, `ALL_BLOCKED` when every remainder is named-blocked (the mandate stays incomplete),
`COMPLETE_PENDING` when every step is `DONE` with evidence. An actor writes `COMPLETE` only on a
closed queue; `DEFAULTS_TAKEN` and `STOP_LOG` (A.1b) stay where they are. The complete rules and
their tests live in `framework/scripts/mandate_continuity.py` and its suite.

### A.2 · TASK_ACK

`TASK_ID / DIRECTIVE_VERSION / GENERATION / ACCEPTED | REJECTED(reason → CHALLENGE, Annex F)`. No work without an ACK; ACK missing within the timeout → resend (Annex B).

### A.3 · TASK_CLAIM

Assigned ≠ claimed. After the ACK, a durable claim before starting: `TASK_ID / GENERATION / ACTOR_ID / timestamp / durable pointer`. **At most ONE valid claim per TASK_ID + GENERATION.**

```
GUARANTEE:  uniqueness by organisational construction — single-assigner (Orchestrator) + durable claim record
FAILURE:    double claim on concurrent reassignment or stale rehydration (no filesystem lock)
DETECTION:  second claim on the same TASK_ID+GENERATION → CLAIM_CONFLICT at write time or at Plan's reconciliation
RECOVERY:   Orchestrator adjudicates; the other actor receives TASK_CANCEL or a new generation; duplicates are inventoried, never silently lost
```

### A.4 · TASK_GENERATION — anti-zombie

> Versioned ownership. A rehydrated actor MUST verify generation, directive version **and checkpoint compatibility (A.6)** before resuming. Stale → do NOT continue, ask for the state.

### A.5 · Task states **[v3.1.1: +AWAITING_APPROVAL]**

```
ASSIGNED → ACKED → CLAIMED → IN_PROGRESS → (BLOCKED | AWAITING_APPROVAL) → IN_PROGRESS
        → COMPLETE | CANCELLED | REASSIGNED(gen+1) | PARKED
```

`AWAITING_APPROVAL` (E3, ≈ A2A input-required): the task parks at the exact point with a checkpoint (A.6) and resumes without redoing work (A.7). Every transition is durable state + event (Annex J).

### A.6 · CHECKPOINT — formal object **[v3.1.1, E1 with fingerprint correction]**

```
CHECKPOINT_ID / ACTOR_ID / TASK_ID + DIRECTIVE_VERSION + GENERATION
APPLICABLE_GOVERNANCE_FINGERPRINT: hash of the governance artifacts PERTINENT
    to the actor/task class — ROLE_CONTRACT_HASH + applicable annexes/sections,
    according to the COMPOSITION DEFINED BY PLAN per role/task class
GOVERNANCE_VERSION: (audit only — does NOT decide compatibility)
MILESTONES_REACHED: references to the MILESTONE_PLAN with durable evidence for each
DURABLE_POINTERS / TIMESTAMP
```

Write triggers: at every durable milestone reached; before rotation (§36.4 of the body); on entering AWAITING_APPROVAL or PARKED.

**Rejection rule (MAF pattern):** a rehydration that finds incompatible directive_version, generation or **fingerprint** does NOT resume — it reports and asks Orchestrator for the state. A governance change that is NOT pertinent (fingerprint unchanged) does not invalidate the checkpoint even if GOVERNANCE_VERSION has changed: the global version is audit, the fingerprint is compatibility.

```
GUARANTEE:  no silent resumption under a superseded contract or superseded pertinent rules;
            no needless invalidation for non-pertinent changes
FAILURE:    (a) checkpoint not written before the crash → restart from the last valid one (accepted loss);
            (b) fingerprint composition badly calibrated: too broad → needless invalidations,
                too narrow → resumption under changed rules
DETECTION:  (a) checkpoint absent/old at rehydration; (b) Mirror monitors the rate of
            invalidations and the cases of resumption later contested
RECOVERY:   (a) request the state from Orchestrator → confirmation or new contract;
            (b) Plan recalibrates the fingerprint composition (governed change)
```

### A.7 · IDEMPOTENT RESUME **[v3.1.1, E2 with milestone correction]**

> *Completed work is not repeated.* Before re-executing a step after resume/retry, the actor checks in durable state whether the milestone evidence already exists; if it exists, it skips and records `RESUMED_FROM_MILESTONE`.

**The idempotence boundary is the SIGNIFICANT DURABLE MILESTONE** (defined in the MILESTONE_PLAN), NOT every mutating operation. A significant step must leave verifiable durable state; the WORK_COMMIT groups coherent milestones at the granularity of the plan — commit noise is forbidden as much as volatile work. The receipt-ledger pattern ("the ledger decides whether a paper has been read") is the founding case.

```
GUARANTEE:  no double work on milestones that are already durable
FAILURE:    work completed but not yet durable at the crash → it will be redone (accepted base case);
            milestones too large → more work redone; too fine → commit noise
DETECTION:  existence of the evidence in durable state; Mirror observes the redone/total ratio
RECOVERY:   skip + RESUMED_FROM_MILESTONE; Plan/Orchestrator recalibrate the MILESTONE_PLAN in subsequent contracts
```
