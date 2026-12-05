# ADV-524 predictions (fixed before any edit to a card source)

Written 2026-12-05 by the SCI window (own worktree `sci-adv524`, base main b48866ede). Research use only; not medical advice. No dose, concentration or exposure figure is written here.

Order of work, stated honestly: ADV-518's REPAIR table and the assignment were read; the sources of R-A, R-B, R-D, R-F were opened (B_WW1_PPXY record, the Bretón held XML, the kainate README, the Repudi 2021 text) before this file was written, because the assignment says re-check first. What follows predicts the edit and the build, not those readings.

Two explanations for why a fourth round still finds items on a card repaired three times:
1. Each round adds new sentences and the new sentences carry new omissions (a limit left in the source README, a comparator left out): residual items are omitted-limit items (R-B, R-C, R-D).
2. The card is a one-cell register row plus one cycle row; every repair adds characters to a cell that the parser cannot split, so the readability item (R-H) is structural and will not be solved by wording.
Predicted observable: (1) each of R-B, R-C, R-D has its fix already stated by the source README or paper legend (no new source needed); (2) the uncertain block cannot get shorter than today's 4,774 characters unless a sentence moves out of the cell.
Counterexample that would break both: an ADV-518 fix that does not hold against its source (then the reader, not the card, was wrong).

Predictions:
- Items that re-check against their source with the fix as ADV-518 states it: 7 of 7 principal (R-A, R-B, R-C, R-D, R-E, R-G, R-H); R-G is the only one whose exact fix cannot be applied as written (the assignment keeps "Prioritize " as the first word; the generator keys on it: `repurposing_compound_analyses.py` `cycle_cards`, result.startswith("Prioritize ") sets the group).
- R-H: the register row is one table cell rendered as one `<dd>`; no paragraph split is possible. I move the Neto sentence (with its R-A fix) to the collapsed block (the cycle row feeds it) and keep a pointer; I expect the net length of the open block to stay within +/- 300 characters of 4,774 (not shorter), and say so.
- Optional: R-F and R-J are plain fixes and applied; R-I (link labels) touches links and the assignment forbids touching any link, so it stays reported, not applied.
- Build: 242 cards (main b48866ede already includes ADV-515, section 9b52191f...); only `perampanel` changes against a build of b48866ede; group (comparison) and tag unchanged; 0 unreviewed dosing hits; no number on the card changes.
- A conflict with ADV-520 (phrase edited page-wide) on the same register line: possible; I rebase before the final build and report it.
- Per-item final states: R-A, R-B, R-C, R-D, R-E, R-F, R-G, R-J settled; R-H partly (structure not changed, one block moved); R-I not applied (assignment limit).
