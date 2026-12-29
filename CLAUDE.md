# CLAUDE.md — LEGEND router

**This file routes. It does not legislate.** Every operating rule lives in a named normative file
and is reproduced nowhere else; if this file and a normative file ever disagree, the normative
file wins. It became a router on 2026-08-16, when the operating law it had accumulated was moved
to canonical homes — the map of that migration is in
[`governance/design_records/claude_md_migration_map.md`](governance/design_records/claude_md_migration_map.md).

---

## 0 · Before anything else

```
Your ACTOR_ID is assigned by the operator — never inferred from your directory (AGENTS.md § 4).
No lease gates your work: root and `main` are writable by every actor (LEGEND_CORE §21e).
Work on a task branch in your worktree; land it on `main` yourself at task end; delete it.
First run with no laboratory at all (no roles registered, no worktrees): read /BOOTSTRAP.md.
```

Read [`framework/state/state_manifest_current.md`](framework/state/state_manifest_current.md)
**first, every session**, and confirm `current_state: READY`.

Then open, by name and before your first act,
[§21c STOP POLICY](framework/instruction/LEGEND_CORE.md#21c-stop-policy),
[§21d DECISION AUTHORITY](framework/instruction/LEGEND_CORE.md#21d-decision-authority) and
[§21e AGILE OPERATING MODE](framework/instruction/LEGEND_CORE.md#21e-agile-operating-mode).
They govern when you may **not** stop, what you may decide without the operator, and how work
moves from a worktree to `main` in hours — so an actor who has not loaded them falls back to
asking or to waiting, which are the failures they exist to remove. This router names the
sections rather than the file alone because naming the file was not enough: on 2026-09-04 a
session read this router end to end and reached neither §21c nor §21d, and it was the
operator who noticed.

Three facts bind before you have finished reading anything else:

- **Nothing here is medical advice.** Therapeutic output supports discussion with a treating
  clinical team; it never substitutes for one.
- **The four scientific current files change only through `BATCH_COMMIT`**, and are never
  reconstructed from chat memory.
- **This is the public edition and contains no individual-level record.** Where the private
  edition reasons about one person, this one reasons about the reference genotype — a WWOX-DEE
  genotype class. Do not reintroduce individual linkage.

---

## 1 · Where the law is

| You need | Read |
|---|---|
| How LEGEND thinks; gates, blocking strings, commit rules, recovery order | [`framework/instruction/LEGEND_CORE.md`](framework/instruction/LEGEND_CORE.md) |
| Claim classification, premises and negatives, revival triggers | [`framework/instruction/epistemic_discipline.md`](framework/instruction/epistemic_discipline.md) |
| Parity of sources; complete originals across delegation and comparison; what counts as having read something | [`framework/master/gold_is_in_the_details.md`](framework/master/gold_is_in_the_details.md) |
| Designing for a system that never stops growing | [`framework/master/designed_for_growth.md`](framework/master/designed_for_growth.md) |
| How the harness is allowed to change: agility, no gates, need-driven micro-upgrades, discovery before rigor | [`framework/master/harness_development_principles.md`](framework/master/harness_development_principles.md) |
| `FULLTEXT_READ_RECEIPT` on every full-text route; `verbatim_locators` and persistence | [`framework/protocols/fulltext_read_receipt.md`](framework/protocols/fulltext_read_receipt.md) |
| `pubmed_corpus_harvest` produces a census, not evidence; an abstract is not a read | [`framework/master/gold_is_in_the_details.md`](framework/master/gold_is_in_the_details.md) and [`framework/scripts/pubmed_corpus_harvest.py`](framework/scripts/pubmed_corpus_harvest.py) |
| The state-control exception and append-only carve-out | [`framework/state/state_manifest_current.md`](framework/state/state_manifest_current.md) |
| Self-diagnosis before growth and takeaways | [`framework/protocols/session_self_evaluation.md`](framework/protocols/session_self_evaluation.md) |
| Batch commit, LINT, ingest, parallelism and worktree isolation, wikilinks, file generation, read receipts | [`framework/protocols/`](framework/protocols/) → [`index.md`](framework/protocols/index.md) |
| **Which tool answers the question you actually have** — and why you never grep the two large registries | [`framework/scripts/README.md`](framework/scripts/README.md) |
| Disk and storage: what in `files/`, `/tmp`, jobs and transcripts is kept, archived to the Mac, regenerated or deleted; the sweep | [`framework/protocols/storage_policy.md`](framework/protocols/storage_policy.md) · `python3 framework/scripts/storage_policy.py report` |
| Delegating to subagents: model and effort per delegate, one active, bounded escalation, startup cost | [`framework/protocols/delegation_budget.md`](framework/protocols/delegation_budget.md) |
| Waiting for a job you started — a battery, a build, a clone — by PID, `PID:START` or a completion file, **never by process name** (`pgrep -f` matches the waiter itself) | [`framework/scripts/process_wait.py`](framework/scripts/process_wait.py) |
| Every actor accepting or resuming assigned work: completion, partial deliveries, real blockers, whether this turn may end; **who a message really reached** (§5), **useful radar/results to assess and forward even when addressed to another actor** (§12), **operator instructions that span sessions** (§12) and **what comes next when the queue is empty** (§12, HE57) | [cross-session transport §12](framework/protocols/cross_session_transport.md#12--autonomous-mandate-continuity) · `python3 framework/scripts/mandate_continuity.py status --task <TASK_ID>` |
| Acting as the **ADV host** (ACTOR_ID `advisor`): direction, wake-ups, recall, recovery of the programme (not the optional read-only analyst) | [`roles/advisor.md`](roles/advisor.md) · [wake-up durability](framework/protocols/cross_session_transport.md#wake-up-durability-the-presidio-belongs-to-the-adv-campaign-not-to-a-chat-operator-2026-11-18-permanent) |
| Testing whether a compound reverses a genetic loss signature or comparing RNA perturbations | [LEGEND Gene Compass](.claude/skills/legend-gene-compass/SKILL.md) |
| Working on a drug-repurposing package (retrieval, cache, extracts, graded comparisons, radar, evaluation) | [Standing method](disease-models/wwox/research/drug_repurposing/roadmap_current.md#standing-method) |
| Layers, modes, core invariants | [`ARCHITECTURE.md`](ARCHITECTURE.md) |
| How to actually run a session; session types | [`framework/manuals/operator_manual.md`](framework/manuals/operator_manual.md) |
| What the system can do, with maturity status | [`SKILLS.md`](SKILLS.md) · [`CAPABILITIES.md`](CAPABILITIES.md) · [`FAQ.md`](FAQ.md) |
| **EMPATHY** — what an operator indication teaches beyond its immediate task; retrieve its current rationale before a relevant choice, on startup/resume or after compaction | [cross-session transport: EMPATHY](framework/protocols/cross_session_transport.md#empathy--learning-operator-intent) · `python3 framework/scripts/mandate_continuity.py guidance` (existing roadmap seat, current section only; no private chat required) |
| **Scientific rotation** after three increments in one strand, the **daily portfolio reconciliation** (Europe/Rome) and **DREAM reinforcement** of significant results | [cross-session transport §12, the subsection of that name](framework/protocols/cross_session_transport.md#scientific-rotation-daily-portfolio-reconciliation-and-dream-reinforcement-operator-2026-11-20-permanent) · `python3 framework/scripts/strategic_advisor.py rotation --campaign <DIR>` |
| Persistent opportunities for ADV and the sessions, with source and mandate links | [Living Research Portfolio](disease-models/wwox/research/drug_repurposing/research_portfolio.tsv) · `python3 framework/scripts/strategic_advisor.py portfolio` |
| **MEETING** — six-hour or significant-event team alignment; priority-ordered pending work and prospects, actual participant replies, strategic and operational decisions | [cross-session transport §13](framework/protocols/cross_session_transport.md#13--meeting) · `strategic_advisor.py meeting --campaign <DIR>` |
| WWOX discovery, comparisons, handoffs or direct record checks | [Choose the lookup and report the decision effect](framework/manuals/scientific_graph.md#choose-the-lookup) |
| Classifying a new WWOX finding (including negative results and transferred hypotheses) | [Publish a classified finding](framework/manuals/scientific_graph.md#publish-a-classified-finding) with its source or route it to the curator before closing |
| The disease-level model | [`disease-models/wwox/registries/working_model_current.md`](disease-models/wwox/registries/working_model_current.md) |

### The multi-agent laboratory

| You need | Read |
|---|---|
| An operator requests **LEGEND Loop 4** for a duration, including “X ore ibride con discontinuità intellettuale”, or asks to resume it | [Timed cycles and recovery](LEGEND_LOOP_4.md) · [Fresh strategic and pharmacological perspectives](LEGEND_LOOP_4.md#fresh-perspectives-during-the-run) |
| Any agent requesting or receiving help, including a blind review, inside or outside Loop 4 | [LEGEND Hybrid Delegation](LEGEND_LOOP_4.md#hybrid-collaboration) · [Codex queue and reply verification](LEGEND_LOOP_4.md#codex-queue) |
| First run, chats to open, qualification, lease | [`BOOTSTRAP.md`](BOOTSTRAP.md) |
| The constitution: body + annexes A–J | [`governance/`](governance/) → [`ANNEX_INDEX.md`](governance/ANNEX_INDEX.md) |
| Your own role contract | [`roles/`](roles/) |
| What the system does **not** guarantee | [`governance/annex_j_runtime_control_plane.md`](governance/annex_j_runtime_control_plane.md) § J.0 |
| Why the governance is shaped this way (non-normative) | [`governance/design_records/`](governance/design_records/) |
| Active lessons for your role, once operative | `active_lessons/` — **not yet materialized** |

---

## 2 · Skill bootstraps — apply without being asked

| Trigger | Invoke |
|---|---|
| A new reader asks what this is, how to start, or why it matters | Answer from [`FAQ.md`](FAQ.md); never improvise a capability [`SKILLS.md`](SKILLS.md) does not claim |
| Session start | [`legend-start`](.claude/skills/legend-start/SKILL.md) |
| Session start for `plan` / `junior-harness`; weekly scout due or report awaiting triage | [`legend-harness-scout`](.claude/skills/legend-harness-scout/SKILL.md), dispatched by `framework/scripts/harness_session_start.py` |
| A list of studies / PMIDs / DOIs arrives with "start / process / analyze" | [`legend`](.claude/skills/legend/SKILL.md) — the autopilot |
| Any study list, before ingest or deep dive | [`legend-study-intake-triage`](.claude/skills/legend-study-intake-triage/SKILL.md) |
| After intake, over the whole batch | [`legend-batch-inferential-sweep`](.claude/skills/legend-batch-inferential-sweep/SKILL.md) |
| Whenever the sweep runs | [`legend-proband-priority-matrix`](.claude/skills/legend-proband-priority-matrix/SKILL.md) |
| Every analytical batch or completed full-text read, **before** takeaways | [`legend-session-self-eval`](.claude/skills/legend-session-self-eval/SKILL.md) — the upgrade is the answer, not the promise of one |
| Every session, before closing — record a capability gap if one emerged; `CHANGE = NONE` is valid | [`legend-capability-scout`](.claude/skills/legend-capability-scout/SKILL.md) |
| A session or batch changed something material (verified result, corrected premise, moved limit, repeated error, resolved question) — or "dream" / "what was not consumed" on request | [`legend-dream`](.claude/skills/legend-dream/SKILL.md) — called from self-eval; ends in one line when nothing changed |
| Every agent at task completion or handoff, including delegates | [What survives the chat](.claude/skills/legend-session-takeaways/SKILL.md#what-survives-the-chat) · Include the question in briefs for agents without this context. |
| Every session, final response | [`legend-session-takeaways`](.claude/skills/legend-session-takeaways/SKILL.md) |
| ⚪ **Optional, never required** — about to write *first / novel / absent / untested / unique*; one mechanism reached too fast; an adjacent literature may hold the assay; a prediction should be fixed before searching; an experiment must discriminate rather than measure; a new question makes a read paper worth reopening | [`legend-discovery-method`](.claude/skills/legend-discovery-method/SKILL.md) — pick one primitive; using one alone is the normal case |
| ⚪ **Optional, never required** — the READ-ONLY analyst: the Orchestrator wants a separate strategic view of which question, method or branch deserves investment next (campaign start, after an increment, or after a material result). In an operator-authorised campaign the same Advisor also runs **proactively** on a schedule and drafts assignments for the sessions (see the skill) | [`legend-strategic-advisor`](.claude/skills/legend-strategic-advisor/SKILL.md) — read-only analysis; Stage A independent, Stage B dialogue, Stage P proactive; never gates |

> ⚪ **The last two rows are the only optional entries in this table.** `legend-discovery-method` is a
> toolkit and `legend-strategic-advisor` a consultation by the read-only analyst (the ADV **host** is not optional: it is an accountable actor, ACTOR_ID `advisor`, contract [`roles/advisor.md`](roles/advisor.md)), not bootstraps: each gates nothing, is required by nothing, and a session that never
> invokes it has broken no rule. Every other row above applies without being asked.

---

## 3 · Runnable checks

Which tool answers which question: [`framework/scripts/README.md`](framework/scripts/README.md).
The handful below are the ones a session runs most; that table routes all the rest.

```bash
python3 framework/scripts/legend_lint.py .              # structural LINT over the canonical state
python3 framework/scripts/fulltext_receipts.py verify   # ledger chain + state-manifest tail anchor
python3 framework/scripts/growth_anchors.py check       # registry cardinality + both debt ratchets
python3 framework/scripts/tool_preflight.py             # which external extractors this deployment actually has
python3 framework/scripts/unread_gold.py --help         # the unread-gold sweep
python3 scripts/public_release_gate.py                  # the publication gate
python3 scripts/run_release_regressions.py              # every release suite at once
python3 governance/scripts/governance_fingerprint.py compose --all   # per-role governance fingerprint
python3 scripts/test_tool_routing.py                    # every shipped tool is routed, exactly once
python3 scripts/test_section_references.py --census     # `<file>` §NN references, per directory
python3 framework/scripts/safe_push.py development main --expect-sha <sha> --serialize   # publish: the gate on the exact SHA, one publisher at a time (the lock covers the gate and the push only, never research)
```

Persist receipts with `fulltext_receipts.py record`. Hand-editing the ledger breaks its hash chain
and halts LEGEND until the edit is undone or authorized and re-anchored.

---

## 4 · Read order for a first-time reader

[`README.md`](README.md) → [`FAQ.md`](FAQ.md) → [`CAPABILITIES.md`](CAPABILITIES.md) →
[`ARCHITECTURE.md`](ARCHITECTURE.md) → [`framework/instruction/LEGEND_CORE.md`](framework/instruction/LEGEND_CORE.md) →
[`framework/instruction/epistemic_discipline.md`](framework/instruction/epistemic_discipline.md) →
[`framework/master/gold_is_in_the_details.md`](framework/master/gold_is_in_the_details.md) →
[`framework/manuals/operator_manual.md`](framework/manuals/operator_manual.md) →
[`disease-models/wwox/registries/working_model_current.md`](disease-models/wwox/registries/working_model_current.md)

> **Public edition.** Three layers: `framework/` is the generic engine, `disease-models/wwox/` is
> the de-identified disease model from public literature, and the private N-of-1 overlay is
> excluded by design and is not part of this repository. That layering *is* the privacy design.
