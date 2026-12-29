---
name: legend-session-takeaways
description: 'Mandatory communicative closing for LEGEND sessions: synthesizes for the operator what the session learned, which useful leads emerge for the disease model/WWOX, biomarkers, therapies, drug repurposing, strategy, inferences, data and next steps. Uses compact, tabular, fluid output with icons and immediate takeaways. Always use it at the end of a LEGEND session, after the operational tasks and after/together with legend-capability-scout, even if the operator does not name it.'
---

# legend-session-takeaways — Cognitive closing for the operator

## Purpose

Return to the operator, at the end of a session, the cognitive value that would otherwise stay fragmented across processes, logs, scripts, lint, commit candidates and internal analyses.

This skill does not modify canonical current files and creates no claims. It is a communicative synthesis: what we learned, what matters, what it suggests for the disease model, and which leads deserve attention.

## What survives the chat

Every agent, including delegates, asks this question silently at the end of each task or before handing it off.

> **If this chat disappeared tomorrow, would LEGEND still know how to do what we just learned?**

When useful, ask what a fresh delegate would still need to reach a sound decision. Preserve the method without giving away the answer to a future blind review.

If nothing transferable emerged, or a fresh reader can already find and use it, move on. Otherwise, consider what would change a future decision or prevent a repeated mistake. A failed approach can be just as useful as a successful one.

Within scope, make the smallest useful improvement where the next agent will look. A corrected example, a link to a tested method or removing obsolete guidance may suffice. Keep the reason, evidence and limits clear. If writing is outside the brief, pass a useful gap through the existing handoff when permitted. Protect confidential material.

The question adds no report field, required edit, approval or delay.

## Mandatory rule

Before composing the closing, apply [autonomous mandate continuity](../../../framework/protocols/cross_session_transport.md#12--autonomous-mandate-continuity): reconcile the authorised objective and remaining work. This report is not a place to park executable next steps or to wait for a delivery while independent work remains.

Use [operational results and causal attribution](../../../framework/instruction/epistemic_discipline.md#operational-results-and-causal-attribution)
for technical outcomes too. Completion and diagnosis have the same evidential discipline for
every actor; a clean check is not a substitute for an unfinished objective.

At the end of every LEGEND session, beyond the completed technical tasks, return a final `Session takeaway` section.

For an analytical batch or full-text run, this skill is downstream of
`framework/protocols/session_self_evaluation.md`. Do not compose a green summary before the
executable checks and written diagnosis. The closing must state any blocked check, skipped
or waived analytical obligation, process failure/retry, residual debt and the concrete
micro-upgrade it caused. A polished summary must never erase a failed diagnosis.

It must be:
- concise;
- tabular when useful;
- readable in 30-60 seconds;
- high information density;
- oriented to the disease model/WWOX, biomarkers, therapies, drug repurposing, strategy, safety, inferences, data;
- clear on what is `DATO`, `INFERENZA`, `IPOTESI`, `ESPANSIONE`.

Use icons soberly to guide the eye. Avoid long text.

## Sources of the synthesis

Collect only from what happened in the session:
- studies triaged or analyzed;
- reports generated;
- new candidates, discoveries, insights or conflicts;
- lint/test/script results;
- updates to skills, agents, repos, procedures;
- leads that emerged from reasoning;
- limits, uncertainties, next questions.

Do not invent content. If a point is only a hypothesis, mark it.

## Recommended format

Use this schema when the session has scientific or strategic content:

```markdown
**Session Takeaway**

| Area | What emerged | Why it matters | State |
|---|---|---|---|
| 🧬 Disease model/WWOX | ... | ... | IPOTESI/INFERENZA |
| 🧪 Biomarkers | ... | ... | DATO/INFERENZA |
| 💊 Therapies/repurposing | ... | ... | IPOTESI |
| 🧭 Strategy | ... | ... | INFERENZA |
| 🛠️ Repo capability | ... | ... | OPERATIONAL |

**3 things to remember**
1. ...
2. ...
3. ...

**Next useful step**
...
```

If the session is purely technical/administrative, use the short version:

```markdown
**Session Takeaway**

| What improved | Impact | Next step |
|---|---|---|
| ... | ... | ... |
```

## Categories to consider

- 🧬 **Disease model/alleles/phenotype:** Q230P, c.1057-2A>G, WOREE/SCAR12, seizures, development, glia, myelin, excitability.
- 🧪 **Biomarkers/endpoints:** WWOX-linked biomarkers, cellular proxies, clinical endpoints, experimental readability.
- 💊 **Therapies/repurposing:** drugs, chaperones, lithium/GSK3b, MYC/WNT, neuroinflammation, Zfra/peptides, ASO/SSO, AAV/GT, window protection.
- 🧠 **Inferences/mechanisms:** pathways, interactome, stress response, p73/p53, HIF1A, JNK, tau, microglia, metabolism.
- 🧭 **Strategy:** evolutionary priorities, what to analyze next, what to down-rank, what to monitor.
- 🛠️ **Repo capability:** skills, agents, scripts, imported repos, process improvements.
- ⚠️ **Safety/uncertainty:** limits, false-positive risk, what is not yet demonstrated, what requires a clinician/treating team.

## Style

- English (or the operator's working language).
- Short sentences.
- No sermons.
- Prefer tables, 3 strong bullets, keywords.
- Do not exceed 1 screen unless requested.
- Highlight practical value: "why it matters".
- If there is a strong insight, put it on top.

## Guardrails

- Do not present IPOTESI as DATO.
- Do not give medical advice.
- Do not turn takeaways into canonical claims.
- Do not cite every technical detail: choose what helps the operator understand and decide.
- If the session was long, prioritize high-impact leads and defer the rest to the files/reports.

## Minimal closing

Every LEGEND session final response must include at least:
- what was done;
- what was learned;
- 0-3 useful leads for the disease model or the strategy — if none emerged, say so;
- the self-diagnosis verdict and any declared gap;
- micro-upgrade/capability gained, if any;
- the next step, **with its destination**: the Orchestrator through the existing handoff (executable in silico), a prioritised-question row (in vitro or in vivo, naming the decision it would change), or the operator only for a reserved decision (§21d). This closing is informative; its reading or an answer to it is not a dependency for work already authorised. See [who receives a next step](../../../framework/protocols/cross_session_transport.md#who-receives-a-next-step).
