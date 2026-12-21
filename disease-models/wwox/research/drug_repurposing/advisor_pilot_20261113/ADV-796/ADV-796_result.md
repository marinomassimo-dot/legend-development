# ADV-796 result (HE, 2026-12-21): the recipients map is not rebound by a launch; the readers stop trusting a stale name

**Answer: nowhere on the write side, and a read-side fix for what the stale map actually broke.** The map stays a hand edit with a `recipients_history` row; `strategic_advisor.py` now reads through the role alias when the mapped name is not live, says so in the tick, and no longer counts the recipient role's own window as "another role". Landed with tests; `budget.json` untouched.

## Why not a write (the four placements)
* **Launch path:** there is no launch script that touches the campaign. `window_handoff.py` names no budget or recipients; the launch is the host's recipe (worktree, session, hand-over), so a rebind would have to be a new step in a recipe that no code owns, and a launch that fails half-way would leave the map bound to a seat that never started.
* **`mandate_watch.py rebind`:** a different object. It moves a *mandate's host role* to a live substitute and requires `--authorised-by`, a pointer to the operator's authorisation. The campaign map is the advisor host's own routing record. Folding it in would make a bookkeeping edit need an operator pointer, or weaken the authorisation the command exists to demand.
* **`deliver` writing a resolution:** `deliver` is the place that records SENT against a receipt. A command that records a fact about a message must not also rewrite the routing it checks the fact against.
* **Nowhere:** correct for the *write*. The hand edit costs one row per handover, and the row is the audit trail that explains the activity block afterwards. What was wrong was not the edit; it was that the readers had no way to say "the map is stale" and said "the seat is absent".

## What was measured (live listing at 23:00Z, five sessions)
`route("HE")`, `route("IT")`, `route("SCI")` each resolve to exactly one live session today, including `IT`, where the stood-down window is still live and `route` already lists it as surplus of the record's host. The role-named entries (`Harness`, `Orchestrator`, `Science`) do not resolve at all, so the alias has to be the role's host word, not the map role.
Replay of the three 2026-12-21 maps against that listing, before and after:
| map | before | after |
|---|---|---|
| 21:00 (three offline names) | three seats UNRESOLVED; `deliver` refused the Harness send | three seats RESOLVED, each flagged `map_stale`; the Harness send accepted |
| 21:55 (Orchestrator names the window that stood down, still live) | the Orchestrator read as itself | still read as itself, now flagged `map_stale` because it is surplus of the role's record host; **`deliver` still refuses, and should: the map names a live window** |
| 22:5x (Science offline) | UNRESOLVED | RESOLVED to the one live SCI window, flagged |
| the correct map today | no flag | no flag |

## What changed (framework/scripts/strategic_advisor.py, test_strategic_advisor.py)
1. `ROLE_ALIAS` (Harness to HE, Orchestrator to IT, Science to SCI); `recipients_view`: a mapped name that does not resolve is read through the alias when the alias resolves to exactly one live session; row gets `map_stale`. A mapped live window that is surplus of the role's record host gets the flag but is **not** replaced.
2. `stale_map_line` appended to the tick's reason string: "RECIPIENTS MAP STALE (the host edits budget.json, with a recipients_history row; nothing is rebound here): ..." One clause, only when a row is stale.
3. `delivery_refusal`: the recipient role's own host alias is no longer counted among "another role's" windows. This was a real defect: `HE - CURRENT ...` starts with the host word `he`, so with the Harness map name offline the role's own live window was treated as another role's and the send was refused; this is the 21:00 REFUSE.
4. Tests: `RecipientsView.test_a_map_name_that_is_not_live_reads_through_the_role_alias_and_a_healthy_map_is_not_flagged` (stale maps resolve and flag; healthy map clean; no live window stays UNRESOLVED; two live windows never resolved) and `Proactive.test_the_current_window_of_the_recipients_own_role_is_not_another_roles_session_when_the_map_name_is_offline` (own window accepted, another role's still refused). **Mutation checks:** disabling the alias fallback fails the first; removing the own-role subtraction fails the second; both restored. Suite 280 tests, OK.

## Why it matters beyond bookkeeping
The tick's research-continuity rule reads "every recipient UNRESOLVED or idle" as "no assignment recipient is verified working". A stale map could therefore trigger CHOOSE_WORK while the seats were busy. With the alias read, a busy seat under a stale name counts as busy.

## Limits
One listing, one evening: the replay shows the readers would have said the right thing on the three maps of 2026-12-21, not that the alias always resolves. `ROLE_ALIAS` is a three-entry table; a fourth recipient role needs a line, and without it the old behaviour (UNRESOLVED) remains. A role with two live windows answering to its alias stays AMBIGUOUS by design; the fallback never chooses. Case 21:55 is flagged but not corrected, because overriding a live mapped window would send the assignment to a session the host did not name. Not done: a hint in the refusal text that names the alias session.

## Paste line for RP-081
ADV-796 DONE (HE, 2026-12-21): no write-side rebind (no launch script owns the map; `rebind` is a different authority; `deliver` must not rewrite what it checks); instead `recipients_view` reads a non-live map name through the role alias and flags `map_stale`, the tick says "RECIPIENTS MAP STALE", and `deliver` no longer counts the recipient role's own window as another role (the 21:00 REFUSE). Both fixes mutation-checked, suite 280 OK; the hand edit and its history row stay.
