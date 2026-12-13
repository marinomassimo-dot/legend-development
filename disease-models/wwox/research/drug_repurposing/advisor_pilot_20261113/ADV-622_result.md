# ADV-622 — Smallest decision design for the NMD question: stop-codon route against splice route

**Window:** SCI, bounded, started by ADV (operator order: the science team must not sit idle). **Date:** 2026-12-13.
**Branch:** `task/sci-adv622`. Public sources only. The unit is the independent family; no individual-level data of any real person. Nothing here is medical advice; no drug, dose, regimen, concentration, reagent or bench step appears. No contact with anyone is made or proposed; whether a design justifies a laboratory contact stays with the operator under the Foundation bar (RP-062). Labels: **[WWOX datum]**, **[other model]**, **[hypothesis]**, **[A]** = assumption proposed here (UNCONFIRMED), **[C]** = computed here.

---

## 0 · Prediction and decision rule — FIXED 2026-12-13 BEFORE the remaining lookups and before any table was computed

*(Committed on its own. Disclosure of what had been read first: `decisive_package_adv606_20261208_sci/PACKAGE.md` (format); `ADV-616_result.md` and `ADV-619_result.md` in full, including the dated ADV correction; `ADV-617_result.md` and `ADV-620_result.md` by targeted search only (c.606-1G>A lines; headings); the RP-062 and RP-064 rows; the heads of `analysis/wwox_nmd_assay_census_20260922.md`, `analysis/nmd_adjudication_reference_allele_20260922.md`, `analysis/splice_allele_rna_evidence_20260922.md` and `research/HUMAN_ACTION_GENOA_TX001.md`; a content grep for NMD in the retier and claim_audit folders, which matched only NMDA. Not yet done: a fresh PubMed check for NMD work on WWOX since 2026-09, and any reach table.)*

**Fixed vocabulary.** *Allele call* for one allele = the agreement of two independent families (§3 of the design). *Reach* is always counted in independent families on the ADV-619 enlarged denominator (56 LoF/LoF families), with the ADV-616 denominator (42) beside it. A *supported* family is one whose allele has a call RETAINED. An *open* family is one with no measurement; open is not reachable.

**Thresholds fixed in advance [A], to be changed only by the laboratory before enrolment, never after.** For a family line, level L = the target transcript, normalised to an NMD-insensitive reference, as a fraction of the matched wild-type controls in the same condition; block effect B = L(blocked) / L(intact).
- **RETAINED:** L(intact) at least 0.50 and B at most 1.5.
- **DEGRADED:** L(intact) at most 0.25; subtype D1 (NMD-dependent) if B at least 2.0, subtype D2 (low and not rescued by the block) if B below 2.0.
- **UNINTERPRETABLE:** any validity gate fails (positive-control NMD target does not rise; NMD-insensitive control moves more than 1.25-fold; wild-type controls differ by more than 2-fold between the highest and lowest; control signal not clearly above the assay blank; genotype of the material not verified; measured species not identified; fewer than 3 independent preparations), or L between 0.25 and 0.50, or two families of one allele disagree.

**Decision logic fixed in advance.**
1. Stop-route consequence per allele: RETAINED keeps its families as supported; DEGRADED (D1 or D2) removes them from the stop route's core (they stay in the denominator of the stop class, never leave the 56); UNINTERPRETABLE leaves them open. After any result the 9 families of the other nonsense alleles (19 minus 10) stay open by the position rule only.
2. Route order rule: the route with at least 1.5 times more supported families goes first; below that ratio the routes tie and the tie goes to the splice route, because the reference genotype class carries a splice allele and no stop allele (ADV-616 §11).
3. An allele is tested only if its result can change the order of the routes.

**Stop rule of the task.** If the design cannot be stated without bench-level steps, stop at the decision level and list what was left out.

**Predictions.**
1. The duplicate check finds no earlier design that states a threshold, an independent-unit rule and a denominator consequence for these three alleles; it finds the TX001 bench packet (a different allele, with steps), the NMD census (zero assays) and the splice-evidence stress test. Probability 90%.
2. A fresh PubMed check finds no NMD-perturbation assay on any WWOX allele since September 2026. Probability 85%.
3. No public patient-derived material for the three alleles is identifiable from public text. Probability 85%.
4. The design can be stated at decision level without bench steps. Probability 80%.
5. The smallest design is two alleles (c.790C>T and c.606-1G>A), two independent families each, three unrelated controls: 7 lines; the full design adds c.160C>T: 9 lines.
6. The result of the stage with c.790C>T and c.606-1G>A changes the order of the routes in most of its nine outcome pairs (at least 5 of 9).

**What each outcome changes.** Prediction 4 true → the design below stands as the decision-level document. Prediction 6 true → the two-allele stage is the smallest design that matters; false → the design is not worth a laboratory's time and the file says so.

---

*Everything below is written after the lookups and the computation. Section 0 is unchanged from the dated commit.*
