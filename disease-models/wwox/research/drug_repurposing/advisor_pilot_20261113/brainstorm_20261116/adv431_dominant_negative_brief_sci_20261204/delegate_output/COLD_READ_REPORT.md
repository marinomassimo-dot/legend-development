# Cold read of the ADV-431 brief (receiver: cell-biology laboratory head)

Inputs read: BRIEF_AS_RECEIVED.md and design_table_adv431.txt only. The brief mentions `design_table_adv431_standalone.py` (the script) and the funder's "order sheet". Neither was supplied. I could not check the script or the order sheet (CANNOT CHECK). I have no knowledge of WWOX residue numbering beyond what the brief states, and I did not look anything up.

## A. What is asked (8 sentences)

1. In a human cell line with no WWOX, express a tagged wild-type (WT) WWOX (tag A) beside a tagged patient-class missense variant (tag B: P47T, G372R or Q230P) at four variant:WT ratios (1:8, 1:2, 1:1, 3:1).
2. Read only the WT species, by its tag. The readouts are its soluble amount, its pellet share, its per-molecule function, and a discovery-only pull-down. Everything is compared with WT + empty vector in the same run.
3. The verdict uses a pre-fixed equivalence margin M = 0.80 and a one-sided 95 % t-bound over k independent runs (floor 3).
4. Controls are a catalytic-dead WWOX (D), an unrelated load protein (U), WT titrated down to 0.8 and 0.5 of R (L1, L2), a tag control, and "candidate interference positive controls" that may not exist.
5. First I would have the funder's order sheet and the host line. Then I would build the tagged constructs, check the tags, and prove the host is null with two antibodies.
6. Next I would run qualification (3 runs, no variant), including the titration that finds the WT amounts reading 0.8 and 0.5 of R. I would also build the Tier-2 functional readouts, which do not exist yet.
7. Only after that would I measure P47T, then the other two alleles.
8. The result decides whether the programme keeps claiming that WT addition "reaches" classes that make protein, or narrows that claim. It also decides whether the funder's other briefs must add a mutant-background arm.

## B. Could I start from this document alone? No. Questions for the funder before the first well

Sections 11, 12 and 4.

1. **The order sheet is missing.** Section 11 says "Without it no work starts". It holds the coding sequences, the species, the identifiers, the host line and the tag preferences.
2. **Which D substitution?** The brief names four (N232A, S260A, Y293F, K297A) and says only that S281A and T266A are wrong. D is not in the Section 12 list of the laboratory's choices, and the order sheet does not obviously fix it. N232A is two residues from Q230. If it perturbs that helix, D and the Q230P arm are confounded.
3. **Tag type and end.** The laboratory decides, but WW1 sits near the N-terminus. An N-terminal tag can disturb WW1, and the first measured effects (WW1 readout, P47T) are in that domain. No variant-with-tag control exists (T2 covers WT only). The tag swap is optional ("UNCONFIRMED").
4. **Harvest time after transfection or induction.** It is nowhere fixed and not in the Section 12 list. Aggregation and clearance are time-dependent.
5. **Dose design.**
   - Is the WT input constant while variant plasmid is added, or is the total constant and WT diluted? "Same total input" for R is stated, but R is one condition compared against four variant amounts. Which empty-vector amount does R carry?
   - Is the WT amount per well matched across arms? Section 5.1 corrects only afterwards, by measurement.
6. **How is "ratio as read from the tags" calibrated?** Tag-A and tag-B antibodies have different efficiencies. No dual-tagged standard or calibrator is specified. What tolerance around the nominal ratio puts a well in the "1:2" bin? The brief does not say how a well with a realised ratio of 1:1.4 is treated. For Q230P (possibly undetectable) the ratio is undefined.
7. **Co-expression per cell.** Transient co-transfection gives heterogeneous cells, and interference acts per cell. The brief allows "transient or inducible" and does not ask for single-site or sorted co-expression. Two competent laboratories would get different answers here.
8. **Fractionation.** Lysis buffer, spin, "pellet recovered under denaturing conditions", and how "total" relates to soluble + pellet are all open. Is total a separate whole-well denaturing lysate? Section 10 item 9 says only "UNCONFIRMED how". Pellet share can exceed or fall short of 1 by construction. The pellet-share margin 0.10 depends entirely on the lysis choice.
9. **Tier-2 readouts are not given.** The brief itself says no suitable assay exists. I cannot say whether the function readout is feasible, or whether "N at least threefold below R" (V1) is attainable. Failure leads to O6.
10. **Meaning of "per well" for many assays.** Total, soluble, pellet, function, viability, mRNA, pull-down and a co-transfected marker are all called "per well", with "at least two wells per condition". I do not know how many physical wells (and what plate format) are meant. Whether all assays come from the same well is also unstated.
11. **Which U protein, at what amount?** Its expression is not matched or calibrated against the variants. "Similar size" is the only criterion.
12. **Undefined internal vocabulary.** I cannot interpret these without the funder:
    - "the replacement line", "reach", "re-codes", "consumers", "the replacement brief set"
    - "ledger branch 3 / branch 4", "`-05`", "`-07`", "REP-01/REP-19"
    - "named monitor", "monitor", "exit status" of every culture (Section 16)
    - "GO / NO-GO" (first used in V3, never defined before Section 16)
13. **Candidate interference controls.** How many must I build? Section 4 lists three and Section 12 lets me choose. If P is dropped "until one is detected twice", how are the 8 shared conditions counted?
14. **V3b criteria.** "Depress the same readout of R by more than M in at least two of its runs" uses a point estimate per run. Everything else uses a t-bound over k runs. Which one governs?
15. **"The run-to-run SD of log(R/R2)" is the decision quantity for k.**
    - It is estimated from k_q = 3 runs, which is 2 degrees of freedom.
    - Its confidence interval spans very roughly a factor of several.
    - Must I accept a computed SD of 0.11 as truly below the 0.132 limit?
    - Is a conservative upper bound on the SD allowed or required?
16. **Limit on widening M.** No lower limit is given. A widened M (say 0.5) still triggers the same GO action in Section 16.
17. **The "positive control" status of Y33R.** It "depends on that tyrosine". I need to know which Tier-2 readout depends on it. None is defined.
18. **Host.** The four "HAP1 WWOX (-)" entries are unverified (supplier, edit). I cannot judge whether HAP1 takes transfection or inducible expression well enough for this design, or whether the line is stably diploid.
19. **Blinding.** Variant amount is visible on the tag-B blot, so the ratio bin is visible to the scorer. What exactly is blinded?
20. **Timeline, cost and number of operators.** Absent. The brief says "days".

## C. Contradictions, arithmetic and over-reach

### C1. Counts (Sections 4, 8 and Table 3)

- Main-run shared set: N, R, L1, L2, U, D1, D2, P = 8. Per allele: V0 + 4 ratios = 5. One allele: 13 conditions, 26 wells. Three alleles: 8 + 15 = 23 conditions, 46 wells. 18 = 8 + 5×2, and 18 × 3 = 54. All of this reconciles with the file.
- Qualification: N, R, R2, L1, L2, T1, T2 = 7 conditions per run, 21 in total. This reconciles with the file.
- **Inconsistency:** Section 4 says P runs "qualification and every run". The qualification count of 7 contains no P, so qualification has 8 conditions if P is included. U and D are also absent from qualification, so the Q4 controls are not qualified.
- **Inconsistency:** P is "one condition each" per candidate. With two candidates, or once P is dropped ("until detected twice"), the 8 and 13/23 figures change.
- **Plan versus table:** the stage plan runs P47T first (13×k) and the other two (18×k) separately. That totals 31×k conditions, with the 8 shared conditions repeated. The per-run "23" applies only if all three alleles share one run. The brief does not say which.
- **Not counted:** the titration that finds the WT amounts for L1 and L2 (needed before qualification), the pull-downs, and the mRNA wells.
- **Constructs "about 11":** the list gives 10–11 (it depends on one or two candidates). This is consistent.
- **Table 1 and Table 2 against the file:** every Table 1 value and every Table 2 value printed in the brief matches design_table_adv431.txt. The brief's Table 2 omits rows that are in the file (k=4 SD 0.08 and 0.20; k=6 SD 0.08). That is a subset, not a conflict. Percentages round correctly. I did not re-run the script (CANNOT CHECK the t-quantiles and noncentral-t values beyond the arithmetic check of Table 1, which holds: e.g. 0.2231·√3/2.920 = 0.132).
- The brief says "one file travels with this brief" and then names two (script and output).

### C2. Ratio derivation (Section 4)

- Using the cited ranges, the variant:WT ratio is 1/0.4 = 2.5:1 to 1/7 ≈ 1:7 (organoids). For mouse it is 1/0.47 ≈ 2.1:1 to 1/14.3 ≈ 1:14.
- The brief says the ratio "runs from about 1:7 to about 2.5:1" while quoting both ranges. The mouse lower end (1:14) is outside 1:8.
- The reference band stops at 2:1 although the derived upper end is 2.5:1.
- The band assumes that P47T is made at "about normal level". That rests on weak evidence (unreadable methods, n = 2 mouse input lanes) and assumes a homozygous-style setting.

### C3. Label and outcome logic

- **EQUIVALENT and REDUCED are not exclusive.** EQUIVALENT is lower bound ≥ 0.8. REDUCED is upper bound < 1. A tight interval around 0.93 gives both. The text says NOT SHOWN is "neither", as if the labels were exclusive.
- **REDUCED is defined against 1, not against M.** Any statistically detectable shortfall (a few percent, with large k) counts as REDUCED and triggers NO-GO consequences, including withdrawing "reaches every class" (O2). The margin M is used for EQUIVALENT only.
- **REDUCED has no multiplicity control.** There are roughly 4 ratios × Q1–Q3 × 3 alleles × up to 2 domains, so about 30–40 one-sided 5 % tests. Under a true null that is on the order of 1–2 false REDUCED labels per full programme. The "intersection of bounds" remark covers only EQUIVALENT.
- **Q2 is a difference in share, not a ratio.** Section 6 says every statement is on the natural-log ratio scale. The "REDUCED" and "NOT SHOWN" labels as defined in Section 2 (ratio bound against 1) are undefined for Q2, and O2/O3 refer to "Q2 REDUCED" without a defined meaning (does it mean pellet share higher?).
- **Total WT amount is not a decision statement.** Section 1 asks "is the amount lower". Q1 reads only the soluble fraction.
- **V2 and V4 against O6.**
  - V2 says an undetectable variant is "itself the main finding", and the statements are read as a test of an absent species.
  - V4 says if V0 is above floor, Q3 is replaced by an additive comparison, "both are reported".
  - O6 says V1, V2 or V4 failed means "nothing about the question; UNRESOLVED".
  - These contradict each other.
- **Explanation I against Section 5.3.** The I counterexample is "no co-precipitation above control while the positive control is seen". Section 5.3 and Section 3 say a negative pull-down is uninformative because no positive pull-down control exists. The "positive control" there is a depression control, not an association control.
- **Three explanations are not truly separated.** C is defined as "any inactive full-length WWOX" acting (D and U). A variant-specific effect without association (for example competition for a partner that only the variant binds) is lumped with I ("that is I, or a variant-specific effect"). Section 1's promise to separate "interferes without associating" from association is not met for variant-specific competition.
- **The GO and band logic is asymmetric.**
  - O1 (and Section 16 GO) requires EQUIVALENT at every ratio including 3:1.
  - O4 says an effect only at 3:1 is "an effect of overexpression … wording only".
  - So a variant that is clean in-band but REDUCED at 3:1 gets no GO, even though the brief itself calls 3:1 uninformative. In-band equivalence alone never releases a GO.
- **Band for scarce alleles.**
  - For G372R and Q230P the in-band ratio is "unknown and lower … only 1:8 presumptively in range". O2 then allows any ratio "with the label range unknown".
  - If 1:2, 1:1 and 3:1 are all "range unknown", O4 (REDUCED only above the band) is unreachable for those alleles.
  - If they are out of band, then NO-GO is available only at 1:8.
  - The brief does not say which reading applies.
- **O2 says "a ratio the programme cannot call artefactual".** Section 4 and Section 9 call the band "a derivation, not a measurement". These two statements disagree.

### C4. Beyond what the cited evidence supports

- "The result would be new whichever way it falls" (Section 1). Section 13 calls the absence searches weak negatives and says "Not never".
- "Cells that also carried their own wild type", for the Y33R work (Section 3, [E:S5, abstracts only]). An abstract would need to state this. As far as I can tell from the text it is an inference and should be [P]. "In at least one report" (Y33R) is also vague.
- "A review's statement ... [P:S5]". The S5 list contains five primary papers and no review I can identify. I cannot tell which item the review is.
- [E:S1], [E:S2] and [E:S6] are the programme's own ledger and notes, not published sources. "Nobody has tested it" [E:S1] is the programme's own assertion used as evidence of absence, which is circular.
- G372R "activity measures fell after addition" (Section 3) sits next to S3 (abstract: "gene therapy restored neuronal function, normalizing hyperexcitability"). If "fell" means hyperexcitability went down, that is restoration, not interference. The sentence is ambiguous and could be read as evidence of interference.
- P47T is labelled "abundant" from fibroblast passages with unreadable methods and from an input lane in a mouse (n = 2). That is thin for a design axis (the ratio band).
- Section 3 describes "the only held observation of homodimerisation concerns the first WW domain and is declared a concentration artefact [E:S6]". The source is the programme's own re-read.
- The M = 0.80 margin has no stated reason ("a convention"). The reason column in Section 6 is empty on substance. I cannot judge whether a 20 % WT shortfall matters biologically (CANNOT CHECK).

## D. Design problems at the bench

For each, "guards" means what the document already does.

### D1. False "no interference"

1. **Variant-B tag disturbs the variant** (it folds or aggregates differently), or an N-terminal tag disturbs WW1. T1 and T2 test the tag on WT only. No guard for variant-B. Section 10 item 2 offers an optional tag swap, "UNCONFIRMED".
2. **Per-cell versus per-well averaging.** Transient transfection puts variant and WT in different cells. Bulk blots then dilute any intracellular interference. No guard.
3. **Saturating or compressed readouts.** An un-normalised signal with a flat response masks real loss. Section 5.1 (standard curve) and V3a (L1 seen) partly guard. L1 is set at exactly 0.8 (the margin), so with SD ≈ 0.13 and k = 3 the chance of "seeing" it is only moderate.
4. **No sensitivity control for Q2 (pellet share).** Nothing known to raise pellet share is included. V3a/V3b cover amount and function only. Nothing in the document guards.
5. **Positive control is a different mechanism.** Y33R acts upstream on a phosphorylation step. W44F+P47A is a WW1-ablation whose effect on a co-expressed WT is unknown. A control that "works" by a different mechanism does not show the assay can see co-aggregation or sequestration. Section 3 and Section 4 admit that no control is established. The brief handles this by making GO conditional on V3b (O7), which is honest but may mean the experiment can never return GO.
6. **Negative pull-down is uninformative** (Section 5.3). Guarded in the text. The pull-down only reads soluble material, so co-aggregated protein in the pellet is not tested.
7. **WW1-only readout** cannot see SDR-based interference for G372R and Q230P. Guarded by wording limits (5.2, 16), so no false equivalence is claimed, but a GO for these alleles would be nearly empty.
8. **Overexpression heterologous promoter, hours-to-days time point.** The harvest time is unspecified. A slowly developing aggregation phenotype is missed. Section 9 notes the time-scale gap but fixes no time point or time course.
9. **Low power.** At k = 3 and SD 0.10, single-row reach is 0.78. Across 4 ratios and 3 statements the whole-allele reach is of the order 0.78^12 ≈ 0.05 if independent. Even at SD 0.08 it is of the order 0.3. A false EQUIVALENT is unlikely, but the realistic result is O8. Section 8 states the principle but gives no whole-allele number.
10. **Qualification SD from 3 runs (2 df)** can badly underestimate the SD, which then sets k and a laxly widened M. Not guarded.

### D2. False "interference"

1. **Multiplicity of REDUCED (see C3).** No guard.
2. **REDUCED at the 1.00 line, not M.** No guard.
3. **Plasmid or promoter load, or total protein burden.** The U arm is the guard. U is not matched for expressed amount (only "similar size"). Also a co-transfected marker plasmid adds its own load. Partial guard.
4. **Cell stress and toxicity** reduce WT. Section 5.4 and V6 guard in part. The exclusion rule is not defined ("beyond what the laboratory fixed").
5. **Post-lysis artefacts.** A variant aggregate can co-sediment WT or adsorb it after lysis. A pull-down also can re-associate after lysis. There is no mixed-lysate control (separately transfected lysates combined). No guard.
6. **WT-vs-R expression difference** from different total DNA, or dilution of WT in the variant arms. Section 10 item 4 (marker, same total input, coded layout) guards partly. The WT dose rule in B5 is unresolved.
7. **Realised ratio drift between alleles and runs.** A ratio bin is a nominal target, so conclusions "at 1:2" may compare different realised ratios between alleles.
8. **Gel-to-gel variation.** There are 46 wells × (total, soluble, pellet) fractions per run, which is far more than one gel. The standard curve is "on the same blot or plate". Layout across gels is not specified.
9. **Partner competition read as interference.** P47T (in WW1) may keep partial binding to the same partner as WT. A WW1-binding readout then falls through competition, which is an interaction effect but not the interface mechanism the brief calls I. The brief files it under I or variant-specific effect.
10. **Within-run SD is not run-to-run SD.** The quantity measured (R vs R2 in the same run) describes within-run preparation noise, but the brief calls it "run-to-run". The variant arm also adds variance (expression of the variant). The SD may therefore be underestimated.
11. **Blinding is partly undone** by visible tag-B signal.

## E. Outcomes O1 to O8

Rules in Section 9 and Section 6.

- **Overlaps and gaps found.**
  - **O1 and O2 or O4:** one condition can be both EQUIVALENT and REDUCED at the same ratio (see C3).
  - **O1 and O5:** Q1–Q3 EQUIVALENT with V1–V6 passed, but D or U depressing WT (Q4). O1 does not require Q4, so O1 and O5 both apply.
  - **O2 and O5:** Q1 REDUCED and D also REDUCED. O2 "favours I" while O5 says "C or load". Both apply. Rank order is undefined.
  - **O3 and O5:** the same.
  - **O2 and O6:** REDUCED seen but V1 failed (for example T1 not equivalent). Section 6 says UNRESOLVED, never negative. Section 16 says only V3b is not needed for a REDUCED report. Priority between O2 and O6 is unstated.
  - **O7 and O8:** V3b failed with Q1–Q3 NOT SHOWN and no REDUCED. Both apply.
  - **O6 and O7:** V1 failed and V3b failed. Both apply.
  - **O8:** "Q1 to Q3 NOT SHOWN" is not specified as any versus all, or per ratio. A mixture (some EQUIVALENT, some NOT SHOWN, none REDUCED) is not clearly in any outcome. This is the commonest real result at k = 3 and sits only under "or the alleles differ", or "not settled".
  - **O4:** "REDUCED only at 3:1". If REDUCED at 3:1 and NOT SHOWN at 1:2, it is unclear whether O4 or O8 applies.
  - **Q5 (association):** the pull-down has no outcome of its own. O1 to O8 do not cover a positive Q5 together with Q1–Q3 EQUIVALENT. It falls under "not settled" or O1. The brief says no outcome depends on a negative pull-down.
- **A result in none.** Section 9 itself handles this with "not settled", so there is a catch-all, but it is a fall-back and not an enumerated state. A case that I think falls under no outcome: Q1 and Q3 EQUIVALENT, Q2 NOT SHOWN at one ratio only, V3b passed, no REDUCED.
- **Are the decisions implied by the outcomes?**
  - O1 → "replacement brief set not required to carry a mutant-background arm". This does not follow from "this cell line, this tag, these ratios, one domain". The brief's own caveats say it "can still be wrong in neurons".
  - O1 is stated for "all three alleles", while GO is "per allele and per readout domain", and the class is re-coded from one allele.
  - O2 → "reaches every class withdrawn from consumers; addition plus removal design question". This is stronger than "positive result is not shown to occur at native level" (Section 9). It also depends on an untested ratio band.
  - O3 → "route kept with a monitor". It is unclear whether the outcome implies that.
  - O5 has no entry in "Decisions each opens". Section 16 covers only "O5 with the load protein acting". O5 with D acting alone has no decision.
  - O4, O6, O7 and O8 "wording only" follow trivially.

## F. Treatment guidance, doses, amounts, individuals

Treatment guidance: none found as advice. The header disclaimer is present. Items that read close to it:

- Section 1: "One idea for treatment, still at the stage of laboratory work, is to add a normal (wild-type) copy of the gene to the cells."
- Section 9 and Section 16: "the route is kept 'with a monitor'", "that class stays conditional with a named monitor", "'reaches every class' is withdrawn from consumers", "the replacement line may claim reach for classes that make protein". These are judgments about a therapeutic strategy's scope. The brief frames them as programme documentation only. "Monitor" is undefined and could be read clinically.
- Section 4: "an added copy reaches between 0.4 and 7 times a normal level (held, human organoid lines given one vector …)" and "0.47 to 14.3 times in mouse brain regions at P30". These are protein levels after vector delivery, not doses, but they are the only quantities that come from gene-delivery experiments. The no-amount statement in the header is accurate for plasmids and compounds.

Individual detail: no names or identifiers. Family and cohort detail from cited papers is present:

- "donor fibroblasts from two homozygous sisters" (Q230P, Section 3 table)
- "two homozygotes against two heterozygous parents" (G372R)
- "patient fibroblasts (passages 10, 13, 14 against 4 controls)" (P47T)
- "a child who carries two different variants" (Section 9, generic)

No doses of any plasmid, vector or compound appear. Numeric thresholds (0.80, 0.10, threefold) are analysis conventions.

## G. Verdict

**Accept with changes.** The question is clear and the honesty about limits is good. As written, a competent laboratory would produce different experiments, and the decision rules contain contradictions that could trigger "NO-GO" consequences from noise.

Three most important changes:

1. **Repair the decision logic.**
   - Make the labels mutually exclusive.
   - Define REDUCED relative to M, or add multiplicity control.
   - Define Q2's REDUCED and NOT SHOWN.
   - Resolve V2/V4 against O6.
   - Give an explicit precedence order for O1–O8, covering O1/O5 and O2/O6.
   - Add Q4 to O1.
   - State what happens when only 3:1 fails against a clean in-band result.
   - Give O5 a decision.
   - Add a total-WT-amount statement or drop it from Section 1.
2. **Make the bench design specific enough to be reproducible.** Fix or require:
   - the dosing scheme (constant WT or constant total, and R's empty amount)
   - a tag-ratio calibration and a ratio-bin tolerance
   - a harvest time (ideally two)
   - a variant-B tag control (tag swap not optional)
   - a mixed-lysate control for co-sedimentation and re-association
   - a known pellet-shifting positive control for Q2
   - per-cell or sorted co-expression
   - the D residue
   - the physical well and plate format, and a gel layout
   - a rule for estimating SD with a conservative bound, with k_q greater than 3, and a floor on M so that a widened M cannot still release the same GO
3. **Match the decisions to the evidence.**
   - Do not let a single-cell-line tagged-overexpression result alone withdraw "reaches every class" (O2).
   - Do not let it waive the mutant-background arm (O1).
   - Report O2/O1 as "tested in one system" without class-level re-coding unless confirmed at the native level (Section 14, items 1–2).
   - Resolve the G372R "activity fell" wording.
   - Mark internal ledger and programme terms as undefined for outside readers, or define them.
   - Supply the order sheet and the script with the brief.
