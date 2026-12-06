# LEGEND GOVERNANCE v3.1 — TARGETED HOSTILE PRIOR-ART REVIEW
## Cross-framework matrix and proposed amendments (max 10)

> **Translation note (2026-12-06, operator order).** Translated into English in place; the Italian
> original stays in git history at commit `28613dd37`.

**Mandate:** review of the current governance against Paperclip, Microsoft Agent Framework (MAF), Google ADK 2.0, A2A, OpenHands, Agno, Pydantic AI, Letta (identity/memory only). Extract patterns, not dependencies. No runtime migrations. Every ADAPT with GUARANTEE / FAILURE MODE STILL POSSIBLE / DETECTION / RECOVERY.

**Sequence note:** the review is performed on **v3.1** (which has already absorbed Paperclip), not on v3.0: it serves as pre-freeze validation. Possible outcome: freeze 3.1, or issue 3.1.1 with the accepted amendments.

**State of the sources (primary verification, Aug 2026):**
- Paperclip — GitHub repo verified (previous turn): atomic checkout, approval queue, budget hard-stop, org chart, export/import. ✔
- MAF — Microsoft Learn docs: checkpoint per superstep, resume with structure verification (hash: different graph → resume REFUSED), Durable Extension "completed calls aren't repeated"; third-party criticism: no native failure detection/lease. ✔
- ADK 2.0 — stable 19/05/2026: Workflow Runtime (retry, state, HITL, nested), Task API with Chat/Task/SingleTurn modes. ✔
- A2A — Linux Foundation spec: Agent Card, task lifecycle `submitted, working, input-required, completed, failed, canceled, rejected`, messageId for dedup, push notifications. ✔
- OpenHands — append-only event stream as backbone and memory; "state changes by appending events, never by mutating"; replay-by-construction; V1: the only mutable object = ConversationState. ✔
- Pydantic AI — deferred tools with `requires_approval`, ApprovalRequired, DeferredToolResults per tool_call_id (APPROVED, also with modified arguments | DENIED with a message); durable execution (Temporal/Restate/DBOS/Prefect) with replay that does NOT re-execute completed steps; security note: approval does not replace authorization inside the action. ✔
- Letta — memory blocks with label and **character budget**, attached/detached, shared blocks, block checkpointing/versioning; Agent File (.af) for portable serialization; third-party criticism: blocks rewritten in place = weak provenance (LEGEND already avoids this with lossless+derived_from). ✔
- **Agno — NOT independently verified** in this review (secondary description only: control plane, RBAC, approval, audit). Its rows are marked ⚠ and the deep dive is in the DEFER register. No amendment rests on Agno alone.

---

## PART 1 — HONEST PREMISE: SERVER-BACKED GUARANTEES THAT LEGEND DOES NOT HAVE

| Guarantee | Who has it | LEGEND file/worktree-based |
|---|---|---|
| Atomic task checkout (lock) | Paperclip (server) | NO — single-assigner + claim record + conflict detection (A.3) |
| Exactly-once / guaranteed delivery | A2A push, broker | NO — ACK + MESSAGE_ID dedup + resend (B.3) |
| Transactional workflow state + automatic replay | MAF Durable, Temporal/Restate | NO — snapshot + documented manual restore (D.4) + rehydration |
| Failure detection + automatic restart | Temporal; NOT standard MAF | PARTIAL — heartbeat + DOWN + operator reopens (§36.4) |
| RBAC enforced at runtime | Agno ⚠, Paperclip | NO for interactive actors — textual authority + audit (measured: enforcement only on some surfaces) |
| Guaranteed singleton (CAS) | server DB | NO — lease record + double-ACTIVE detection + stop condition (I.3) |

This table becomes **amendment 10**: today these facts are scattered across the G/F/D/R blocks; consolidate them in a single citable point.

---

## PART 2 — MATRIX BY PRIMITIVE

Columns: v3.1 design → relevant prior art → uncovered failure mode → verdict → amendment.

| # | Primitive | LEGEND v3.1 | Prior art | Uncovered failure mode | Verdict | Am. |
|---|---|---|---|---|---|---|
| 1 | First-run bootstrap | Part 0 + Annex I: BOOTSTRAP_CONTROLLER → qualification → lease | Paperclip CEO-first; A2A lifecycle Creation (card published before the service) | none material; A2A confirms "identity published before operation" | **KEEP** | — |
| 2 | Actor identity | ACTOR_ID ≠ SESSION_REF + registry I.4 | A2A Agent Card (identity + capabilities + skills); Letta .af | the registry does not declare CAPABILITIES: Orchestrator assigns by presumed role, not by declared and verified capabilities | **ADAPT** | E5 |
| 3 | Singleton Orchestrator | Lease with heartbeat/expiry/STALE/reacquisition (I.3, G/F/D/R) | MAF: no lease (their gap); Paperclip: server-side | the race on reacquisition is already honestly declared | **KEEP** | — |
| 4 | Assignment/ACK/claim/generation | Annex A complete | Paperclip atomic checkout; ADK Task API; A2A task object | the Task Contract does not declare whether the actor CAN stop with questions (interaction mode) | **ADAPT** | E6 |
| 5 | Task concurrency | claim + generation, honest G/F/D/R | Paperclip execution locks | already covered at the level honestly possible | **KEEP** | — |
| 6 | Messaging | Annex B: envelope, types, ACK, dedup | A2A: messageId dedup (identical), input-required, push | state nomenclature incompatible with the de facto standard → future interop cost | **ADAPT** (nominal map, not renaming) | E5 |
| 7 | Heartbeat | B.3, feeds DOWN | Paperclip heartbeats (wake-model: REJECT); MAF: absent | none | **KEEP** | — |
| 8 | Actor/Lab state | J.2 (ORPHAN as LAB_STATE) | A2A task states; Paperclip agent states | the task state AWAITING_APPROVAL is missing (≈ A2A input-required) | **ADAPT** | E3 |
| 9 | Interruption / recovery | §36 rotation + rehydration + DOWN | **MAF: checkpoint with structure verification — resume on a mutated graph REFUSED** | the LEGEND checkpoint is not a formal object: no binding to governance/directive/generation → resume on incompatible state possible and silent | **ADAPT** (the most important finding of the review) | E1 |
| 10 | Approvals / HITL | Gate 3, HUMAN_APPROVAL_QUEUE J.3 | Pydantic: APPROVED-with-modification / DENIED-with-message; "approval ≠ authorization" | (a) binary approval outcome; (b) it is not written that the gates apply ANYWAY after approval | **ADAPT** | E3, E4 |
| 11 | Cost controls | COST_POLICY J.4, envelope | Paperclip budget hard-stop | none for the current target (sophisticated accounting = overengineering) | **KEEP** | — |
| 12 | Event ledger | J.1 append-only, one-writer, G/F/D/R | **OpenHands: events as backbone; action→observation pairing; replay-by-construction** | "open" events with no linkage to the outcome → the ledger says what started, not always how it ended | **ADAPT** | E8 |
| 13 | Commit transactionality | Gate 0–5, content hash, restore D.4 | MAF/Temporal; Zylos: "every mutating operation is a transaction boundary" | the idempotent principle "completed work is not repeated" exists only for reads (receipt ledger), not generalized to the resume of every task | **ADAPT** | E2 |
| 14 | Review workflows | Ladder + floor, single format, Annex C | ADK HITL nodes; OpenAI SDK guardrails (not verified here) | none material | **KEEP** | — |
| 15 | Durable execution | rehydration + durable state + WORK_COMMIT | MAF Durable, Temporal (server-backed) | honestly covered by Part 1; external runtimes = REJECT | **KEEP + REJECT runtime** | — |
| 16 | Learning / memory compression | E.5 lossless + derived_from + per-role subset | **Letta: block with character budget**; criticism of blocks rewritten in place | the ACTIVE_LESSONS subsets have no size budget → silent regrowth until they eat the context | **ADAPT** (+ strong confirmation of the lossless design) | E9 |
| 17 | Portability | I.5 lab definition ≠ runtime instance | Letta .af; Paperclip export/import | none material (the repo IS LEGEND's serialization format) | **KEEP** | — |

**Explicit REJECTs (unchanged):** heartbeat/wake-sleep runtime (Paperclip, MAF hosting) — opposed to the requirement of visible actors; replacing the chats with jobs; full adoption of A2A as transport protocol (not needed today: a single control plane).

---

## PART 3 — THE 10 PROPOSED AMENDMENTS

### E1 · CHECKPOINT as a formal object with STRUCTURE BINDING — from MAF ★ the most important
Today "checkpoint on durable state" (§36.2) is an obligation without a schema. Formalize it (Annex A or J):

```
CHECKPOINT: CHECKPOINT_ID / ACTOR_ID / TASK_ID + DIRECTIVE_VERSION + GENERATION /
GOVERNANCE_VERSION / milestones reached / pointers to durable outputs / timestamp
```

Rule (the MAF pattern of refusal on mismatch): **a rehydration that finds a checkpoint with directive_version, generation or governance_version different from the current ones does NOT resume the work — it reports and asks Orchestrator for the state.**

```
GUARANTEE:  an actor never silently resumes work under a superseded contract or governance
FAILURE:    checkpoint not written before the crash → restart from the last valid one (lost work accepted, §3)
DETECTION:  mismatch detected at rehydration; checkpoint absent = last valid one is older
RECOVERY:   request the state from Orchestrator → new contract or confirmation → resumption
```

### E2 · IDEMPOTENT RESUME — "completed work is not repeated" generalized — from MAF/Temporal
The receipt-ledger pattern (the ledger decides whether a paper has been read) becomes a general rule: **before re-executing a step after resume/retry, the actor checks in durable state whether the output of that step already exists; if it exists, it does not redo it.** Corollary (Zylos): every mutating operation is a transaction boundary — milestone committed immediately after the operation, not at the end of the task.

```
GUARANTEE:  no double work on steps already completed and made durable
FAILURE:    step completed but not yet durable at the crash → it will be redone (accepted, it is the base case)
DETECTION:  existence of the output in durable state
RECOVERY:   skip the step + record RESUMED_FROM_MILESTONE
```

### E3 · Task state AWAITING_APPROVAL + rich approval outcome — from Pydantic AI / A2A
Add to A.5: `IN_PROGRESS → AWAITING_APPROVAL → IN_PROGRESS | CANCELLED` (≈ A2A `input-required`). The task parks at the exact point (checkpoint E1) and resumes without redoing work (E2). Approval outcome (J.3) enriched: `APPROVED | APPROVED_WITH_MODIFICATION (modified arguments/scope, new directive_version) | DENIED (with a reason that goes back to the actor) | REVISION_REQUESTED`.

```
GUARANTEE:  the semantics of a mid-task approval is defined; a denial is informative, not a hole
FAILURE:    approval arriving after the actor's context has degraded/rotated
DETECTION:  checkpoint E1 + generation check at resumption
RECOVERY:   rehydration → resumption from the checkpoint of the parking point
```

### E4 · "APPROVAL ≠ AUTHORIZATION" clause — from Pydantic AI (security note)
One line in J.3: **HUMAN_APPROVAL authorizes the intent, it does not bypass the gates: the approved execution remains subject to GATE 0–5, stop conditions and authority matrix.** An approved MAJOR with a dirty root remains NO BATCH. (It closes a real ambiguity: today approval could be read as a free pass.)

### E5 · LEGEND AGENT CARD + A2A nominal map — from A2A
(a) Enrich the ACTOR_ID registry (I.4) with `CAPABILITIES:` declared in the role contract and **verified in L2** (a capability declared but not smoke-tested is marked UNVERIFIED — CONFIGURED != PROVEN applied to capabilities). Orchestrator assigns on verified capabilities, not on the presumed role — this also enables the soft routing of §32.
(b) Document in Annex B a **nominal map** (not a renaming): `ASSIGNED≈submitted · IN_PROGRESS≈working · AWAITING_APPROVAL/BLOCKED≈input-required · COMPLETE≈completed · CANCELLED≈canceled · REJECTED(ACK)≈rejected`. ~zero cost today; interop not precluded tomorrow.

```
GUARANTEE:  assignments based on verified capabilities; vocabulary convertible to the de facto standard
FAILURE:    capability degraded after L2 (runtime drift)
DETECTION:  repeated failures on the same type of task → Mirror coordination review
RECOVERY:   capability demoted to UNVERIFIED → new smoke
```

### E6 · INTERACTION_MODE in the Task Contract — from ADK 2.0 (Chat/Task/SingleTurn)
Field in A.1: `INTERACTION_MODE: AUTONOMOUS_COMPLETE | QUESTIONS_ALLOWED | SINGLE_TURN`. It declares ex ante whether the actor may stop with a BLOCKER/question or must complete autonomously. It removes the ambiguity "did it stop legitimately or should it not have stopped?" — which today would end up in DIAGNOSE with no criterion.

### E7 · RETRY_POLICY per task — from ADK Workflow Runtime
Field in A.1: `RETRY_POLICY: max_attempts / retryable error classes / on_exhaust: REASSIGN | PARK | ESCALATE`. Today retry is Orchestrator's discretion with no contract; with E2 retry is also idempotent. Default defined by Plan; Orchestrator may deviate with a rationale.

### E8 · EVENT ledger: opening→outcome linkage + declared replayability — from OpenHands
In J.1: (a) every "open" event (TASK_ASSIGNED, REVIEW_OPENED, HUMAN_REQUIRED_OPENED, LEASE_ACQUIRED…) references the closing event when it exists (`closed_by: EVENT_ID`) — the ledger also answers "how it ended", not only "what started"; (b) explicit principle: **the runtime view can be reconstructed by replaying the consolidated ledger, but the repo state remains sovereign** (in a conflict the repo wins; the ledger is audit and analysis, never a second source of truth). It also confirms the v3.1 choice "never mutate, only append".

### E9 · Size budget for the ACTIVE_LESSONS — from Letta (block limits)
In E.5: every role-specific subset has a **size budget** defined by Plan (characters/tokens per role). Once the budget is exceeded: Mirror compresses or demotes lessons (never deleting the RAW, which remains lossless). Confirmation note for the record: the comparison with Letta validates the LEGEND design — Letta blocks rewritten in place have weak provenance; lossless + `derived_from` is the stronger choice, and is to be kept.

### E10 · Single "GUARANTEES NOT POSSESSED" table in Annex J
The table of Part 1 goes into Annex J as a normative section, referenced by the CLAUDE.md files. A single point where every actor (and the operator) reads what the system does NOT guarantee, with pointers to the detailed G/F/D/R.

---

## PART 4 — DEFER REGISTER (with reopening triggers)

| Item | Reopening trigger |
|---|---|
| Adoption of A2A as protocol | heterogeneous actors outside the Claude control plane, or multi-machine deployment with remote agents |
| External durable runtime (Temporal/MAF Durable) | never, unless the visible-actors requirement is abandoned (operator decision) |
| Team coordinators (2-level hierarchy) | > 8 persistent actors |
| AgentScope / multi-host distribution | LEGEND beyond the single Mac |
| Deep dive on Agno ⚠ + OpenAI Agents SDK | next prior-art cycle, after the first real batches |

---

## PART 5 — VERDICT

v3.1 stands up well to the comparison: **10 KEEP out of 17 primitives**, no REJECT of a design of its own, and on learning pipeline and honest guarantees LEGEND is ahead of the prior art examined (Paperclip: organizational learning still on the roadmap; Letta: block provenance weaker than lossless+derived_from; MAF: neither failure detection nor lease — LEGEND has them).

The 10 amendments are surgical: 2 substantial (E1 checkpoint with structure binding, E2 idempotent resume — together they close the class "resumption on incompatible state / double work on resume" that no current section covers), 4 medium (E3, E5, E7, E8), 4 light clauses (E4, E6, E9, E10). None touches the architecture; all of them enter as patches to annexes A, B, E, I, J + three lines in the body.

**Recommendation: issue v3.1.1 with the 10 amendments (or the subset the operator ratifies) and FREEZE. Then Plan materialization → Mirror hostile review → HUMAN_APPROVAL → canonical commit → bootstrap.** After the freeze, a stop to architecture for some cycles: v3.2 will have to be evidence-driven, fed by autonomy ledger, review yield and dissent lifecycle — not by more brainstorming.
