# Laboratory suspended — 2026-12-22, until the operator says `RIPARTI`

**Status: SUSPENDED. Do not resume on a schedule, on a successor launch, or on your own judgement.
The only thing that lifts this is the operator's literal command `RIPARTI`.**

Operator instruction, 2026-12-22 ~08:30 Europe/Rome, in two parts:

1. *"Come finite i task in esecuzione fermatevi, voglio cambiare o m8delli a tutti"* — finish the task in
   execution, land it, then stop; he is changing the models for every seat.
2. *"Si metti false e sospendi poi le attività del laboratorio fino a mio comando RIPARTI"* — set
   `switchModelsOnFlag` to `false`, then suspend laboratory activity until the command `RIPARTI`.

Both were acted on. **This file exists because the four scheduled triggers that drive this campaign were
cancelled to honour the suspension, and their prompts existed nowhere but one chat session.** On
2026-12-22 the Orchestrator spent part of a turn looking for the prompt of recall cron `50151e9f` and
found it defined nowhere, so it could not be re-armed; re-arming it would have meant inventing the text.
Three prompt bodies survive below. The evening recap survives only as a fragment.

---

## State at suspension

| | |
|---|---|
| Remote tip | `ea86c7029` (`development/main`) |
| Root checkout | behind 0, dirty 0 |
| ADV worktree `adv_successor_a_20261120` | behind 0, dirty 0 |
| Receipt ledger | OK, 4,207 chained, tail anchored |
| BATCH_COMMITs | `BATCH_20261222_001` to `_008`, all propagated, gated and verified; **none partial** |
| Disk | 33.4 GB free |
| Scheduled triggers | **none — all four cancelled** |

**All four windows confirmed a clean stand-down, individually, with nothing uncommitted or unlanded:**
`he_succ_c_20261222` (last landed `84c877382`), `it_succ_60_20261222` (clean, detached at main, no stash,
no task branches), `sci_succ_c_20261222` (clean, last commit `304e2a6b5`), and the separate harness window
`HE - CURRENT 8fcfcf39` (clean, HEAD at main's tip, CI watch dropped).

One card row landed **after** the stand-down order reached the Orchestrator: `e2b94ab81`, the L01
`cellular_context.limits` row plus a `cards/README.md` line. It explained why in the same message — the
rebuild had already finished and discarding finished work was worse than landing it. Gate PASS,
`check_cards` 0 problems.

## The model question that triggered the suspension

The operator set **Sonnet 5.6** and this session nevertheless reports **`claude-opus-5`** — confirmed from
three places: the session's own model identity, the harness-supplied commit attribution line
("Claude Opus 5"), and `~/.claude/jobs/a5e6f2ad/state.json`, which contains `claude-opus-5` and no sonnet
reference. His global `settings.json` already carried `"model": "sonnet"`, so the global default was not
being honoured either.

`"switchModelsOnFlag"` in `/home/desktop/.claude/settings.json` was **changed from `true` to `false`** on
his instruction. **Its behaviour was never verified** — the name was the only evidence, there is no local
documentation for it and `claude --help` does not mention it. **If a model switch still happens with it
`false`, that inference was wrong and the real cause is still unfound.** Two things checked and ruled out
as the cause: `--fallback-model` is an *availability* fallback ("when the main model is busy or
unavailable"), not a safeguard path; and `modelSettings` holds entries only for `claude-opus-5-5` and
`claude-sonnet-5-5`, i.e. nothing for 5.6, so no effort level is pinned for the model he selected.

**Verification after an authorised restart.** Compare the selected identifier with the resolved model
reported for the same request in the same session. Record any reported fallback reason. A saved
default, an alias or a commit attribution alone cannot establish what ran. If the resolved identifier
is unavailable, leave the discrepancy open. No restart is authorised by this check.

## Open work, carried but NOT to be started before `RIPARTI`

- **The myelin question**, the most promising open scientific thread: does the myelin deficit follow
  neuronal activity or the systemic state `hSynI` also rescued (glucose, weight)? Science read for it and
  **wrote nothing**, standing down first, and asked that its reads be treated as unverified until
  re-read. Its own summary: *"no in-vivo contrast separates the two, one in-vitro contrast excludes
  systemic state, activity untested."* `F02`'s `next_measurement` already proposes the
  activity-suppression arm and has no glucose-clamp arm. Detail is in `research_portfolio.tsv`, RP-015.
- **Unedited and owed:** other "stable but inert" uses outside the set Science read (`analysis/` files, and
  any passage saying stability and function separate without naming P282A); the PMID 20530675 manifest and
  paper-registry row naming superseded receipt `FTR-20260909-20530675-01` (provenance-check behaviour
  unexamined, and established to be **one paper, not a class** — 1 manifest of 600, 1 registry row of 45);
  `FT-068`'s receipted bytes are not on this machine (pointer written, no re-receipt).
- **Optional, none required:** `DL:38` (`:39` beside it already says it); the `CLAIM 003` Title qualifier
  (the registry decided twice that Status stays, so lowering it would reverse a recorded decision with no
  new evidence); the `FT-122` heading (cosmetic).
- **Needs root, therefore the operator's:** 9.7 GB of the 37.3 GB "unaccounted" residual sits in root-only
  directories. One command closes it — `sudo du -x -d2 / | sort -rn | head -25`. Nothing in the 27.6 GB
  already named is LEGEND data.
- **Dated:** the weekly WWOX scan was due 2026-12-24. The evening-recap cron was due for renewal by
  2026-12-30 and is now cancelled, so **renewal is moot until it is re-armed**.
- **Never re-armed, prompt not found anywhere:** recall cron `50151e9f`.
- **Not resolved:** whether `Ludes-Meyers 2009`'s figures and supplement contain FRT (the held text has 0
  tokens against 9 in Abdeen; `PAPER 057` line 6887 says FRT-flanked neo).
- **CI at suspension:** release gates #4713, #4718, #4720 success; #4726, #4733, #4735, #4742 in progress;
  the run for `e2b94ab81` not yet listed. **None red.** Earlier census over the 101 commits after
  `fe6e6d911`: 12 completed, all green, 0 failures, 22 waiting, 67 with no run of their own **because a run
  is per push, not per commit** — that last figure is the normal shape of multi-commit pushes and is not a
  hole. Re-read before trusting it: `python3 framework/scripts/ci_runs.py status <sha>`.

---

# Archived records of the four cancelled triggers

All four were **session-only**. After `RIPARTI`, check the original text, dependencies and schedule
before any re-arming. The recap requires operator input. The separate recall prompt is still missing.

## 1 — `e9289a30` · evening recap · `2 19,20 * * *` (UTC)

> ADV EVENING RECAP trigger (operator mandate 2026-12-04, private). First run `TZ…`

**Incomplete in the listing and therefore incomplete here. Its full text is not recoverable from the
cancelled job.** What is known from the mandate it implements: a private recap to the operator at 21:00
Europe/Rome, subject `LEGEND | Recap ADV | YYYY-MM-DD`, exactly one recipient, no Cc, no Bcc, no
attachment, no draft, `includeSignature false`, body in plain text (no `#`, `*`, `|`, backticks) with
emoji kept; four sections (Scienza, Harness, Attività, Dashboard) plus an operator-facing list; bullets
rather than paragraphs, bold on the figure or verdict per line, tables wherever content is comparative or
counted. The cron also expired 2027-01-03 and needed renewal by 2026-12-30. **Reconstruct this one with
the operator rather than guessing the trigger text.**

## 2 — `9ca9e24f` · hourly check · every hour at `:37`

> ADV hourly check, FULL ROTATION (operator 2026-12-06: return to the 2026-11-29 rotation; the steady-state cap of 3 windows and the one-launch-per-turn rule are gone). Read /home/desktop/.claude/jobs/a5e6f2ad/tmp/standing_checks_slow.txt: apply its RETURN TO THE 2026-11-29 FULL ROTATION paragraph first (four seats ADV, HE, IT, SCI plus bounded SCI-type windows in parallel, no idle laboratory, consume a delivery and launch the next duplicate-checked assignment the same turn, successor at about 250k), then its EACH 4-HOUR CHECK steps every hour (git ff, tick, df, CI, dated triggers, recap timer and samples, evening recap recovery, evening worktree audit at the last check before 21:00 Rome). Count busy windows with ListAgents. One-line reply only when nothing was launched or decided.

## 3 — `aa2992f6` · direction round · every 2 hours at `:23`

> ADV two-hourly DIRECTION ROUND (operator 2026-12-06, return to the 2026-11-29 rotation). Read /home/desktop/.claude/jobs/a5e6f2ad/tmp/standing_checks_slow.txt (first paragraph). Compare the open threads and portfolio rows, the seats' state (ListAgents, deliveries since the last round), what each seat is doing and what is idle; give every idle seat work or write the reason; then append ONE short entry to disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/meetings/MEETING-20261121T113510Z-83lyojx8.md (state, deliveries consumed, directions given, replies actually received from participants, operator-facing items) per framework/protocols/cross_session_transport.md section 13, commit and land it on main with the other work. Skip the entry only when nothing changed since the previous one (say so in one line).

## 4 — `9106be02` · proactive pilot · every hour at `:11`

> Proactive Strategic Advisor pilot, hourly mechanical check [text 301e3e71]. Run: cd /home/desktop/legend-development && python3 framework/scripts/strategic_advisor.py tick --campaign disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113. First inspect the independent meeting field: when actionable, apply cross-session transport section 13 (MEETING) and run `strategic_advisor.py meeting --campaign disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113 --open` or resume its existing record. The ordinary verdict NONE does not cancel a due meeting. Use the hosting session, existing messages and current sources; no extra evaluation or cron is required. Apply cross-session transport section 12, Laboratory ownership: the ADV host is accountable for programme performance and chooses the next useful question at deliveries and closures; the analyst is a consultant, not permission to act. For EMPATHY use the tick's current operator_guidance, not a remembered instruction: choose the relevant situation, its rationale and scope; read the linked original when needed. Read research_continuity before treating a quiet verdict as a status update. RESUME_WORK or CHOOSE_WORK is a host action in this recall, even with no new event. Apply the Engine rule in roles/advisor.md, choose or recover one useful authorised step and check take-in-charge. A due MEETING can inform the direction; do not defer work already selectable. Apply the PERMANENT operator instruction of 2026-11-18 (roadmap_current.md, section 12 "Autonomous scientific leadership and urgency"): the operator is a boost, not a dependency; at each consumed delivery run the candidate-to-candidate loop (result, alternative, comparison, deepening, consumers, next choice) and say what "more promising" means; a general wait needs an updated evaluation and its ending condition. If research_continuity is empty and the verdict is NONE, DEFERRED, RUNNING, PAUSED, RESOURCES or DISABLED/EXPIRED/BUDGET, stay quiet unless something actionable changed; these mechanical verdicts do not establish that all useful work is exhausted: a blocked path is not a blocked portfolio, and an EVALUATE left unrun needs its excluded paths and a resume condition. If EVALUATE, apply the current legend-strategic-advisor skill: reconcile current originals, choose and register a host decision with `strategic_advisor.py assign --campaign disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113 --text-file <FILE>` when no further consultation is useful, or start `strategic_advisor.py evaluate --campaign disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113` in the background (run_in_background) for a separate perspective. Read drafted assignments with `status`, check each recipient is listed live by `claude agents --json`, deliver each with SendMessage (durable artifact path plus pointer), record `deliver --state SENT --to <the session named in the send's receipt>` or `UNREACHABLE`, and later verify the take-in-charge in the recipient's task record. An assignment already drafted and authorised is delivered in the turn that reads it, not at the next recall. Prepare useful work from the standing roadmap without waiting for an operator line or a distant report; read the current recipient record before claiming it is still in flight. Whatever the verdict, also read the real state (the tick's `activity` block, open records and their awaited events, the latest commits): an idle share above half without a written reason is a prompt to send, not a quiet verdict. If `python3 framework/scripts/harness_session_start.py --actor plan` reports SCOUT_DUE or TRIAGE_DUE, tell HE (plan): the weekly harness scout has no other trigger. Help a stuck session in a bounded way (find what blocks it, supply or route the input, correct your own wrong premise; never the recipient's method) and address a role only if `mandate_watch.py route --to <role>` resolves it (for an assignment recipient use the campaign map first, `recipients` in the campaign budget.json: Harness is HE, Orchestrator is IT Orchestrator, Science is SCI, and route that value; the raw role Orchestrator is AMBIGUOUS while an open mandate carries ACTOR_ID orchestrator), else keep a conditional request in the portfolio and do not record a send that did not happen. Never invent work; never write to transcripts; respect the effective operating mode and shared resources.

---

**Crons 2 and 3 reference `/home/desktop/.claude/jobs/a5e6f2ad/tmp/standing_checks_slow.txt`, which lives
in a job scratch directory and is deleted when that job is deleted.** So those two triggers will fire
against a path that no longer exists once this job goes.

**DO NOT COPY THAT FILE INTO THIS REPOSITORY.** ADV tried to, to preserve it, and the auto-mode classifier
refused with *Sensitive Information Leakage* — **correctly**. The file is 656,419 bytes and **contains the
operator's e-mail address** (two `gmail` mentions, one `@`), along with 137 lines referring to the private
recap. This is the public edition. Copying it here would have published his address, which the standing
rule "never send the operator e-mail to a service" and the public-edition boundary both forbid. **The
refusal was not an obstacle to route around; it caught a real mistake one command before it landed.**

To preserve the checklist for a re-arm, keep it **outside the repository** — a path under
`~/.claude/` that is not a job scratch directory survives job deletion — or have the operator supply a
redacted copy. Either way, the content must be de-identified before it goes anywhere tracked.
