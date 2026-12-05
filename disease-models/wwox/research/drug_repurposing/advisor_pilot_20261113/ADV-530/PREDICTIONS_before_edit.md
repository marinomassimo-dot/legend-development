# ADV-530 predictions, fixed 2026-12-05 after reading ADV-528_result.md (so not blind to its REPAIR table), before any source re-check or edit

Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is written here.

Baseline: landed `main` a78dac604, Pages package built with `repurposing_shareable_package.py --pages-out` (42 files, exit 0), 242 cards, section SHA-256 `1ad64ee7360c1c5ab62ebd6e1c7a4d248a6eeab3fdcb4322f55a77b60ceac235` (472,399 bytes). It differs from the ADV-528 build (`613b355a...`) because ADV-527 landed three other cards in between.

Two explanations held before re-checking:
- A: the ADV-528 reader is right on every item; each REPAIR sentence re-reads true against its primary source.
- B: a REPAIR fix itself drifts from the source (a fix written from the reader's notes carries its own unit, age or sex error), so at least one proposed fix needs a changed wording after the re-check.

Predicted observables:
1. At least 12 of the 14 items re-check as the reader says; 1 to 2 fixes need a narrower wording (most likely: B-1 "male" for the whole paper, S-1 "primed by one hyperthermia seizure", C-2 plasma wording, F-3 "per-cell test").
2. F-2: the concentration figure is the nominal bath figure of two rat-neuron assays (an NMDA-current patch-clamp study and an entorhinal slice study), not a plasma level; both sources are open (PubMed ids resolvable). Counterexample that would change the plan: the figure not appearing in either source.
3. F-1: changing "Reopen the mechanism for" to "Reopen for" moves the felbamate question to the next-step block; group and tag of all 242 cards unchanged.
4. Build after edit: 242 cards, none added or removed, exactly four changed (`bexicaserin`, `soticlestat`, `carisbamate`, `felbamate`) against the baseline build of landed main; 0 unreviewed dosing hits beyond the 5 reviewed ones; the automated no-dosing check passes.
5. The F-2 repair makes the felbamate card shorter (figure removed), not longer.
6. B-1 gets "male mice" only if the paper states the counts per sex for those rows (ADV-528 says males; the delta note says "mice (males)").
