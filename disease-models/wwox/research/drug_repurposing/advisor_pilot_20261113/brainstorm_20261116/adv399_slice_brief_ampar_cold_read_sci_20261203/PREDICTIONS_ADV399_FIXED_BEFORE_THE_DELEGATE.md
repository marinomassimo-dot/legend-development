# ADV-399: predictions fixed before the delegate is dispatched (SCI, 2026-12-03)

Written after I read the slice brief and the AMPAR addendum once each, and before any delegate output exists. Method: the ADV-374 / ADV-395 pattern (one fresh delegate sees only the document). Hypothesis level; not medical advice; reference genotype class only; no drug amount anywhere.

## Two explanations, observable and counterexample

- **E1, the two documents were each written under a control that works and the cold-read classes are mostly closed.** ADV-374 gave the brief its glossary and reading note; ADV-377 added quoted definitions (section 2.0) and a budget (section 10). Predicted observable: text-repair share at or below the ADV-395 value (56 percent) and no new undefined-term class beyond the AMPAR vocabulary; design gaps at most 4. Counterexample: an internal number or definition conflict inside the brief proper (sections 1 to 10) that the delegate finds.
- **E2, the addendum was written as a patch on the old brief, so the seam is the defect: it keeps names and numbers that ADV-377 retired from the brief, and its arithmetic uses a different convention from the brief.** Predicted observable: at least 3 items that sit at the seam (a symbol or term the addendum uses that the brief no longer defines; a section number that points at the wrong place; a count that disagrees between the two documents), and at least 1 design gap specific to the verified-block criterion g at least 0.9 (how it is measured and by what, in which slice, and at what tolerance). Counterexample: the delegate reads the addendum as consistent with the brief, with no seam item.
- Both can hold: I expect E1 for the brief proper and E2 for the addendum.

## What I noticed in my own single reading (recorded before the delegate; scored later as found-by-me or found-by-both)

| Id | Candidate item |
|---|---|
| O-1 | The addendum defines f as "the fraction of the late NMDAR recurrence charge removed (brief, reading note)". The brief's reading note no longer defines f (ADV-377 replaced it by the block share B and renamed the readout "delayed-response amplitude"). Terms "late-recurrence charge" and "f" survive only in the addendum. |
| O-2 | Mg: the brief (pitfall 1) says the published bursts occur in 1.3 mM Mg ACSF; the addendum (pitfall 4) says the recording Mg of the paper is not stated and 1.3 mM is the incubation bath. |
| O-3 | The addendum's animal counts use 11 as "knockout slices to cut" in the unclustered case (11 animals; 19 animals; 26 to 32; 44; 57), but 11 is the number of bursting slices in the brief, which needs 13 slices cut at 36 of 42 bursting. The clustered case in the same section does convert (13 bursting becomes 16 to cut). The brief's own four-arm figure is 30 to 44 animals; the addendum's "from 26" does not match it. |
| O-4 | g is defined as the fraction of the fast evoked excitatory synaptic current removed (EPSC or fEPSP slope) in section 1 and as "fast evoked excitatory charge removed" in section 4: three different metrics. |
| O-5 | The verified-block criterion has no stated upper bound or tolerance ("at least 0.9"), is to be measured in "the same slice or same-protocol cells" (in a slice recorded by field electrode the EPSC route and the slope route are different measurements), and the "mEPSC removed in step" is not defined. |
| O-6 | Section references in the addendum ("brief section 3", "sections 4.4 and 4.5", "section 2.2") point to a brief whose pitfalls are items of section 4, not sub-sections. |
| O-7 | Unnamed tools: the "2,3-benzodiazepine tool", the "competitive AMPA/kainate antagonist", the "release-reducing manipulation" are to be chosen by the laboratory; the addendum's order-in-the-slice row mixes "one level per slice" with "wash the AMPAR arm last". |
| O-8 | Citation gaps: "Banke et al." (brief pitfall 4) has no PMID; "Brito da Silva 2022" and "Digby 2017" appear in the addendum with identifiers only in part. |

## Predictions

| Id | Prediction |
|---|---|
| P-1 | Delegate lists 55 to 85 items over QUESTIONS, TERMS, CONFLICTS, NEEDS (about 9,650 words, two documents); CLINICAL 0 or, at most, 1 (the word "clinical-class" for perampanel read as a recommendation: I expect it to be flagged as a term, not as advice). |
| P-2 | At least 3 seam items (E2); at least 2 of O-1, O-2, O-3 raised by the delegate (I give O-1 about 70 percent, O-2 about 40 percent, O-3 about 30 percent: a count check requires recomputation, which I will tell the delegate to do). |
| P-3 | At least 1 design-gap item on the g criterion (O-4 or O-5), raised by the delegate; the stated "g at least 0.9 cannot be checked as written" appears as an explicit item. |
| P-4 | Overall classification: text-repair share 40 to 60 percent; design gaps 4 to 8 items (3 to 5 distinct gaps); laboratory-only 25 to 40 percent; not-a-defect 0 to 5 percent. |
| P-5 | Laboratory-only items include: choice of the AMPAR NAM compound and class tools, gramicidin perforation, PV/SST reporter lines, stimulator and field set-up, EPSC/fEPSP route, slice yield per animal. |
| P-6 | Safety search of the two documents by topic (individual-level detail, drug amounts, clinical-advice phrasing): 0 hits of the first two kinds. The only amount-like numbers are bath compositions (mM of Mg, Ca, K, KCl in the pipette) and a recording temperature, which are recording conditions, not drug amounts. |
| P-7 | The delegate's classification of the brief as "could we start without a call": no for the AMPAR arm and the whole-cell arms; yes for the vehicle, complete-block and graded competitive-antagonist arm (Stage 1 of brief section 10.3). |
| P-8 | After repairs, no design gap is closed by text; every gap listed has a stated "what it needs" (pilot, a laboratory choice, a funder decision, or a computation I run in own_checks). |
