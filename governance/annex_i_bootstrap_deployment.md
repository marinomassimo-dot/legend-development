---
artifact: LEGEND governance — ANNEX I · BOOTSTRAP & DEPLOYMENT
governance_version: 3.1.1
status: FROZEN
normative: yes
materialized_by: plan
materialized_on: 2026-08-16
materialized_from: operator-supplied annex text, transmitted verbatim
body: GOVERNANCE_v3.1.1.md
---

> **Materialization note (Plan).** The first materialization transcribed the operator’s text verbatim.
> This edition translates its wording. The original is available at Git commit `f6aff4413`. I.5 forbids absolute paths in the governance; the concrete
> local values therefore live in the deployment profile, not here.

---

## ANNEX I — BOOTSTRAP & DEPLOYMENT

### I.1 · Canonical bootstrap core

```
/BOOTSTRAP.md · /governance/ (body, annexes and design_records/) · /roles/*.md ·
/deployment/deployment_profile.md · root CLAUDE.md = minimal router (§0.3)
```

### I.2 · BOOTSTRAP_CONTROLLER protocol

```
1. First chat in <REPO_ROOT> → CLAUDE.md → no ACTIVE lease → BOOTSTRAP_MODE
2. Read /BOOTSTRAP.md, governance and the deployment profile
3. Verify repository identity, root state, GOVERNANCE_VERSION, absence of a concurrent root writer and worktrees
4. Create or verify worktrees: lettore, lettore-b, lettore-c, evidence-index, mirror
5. Prepare the Agent Card registry (I.4) and inventory skeleton
6. Give the operator the EXACT LIST of 5 chats to open, with the path for each ACTOR_ID
7. Each actor reads its own /roles/<role>.md, rehydrates and REGISTERS (ACTOR_ID + SESSION_REF + declared capabilities)
8. L1 messaging smoke test → L2 capability smoke test (capabilities → VERIFIED/UNVERIFIED)
9. PASS conditions → acquire ORCHESTRATOR_LEASE (I.3)
10. Durable ORCHESTRATOR_REGISTRATION → ACTIVE_ORCHESTRATOR → ordinary governance
```

Before promotion, work is limited to bootstrap artifacts. An existing ACTIVE lease makes the chat an OBSERVER.

### I.3 · ORCHESTRATOR_LEASE — single lease with expiry

```
LEASE: ACTOR_ID=orchestrator / SESSION_REF / GOVERNANCE_VERSION / ROOT_HEAD /
       ACTIVATED_AT / LAST_RENEWED (heartbeat) / EXPIRES_AT / STATUS: ACTIVE | STALE | RELEASED
```

Only one lease may be ACTIVE. Heartbeats renew it and expiry makes it STALE. Reacquire only when STALE or RELEASED, with the succession recorded. Consult the operator when uncertain. A STALE lease with a live but degraded Orchestrator calls for rotation and confers no authority to take over.

```
GUARANTEE:  no self-appointment. Succession is recorded
FAILURE:    two sessions see STALE nearly simultaneously, and both attempt reacquisition (no CAS)
DETECTION:  duplicate record for one succession, detected on write or reconciliation. GATE 0 blocks batches
RECOVERY:   both sessions stop (stop condition). The operator designates the successor. Record the succession
```

### I.4 · LEGEND AGENT CARD — identity and capabilities **[v3.1.1, E5a]**

```
ACTOR_ID (permanent) / ROLE / WORKTREE / ROLE_CONTRACT (path) / ROLE_CONTRACT_HASH
CAPABILITIES: [{capability, declared_in_role_contract, status: VERIFIED (L2) | UNVERIFIED, last_verified}]
CURRENT_SESSION_REF (ephemeral) / CURRENT_SESSION_ID / STATUS / LAST_SEEN
```

After a crash, retain ACTOR_ID and use a new SESSION_REF. The `from` field routes messages. ACTOR_ID tracks identity, provenance and learning. The Orchestrator assigns work based on VERIFIED capabilities. Repeated failures return a capability to UNVERIFIED pending a new smoke test. Retain historical continuity through the background runtime's `actor_id → sessionId` lineage.

```
GUARANTEE:  assignments use verified capabilities (CONFIGURED != PROVEN)
FAILURE:    capability degrades after L2 (runtime drift)
DETECTION:  repeated failures on the same task type → Mirror coordination review
RECOVERY:   demote to UNVERIFIED → new smoke test → restore capability
```

### I.5 · DEPLOYMENT_PROFILE — portability

```
PORTABLE LAB DEFINITION (repository): governance, annexes, design_records, roles, BOOTSTRAP.md, skills, learning, actor definitions
LOCAL RUNTIME INSTANCE (per machine): REPO_ROOT, WORKTREE_ROOT, INTERACTION_PROFILE (VISIBLE_VSCODE),
                                       RUNTIME_INSTANCE_ID, current SESSION_REFS
```

Governance contains no absolute filesystem paths. Moving the same lab to another machine changes only the runtime instance.

### I.6 · Fresh installation and migration

For migration, Plan materializes the governance, then review and commit precede bootstrap under §47. For a fresh installation, read the governance that is already in the repository. The acceptance criterion is the test in body §0.1.
