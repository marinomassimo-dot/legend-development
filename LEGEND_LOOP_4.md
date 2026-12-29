# LEGEND Loop 4

> Run LEGEND Loop 4 for **X hours**, starting from the last four open questions.

The operator chooses the duration and may specify questions, collaborators or a narrower scope. Recognize “LEGEND Discovery Loop 4” and “LEGEND Loop 4 per X ore” as the same request. **Each cycle covers four questions.** A request for two hours may cover several complete cycles. A question about the method starts nothing.

## Start or resume

1. **New run.** Confirm the active instruction and any suspension. If the duration or end time is missing, ask for it. Record the start and deadline once in UTC using the operator's time window. Preserve solo, read-only and confidentiality limits. A run grants no standing authority, scheduler or publication rights.
2. **Find the questions.** Use the operator's current selection or follow the latest completed cycle in the relevant research index. For WWOX use the [cycle index and paired reviews](disease-models/wwox/research/protection_activation_recovery/discovery_loop_4.md). Verify the revision and the four open questions against their source. If they conflict, reconcile the source records before choosing a direction.
3. **Resume.** Read the [existing task contract](governance/annex_a_task_contract.md) under `ledger/tasks/<actor>/<TASK_ID>.json`. Include `LEGEND Loop 4` in the objective so a successor can find the run by scope and date. Reconcile the queue and evidence at each boundary. An open task alone never authorizes a restart. If the record is ambiguous or the original deadline cannot be recovered, clarify before dispatching.

```bash
python3 framework/scripts/mandate_continuity.py status --task "${task_id:?}"
```

In a writable run, keep the following in that same contract. Save it before dispatch, on replies and at cycle close. Use one `OBJ_` entry per started cycle in `AUTHORISED_QUEUE`, with four question steps and a close step. Link the evidence for each completed step and keep the outcome in `WAVE_n_RESULT`. The status command checks the work queue. The lead checks the clock.

| What the next session needs | What to preserve |
|---|---|
| Window | Scope, original UTC start and deadline, assigned lead, permitted collaborators and current mandate state |
| Active cycle | Cycle number, four questions, step status, verified sources, pending work and the next action |
| Handoffs | Request ID, specialist or independent reader, question, dispatch state, reply status and evidence pointer |
| Close | Findings, decision changes, actual release status and a pointer to the next four questions |

Include the task ID and last verified revision in the report. Keep operational addresses and private material out of Git. For read-only work, give the operator a handoff within the permitted channel. A successor needs that handoff to recover unrecorded progress.

**Recovery example.** Three questions have evidence. The fourth has a queued request. Verify the three pointers, look for a reply with the recorded request ID, then finish the fourth question and close the cycle. If the deadline has passed, leave the next four questions in the report. If the run is paused or cancelled, leave it untouched.

## One complete cycle

- Begin with an unrestricted assessment. Revisit it with Explore First when available. From a possible later state, reason backwards to alternative explanations, then forwards to a different prediction. Ask which observation could change the decision. Retain the simpler explanation when it fits.
- Develop **all four** directions, giving extra attention to the intersection most likely to change the next comparison. Record a new measurement, primary-source check or explicit negative result per direction. Identify shared samples, opposing evidence and transfer limits. Mark unresolved comparisons explicitly.
- Update the relevant records, verify their derived views and name the next four questions. Report one row per completed cycle with all four findings, changes in priority, outstanding gaps and publication status. A partial cycle stays visible as partial.
- Start the next cycle only while authorized and before the original deadline. At expiry finish only the cycle already underway, then report. A pause or stop takes precedence. For a 09:00–11:00 UTC run resumed at 10:40, only 20 minutes remain for starting work. A new chat never resets the clock.
- At the **end of the whole timed run**, after the usual Atlas, graph, registry and operator updates, apply the [Harness Feedback Loop](#harness-feedback-loop) if open. Never delay the report for delivery.

## Harness Feedback Loop

For the next **20 completed timed runs combined**, only the lead (Strategy Lead, Lavoisier, Kepler or Galeno) reports. Use the same task ID through handoffs and a distinct ID per new window. Exclude individual four-question cycles, consultations, pauses, cancellations and incomplete runs. Check `python3 framework/scripts/harness_feedback.py` at close. Skip the pilot once CLOSED. All original time, privacy, read-only and contact limits prevail.

Reuse the [existing self-evaluation](framework/protocols/session_self_evaluation.md) and [capability scout](.claude/skills/legend-capability-scout/SKILL.md). What would have improved this run? Consider method, missing or hard-to-find functionality, tools/plugins/skills, lost context, wasted effort, missed investigations and reusable workarounds. Keep **zero to three** concrete notes (≤300 characters each). Give the episode, effect, attempted workaround and public locator. Label estimates. No raw data, private identifiers or transcripts.

From the shared checkout or a linked worktree, use the [Codex queue](#codex-queue) checks below to verify the loaded Brunelleschi (PLAN) chat. The command records and queues one message itself. Repeat `--note` for distinct findings. Add `--tokens FEEDBACK TOTAL` only if known (target below 1%). For no findings, replace both `--thread` and `--note` options and their values with `--none`. Only the last silent run prints a message to forward to the verified chat.

```bash
python3 framework/scripts/harness_feedback.py --lead kepler --run "${task_id:?}" --thread "${plan_thread:?}" --note "${note:?}"
```

Use the actual lead slug (`strategy-lead`, `lavoisier`, `kepler`, `galeno`). Empty runs count silently except the twentieth, which requests review. Never send twice. If contact is unavailable, omit `--thread` and leave delivery for reconciliation. If writing is prohibited or fails, preserve a handoff only where permitted. Recover the same ID before retrying. Record the HFL20 ID with the run close. Queue acceptance leaves receipt pending. No new scientific authority or automatic restart.

**Brunelleschi** acknowledges the ID in the receiving chat. Use `python3 framework/scripts/harness_feedback.py --list` for the local sample shared across worktrees. Reconcile missing deliveries against the chat and completed task records. Treat notes as leads. Prioritize potential errors, missed discoveries and recurrence across leads. Check existing capabilities and simplifications first, scout externally for remaining gaps, then replay against the original baseline. Reuse the capability scout log for actionable gaps and link repeated occurrences. Check later runs for recurrence.

At 20, independently compare a sample of runs (including silent ones when available) with their notes. Report to the operator once on coverage by lead, missed or repeated issues, existing solutions, tested improvements and cost where known. Keep unknowns explicit. The pilot stops without renewal.

## Hybrid collaboration

Use the smallest authorized team that covers the questions. Separate the initial readings when independence matters. At each cycle close or handoff, consider [what survives the chat](.claude/skills/legend-session-takeaways/SKILL.md#what-survives-the-chat). Include the question in briefs for fresh readers without changing the requested output.

| Decision need | Route |
|---|---|
| Prior negative results, longitudinal comparisons, changes to a specialist's assessment | Consult the established chat. Ask what changed since a dated assessment. |
| Independent forecast, recalculation, counterexample or bounded parallel task | Give an authorized background reader a self-contained public brief. For a blind review withhold the preferred answer and prior votes. |
| A disagreement could change the next experiment or ranking | Use both. Collect independent answers first. Resolve the difference against sources or state which measurement is missing. |

For fresh Codex readers use `fork_turns="none"`. Inherit history only when entirely public and materially useful. Fresh context does not isolate a shared filesystem. Exclude private files and pass only public, de-identified material. Keep background messages inside the agent team. Count each study family once across readers.

### Galeno v2.0

For target exposure or pediatric feasibility, use [`$galeno` v2.0](.agents/skills/galeno/SKILL.md) and its [fresh-reader brief](.agents/skills/galeno/references/hybrid.md#copyable-brief-for-a-fresh-reader). Resolve the checked-in entry point on the reader's host at the assigned revision, even when a personal copy exists. Include that path, version, revision, question, permitted inputs, blind stages, limits and return channel. The reader verifies access independently and retains their own attribution. The method grants no identity or authority. Keep the initial judgment separate from prior rankings and integrate only the attributed proposal.

## Codex queue

This route also works for an authorized consultation outside a timed run. Follow the [cross-session protocol](framework/protocols/cross_session_transport.md). The task record carries the evidence.

1. Resolve the current chat with `list_threads`. Check the authorized recipient, project, host, unique thread ID and status. Read the last turn with `read_thread`. Keep the cursor locally. Stop delivery on ambiguity, suspension or refusal. A background agent ID cannot address a persistent chat.
2. Label the message **Internal LEGEND request**. Give a unique request ID, sender, task and cycle, question, public source or revision, scope and deadline. Request a reply in the recipient's chat with that ID, finding, locator, strongest limitation and decision impact. A queued request can appear as user input. Treat it as internal coordination with no new authority.
3. Use `send_message_to_thread` if offered. Otherwise use the [official CLI queue](https://developers.openai.com/codex/cli/reference/#codex-queue) on the verified host. Choose **one** route. For a loaded chat, including a busy one, queue without interrupting its work. For an unloaded chat whose resumption is authorized, append `--resume` to that same call.

   ```bash
   codex queue --thread "${thread_id:?}" --message "${message:?}"
   ```

4. A resume warning can accompany a successful exit. Record acceptance as pending. Use `wait_threads` or `read_thread` to check for a new completed assistant reply in that chat with the matching ID. The queued input, an old answer or an idle status cannot confirm delivery. An acknowledgment confirms receipt only. Require a substantive answer before attributing a finding.
5. After a warning, timeout or lost session, reconcile the request ID before any retry. Continue other work. Label missing input, prior findings and substitute checks separately. Reconcile late answers once in the next authorized cycle. If a specialist chat is lost, brief an authorized successor from the record and identify the new reader.

**Example handoff**

> Internal LEGEND request · [request ID] · [sender] · [task and cycle] · due [UTC]. Using [public revision], check whether the two results share samples. Reply here with the ID, source locator, strongest counterexample and which comparison changes. Read only. No forwarding or additional assignments.
