# ADV-520 predictions, written before any card sentence was extracted (2026-12-05)

Read first: the ADV-520 assignment, the "Proposed wording" and the count table of ADV-517_result.md, the A-1 line of
ADV-512_result.md, and `framework/scripts/repurposing_compound_analyses.py` (read only). No build and no grep of the
register done yet. Research use only; not medical advice. No dose or amount is involved in this task.

What the generator makes keyed on a sentence (read from the code, not yet tested):
- group is chosen on `label + " " + lead` (bold label plus the text up to the first link): `Active compound:` prefix,
  then `RETAINED_COMPARISON` (a clause that begins "Retain"/"Keep", or "retain as/for ... probe/comparator"), then
  `PARKED_OR_DEFERRED` (any word park/parked/parking/defer/deferred/deferring), then "highest priority"/"priority
  follow-up", then retained/prioritize/targeted comparison. Group "deferred" is shown under the tag "Follow-up deferred".
- so the phrase "Parked for ... trial priority" / "defer pediatric ... priority" is a keyed word for the group
  "deferred" whenever no Retain/Keep clause comes first. A replacement without a park/defer word can move a card.

Competing explanations for the three counts (58, 60, 42):
- E1: the counts differ by case and by text layer. 60 = case-insensitive "defer pediatric" on the register text; 42 =
  case-sensitive lowercase "defer pediatric" on the built page (cards that open with "Defer pediatric" excluded);
  58 = "WWOX trial priority" in any form, a different string again.
- E2: the counts differ by the surface they were made on: 42 counted on the rendered HTML where a card's result is split
  into rationale and next step (a Reopen sentence moves to another field) or the phrase is only in the collapsed details,
  while 58 and 60 were counted on the register source.
Predicted observable: E1 gives 42 for a case-sensitive lowercase count on the built page and 60 case-insensitive on the
same page; E2 gives equal case-insensitive counts on page and register source and a lower page count only for the detail
layer. Counterexample that would break E1: the case-insensitive page count is also near 42.
My lean: E1 (60%).

Numerical predictions:
- P1: the five forms (defer/deferred, Parked for, Park for, Park, Deferred for) ... "WWOX trial priority" matches 58 cards
  in the register source of the 242 cards, as ADV-517 counted; two more cards use another noun ("WWOX priority", "WWOX
  study priority") and need a hand check.
- P2: cards changed by a pure wording swap: about 50 to 56 of 242 (58 minus the cards that would move group, minus a few
  with extra content).
- P3: at least one card, probably 3 to 10, would move from "Follow-up deferred" to another group if the phrase is
  replaced by text with no park/defer word, because the phrase is the only keyed word in `label + lead`. Cards with a
  Retain clause (group comparison) do not move. If this holds, the candidate "No pediatric WWOX trial priority is
  assigned now." cannot be applied on those cards unchanged; the fallback is to leave them unchanged (assignment item 4)
  or to keep a "deferred" word in the new sentence. Whether a keyed word kept in the new sentence reads plain is judged below.
- P4: after the swap the tag and group of all 242 cards are identical (by construction on the cards changed; cards left
  unchanged carry the same text).
- P5: the sentence-level before/after comparison shows only the matched sentences changed; dose_scan 0 unreviewed.
- P6: no conflict at the rebase on landed main (the assignment says other windows edit cards).
