# Five improvements for the public comparison engine — ADV plan, 2026-12-18

**Status: a proposal, nothing changed.** The skill belongs to the Codex science seat, which is paused.
ADV wrote this in answer to a question the operator put to ADV directly, and delivered it to him in
chat; it is recorded here because an answer that lives only in a chat is an answer with no reader.
Public material only; no dose, regimen or concentration figure of any drug; nothing here is medical
advice; no individual-level datum.

**Provenance of each fact is marked.** ADV verified the repeat figures, the digest pinning and the
repository's own gaps directly; the licence flags and part of the candidate list come from the harness
seat's radar and were **not** verified by ADV. The harness seat's own rows on this subject remain held
pending the operator's routing decision, and nothing of that held text is reproduced here.

---

## The gaps this plan addresses

| # | Gap | How it is known |
|---|---|---|
| a | The engine ranks against **three marker programmes**, not a genome-wide disease signature | repository, ADV read |
| b | **No enrichment step** at all | repository, ADV read |
| c | **No network step** in the skill | repository, ADV read |
| d | **GRAS absent entirely**, and no ready expression dataset for it | harness radar |
| e | **Within-identifier sign irreproducibility: 170/362 (47.0 %) and 115/362 (31.8 %)** | **ADV verified in the result file** |
| f | Compound identity has a ladder (L0–L4) that is **not wired into any count** | ADV, from the 2026-12-18 identity answer |
| g | A marker gene of the inhibition query is **absent from the main perturbation library** | the checkpoint's own text |

## 1 · A replication gate **before** ranking — no new repository

The 47 % figure means a measured direction taken from one signature is right about as often as a coin
for one programme. **Build a per-perturbagen replicate-consistency table once and use it as a filter
with a printed denominator**, not as a caveat beside a score. **Acceptance test, fixed in advance:** if
the ranking is unchanged after filtering, the filter is free and buys trust; **if it changes, the
previous ranking was noise.** Lowest cost, highest leverage, and it is what makes the other four
interpretable.

## 2 · Whole-signature reversal as an independent **second method**

`TRACE` (2026) already computes reversal **and** network-propagated scores over the main library for
1,768 compounds with deposited data, which covers requirements 1 and 3 together; `TReD` and
`drugfindR` are alternates. Run it as a **comparator, not a replacement**, on the same public
signature, and report concordance. **Pre-register the agreement criterion — the rank correlation on
the intersection and the top-k overlap — before looking**, or the comparison cannot fail.

## 3 · The enrichment step that does not exist

Pathway and regulator activity over the changed genes with a null model, **and the count of genes
actually measured printed beside it** — an enrichment over an uncounted population is the same shape as
a check that examined nothing. Pure addition; does not touch the ranking. **The licence flag on the
regulator collection is read before the trial, not after.**

## 4 · Network judgement **with a degree-preserving null**

Proximity between a compound's targets and the disease module, with nulls that preserve degree — which
is what stops frequent hitters from winning on target count alone. **Falsifier: a compound whose
proximity is indistinguishable from its degree-matched null is not a lead, however good its reversal
score.** The licence discrepancy reported between preprint and package must be resolved first.

## 5 · GRAS as a **coverage table**, not a score

The first deliverable is not a ranking but **how many GRAS substances resolve to a measured
perturbagen at each identity level, with the unresolved classes named**. Only what resolves at the
higher levels is scoreable at all. A GRAS coverage figure without a printed identity level is a guess,
and the ladder already exists for exactly this.

## What ADV would **not** do

- **Released perturbation-prediction weights stay watch, not use.** They are most tempting exactly
  where coverage is worst — GRAS substances with no measured profile — and a predicted profile inside a
  reversal score makes the whole chain predicted, against the skill's own rule that prefers measured to
  inferred.
- **A causal-network tool whose recommended solver is commercial** is a spend, and therefore not ADV's
  decision.
- **No tool repairs an absent gene.** The inhibition route stays closed, or moves to a library that
  contains the marker. That is stated rather than worked around.

## Two constraints that remain the operator's

1. **Group means from a patient population and family controls remain a function of individual-level
   data.** The architecture that makes the decision cheap: **public method, private input, no
   crossing** — the whole chain above is built and falsified on public signatures.
2. **The skill is the paused seat's surface.** Nothing here is applied. ADV offered to write the
   pre-registrations for items 1 and 2, which are the half that decides whether the rest is worth
   anything; that offer waits for the operator's word and is not pre-empted.

---

## Precision added 2026-12-18T22:55Z, after the Orchestrator's reading of ADV-664

**Item 1 rests on the repeat test and on nothing else.** Its evidence is **170/362 = 47.0 % and
115/362 = 31.8 % sign disagreement between exact-repeat pairs** — same identifier, same context, dose,
time and programme — in the larger library.

**It does not rest, and must not be made to rest, on the level-5 redundancy figure.** `S3` is `S1` with
the declared composition-marker genes removed, a sensitivity variant of one query set; its 0.9992 says
that removal changes nothing, **not** that two of the engine's three programmes measure one thing. The
level-5 run never scored those three programmes, so **no redundancy figure for them exists**, and the
0.4658 variance share is a different instrument, library and unit from the repeat rate. Fusing the two
is what made ADV-664 ask for a verdict its sources could not give.
