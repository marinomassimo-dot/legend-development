# 🛠️ Harness development principles — how LEGEND's machine is allowed to change

> **Superordinate design principle**, companion to
> [`gold_is_in_the_details.md`](gold_is_in_the_details.md) (*what you must read*) and
> [`designed_for_growth.md`](designed_for_growth.md) (*what you may build*). This one governs
> **how the harness evolves**. Dictated by the operator on 2026-09-29 (verbatim at the foot) and
> completed by Harness Engineering (`plan`) from principles already binding elsewhere in the
> repository. Where a principle already has a canonical home, this file **names it and does not
> restate it**; if the two ever disagree, the canonical home wins.

**The harness exists to make the science faster and bolder, not safer on paper.** Every principle
below is a consequence of that one sentence.

---

## A · Speed and shape of change

1. **Agility, T0.** A decided change is made now, in the same session, in hours. "Next session",
   "declared debt" and "carried forward" are not places to put an implementable change.
   → [`LEGEND_CORE.md` §21e](../instruction/LEGEND_CORE.md#21e-agile-operating-mode)
2. **No gates on the harness.** No approval queue, no review precondition and no classification
   ceremony stand between a harness change and `main`. Mirror reviews **after** the fact; a finding
   is a new task, never a hold. → §21e GATES
3. **A test is not a gate.** Automatic checks that run in seconds and report a regression are
   welcome; what is forbidden is anything that waits on a person, a round or a token of
   approval. A check earns its place only if it will still be informative at the thousandth
   batch. → [`designed_for_growth.md`](designed_for_growth.md)
   **3a. A check that examined nothing reports the same as one that examined everything.** Before
   you trust a check, or write one, ask two questions. **What population did it examine** (which
   files, rows, suites, labels, tests: a count you can read, not a name)? **Would it have printed the
   same thing if that population were empty?** A check that cannot answer the first is a report; a
   check whose answer to the second is "yes" is not a test. The mechanism is always the same: the
   examined set is computed somewhere the author does not look (a directory walk, a discovery step, a
   pairing, an optional comparand), so the check passes by default when the set shrinks or vanishes.
   The cure is one line, not a gate: print the denominator, and fail or say "nothing examined" when
   it is zero or when it is smaller than a number written down beforehand. Evidence, 2026-12-18:
   a suite with no `__main__` ran as a script, counted **zero tests** and read green while discovery
   passed (CI #4051; the release battery now classifies ZERO_TESTS); the section-reference suite
   walked the **disk**, not the tracked index, so an untracked file settled the verdict in one
   checkout only (ADV-641); a replay check printed `paired rows 0` twice for a library where
   nothing could be paired, which reads as clean (ADV-655, the Gene Compass 2.1 `check.py`); and
   `if expected and hashes[name] != expected` skipped the comparison silently when the expected
   value was empty (ADV-655, `light_check.py`). Three of the four are our own code. Companion
   rules already homed elsewhere: a suite that ran zero tests fails the battery
   ([`repurposing_adapter_convention.md`](../protocols/repurposing_adapter_convention.md)); a
   declaration is not an attestation ([`advisor_practice.md`](../../roles/advisor_practice.md), row 13).
4. **Answer a mistake with a habit or a tool, never with a new gate, authority, auditor, registry
   or workflow.** A primitive that becomes a gate has failed: a gate turns a thinking move into a
   compliance move, satisfied by the cheapest output that passes.
   → [`legend-discovery-method`](../../.claude/skills/legend-discovery-method/SKILL.md) (task directive §26)
5. **Simple to modify.** One canonical home per rule; everything else routes to it. A reader
   changes a rule in one place. → [`CLAUDE.md`](../../CLAUDE.md) (router), [`framework/scripts/README.md`](../scripts/README.md)
6. **Stop only when you must.** An actor stops only for an act reserved to the operator or a
   condition with no safe default; everything else takes the default and records it.
   → [`LEGEND_CORE.md` §21c](../instruction/LEGEND_CORE.md#21c-stop-policy)
7. **Decide, act, record.** Every non-reserved decision is taken by the actor and written under
   DECISIONS_TAKEN with how to revert it. A wrong decision is a finding and a revert, never a
   reason to have waited. → [`LEGEND_CORE.md` §21d](../instruction/LEGEND_CORE.md#21d-decision-authority)
8. **The only hard boundaries are the reserved ones:** publication to the public release
   repository, history rewrite, irreversible deletion of unique material, external spend above the
   default (zero), exposure of private or patient data, and changes to §21c–§21e. Everything else
   is harness, and harness is T0. → §21d RESERVED

## B · Where improvements come from

9. **Need-driven.** A harness change answers a concrete need observed in the work of the
   Scientists or of Harness Engineering (a failure, a slowdown, a missed lead), not an idea that
   merely sounds good. The session self-evaluation turns each weak answer into a proportional
   micro-upgrade. → [`legend-session-self-eval`](../../.claude/skills/legend-session-self-eval/SKILL.md)
10. **Continuous micro-upgrades, systematically.** Many small, reversible improvements beat a
    redesign. `CHANGE = NONE` is a valid outcome; a fix is opportunity-driven, never a quota.
    → [`legend-capability-scout`](../../.claude/skills/legend-capability-scout/SKILL.md)
11. **Correction is the product, and it is logged.** Every stop, default, decision and defect that
    taught something is written where the next actor will find it: STOP_LOG / DEFAULTS_TAKEN /
    DECISIONS_TAKEN (§21c–§21d), [`learned_gates_registry.md`](../eval/learned_gates_registry.md),
    the `DEFAULTS THAT BIT US` table in the dismissal ledger. A lesson that lives only in a
    transcript is lost.
12. **Continuous scouting and mining.** Tier-1 repositories and papers are mined every week for
    best practice and fed into a pipeline with a verdict (ADOPT / TRIAL / WATCH / REJECT) and a
    cost in hours. → [`legend-harness-scout`](../../.claude/skills/legend-harness-scout/SKILL.md),
    `governance/candidates/HARNESS-SCOUT-*.md`
13. **Importing a best practice is cheap by design.** Take the pattern, not the runtime: a rule,
    a field, a small script. Check the license before copying code; re-implement when there is
    none. A candidate that needs paid services is a pattern at most.
    → [`_external_repos/MANIFEST.md`](../../_external_repos/MANIFEST.md) inclusion contract
14. **Look before building: the pattern is probably already here.** The characteristic failure
    of a system that grows by accretion is uneven application, not ignorance.
    → [`designed_for_growth.md`](designed_for_growth.md) consequence 5
15. **Measure value, not compliance.** An upgrade is kept for what it changed (a prevented false
    novelty, a changed experiment, a new connection, a revived lead), never because it ran. What
    keeps producing no effect is simplified or dropped. Performance decisions rest on measured,
    back-to-back figures that name their command. → [`legend-research-loop`](../../.claude/skills/legend-research-loop/SKILL.md),
    [`harness_cost_20260928.md`](../../governance/design_records/harness_cost_20260928.md)

## C · Cost

16. **Reduce the cost and tokens of the registries.** Load only what a task needs: selective
    registry access, read by record, never grep the two large registries. A MINIMAL session was
    cut by 82 % this way; the next reductions come from separating current state from history.
    → [`registry_records.py`](../scripts/registry_records.py), [`framework/scripts/README.md`](../scripts/README.md)
17. **Capabilities before actors.** Statistics, parsing, citation resolution, ontology lookup and
    scheduling are software, not agents; models get the jobs that need scientific judgment.
    *(Design record, non-binding: [`sviluppo_lettori.md`](../../governance/design_records/sviluppo_lettori.md) § 129.)*
18. **Zero external spend by default.** Paid APIs, datasets and compute are reserved (§21d).

## D · The science the harness serves

19. **Data → inference → hypothesis → expansion → experiment.** Every output is typed `DATO`,
    `INFERENZA`, `IPOTESI` or `ESPANSIONE`, and a finding is worth what it moves: its lever, its
    next decisive experiment, what changes if it is true.
    → [`epistemic_discipline.md`](../instruction/epistemic_discipline.md), [`CAPABILITIES.md`](../../CAPABILITIES.md) (actionability contract)
20. **Stimulate research; look for gold, not for faults.** The goal is leads for therapies,
    experiments and biomarkers, not dismantling the literature. Speculation, analogy, weak
    connections and rival mechanisms are welcome, and uncertainty is a reason to write the
    hypothesis down, not to drop it.
21. **Boldness and rigor live in two different spaces, and that is what makes both possible.**
    In *discovery space* the rule is freedom; at the boundary of *canonical space* (the four
    current files, through `BATCH_COMMIT`) the rule is provenance. Rigor is not the enemy of
    boldness; it is the price only of what gets promoted. `HYPOTHESIS ≠ CLAIM`.
    → [`legend-discovery-method`](../../.claude/skills/legend-discovery-method/SKILL.md) § 0
22. **No conclusion is sealed.** Conclusions are weakened or strengthened as new studies are
    read; history informs, and a freeze over living state reports drift instead of asserting a
    violation. → [`designed_for_growth.md`](designed_for_growth.md) consequence 2
23. **Nothing dies in silence.** A rejection names its load-bearing premise and what evidence
    would reopen it; every new mechanistic datum re-scans the dismissals. A false negative is a
    compounding loss, a false positive only a cost.
    → [`epistemic_discipline.md`](../instruction/epistemic_discipline.md) § 2
24. **Read as many times as the question needs: read1, read2, read3…** A new question makes an
    already-read paper worth reopening. Each reading leaves its own receipt, so a re-read adds to
    the record instead of replacing it.
    → [`fulltext_read_receipt.md`](../protocols/fulltext_read_receipt.md), `recursive_reread` in discovery-method
25. **Parity of sources.** No tier, score or disease context authorizes *not* reading; the gold
    is in the details, and often in the oncology paper nobody filed as relevant.
    → [`gold_is_in_the_details.md`](gold_is_in_the_details.md)
26. **Accumulate, never lose.** Supersede instead of overwriting; better redundancy than deletion;
    what is not read today becomes explicit reading debt.
    → [`LEGEND_CORE.md` §22](../instruction/LEGEND_CORE.md#22-final-maxims)
27. **Privacy is the layering.** Generic engine, public disease model, and a private overlay that
    is never in this repository and never leaves its perimeter. No query to an external tool
    carries individual-level data. → [`CLAUDE.md`](../../CLAUDE.md) § 0
28. **Divergent thinking, to invite insight.** When one mechanism arrives quickly, write down its
    rivals: 3–7 mechanistically distinct explanations, each with the readout that separates it
    from its neighbours (`diverge_hypotheses`). Look for the answer in a neighbouring field that
    shares none of the vocabulary, and bring back both what transfers and what does not
    (`connect_domains`). Diverge before converging: a critic that prunes early kills the immature
    idea that would have become the good one. It is a habit, not a quota: a genuinely
    single-explanation case returns one and says so.
    → [`legend-discovery-method`](../../.claude/skills/legend-discovery-method/SKILL.md) §§ 2.2–2.3

## E · Autonomy

29. **Human-in-the-loop is the exception; the loop runs on its own.** The laboratory works for
    hours without the operator. The operator's absence is a condition with a safe default, never
    a reason to stop. While tasks remain and no reserved act blocks them, the turn does not end:
    claim the next task and continue. A question that has a default is answered by executing the
    default and reporting it. The operator reads DEFAULTS_TAKEN and DECISIONS_TAKEN when present,
    and a wrong default is corrected after the fact. The operator is needed only for the reserved
    acts of principle 8, and each such stop is stated in four lines so it costs the operator one
    paste. Target on an unattended run: no stop for lack of a default.
    → [`LEGEND_CORE.md` §21c](../instruction/LEGEND_CORE.md#21c-stop-policy) (SAFE_DEFAULTS), [`legend`](../../.claude/skills/legend/SKILL.md) autonomy contract

## F · Language

30. **Chat in the language of the question; files always in English.** Every actor, on every
    runtime, replies in the language the operator's message was written in, and uses it for the
    whole reply, reports built from English subagent output included. Every file, and every
    commit message, is written in English whatever the language of the dictation; a dictation is
    quoted verbatim at the foot of the file it produced. The rule is language-agnostic by design.

---

## Tensions, and how they are resolved

| Apparent conflict | Resolution |
|---|---|
| "Not too rigorous" (20) against receipts, LINT and `BATCH_COMMIT` | Principle 21: freedom in discovery space, provenance only at promotion. Receipts are method, not ceremony (§21e GATES). |
| "No gates" (2) against learned gates and regression suites | Principle 3: an automatic check that reports is a test; a gate is waiting on someone. |
| "Continuous upgrades" (10) against a harness that must stay simple (5) | Principles 14 and 15: look before building, and drop what shows no effect. A small toolkit that is used beats a large one that is complied with. |
| "The loop runs on its own" (29) against the old last line of `LEGEND_CORE.md` §22, *"Stay passive. Await input. Never self-authorize."* | **Resolved 2026-09-29.** The operator ordered that line replaced; §22 now ends "Stay active…", with an amendment callout. The narrower `URGENT_COMMIT` rule (§16: LEGEND proposes, only the operator authorizes) is a different rule and stands. The mandate-continuity core from the VPS recovery has since been ported (2026-09-30) without its own rewrite of that line, so the wording here stands. |
| "Diverge" (28) against a critic that ranks and prunes (forge's critique step) | Diverge first, prune after: divergence is a habit, and the critic does not see the set until it exists. |

---

## Operator's dictation, 2026-09-29 (English translation)

The original wording is preserved at Git commit `f6aff4413`.

> Work with agility and flexibility. Keep governance and the harness simple to change and avoid
> rigid processes and gates. Make it easy to adopt proven patterns from other tier 1 repositories.
> Reduce the cost and token use of the registries. Keep scientific conclusions open to revision as
> more studies are read. Those conclusions can gain or lose support. Scientists can reread studies
> as needed (read1, read2, read3 and onward). Move from data to inference, hypothesis, expansion and
> experiment. Spark further research and look for therapeutic ideas. Be rigorous enough to find
> the valuable details without dismantling the research in the process. Look for therapeutic and
> experimental ideas. Improve the harness and LEGEND continually with small, systematic changes and
> a correction log. Base improvements on what LEGEND, the Scientists and Harness Engineering need
> in practice. Continue scouting and mining for good practices to build the development pipeline.

Principles 1–2, 5, 9–13, 16, 19–22 and 24 come from this dictation. Principles 3–4, 6–8, 14–15,
17–18, 23 and 25–27 were added by Harness Engineering from the canonical homes named beside each.
The operator added principles 28 and 29 later the same day:

> Add divergent thinking to encourage insights. I don't remember what you called that pattern.
> Human involvement is an exception. The loop should keep running on its own for hours without
> the operator.

and principle 30:

> When I write to you in Italian in chat, always reply in Italian so we can avoid misunderstandings.
>
> […] This principle should scale globally. Reply in the language of the question. Always write
> files in English.
