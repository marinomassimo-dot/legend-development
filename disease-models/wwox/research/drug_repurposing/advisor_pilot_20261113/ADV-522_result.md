# ADV-522 result · source-level independent review of the ADV-519 round claims: bexicaserin, soticlestat, carisbamate, felbamate

Window: SCI (fresh, no mandate bound), own worktree branch `worktree-sci-adv522`, 2026-12-05. Recipient: ADV. Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in this file or in the private table; no individual-level detail; SCI_CODEX not contacted, woken, edited or directed; round folders and the ADV-519 private table were read only; no delegate; nothing promoted or integrated; the held ADV-407 worktree was not read. Public pages were read with a generic client string and no personal data; nothing was sent to any service.

**Cost (`session_model_census.py --json --dir` on this window's project folder, taken before this file was written):** 69 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,595, peak context 200,033, cache read 8,090,331, output 51,470. No delegate.

**Private rule.** The detailed table (claim, source row or sentence beside it, label, routes tried) is `files/coordination/adv522_rounds_20261205/ADV522_detail_table_private.md` in this worktree, with the predictions fixed first in `PREDICTIONS_FIRST.md` (sha-256 `80b9e1638505f1c48d1b762cc34b3976515c29e511dd1d83820d1a0b8bbd9353`); both are ignored by version control. This file carries only counts, card ids, compound names that already have a public card, verdict classes and public-source facts. Copy the folder to the shared `files/coordination/` path before this worktree is removed.

**Safeguards and challenges (recorded, not retried, not worked around).** (1) The auto-mode classifier refused one request, a fetch of an image file of a published figure on the PMC site, with reason "Unauthorized Access"; it was not retried or reworded; the counts printed only inside that figure stay NOT CHECKABLE. (2) The publisher page of the Salamone paper returned HTTP 403 with a captcha; the PMC article page of one carisbamate source returned a browser-check page; both are results and those routes were closed. (3) The Europe PMC full-text route returned a server error for one source; the same PMC record was read through the NCBI PMC efetch instead (a different public route that returned a bodied text, not a workaround of a refusal).

## Headline

Nineteen round claims in four compounds were checked against their primary sources (bexicaserin 9, soticlestat 4, carisbamate 3, felbamate 3). **0 FAIL as a whole claim. 10 REPRODUCE in full. 7 REPRODUCE with a named part NOT CHECKABLE (the source is abstract-only or its numbers sit inside a figure). 1 REPRODUCES with one half that fails as phrased. 1 is a classification question (the second depletion magnitude), answered.**

Two things the earlier batch could not say:
1. **The programme-event date holds.** The sponsor's release carries the date 1 December 2026 in its page text and its structured date field; it concerns the broad-DEE phase 3 trial, not the Dravet trial; the registry snapshot of today still has no results for either trial, so the card's sentence about absent registry outcomes is still literally true and needs a dated addendum, not a correction. The time-bound baseline poster named in the round is real and dated 7 December; the sponsor announced it on 24 November, three days before the card, so the card could already have named it.
2. **The one correction is in the ADV-519 paraphrase, not in the round.** The restored-receptor group's mortality in the mouse genetics source was higher than the global null's, not "essentially as" it; the spike-wave half and the conclusion "not sufficient" hold; the round's own text states the counts correctly.

Reachability correction: ADV-519 listed several added sources as open full text at PMC; **three of them (two carisbamate sources and one felbamate source) are in PMC but abstract-only by every open route tried** (NCBI efetch without a body element; PMC page behind a browser check), and the soticlestat acquired-epilepsy source is abstract-only too (publisher 403, no PMC). A felbamate in vivo source is abstract-only as ADV-519 said. Where a claim rests on those, the label says NOT CHECKABLE for the parts a body would settle.

## Per compound (card ids; the private table holds the rows)

| Card id | Rows | Reproduce in full | Reproduce, part not checkable | Fail | May enter the card as limited facts (ADV-466/468/482/495) | Would change verdict, comparison or next step if they stand |
|---|---|---|---|---|---|---|
| `bexicaserin` | 9 | 7 | 1 (figure counts inside one source) | 0 whole; 1 half (the mortality half of the mouse-genetics claim) | yes: dated addendum for the release and poster; the cell-class restoration result with the corrected mortality statement; the healthy-adult biomarker decoupling; the circuit-dependent sign; the nuclei assignment as a one-pool lead with its classifier caveat | none changes the verdict; the cell-class restoration result and the nuclei assignment sharpen the comparison design; the dated release changes a card sentence from "absent" to a dated fact without a genotype estimate |
| `soticlestat` | 4 | 2 | 1 (acquired-epilepsy source: all numbers; its qualitative claims hold at abstract) + the round's own depletion value | 0 | yes: the Dravet-model spontaneous-seizure source (with its internal inconsistency flagged and the diary denominator as the better-supported one); the mature-dentate sterol-addition source as sterol addition, not depletion; the acquired-epilepsy source at abstract level only | none changes the verdict; the sterol-addition source adds a tonic-current readout and a blocker arm; the second depletion magnitude sits beside the card's with its model |
| `carisbamate` | 3 | 1 | 2 (abstract-only pair of adult rat sources) | 0 | yes: the adult WWOX-mutant spontaneous-seizure source; the rat pair only as "opposite outcomes in two adult rat models, abstract depth" without the plasma-matching sentence | none changes the park verdict; the rat pair would matter only if the plasma-matched reading is confirmed from a bodied text |
| `felbamate` | 3 | 0 | 3 (all three limited by abstract-only sources or by inputs from one) | 0 | the resting-potential inputs as a stated confound labelled sensitivity arithmetic; the two in vivo and striatal sources at abstract level | none changes the verdict; the resting-potential confound sharpens the next step |

**Second depletion magnitude (soticlestat), the question put in the assignment.** Same quantity (brain 24S-HC, treated versus vehicle); **not the same unit** (the round's is mass per tissue weight, the card's is percent of a control peak area; convertible as a ratio); **not the same model class** (injured post-status-epilepticus hippocampus versus uninjured adult brain homogenate). The round's own value could not be verified (no bodied text of its source). A verified second magnitude exists at open depth in a juvenile Dravet-model source, labelled with its model, and is offered for the card beside the first.

**Bexicaserin ranking-direction sentence.** It is a ranking statement of the round, not a checkable fact; it is not integrated by this review and stays a reviewer note for ADV.

## Predictions against what was observed

| Prediction (fixed first) | Observed |
|---|---|
| About 11 of 14 claims reproduce (range 9-13) for the first three compounds | 10 of 16 rows in full, 1 with a failing half, 5 limited by depth: inside the range on the rows with a reachable body |
| The programme-event date holds (about 80%) | holds; the poster item is real and was announced before the card |
| Second depletion magnitude is not the same model class | observed as predicted; the unit also differs |
| A counterexample may sit at the circuit-sign, the rat pair or the sterol-addition claim | none reversed direction; the one correction (mortality half) was not on my list |

Two explanations held before reading: A, the round claims are faithful extractions (holds for 17 of 19 rows); B, the producer tilted a source (holds in part for one row: the mortality half, and in the way the rat pair is framed as plasma-matched, which no reachable text confirms).

## What this window did not do (stated plainly)

- No claim whose source is abstract-only was checked beyond the abstract; those rows say so.
- The counts printed inside one published figure were not read (classifier refusal, see above).
- The acquired-epilepsy source's numbers and the round's own depletion value were not reached.
- The nuclei claim was recomputed from the public matrices with my own simpler classification rule plus the round's printed table (input fingerprints match); I did not re-run the round's classifier code.
- No retraction check beyond identifier resolution; no card, receipt, registry or ledger was edited; nothing integrated (promotion is a separate ADV decision).

## Validation rule

- **Decision named:** whether the reviewed claims of these four compounds are integrated into their cards before the next deploy, and whether the programme-event sentence and the second depletion magnitude change a verdict, comparison or next step.
- **Minimum useful result:** per claim REPRODUCES / FAILS / NOT CHECKABLE with the source row or sentence beside it; per compound the entry path and the items that would change the card. **Met** in the private table for four compounds.
- **GO action:** (1) a separate integration assignment for `bexicaserin` first (dated addendum, the corrected cell-class restoration statement, the nuclei lead with its caveat), then `soticlestat` (the two reachable sources and the second magnitude, labelled by model), then `carisbamate` (the WWOX adult source only, the rat pair held until a bodied text is read) and `felbamate` (the confound only); (2) if the operator wishes the abstract-only parts settled, the cheapest step is a bodied-text route for the three PMC-listed abstract-only sources, not a request for PDFs (closed full texts are not requested from the operator).
- **NO-GO consequence:** none of the four cards changes; the claims stay round-level; the dashboard keeps showing these rounds as producer-checked only for the abstract-limited parts.
- **Inconclusive use:** "0 of 19 fail" is not "all claims are safe": 7 rows carry parts no reachable text could test, and the correction found sat in a paraphrase one step removed from the source.

## Next command

For the ADV host: decide the integration assignment order above; copy `files/coordination/adv522_rounds_20261205/` from `/home/desktop/legend-development/.claude/worktrees/sci-adv522/` to the shared `files/coordination/` path before the worktree is cleaned.
