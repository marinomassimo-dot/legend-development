# ADV-466 · predictions fixed before any card text was edited

Written 2026-12-04, after the content check (greps below) and after the base build, before the first edit. Research use only. Not medical advice. No dose, concentration or exposure figure is written in this folder.

## Two explanations for "the eight reviewed deltas are not on the founder page"

- **A. Integration gap.** The reviewed corrections exist only in private verification notes and in ADV-464's coverage table; no card-feeding file (`continuous_compounds/README.md` rows and checkpoint, the linked dossiers) carries them.
  - Predicted observable A1: a grep of the card-feeding files for each delta's marker string returns no hit for the delta itself (adjacent hits on other subjects are allowed and will be listed).
  - Predicted observable A2: a build of the tree as it is now reproduces the section hash recorded by ADV-464 (`1531c6e7…ba73`, 241 cards). After the edit the card count is 241 (a peficitinib arm line, not a new card, is the planned form) or 242 (if a card is chosen), and the changed ids are exactly the cards whose row or dossier link I edited.
- **B. Already integrated by another route** (for example the public ADV-396 addendum, or an earlier edit of the register rows).
  - Predicted observable B1: at least one marker string from a delta appears in a card-feeding file in the wording of the verification note. Then that delta is stopped and listed as already integrated.
  - Predicted observable B2: the base build differs from `1531c6e7…`, which would mean another window changed card text since ADV-464.

## Counterexamples named in advance

- If any marker is found inside a row or a linked dossier, A is wrong for that delta and the delta is not re-written.
- If the base hash differs from `1531c6e7…`, the "changed cards" statement is made against the new base, not against ADV-464's number.
- If the publication gate refuses a file, it is recorded and the rest is landed; it is not reworded to pass.

## Per-delta predictions (what would show the delta is NOT yet in the card)

| Delta | Marker the card should lack | Marker present would mean |
|---|---|---|
| MDT_31 perampanel vs radiprodil | the Bretón Fig. 3 / S3 voltage-clamp intercepts read as estimated reversal of the clamped signal, not membrane potential or inhibitory preservation | integrated |
| MDT_26 kainate subunits | mRNA, protein, assembly and function kept apart; primary kainate paper's subunit-dependent action | integrated |
| MDT_32 ganaxolone | 140 mM chloride recording solution; resting potential versus model leak reversal | integrated |
| MDT_28 GSK-3 / tideglusib | Fig. 7c ratios; "wild-type arm absent" correction; NatA as alternative target | integrated |
| MDT_34 lithium | pSer396 overlap in two experiments; Thr231 not a universal negative control | integrated |
| MDT_29 peficitinib | the comparison arm in the source and its limit | integrated |
| MDT_30 energy | WWOX ATP/PCr time series recorded as a missing measurement, not a negative | integrated |

## Result of the content check (before the edit)

Filled in `RESULT_ADV466.md` (section "Check by content"). Grep corpus: `disease-models/` and `framework/` as tracked in this worktree at the merged tip (e45f01eb4), excluding the assignment and ADV-464 files themselves; card-feeding files searched separately.
