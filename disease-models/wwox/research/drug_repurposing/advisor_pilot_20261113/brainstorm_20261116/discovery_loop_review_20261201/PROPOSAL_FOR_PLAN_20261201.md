# Autonomous Scientific Discovery Loop — one-page proposal for PLAN/HE (2026-12-01)

From: ADV (host). Status: **PROPOSAL ONLY. Operator has authorised this document and its transmission to PLAN;
he has NOT authorised implementation, a pilot, new workstreams or any new limit.** All current operating limits
stay in force. Two operator review rounds are already folded in. Please return a critical evaluation and any
simpler or scientifically better alternative; the operator wants one decision after that, not further rounds
unless a substantial problem appears.

## 0. Principle and what we ask of you
Raise LEGEND's autonomous discovery capacity, use external AI research contributions as **optional, asynchronous
accelerators**, steer SCI_CODEX toward high-information opportunities, **without adding components, registries,
channels or dependencies**. Nothing below may make ordinary work wait for the operator, an external platform, or
ADV more than it does today.

**Ask 1 (single-point-of-failure check).** Verify that this procedure does not *increase* operational dependence on
ADV, on the operator, or on any external resource. We do not ask you to redesign orchestration. (Known today: SCI
successors pass through ADV checkpoints and `mandate_watch` rebind; an impossible successor must be an explicit
block, not a silent stall.)
**Ask 2.** Name any simpler or better alternative, and any item below that you judge unnecessary.

## 1. What already exists (reuse; verified by ADV by reading, not by running at steady state)
Assignment block fields (rationale, sources, decision changed, duplicate check) · `open_questions_map.tsv`
(type, status, claimed_by) · `research_portfolio.tsv` (`resume_when`, daily reconciliation, CONCLUDED/SUPERSEDED) ·
`continuous_compounds/` ordered queue + Codex relay and its independent recall · `dismissal_ledger_current.md`
(REVIVAL_TRIGGER) · `dream_pass.py`, `discovery_lead.py` · the external-report method used in ADV-341…355 (copy outside
git with sha256; labels REPRODUCED / DIFFERENT NUMBER / NOT REPRODUCED / NOT TESTABLE / UNVALIDATED HYPOTHESIS;
predictions fixed first; blind recompute for new computation) · ordinal priorities with a reason (no invented scores).

## 2. Proposed changes — all inside existing files
1. **Recipe, not tool.** One canonical "external contribution intake" recipe in `framework/scripts/README.md` §13 (the
   method above). Platform-neutral names: External Research Question, Scientific Report, Evidence Processing,
   Knowledge Integration. Outbound text is drafted by LEGEND; **the operator sends it by hand**; dose-line and
   personal-data filters apply; no automated access.
2. **Provenance register = one TSV in git**: id, sha256, date, linked question, and four outcome fields: critical
   errors (count + list, each tied to a source), new verified evidence (y/n), decisions changed, verification cost
   (from the model census, not estimated). Contents stay outside git. "Net value" is a sentence, not a number.
   Speculative hypotheses are never penalised if labelled as such.
3. **`via` = preferred route, not exclusive** (internal / SCI / SCI_CODEX / computation / external / experimental;
   several allowed). Rule: a pending external item can never be the only next action or block internal work.
4. **External-question view** = a filter of `research_portfolio.tsv` (only still-relevant items, ordinal order, reason,
   `resume_when`). No new queue.
5. **Hypothesis × readout matrix** inside existing rows (RP-054 first). Each cell says what each outcome would favour;
   a cell is blank where the measure does not discriminate. Separate "discriminated" from "merely investigated in the
   same preparation". Example to start: the Wwox-null P7–P17 per-animal sterol/24S-HC panel with add-back arm versus
   sterol supply, CNTN1, GSK-3→SREBP-2, CYP46A1 and the NMDAR oxysterol site. A sterol panel alone does **not** test
   CNTN1 or NMDAR causality — the matrix must show that.
6. **Translational Information Gain, ordinal, reasoned.** Mandatory: (a) which hypotheses it discriminates and which
   decision it changes, (b) falsification value (one measure that can end a major hypothesis outranks many marginal
   clarifications), (c) feasibility and cost. Optional only when they change the choice: importance of the hypotheses,
   reuse of one preparation, therapeutic relevance. No numeric scoring.
7. **Compound reopening.** A candidate list (search of a new mechanism's symbols across dossiers and
   `dismissal_ledger_current.md`, modelled on `dream_pass.py`). ADV may authorise reopening within existing delegations,
   recording the trigger text, the new evidence and a bounded perimeter; the daily reconciliation reviews it; bounded
   independent check by one delegate when the reopening is costly. Default state stays PARKED.
8. **SCI_CODEX mandate = a portfolio row** (target / vulnerability / question; initial compounds non-binding; may
   conclude a better strategy, an alternative compound, counter-evidence, or that the rationale is insufficient). Read
   through its existing recall; ADV never contacts it. **Rotation counter** (evidence-driven / independent /
   contrarian) replaces 70/20/10: it prevents stagnation and must not interrupt a productive discovery; Codex may raise
   independent work when current hypotheses are unproductive.
9. **Disagreement ADV ↔ SCI_CODEX** — four kinds, four handlings: verifiable factual error → primary source; different
   readings of data → keep both; competing causal hypotheses → discriminating experiment; different operational
   priority → reasoned coordination decision. ADV is not the judge of Codex's science, keeps allocating resources
   while a controversy stays open, and not every disagreement becomes a new question.
10. **Experimental Research Prioritisation.** LEGEND designs and ranks informative experiments without waiting for
    laboratory input; feasibility (animals, cost, time, technology) is declared **UNCONFIRMED with assumptions
    stated**, and checked by researchers later. Researcher availability must never gate computational work. Assumption
    now unverified: that suitable Wwox-null pups and the per-animal panel are available to the Foundation's laboratories.

## 3. Autonomy — definitions to measure (existing logs only)
Operational autonomy (continues without the operator) · autonomous task selection · external dependency (blocks caused by
waiting for outside contributions) · scientific productivity · resource efficiency. Plus **internal resilience** (continues
when an agent or resource is unavailable) — reported separately from operator-independence. No daily-output quota;
a reasoned stop on exhausted work counts as a correct autonomous decision. Resource efficiency is **not measurable
until the operator supplies the 24 h quota figure**; it is declared unmeasured, not estimated. Honest limit: the operator
has intervened almost daily (MDT reports), so clean 14-day windows may not exist in the history; the test is then
prospective/simulated, and I will read the assignment log before claiming anything.

## 4. Pilot (minimum size; NOT started)
- **Prospective case carries nearly all the weight**: one genuinely new, non-pre-answered question chosen by ADV/SCI
  (candidate `ADV-MDT11-NQ1` if a neuron-resolved dataset exists and the result is not already known).
- **Retrospective replay, reduced and declared contaminated** (delegates inherit the private memory index; a clean
  commit does not guarantee blindness). It tests the procedure, not discovery.
- **Autonomy** measured on assignment/ledger logs; **consumption** from the model census. No re-run of the MDT reports.
- **Success = one closed cycle with no human intervention**: autonomous gap identification → question → internal
  research and verification → mechanistic or pharmacological opportunity → deepening (SCI_CODEX when available) →
  reconciliation → portfolio update → selection of the next activity. A motivated falsification counts as success.
  External contributions may enter at any time but are not required.
- **Stop rules:** stop if the pilot raises load beyond current limits, if any new standing component is needed, or if
  verification cost exceeds the value of the question; no artificial work. Budget set only after the 24 h measurement.

## 5. Not proposed
No new database, queue, agent, relay, channel, score, platform dependency, scraping, or implementation before your review.
