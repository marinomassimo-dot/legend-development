# ADV-464 predictions, fixed before the package rebuild

Written 2026-12-04, before running the Pages build with the two new dossiers (dossiers and register rows already edited in the worktree; build not yet run).

Question: why is the founder page missing reviewed SCI_CODEX results, and what would update it?

- Explanation A (integration gap): the generator reads only `continuous_compounds/README.md` (checkpoint, priorities, comparisons table), the dossier READMEs and the cycle register in git; analyses that stay in the private loop never reach those files. Predicted observable: a local build of unmodified main reproduces the online section (239 cards, SHA-256 25e41d51…fc57, already measured by Strategy Lead); after adding the two dossiers and register rows the built section has 241 cards (239 + amlexanox + btx_a51; neither slug is among the 239) and a different hash.
- Explanation B (deploy failure only): the section content is already current and only publishing failed. Predicted observable: the section hash of a build from main equals the online hash and a re-run alone changes nothing.
- Counterexample that rejects A: a build of unmodified main already containing an amlexanox or btx_a51 card. Counterexample that rejects B: any difference between the build of main and the online section (Strategy Lead measured none).
- Count prediction: exactly +2 cards, no card removed, and no other card's rendered text changed (a diff of the card articles outside the two new ids is empty).
