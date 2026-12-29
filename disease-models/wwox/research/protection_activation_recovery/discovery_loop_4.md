# LEGEND Discovery Loop 4

Use **LEGEND Loop 4** for a time-limited series of complete research cycles. Hybrid collaboration is the default when the operator authorizes it.

> Run LEGEND Loop 4 for two hours, starting from the last four open questions.

The request creates no scheduler, publication permission or standing assignment. Respect any solo or read-only scope. Leave suspended sessions, jobs and laboratory activities untouched.

## One complete cycle

- Start with a free assessment and revisit neglected explanations with Explore First. Develop four related questions, emphasizing the intersection that could change the next comparison. A simpler explanation can win.
- Assign each question a lead and choose the collaborators below. Work in parallel where useful. Share only public, de-identified material. Keep private context outside handoffs and records.
- Close each cycle on a new measurement, primary-source check or explicit negative result in each direction. Record controls, conflicting evidence, source families, transfer limits and what would change the decision. State when the data cannot separate the mechanisms.
- Link the findings to Atlas and Map, update the active portfolio and discovery ledger, and propose any central registry changes via the established review route. Timestamp both combination reviews in UTC. Mark changes in mechanism and delivery separately. Keep ties and unchanged positions when warranted.
- Name the next four questions and begin again within the requested time window. At the boundary, finish the active cycle and check the release. Report a row per cycle with four findings, changes to priorities and publication status.

The purpose of the rankings is to choose research comparisons. They do not predict benefit, safety or a clinical sequence.

## Hybrid collaboration

| Need | Who to involve | What to bring back |
|---|---|---|
| Continuity across cycles | The established Keplero, SCI_CODEX and Galeno chats | Keplero checks primary evidence and shared samples. SCI_CODEX challenges causal transfer. Galeno checks exposure, feasibility and trade-offs. Each flags what has changed since the previous assessment. |
| Independent judgment or bounded parallel work | An authorized background agent | A separate prediction, a reproducible calculation or a search for a counterexample. Use a self-contained public brief and a fresh context for independent reads. |
| A disagreement that could change the next comparison | Both, with separate first readings | Collect the independent answer before sharing the specialist's verdict. Compare the decisive assumptions and identify a measurement that could separate them. |

Use the smallest team that covers the request. When independence matters or the parent history contains private material, use `fork_turns="none"` and exclude private files. Inherit context only for entirely public work that benefits from it. Keep the same study family counted once across readers.

## Reaching an existing specialist chat

1. Verify the authorized recipient, project, host, thread ID and current status. Record the last turn. Resolve ambiguity before sending. A role, display name or background agent ID alone cannot identify a chat.
2. Label the message **Internal LEGEND request**. Include a unique request ID, cycle, sender, question, public revision or source, scope and deadline. Ask for a reply in that chat with the ID, finding, source locator, strongest limitation and decision impact. A queued request may appear as user input. It conveys no extra authority to act, delegate or publish.
3. Use `send_message_to_thread` when available. If absent, the [Codex CLI queue](https://developers.openai.com/codex/cli/reference/#codex-queue) can reach a verified thread on the same host. Use `--resume` only when resuming that specific chat is authorized. Never use a fallback to override a refusal or suspension.

   ```bash
   codex queue --thread "$thread_id" --message "$message" --resume
   ```

4. Treat queue acceptance as pending. Check `wait_threads` or `read_thread` for a new completed assistant reply in that thread with the matching ID. Acknowledgment confirms delivery only. On warning or timeout, inspect the existing request before considering any retry. Use agent messaging within the background team.
5. Continue independent work while waiting. If a chat cannot be reached, use a dated public finding or a separate authorized review and identify its actual source. At close, distinguish fresh replies, prior findings, independent checks and missing input. Reconcile late replies in the next authorized cycle and count each request once.
