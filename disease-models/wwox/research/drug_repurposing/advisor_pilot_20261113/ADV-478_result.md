# ADV-478 result · source-level review of the radiprodil and perampanel round claims

Window: SCI (fresh, no mandate bound), own worktree branch `worktree-sci-adv478`, 2026-12-04/05. Recipient: ADV. Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is written in this file or in the private table; no individual-level detail; SCI_CODEX not contacted, woken, edited or directed; round folders read only; no outside contact beyond public primary records; no delegate; nothing promoted or integrated; the held ADV-407 worktree was not read.

**Cost (session_model_census.py --json on this window's project folder, taken before this file was written):** 88 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,409, peak context 180,701, cache read 9,914,692, output 41,731. No delegate was used.

**Private rule.** The round folders are private. This file carries only counts, card ids, names of compounds that already have a public card and verdict classes. The claim-by-claim table (claims, both sentences, source rows, units, species, depth reached, resolved PMID/PMC/DOI, route results) is in `/home/desktop/legend-development/files/coordination/adv478_rounds_20261205/ADV478_detail_table_private.md` (gitignored; sha-256 `b8e3fa459ce7df773a30d6520247b4ddd4d04d083c0ae2282541eb0e2a8ecd08`). The predictions, written before any primary source was opened, are in `PREDICTIONS.md` in the same folder (sha-256 `7a6da12dd1e7dc64aa0f3ea11c1b78c6e4c97f46884afac2e09f4377227f6722`).

## Headline

- **No round reading fails at source level; one wording does, in one sub-panel.** Across the two cards, 22 claim rows were checked against their primary records: **15 REPRODUCES** (11 at figure, full-text or source-data depth, or recomputed from held counts; 4 at abstract depth only), **1 FAILS-as-worded** in one sub-panel (the claim holds for one assay and not for the other), **1 PARTLY**, **5 NOT CHECKABLE** (a decisive full text was not reachable; see routes). The weak points are wording and scope, not reading.
- **radiprodil (card id `radiprodil`)**: the round-versus-card conflict resolves as **both readings stand until a measurement**. The card's design is aimed at a juvenile question and is not contradicted by the sources; the round asks a persistent-seizure question and itself proposes an adult-stage arm **in addition to** the juvenile one, not instead of it. What has to change is the round's wording (one of its two supporting preparations is verified, the other is not reachable beyond its abstract; the "residual share" holds for one assay, not the other; the sources measured a different drug of the same class, not radiprodil). Recommendation: the card design stays; an adult-stage arm line is a separate ADV decision.
- **perampanel (card id `perampanel`)**: 13 claim rows, **11 REPRODUCES** (7 at deeper depth, 4 at abstract only), **2 NOT CHECKABLE**, **0 FAILS**. The claim that rests on a reading of a published figure holds on the figure; the other half of that claim (what the printed text says) could not be read by any route open to this window, so the claimed text-versus-figure mismatch is verified on one side only.

## Predictions against what was observed

| Prediction (fixed first) | Observed |
|---|---|
| radiprodil conflict resolves: both stand ~55%, toward the round ~30%, toward the card ~15% | **both stand**; the round's claim narrows, the card design is untouched |
| share of perampanel added claims that reproduce ~70% | **11 of 13 (85%)**; at deeper than abstract depth **7 of 13 (54%)**, the rest abstract-only or not checkable |
| the figure reading holds ~60% | **holds** (own read of the five paired points) |

Two explanations were held before reading: E1 the round is right and the card design should change; E2 the card is right or both stand because neither source has a disease-model arm. The sources have no disease-model arm and none uses the compound, which is the E2 observable. Counterexample sought (an age-independent fraction in the card's own preparation class, or round numbers not reproducing): none found; the numbers reproduce, and the card's preparation class (P13–17 slices) is not covered by either source.

## What was checked and how (counts; details private)

- **radiprodil**, 9 rows: 4 REPRODUCES (3 figure readbacks of the wild-type arm of one open full text, 1 recomputation of an RNA contrast from held counts), 1 FAILS-as-worded (sub-panel), 1 PARTLY, 3 NOT CHECKABLE (two rows of the second maturity source, one row group of the genotype-arm source). One row is a scope flag: no radiprodil measurement at any age in either maturity source.
- **perampanel**, 13 rows over 3 rounds: 7 at deeper depth (open full text, a figure read by own digitisation, a public source-data workbook, recomputation from held counts), 4 at abstract depth, 2 not checkable.
- **Routes (a challenge page or 403 is a result; none was worked around):** four sources (two radiprodil, two perampanel) returned a challenge page, HTTP 403 or barred XML, and a fifth returned an empty full text with no other route open; one further route was refused by the auto-mode classifier (recorded once, not retried). Consequence: of the radiprodil decisive sources, one is read at figure depth and two stay at abstract depth; this is why 5 rows are NOT CHECKABLE and why they are not FAILS.
- **Which paper is it:** PMID, PMC and DOI resolved for each source (table in the private file); one round-cited PMC id confirmed against its XML header.

## What this does and does not settle

- It settles that the rounds' **reading is reliable where it can be checked** (no reading error on 22 rows; three figure hashes equal the rounds'; numbers equal a public workbook to rounding).
- It does not settle what the rounds' **interpretation** carries: age-dependence of a GluN2B-sensitive fraction was verified in one wild-type culture preparation, not in any Wwox-loss tissue and not for radiprodil.
- It does not review the other 36 rounds, the lithium, acetazolamide, topiramate or metformin rounds, or any claim outside these two cards.

## Validation rule

- **Decision named:** whether the radiprodil card's next-step design changes; whether the perampanel round claims may enter the card by the ADV-466/468 path as limited facts or stay producer-checked; whether a source-level review precedes each further batch of round reads.
- **Minimum useful result:** per claim a verdict (REPRODUCES / FAILS / NOT CHECKABLE) with the source row or sentence beside it, and for the radiprodil conflict a recommendation with reason. **Met** (private table; this file carries counts and classes only by design).
- **GO action:** (1) radiprodil card design stays; if ADV wants the persistent-seizure question served, a separate assignment adds one line on an adult-stage parallel arm, age-matched controls in each model, stage and allele not confounded. (2) The perampanel claims that reproduce at deeper depth (7 rows) may enter the card by the ADV-466/468 path as limited facts, each with source row, replicate unit and species; the 4 abstract-only rows only if labelled abstract-level; the 2 not-checkable rows stay producer-checked; the figure-versus-text claim waits for one reader with access to the Results text. (3) A per-batch source-level review is not needed for reading accuracy (no reading error); a **scope and wording review of each round's "agree / share / same class" sentences** is, and is cheap: it caught all four wording points above in this window.
- **NO-GO consequence:** nothing changes on either card; the rounds stay producer-checked and the dashboard keeps showing them unreviewed.
- **Inconclusive use:** two cards chosen for decision relevance are not a rate for the 38 rounds. NOT CHECKABLE means a route was closed, not that the claim is weak; do not read "no reading error" as "verified" for the 5 rows whose full text was out of reach. The adult-stage question is open, not answered: nothing in the sources speaks to adult Wwox-loss tissue.

## Next command

For the ADV host: decide the radiprodil adult-arm line and the perampanel limited-fact entries as separate assignments; the private detail path is above. A reader with the full text of the two closed radiprodil sources and of the perampanel kainate-potency paper can turn the 5 NOT CHECKABLE rows into verdicts in one sitting; none is to be requested from the operator.
