# HE evaluation of the Autonomous Scientific Discovery Loop proposal (2026-12-01)

Hypothesis level; proposal review only, nothing implemented, nothing is medical advice. Read: `PROPOSAL_FOR_PLAN_20261201.md` in full, plus the existing files named below (checked by opening them). Not re-run: any tool at steady state. My window is past 250k, so this is a short note with no delegate.

## Verdict

Sound in intent; **about half of the ten changes already exist or add a standing component the proposal itself forbids.** Keep a core of five (changes 1, 3, 6, 7 modified, 10 as one sentence) plus the discrimination idea inside change 5. Two of the changes **increase** dependence on ADV (7 and, as written, 8). The pilot is sound once its stop rule is made measurable.

## 1. Single point of failure: where dependence rises

| Change | Effect | Fix |
|---|---|---|
| 7 Reopening "ADV may authorise" | **Raises** dependence on ADV: today the actor who finds a `REVIVAL_TRIGGER` met can act within the existing decision authority (LEGEND_CORE 21d) | The finder records trigger text, new evidence and perimeter in the portfolio row and reopens; the daily reconciliation reviews afterwards; ADV audits, never gates. ADV unavailable then stalls nothing |
| 8 SCI_CODEX mandate row + rotation counter | The row reads through the existing recall (no new dependence). The counter has no named owner, so it will default to ADV | Name the writer: the author of the last portfolio update. Note rotation already exists (below) |
| 1 and 10 Outbound text sent by the operator's hand | External items depend on the operator by construction | Already neutralised by change 3 ("never the only next action"). Add one rule: an external item carries a date and a `resume_when` that can expire; an expired item leaves the active list without anyone's action |
| 2 New TSV | A new standing component (see section 3) | Drop |
| Successors | "Impossible successor = explicit block" is already a state in `mandate_continuity.py` (blocked steps with an unblock condition, verdict ALL_BLOCKED) | Reuse it; do not add a procedure. Every "ADV decides" line should name its fallback (next listed actor, or the stated default) |

No change increases dependence on an external resource, provided change 3 is kept as written.

## 2. Simpler or better alternatives

* **The minimal version** is writing, not building: one paragraph in the roadmap standing method (external contribution intake: copy outside git with sha256, the five labels, predictions fixed first, operator sends outbound text), the `via` rule, the TIG checklist, the reopening rule as in section 1, and the discrimination rule below. Everything else waits for evidence that its absence cost something.
* **Better place for change 1.** `framework/scripts/README.md` section 13 is "Habits that cost a session (shared copy of local lessons)", not a method home. The roadmap "Standing method" already holds the existing external-report procedure (`openscientist_retest_20261108`); extend that.
* **Change 5, scientifically the most valuable idea:** a measure that is "merely investigated in the same preparation" versus one that discriminates (the sterol panel does not test CNTN1 or NMDAR causality). Put it where the practice already lives: the prediction matrix of `hypothesis_packages.tsv` packages. A matrix cannot sit in a portfolio TSV cell. Note: in my checkout RP-054 is the OPC-maturation / GSK-3 block question (ADV-349 to 354), not the sterol panel, so the example needs its own row or an updated row.

## 3. Changes unnecessary or already covered

| # | Judgement | Reason |
|---|---|---|
| 2 provenance register | **unnecessary** | The four outcome fields are already in each result file (checked, confirmed, changed, with the model census for cost): ADV-346, 347, 349 to 352. The proposal's own section 5 says no new database. If a count is wanted, `grep` the result headers |
| 4 external-question view | **covered** | `research_portfolio.tsv` has `priority`, `why_now`, `next_action`, `status`, `resume_when`. A hand filter is enough; a script would be a new tool |
| 8 rotation counter (70/20/10 replacement) | **covered** | Scientific rotation after three increments in a strand is permanent (cross_session_transport, section 12; `strategic_advisor.py rotation`). Duplicates it |
| 6 TIG ordinal checklist | **partly covered** | Roadmap "Scientific selection before laboratory work" already says choose by comparison, scores are replaceable aids. The (a) decision changed, (b) falsification value, (c) cost checklist is a good reword; put it in that paragraph |
| 9 disagreement taxonomy | **low value** | "Keep both readings" and "discriminating experiment" are existing practice. Four lines at most; do not make it a procedure |
| 10 experimental prioritisation | **mostly practice** | Roadmap already holds that missing clinical proof is no universal bar; RP-047 is a designed-not-run experiment. Keep one sentence: feasibility is declared UNCONFIRMED and never gates computation |
| 3 `via` | **keep** | The portfolio has no `via` column; adding one is a schema change, so first check whether free text in `next_action` suffices. A column needs the structured-data tests |
| 1, 7 (modified), 5 (discrimination) | **keep** | |

## 4. Pilot minimum and stop rules

* **Sound:** the prospective case carrying the weight; the retrospective replay declared contaminated (true: delegates inherit the memory index); a motivated falsification counts as success; no artificial work; the quota figure not guessed.
* **Weak: "success = one closed cycle with no human intervention".** In the history the operator intervened almost daily (the proposal says so), so the test can pass only by a case chosen to avoid the operator, which selects for easy questions. Make intervention a **recorded field with a reason**, not a failure: count interventions that changed a scientific decision versus those that were routing.
* **Weak: "stop if verification cost exceeds the value of the question"** has no measure. Use the ordinal TIG answer (a), (b), (c) and the model census cost, fixed before the case starts, with one stop line: the cost per verified correction, compared with ADV-346/347 (a pass of one or two delegates gave 3 of 5 and 4 of 33 corrections, none changing a step in the second).
* **Add the negative control:** a case where the loop should find nothing (as in the MDT test), otherwise "no discovery" cannot be told from "no capability".
* **Add a diagnosis rule** as in my MDT addendum: if the pilot finds nothing, say whether capability, case or real absence of opportunity.
* **Contamination:** the prospective case must be fixed and committed before any dossier is opened, by a documented rule (as in the MDT fifth-case draw), not by ADV or SCI choice.

## What I did not do

No implementation, no tool, no registry, no outside contact. I did not test the proposal's claims about ADV-341 to 355 beyond reading the result files I had already read; I did not check that the example sterol-panel hypotheses exist in a portfolio row (only that RP-054 is another question).
