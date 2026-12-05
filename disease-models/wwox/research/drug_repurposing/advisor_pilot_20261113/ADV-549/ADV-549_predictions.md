# ADV-549 predictions (fixed before any cited source was re-opened and before ADV-545_result, any ADV-547 file or the reviewed_delta files were opened)

Rendering read: Pages build of main f0dd25d8304ad93c30528fd883512a85bb6bd927
(`repurposing_shareable_package.py --pages-out`), index.html sha256
2c890e23e4b068fd1854e73f34058560bd396fb5e5e079e316745b9ec4fb1ef0, cards `analysis-<name>`.
Order of events: card text read once; predictions below written; only then sources opened.

Expected faults after a rule that corrects to the cited source or deletes (my prior: repair rounds leave a
residue of about one fault per long card, mostly a figure/panel locator or a unit/replicate statement):

| Card | Expected faults | Sentences I expect to fail |
|---|---:|---|
| tiagabine (longest) | 2-3 | "weakened ... at 3 ms but strengthened ... at 160 ms" (timing/direction wording); the S295L preprint sentence (about half, Fig. 1A, one month vs seven months, "much less"); the homozygous-knockout / Fig. 2H clause; "Source-reviewed additions of 2026-12-05" (a reader outside the field has no referent) |
| carisbamate | 1 | "about 17% and 29%", "six cells per level", "about a fifth" (abstract only) |
| nicotinamide riboside | 2-3 | "3.5- to 4-fold fewer"; "all six by day 8" / second-stage statement; femoral vs sural; "sub-heterozygous"; Fig. 5e-f / 5h |
| palmitoylethanolamide | 1-2 | gait p = 0.16 and the list of onsets that moved; "highest of three doses" |
| riboflavin | 1-2 | "two of the three rose" / five against five (GSE215425); Fig. 6B legend; Table 3 "one of three" |
| citicoline | 0-1 | "restored developmental myelination" (abstract-only); cuprizone wording |

Expected total on the six cards: 7 to 11 faults, of which 0 to 2 minor would be the convergence threshold.
My expectation is NOT convergence on the tiagabine and nicotinamide-riboside cards (many sources per card),
convergence on carisbamate, PEA and citicoline.
Two explanations if tiagabine and NR fail: (a) the KIND A rule corrects a number but leaves a neighbouring
unit, panel or species undefined; (b) a deleted clause leaves a referent dangling. Predicted observable for (a):
faults sit at panels/units; for (b): sentences that point to something not on the page. Counterexample to both:
faults that are wrong numbers.
