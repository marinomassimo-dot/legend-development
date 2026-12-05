# ADV-495 predictions (fixed 2026-12-05 after reading the assignment, the private routing note and the two rendered cards, before the by-content search and before any edit)

Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is written in this folder.

Base build for the comparison: landed `main` 7479eda5b, local Pages build, 242 cards, section hash c5a5e70e1ee5580cc60db8850603f7e25f9cb8948d9756b3ad5299c8af6318a2 (bytes 456,497). The fenfluramine card is a "Follow-up deferred" card fed by its checkpoint paragraph; the pridopidine card is a "Targeted comparison" card fed by its comparison row plus the checkpoint paragraph.

Two explanations held for what the by-content search will find:
- H1 (integration gap): the reviewed claims are absent from card-feeding files; the round claims exist only in private files.
- H2 (partly present): some pridopidine context rows (human CAGE, organoid or mouse NTRK2 contrasts) were already extracted by an earlier native-expression package and sit in a table or note.

Observable under H1: no hit on the PMIDs or the contrast values in tracked files outside the card text. Under H2: a hit on NTRK2 or SIGMAR1 contrasts in `native_bulk.tsv`, `cell_types.tsv` or an analysis note. Counterexample sought: a tracked file that states any entered sentence.

Predictions:
- P1 Rows already stated by content in tracked files: 0 to 3 of the entered rows (most likely the SIGMAR1 direction of P12/P14 and nothing for fenfluramine). Any row already present is stopped, not repeated.
- P2 Entered rows that fall to "not re-verifiable" at primary level in this window: 0 (the open full texts are in the private source copies; abstract-level rows are re-read from PubMed).
- P3 Each card addition fits under about 1,500 characters; the card stays unclipped to its last added word; the full table sits in the dossier note.
- P4 Build after the edit: 242 cards, exactly two cards change (fenfluramine and pridopidine), none added or removed.
- P5 Automated no-dosing scan (ADV-476 dose_scan.py plus the ADV-482 pattern check): no hit in the added card text or the new notes. Likeliest false trigger: the word "exposure" in "early-exposure" (a design name), which would be written "early-treatment design" instead.
- P6 The pridopidine pretest.md stays byte-identical.
- P7 A source-level re-read finds at most one wording that needs narrowing beyond ADV-491 (the likeliest: the Pinkston interval direction, the Meltzer denominator).
