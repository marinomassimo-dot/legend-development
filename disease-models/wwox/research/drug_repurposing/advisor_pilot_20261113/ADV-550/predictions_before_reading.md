# ADV-550 predictions (fixed before any card, register or generator line was opened for this round)

Window: SCI, own worktree `sci-adv550`, main at b71a173f0. Written 2026-12-05.

Item A (metformin, free Neu5Ac, KIND A/KIND B text of ADV-548)
- P-A1: at least one of the four ADV-548 KIND A replacement sentences, re-checked against its source before use, needs a correction
  (a number, a unit, a species or a replicate unit), because ADV-545 found most repair faults were introduced by repairs. Counter-example that would refute: all four re-verify as printed.
- P-A2: at least two of the four KIND A replacements are LONGER than the sentence they replace, so the "must not lengthen the card" rule forces a KIND B or a trim for them.
  Two explanations if so: (1) a sentence that names subject, unit, species and identifier is longer than one that omits them; (2) the original omitted them to stay short. Observable: characters after > before.
- P-A3: the Neu5Ac plasma figure sits in a register field of the continuous_compounds register and in the dated note; removing it needs no generator change.

Item B (reopen splitter)
- P-B1: widening the lookahead to a sentence-initial "Reopen" (any following word) changes between 11 and 60 cards (ADV counted 11 in the findings box plus about 33 register sentences starting "Reopen with|on|at|the|after").
  Counter-example: the number is below 11 or above 60.
- P-B2: no card gains internal text and no card loses a sentence: the old code already prints the whole register paragraph in the collapsed detail block when a sentence is not in a visible box, so a moved sentence is shown in the forward block and, where the paragraph has other new text, in the detail paragraph, as for "Reopen for" today.
  Risk to test: a card whose register paragraph BEGINS with "Reopen ..." has no preceding sentence boundary and is unchanged.
- P-B3: the old generator fails the new regression test, the new passes, and the existing tests in test_repurposing_compound_analyses.py still pass.

Item C (42 figure cards)
- P-C1: at least 70 percent of the unit-bearing figures are class (2) in-vitro assay concentrations (patch-clamp or culture bath levels).
- P-C2: class (1) in-vivo exposure figures occupy at most 12 of the 42 cards; the known ones are the Neu5Ac plasma figure and celecoxib (ng/mL).
- P-C3: at least 3 figures cannot be classed from card and dossier and are left and listed.
- P-C4: removing a class (1) figure from a sentence leaves a sentence that no longer reads correctly in at least one case; that sentence is then reworded to the finding only (KIND B), never padded.

Rebuild
- P-R1: 242 cards after the changes; the section hash differs from 6c4065d1... only through the cards listed per item; tag/strand/role/title/Decision/link targets identical.
- P-R2: dose_scan --reviewed reports 0 unreviewed dosing hits.
