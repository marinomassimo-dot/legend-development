# Changed-lines list, brief v1.1 to v1.2 (lines of v1.2 are the ones to read)
Each block gives the v1.2 line numbers and text of what changed, and the v1.1 text it replaced. Lines not listed are unchanged. This list is the whole diff; nothing else is claimed to be unchanged beyond that.

## Block 1: v1.2 lines 1-1 (replace)
**v1.1 text:**
> # Measurement brief: does a patient-class WWOX variant protein lower the amount, solubility or function of an added wild-type WWOX copy in a WWOX-deficient human cell line? (Interference test, first measurement)

**v1.2 text:**
> [L1] # Measurement brief: does a patient-class WWOX variant protein lower the amount, the solubility or the partner engagement of an added wild-type WWOX copy in a WWOX-deficient human cell line? (Interference test, first measurement)

## Block 2: v1.2 lines 3-3 (replace)
**v1.1 text:**
> Hypothesis level. **This work addresses a mechanism and measurement question in cultured cells. It gives no treatment guidance, no statement about any person, and no judgement about any therapy in a patient.** Nothing here is medical advice; it supports discussion with a treating clinical team and never replaces one. It concerns a class of gene variants (a reference genotype class) and carries no individual-level information. **No amount, concentration, titre or schedule of any plasmid, vector or compound is given anywhere in this document**: constructs appear only as ratios of the two species actually measured in the cells; every absolute choice belongs to the executing laboratory (Section 12). Date of this text: 2026-12-04. A design brief: no experiment has been run and no result of this design exists. **Version 1.1** (version 1 repaired after a cold read by a reader who had only version 1; the changes are in Section 15). Two files travel with this brief: `design_table_adv431_standalone.py` and its output `design_table_adv431.txt` (every number of Section 8 is also stated in the text, so the brief can be read without them), and the one-page **order sheet** (Section 11).

**v1.2 text:**
> [L3] Hypothesis level. **This work addresses a mechanism and measurement question in cultured cells. It gives no treatment guidance, no statement about any person, and no judgement about any therapy in a patient.** Nothing here is medical advice; it supports discussion with a treating clinical team and never replaces one. It concerns a class of gene variants (a reference genotype class) and carries no individual-level information. **No amount, concentration, titre or schedule of any plasmid, vector or compound is given anywhere in this document**: constructs appear only as ratios of the two species actually measured in the cells; every absolute choice belongs to the executing laboratory (Section 12). Date of this text: 2026-12-04. A design brief: no experiment has been run and no result of this design exists. **Version 1.2** (version 1.1 repaired after a second cold read, ADV-449; the changes are in Section 15; version 1.1 is kept unedited beside it). Files that travel with this brief: `design_table_adv431_standalone.py` and its output `design_table_adv431.txt` (the version 1.1 receipt: its k grid skips 7 and its Table 2b counts 20 rows, so where it differs from Section 8 below, Section 8 governs), and `delta_counts_adv452.py` with its output (the version 1.2 counts: grid k = 3 to 8 including 7, 35 rows); every number of Section 8 is also stated in the text, so the brief can be read without them. The **order sheet** (Section 11) is the five-item list printed there, not a separate file.

## Block 3: v1.2 lines 7-7 (replace)
**v1.1 text:**
> A group of rare, severe, early-onset brain disorders of children is caused by changes in a gene called *WWOX*. In some children the gene is deleted and no protein is made; in others one letter of the protein is changed (a **missense** variant) and some protein may still be made. One strategy under study in laboratories is to add a normal (wild-type) copy of the gene to the cells. On paper it applies whatever the child's variant, **but it assumes that a protein made from the child's own variant does not get in the way of the added normal copy**. Nobody has tested this assumption for WWOX (Section 3). Take a human cell line that has no WWOX, make a wild-type WWOX protein in it and add beside it, in graded ratios, the protein of one of three variants that differ in how much protein the cell is thought to make (Section 3). Then ask of the **wild-type** protein, and of it only: is the amount lower, is more of it stuck in the insoluble part of the cell, does it physically associate with the variant, and does each wild-type molecule still do its job, compared with wild type made beside an empty vector? The answer is judged against a **margin fixed before any variant is measured**, with controls that show the assay can see a loss of that size and, if a construct can be found that depresses the same readout, can see interference. The purpose is to decide, cheaply and before any animal work, **between three explanations the data can partly separate**: the variant protein is inert towards the added copy; it interferes with it (by physical association, or by another variant-specific route that this design cannot tell from association); or any inactive full-length WWOX, or any large protein load, interferes without regard to the variant (Section 3). Zero animals are involved. On the searches of Section 13 no published test of this kind in WWOX was found, so a result would be new relative to those searches.

**v1.2 text:**
> [L7] A group of rare, severe, early-onset brain disorders of children is caused by changes in a gene called *WWOX*. In some children the gene is deleted and no protein is made; in others one letter of the protein is changed (a **missense** variant) and some protein may still be made. One strategy under study in laboratories is to add a normal (wild-type) copy of the gene to the cells. On paper it applies whatever the child's variant, **but it assumes that a protein made from the child's own variant does not get in the way of the added normal copy**. Nobody has tested this assumption for WWOX (Section 3). Take a human cell line that has no WWOX, make a wild-type WWOX protein in it and add beside it, in graded ratios, the protein of one of three variants that differ in how much protein the cell is thought to make (Section 3). Then ask of the **wild-type** protein, and of it only: is the amount lower, is more of it stuck in the insoluble part of the cell, does it physically associate with the variant, and does each wild-type molecule still engage its WW1 partner (partner engagement per total tag A), compared with wild type made beside an empty vector? The answer is judged against a **margin fixed before any variant is measured**, with controls that show the assay can see a loss of that size and, if a construct can be found that depresses the same readout, can see interference. The purpose is to decide, cheaply and before any animal work, **between three explanations the data can partly separate**: the variant protein is inert towards the added copy; it interferes with it (by physical association, or by another variant-specific route that this design cannot tell from association); or any inactive full-length WWOX, or any large protein load, interferes without regard to the variant (Section 3). Zero animals are involved. On the searches of Section 13 no published test of this kind in WWOX was found, so a result would be new relative to those searches.

## Block 4: v1.2 lines 16-16 (replace)
**v1.1 text:**
> - **Ratio (variant : wild type)**: the molar amount of variant species divided by that of added wild-type species **as read from the tags in the lysate of each well**, not the plasmid proportion. **Nominal ratios** are 1:8, 1:2, 1:1 and 3:1; a well belongs to a nominal ratio when its measured ratio is within a factor of 1.5 of it (a convention, UNCONFIRMED); a well outside that is reported, re-run, and never placed in a bin.

**v1.2 text:**
> [L16] - **Ratio (variant : wild type)**: the molar amount of variant species divided by that of added wild-type species **as read from the tags in the lysate of each well**, not the plasmid proportion. **Nominal ratios** are 1:8, 1:2, 1:1 and 3:1; a well belongs to a nominal ratio when its measured ratio is within a factor of 1.4 of it (a convention, UNCONFIRMED; the four bins, 0.089 to 0.175, 0.357 to 0.700, 0.714 to 1.400 and 2.143 to 4.200, do not overlap, whereas a factor of 1.5 would make the 1:2 and 1:1 bins overlap); a well outside that is reported, re-run, and never placed in a bin.

## Block 5: v1.2 lines 19-19 (replace)
**v1.1 text:**
> - **Per-molecule function**: the signal of a wild-type-dependent functional readout (Section 5.2) divided by the amount of wild-type species in the same well. **Un-normalised function**: the same signal not divided.

**v1.2 text:**
> [L19] - **Per-molecule partner engagement** (Tier 2): the signal of a wild-type-dependent partner-engagement readout (Section 5.2) divided by the total amount of tag A (the added wild-type species, whole-well lysate) in the same well. **Un-normalised engagement**: the same signal not divided. This brief uses no wider word for what Tier 2 reads: it is not a measure of the SDR domain's enzyme-like activity or of any function in a cell.

## Block 6: v1.2 lines 22-22 (replace)
**v1.1 text:**
> - **Labels** (one scale, mutually exclusive; computed per allele, per nominal ratio, per statement, per readout domain, from the geometric mean over runs of the within-run ratio of the variant arm to R and the one-sided 95 percent t bound with k − 1 degrees of freedom):

**v1.2 text:**
> [L22] - **Labels** (one scale, mutually exclusive; computed per allele, per nominal ratio, per statement, per readout domain, from the geometric mean over runs of the within-run ratio of the variant arm to R and the one-sided 95 percent t bound with k − 1 degrees of freedom; for Q2, a difference of shares on the linear scale, from the arithmetic mean over runs of the within-run difference and its one-sided 95 percent t bound):

## Block 7: v1.2 lines 27-27 (insert)

**v1.2 text:**
> [L27] - **Reading warning (labels).** These are words of this brief only. **EQUIVALENT** is one-sided (non-inferiority): a wild-type signal above R is also EQUIVALENT. **ADVERSE** and **SIGNAL** are not safety terms (no adverse event, no safety signal): ADVERSE labels a shortfall beyond the margin (a rise, for Q2), SIGNAL a single unrepeated one.

## Block 8: v1.2 lines 29-30 (replace)
**v1.1 text:**
> - **Programme words, defined once.** **The programme**: the group that wrote this brief and funds the work; **held**: recorded in its files from a source's printed text, not re-measured. **The replacement line**: the programme's working strategy of adding a wild-type copy; its **reach**: the set of variant classes for which the programme says the strategy applies; to **re-code** the reach: to write a dated line in the programme's own matrix changing the entry for a class; **consumers**: the programme's later documents that cite the reach; the **replacement brief set**: the programme's other collaborator briefs on this strategy. **GO** (in this document): the programme writes a dated line extending a claim; **NO-GO**: it writes a dated line narrowing or withholding one; both are statements about the programme's own claims, never about a person. **Monitor**: a readout carried into later preparations of that class. **Exit status of a culture**: how each culture ended (harvested on schedule, lost to contamination, discarded, with the reason). **Ledger entries `-05` and `-07`**: the programme's experiment ledger entries for a function readout that needs the SDR domain and for this experiment.
> - **Origin tags** (Sections 3 and 13): [E:S#] a **published source** states it; [H:S#] the **programme's own held record** states it (not a published source; it can be wrong or circular); [P:S#] a source states part and the rest is inference; [N] this brief's inference with no source. **Depth labels**: BODY (text and figures read), ABSTRACT, HELD-ANALYSIS (read only through the programme's earlier analysis), HELD (the programme's own record). **UNCONFIRMED** marks a statement only the laboratory can settle, or one the programme has not verified.

**v1.2 text:**
> [L29] - **Programme words, defined once.** **The programme**: the group that wrote this brief (this document states no funding, contractual or timetable term); **held**: recorded in its files from a source's printed text, not re-measured. **The replacement line**: the programme's working strategy of adding a wild-type copy; its **reach**: the set of variant classes for which the programme says the strategy applies; to **re-code** the reach: to write a dated line in the programme's own matrix changing the entry for a class; **consumers**: the programme's later documents that cite the reach; the **replacement brief set**: the programme's other collaborator briefs on this strategy. **GO** (in this document): the programme writes a dated line extending a claim; **NO-GO**: it writes a dated line narrowing or withholding one; both are statements about the programme's own claims, never about a person. **Monitor**: a readout carried into later preparations of that class. **Exit status of a culture**: how each culture ended (harvested on schedule, lost to contamination, discarded, with the reason). **Ledger entries `-05` and `-07`**: the programme's experiment ledger entries for a function readout that needs the SDR domain and for this experiment.
> [L30] - **Origin tags** (Sections 3 and 13): [E:S#] a **published source** states it; [H:S#] the **programme's own held record** states it (not a published source; it can be wrong or circular); [P:S#] a source states part and the rest is inference; [INF] this brief's inference with no source. **Depth labels**: BODY (text and figures read), ABSTRACT, HELD-ANALYSIS (read only through the programme's earlier analysis), HELD (the programme's own record). **UNCONFIRMED** marks a statement only the laboratory can settle, or one the programme has not verified.

## Block 9: v1.2 lines 52-54 (replace)
**v1.1 text:**
> | **I, interference, variant-specific** [N; precedented only in other proteins] | The variant binds, traps or drags the added wild type, or acts on it by some other route that only the variant has (this design cannot tell association from other variant-specific routes; a positive pull-down, Q5, supports association) | wild-type amount or soluble share falls, or pellet share rises, as the ratio rises, **with D and U unaffected**; strongest where the variant aggregates | EQUIVALENT at every ratio for every statement, with V3a and V3b passed |
> | **N, inert** [N] | The variant does not engage the added copy | amount, solubility and per-molecule function equal to R within M at every ratio | CONFIRMED ADVERSE at an in-band ratio (Section 9) |
> | **C, non-specific competition or load** [N] | Any extra inactive full-length WWOX, or any large extra protein load, takes something both need (a partner, a modifying enzyme, a chaperone) | the same fall with the catalytic-dead construct D and/or the unrelated load protein U; function may fall without an amount change | no fall with D and U while a variant arm falls (that is I) |

**v1.2 text:**
> [L52] | **INTERFERENCE** (variant-specific) [INF; precedented only in other proteins] | The variant binds, traps or drags the added wild type, or acts on it by some other route that only the variant has (this design cannot tell association from other variant-specific routes; a positive pull-down, Q5, supports association) | wild-type amount or soluble share falls, or pellet share rises, as the ratio rises, **with D and U unaffected**; strongest where the variant aggregates | EQUIVALENT at every ratio for every statement, with V3a and V3b passed |
> [L53] | **INERT** [INF] | The variant does not engage the added copy | amount, solubility and per-molecule partner engagement equal to R within M at every ratio | CONFIRMED ADVERSE at an in-band ratio (Section 9) |
> [L54] | **COMPETITION** (non-specific competition or load) [INF] | Any extra inactive full-length WWOX, or any large extra protein load, takes something both need (a partner, a modifying enzyme, a chaperone) | the same fall with the catalytic-dead construct D and/or the unrelated load protein U; partner engagement may fall without an amount change | no fall with D and U while a variant arm falls (that is INTERFERENCE) |

## Block 10: v1.2 lines 56-56 (replace)
**v1.1 text:**
> **Which readout discriminates which, and which is only investigated.** Wild-type amount, solubility and pellet share against ratio (Tier 1) separate I from N; the D and U arms separate C from I; per-molecule function (Tier 2) separates "no effect on the molecule" from "the amount is unchanged but each molecule works less". The pull-down (Section 5.3), the variant species' own amount, the mixed-lysate control, the second harvest time, the messenger-RNA read and cell health are measured in the same preparation and **do not discriminate** any row of the table: they are *investigated only*, and no outcome is predicted for them (they qualify or caveat the discriminating readouts).

**v1.2 text:**
> [L56] **Which readout discriminates which, and which is only investigated.** Wild-type amount, solubility and pellet share against ratio (Tier 1) separate INTERFERENCE from INERT; the D and U arms separate COMPETITION from INTERFERENCE; per-molecule partner engagement (Tier 2) separates "no effect on the molecule" from "the amount is unchanged but each molecule engages its partner less". The pull-down (Section 5.3), the variant species' own amount, the mixed-lysate control, the second harvest time, the messenger-RNA read and cell health are measured in the same preparation and **do not discriminate** any row of the table: they are *investigated only*, and no outcome is predicted for them (they qualify or caveat the discriminating readouts).

## Block 11: v1.2 lines 64-64 (replace)
**v1.1 text:**
> **Control D (catalytic-dead, full length).** One substitution from the ledger set N232A, S260A, Y293F or K297A, **never S281A and never T266A** (both recorded as wrong catalytic residues; REP-01 and REP-19 in the programme's repair queue) [H:S1]. D is **fixed on the order sheet before the first variant well**. **N232A lies two residues from Q230 on the same helix, so it is not used as D in the Q230P arm** (it could perturb the same helix); one of the other three is used for every allele, and the same D for all alleles unless a reason is written. D tells whether an inactive full-length protein with no disease change does what a variant does (explanation C); a fall with D is **not** allele-specific.

**v1.2 text:**
> [L64] **Control D (catalytic-dead, full length).** One substitution from the ledger set N232A, S260A, Y293F or K297A, **never S281A and never T266A** (both recorded as wrong catalytic residues; REP-01 and REP-19 in the programme's repair queue) [H:S1]. D is **fixed on the order sheet before the first variant well**. **N232A lies two residues from Q230 on the same helix, so it is not used as D in the Q230P arm** (it could perturb the same helix); one of the other three is used for every allele, and the same D for all alleles unless a reason is written. D tells whether an inactive full-length protein with no disease change does what a variant does (explanation COMPETITION); a fall with D is **not** allele-specific.

## Block 12: v1.2 lines 66-66 (replace)
**v1.1 text:**
> **Candidate interference controls (positive controls; any may fail; Section 6, V3b).** (i) The engineered Y33R construct of the published "dominant-negative WOX1" [E:S5, abstracts]; its published mechanism is an upstream block (of Tyr33 phosphorylation), so it is a candidate **only for a readout that depends on that tyrosine** and not a model of co-assembly. (ii) A designed WW1-ablating double substitution (W44F with P47A, **not a disease allele**) that appears in the held census as an expression-control construct in another laboratory's study [H:S4 row 11]; whether it depresses co-expressed wild type is unknown [N]. (iii) Others the laboratory proposes. The reduction control (V3a) is **not** an interference control: it shows sensitivity to a loss of wild-type amount only.

**v1.2 text:**
> [L66] **Candidate interference controls (positive controls; any may fail; Section 6, V3b).** (i) The engineered Y33R construct of the published "dominant-negative WOX1" [E:S5, abstracts]; its published mechanism is an upstream block (of Tyr33 phosphorylation), so it is a candidate **only for a readout that depends on that tyrosine** and not a model of co-assembly. (ii) A designed WW1-ablating double substitution (W44F with P47A, **not a disease allele**) that appears in the held census as an expression-control construct in another laboratory's study [H:S4 row 11]; whether it depresses co-expressed wild type is unknown [INF]. (iii) Others the laboratory proposes. The reduction control (V3a) is **not** an interference control: it shows sensitivity to a loss of wild-type amount only.

## Block 13: v1.2 lines 76-76 (replace)
**v1.1 text:**
> | **Shared** | N (empty + empty, the null floor); R; L1 and L2 (reduction series); U (WT + unrelated protein); D1 and D2 (WT + D at ratios 1:1 and 3:1); P (WT + one candidate interference control; the candidate carried is the one detected in qualification, or the next untried one); PC (pellet-share sensitivity control: wild type under a treatment of the cells that the laboratory shows raises pellet share by at least 0.10; none is named here); N and R at the second harvest H2 | 11 |

**v1.2 text:**
> [L76] | **Shared** | N (empty + empty, the null floor); R; L1 and L2 (reduction series); U (WT + unrelated protein); D1 and D2 (WT + D at ratios 1:1 and 3:1); IC (WT + one candidate interference control; the candidate carried is the one detected in qualification, or the next untried one); PC (pellet-share sensitivity control: wild type under a treatment of the cells that the laboratory shows raises pellet share by at least 0.10; none is named here); N and R at the second harvest H2 | 11 |

## Block 14: v1.2 lines 78-78 (replace)
**v1.1 text:**
> | **Qualification** (no variant; k_q = 4 runs) | N, R, **R2** (a second, independently prepared R), L1, L2, TC1, TC2, U, D1, D2, P (every candidate, one after another), PC | 12 per run, 48 in all, plus once before it a titration of the wild-type input (five levels, three harvest times) that finds L1, L2 and the first harvest H1 |

**v1.2 text:**
> [L78] | **Qualification** (no variant; k_q = 4 runs) | N, R, **R2** (a second, independently prepared R), L1, L2, TC1, TC2, U, D1, D2, IC (one per candidate, one after another: one to three), PC | 12 per run with one candidate (13 or 14 with two or three), 48 in all with one candidate (52 or 56), plus once before it a titration of the wild-type input (five levels, three harvest times) that finds L1, L2 and the first harvest H1 |

## Block 15: v1.2 lines 92-92 (replace)
**v1.1 text:**
> ### 5.2 Tier 2: per-molecule function of the wild-type species (the held weak point)

**v1.2 text:**
> [L92] ### 5.2 Tier 2: partner engagement of the wild-type species, per total tag A (the held weak point)

## Block 16: v1.2 lines 94-94 (replace)
**v1.1 text:**
> The ledger reads function on its `-05` readout and `-05` is itself unrun: **no assay that an SDR-dead, WW1-competent protein would fail has been built** [H:S1, S8]; the only reporter published in human fibroblasts reads a WW1-mediated interaction [H:S8]. This brief therefore does not name a readout; it states what any readout must satisfy, and the laboratory proposes one **per domain** before the first variant well:

**v1.2 text:**
> [L94] The ledger reads function on its `-05` readout and `-05` is itself unrun: **no assay that an SDR-dead, WW1-competent protein would fail has been built** [H:S1, S8]; the only reporter published in human fibroblasts reads a WW1-mediated interaction [H:S8]. This brief therefore does not name a readout; it states what any readout must satisfy, and the laboratory proposes one **per domain** before the first variant well. **Held position:** the Tier 2 readable today is WW1 partner engagement of the tagged wild-type copy per total tag A; no SDR-dependent or kinase-type readout is qualifiable today, so the SDR item below is an invitation, not an expectation, and a configuration without it is legitimate (V1(b), Section 9):

## Block 17: v1.2 lines 98-99 (replace)
**v1.1 text:**
> - **If only a WW1 readout can be built**, Tier 2 is run for that domain and every statement and every GO carries the words "tested for the WW1 readout only"; no statement about SDR function is made.

**v1.2 text:**
> [L98] - **If only a WW1 readout can be built**, Tier 2 is run for that domain and every statement and every GO carries the words "tested for the WW1 readout only"; no statement about SDR function is made, and the result is worded "WW1 partner engagement per total tag A", never "function".
> [L99] - **If no readout can be qualified for either domain**, the configuration is **Tier 1 only**: Q1a, Q1b, Q2 and Q4 on those statements are run, V3b is read on Tier 1, and the brief can return O2, O5, O6, O7 or O9, never a GO (Section 9).

## Block 18: v1.2 lines 111-111 (replace)
**v1.1 text:**
> Statements are evaluated per allele, per nominal ratio, on the natural-log scale per run, the run being the unit, with the labels of Section 2. Within-run comparisons are against R of the same run, harvest and gel.

**v1.2 text:**
> [L111] Statements are evaluated per allele, per nominal ratio, per run (the run being the unit), on the natural-log scale for Q1a, Q1b, Q3 and Q4 and on the linear scale for Q2 (a difference of shares), with the labels of Section 2. Within-run comparisons are against R of the same run, harvest and gel.

## Block 19: v1.2 lines 118-119 (replace)
**v1.1 text:**
> | Q3 | **per-molecule function**, each readout domain, is not lower than in R | lower bound ≥ M | Section 5.2 |
> | Q4 | **specificity**: D1, D2 and U do not depress Q1a, Q1b or Q3, and do not raise Q2 | EQUIVALENT for each | separates C from I |

**v1.2 text:**
> [L118] | Q3 | **per-molecule partner engagement** (WW1 today; an SDR-dependent readout only if qualified), each readout domain run, is not lower than in R | lower bound ≥ M | Section 5.2 |
> [L119] | Q4 | **specificity**: D1, D2 and U do not depress Q1a, Q1b or Q3, and do not raise Q2 | EQUIVALENT for each | separates COMPETITION from INTERFERENCE |

## Block 20: v1.2 lines 122-122 (replace)
**v1.1 text:**
> **Models.** Primary: the pooled-SD or one-sample t interval on the per-run log ratio with k − 1 degrees of freedom; runs are independent; a conjunction over ratios is an intersection of bounds (no further correction). Sensitivity, reported beside the primary and never replacing it: the same intervals from a model with gel and passage as blocks. **The number of rows tested** (4 ratios × Q1a, Q1b, Q2 and Q3 per domain) is stated in the report; the SIGNAL and CONFIRMED rule of Section 2 is the guard against one chance ADVERSE (a point estimate below M and an upper bound below 1 at one ratio of one statement is expected in a few percent of a no-effect family of rows and is not acted on alone).

**v1.2 text:**
> [L122] **Models.** Primary: the pooled-SD or one-sample t interval on the per-run log ratio (Q2: the per-run difference of shares) with k − 1 degrees of freedom; runs are independent; a conjunction over ratios is an intersection of bounds (no further correction). Sensitivity, reported beside the primary and never replacing it: the same intervals from a model with gel and passage as blocks. **The number of rows tested** (4 ratios × Q1a, Q1b, Q2 and Q3 per domain run, plus Q4 on the same statements for D1, D2 and U: 35 rows with two Q3 domains, 28 with one, 21 with Tier 1 only) is stated in the report; the SIGNAL and CONFIRMED rule of Section 2 is the guard against one chance ADVERSE (a point estimate below M and an upper bound below 1 at one ratio of one statement is expected in a few percent of a no-effect family of rows and is not acted on alone).

## Block 21: v1.2 lines 124-124 (replace)
**v1.1 text:**
> **How the margin and k are fixed before the data.** (1) M = 0.80 is written here; the laboratory may propose a wider M with its reason **before the first variant well**, and the funder acknowledges it in writing; **M is never widened below 0.67**; a result that needs a wider M is reported as not powered and falls under O8. (2) In qualification the reduction series L1 and L2 are set (by the wild-type tag) to read about 0.8 and 0.5 of R. (3) The SD of log(R/R2) over the k_q qualification runs is measured; it has k_q − 1 degrees of freedom and is **imprecise**, so the **planning SD** is the measured SD multiplied by the factor of Table 4 (1.73 for k_q = 4: the upper 80 percent limit of an SD with 3 degrees of freedom), and **R/R2 is a lower bound** on a variant arm's SD (it carries no variant-expression variance). (4) **k is the smallest number of runs, from 3 to 8, whose whole-allele product (Table 2b) at the planning SD is at least 0.80**; if none, M is widened (floor 0.67) or the stage is run as planned and the expected outcome is O8. (5) k is **fixed once before each stage's first variant well**; it is never extended after the stage's variant data are seen (an extension is reported as exploratory and cannot release a GO).

**v1.2 text:**
> [L124] **How the margin and k are fixed before the data.** (1) M = 0.80 is written here; the laboratory may propose a wider M with its reason **before the first variant well**, and the change is made only as a dated written line, made before that well, naming who proposed it and why; **M is never widened below 0.67**; a result that needs a wider M is reported as not powered and falls under O8. (2) In qualification the reduction series L1 and L2 are set (by the wild-type tag) to read about 0.8 and 0.5 of R. (3) The SD of log(R/R2) over the k_q qualification runs is measured; it has k_q − 1 degrees of freedom and is **imprecise**, so the **planning SD** is the measured SD multiplied by the factor of Table 4 (1.73 for k_q = 4: the upper 80 percent limit of an SD with 3 degrees of freedom), and **R/R2 is a lower bound** on a variant arm's SD (it carries no variant-expression variance). (4) **k is the smallest number of runs, from 3 to 8, whose whole-allele product (Table 3, over the rows the allele's configuration has) at the planning SD is at least 0.80** (for a stage with two alleles, the larger k of the two); if none, M is widened (floor 0.67) or the stage is run as planned and the expected outcome is O8. (5) k is **fixed once before each stage's first variant well**; it is never extended after the stage's variant data are seen (an extension is reported as exploratory and cannot release a GO).

## Block 22: v1.2 lines 127-127 (replace)
**v1.1 text:**
> - **V1 Qualification.** TC1 and TC2 are EQUIVALENT to R on Q1a, Q1b and Q3; the reduction series is monotone on the **un-normalised** Tier-2 signal in every qualification run; N is below R by at least threefold on Tier 1 and Tier 2; the H1 plateau rule holds; the planning SD and chosen k are written; the variant tag swap (V0 against V0-swap) shows no shortfall larger than M and no pellet-share difference above 0.10 for every allele it is run for, otherwise that allele's statements are UNRESOLVED.

**v1.2 text:**
> [L127] - **V1 Qualification.** (a) *Tier 1*: TC1 and TC2 are EQUIVALENT to R on Q1a and Q1b; N is below R by at least threefold on Tier 1; the H1 plateau rule holds; the planning SD and chosen k are written; the variant tag swap (V0 against V0-swap) shows no shortfall larger than M and no pellet-share difference above 0.10 for every allele it is run for, otherwise that allele's statements are UNRESOLVED. (b) *Tier 2, per readout domain*: TC1 and TC2 are EQUIVALENT to R on Q3 for that domain; the reduction series is monotone on the **un-normalised** signal of that domain in every qualification run; N is below R by at least threefold on it. A domain that fails (b) has **no qualified Tier-2 readout**: it contributes no Q3 row and no GO, and Tier 1 continues; when no domain passes, the configuration is **Tier 1 only** (Section 5.2).

## Block 23: v1.2 lines 129-131 (replace)
**v1.1 text:**
> - **V3 Sensitivity and interference detection.** (a) **Sensitivity**: L1 reads below R and L2 below L1 on the **un-normalised** Tier-2 signal (a loss of size M would not be missed), and PC raises pellet share by at least 0.10 on Q2; **required for any GO**. (b) **Interference positive control, per readout domain**: at least one candidate interference control reads **ADVERSE** (the Section 2 label, in the qualification runs and the runs of the stage) on that domain's Tier-2 signal or on Tier 1; **required for any GO on that domain**. If no candidate does after all have been tried, the experiment can still report ADVERSE findings but **cannot return GO** for that domain (O7): the first useful deliverable is then the list of constructs that did not depress the readout.
> - **V4 Variant alone.** V0 reads at N on Tier 2 for the domain. If it does not (residual function), Q3 is also read against the **additive expectation** (the sum of V0 and R above N); both readings are reported and a GO may rest on the additive one only.

**v1.2 text:**
> [L129] - **V3 Sensitivity and interference detection.** (a) **Sensitivity**: L1 reads below R and L2 below L1 on the **un-normalised** Tier-2 signal (a loss of size M would not be missed), and PC raises pellet share by at least 0.10 on Q2; **required for any GO** (its failure blocks GO only, through the GO gate below; it does not stop the allele). (b) **Interference positive control, per readout domain**: at least one candidate interference control reads **ADVERSE** (the Section 2 label, in the qualification runs and the runs of the stage) on that domain's Tier-2 signal or on Tier 1; **required for any GO on that domain**. If no candidate does after all have been tried, the experiment can still report ADVERSE findings but **cannot return GO** for that domain (O7): the first useful deliverable is then the list of constructs that did not depress the readout.
> [L130] - **GO gate (the one place that governs every GO, O1 and the qualified GO to CR of O4 and O8).** A GO is available for an allele and a readout domain only if **all** hold: (i) V1(b) passed for that domain; (ii) V3a passed; (iii) V3b passed for that domain; (iv) the allele is inside the GO scope of Section 9 (P47T or G372R; Q230P is Tier 1 only and never returns a GO). A failed GO-gate condition blocks GO **only**: it does not void a CONFIRMED ADVERSE finding, O5 or any other outcome (Section 9).
> [L131] - **V4 Variant alone.** V0 reads at N on Tier 2 for the domain. If it does not (residual signal), Q3 is also read against the **additive expectation** (the sum of V0 and R above N); both readings are reported and a GO may rest on the additive one only.

## Block 24: v1.2 lines 138-138 (replace)
**v1.1 text:**
> For every well: run, day, passage, arm code, plate and gel position, harvest time, fraction, each species' amount and molar ratio, the function signal, the cell-health measure, the co-transfected marker, the co-positive fraction (1:1 arm), and for each gel the null floor, the standard curve and the calibrator lane. The **unit** is the run; the estimate for a statement is the geometric mean over runs of the within-run ratio. Wells are never counted as replicates; runs on one passage are not independent.

**v1.2 text:**
> [L138] For every well: run, day, passage, arm code, plate and gel position, harvest time, fraction, each species' amount and molar ratio, the Tier-2 signal, the cell-health measure, the co-transfected marker, the co-positive fraction (1:1 arm), and for each gel the null floor, the standard curve and the calibrator lane. The **unit** is the run; the estimate for a statement is the geometric mean over runs of the within-run ratio (Q2: the arithmetic mean of the within-run differences). Wells are never counted as replicates; runs on one passage are not independent.

## Block 25: v1.2 lines 142-142 (replace)
**v1.1 text:**
> **No variance of any WWOX cell-line readout of this design is held and none is printed in any source the programme read**, so no sample size is computed from data. What can be stated from the rule of Section 6, for M = 0.80, the one-sided 95 percent t bound and k runs (`design_table_adv431_standalone.py`; Student t and chi-square quantiles are standard table values, verified inside the script by exact quadrature):

**v1.2 text:**
> [L142] **No variance of any WWOX cell-line readout of this design is held and none is printed in any source the programme read**, so no sample size is computed from data. What can be stated from the rule of Section 6, for M = 0.80, the one-sided 95 percent t bound and k runs (`design_table_adv431_standalone.py` for Tables 1, 2 and 4, and `delta_counts_adv452.py` for Table 3 and the worked examples, grid k = 3 to 8 including 7; the t and chi-square quantiles are checked by exact quadrature inside the scripts):

## Block 26: v1.2 lines 144-144 (replace)
**v1.1 text:**
> **Table 1.** Largest SD of the per-run log ratio at which a **true** ratio of 1.00 is shown EQUIVALENT in the median case: k = 3: **0.132** (about 14 percent run-to-run spread); k = 4: 0.190; k = 5: 0.234; k = 6: 0.271; k = 8: 0.333. With M = 0.67 and k = 3 the limit is 0.238.

**v1.2 text:**
> [L144] **Table 1.** Largest SD of the per-run log ratio at which a **true** ratio of 1.00 is shown EQUIVALENT in the median case: k = 3: **0.132** (about 14 percent run-to-run spread); k = 4: 0.190; k = 5: 0.234; k = 6: 0.271; k = 7: 0.304; k = 8: 0.333. With M = 0.67 and k = 3 the limit is 0.238.

## Block 27: v1.2 lines 148-148 (replace)
**v1.1 text:**
> **Table 2b. Whole-allele EQUIVALENT (the quantity a GO needs):** the product of 20 rows (4 ratios × Q1a, Q1b, Q2, Q3 WW1, Q3 SDR) at true ratio 1.00, each row with the one-row reach (independence assumed; rows from the same wells are positively correlated, so the true reach is higher than the product; the pellet row is approximated). **Smallest k with a product of at least 0.80:** planning SD 0.06 → k = 4 (k = 3 gives 0.70); 0.08 → 4 (0.85); 0.10 → 5 (0.83; k = 4 gives 0.36); 0.12 → 8 (0.98; k = 6 gives 0.76); 0.15 → above 8 (k = 8 gives 0.71). **Reading:** **three runs is the floor for a stage that can only find ADVERSE, not a size at which a GO is likely**; with a planning SD of 0.10, five runs per stage are needed for a whole-allele EQUIVALENT to be likely, which is why k is set from the qualification's measured spread and not fixed here. At 3 runs a likely outcome is O8.

**v1.2 text:**
> [L148] **Table 3** (called Table 2b in version 1.1). **Whole-allele EQUIVALENT (the quantity a GO needs):** the product, at true ratio 1.00, of the one-row reach over **all the rows an allele has**: Q1a, Q1b, Q2 and Q3 at four ratios (Q3 per readout domain run) **plus Q4** (D1, D2 and U on the same statements). Row basis: **35 rows** with two Q3 domains (20 + 15), **28** with one Q3 domain (16 + 12), **21** with Tier 1 only (12 + 9); version 1.1 counted 20 rows and left the Q4 rows, which O1 needs, out. Independence is assumed (rows from the same wells are positively correlated, so the true reach is higher than the product; the pellet row is approximated). **Smallest k with a product of at least 0.80**, grid k = 3, 4, 5, 6, 7, 8 (the product at the next smaller k in brackets, 35 rows):

## Block 28: v1.2 lines 150-156 (replace)
**v1.1 text:**
> **Table 4.** Planning SD factor (upper 80 percent limit of an SD estimated from k_q runs): k_q = 3: 2.117; **4: 1.728**; 6: 1.461. Example: measured SD 0.07 from four runs → planning SD 0.12 → k = 8; measured 0.05 → planning 0.086 → k = 4 or 5.

**v1.2 text:**
> [L150] | Planning SD | 35 rows | 28 rows | 21 rows |
> [L151] |---|---|---|---|
> [L152] | 0.06 | 4 (k = 3: 0.54) | 4 | 4 |
> [L153] | 0.08 | 5 (k = 4: 0.75) | 5 | 4 |
> [L154] | 0.10 | 6 (k = 5: 0.72) | 6 | 5 |
> [L155] | 0.12 | 7 (k = 6: 0.62; k = 7: 0.87) | 7 | 7 |
> [L156] | 0.15 | above 8 (k = 8: 0.55) | above 8 | above 8 |

## Block 29: v1.2 lines 158-162 (replace)
**v1.1 text:**
> **Counts (steps only; no prices).** Constructs: about 16 (wild type tag A, untagged and tag B; three variants with tag B and with tag A; D; U; the dual-tag calibrator; one to three candidate controls; empty). Conditions: qualification 12 per run × 4 = 48, plus a 5-condition titration at three harvest times; P47T stage 19 per run × k; second stage 27 per run × k; at k = 5: 95 + 135 = 230 conditions after qualification. **Animals: zero.**

**v1.2 text:**
> [L158] **Reading:** **three runs is the floor for a stage that can only find ADVERSE, not a size at which a GO is likely**; with a planning SD of 0.10, six runs per stage are needed for a whole-allele EQUIVALENT over 35 rows to be likely (five for Tier 1 only), which is why k is set from the qualification's measured spread and not fixed here. At 3 runs a likely outcome is O8, or O7 where the GO gate is not met.
> [L159] 
> [L160] **Table 4.** Planning SD factor (upper 80 percent limit of an SD estimated from k_q runs): k_q = 3: 2.117; **4: 1.728**; 6: 1.461. Example: measured SD 0.07 from four runs → planning SD 0.121 → k = 7 (35 rows: k = 6 gives 0.60, k = 7 gives 0.85); measured 0.05 → planning 0.086 → k = 5 (35 rows: k = 4 gives 0.55, k = 5 gives 0.95).
> [L161] 
> [L162] **Counts (steps only; no prices).** Constructs: about 16 (wild type tag A, untagged and tag B; three variants with tag B and with tag A; D; U; the dual-tag calibrator; one to three candidate controls; empty). Conditions: qualification 12 per run with one candidate control (13 or 14 with two or three) × 4 = 48 to 56, plus a 5-condition titration at three harvest times; P47T stage 19 per run × k; second stage 27 per run × k; at k = 5: 95 + 135 = 230 conditions after qualification (k = 7: 133 + 189 = 322). **Animals: zero.**

## Block 30: v1.2 lines 168-169 (insert)

**v1.2 text:**
> [L168] **Scope of a GO (ADV-436).** The only GO this design can return is a GO on **WW1 partner engagement of the added wild-type copy per total tag A**, together with Tier 1; it never says "function intact" and says nothing about SDR function or any kinase-type activity. **P47T:** the GO covers WW1 partner engagement and Tier 1. **G372R:** the GO covers only the WW1-access question (whether this SDR variant lowers the WW1 engagement of the added copy). **Q230P:** Tier 1 only; no GO under any outcome of this design. A **Tier-1-only configuration** (no qualified Tier-2 readout for any domain) is legitimate and can return O2, O5, O6, O7 or O9; never a GO. A failure of V3a or V3b, or of V1(b), blocks GO only.
> [L169] 

## Block 31: v1.2 lines 171-171 (replace)
**v1.1 text:**
> 1. **Validity.** V1, V3a, V5 or V6 failed → **O6**, stop. V2 failed (variant not detected by tag) → **O9**, stop. V4 failed → read Q3 also by the additive expectation and continue.

**v1.2 text:**
> [L171] 1. **Validity.** V1(a), V5 or V6 failed → **O6**, stop. V2 failed (variant not detected by tag) → **O9**, stop. V1(b) failed for a domain → that domain has no Q3 row and no GO; the allele continues on Tier 1 and on any other domain. V3a or V3b failed → no GO (the GO gate); the allele continues. V4 failed → read Q3 also by the additive expectation and continue.

## Block 32: v1.2 lines 173-174 (replace)
**v1.1 text:**
> 3. **ADVERSE present and CONFIRMED** (Section 2): if it appears **only above the band** (for an abundant allele: only at 3:1; for a scarce or undetected allele: only at 1:1 and 3:1) → **O4**; otherwise if Q1a, Q1b or Q2 is ADVERSE → **O2**; if only Q3 is ADVERSE → **O3**. A SIGNAL not yet repeated → reported, repeat due, and the allele is evaluated as if the signal were absent for the other outcomes (it can only end in O8).
> 4. **No ADVERSE.** All statements EQUIVALENT at all four ratios, Q4 EQUIVALENT and V3b passed → **O1**; the same with V3b failed → **O7**; otherwise (at least one NOT SHOWN) → **O8**, reporting "EQUIVALENT up to ratio R*" (the highest ratio below the first non-EQUIVALENT one, per statement).

**v1.2 text:**
> [L173] 3. **ADVERSE present and CONFIRMED** (Section 2): if it appears **only above the band** (for an abundant allele: only at 3:1; for a scarce or undetected allele: only at 1:1 and 3:1) → **O4** (**O7** if the GO gate is not met, the ADVERSE findings being reported); otherwise if Q1a, Q1b or Q2 is ADVERSE → **O2**; if only Q3 is ADVERSE → **O3**. A SIGNAL not yet repeated → reported, repeat due, and the allele is evaluated as if the signal were absent for the other outcomes (it can only end in O7 or O8).
> [L174] 4. **No ADVERSE.** If the GO gate is not met for the allele and domain → **O7**, whatever the labels (estimates, intervals and CR are reported as description and carry no GO). If it is met: all statements EQUIVALENT at all four ratios and Q4 EQUIVALENT → **O1**; otherwise (at least one NOT SHOWN) → **O8**, reporting "EQUIVALENT up to ratio CR" (**CR, the ceiling ratio**: the highest ratio below the first non-EQUIVALENT one, per statement).

## Block 33: v1.2 lines 178-182 (replace)
**v1.1 text:**
> | **O1** | N for this allele and domain | in this cell line, to a ratio of 3:1 and for the readout domain tested, an added wild-type copy is unaffected beside this variant's tagged product | that the same holds at native level, in a neuron, for another allele, or for the other domain if only one was read |
> | **O2** | I | the variant lowers or aggregates the added wild type in this system at a ratio inside the band, confirmed | the mechanism (a positive pull-down supports association; a negative says nothing); a size in a person |
> | **O3** | I or C, read with Q4 and Q5 | per-molecule loss of function without loss of protein; the mechanism is named as "interface or competition" and the readout is carried as a **monitor** into later preparations of that class | which of association or competition |
> | **O4** | an effect of the assay's overexpression | no shortfall up to **R\*** (the highest ratio below the first ADVERSE); the ratio at which the effect appears is reported and **not transferred** | any interference at a ratio of use |
> | **O5** | C or a load effect | the effect is not allele-specific (D acts) or is a load effect (U acts) | an allele-specific effect |

**v1.2 text:**
> [L178] | **O1** | INERT for this allele and domain | in this cell line, to a ratio of 3:1, for WW1 partner engagement per total tag A (with Tier 1) and with the GO gate met, an added wild-type copy is unaffected beside this variant's tagged product | that the same holds at native level, in a neuron, for another allele, for any SDR-dependent or kinase-type activity, or for the other domain if only one was read |
> [L179] | **O2** | INTERFERENCE | the variant lowers or aggregates the added wild type in this system at a ratio inside the band, confirmed | the mechanism (a positive pull-down supports association; a negative says nothing); a size in a person |
> [L180] | **O3** | INTERFERENCE or COMPETITION, read with Q4 and Q5 | per-molecule loss of partner engagement without loss of protein; the mechanism is named as "interface or competition" and the readout is carried as a **monitor** into later preparations of that class | which of association or competition |
> [L181] | **O4** | an effect of the assay's overexpression | no shortfall up to **CR** (the highest ratio below the first ADVERSE), with the GO gate met (otherwise the result is O7); the ratio at which the effect appears is reported and **not transferred** | any interference at a ratio of use |
> [L182] | **O5** | COMPETITION or a load effect | the effect is not allele-specific (D acts) or is a load effect (U acts) | an allele-specific effect |

## Block 34: v1.2 lines 184-185 (replace)
**v1.1 text:**
> | **O7** | none | the assay's ability to see interference is **not demonstrated** for this domain; GO unavailable | that there is no interference |
> | **O8** | none | the margin was not met at the number of runs; estimates, intervals and R\* reported | equivalence; the reason for the spread |

**v1.2 text:**
> [L184] | **O7** | none | the GO gate is not met for this allele and domain: the assay's ability to see interference is **not demonstrated** (V3a or V3b), or no qualified Tier-2 readout exists (V1(b)), or the allele is outside the GO scope (Q230P); GO unavailable | that there is no interference |
> [L185] | **O8** | none | the GO gate was met but the margin was not met at the number of runs; estimates, intervals and CR reported | equivalence; the reason for the spread |

## Block 35: v1.2 lines 191-192 (replace)
**v1.1 text:**
> - **O1:** GO. The programme re-codes the replacement line's reach for the **tested allele's class** (naming the allele and the domain tested, "tested in vitro in one cell line to a ratio of 3:1, not in vivo") and may lower the **priority** of a mutant-background arm in the replacement brief set; it does not remove it.
> - **O4 or O8 with R\* reported:** a **qualified GO to R\***: the dated line names R\*; whether R\* covers the allele's band (for an abundant allele, a derived band to about 2.5:1) is the funder's judgement and is never automatic.

**v1.2 text:**
> [L191] - **O1:** GO, for P47T or G372R and WW1 partner engagement per total tag A (G372R: the WW1-access question only). The programme re-codes the replacement line's reach for the **tested allele's class** (naming the allele, the readout and "tested in vitro in one cell line to a ratio of 3:1, not in vivo") and may lower the **priority** of a mutant-background arm in the replacement brief set; it does not remove it.
> [L192] - **O4 or O8 with CR reported, GO gate met:** a **qualified GO to CR**: the dated line names CR and the readout; whether CR covers the allele's band (for an abundant allele, a derived band to about 2.5:1) is the programme's judgement and is never automatic. **Without the GO gate the same result is O7**: wording only, no GO.

## Block 36: v1.2 lines 195-195 (replace)
**v1.1 text:**
> - **O6, O7, O9:** wording only; no re-coding; the list of constructs that failed (O7) and the finding about the construct (O9) are recorded.

**v1.2 text:**
> [L195] - **O6, O7, O9:** wording only (O7 includes an O4 or O8 result whose GO gate is not met); no re-coding; the list of constructs that failed (O7) and the finding about the construct (O9) are recorded.

## Block 37: v1.2 lines 203-203 (replace)
**v1.1 text:**
> 1. **Expression load or promoter competition** (U; the empty vector in R and N). 2. **A tag that disturbs the protein** (TC1, TC2 for wild type; V0-swap for each variant; one tag end for all constructs; if both ends are tried both are reported). 3. **The variant is not expressed or is lost** (V2, V0). 4. **The wild-type amount differs from R because of transfection or dilution** (same wild-type input and same total input, the marker, the within-gel comparison). 5. **A readout that moves only when one domain is intact** (Section 5.2). 6. **A Tier-2 signal that does not respond to a known loss** (V3a). 7. **Antibody blindness**: tags are the primary reading and an anti-WWOX antibody is used only for the null check; the held epitope census found **0 of 17** reagents whose epitope lies wholly beyond residue 230, so a variant in that helix can be invisible to an antibody that reads upstream [H:S7]. 8. **Cell loss mistaken for protein loss** (5.4, V6). 9. **Pellet recovery**: the laboratory states the recovery of total against soluble plus pellet and shows on R that a known amount of species A spiked into a lysate is recovered (how: the laboratory). 10. **Co-sedimentation after lysis** (MIX). 11. **Bulk averaging of a per-cell effect** (V7). 12. **A slowly developing effect missed** (H2). 13. **Sensitivity of the pellet statement** (PC). 14. **Realised ratio drift** (the dual-tag calibrator, the factor-1.5 bin rule, the realised ratio reported). 15. **Pooling of alleles, ratios or domains**: never.

**v1.2 text:**
> [L203] 1. **Expression load or promoter competition** (U; the empty vector in R and N). 2. **A tag that disturbs the protein** (TC1, TC2 for wild type; V0-swap for each variant; one tag end for all constructs; if both ends are tried both are reported). 3. **The variant is not expressed or is lost** (V2, V0). 4. **The wild-type amount differs from R because of transfection or dilution** (same wild-type input and same total input, the marker, the within-gel comparison). 5. **A readout that moves only when one domain is intact** (Section 5.2). 6. **A Tier-2 signal that does not respond to a known loss** (V3a). 7. **Antibody blindness**: tags are the primary reading and an anti-WWOX antibody is used only for the null check; the held epitope census found **0 of 17** reagents whose epitope lies wholly beyond residue 230, so a variant in that helix can be invisible to an antibody that reads upstream [H:S7]. 8. **Cell loss mistaken for protein loss** (5.4, V6). 9. **Pellet recovery**: the laboratory states the recovery of total against soluble plus pellet and shows on R that a known amount of species A spiked into a lysate is recovered (how: the laboratory). 10. **Co-sedimentation after lysis** (MIX). 11. **Bulk averaging of a per-cell effect** (V7). 12. **A slowly developing effect missed** (H2). 13. **Sensitivity of the pellet statement** (PC). 14. **Realised ratio drift** (the dual-tag calibrator, the factor-1.4 bin rule, the realised ratio reported). 15. **Pooling of alleles, ratios or domains**: never.

## Block 38: v1.2 lines 205-205 (replace)
**v1.1 text:**
> ## 11. What the laboratory returns, and what the funder supplies

**v1.2 text:**
> [L205] ## 11. What the laboratory returns, and the order sheet

## Block 39: v1.2 lines 209-209 (replace)
**v1.1 text:**
> **Order sheet (one page; items only, no amount of anything).** (1) The coding sequences by species and identifier for wild type, the three variants and D, and the residue chosen for D; (2) the host named, with what is known and unknown about its supplier and edit; (3) the tag types and the end, if the funder has a preference (otherwise the laboratory's choice after the tag controls); (4) the order of the three alleles (P47T first); (5) a contact for questions. **Without it no work starts.**

**v1.2 text:**
> [L209] **Order sheet (items only, no amount of anything; the five items below are the whole sheet).** (1) The coding sequences by species and identifier for wild type, the three variants and D, **with the reference transcript and protein accession and the isoform for wild type and each variant (none is named in this document)**, and the residue chosen for D; (2) the host named, with what is known and unknown about its supplier and edit; (3) the tag types and the end, if the programme has a preference (otherwise the laboratory's choice after the tag controls); (4) the order of the three alleles (P47T first); (5) a contact for questions. Items the programme leaves open are filled by the laboratory and listed among its departures; this document fixes no start condition and no timetable.

## Block 40: v1.2 lines 213-213 (replace)
**v1.1 text:**
> Each is stated by the laboratory **before the first variant well** (thresholds are written before unblinding): the cell system within the null-host requirement; transient, stable or inducible expression; the plasmid inputs and total (never entering this document); the tag type and end; the lysis and fractionation methods and the pellet-recovery method; the functional readouts of 5.2 (one per domain if possible); the unrelated protein; the candidate interference controls beyond the first and the treatment for PC; the transfection marker; the gel or plate format, instrument, linear range and standard curve; the viability measure; the pull-down method; the co-expression format (V7); the wells per condition (at least two); the exclusion rule; the statistical software; whether to propose a wider M (not below 0.67) or a larger k after qualification.

**v1.2 text:**
> [L213] Each is stated by the laboratory **before the first variant well** (thresholds are written before unblinding): the cell system within the null-host requirement; transient, stable or inducible expression; the plasmid inputs and total (never entering this document); the tag type and end; the lysis and fractionation methods and the pellet-recovery method; the Tier-2 readouts of 5.2 (one per domain if possible); the unrelated protein; the candidate interference controls beyond the first and the treatment for PC; the transfection marker; the gel or plate format, instrument, linear range and standard curve; the viability measure; the pull-down method; the co-expression format (V7); the wells per condition (at least two); the exclusion rule; the statistical software; whether to propose a wider M (not below 0.67) or a larger k after qualification.

## Block 41: v1.2 lines 239-239 (replace)
**v1.1 text:**
> ## 15. Changes after the cold read (2026-12-04; version 1 to 1.1)

**v1.2 text:**
> [L239] ## 15. Changes after the cold reads (2026-12-04)

## Block 42: v1.2 lines 241-243 (replace)
**v1.1 text:**
> A reader who had only version 1 (delegate, sonnet, medium; report in `delegate_output/COLD_READ_REPORT.md`) answered "accept with changes" and listed gaps. Adjudication in the programme's result note; the changes in this text: labels made mutually exclusive on one scale against M (ADVERSE replaces REDUCED; Q2 given its own definition); a SIGNAL and CONFIRMED rule against chance labels; the evaluation order of Section 9 and a ninth outcome (O9) so outcomes cannot overlap; V2 and V4 no longer contradict O6; GO no longer requires EQUIVALENT above the band (a qualified GO to R\*); O1 requires Q4; O5 and O3 have decisions; Q1b (total amount) added; dosing scheme, harvest times, dual-tag calibrator and ratio-bin rule, variant tag swap, mixed-lysate control, pellet-share sensitivity control and a co-expression condition added; D must not be N232A in the Q230P arm; k_q raised to 4 and a planning SD with the 2-degree-of-freedom problem addressed; Table 2b added (whole-allele reach: at k = 3 a GO is unlikely) with a rule for choosing k; a floor of 0.67 on M and its reason stated; the ratio derivation now states the mouse low end; origin tag [H:S#] separates the programme's own records from published sources; "review" attribution, "cells that also carried their own wild type" and "restored/fell" wording corrected; "new whichever way" limited to the searches; family detail removed ("sisters", "parents"); programme words defined in Section 2; the stage plan counted as staged. **Not changed:** the headline question, the three alleles, the null host, the tag approach, the unconfirmed status of every function readout.

**v1.2 text:**
> [L241] **15a. Version 1 to 1.1.** A reader who had only version 1 (delegate, sonnet, medium; report in `delegate_output/COLD_READ_REPORT.md`) answered "accept with changes" and listed gaps. Adjudication in the programme's result note; the changes in this text: labels made mutually exclusive on one scale against M (ADVERSE replaces REDUCED; Q2 given its own definition); a SIGNAL and CONFIRMED rule against chance labels; the evaluation order of Section 9 and a ninth outcome (O9) so outcomes cannot overlap; V2 and V4 no longer contradict O6; GO no longer requires EQUIVALENT above the band (a qualified GO to R\*); O1 requires Q4; O5 and O3 have decisions; Q1b (total amount) added; dosing scheme, harvest times, dual-tag calibrator and ratio-bin rule, variant tag swap, mixed-lysate control, pellet-share sensitivity control and a co-expression condition added; D must not be N232A in the Q230P arm; k_q raised to 4 and a planning SD with the 2-degree-of-freedom problem addressed; Table 2b added (whole-allele reach: at k = 3 a GO is unlikely) with a rule for choosing k; a floor of 0.67 on M and its reason stated; the ratio derivation now states the mouse low end; origin tag [H:S#] separates the programme's own records from published sources; "review" attribution, "cells that also carried their own wild type" and "restored/fell" wording corrected; "new whichever way" limited to the searches; family detail removed ("sisters", "parents"); programme words defined in Section 2; the stage plan counted as staged. **Not changed:** the headline question, the three alleles, the null host, the tag approach, the unconfirmed status of every function readout.
> [L242] 
> [L243] **15b. Version 1.1 to 1.2** (ADV-449 cold read of version 1.1, defects D1 to D10; version 1.1 is unedited). **D1** (blocking): a GO to CR through O4 or O8 no longer exists without V3a and V3b; one **GO gate** (Section 6) governs every GO, and Section 9 steps 3 and 4, the O1, O4, O7 and O8 rows, the decisions of Section 9 and the validation rule follow it; without the gate the result is O7. **D2:** V3a, V3b and V1(b) failures block GO only (step 1 no longer sends V3a to O6); a Tier-1-only configuration is described (Sections 5.2, 6, 9). **D3:** the words "function" and "per-molecule function" are replaced by "partner engagement per total tag A" in the title, Sections 1, 2, 5.2, 6, 9 and 16; an allele-scope paragraph in Section 9 (Q230P Tier 1 only; G372R WW1 access only). **D4:** bin factor 1.4. **D5:** k = 7 added to the grid (SD 0.12 now k = 7; the worked examples k = 7 and k = 5); Table 1 gains k = 7. **D6:** the table of whole-allele reach (now Table 3) counts 35, 28 and 21 rows. **D7:** the qualification count is 12 to 14 per run and 48 to 56 with one to three candidate controls. **D8:** Q2 is on the linear scale. **D9:** a warning sentence for EQUIVALENT, ADVERSE and SIGNAL; the explanations are named INTERFERENCE, INERT and COMPETITION; the origin tag [N] is [INF]; R* is CR; the condition P is IC. **D10:** tables renumbered 1, 2, 3, 4; the order sheet is the five-item list and names the reference sequences. **Operator-committing sentences** ("funds the work", "the funder acknowledges it in writing", "Without it no work starts") and every use of "funder" are rewritten in a form that fits both a request to run and an invitation to assess. **Not changed:** the headline question, the three alleles, the null host, the tag approach, the unconfirmed status of every function readout, the register of the remaining operative sentences (a separate list waits for the choice), and the in-frame exon-deleted products arm (a separate addendum to version 1.1, not merged here).

## Block 43: v1.2 lines 250-251 (replace)
**v1.1 text:**
> | **Minimum useful result** | Null host; qualification passed (V1) with M, planning SD and k written before the first variant well; **at least one allele of each of the three product states**, named; four ratios including 1:8 and 3:1 read by the tags with the dual-tag calibrator; k fixed per stage by Section 6 (floor 3); wild-type amount (soluble and total), pellet share and per-molecule function (one readout domain at least, both preferred) against R of the same run and gel; the equivalence margin written before the run; sensitivity (V3a) and an interference positive control (V3b) passed; controls D, U, V0, V0-swap, MIX, PC and H2 run; every culture's exit status recorded; the labels reported per allele, ratio, statement and domain with the number of rows tested. |
> | **GO action** | O1 for an allele and domain: the programme re-codes the replacement line's reach for that allele's class in a dated line naming the allele, the domain and "tested in vitro in one cell line to a ratio of 3:1, not in vivo", and may lower the priority of a mutant-background arm. O4 or O8 with R\*: a qualified GO to R\*, the funder judging whether R\* covers the band. |

**v1.2 text:**
> [L250] | **Minimum useful result** | Null host; qualification passed (V1) with M, planning SD and k written before the first variant well; **at least one allele of each of the three product states**, named; four ratios including 1:8 and 3:1 read by the tags with the dual-tag calibrator; k fixed per stage by Section 6 (floor 3); wild-type amount (soluble and total), pellet share and, for any GO, per-molecule WW1 partner engagement per total tag A (an SDR-dependent readout is welcome, not expected; with none the configuration is Tier 1 only and cannot return a GO) against R of the same run and gel; the equivalence margin written before the run; for any GO the GO gate: V1(b), sensitivity (V3a) and an interference positive control (V3b) passed; controls D, U, V0, V0-swap, MIX, PC and H2 run; every culture's exit status recorded; the labels reported per allele, ratio, statement and domain with the number of rows tested. |
> [L251] | **GO action** | **O1** for P47T or G372R and WW1 partner engagement per total tag A, GO gate met: the programme re-codes the replacement line's reach for that allele's class in a dated line naming the allele, the readout (for G372R the WW1-access question only) and "tested in vitro in one cell line to a ratio of 3:1, not in vivo", and may lower the priority of a mutant-background arm. **O4 or O8 with CR**, GO gate met: a qualified GO to CR, the programme judging whether CR covers the band. Q230P and any Tier-1-only configuration: no GO. |

## Block 44: v1.2 lines 253-253 (replace)
**v1.1 text:**
> | **Inconclusive use** | O5, O6, O7, O9, or O8 with no R\* of use: wording only; no re-coding and no brief change; the list of what failed, the ratio at which an effect appears and the construct finding (O9) are recorded. |

**v1.2 text:**
> [L253] | **Inconclusive use** | O5, O6, O7 (including an O4 or O8 result whose GO gate is not met), O9, or O8 with no CR of use: wording only; no re-coding and no brief change; the list of what failed, the ratio at which an effect appears and the construct finding (O9) are recorded. |
