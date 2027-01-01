# LEGEND Loop 4

> Run LEGEND Loop 4 for **X hours**, starting from the last four open questions.

The operator chooses **X** and may specify questions, collaborators or a narrower scope. “LEGEND Discovery Loop 4”, “LEGEND Loop 4 per X ore” and “X ore ibride con discontinuità intellettuale” use the same [hybrid rhythm](#fresh-perspectives-during-the-run) by default. **Each cycle covers four questions.** Several cycles can fit in one window. A question about the method starts nothing.

## Start or resume

1. **New run.** Confirm the active instruction and any suspension. If the duration or end time is missing, ask for it. Record the start and deadline once in UTC using the operator's time window. Preserve solo, read-only and confidentiality limits. A run grants no standing authority, scheduler or publication rights.
2. **Read [SINAPSI](#sinapsi) before choosing the four questions.** On each authorized start or resume, handle unanswered editions and pending §5 revisions first, even when the date of the latest report has not changed. The previous four open questions remain provisional. Preserve blind and source-first work as described below.
3. **Find the questions.** Use the operator's current selection or follow the latest completed cycle in the relevant research index. For WWOX use the [cycle index and paired reviews](disease-models/wwox/research/protection_activation_recovery/discovery_loop_4.md). Verify the revision and the four open questions against their source. If they conflict, reconcile the source records before choosing a direction.
4. **Resume.** Read the [existing task contract](governance/annex_a_task_contract.md) under `ledger/tasks/<actor>/<TASK_ID>.json`. Include `LEGEND Loop 4` in the objective so a successor can find the run by scope and date. Reconcile the queue and evidence at each boundary. An open task alone never authorizes a restart. If the record is ambiguous or the original deadline cannot be recovered, clarify before dispatching.

```bash
python3 framework/scripts/mandate_continuity.py status --task "${task_id:?}"
```

In a writable run, keep the following in that same contract. Save it before dispatch, on replies and at cycle close. Use one `OBJ_` entry per started cycle in `AUTHORISED_QUEUE`, with four question steps and a close step. Link the evidence for each completed step and keep the outcome in `WAVE_n_RESULT`. The status command checks the work queue. The lead checks the clock.

| What the next session needs | What to preserve |
|---|---|
| Window | Scope, original UTC start and deadline, assigned lead, permitted collaborators and current mandate state |
| Active cycle | Cycle number, four questions, step status, verified sources and pending work. Carry forward the provisional choice, any open objection and the next observation that could change it. |
| Handoffs | Request ID, specialist, delegate or independent reader, question, dispatch state, reply status and evidence pointer |
| Close | Findings, decision changes, actual release status and a pointer to the next four questions |

Include the task ID and last verified revision in the report. Keep operational addresses and private material out of Git. For read-only work, give the operator a handoff within the permitted channel. A successor needs that handoff to recover unrecorded progress.

**Recovery example.** Three questions have evidence. The fourth has a queued request. Verify the three pointers, look for a reply with the recorded request ID, then finish the fourth question and close the cycle. If the deadline has passed, leave the next four questions in the report. If the run is paused or cancelled, leave it untouched.

### SINAPSI

The Orchestrator supplies one internal scientific brief across linked worktrees. Read the full edition, especially sections 3 and 4. **Strategy Lead (SL), Lavoisier (LA) and Keplero / Kepler (KE)** use the shared reader below before selecting, confirming or dispatching a round. Use your assigned reader code. It does not assign an actor or grant authority. Other participants read the shared `files/handoffs/SINAPSI/latest.md` and check for updates to editions they answered.

```bash
root="$(git rev-parse --path-format=absolute --git-common-dir)/.."
python3 -IB "$root/framework/scripts/sinapsi_start.py" "${reader:?SL, LA or KE}"
```

**Before round selection.** Read the first pending item in full. An E item is the original report. Answer it independently before viewing its §5, including a missed response from an earlier date. R1, R2 and subsequent items are the Orchestrator's dated interpretations. For each, cite its ID in your own chat and in the current task's SINAPSI field. Explain adoption, reasoned dissent or the missing observation and how it affects your provisional comparison. Record that decision using the same command with the following arguments. It displays the next item.

```bash
python3 -IB "$root/framework/scripts/sinapsi_start.py" "${reader:?}" \
  --record "${item_id:?}" --task "${task_id:?}" --round "${round_id:?}" \
  --before "${prior_choice:?}" --after "${revised_choice_and_reason:?}" --test "${discriminating_observation:?}"
```

Continue until no item remains. Recheck before fixing the questions if new feedback arrived. Keep each researcher's own direction and acknowledge operator-selected questions. A completed response to the original does not cover a later synthesis. A decision entered here still needs verification in the round. In read-only work, use the permitted handoff instead of writing. If the reader is unavailable, check the dated originals and pending notes in the shared handoff manually. Keep gaps open. Never wait for colleagues or restart a closed run to clear a pending item.

**Daily edition.** The Orchestrator requests four independent background reviews, each with a fresh context and explicit `reasoning_effort="ultra"`, in succession under the [delegation budget](framework/protocols/delegation_budget.md). Cover scientific memory, causal alternatives, quantitative robustness and strategy across research directions. Verify the replies against the sources. Distinguish requested effort from observed effort and disclose any missing review. End both the inline and shared report with this question for researchers.

> In che modo questo rapporto ha modificato le associazioni e i legami che individui, la direzione della tua ricerca e la tua visione d’insieme? Come ti ha permesso di affinare la scelta e lo sviluppo dei prossimi round?

**Required reply.** Each participating researcher answers once per edition in their own chat and records a concise answer in their existing task record under `SINAPSI` (or in the read-only handoff). Use the date, cutoff and round. Name the report section, the link it changed or challenged, the intended choice before reading, the next comparison now chosen and why, the observation that could reverse it, and any overlap avoided. Acknowledge prior work. An unchanged choice needs the alternative weighed and the reason to retain the original direction. An acknowledgment alone is incomplete. Check the original evidence before adopting a suggestion.

**Verify use.** At the next applicable round close, add a pointer to the actual question, analysis or decision and explain any divergence from the plan. At each daily review the Orchestrator reconciles expected participants against dated answers and those pointers, including open items from earlier editions. Distinguish missing, legitimately deferred, answered, and verified in a round. Report gaps and preserve pending follow-up in the local handoff. Never count dispatch, a read receipt or a proposed change as completed application.

**After the replies.** When combining replies changes a comparison, produces a usable shared measure or exposes a consequential disagreement, the Orchestrator adds a dated §5 to the source edition before the closing question. Keep the original and the individual contributions. State the added inference, its limits, what would disprove it, who can use it and the source locations. Distinguish reuse from independent evidence. The next daily brief carries forward only material changes and unresolved decisions, with a pointer to the dated synthesis. A report alone never qualifies a scientific claim for Atlas.

**Return the interpretation.** The Orchestrator sends the shared conclusion, a pointer to §5 and its implication for each recipient back to the authorized participants who already responded. Use the [Codex queue](#codex-queue) only under explicit operator authorization. Track delivery once per edition, revision and recipient. Keep deferred deliveries open across date changes. Reconcile startup responses with the visible reply and the current mandate before any dispatch. If the recipient already answered the synthesis at startup, verify that response and skip a duplicate message. Filing §5 alone leaves delivery pending.

At the first natural break in an ongoing run, check for a new edition **or a new §5 on the same edition**. Read only the new material if already briefed. In the normal round update, cite the dated synthesis and indicate adoption, reasoned dissent or the missing observation. No second questionnaire. The Orchestrator verifies use against the round and carries unresolved questions into the next edition.

Protect the original deadline, scope and independent judgment. Blind, source-first and fresh independent readers defer exposure until their independent answer is recorded and disclosure is allowed. No report authorizes a restart, assigns work or changes rankings.

If absent, incomplete or older than 24 hours, record the gap and use the latest available evidence without waiting. At the next natural break check for a newer edition. Record only what actually changed. Keep reports and private paths out of Git.

## Fresh perspectives during the run

**Keep one lead and one deadline.** Reconsider direction once per flexible stretch of work, while there is time to act. In a long run, start with roughly two-hour stretches. Adjust at natural breaks, after a surprise or when one explanation dominates. A short run can use a single reflection at a cycle boundary. These reflections add no timer, task, extra cycle or feedback submission.

**Reconsider the next investment.** Use these questions privately, without a written questionnaire.

1. Which initial belief have I abandoned?
2. Which hypothesis survives only by adding more assumptions?
3. Which promising direction have I neglected?
4. Starting now, would I spend the next hour the same way?
5. If my main theory were entirely wrong, which results would I keep?
6. Which compounds or combinations have become interesting because of what we learned?
7. Which question could materially change the Foundation's priorities?

**Ask a fresh reader periodically.** While the lead continues, use [Hybrid Delegation](#hybrid-collaboration) with an empty context for each new perspective. Limit the scientific brief to the operator's original objective, permitted evidence including contrary findings, key experimental results and remaining resources. Keep the lead's preferences, conclusions, rankings and search history hidden. Check filenames, links and metadata for clues. Restrict the reader to the packet and include the usual scope, deadline and return instructions.

> Imagine encountering this problem today. Where would you invest the next two hours, or the remaining time if shorter? Which scientific or pharmacological opportunity looks most promising? What observation would change that choice?

The reader proposes a direction. Use the separate [Blind Reviewer](#blind-reviewer) procedure to judge a specific claim. Collect the proposal before sharing the lead's choice. Keep, redirect or simplify the plan. Note consequential changes and unresolved objections in the existing task record. On resume, check prior handoffs before dispatching again. Under solo or resource limits, reconsider locally and identify any missing independent view.

**Explore pharmacological possibilities after a consequential finding.** When a result opens or changes a plausible intervention, ask a fresh method delegate to explore it within the remaining budget. Use [Explore First and Galeno](#galeno-v20) with their access and attribution rules. Start with free judgment, then use Explore First to widen the search.

> Follow the mechanism forward. Then imagine useful neuronal function has returned. Work back freely from that state. What else could have changed, even at a distant point in the network? Consider new compounds, repurposing, pairs or triples, a partner that offsets a trade-off, or a simpler explanation. What would distinguish these possibilities?

Use Galeno to check target exposure and feasibility after ideas emerge. For a promising combination, ask what each partner adds beyond the others and what might worsen. A simpler mechanism or no new compound is a useful outcome. Keep proposals separate from evidence of benefit. Respect the shared [delegation budget](framework/protocols/delegation_budget.md), ordinarily one active delegate at a time.

**Preserve intuition, expand imagination and keep the way back to the simplest explanation open.**

**Foundation funding.** Resolve uncertainty in silico where possible and leave remaining doubts explicit. Consider funded experiments only downstream of robust in silico analysis and compelling evidence for a highly promising drug candidate suitable for pediatric use with a very favorable cost–benefit balance. A request to clear a doubt alone is ineligible. Funding remains an operator decision.

## One complete cycle

- Begin with an unrestricted assessment. The lead uses [Explore First](#galeno-v20) in every cycle, including on resume. Load once per context after the initial judgment and reapply without repeating the brief. From a possible later state, reason backwards to alternative explanations, then forwards to a different prediction. Ask which observation could change the decision. Retain the simpler explanation when it fits.
- Where useful, revisit [scientific memory](framework/manuals/scientific_graph.md#scientific-memory) after that first exploration. Look for an analogous function, an abandoned alternative or a premise the new observation challenges. Targeted verification can start at the record. Keep blind packets separate. If the choice changes, the existing dossier can say why, what remains valid and what would reopen the alternative. An optional [finding-specific note](framework/manuals/scientific_graph.md#a-note-for-one-finding) keeps that decision with its own evidence. Date a fresh reassessment and leave undocumented past reasons open.
- Develop **all four** directions, giving extra attention to the intersection most likely to change the next comparison. Record a new measurement, primary-source check or explicit negative result per direction. Identify shared samples, opposing evidence and transfer limits. When relevant, [check](framework/protocols/loop4_feedback.md) baseline and calibration per endpoint, selection before adjustment and replay coverage per table. Mark unresolved comparisons explicitly.
- Whenever evaluating combinations, use the [five functional dimensions](disease-models/wwox/research/resilience_combinations/functional_review.md) for every ID in both orders, including triples and holds. Check timing precision across the profile and report trade-offs and incremental value. Keep blind first passes independent. Apply delivery constraints once. Preserve prior editions.
- Near cycle close, consider a blind pass on one consequential judgment, including apparent consensus. Record the lead’s provisional view privately before dispatch, then reconcile once or mark pending without delaying closure.
- When choosing the next four questions, use any [fresh perspective](#fresh-perspectives-during-the-run) available. Update the relevant records and verify their derived views. Report one row per completed cycle with all four findings, changes in priority, outstanding gaps and publication status. A partial cycle stays visible as partial.
- Start the next cycle only while authorized and before the original deadline. At expiry finish only the cycle already underway, then report. A pause or stop takes precedence. For a 09:00–11:00 UTC run resumed at 10:40, only 20 minutes remain for starting work. A new chat never resets the clock.
- At the **end of the whole timed run**, after the usual Atlas, graph, registry and operator updates, apply the [Harness Feedback Loop](#harness-feedback-loop). Never delay the report for delivery.

## Harness Feedback Loop

After **every completed timed run**, the lead reports once using the same task ID through handoffs. Exclude individual cycles, consultations, pauses and incomplete runs. Include Explore First version and actual use or the access gap in the existing report. Preserve the original time, privacy, writing and contact limits.

Reuse the [self-evaluation](framework/protocols/session_self_evaluation.md). What would have improved this run? Consider method, tools, plugins, skills, missing functionality, lost context, missed opportunities and reusable workarounds. Give zero to three notes (≤300 characters each) with episode, effect, attempted remedy and public locator. Label estimates. No raw data, private identifiers or transcripts.

**Lead** (`strategy-lead`, `lavoisier`, `kepler`, `galeno`). Save locally and queue the ID to PLAN. Repeat `--note` for distinct findings or replace it with `--none` for a silent close. Record the version used (e.g. `3.5`), `unavailable` or `skipped`. A gap or the twentieth review also alerts PLAN. Optional `--tokens FEEDBACK TOTAL` when known (target below 1%).

```bash
python3 framework/scripts/harness_feedback.py --lead kepler --run "${task_id:?}" --thread plan --explore-first "${version_or_gap:?}" --note "${note:?}"
```

Record the returned ID. If contact is restricted or uncertain omit `--thread`. If writing is prohibited, use only a permitted handoff. Never wait for delivery, duplicate a dispatch or resume another chat.

**Brunelleschi (`plan`)** owns [recovery and follow-through](framework/protocols/loop4_feedback.md#plan-follow-through) after each run. Read `--pending`, acknowledge, plan and implement shared improvements, verify and record a decision per actionable ID. A local timer recovers overdue work. The sample review at 20 does not end this responsibility.

## Hybrid collaboration

**LEGEND Hybrid Delegation** works inside and outside timed runs. The authorized requester can dispatch a background reader directly whenever useful. Choose the smallest contribution that meets the need.

| What is missing? | Who to ask |
|---|---|
| An independent check, calculation or alternative explanation | **Independent reader.** Give a fresh reader the question and permitted evidence. |
| A judgment free from the current answer or ranking | **[Blind Reviewer](#blind-reviewer).** Request a blind pass whenever useful, even to check an apparent consensus. No prediction of a decision change is required, including when contacting the Blind Reviewer directly. Verify blindness for each item. |
| A specialist's method that another reader can apply | **Specialist delegate.** The requester briefs a fresh reader directly with the relevant public method. Use the [WWOX examples](disease-models/wwox/research/protection_activation_recovery/discovery_loop_4.md#specialist-contacts) or the equivalent for your project. |
| First-hand continuity, unresolved disagreement or a decision that needs the specialist's own judgment | **Persistent specialist.** Use the [verified chat](#codex-queue). Ask what changed since a dated decision. Respect a named request for the person. |

**Protect ongoing work.** For specialist advice, choose the persistent chat over a background delegate when you need first-hand continuity, the specialist's own judgment could change the decision, or the operator requests them. This criterion applies only to that choice. Group routine follow-ups for the next natural break. A specialist receiving one during a cycle can finish the current comparison first. Flag an issue for immediate attention if it could invalidate work in progress or change a decision due before that break. Operator instructions and stops take precedence. Continue independent work while replies are pending. If a reader is unavailable, handle what you can and label the gap.

**The requester owns the handoff.** Follow the existing [delegation budget](framework/protocols/delegation_budget.md). For background work use a fresh context (`fork_turns="none"` in Codex), public inputs and the relevant method at the assigned revision. Never forward a parent transcript. A delegate contributes under their own attribution, without the specialist's identity, authority or private memory. The requester reconciles the result once in the existing task, preserving dissent and counting each evidence family once. If both readings matter, collect the independent view before sharing prior judgments.

### Short brief to adapt

Use this brief for a background reader. For the persistent blind peer use the [peer request](#blind-reviewer) below.

> [Request ID] · [requester] · [task or cycle if applicable]. As [reader or method delegate], address [question and comparison]. Use [permitted public inputs, revision and method path/version if relevant]. Withhold [material] until [reveal condition]. Return [requested output] to me here, with the decisive source, limitation and what would change your view. Flag consequential access gaps. Read only. Do not start agents or contact others. [Existing deadline if any.]

Include the [silent closing reflection](.claude/skills/legend-session-takeaways/SKILL.md#what-survives-the-chat) for readers without it. Use it at handoff and cycle close. A consultation adds no timed run or separate feedback submission.

### Blind Reviewer

**Scientist peer.** The operator-designated Blind Reviewer has `ACTOR_ID=scientist-h` and the [shared Scientist contract](roles/scientist.md). The reviewer owns the scientific judgment, can dissent and has the same review rights and responsibilities as any Scientist. Blindness belongs to the assignment. Formal peer review follows the contract. A routine blind check creates no approval step.

**Identity across sessions.** The initial A–C list is not a ceiling. For a new authorized Scientist, check the existing Agent Cards and historical assignments before choosing an unused suffix (after `z`, continue with `aa`, `ab`, …). Keep the ID across session changes. For an assigned peer, follow [registration and capability checks](governance/annex_i_bootstrap_deployment.md) before claiming verified access. A profile alone cannot register or wake anyone.

**Blind pass.** The requester keeps the key and previous verdict. Send the persistent peer a neutral question, what is hidden and only the permitted first-pass material. Check evidence selection, filenames, links and metadata for clues. A fresh chat still shares the filesystem. Report familiarity with the subject separately from exposure to the prior verdict, including for a replacement reader.

**Before judging each item, `scientist-h` checks for prior exposure.**

- **Clear.** Review personally.
- **Possible or certain exposure.** Disclose the risk without revealing the answer. The persistent peer dispatches one authorized background reader within the existing budget (`fork_turns="none"` in Codex). Forward the original neutral brief and packet unchanged, without interpretation or history. Supply the [read-only profile](.claude/agents/legend-blind-reviewer.md) body directly in Codex. The reader cannot delegate. If the packet leaks the answer, ask the requester to remask it first.

**On substitution**, leave the first judgment entirely to the reader. Return it verbatim with the reader's own attribution and disclose the substitution. Only the verified peer can sign as `scientist-h`. Keep any later peer assessment separate. If delegation is barred or unavailable, or the reader recognizes the answer, report the blind check as unresolved.

The requester records the first pass before any authorized reveal and integrates it once. For a formal comparison use the [controlled benchmark protocol](framework/protocols/controlled_benchmark_ab.md).

**Example request to the persistent peer**

> Apply the Blind Reviewer procedure. If exposure is possible, dispatch one fresh reader with the neutral brief below.
>
> Compare A and B using only the two supplied public tables. Which comparison better separates the proposed mechanisms, or is this undecidable? Return your judgment and the decisive row before seeing the current ranking. Flag any recognition. Do not look up the study or start agents.

### Galeno v2.0

For target exposure or pediatric feasibility, use [`$galeno` v2.0](.agents/skills/galeno/SKILL.md) and its [fresh-reader brief](.agents/skills/galeno/references/hybrid.md#copyable-brief-for-a-fresh-reader). Resolve the checked-in entry point on the reader's host at the assigned revision, even when a personal copy exists. Include that path, version, revision, question, permitted inputs, blind stages, limits and return channel. The reader verifies access independently and retains their own attribution. The method grants no identity or authority. Keep the initial judgment separate from prior rankings and integrate only the attributed proposal.

**Explore First.** Include `$explore-first` for the lead and open discovery delegates. Keep neutral first passes and fixed validations independent. The reader checks their own catalog, resolves the actual path and reports the loaded version against the [3.5 Experimental inventory and rights note](THIRD_PARTY_NOTICES.md#explore-first-35-experimental). Never transfer the sender's copy. If unavailable, continue with the assigned method alone and disclose the gap. If the task requires that exact version, leave only that comparison open. [Clean-profile check](docs/galeno-portability.md).

## Codex queue

This route also works for an authorized consultation outside a timed run. Follow the [cross-session protocol](framework/protocols/cross_session_transport.md). The task record carries the evidence.

1. Resolve the current chat with `list_threads`. Only [HFL ID notices and recovery](#harness-feedback-loop) use PLAN’s standing local opt-in. Check the authorized recipient, project, host, unique thread ID and status. Read the last turn with `read_thread`. Keep the cursor locally. Stop delivery on ambiguity, suspension or refusal. A background agent ID cannot address a persistent chat.
2. Label the message **Internal LEGEND request**. Give a unique request ID, sender, task and cycle, question, public source or revision, scope and deadline. Request a reply in the recipient's chat with that ID, finding, locator, strongest limitation and decision impact. A queued request can appear as user input. Treat it as internal coordination with no new authority.
3. Use `send_message_to_thread` if offered. Otherwise use the [official CLI queue](https://developers.openai.com/codex/cli/reference/#codex-queue) on the verified host. Choose **one** route. For a loaded chat, including a busy one, queue without interrupting its work. For an unloaded chat whose resumption is authorized, append `--resume` to that same call.

   ```bash
   codex queue --thread "${thread_id:?}" --message "${message:?}"
   ```

4. A resume warning can accompany a successful exit. Record acceptance as pending. Use `wait_threads` or `read_thread` to check for a new completed assistant reply in that chat with the matching ID. The queued input, an old answer or an idle status cannot confirm delivery. An acknowledgment confirms receipt only. Require a substantive answer before attributing a finding.
5. After a warning, timeout or lost session, reconcile the request ID before any retry. Continue other work. Label missing input, prior findings and substitute checks separately. Reconcile late answers once in the next authorized cycle. If a specialist chat is lost, brief an authorized successor from the record and identify the new reader.

**Example handoff**

> Internal LEGEND request · [request ID] · [sender] · [task and cycle] · due [UTC]. Using [public revision], check whether the two results share samples. Reply here with the ID, source locator, strongest counterexample and which comparison changes. Read only. No forwarding or additional assignments.
