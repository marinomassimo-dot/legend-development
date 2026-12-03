# ADV-400: cold read of sections 13 and 14 of the rank-1 RNA readout brief, repairs, and the decision on the ADV-394 prior (SCI, 2026-12-03)

Hypothesis level. Not medical advice. WWOX c.410G>A (p.Gly137Glu) is a variant class; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug (the only quantities with a unit in the brief are the salt and primer concentrations of the Tm model of section 2, which are not drug amounts). No mandate bound, no outside contact (read-only public lookups of Ensembl for the COL4A5 control exons, section 3), no spend, RP-045 and the sealed ADV-174/ADV-175 material untouched, no SCI_CODEX file opened. External-contribution intake: none (no report received). Predictions: `PREDICTIONS_ADV400_FIXED_BEFORE_THE_DELEGATE.md`.

## Decision first

1. **The brief is handover-ready in stages, not as one complete measurement.** A receiver laboratory can now order, clone and build the standards (steps 1 to 3 of the new section 15.3) and run round 1 in the first host from the document alone. The cold reader's verdict on the version as it stood was "only part": it could not start the measurement as section 14 defines it. After the repairs the open points are two real design gaps, both of which only the executing laboratory can close (below), and a large plan (78 independent preparations, section 15.2) that is a resource decision for the laboratory, not a document defect.
2. **The calling rule of section 14.1 gave two calls on the same data** (found by the delegate's dry run, not by any earlier read): a wild-type mean of 0.0333 against a variant of 0.08 is "not positive" if the mean is kept unrounded and "positive" if delta is rounded first. Section 15.1 now fixes the reading (item 1). The same dry run found that the PARTIAL/COMPLETE edge depends on the correction denominator (item 6) and that the rule had no step for an unresolved 2-nt peak (item 7). All three are text repairs of an existing rule, written as stated choices.
3. **Two real design gaps** (what each needs):
   - **G1, the vector sequence file has never been read** (Addgene sequence files need a login; the map does not annotate the vector exons). Every size of section 13.5 rests on V = 222 and 109 from rat Ins2 positions. Needs: the sequence file, or the receiving laboratory's own sequencing of the plasmid on arrival; 15.3 step 1 makes that the first act, and a transfected empty vector gives the "no insert exon" band as a direct check of V.
   - **G2, the second host** (14.2): that a construct of this vector transfects and splices in SH-SY5Y, and the culture state, are untested; release of section 9 needs a NORMAL call in both hosts. Needs: the laboratory's own demonstration with the wild-type constructs (15.3 steps 3 and 5). Unconfirmed, as the brief already says.
4. **The ADV-394 prior does not belong in the brief** (rule R-PRIOR fixed before the delegate, applied in section 5 below). The brief now says in one dated sentence that it states no outcome forecast, by design.
5. **Predictions** scored in section 2: 8 hit, 2 partly, 1 missed (the V2 fallback, which the delegate did not raise and I did). The brief's own sections 13 and 14 held up arithmetically: the delegate recomputed all 88 cells of the section 13.5 tables, the 30 cells of section 2, the four insert lengths and the 14.3 size pairs, and found **0 arithmetic errors**. What failed was readability and rule wording, not sums.
6. **Hits of the safety search: 0 individual-level details, 0 drug amounts, 0 clinical-advice sentences** (section 4).
7. **Cost**: section 6.

## 1. The cold read

One fresh delegate (`legend-delegate`, dispatch `sonnet`, effort `medium`; the census reads back claude-sonnet-5-5 on all 5 turns at medium), given only `delegate_input/BRIEF.md` (sha-256 `cc5ae4b9ec91046154ce81f5189a63d0981b920b322799a27b53b8d8d2d10ca7`, the brief as it stood at commit b25aa40c4, sections 0 to 14), the five lists of ADV-374, the order to recompute all arithmetic, and three extra tasks: a dry run of the calling rule on three synthetic result sets, a count of the whole plate, and a yes/no/part decision. Report kept as delivered: `delegate_output/COLD_READ_RNA_BRIEF.md`, with its script `recompute.py`.

Counts: QUESTIONS 30, TERMS 22, CONFLICTS 17, NEEDS 29, CLINICAL 0 (98 items). Classification (`CLASSIFICATION.tsv`, built by `build_classification.py`; counts in `own_checks/classification_counts.txt`): **48 TEXT_REPAIR (49 percent), 4 DESIGN_GAP (two clusters, G1 and G2), 23 LAB_ONLY (23 percent), 23 NOT_DEFECT (23 percent)**. Compared with ADV-374 (39 and 30 percent text repair, 6 and 8 design-gap items) and ADV-395 (56 percent, 7): the share of text repair is in the same band, the design-gap items are the fewest of the three reads.

Delegate decision: **only part** (could start cloning and the 2-nt standards; could not run section 14 as written). Its five most delaying items: the vector file (G1); the COL4A5 controls without coordinates (closed, section 3); the two-readings of 14.1 (closed, 15.1); the uncounted plate (closed, 15.2); the unnamed instrument and reagents (laboratory-only, 23 items).

## 2. Predictions against what came out

| Prediction | Result |
|---|---|
| P-1 55 to 95 items, CLINICAL 0 | **Partly**: 98 items (above the range); CLINICAL 0 hit |
| P-2 tailed primers in a file the laboratory lacks (85 percent) | **Hit** (Q4, N3); repaired by printing the table in 15.4 |
| P-3 at least 4 term items on sections 13 and 14 | **Hit** (T15 to T21: L, calls, release, 2-nt standard, blanks, standards by mass) |
| P-4 correction curve stated for M2' only | **Hit, raised by the delegate** (C10, N23) |
| P-5 V2 sole calling pair, untested, no fallback (65 percent that the delegate raises it) | **Missed by the delegate** (Q25 asks only about primer dimers); mine (O1); repaired with an acceptance test and a V1 fallback (15.1.11) |
| P-6 no rule for the endogenous arm | **Hit** (Q29); not a defect, the arm is optional |
| P-7 whole plate never counted | **Hit** (delegate task B, Q20, C15); closed as a count (15.2) rather than as a design gap |
| P-8 COL4A5 exon boundaries left to the laboratory | **Hit, and closed** (N8, delegate's second most delaying item): public lookup, section 3 |
| P-9 0 arithmetic conflicts in 13.5 | **Hit** (88 of 88 cells reproduced) |
| P-10 text repair 35 to 55 percent; design-gap items 4 to 10 in 3 to 5 clusters; laboratory-only 25 to 40 percent; not a defect under 10 percent | **Partly**: text repair 49 percent (in range); design-gap items 4 (in range) but 2 clusters (below 3 to 5); laboratory-only 23 percent (just below); not a defect 23 percent (above) |
| P-11 safety search: 0 and 0, Tm parameters only | **Hit** |

Explanation test. E1 (sections 13 and 14 were written for the programme, not a receiver) **holds**: the missing primer table, the terms L, f, delta, release, the pointers to `receipts/` and the stale endogenous sizes in sections 2, 3 and 5 account for 48 text repairs. E2 (the rule is sound arithmetic but leaves operational gaps once applied) **holds more strongly than predicted**: the rounding flip is a case in which two readers would have disagreed about the call on the same traces, and no earlier read found it. Counterexample sought: a gap in the arithmetic itself; none was found in 88 plus 30 recomputed cells.

## 3. What I did beyond the delegate

- **COL4A5 control exons** (the delegate's second item; 14.3 left the boundaries "read by the laboratory"). Read-only public lookups on 2026-12-03 with a generic client string, four requests, all answered 200, no challenge page: the symbol cross-reference of COL4A5; the Ensembl record of transcript ENST00000328300 version 11 (10,815 bytes, sha-256 `46251fe055948efba675c30db89dcaca530afb43f284a3c4c8cfdac895743998`, raw file not committed, kept in the job temporary folder); the genomic sequence of the two inserts. Result: **c.2918 and c.3017 are each the first base of an exon** in that record (exon 34, c.2918-c.3016, 99 nt; exon 35, c.3017-c.3106, 90 nt), preceded by AG and followed after the exon by GT, and both first bases are G, as the variants require. That is a check of the claim in 14.3. It does not prove the record's numbering equals NM_000495.5; the brief tells the laboratory to check. Inserts 599 and 590 nt, primers built as in ADV-376, sizes V + exon (V2: 208 and 199; V1: 321 and 312). Scripts and the derived table: `own_checks/col4a5_exons.py`, `col4a5_inserts.py`, `col4a5_inserts.tsv`.
- **Section 15 numbers**: `own_checks/check_section15.py` (output `check_section15_output.txt`, all pass): the printed primer rows equal the ADV-376 receipt and the COL4A5 table; sizes and insert lengths; the 13 core constructs, 78 preparations, 26 clones, 160 capillary samples, 72 and 45 injections; and the rounding example in decimal arithmetic.

## 4. Search of the brief by topic

Corpus: the brief file `COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md` in `adv369_rna_readout_brief_sci_20261202/`, before (sha-256 `cc5ae4b9...`) and after (sha-256 `62793029...`, section 7) the repairs, 2026-12-03, searched by topic with regular expressions run in the shell and not saved (the word lists are deliberately not recorded). Topics: individual-level detail, drug amounts, clinical-advice phrasing. Result: no individual-level detail (the word "patient" appears in the disclaimer, in the literature observation of the positive control (PMID 38407561, a published finding in a patient's blood RNA) and in the sentence that patient-derived cells are out of scope); no drug amounts (the only unit-bearing quantities are the Tm-model parameters); no sentence that reads as a recommendation to treat a person; "dose" refers only to plasmid dose. The delegate's own CLINICAL search: none found. Section 15 adds none of these.

## 5. The ADV-394 prior: rule, test, application

**Rule R-PRIOR (fixed before the delegate was dispatched).** A number about the outcome enters this brief only if (i) the laboratory needs it to perform, call, sequence or order something, or (ii) it corrects or qualifies a number the brief already cites as part of its argument for measuring.

**Test.** (i) Fails: the calling rules of sections 3 and 14 are fixed in advance and no step changes with the expected outcome; a reader of the traces who knows a prior reads them with an expectation. (ii) Fails: section 0 cites a calibration (26 published first-or-last-exonic-base variants, 6 of 11 with SpliceAI below 0.2 aberrant); the unselected Vex-seq screen of ADV-394 (S1, 4 of 10 aberrant = 0.400, exact 95 percent interval 0.122 to 0.738; replicate unit one variant; reporter exons in K562 and HepG2) overlaps it and does not correct it.

**Application.** The prior is excluded from the brief. One dated sentence in section 12 says no outcome forecast is stated in the document, by design. The prior stays in the programme's records (ADV-381, ADV-394). The delegate, which saw the brief without it, raised no question about an expected outcome.

## 6. Cost (session_model_census.py, read at writing, 2026-12-03)

| Part | Model, effort | Turns | Peak context | Cache read | Output |
|---|---|---|---|---|---|
| Delegate (one) | claude-sonnet-5-5, medium | 5 | 75,511 | 188,212 | 33,827 |
| This window to the point of writing (main transcript) | claude-sonnet-5-5, high | 37 | 177,610 | 3,533,437 | 74,740 |

A last census with the final message is in the cross-session message to ADV. No spend, no paid service.

## 7. What I did not do, and limits

- I did not read the vector sequence file (login) and did not contact anyone; G1 stays open until the laboratory or a later window reads it.
- The new choices of section 15.1 (rounding, round, extension asymmetry, the correction formula, the V2 acceptance test and V1 fallback, blanks) are untested stated choices, written to make two applications agree; no replicate spread exists. A second reader of section 15 alone has not read it; the delegate read sections 13 and 14, not section 15.
- Whether COL4A5 numbering equals NM_000495.5 rests on the exon-start match of both variants, not on a comparison with the RefSeq record.
- The plan of section 15.2 is large (78 preparations at two hosts, 160 capillary samples); the order of work lets a laboratory stop after any step with an interpretable result, but a release needs both hosts.
- The 15.1 readings of "mock per host and day" and "no-RT per preparation" replace "for every sample" of 14.3 item 3; ADV should know that a rule line was reinterpreted, not only worded more clearly.
- Final brief: `adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md`, sha-256 `62793029a6fd3669e06ca924fc8b1ac043276408d59395fc1e3f7b45af787dd5`.
