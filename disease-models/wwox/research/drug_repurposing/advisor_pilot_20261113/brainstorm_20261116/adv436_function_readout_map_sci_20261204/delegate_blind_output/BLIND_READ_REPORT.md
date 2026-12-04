# Blind read report on the WWOX function-readout map (ADV-436)

Scope: only MAP_AS_GIVEN.md and CITED_LINES.md were read. "Line" means CITED_LINES. "NCFL" = NOT CHECKABLE FROM THE GIVEN LINES (not a finding of error).

## (a) Claims against the cited lines

1. **OVERSTATEMENT, answer 1(i) and R3: dn-WOX1 "in trans on the endogenous pool".** Map: "acts in trans on endogenous Tyr33". The line: "dn-WOX1 is known to block the apoptotic function of p53 and prevent phosphorylation of endogenous WOX1 at Tyr33". This is a background statement ("is known to"). The experiment in Fig 4B is a co-transfection with exogenous WOX1ww: "When DU145 cells were cotransfected with WOX1ww and dn-WOX1, C1q-induced apoptosis was lessened". The paper does not show an effect on the endogenous pool, and the map does not say so. The depressor arm acts on a co-expressed tagged WW fragment as well. Fig 4B does not isolate the endogenous pool.
2. **OVERSTATEMENT, R3: "about 100 cells per panel".** The legend says: "Approximately 100 cells were examined at the end of time-lapse microscopy. A representative data set is shown from 5 experiments." It does not say "per panel", and it gives no per-arm count. The audit says "No per-arm count". The legend also says "significantly reduced" (4B) with no statistic. The map notes "no statistic" but not that the legend's word "significantly" is untested.
3. **OVERSTATEMENT, answer 1(ii) and 4: R4 "graded".** The line says the single-point panel has defined amounts, and "Dose-response panel: no masses stated anywhere" and that is "the panel the per-molecule question needs". The only numbers held are "repo-held ratios", WT 1.00→0.07 against L404A 0.96. These are not a graded series with stated amounts. "Graded" is supported only in a weak sense (a ratio).
4. **WORDING / possible ERROR, R4 "WT 1.00 to 0.07".** The line gives "WT 1.00→0.07" for A1 and, separately, "WWOXtide 388-407 … active at 1 mM → 0.07" for A4. The same 0.07 appears twice. The map does not say what 1.00 normalises to. 1.00 is probably the no-inhibitor baseline, not WT. The map presents it as a "dynamic range reported". It is repository-held and its panel is not located, and the map admits this in section 7. The conflation risk with A4 is not flagged.
5. **OVERSTATEMENT, R6 "Y293F (SDR-dead)", section 4 "SDR-dead product".** The lines say Y293F is "a designed, conservative, catalysis-abolishing substitution". They also say it "measures no protein level, stability or localisation", and A7 says the triad mutants have "no data shown". No assay shows catalytic loss. A5/R8 shows no allele was ever tested. "SDR-dead" is an assumption. "SDR-mutant retains WW1" is what the line supports.
6. **OVERSTATEMENT, R1/R6 "SDR fragment does not bind BRCA1" as a negative control.** The line says the GST-SDR fragment "does not contain either WW domain", so non-binding is expected by construction. It is not a control for SDR-specific effects.
7. **OVERSTATEMENT / internal tension, section 4 and the third build item: R5 as "an SDR-span missense loses binding at normal abundance".** The lines say: "the paper never names the domain (SDR … zero occurrences)", POLE4's binding site is "unmapped", and "placing P252/P282 in the SDR span is arithmetic performed here". The map's R5 row says "unmapped", but section 4 treats SDR-span as fact.
8. **GAP, R8.** The map says "no dead-triad control named, no purified enzyme … never replicated … looks like crude-extract background". The lines support "crude extract, wild-type, no disease allele" on the abstract only. They say "body unread by anyone". Absence of a control in an abstract does not show absence in the paper. "Never replicated", "no PMC deposit" and "background" are NCFL. "Km values reported in the abstract" is NCFL; the lines say the paper reports "Km values" without saying where.
9. **GAP, R4 and E2 "lysate format".** The lines say: "Normalisation to folded monomer is unreachable in a cell; on a recombinant preparation it is a day of analytical SEC and nanoDSF". Normalisation to total or clarified-soluble protein is "yes, today". The map proposes an immunopurified or lysate format and a "per molecule" denominator. A total-tag-A denominator does not separate folded from misfolded tag A. This matters most for a co-expressed variant that may co-aggregate. A lysate also carries other kinases and phosphatases. None of this is in the map.
10. **WORDING, section numbering.** The map has sections 0, 1, 3, 4, 5, 6, 7, 8 and no section 2. Section 0 refers to "answer 1".
11. **Supported by the lines (for the record):**
    - R3: abstract "blocked" against body "lessened". Y33R absent from the DNA-ladder figure. No expression control for Y33R. Backbone unresolved. EGFP-only control. "5 experiments".
    - R4: L404A "binds nothing", five orthogonal readouts, A3 disqualified for misfolded protein.
    - R5: Fig 5F, HEK293T, P282A against P252A, UV, unmapped site.
    - R7: P282A and P252A, CAL-62, BCPAP, nude mouse, abundance confound, "cancer-assay-dead is not neurologically null".
    - R11: lectin n=30, preprint, microscopy. TCF reporter has no allele run, "destroys the cell".
    - R9 LAMP1, CC-1 dye.
12. **NCFL:**
    - R1: 36828035 content, P47T, "human fibroblasts and mouse brain", residues 16-50.
    - R2: whole row (PMID 32185845).
    - R3: other abstracts (12514174 etc.), "neuroblastoma", "prostate".
    - R5: "empty vector" control.
    - R6: W44F/P47A names.
    - R9: "mistargeted and degraded score the same".
    - R10: whole row (42397075, 0.075 to 0.003 Hz, organoid numbers).
    - R12: whole row.
    - Section 0 and section 5 search results.
    - Section 6: "Y33R acting upstream".
    - Section 4: P47T "sequestration not expected / co-aggregation route".
    - Section 4: G372R "product scarce or masked".
    - Q230P "fraction unstated" (the lines give "protein not detected in fibroblasts", DL-MECH-029).

## (b) Numbers and their labels

| Number | Labelled by figure, species, replicate unit? |
|---|---|
| "about 100 cells", "5 experiments" (R3) | Fig 4B/C named, species human (DU145) given, unit "cells", "experiments". Not per panel or per arm. The five experiments are not an n: one is "representative". |
| WT 1.00→0.07, L404A 0.96 (R4) | Panel not located. Species not stated (recombinant). Replicate n.s. The map says so, which is honest, but it is placed in the "dynamic range reported" column. The 0.07 duplicates A4. |
| 0.075 to ~0.003 Hz, organoids "6 and 8" (R10) | NCFL. Fig 6 has no panel letter. Which arm has 6 and which 8 is not stated, and neither is the number of lines or batches. Direction (replacement lowers the rate?) is unclear. Organoids are probably pseudo-replicates from one line. |
| n = 30 cells (R11) | Preprint, microscopy. Species not stated; unit "cells". |
| 1.00 to 0.07 "titration" | Not stated whether it is a dose series or one point. |
| M = 0.80 (section 8) | Defined only "in the brief", not in the map. Not labelled as ratio, direction or unit. |
| "at least four independent runs" (section 8) | "Independent" is undefined (transfections, lysates, gels?). |
| Section 5: 9, 18, 26 records, 717, 5,085 | Counts of PubMed hits. Not checkable. |

## (c) Comparators

1. In cis versus in trans is largely well separated: R3 Y33R "in cis", dn-WOX1 "in trans", R4 "in cis", R1/R2 never in trans. Exceptions follow.
2. Item 1 above: dn-WOX1 is called "in trans on the endogenous pool". The experiment is a co-transfection with a tagged exogenous WW fragment.
3. The map's comparator is "per molecule of the wild-type copy", but its denominator is "tag A" (total immunopurified). It is then called "per molecule". See item 9.
4. Section 8: "tag A plus a dead control". A dead control is an in-cis item (L404A is dead alone). Putting it with tag A in the same lysate changes what it controls. It is then required to be "lower than tag A alone in the same gel". If the dead control is co-expressed and tag A is purified, it is unclear what is "lower". The step mixes an in-cis comparator (dead alone) with an in-trans design (dead plus tag A).
5. R10 organoids have no vector-matched WT arm. The map says so, so no comparator is claimed.
6. R6 and R7 compare to "empty vector". That is a null-allele comparator and not a wild-type-interference comparator. The map does not call this out for P282A "indistinguishable from empty vector".

## (d) Depth labels

1. The "HELD-Q (full text read in an earlier session)" label on R4 is accurate for the qualitative sentence ("I read myself") and for criteria 1-3. The numbers are "repo-held", not read. The map notes this once, in the row and in section 7. The label does not carry it.
2. R3 "HELD-Q (full-text audit)" is accurate, since the audit quotes the body verbatim.
3. R8 "ABS only" is accurate. But the Failures column states things (no dead-triad control, no purified enzyme) as facts about the paper when they are facts about the abstract.
4. R7, R9 and R11 "HELD-Q" cannot be checked beyond a few lines (row 6 and A8-A10). Row 5 of the matrix says localisation of a disease allele is unmeasured "in both papers", not field-wide. R9's "none run on a disease allele" is wider than the line.
5. "No full text was opened in this window" plus "HELD-Q" is honest. The risk is that the Answer-first section (1) states conclusions about rows whose bodies this window did not read (R1 P47T datum "not located" is the map's own admission).

## (e) Validation rule (section 8)

1. **Not executable as written:** M = 0.80 is defined only "in the brief". The rule does not say whether "lowers … by more than M" means a ratio below 0.80, a difference above 0.20, or something else. It also does not say whether M is applied to the mean of four runs or to every run.
2. **GO can be reached without discriminating.** GO is worded as absence of loss ("no loss of partner engagement … at the ratios tested"). A null result at an unspecified ratio, with n >= 4 and no power statement, is the default outcome of an insensitive assay.
3. **Qualification does not require a real variant-like depressor.** A "constructed trans depressor (a WW1-intact competitor or partner decoy)" shows only that the readout responds to competition. It does not show that a missense variant could interfere by co-assembly, co-aggregation or sequestration. Passing qualification then supports a GO for variants whose interference mechanism the readout was never shown to detect. The map itself says (point 4 in section 1) that no published trans depressor is quantified.
4. **Ratios are not specified.** The rule does not say what variant-to-tag-A expression ratio is tested, how it is verified (the lines stress that mutants without a matched-expression control are uninterpretable: "the mutant did not kill" and "the mutant was not there" cannot be told apart), or how tag A's total amount is held constant. Without this, a GO at "the ratios tested" cannot be read.
5. **E1 cannot discriminate SDR classes.** The map says so ("a WW1-competent, SDR-dead product passes"). Then GO "on E1 (and E2)" is the rule's own wording, and E2 (R4 in lysate) has never been built and has no depressor design stated. Whether E2 can be qualified is the unresolved step. A GO on E1 alone would be a GO that does not discriminate for G372R/Q230P.
6. **Q230P is excluded from function readouts** and gets "Tier 1 only". So a GO covers P47T and G372R at most. The rule does not say that a GO is class-specific.
7. The "list of failed constructs: brief O7" depends on a file not given.
8. The depressor and dead-control comparisons are done "in the same gel", but the rule gives no way to compare across gels.

## (f) Does "no readout meets the in-trans, per-molecule comparator" follow from the rows?

1. Row by row it follows only as "not found in what was read". Each row fails at least one named element: R3 not per molecule and not graded; R4 in cis only; R1/R2 "in trans never reported"; R5/R7 no depressor; R8 no allele. That is consistent with the lines for R3, R4, R5, R7, R8, R11.
2. It is an absence claim with weak support. Rows R1, R2, R10 and R12 are NCFL. The searches are abstract-level and some are invalid (the map says so). Preprints, theses and supplements were not searched. "Never reported" for R1 and R2 rests on "not located in a body read".
3. Section 1 states it as a fact ("No readout meets…"). Section 5 states it hedged ("not found after"). The headline should carry the hedge.
4. R4 may in fact meet the per-molecule half on a recombinant preparation (the lines call it "a day of analytical SEC and nanoDSF"). It fails only the in-trans half. The headline joins both halves. A reader could take R4 as failing both.

## (g) Treatment guidance, doses, individual-level detail

1. The map contains no dose, concentration or amount of any drug, vector or plasmid. The "no dose" statement holds for the map text. The cited lines do contain such values (CQ 40 µM, NH4Cl 250 µM, WWOXtide 1 mM, 0.3 µg, 30 ng, C1q 1 µg/ml). The map does not reproduce them.
2. "Replacement-reach claim" and "replacement" (R10, section 8) read as programme language, not treatment guidance. Section 1 states "Nothing here is a treatment statement". WORDING: "replacement-reach" could be misread as a therapeutic claim and could be reworded as "gene-replacement hypothesis".
3. Individual-level detail: none found. The named alleles (P47T, G372R, Q230P) are published variants. "Q230P (no protein detected, fraction unstated)" and "G372R-homozygous organoids" are described as published findings. If the Q230P datum comes from a specific donor or the reference individual, it should be stated as class-level. This is unknown from the given lines (the lines refer to "donor-derived cells").

## Overall verdict: ACCEPT WITH CHANGES

The map's rows are mostly faithful to the cited lines. Its caveats are honest and well placed. Its conclusions rest on three weaknesses.

## Three most serious points

1. **The validation rule can return GO without discriminating** (items e.2 to e.5). GO is a null result at undefined ratios. Qualification uses a constructed competitor, not a variant-like interference mechanism. M = 0.80 is undefined in the map. E2 has no built reagent or depressor. Specify ratios, expression-matching, power and the definition of M inside the map, or the GO must be removed.
2. **The "per molecule" claim is not supported by the denominator** (a.9, c.3). The lines say folded-monomer normalisation is unreachable in a cell and reachable only on a recombinant prep. A lysate or immunopurified readout divides by total tag A. State that, or define the comparator as "per total tag A".
3. **Several row-level labels outrun the lines** (a.1, a.3, a.5, a.7). These are: dn-WOX1 "in trans on the endogenous pool" (background statement only); R4 "graded" (the dose-response panel has no masses and the ratios are repo-held, with 0.07 duplicated in A4); Y293F "SDR-dead" (no catalytic assay exists); P282A as "SDR-span" (domain never named, site unmapped). Add to this that R1, R2, R10 and R12 could not be checked at all.
