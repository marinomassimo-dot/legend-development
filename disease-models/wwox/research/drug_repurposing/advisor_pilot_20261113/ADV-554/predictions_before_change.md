# ADV-554 predictions (fixed before the generator change and before any build)

1. Item B: extending the Decision box to cards whose register label states a parked or deferred decision changes exactly the 7 cards ADV named (acetylcysteine, cenobamate, sultiame, sodium_dichloroacetate, clemastine, dantrolene, ivabradine) and possibly 0 to 5 more Targeted-comparison cards that already show a disposition word in their first sentence; the "skip when the first sentence restates it" rule will remove the box on some of them. Expected changed cards: 7 to 12.
2. No card gains internal text (tags, ADV/SCI numbers): the same public_text() path is used.
3. Cards with a non-parked comparison label get no box (decision_phrase returns "" when the label has no parked/deferred verb after whitespace).
4. The new regression test fails on the old generator (a comparison card with a parked label has an empty decision there).
5. Item A: lamotrigine S1 can be written at abstract depth in fewer characters than the old sentence only if the concentration figure is dropped; deleting S2 shortens the card. Net characters on the card: shorter.
6. Counterexample that would refute the rule: a Targeted-comparison card whose label says "deferred" about something other than the trial decision (e.g. a deferred assay); then the new box would assert a decision the register did not make.
