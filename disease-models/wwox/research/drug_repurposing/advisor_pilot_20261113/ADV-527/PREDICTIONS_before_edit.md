# ADV-527 predictions (fixed 2026-12-05 after reading the assignment, ADV-525_result.md, the private per-claim table, the three cards as rendered in the base build and the three card-feeding paragraphs; before the by-content grep of notes and before any edit)

Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in this folder.

Base for the comparison: landed `main` 3b51e11a4 (merged in the own worktree), local Pages build, 242 cards, section SHA-256 033bcb86751753b8e96a4d003cbf001cf9c1a6960386c32e3bb14cfa2fc73f94 (461,479 bytes). The three cards (tiagabine, lacosamide, rufinamide) are "Follow-up deferred" cards with no comparison row: each is fed by its checkpoint paragraph in `continuous_compounds/README.md` (the one cell), like the fenfluramine card of ADV-495.

Two explanations held for what the by-content search and the source re-read will find:
- H1 (clean integration gap): none of the 13 enterable rows is stated in any tracked file, and each re-read at primary level gives the sentence ADV-525 labelled.
- H2 (partly present or a changed reading): some row is already held under another identifier or compound (the Wolff radioligand source is the known case) or the re-read shows a number, label or n that differs from the private table (a text truncated at a markup sign; a panel letter).
Observable under H1: no hit on PMID, DOI, PMC id, first author with subject words, or the printed values in tracked files; re-read equals the table. Under H2: a hit in a tracked file stating the claim, or one value that differs. Counterexample sought: a tracked file that states an entered sentence; a source row whose direction or genotype label differs from the table.

Predictions:
- P1 Rows already stated by content in tracked files: 0 of 13 entered (Gravel is cited only in the portfolio and assignment files as a pointer, never as a card fact; the Wolff row is the one known overlap and is not entered).
- P2 Rows that fall to "not re-verifiable" at primary level in this window: 0 to 1 (likeliest: the Shakeel HTML page is cut at markup signs, so only design, survivors and direction can be re-read; the lacosamide-alone seizure magnitude stays open).
- P3 Each card addition about 1,500 characters or less and the block prints whole to its last added word (as in ADV-495: 1,513 and 1,485). The long tiagabine paragraph is the one at risk of exceeding it.
- P4 Build after the edit: 242 cards, exactly three change (tiagabine, lacosamide, rufinamide), none added or removed.
- P5 Automated no-dosing check: the first draft carries at least one flagged word ("exposure", "concentration", "dose") or a digit with a unit; the final text carries none in the added card text. Note text may keep the header sentence naming what is not written.
- P6 The frozen files (`tiagabine/timing.md`, `tiagabine/README.md`, `lacosamide/timing.md`, `lacosamide/evidence.md`, `rufinamide/transfer.md`, `rufinamide/channels.md`) stay byte-identical.
- P7 At most one wording correction beyond ADV-525's table is found at re-read (likeliest: tiagabine T3 genotype order in the 1-month pair; the lacosamide neuronal-KO survival wording).
- P8 The new section hash differs from the base 033bcb86… and from any earlier recorded hash; the card-by-card comparison shows only the three cards.
