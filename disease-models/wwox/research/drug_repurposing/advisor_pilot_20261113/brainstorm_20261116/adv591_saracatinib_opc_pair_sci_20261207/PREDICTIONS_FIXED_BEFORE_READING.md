# ADV-591 predictions, fixed before any full text or XML of 43130847 or 41364203 was opened (SCI, 2026-12-07)

Hypothesis level. Knowledge before this file: the ADV-590 abstract summary of 43130847 and the ADV-350 abstract summary of 41364203 (both in the repository). Nothing else.

## Two explanations of "a Src-family inhibitor restores OPC maturation after seizures"

- **E-1 (direct OPC-intrinsic effect):** the compound acts on OPCs themselves (Src-family or another target in the lineage), releases a cell-cycle exit and differentiation block; the seizure model supplies the block, and the drug arm reverses it at animal level.
- **E-2 (secondary to seizure control):** the compound lowers seizure burden through neuronal or network targets; myelin and OPC-stage changes then follow from fewer seizures, so the OPC culture effect and the animal effect are two separate observations joined by a mechanism the animal arm does not test.

## Predicted observables (fixed now)

1. The papers will not measure Src or Fyn activity directly in OPCs (no phospho-Src-family readout): targets are predicted (SwissTargetPrediction, GSEA) as the 41364203 abstract says. Probability about 0.7.
2. The in vivo arm will have no seizure-independent (non-epileptic, drug-treated) control for myelin, so E-1 and E-2 are not separated in vivo. About 0.7.
3. Replicate unit in vivo will be the animal, n about 5 to 8 per group; in vitro the unit will be a culture well or an independent culture, n 3 to 6; the sex of animals will be missing or mixed. About 0.6.
4. The OPC "stage" change after seizures will be a lower fraction of mature (MBP-positive or CC1-positive) cells with progenitor-marker (PDGFRA or NG2) cells up or unchanged; timing is adult induction, drug started after or around induction. About 0.6.
5. The second paper reuses the same model class and the same drug; shared figures or panels between the two papers are possible (a check, not a prediction of fault).

## What would refute the Src-family link in either paper (fixed now)

- the transcriptome and the knockdown/overexpression chain (Cenpe) is shown without any Src-family readout and without a second, structurally different Src-family inhibitor or a Src/Fyn knockdown: then "Src-family" is a label from the compound name, not a tested mechanism;
- a drug-only (no seizure) control that matures OPCs equally: favours a drug effect independent of seizures;
- an in vivo arm whose myelin rescue is abolished by Cenpe overexpression only through a construct not targeted to OPCs: then OPC-intrinsic is not shown.

## Counterexample that would overturn my E-2 lean

A drug arm started after the seizure phase has ended (no further seizures) that still restores myelin: E-1 favoured. If the drug is given before or during induction, E-2 stays open.

## Comparator (defined before comparing)

Chosen from the held sources before reading: the seizure-model or Wwox-null OPC maturation datum held for RP-054 (located in the portfolio row sources), and the Src-family/Fyn literature held for RP-055 (`ack1_it11_p24_20261031/README.md`, ADV-350 Part 3). The comparison axis is: which stage readout, which unit, which species and age, which arm separates drug from seizure.
