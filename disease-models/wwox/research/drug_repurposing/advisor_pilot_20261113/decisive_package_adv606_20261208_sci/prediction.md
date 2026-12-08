# ADV-606 prediction (fixed 2026-12-08, before any new number was computed)

Research use only. Not medical advice. No dose, titre, concentration or regimen anywhere in this folder.

Question: one decisive-experiment package (gene addition + ethosuximide) for a laboratory with a Wwox-null colony.

## Two explanations of what the package will find

E1 (null pups are the scarce item). The binding constraint is not the arm size but the genotype yield: a het-by-het cross gives one pup in four null, so the null count of each arm multiplies by about four in pups born and by about 4 divided by litter size in litters. Prediction: the ADV-605 arm ("75 pups from at least 12 litters") needs far more than 12 litters to *obtain* its 55 null pups; the genotype-by-drug ethosuximide design of ADV-603 (about 100 to 320 per cell, 4 cells) needs hundreds of litters and is unrealistic for one laboratory.

E2 (the two arms cannot share the scarce item). A null pup used for one arm cannot be used for the other; sharing a cohort saves only wild-type littermates and colony overhead, not null pups. Prediction: the combined package is the sum of the two null counts, and one arm has to go first.

## Predicted observables

- O1: litters needed for the gene-addition arm: at least twice 12 at 6 to 8 pups per litter (assumption, unsourced for this strain).
- O2: ethosuximide genotype-by-drug: more than 700 pups born even at the low end of the bracket.
- O3: a spontaneous-endpoint ethosuximide arm (spike-wave per pup, Obeid 2026 Fig 7E) fits in tens of null pups, but cannot test genotype specificity (wild type near zero).
- O4: the smaller package that still decides one candidate is gene addition without the low-level arm.

## Counterexample that would overturn E1/E2

A held source stating litter size and null yield for this colony that gives more than one null per litter on average, or a second independent laboratory's gene-addition result (which would make the replication arm unnecessary).

## Two checks fixed in advance

- ADV-601 closure says PMID 42422765 "is not a paper that reports spike-wave discharges". I expect that to be wrong, because the SCI note of 2026-11-20 measured panel 7E of that paper. Test: grep the held PMC XML for the strings spike-wave and SWD.
- The ADV-603 bracket "per cell" means per cell of a 2 genotype x 2 treatment design (variance_sensitivity.py header); the null count is therefore two cells, not four.
