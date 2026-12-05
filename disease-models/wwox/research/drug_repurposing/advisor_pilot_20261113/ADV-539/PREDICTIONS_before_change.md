# ADV-539 predictions (fixed before any edit; written after reading the assignment, ADV-538 notes and the generator, before opening any primary source for part B)

Date 2026-12-05. Baseline build: `repurposing_view.py package --pages-out` on main 20b1e566a.

## (A) deferred-card lead
Two explanations for "the decision of a parked card is not visible": (1) the generator keeps the bold lead only as `label` for the group test and the name cut, and never prints it
(read: `programme_cards`, `label` feeds `name`, `disposition` and `group` only); (2) the lead is printed somewhere else on the card (detail block) and the reader overlooked it.
Predicted observable if (1): in the baseline Pages build no deferred card contains the words of its own lead ("parked for ...") in any block; if (2): at least some do.
Counterexample that would reject (1): any baseline card whose text contains its own lead. Expected cards with a qualifier ("parked for/as ..."): about 70 of 237 lines (assignment); group `deferred` has 90 cards in the build.
Predicted changed cards: 60 to 80, all in group `deferred`; tag, title, strand, role and link targets identical on all 242; no internal tag in a lead (the leads are short bold phrases).
Rendering fixed before looking at the diff: the lead is cut at its verb and printed from that verb on ("Parked for pediatric WWOX trial priority."), as a first box "Decision" of the card, in the register's words; a bare "parked." adds nothing to the tag and is not printed.

## (B) four cards
Expected verifiable clauses: magnesium 3 of 4 (the bound's system is in the dossier; the mouse-slice evoked-peaks sentence is traceable);
levacetylleucine 3 of 4 (recovery arm negative and SLC16A7 direction are in the dossier; the human-neuron donors depend on a paper I may not hold in full text);
levetiracetam: the "two of three surgical cases" sentence will be dropped or reworded (a binary bar from one level; no concentration printed);
PEA: the adult reduces-movement sentence rests on a figure panel I expect not to open: predicted DROP.
Predicted lowest yield: Churchill S2, Aqeilan supplement and Rambeck tables (supplements are often not held). Any clause I cannot open is dropped, not weakened.

## (C) taurine
Predicted: the register line can be given a finding sentence from the dossier if that finding re-opens in a primary source; otherwise the card keeps no finding and this is stated.

## (D) rebuild
Predicted: 242 cards; changed = A (60 to 80) + the 4 + taurine (these five are parked cards, so they gain the decision box and overlap with A); new section hash differs from 9d978b7f...
