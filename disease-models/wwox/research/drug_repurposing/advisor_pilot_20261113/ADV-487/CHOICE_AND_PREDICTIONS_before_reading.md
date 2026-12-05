# ADV-487 · choice and predictions, written before any of the three dossiers was opened

Date 2026-12-05. Window: SCI, no mandate, own worktree `worktree-sci-adv487`. Research use only; not medical advice. No dose, concentration or exposure figure of any drug is written here.

## Exclusion list applied (names only, from the assignment, ADV-469 and ADV-471 records)

The assignment says "twelve"; it names eleven: trimethadione, D-serine, bovine lactoferrin, flunarizine, tiratricol, nitrazepam, prazosin, ethyl pyruvate, lonafarnib, clorazepate, progabide. The ADV-470 assignment names the benzodiazepine-site dossier as one of its three, so nitrazepam is the third of ADV-470. I found no twelfth name in the ADV-469/470/471/472 files; the count difference is reported in the result and is not material, because the choice below avoids every name on the lists. That leaves 19 of the thirty: acetone, beta-hydroxy-beta-methylbutyrate, dapagliflozin, ethotoin, gamma-tocopherol, glucosamine sulfate, hymecromone, L-5-hydroxytryptophan, L-tyrosine, magnesium L-threonate, mefenamic acid, succinic acid, tetra-O-acetyl-ManNAc, tizanidine, tramiprosate, trigonelline, trihexyphenidyl, trofinetide, vinpocetine.

Mechanism classes already reviewed (by the dossiers' own subject): T-type or calcium-channel block (trimethadione, flunarizine), NMDA co-agonist (D-serine), iron-binding milk protein (lactoferrin), thyroid-hormone analogue (tiratricol), benzodiazepine site (nitrazepam), adrenergic alpha-1 block (prazosin), HMGB1 / anti-inflammatory salt-ester (ethyl pyruvate), farnesyltransferase inhibition (lonafarnib). Not yet covered: transporter inhibitors, ketone and small metabolites, glycan precursors, muscarinic antagonists, peptide analogues.

## The three (chosen by name and by what is on `main`; no dossier opened)

1. **Trihexyphenidyl: decision relevance.** `main` already holds an M1 / EBP reagent package (`m1_ebp_reagents_sci51_20261113`) in which trihexyphenidyl is a named muscarinic reagent, so a reviewed note on its continuous dossier can touch a comparison that exists today. Muscarinic antagonist: a class none of the earlier batches reached.
2. **Acetone: fragility on its face.** A solvent-and-ketone-body small molecule proposed as an anticonvulsant is an indirect, old-literature case; such rows tend to rest on a few animal papers whose species and route details a summary drops. Chosen as the dossier most likely to carry an unstated limit.
3. **Dapagliflozin: mechanism class not yet covered.** An SGLT2 transporter inhibitor acting through glucose handling and ketone physiology; no earlier batch holds a transporter inhibitor or a drug whose central evidence is metabolic-clinical rather than neuronal.

## Predictions (fixed now)

- **Fidelity.** Across the testable claims of the three dossiers I expect about 70% to reproduce outright, about 20% to reproduce with an unstated limit or an unreached part, and 0 to 1 outright failures. Basis: ADV-469 (29 of 40 outright, 0 fail) and ADV-471 (39 of 57 outright, 0 fail).
- **Which claim type fails if any does.** A citation that does not support the sentence it is attached to, or a number the source states two ways, in the dossier with the most clinical sources (dapagliflozin). Second: a species, sex or route qualifier absent from a carried animal number (acetone).
- **Coverage.** Dapagliflozin has the longest clinical source list and I expect the most closed-access sources; acetone the most old papers without an open abstract.
- **Replay.** I expect every replay that can be executed to equal its printed table (explanation A below).
- **Explanation A (faithful carry):** the producer's pre-registration, access table and replay keep carried numbers tied to rows; predicted observable: identifiers resolve to the named paper and derived ratios recompute. **Explanation B (summariser drift):** numbers move between panels, species or arms; predicted observable: a repeated value in two rows taken from the wrong one, or a ratio that does not recompute. **Counterexample sought to A:** an identifier that resolves to another paper, a derived figure that does not recompute, an arm omitted from a ratio.
- **Comparator defined before comparing:** each carried number is compared with the same table, panel, row, species and replicate unit of the primary source; where the dossier gives no row, the claim is marked "not locatable" and not "fail".

## Record format (as ADV-469 / ADV-471)

Per dossier: identifier table (PMID, DOI, PMC id resolved before any "not held"), claim table with verdict per claim and the source row beside it, support files opened, replay run where possible, unstated limits, unreached sources with reason, and a paragraph on how a reviewed note could reach `main`. Negatives carry date, query and corpus.
