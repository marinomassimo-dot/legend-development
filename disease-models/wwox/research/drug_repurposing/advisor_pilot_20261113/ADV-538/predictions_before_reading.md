# ADV-538 predictions, fixed before the text of three of the four cards was read

Date 2026-12-05. What I had seen when these were written: the 242 rendered cards' tag, word counts, number of numeric tokens and number of PMIDs
(`LOG_rank_pool.txt`); the ADV-536 result (its two generator-level causes); and, by accident while looking at the card structure, the **complete
first block and detail block of the magnesium chloride card** (so the Mg prediction is weaker than the others). I had not opened any card text for
levacetylleucine, levetiracetam or palmitoylethanolamide, any dossier, register cell, delta or ADV-5xx result other than ADV-536.

## Selection (rule applied)

1. Exclusion (a): slug or displayed title found in any ADV-4xx/ADV-5xx result file or folder (`LOG_exclusion_scan.txt`; ADV-536's own lists of its pool are ignored,
   ADV-520/ADV-486 census files are tier B and also excluded). 40 cards appear nowhere (pool A, which is ADV-536's "44" minus the four it read).
2. Exclusion (b): the ten ADV-537 cards (six of them are in pool A: ascorbic_acid, oxcarbazepine, squalene, taurine, ifenprodil, nbqx). Exclusion (c): the four of ADV-536
   (already outside pool A). 34 cards remain.
3. Ranking: numeric claims in the "What the analysis found" paragraph and in the whole first block (digit tokens that are not part of an identifier, plus spelled
   number words; `rank_pool.py`). The measure also degenerates: the largest card has 3 numeric claims, 24 of the 34 have 0.
   Ranked order: magnesium_chloride 3, levacetylleucine 2, levetiracetam 2, then a three-way tie at 1 digit (palmitoylethanolamide, l_carnosine, potassium_bromide)
   broken by first-block length (69, 57, 53 words). **Selected: magnesium_chloride, levacetylleucine, levetiracetam, palmitoylethanolamide.**
   Runner-ups in order: l_carnosine, potassium_bromide, d_pantothenate, levocarnitine, myo_inositol, uridine_triacetate.
4. "Prefer a registered source row": all ten top-ranked candidates have a dossier folder and one register line in `continuous_compounds/README.md`
   (existence counted, content not read); none has a row in a `compound_view.tsv`. The preference does not discriminate.

## Predictions per card (what I expect to be wrong)

- **magnesium_chloride** (seen): P1 the "2.66 percentage points" is the output of a model of what a ventricular exposure would do, worded as if it were a measured loss;
  the unit (percentage points of a current fraction), the system (a simulated or in vitro NMDA current, which species) and "twelve fits" are not explained on the card. P2 "WWOX serum panels omit magnesium" is an absence
  claim whose source and scope (which panels, which cohort) a reader cannot find. P3 no PMID.
- **levacetylleucine**: P4 two numbers, probably a human-trial or a mouse-model figure borrowed from another disease (a lysosomal or ataxic disorder) and carried to WWOX
  without the species or the disease being named on the card; P5 the "could reopen" condition is stated as a result.
- **levetiracetam**: P6 the two number words are counts of cases or fits that carry no replicate unit; the SV2A mechanism is asserted as the reason without a WWOX datum;
  P7 an overstated "no effect" or "no signal" reading from a small number of patients or one model.
- **palmitoylethanolamide**: P8 one number is a model or reporter figure (a PPAR-alpha read-out or a plasma level) with no species; P9 a brain-exposure claim written without the compartment (plasma against brain).
- **All four**: P10 zero PMIDs on every card (as for 222 of 242); P11 no generator-level fault of ADV-536's two kinds on any of the four (none is in the fused-label list, none is a pending card);
  a possible new generator-level cause is the one to look for, probably in the card-to-dossier jump ("Full dossier" links but no finding on the face); P12 detail block of 10 to 15 words
  (links only) against the median of 262.5 words stated in the assignment, so the length question is about the first block, not the detail block.
