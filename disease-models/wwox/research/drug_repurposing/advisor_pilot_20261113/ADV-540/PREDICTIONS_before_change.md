# ADV-540 predictions (fixed before any build or edit; written after reading the assignment, the generator `repurposing_compound_analyses.py` and a first grep for a definition)

Date 2026-12-05. Baseline: landed main 6b0829225 (deploy section hash ccadac40...dbdc6, 242 cards, 64 carry the Decision box per ADV-539).

## Item 1a, glossary of "parked" / "Follow-up deferred"
Two explanations for "the box can be read two ways": (1) the repository never defines the word; the tag "Follow-up deferred" comes from a regex rule in the generator
(PARKED_OR_DEFERRED over the bold lead plus first sentence) and the register just uses it; (2) a definition exists in a preamble or protocol that the page does not print.
Predicted observable if (1): no sentence of the form "parked means ..." in the register preamble, the continuous_compounds README, the roadmap Standing method or the framework protocols;
the nearest text is the register's own repeated clause "no pediatric WWOX trial priority is assigned now" (on Retain cards as well as parked ones), which is usage, not a definition.
Counterexample that rejects (1): one definitional sentence found by the content grep. Prediction: none is found (the first grep already shows none in the continuous_compounds register or the roadmap).
Consequence fixed in advance: if none exists, no sentence is written into the page; a proposed sentence goes to ADV as a proposal, with the generator rule it would document.

## Item 1b, duplicate Decision box
Assignment premise: the box repeats the first sentence of the finding block verbatim "on ambroxol". Prediction: NOT verbatim. The ADV-539 log shows ambroxol's box as "Parked for pediatric WWOX trial priority." and its first finding sentence as
"No pediatric WWOX trial priority is assigned now."; these differ in words. Predicted count of cards where box == first sentence of the finding block verbatim (after the generator's own text cleaning): 0 to 2.
If 0, the smallest verbatim rule is a no-op on the current register; a rule that removes the semantic repeat (ambroxol) would be a new, wider rule and is not applied without ADV.
Rendering for the semantic case is decided only after the list is printed.

## Item 2, magnesium consumers
Predicted hits for the phrases "omit magnesium", "no magnesium row", "no ... magnesium row" under drug_repurposing/: the decision_lines.tsv line 34 (named), the ADV-539 register-edit script (it quotes the NEW correct text, "has no magnesium row" about Ludes-Meyers, which is a different, still-true statement and is NOT a stale claim),
ADV-538 history files, the ADV-539 log, the ADV-540 assignment itself, csf.md (already corrected). Predicted additional live consumer files: 0 to 2 (a dossier README or a brainstorm TSV beside it).
The Ludes-Meyers clause must be told apart from the Aqeilan clause before anything is pointed.
