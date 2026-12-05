# ADV-532 predictions (written 2026-12-05, before any card text, ADV-529/531 result, delta note or register cell was opened)

What I had seen: the ADV-532 assignment, the standing-method bullets, the card generator's code (`repurposing_compound_analyses.py`, structure only), the file listing of rendered cards (word counts only: lacosamide 349, rufinamide 298, tiagabine 336). The cards are rendered by the generator's own `render_card` from the committed registers at merged main b74a60f96 (238 cards in this call; the build counts 242 because it adds named-in-investigation stubs).

Two explanations for "the cards grew and may still carry errors": (E1) the repair fixed the items the first readers named but the added words introduced fresh numbers or comparators that no reader has yet checked; (E2) the repair fixed the numbers but kept the structure that caused them (one dense paragraph, limits after claims), so remaining faults are wording and referent faults, not number faults.

Predicted observables and counterexamples:
1. At least one card still has a sentence whose number is true in the source but whose unit, species or comparator is missing or wrong (E1). Counterexample: every number carries unit, species and comparator and re-opens to the same figure.
2. Roughly 1 to 3 residual items per card; at least one "not in source / no referent" (a pronoun or a term never introduced). Counterexample: zero items on a card.
3. Abstract-only reading is the usual ceiling for the epilepsy trial and animal papers; a sentence that states a full-text-only detail (a subgroup, a responder rate) will be "not in source" at abstract depth.
4. Verdicts: tiagabine DEPLOY AFTER FIXES; lacosamide DEPLOY AFTER FIXES; rufinamide DEPLOY AS IS or AFTER FIXES. None HOLD unless a sentence reverses a source's direction.
5. The card text that grew most is the likeliest place for a new error; the "What the analysis found" paragraph is where a human-versus-animal or add-on-versus-monotherapy conflation hides.
