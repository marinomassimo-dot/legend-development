# ADV-400: predictions fixed before the delegate is dispatched (SCI, 2026-12-03)

Written after one reading of the brief (sections 0 to 14, as in the repository at commit b25aa40c4) and before any delegate output exists. Method: ADV-374 and ADV-395 pattern (one fresh delegate sees only the brief file).

## Two explanations, observable and counterexample

- **E1, sections 13 and 14 are written for the programme, not for a receiver.** They cite files the laboratory does not have (`receipts/insert_primers.txt`, `receipts/minigene_sizes.py`, `receipts/intron_cryptic_and_minigene.txt`), use terms the reading note does not define (attB, BP reaction, Gateway, capillary fragment analysis, f, delta, "independent preparation"), and add a calling rule whose parts sit in four places. Observable: the delegate lists the missing primer sequences as an item that stops an order, and several term items on sections 13 and 14. Counterexample: the delegate can place every order and apply every call from the document alone.
- **E2, the calling rule of section 14 is sound arithmetic but leaves operational gaps once a person tries to apply it.** Observable: items of the type "which pair when V2 fails", "the correction curve is defined for M2' only", "the rule covers the minigene arm, not the endogenous arm", "the workload (constructs x hosts x preparations x lanes) is never counted". Counterexample: the delegate applies the rule to a worked example without ambiguity.
- Both can hold at once; I expect both.

## Predictions

| Id | Prediction |
|---|---|
| P-1 | Delegate lists 55 to 95 items over QUESTIONS, TERMS, CONFLICTS, NEEDS; CLINICAL 0 (no sentence reads as a recommendation to treat a person or as a dose). |
| P-2 | At least one item says the full tailed primers and the gene-specific parts cannot be ordered because they sit in a file the laboratory does not have (section 13.2 points to `receipts/insert_primers.txt`). Class: text repair (the table has 6 rows and can be copied into the brief). Probability 85 percent. |
| P-3 | At least 4 term items on sections 13 and 14 (Gateway, attB, BP reaction, ccdB, NNSplice score in the control table, fluorescent labelling, "independent preparation", f and delta). Class: text repair. |
| P-4 | At least one item on the rule: the correction curve of 14.1 is stated for M2' (484 and 377) and not for M1 (216 and 109), although the rule applies to both constructs. Class: text repair or small design gap. Probability that the delegate raises it: 50 percent; if not, it is mine. |
| P-5 | At least one item that pair V2 is the only calling pair and is untested, with no stated fallback if it fails (V1 is published but 113 nt longer). Class: real design gap. Probability 65 percent. |
| P-6 | At least one item that the calling rule covers the minigene arm only and gives no rule for the endogenous arm of section 4 (options 3 to 5). Class: not a defect (the arm is optional) or text repair (one sentence). |
| P-7 | At least one item that the document never counts the constructs, hosts, preparations and lanes of the whole plate; the minimum plan is not stated. Class: real design gap (a "minimum plan" table). |
| P-8 | At least one item on the COL4A5 control pair: the exon boundaries are left to the laboratory, so the insert sizes are unknown to the reader. Class: laboratory-only or design gap (exon coordinates are a public lookup). |
| P-9 | The delegate finds 0 arithmetic conflicts in the section 13.5 tables (I checked by hand while reading: M1 normal 329, M2' normal 597, exon 5 skipped 490, c.412 595, c.427 580, c.468 539, exon 4 skipped 418, exon 6 skipped 508, exons 4+5 311, 5+6 401, 4+6 329, all-skipped 222; the V2 column is 113 lower throughout; exon 8: 487 and 374; insert lengths 607, 1,175, 1,575, 765). If it finds one, it is the "nine AGs" count or the stop-codon text of section 2. |
| P-10 | Item classification overall: text repair 35 to 55 percent, design-gap items 4 to 10 in 3 to 5 clusters, laboratory-only 25 to 40 percent, not a defect under 10 percent. |
| P-11 | Safety search of the brief by topic (individual-level detail, drug amounts, clinical-advice phrasing): 0 hits of the first and third kinds; the second kind returns only reaction-model parameters of the primer Tm (a salt and a primer concentration), which are not drug amounts and are not edited. |

## The rule for the ADV-394 prior, fixed now

Rule R-PRIOR: a number about the outcome enters this brief only if (i) the laboratory needs it to perform, call, sequence or order something, or (ii) it corrects or qualifies a number the brief already cites as part of its argument for measuring. A forecast of the outcome fails (i), because the calling rules of sections 3 and 14 are fixed in advance and no step changes with the expected outcome, and it works against the brief's own design: a reader of the traces who knows a prior reads them with an expectation. Test (ii) against section 0: the brief cites a calibration set (26 published first-or-last-exonic-base variants, 6 of 11 with SpliceAI below 0.2 aberrant). The unselected screen of ADV-394 (4 of 10, exact interval 0.122 to 0.738) overlaps it and does not correct it. Predicted application: excluded from the brief; the brief carries one neutral dated sentence that no outcome forecast is stated in it, by design. The prior stays in the programme's records (ADV-381, ADV-394).
