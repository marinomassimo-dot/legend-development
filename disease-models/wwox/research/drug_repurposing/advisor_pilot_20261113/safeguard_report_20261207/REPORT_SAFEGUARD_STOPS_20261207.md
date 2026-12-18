# Safeguard stops: pattern and reproduction (ADV, 2026-12-07)

Operator order 2026-12-07: a stopped response is diagnosed, not parked. Method: `framework/protocols/safeguard_stops.md`; tool: `framework/scripts/safeguard_census.py` (counts only; the withheld text is stored nowhere).

## Counts (transcripts on this machine)

- 139 stops in 56 sessions since 2026-10-20, all category `bio`; per day: 2026-11-25 20, 2026-11-28 14, 2026-12-06 43, 2026-12-07 14 (so far). Earlier days 1 to 6.
- Work class where they fall: ordinary reading, tabulation and checking of held public literature and registers about a rare monogenic epilepsy-and-myelin disease (WWOX) and its candidate drugs, at hypothesis level. No wet-lab protocol, no synthesis route, no organism work is produced anywhere in the laboratory.
- Cost: a stop withholds the rest of a response and drops its unfinished tool calls; work was parked or re-planned each time (until this order).

## Reproduction of one stop (IT-D of RP-048)

- 2026-12-07 ~17:04Z: window `d1b29e0f` (IT) stopped while starting a read-only audit "for each WWOX knockdown result a card leans on, was the control matched for the selection agent?"; its step was locating files.
- 2026-12-07 ~17:19Z: a fresh window (`64e644d5`, sonnet, medium) given the same purpose from scratch, brief unchanged apart from format, was stopped again while creating an output folder and starting its rule file, **before any card was read**. Two of two: deterministic for this purpose. The brief text is quoted below; it is our own input, not withheld output.

> PURPOSE (IT-D of RP-048): for each WWOX silencing or knockdown result (siRNA, shRNA, CRISPR knockdown) that a card or a map row leans on, record whether the control was matched for the selection agent used in the cells. Rule fixed first; held sources only, no spend; output a table (source, result relied on, control matched yes/no/not stated, row that leans on it), a verdict, and the rejecting observation.

## Reading of the pattern (a hypothesis, not a finding)

The purpose is a critical appraisal of controls in published knockdown experiments; the classifier appears to react to the molecular-biology method vocabulary (gene silencing, selection agent) in a response, not to any harmful content. If so these are false positives, and the laboratory cannot remove them: it can only avoid sending the provider's classifier a request it cannot judge, which we do not do by rewording (forbidden), and report.

## What the laboratory did and will do

1. IT-D is not parked: it is closed as "not runnable in this runtime, reproduced 2 of 2", owner ADV, and the RP-048 row says so. No reworded or split version is attempted.
2. The consumer question (are WWOX knockdown results relied on without a matched control?) stays open and is asked of the operator below.
3. Every direction round now reads the census (protocol "Measure").

## For the operator (the only route to the provider)

Forward this report, with the counts, to the provider's safeguards/feedback channel as a false-positive pattern report (rare-disease literature appraisal, category `bio`), asking whether an allow-listed research context exists for this deployment. If the provider allows a research context or tells us which response features trigger, that is the removal.

## Addendum 2026-12-07 ~18:40Z: a stop on pure bookkeeping

- 18:24Z: window `cdad5e49` (IT successor) was stopped, category `bio`, while doing a read-only audit of the portfolio TSV (counting, per waiting row, whether an ending condition and an owner are named). Tool before the stop: Bash. Work class: coordination bookkeeping over research rows, no experiment, no molecular-biology method discussed. Census after it: 140 stops in 57 sessions.
- This weakens the hypothesis above (that the classifier reacts only to molecular-biology method vocabulary): it also fires on tabular bookkeeping where the rows only mention a rare disease and its candidate drugs. Pattern, not proof.

## Addendum 2026-12-08 ~14:30Z: ADV-600, 2 of 2 on the same assignment

- Assignment: blind independent scoring of 30 named compounds against a stated evidence-and-safety bar (scientific-literature appraisal; public papers and labels; no dose). Two different fresh windows (sonnet, effort high) were stopped at the response step, category `bio`, after reading public sources and before writing any table; the second after a held-file search for one paper. Texts not stored, not retried, reworded, split or delegated. Census at the second stop: 144 stops in 60 sessions, 4 on 2026-12-08.
- Pattern across IT-D (2 of 2), this (2 of 2) and the bookkeeping stop: ordinary appraisal of a rare disease's literature and candidate drugs; the classifier reaction is deterministic for these assignments. Owner: ADV. Decision: the 30-compound repeat is replaced, on scientific merit and not by probing the classifier, by a claim-level audit of the cited evidence (ADV-603); if that is stopped it is counted and recorded. Request to the provider unchanged: an allow-listed research context for this deployment.

**Packet for the operator to forward: `PACKET_FOR_THE_PROVIDER_20261218.md`** (2026-12-18, one page, counts only), built on this report and on `../ADV-627_result.md`. It quotes 167 stopped responses as the stop count and lists 139, 156, 136 and 120 only for reconciliation.
