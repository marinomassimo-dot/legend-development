# ADV-513 predictions (written 2026-12-05 before any card edit, any source re-check and any build)

State of knowledge at writing: I have read the ADV-513 assignment, ADV-510_result.md (Part C and the build note) and the three cards as they stand on main 3c708ebbe. I have not yet opened any source, delta or dossier for this round.

Items in scope (ADV-510 Part C): must F2, F4, P2, P6, D1; the author-instruction P1 (named in the assignment); should/opt F1, F3, F5, F6, F7, F8, P3, P4, P5, P7, D2, D3, D4. Not applicable to wording: P8 (length, a structural move), D5 (the generator cannot link inside text).

Two explanations for how the round will go:
- A. The proposed fixes are correct against the sources and only need to be applied.
- B. At least one proposed fix is itself not faithful to the source or to the dossier (a limit stated too strongly, a comparator that does not fit, a depth claim the dossier does not support), so it must be changed before use.

Predicted observable: under A, every fix re-reads true against its primary text or dossier row; under B, at least one of the fixes is adjusted. Counterexample that would make me drop A: any proposed fix whose factual clause does not appear in the cited source or dossier row.

Predictions of the count (out of 19 wording-level items = 5 must + P1 + 13 should/opt, excluding P8 and D5):
1. Settled 15 or 16; partly 2 (most likely D1, because its "sponsor and database pages read at title and snippet depth" clause depends on the dossier, and one of F5/D3); not settled: P8 and D5 by construction, plus D3 if the direction of the CSF result cannot be confirmed from the held dossier without opening the paper.
2. Probability that at least one proposed fix is changed after the re-check (explanation B): about 50%.
3. Build: 242 cards (or more if a later landed commit added cards; then I name the commit); only the three cards differ against the build of landed main before my edit; dose scan 0 unreviewed hits; the section hash differs from the pre-edit build because three cards change.
4. No drug-level figure enters any card: a diff scan of the added text for numbers with units returns 0 new matches.
