# ADV-697 — what applies a commit candidate, by what trigger, and where today's five stand

**Window:** IT Orchestrator, 2026-12-19. **Read and report only:** no BATCH_COMMIT run, no current file touched, no candidate edited, moved or closed. Not medical advice; no dose or clinical figure.

## Answer first

1. **"The curator" is not the route and is not a seat. The route is a process, and its executor is the Orchestrator seat, which is me.** `roles/orchestrator.md` lists, among what the Orchestrator decides, "whether a candidate is ready; `CANONICAL_BATCH_COMMIT` under gates 0–5". The word "curator" in this repository names something else: the **graph curator**, a program that indexes the repository every ten minutes and serves search (`framework/manuals/scientific_graph.md`, "Graph curator and internal atlas"); it applies no candidate. CLAUDE.md's "route it to the curator" and two of the five candidates (mine: "Curator to decide the exact wording") use the word for a role no file defines. **I wrote that line in one of the five, so the unnamed waiting person is partly my own wording.**
2. **The trigger is a condition, and nothing fires it.** `LEGEND_CORE.md` §17: "Triple trigger — first to fire wins: weekly · threshold (≥5 candidates) · manual", then automatic LINT, then proceed. `growth_anchors.py check` prints `[BACKLOG] CANDIDATE_BACKLOG: 9 …, at or past the trigger of 5` and its own docstring says it "never reports a violation": it is a reminder that "the next BATCH_COMMIT propagates them or records why not". I found no script, schedule or skill that starts a batch from that line (grep of `harness_session_start.py`, `mandate_continuity.py`, `strategic_advisor.py`, `legend-start`: nothing).
3. **In practice a batch starts when ADV assigns one and the Orchestrator runs it with `MANUAL` as the recorded trigger.** The scopes in `framework/state/state_history.md` say so each time: `batch_20261124_003` "ADV-212: candidate backlog at the trigger of five. Three candidates propagated" (the same situation as today); `20261125_002..004` "ADV: staged BATCH_COMMIT" / "ADV accepted batch 2" with a selection rule and blind verifiers; `20261218_001..004` "ADV-635" and "ADV-642". Last batch: `BATCH_20261218_004`, MANUAL, one candidate. **No batch assignment has been issued since, and today's five were filed after it.**
4. **So: the route works (478 of 485 applied, ADV-683), but it is not a queue that drains by itself. It drains when the host assigns a batch.** Reporting "awaiting the curator" describes nothing; the accurate sentence is in section 4.

## Step 0

The route is described in pieces: §17 (trigger), `framework/protocols/prompt_batch_commit.md` (procedure; lines 28–33 repeat the triple trigger), the `legend-commit` skill (8 phases), `roles/orchestrator.md` (who decides), `growth_anchors.py` (the count and what it does not do). **No document says who starts a threshold batch, and none describes the five.** So the description is not obsolete; the missing sentence is item 3.

## The five, one by one (backlog counted by `growth_anchors.py check`: all five are in the 9 open; `no lifecycle record` for each)

| candidate | what it asks to change | edit route | state | needs before it can be applied |
|---|---|---|---|---|
| `CC-20261219-ADV-TX003FAM3-01` | `therapeutic_strategies_current.md` (TX-003 family 3) and the hypotheses ledger line: carry N-11's withdrawal, N-12's caution, the Q230P qualifier, "lysosome-dependent, proteasome-independent, HSC70-associated" in place of CMA | **BATCH_COMMIT** (the scientific current files change only through it; record-scoped via `batch_commit.py propagate`) | filed, no disposition | a batch assignment; a decision on proposal 2 (is "much better profiles" still true beside the caution), which the candidate leaves to the integrator and says rejecting it "costs nothing" |
| `CC-20261219-ADV-CARDRECEIPT-01` | point the `receipt` field of 10 of the 13 driving assertions at the receipt that names the panel | **ordinary card edit** (cards are not BATCH_COMMIT files; they owe the view trio: titles refresh, regeneration, check) | filed, no disposition | a go; nothing else |
| `CC-20261219-ADV-KDPMID-01` | write the PMID into `A-KD-1` on `EB-KD-01` in the form `EB-VGB-01` already uses | **ordinary card edit**, same view trio | filed, no disposition | a go; nothing else |
| `CC-20261219-IT-MTBLS12344-HELD-01` | manifest `declared_reading_gap` of PMID 42909904, `E03` card ×2, the `PAPER` next-action line | **mixed**: manifest and card are ordinary edits; the `PAPER` record is in `paper_registry_current.md`, so BATCH_COMMIT | filed, no disposition | a go; the wording decision my own line gave to "the curator" is the Orchestrator's |
| `CC-20261219-IT-NOTHELD-MISMATCH-01` | dated append-only notes on stale "not held" statements | **mixed**: paper-registry lines (3) and discovery-ledger entries (3) are BATCH_COMMIT files; manifests and the briefs are ordinary notes; one delivered report is deliberately not edited | filed, no disposition | a go; the candidate itself leaves open whether registry depth should change (a reading question), and the notes do not decide it |

**What this means: none of the five is on a path that applies it without an act by the Orchestrator seat. All five are ready to be applied, none is blocked by something ADV owes, and none has been assigned.** The threshold of five was crossed today (four older open ones plus today's five); the older four are parked for a decision, not a turn (ADV-683: two MAJOR Part 2s reserved for the operator, two MINOR with a disposition or a "stays queued" header).

## What ADV owes, exactly

* **An assignment to run the batch**, with the selection rule if ADV wants the 11-25 one (numbers re-derived from held bytes by a second reader, one blind verifier). Without it I would start it on my own authority (§21d/e, `roles/orchestrator.md`), but the standing practice since 11-24 is that the host stages it, and I will not choose a rule ADV has chosen differently before.
* **For TX-003:** whether ADV wants proposal 2 (the "much better profiles" sentence) re-examined in the batch or deferred. Nothing else.
* Nothing for the two card candidates and for the two mine.

## What ADV should say to the operator instead of "awaiting the curator"

*"Nine commit candidates are open; the threshold of five was crossed today and fires nothing by itself. The five filed today are ORDINARY, ready, and unassigned: two are card edits, one is a BATCH_COMMIT edit, two are mixed. The Orchestrator applies them when a batch is assigned. The two MAJOR Part 2s from 2026-11-20 are the operator's and are not part of this."*

## Limits

I did not run `legend_lint.py`, `batch_commit.py` (dry run included) or the view trio, so "ready" means: the candidate's text names a target and a change, I found nothing that blocks it, and the file kinds are as the table says. I did not check each proposal's source line against the current file (a batch's own Phase 2). The edit-route column rests on `roles/orchestrator.md`, CLAUDE.md's "change only through BATCH_COMMIT" and the batch scopes in `state_history.md`; I did not find a single sentence that lists which research files are BATCH_COMMIT files and which are ordinary edits (the discovery ledger and the strategies file are edited through batches in the scopes I read; the manifests and cards by ordinary commits).

## Files

This note only.
