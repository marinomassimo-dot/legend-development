# ADV-500 predictions (fixed 2026-12-05 after reading the assignment, ADV-496's result and the three round decision files, and after the first by-content search of the three compounds' card-feeding files, before any source re-read and before any edit)

Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in this folder.

Base build for the comparison: merged tip 6cdca0289 (contains landed `main` fd534ad01), local Pages build before any edit, `repurposing_shareable_package.py --pages-out`.

Two explanations held for what the by-content search and the re-read will show:
- H1 (integration gap): the reproduced claims exist only in private round files; the card-feeding files of the three compounds lack them.
- H2 (partly present): part of a claim is already in a card-feeding file (the registry snapshot of the broader relutrigine trial is the likeliest, `relutrigine/registry_checkpoint.tsv`).

Observable under H1: no hit on the PMIDs, PMC ids or DOIs in tracked files. Under H2: a hit on the trial identifier or its status fields. Counterexample sought: a tracked file that states any entered sentence.

Already known before the edit: the 31 identifiers of the 8 fingolimod, 3 stiripentol and 3 relutrigine papers have no hit by PMID, PMC id or DOI stem in `disease-models`, `framework`, `analysis`; only the two trial identifiers hit (in the relutrigine folder, status fields).

Predictions:
- P1 Entered rows already stated by content in tracked files: 0 to 2 of the entered rows (likeliest: the registry status and age range of the broader relutrigine trial). Any row already present is stopped and cross-referenced, not repeated.
- P2 Entered rows that fall to "not re-verifiable" at primary level in this window: 0 to 2 (likeliest a figure-only value; a challenge page on a publisher route). Such a row is listed as open, not entered.
- P3 The row-level table of ADV-496 is not on disk (classifier refusal); this window rebuilds the row set from the three round decision files and the ADV-496 result. Expect the rebuilt counts to differ from 19 / 9 / 5 by at most 2 per compound and say so; the correspondence is by content, not by row id.
- P4 Each card addition about 1,500 characters or less, unclipped to the last added word; the full table sits in the dated note.
- P5 Build after the edit: 242 cards, exactly three cards change (fingolimod, stiripentol, relutrigine), none added or removed.
- P6 Automated no-dosing scan: no hit in the added card text or the new notes; likeliest false triggers "exposure" and "concentration"; replaced by ordinal wording.
- P7 The three frozen pretest / dossier files stay byte-identical; the stiripentol `sada_ldh_precedent_p2a_20261026.md` is not edited.
- P8 Source re-read finds at most two wordings that need narrowing beyond ADV-496 (likeliest: the Ashley window, a Kartalou group count or a Brunello figure panel).
