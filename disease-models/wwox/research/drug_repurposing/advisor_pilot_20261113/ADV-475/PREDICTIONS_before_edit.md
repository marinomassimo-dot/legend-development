# ADV-475 predictions (2026-12-04)

Research use only. Not medical advice. No dose, concentration or exposure figure of any drug appears here.

**Timing, stated honestly.** The text below was composed before any edit, but the first attempt to save it was refused by the harness (command too complex for the worktree check) and the file was saved only after the two edits. P1, P2 (from `ADV-467 out/group_means_and_ratios.tsv`) and the sources of P3 and P4 were read before the edits and the predictions were not changed afterwards; P3 and P4 were checked in the same step as the edits, so they are not independent of them. P5 and P6 were fixed before any build.

| # | Prediction | Counterexample that would reject it |
|---|---|---|
| P1 | No repair changes a printed number: 14 to 41, 143, 3.6, 5 against 5 stay; repairs 1 to 3 add qualifiers and repair 4 replaces "a few dozen" by the measured range 25 to 82 | a source row (out/group_means_and_ratios.tsv, out/long_values.tsv, out/ppxy_scan.tsv) that disagrees with a number ADV-474 confirmed |
| P2 | Repair 5 needs one more qualifier than ADV-474 gave: the control arms of the organoid (760) and of P47T cerebellum (3.9) are outside the band like their mutant arms, so "control arms show the same range" is true only for the P17 and P47T forebrain rows | organoid and cerebellum control values inside 13.8 to 40.6 |
| P3 | PubMed `WWOX AND (NETO1 OR NETO2)` still returns 0 records on 2026-12-04 | one or more records |
| P4 | The abstract of 26448475 states the partner rule as a background statement, not as its own measurement; the recombinant evidence is 1373632 and 22509486 | the abstract reports the partner rule as measured in adult mouse |
| P5 | Rebuilt Pages package: 241 cards; against the ADV-468 build only `perampanel` differs (radiprodil does not change, its text comes from its own row); the section hash is new; the block grows by roughly 300 to 500 characters and is not clipped (the section prints register text whole) | a second card differs, or the card count is not 241 |
| P6 | If the base hash on the current merged tip differs from d9e5913c..., explanation (a) another landed line changed a card, (b) my edit touched another cell. Observable: card-by-card diff base versus new; counterexample to (b): the diff names only the perampanel card | |
