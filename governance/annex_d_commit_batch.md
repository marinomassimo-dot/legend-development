---
artifact: LEGEND governance — ANNEX D · COMMIT & BATCH
governance_version: 3.1.1
status: FROZEN
normative: yes
materialized_by: plan
materialized_on: 2026-08-16
materialized_from: operator-supplied annex text, transmitted verbatim
body: GOVERNANCE_v3.1.1.md
plan_defined_parameters: CANDIDATE_CONTENT_HASH deterministic definition (D.2) — see plan_defined_parameters.md
---

> **Materialization note (Plan).** The first materialization transcribed the operator’s text verbatim.
> This edition translates its wording. The original is available at Git commit `f6aff4413`. Where the annex delegates a definition to Plan, that
> definition is in [`plan_defined_parameters.md`](plan_defined_parameters.md), never inline here.

> **AMENDMENT 2026-09-05 — `DEC-20260905-AGILE-HARNESS-MODE` (operator decision).** Where the
> frozen text below conflicts with
> [`framework/instruction/LEGEND_CORE.md` §21e AGILE OPERATING MODE](../framework/instruction/LEGEND_CORE.md#21e-agile-operating-mode),
> **§21e prevails**: D.1's three commit types collapse for harness changes into one — the
> author commits and lands its own work on `main`; `INTEGRATION_CANDIDATE` and its manifest
> (D.2) are no longer required for landing; D.3's GATE 0 (root clean, lease ACTIVE singleton)
> and D.4's transaction are not preconditions for a harness landing. For a `BATCH_COMMIT` of
> the four scientific current files, `LINT` and the snapshot/restore practice stay as method,
> one batch at a time, without lease or HUMAN_APPROVAL preconditions.

---

## ANNEX D — COMMIT & BATCH

### D.1 · Three commit types

```
WORK_COMMIT (each actor, on their own branch. Required and noncanonical.
             Granularity follows the task MILESTONE_PLAN, A.1/A.7. Avoid unnecessary commits.) [v3.1.1]
INTEGRATION_CANDIDATE (Plan selects, integrates and validates the change and provides the manifest)
CANONICAL_BATCH_COMMIT (Orchestrator only, in root, gates 0–5)
```

### D.2 · CANDIDATE MANIFEST

```
CANDIDATE_ID / BASE_HEAD / SOURCE_COMMITS
CANDIDATE_CONTENT_HASH: deterministic hash of the content (tree or patch as defined by Plan).
                        This differs from the future commit's Git hash.
CHANGE_CLASS: ORDINARY | MAJOR
LINT_RESULT + pointer / PUBLICATION_GATE + pointer
MIRROR_REVIEW: n/a | PASS | FAIL + REVIEW_ID
HUMAN_APPROVAL: n/a | APPROVAL_ID (J.3) with the approved hash
SNAPSHOT_ID
```

**[MAJOR] Binding.** Each approval is bound to `CANDIDATE_CONTENT_HASH + BASE_HEAD`. Any material change invalidates the approval.

### D.3 · GATE 0 — ROOT STATE

`BASE_HEAD == expected · root clean · correct GOVERNANCE_VERSION · one ACTIVE lease · ONE_WRITER`. Any FAIL means NO BATCH and `BLOCKED_BY_GOVERNANCE`.

### D.4 · Transaction

`SNAPSHOT → APPLY EXACT CANDIDATE → POST-COMMIT VALIDATE → SUCCESS | BATCH_ABORTED → restore → record → new candidate`. Manual repair in root is prohibited. **[v3.1.1, E4]** HUMAN_APPROVAL authorizes the intent. Execution still requires this procedure and the applicable gates.

### D.5 · Batch size and deadlock

Use the smallest coherent auditable unit. Schedule predictable windows and choose batch size on its merits. After 2 FAIL outcomes between Plan and Mirror, the Orchestrator convenes them. MAJOR requires HUMAN_REQUIRED.
