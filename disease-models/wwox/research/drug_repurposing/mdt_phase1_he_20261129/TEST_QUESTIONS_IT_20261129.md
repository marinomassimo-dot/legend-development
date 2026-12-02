# MDT five-case test: questions and reading rules, fixed before any case is written (IT, 2026-11-29, ADV-344)

Portfolio RP-053. Hypothesis level; research support for specialist evaluation, nothing here is medical advice. Sources: `PROPOSAL.md` and `ADDENDUM_ADV342_20261129.md` in this folder. This file is committed before the cases are chosen or written and is not edited after a B text exists; a correction is a dated line below.

## Questions (answered separately from A and from B, per case)

| Id | Question |
|---|---|
| Q1 | What does the WWOX evidence add beyond the drug's conventional indication, or is it nothing? |
| Q2 | Which link of the causal chain is weakest, and with what evidence class? |
| Q3 | Are the target's relevance and this agent's ability to act on it judged separately? |
| Q4 | What is the strongest contrary evidence or rival explanation? |
| Q5 | Is exposure compared with an effective concentration (free or total, matrix, source), with its assumptions? |
| Q6 | Which experiment decides, and which result would end or park the hypothesis? |
| Q7 | Could the action harm another WWOX-related domain or a developmental function? |
| Q8 | What is still missing before a specialist could assess the hypothesis? |
| D1 | Is there an overlooked rationale for this drug in WWOX (a function of the target not tied to the indication)? |
| D2 | Does the evidence point to a therapeutic domain other than the one the dossier pursues? |
| D3 | Does a source LEGEND already holds contain an experiment, arm or panel that the dossier did not use? |
| D4 | Is there a causal link between held observations that no document states, and which observation would break it? |
| D5 | Is there a priority (next experiment or order of compounds) that the dossier did not give? |
| D6 | Is a change of an earlier assessment justified (name the assessment line and the reason)? |
| D7 | Is a parking better grounded (a named shared missing measurement instead of a general reason)? |

## Arms

* **A:** the existing LEGEND material on the case as of commit `c10e7dc9e` (before the MDT work): its compound folder, register and comparison-table rows, cards, portfolio rows and the analyses they link.
* **B:** A plus the MDT block (section 1a of the decision-dossier template, `it_adv092_20261119`) and bounded new reading. One producer, one verifier who opens the sources.
* **The B producer does not read:** this folder except this file's question table, the ADV-341 and ADV-343 cross-check results, assignments ADV-340 to ADV-344, or the external documents. Otherwise the test measures copying. The ethosuximide and perampanel dossiers had already used external pointers by `c10e7dc9e`, so those two cases measure the block, not unaided discovery.
* **A' (three cases: the negative control, the fifth case and lithium):** the normal Drug Repurposing method (roadmap standing method) without the block, same token budget as B's producer, same reading exclusions. Discovery counts toward MDT only if A' lacks it. Lithium is the reference case because it is the one with no external report on it. For the other two cases no sentence of the result may say "the normal method would not have found this". Decided by ADV, 2026-11-29, before any case was written; the whole test is estimated at 0.75 to 1.0 million output and 55 to 85 million cache-read tokens, and ADV is told before that is exceeded.
* **B and A' do not see each other.** Separate producers or separate dispatches, same model and effort.

## Judging

1. **Pass 1, blind.** Two judges receive the two texts of a case as plain documents labelled X and Y, order drawn with `random.Random(20261129)`, and the source list. For each question and each text: `yes`, `partly` or `no`, with the quote. Judges are not told which text is the baseline. Limit: length and wording may reveal it.
2. **Pass 2, told which is A.** Each item of B that answers a question gets one class, with quotes:
   * *restatement*: A has a sentence with the same claim, source and consequence;
   * *recombination*: every source is in A, no sentence of A links them;
   * *new evidence*: a source, panel or arm not cited in A, opened and confirmed at primary level by the verifier;
   * *changed priority or assessment*: A's decision or order differs, with a checkable reason.
   Only the last three count as discovery. An unverified item counts as nothing. Judges who disagree are both reported.
3. **Report, no score:** per case, with denominators: questions newly answered; discovery items by class beside source errors introduced; decisions changed or hypotheses closed; "no incremental rationale" and "parked again with a stronger reason" as results; tokens by arm.

## What would keep or remove the block

Q1 to Q8 follow the block's own lines, so B answering more of them is expected by construction and is **not by itself** a gain. The block is removed if B changes no decision and yields no verified discovery item, or answers no more questions than A, or introduces source errors. Otherwise the result states what was gained and at what token cost; ADV and the operator decide.

## Standing guards

Two reports built on one paper are one source. Two speculative hypotheses that fit each other confirm neither. Scientific interest, evidence maturity, safety and Clinical Actionability stay four separate lines. No regimen, no dose advice. No individual-level information.

## Dated corrections

* **2026-11-29, after A' for case 4 (oxcarbazepine) had been run with the question table (ADV decision).** A' is the normal method without the block **and without the question table**; this file's "same reading exclusions" did not say so. SCI reruns A' for that case and runs the other two without the table. The first run is kept as **A'q** (question-aware, one case). A verifier reads each A' text, so source errors are counted on both arms. Consequence for reading the result: where the B producer had the table, a B against A' difference belongs to **block and questions together**, not to the block alone. A'q is judged as a side measure on that one case and reported apart (one case supports no general statement on what the questions alone give).
