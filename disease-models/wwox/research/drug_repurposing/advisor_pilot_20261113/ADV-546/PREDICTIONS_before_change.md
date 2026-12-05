# ADV-546 predictions, fixed before the baseline build and before any edit (2026-12-05)

Two explanations for the internal-text leak (generator-level E1 versus register-level E2), a predicted observable for each, and a counterexample.

- E1 (generator): `result=text(lead)` in `programme_cards` never passes through `public_text`, so INTERNAL_TAG, PRIVATE_RECORD and any parenthesis rule cannot act on a card's found text. Observable: after adding a parenthesis rule to `public_text` alone, the built section still prints "ADV-322" on dichloroacetate; it disappears only when the lead is passed through `public_text`. Counterexample: the identifier disappears with the `public_text` change alone.
- E2 (register): the words "research slot" and "portfolio reconciliation" are outside any parenthesis, so no parenthesis rule can remove them; only a register rewording can. Observable: after the generator change the dichloroacetate card still prints "Research slot" and "portfolio reconciliation". Counterexample: both words vanish with the generator change alone.
- Prediction: both are true in part (E1 for the parenthetical ids, E2 for the free words).

Other predictions:
1. Baseline grep of the built Compound Analyses section for ADV-\d+, IT\d\d, SCI\d\d, HE\d\d, "research slot", "portfolio reconciliation", "repository record", "not included in this package", "Codex", "mandate": hits on exactly 2 cards (sodium_dichloroacetate, tideglusib), possibly 1 to 3 more in other cards (a stray "mandate" or "Codex" in a longer text); 0 hits after repair.
2. A rule that strips a whole parenthesis containing an internal id would remove the search scope of the tideglusib negative (held-table search of 2026-11-24, 121 files, 37 studies); so the rule must act on the first clause or on the marked clause only, and the tideglusib register line needs a reword anyway.
3. Rebuild: 242 cards; changed cards = the six + two leaks + at most 3 by construction of the new rule; section hash differs; dose scan 0 unreviewed; tag/strand/role/title/link targets identical.
4. Of the re-opened-source clauses I expect at least one to fail to verify at the depth I can open (figure-level values: ergothioneine time courses, CO2 clause, DMF digitized value); those are dropped or described at abstract depth, not weakened.
5. Topiramate and dichloroacetate length: the found paragraph / detail can shrink by moving two sentences into the detail block only through register wording; no generator change.
