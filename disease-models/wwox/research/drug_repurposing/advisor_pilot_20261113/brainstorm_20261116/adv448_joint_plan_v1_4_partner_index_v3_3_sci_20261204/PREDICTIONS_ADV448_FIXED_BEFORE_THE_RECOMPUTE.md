# Predictions fixed before the recompute (ADV-448, SCI, 2026-12-04)

Hypothesis level, research use only. Not medical advice. No dose, amount or exposure figure.

**What I had read when I wrote this (disclosure):** ADV-443 result, ADV-441 result, plan v1.3, index v3.2, Tables A, B, C of v1.3, pup brief Sections 3, 4, 7, 16, 19, slice brief Sections 12 and 13. So the three settled cells and their printed numbers were seen; what I had NOT read is any of the old scripts (ADV-441 recompute, ADV-443 reach, cross and Stage 1 scripts) or their output files. The recompute scripts are written from the briefs' rules before those scripts are opened.

## A. Recompute (own script, written before opening the old ones)
- P1 (cell 1, reach, nested): own Monte Carlo (blinded SD of the first 5 pairs inside the n per arm, two one-sided t tests at 0.05) gives 0.16 / 0.47 / 0.65 / 0.77 / 0.84 at 8 / 12 / 16 / 20 / 24 within 0.01 each. Two explanations for the gap to the 0.25 series at 8 per arm: E1 the pilot sits inside the final sample; E2 the margin uses the blinded SD instead of the within-genotype SD. Predicted observable: swapping to the within-genotype SD moves 8 per arm by +0.03 to +0.06 (to about 0.20) and leaves 16 and above within 0.01. Counterexample that would remove E2: no change at 8 per arm.
- P2 (per arm for 0.80, nested, margins 0.75 / 1.0 / 1.5 SD): 40 / 22 / 10, each within one unit.
- P3 (cell 2, litters): knockout share 1/4, 1/8, 3/16; litters for 8 knockouts 5 / 10 / 7 and for Stage 1's 40 knockouts 23 / 46 / 31. Two explanations for "no Cre-positive wild type in the cross of Section 3": E1 the floxed/floxed parent has no wild-type allele; E2 the brief's Section 15 control set is a different set from Section 4's. Counterexample: any Cre-positive wild-type class in the 16-gamete enumeration of the Section 3 cross would refute E1.
- P4 (cell 3, slice Stage 1, AMPAR definition): 11 + 11 + 35 = 57 slices and 33 animals at correlation 0.5; 11 + 11 + 24 = 46 and 27 at 0. Counterexample to "derived": a rounding rule that gives a different pair from the same inputs.
- P5 (new quantity: litters by size per arm and cross, pup Stage 1, only A1 and A2 scaled as D3 prices it; knockouts = 24 + 2n): at 22 per arm 39 / 78 / 52 litters (crosses X1 / X2 / X3); at 24 per arm 42 / 83 / 56; at 8 per arm 23 / 46 / 31.
- P6 (programme sums): the four slice columns do not move at 8 per arm (pup stays 76); at 22 per arm the pup Stage 1 is 76 + 4 x 14 = 132 animals and every column moves by exactly +56 counted-only and +56 scheduled; the cross choice moves litters, never animals.

## B. Sharing re-test (pup and slice rows)
- P7: of the candidates touching the pup or slice rows (SC1 to SC8b, SC11 to SC14, SC16 to SC19, SC25, about 20), at most 3 change text or numbers (SC5 numbers; SC2 loses one of its reasons because a cross with two wild-type-carrying parents makes Cre-negative wild-type pups; SC13 unchanged because Stage 2 uses another cross), no verdict flips, and no new saving of an animal appears. Counterexample sought: a verdict flip of SC2 or SC5 under X2 or X3.

## C. Index cut and one reader
- P8: the cut from 18.5 KB to 14 KB or less is reached by moving the Terms and the Sharing paragraphs into the sheet and trimming cells; every decision and question stays reachable by a pointer (checked by script on identifiers). Index v3.3 size 12.5 to 14.0 KB.
- P9: the reader (sonnet, medium) reports 1 to 3 BLOCKING items, at least one caused by the cut (a term or number now only in the sheet). I fix them; no second delegate (one allowed).
- P10: at least 6 places of v1.3 carry the old basis of the three cells (A.3 three bullets, Table A pup and slice rows, D4, D6, D8, D14, the index pup and slice rows and its sentence on a later reading still settling the basis).

## D. Decision predicted
v1.4 and v3.3 replace v1.3 and v3.2 as the draft for the operator, with the pup cross and the size per arm carried as choices with counted consequences.
