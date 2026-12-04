# ADV-455 predictions, fixed 2026-12-04 before opening A1, the delegate report, the author's script or any abstract

Written after reading only the assignment text (which states: 2 BLOCKING defects found and repaired; 16288044 out of
frame at 647 nt; HCT116 one exon 6-8 deleted allele). Not read yet: A1, ADDENDUM_AS_SENT, RESULT_ADV451, COLD_READ_REPORT,
arm_counts_adv451.py, its output, any abstract.

Duplicate check by content (done before predictions): grep of the repo for "addendum a1", ADV-451 and the PMIDs 18273838,
16288044, 11719429 outside the ADV-451 folder: no second read of A1. ADV-452 RESULT line 65 states A1 is not yet pointed
from brief v1.2. Date 2026-12-04, corpus: this worktree at merged main 96c20b999.

## Two explanations for "the repaired addendum was not re-read"
- H-clean: the repairs were local and closed their paths; a second read finds only REPAIR/WORDING items.
- H-residual: a repair to an exclusivity/exhaustiveness rule (X2) moves the gap rather than closing it; a combinatorial test
  of the stated conditions finds at least one condition combination mapped to zero or two outcomes.
Predicted observable that separates them: the brute-force enumeration of every combination of the stated conditions gives
exactly one outcome per combination (H-clean) or not (H-residual). Counterexample that would refute H-residual: a full
enumeration with 0 gaps and 0 overlaps.

## Predictions (each with the observable)
P1 Enumeration: I expect H-clean to fail narrowly: probability 0.35 that at least one gap or overlap remains in X0-X9.
P2 Arithmetic: the +48/+80, 138->186, 230->310, +12/+20, 81/135 recompute from the reference transcript lengths as
   stated; probability 0.6 that all reproduce exactly; at most ONE figure expected to differ or to lack its unit/species label.
P3 16-row smallest-k with the k grid including 7: I expect >=1 of 16 rows to change its smallest k when 7 is included in
   the grid vs a grid without 7 (probability 0.7), since the earlier brief's grid skipped k=7.
P4 16288044 (Wwox Delta5-8, 647 nt): 647 mod 3 = 2 -> out of frame, confirmed by arithmetic; the abstract will not itself
   print the reading frame, so the depth is arithmetic-from-printed-number, abstract depth only.
P5 HCT116: the 18273838 abstract will state the exon 6-8 deletion in a cell line and allele-specific expression; I expect
   the abstract to support "one allele" but NOT to say which transcript was measured (depth: abstract). 11719429 abstract:
   the localisation claim reads at abstract level only; I expect neither finding to change a sentence of A1 except
   possibly a depth qualifier.
P6 ADV-436 and ADV-449 D1-D5: A1 introduces no new GO path (probability 0.8); a contradiction, if any, is a wording one
   (A1 calling something "stable" or "inert" that ADV-436 reserves for V3a/V3b-measured states).
P7 Day-one reader: the receiving laboratory could not start without (a) a stated source of the deleted-exon constructs
   (sequence/plasmid) and (b) a stated read-out window for "stable"; I expect at least one such information gap.
P8 Defect count: 0 BLOCKING left (probability 0.7), 2-6 REPAIR, 3-8 WORDING.
