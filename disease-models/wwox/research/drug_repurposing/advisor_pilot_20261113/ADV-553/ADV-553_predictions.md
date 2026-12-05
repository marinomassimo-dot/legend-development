# ADV-553 predictions (fixed before any card link, dated note or build was opened in this window)

Window: SCI (orchestrator by stated assumption), no mandate bound, no delegate, own worktree `sci-adv553`, main `8de54219b`. Read so far: the assignment, the ADV-551 result and `apply_edits.py`, and the 11 grep hits of "Source-reviewed additions of 2026-12-05" in `continuous_compounds/README.md` (first 330 characters of each).

Two explanations for "the lead-in survived on 11 cards after two repair rounds":
- H1: the lead-in is boilerplate added by one batch edit (the dated-note round of 2026-12-05) in seven wordings; each card also got a link to its own dated note in the same edit, so deleting the sentence orphans nothing. Predicted observable: every one of the 11 paragraphs ends in, or contains, a link to its own `reviewed_delta_20261205.md` (or an equivalent note in the compound folder).
- H2: some lead-ins are not pure pointers but carry part of the content (the fingolimod and relutrigine wordings continue with scope statements; the pridopidine one has a long parenthesis on the disposition and "not advice about treating anyone"). Predicted observable: on at least two cards the lead-in sentence holds a clause that no other sentence of the card repeats, so a blind deletion would remove a limit; those cards are KEPT, rewritten or reported to ADV, not silently cut.
Counterexample to H1: a card whose only link to its dated note is a link inside the lead-in sentence itself (or no link at all).

Item-level predictions:
1. 11 cards: soticlestat, fingolimod, bexicaserin, relutrigine, carisbamate, felbamate, stiripentol, fenfluramine, rufinamide, lacosamide, pridopidine (README lines 444 to 804). The built section may show 11 or 10 (the pridopidine hit is in a table row, not a card paragraph). Probability the built count equals 11: 0.7.
2. Cards that keep a link to the dated note after deletion: 10 or 11 of 11 (0.75). Pridopidine and relutrigine are the likeliest exceptions to "pure pointer" (H2).
3. Carisbamate "initial recruitment": the decision line stays complete without it (0.7); KIND B.
4. Net effect: 242 cards before and after, only the listed cards differ, each shorter by 100 to 250 characters (pridopidine possibly more), zero dosing hits (no dose is touched), the section hash changes.
5. Probability that a diff reader finds an error in my edits: 0.2 (the main risk is a deleted sentence that carried a limit, H2).
