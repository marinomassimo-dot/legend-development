# Cold read of the pup-cohort measurement brief (receiving mouse-neuroscience laboratory)

Scope: only BRIEF.md was read. Arithmetic by stdlib python. No outside source used; outside facts appear only as questions.

## Answer first

Counts: QUESTIONS 24, TERMS 12, CONFLICTS 9 (plus minor wording notes below the table), NEEDS 14, CLINICAL 0.

Five items that would most delay a start:
1. Q1/N1: no source or strain identity for the two Wwox lines, the Synapsin-Cre driver, the floxed allele, background, or who supplies them.
2. Q9/Q10/N5: how individual pups are identified on video in a litter-housed dam cage from P4, and the scoring definitions of "tonic-clonic" and "wild-running" in pups, are not given; "pre-seizure" depends on them.
3. C1/C2/C3: the decision rules contradict each other (one excluded animal vs whole-cohort UNINFORMATIVE; cohort ABSENT vs "NOT SHOWN can never be ABSENT"), and the one-versus-two-block table has missing cells and an undefined P6 readout.
4. Q12/Q13/Q14: the Stage 2 gate states no genotype-frequency threshold, and the A3 positive-control and A4 comparisons are not defined numerically.
5. N8/N9: sterol mass spectrometry (platform, extraction, a P6 sensitivity that the brief itself says may be near the limit) and the phospho/cell assays and control reagents are left to the lab with no minimum specification.

Could we start without a call? No. We could begin breeding and set up video housing. We could not begin the P6/P7 arms or the A4 arm until at least these are closed: line supply and genotyping (Q1, Q2, Q3), pup identification and event definitions (Q9, Q10), the contradictory exclusion/UNINFORMATIVE and ABSENT/NOT SHOWN rules (C1, C2), the block-table cells (C3), the paired-versus-unpaired break-even SD (C4), the Stage 2 gate threshold (Q12), the A3 and A4 criteria (Q13, Q14), the CC1 floor source (Q15), and the SD standardisation for delta (Q16).

## Arithmetic that held (compact)

- Stage 1: 4 x 8 + 8 = 40 knockouts; 4 x 8 + 4 = 36 controls; 76 animals. 40/1.75 = 22.9, so about 23 litters; 8/1.75 = 4.6, so about 5 per cell.
- Stage 2: 8+8+8 = 24 knockouts; 8+8+4 = 20 controls; 44 animals.
- Litters at 7 pups per litter: 24 knockouts need 24/(7 x 0.065) = 52.7 so 53; /(7 x 0.051) = 67.2 so 68; /(7 x 0.195) = 17.6 so 18; conditional 24/1.75 = 13.7 so 14. For 8 knockouts: 17.6 so 18; 22.4 so 23; 5.9 so 6; 4.6 so 5. All match Sections 4 and 7.4.
- Share of null-cross litters with any null pup: 1-(0.949)^7 = 0.307; 1-(0.935)^7 = 0.375. Matches "31 to 38 percent".
- Unpaired permutation minimum p = 1/C(2k,k): k=3 0.0500; 4 0.0143; 5 0.0040; 6 0.0011; 8 0.000078. Held.
- Sign-flip minimum p = 2^-k: 5 0.031; 6 0.016; 7 0.0078; 8 0.0039. Held. Holm smallest threshold 0.0125 needs k >= 7 (k=6 gives 0.0156). Held.
- Exact one-sided 95 percent upper bound with 0 of n: n=8 0.312; n=6 0.393. Held.
- Margins in the Section 3 table (3, 3, 8, 5, 7 days): held.
- Break-even standardised differences (80 percent power, two-sided 0.05), approximated by central-t sums because scipy was absent: 1.51, 1.15, 2.02, 1.33, 1.20 against printed 1.51, 1.16, 2.02, 1.33, 1.20. Match to rounding; exact noncentral t not recomputed.
- DI: 170/53 = 3.21; 77/87 = 0.885 (printed 0.89); ln ratio = -1.288 (printed -1.29). Break-even SDs 1.29/1.51 = 0.85; /2.02 = 0.64; /1.33 = 0.97; half effect 0.43; quarter 0.21. ln(87/53) = 0.496, /1.51 = 0.33; ln(77/170) = -0.792, /1.51 = 0.52 (printed 0.53; input rounding). delta 0.64 = half of 1.29 (0.645). Held.
- Seizure-score log SD 0.54 to 0.94 gives standardised 2.4 to 1.4 for the P17-size effect, at the edge of 1.51. Held.
- Holm thresholds 0.05/4, /3, /2, /1 = 0.0125, 0.0167, 0.025, 0.05. Held.

## 1. QUESTIONS

| id | location | quoted fragment | item |
|---|---|---|---|
| Q1 | Sec 2, 3, 12 | "Synapsin-promoter Cre crossed to a floxed Wwox allele" | Which Cre line, which floxed allele, which germline-null allele, which genetic background, and who supplies them? Not stated. The brief does not say which parent carries Cre (an outside fact, transmission through one sex, could matter; asked as a question). |
| Q2 | Sec 3 table, Sec 4 | "one parent Cre-positive and floxed/wild-type, other floxed/floxed" ; "two control genotype classes exist" | That cross also yields Cre-negative floxed/wild-type pups, a third non-knockout class. Is it a control or discarded? |
| Q3 | Sec 5, 9 | "unique code (assigned by a person who does not score)" ; "interleaved harvest order ... pre-generated random list" | How are pups genotyped before harvest at P6/P7 (tail biopsy age, method, turnaround) so that interleaved order, video from P4 and blinding can all hold? |
| Q4 | Sec 9 | "the neuron-targeted line has a visible phenotype late; at P6 none is expected, UNCONFIRMED" | What visible phenotype, from what age? Not defined. |
| Q5 | Sec 4 | "Allocation to treatment is within litter where the route allows" | What routes are intended (dam, pup injection, other)? Is within-litter allocation compatible with the A2 comparison for event rate? |
| Q6 | Sec 4 | "started before P9 and continued to harvest" | Exact start day; how are events P4 to P8 in treated pups handled? |
| Q7 | Sec 4 | "at most half of those in untreated knockouts of A2 ... exact 90 percent interval for the ratio" | A2 is harvested at P12, so the window P9 to harvest is about 3 days; expected event rate in untreated knockouts is not given. Which interval method for a rate ratio? |
| Q8 | Sec 4 A4 | "8 treated controls" ; Sec 8 "A4 deficit smaller than A2" | Which comparison defines "the P12 change" in A4: treated knockout vs treated control, vs untreated A2 knockout, or a genotype x treatment interaction? |
| Q9 | Sec 6.1 | "Continuous video of every animal ... litter-housed with the dam, from P4 to harvest" | How is each pup identified on video (marking) so an event is attributed to "that very animal"? Camera, lighting, storage and who scores are unspecified. |
| Q10 | Sec 6.1 | "tonic-clonic and wild-running events" | Operational definitions at P4 to P9 are not given; "pup-day" and "hours watched" are undefined. Inter-scorer agreement requirement? |
| Q11 | Sec 6.3 | "implanted from P5 to P7 if the laboratory can" | EEG criterion for "an event" and for onset age, and recording duration per animal, are not given. |
| Q12 | Sec 4 Stage 2 gate | "count the genotype frequency at the harvest age in the first ten null-cross litters; run Stage 2 only if (a) ... or (b)" | What frequency is acceptable? No threshold is given; as written the count gates nothing. |
| Q13 | Sec 5 | "A3 shows none" ; "a null or neuron-targeted deficit in log DI at P17" | What counts as a deficit in A3 (one-sided p, minimum size, direction only)? The neuron-targeted P17 size is not given. |
| Q14 | Sec 8 block table | "smaller than A2 by at least half of the extra deficit" ; "no change from A2" ; "A4 equals A2" | Numerical or test-based definitions of "no change", "equals", "smaller" are missing. |
| Q15 | Sec 5, 12 | "a floor decided before unblinding from the wild-type age series only" | Source of the floor if no extra animals are used and the series is made of study controls (not wild type)? Sec 12 says "no animals needed". |
| Q16 | Sec 8 | "a standardised 1.0 for R1, R2 and R4" | Standardised by which SD (pilot, pooled observed, control)? If the observed SD, the margin is data-dependent. |
| Q17 | Sec 7.3 | "The first 5 knockout-control pairs of A1 and A2 ... give the SD" | Pooled across P6 and P12 or separate? Computing a pair-difference SD needs genotype, so how does that fit "locked before codes are broken"? |
| Q18 | Sec 8 | "litter-stratified analysis has the same direction with one-sided raw p at most 0.05" | How are pairs formed when a litter has 2 knockouts and 1 control or the reverse? Which exact test? |
| Q19 | Sec 8 table | "genotype x age interaction not different from zero, and its interval excludes an extra deficit of half the A1 deficit or more" | Which interval (level, method) on which scale, with A1 and A2 at different baseline log DI? |
| Q20 | Sec 5 | "about 95 against about 130 mg/dl in wild type at P10 to P11 and about 58 at P14" | Is 58 the null value at P14, and what is wild type at P14? Ambiguous. Which glucose meter works on a drop at P6? |
| Q21 | Sec 5 | "the wild-type age series gives a slope per day" | Three ages in the conditional line and two (P7, P17) in the null do not give one slope; piecewise or interpolated? How is it applied to P6 vs P12 differences? |
| Q22 | Sec 5 tissue map | "snap-frozen, weighed, then split by weight into two aliquots" | At P6 to P7 the block is very small; minimum mass needed for the sterol and the phospho assays is not given. |
| Q23 | Sec 5 | "defined coronal level" ; "defined cortical field" | Levels and fields not given (atlas level, side). |
| Q24 | Sec 12 | "read the neuron-targeted line's published oligodendrocyte-stage and myelin counts at P17 to P18 ... and write them next to Section 3, step 4" | The receiving lab is asked to retrieve numbers the authors did not carry; A3 and the size scenario depend on it. Who does it, and does a missing number block the start? |

## 2. TERMS

| id | location | quoted fragment | item |
|---|---|---|---|
| T1 | Sec 2 | "UNCONFIRMED" | Defined only as a feasibility flag; the required lab action (state a position before unblinding) appears later (Sec 12). |
| T2 | Sec 7 | "`design_table.py`, with output `design_table.txt`, delivered with this brief" | Files not in the document; not checkable. |
| T3 | Sec 8 | "the project's pre-registered forecast sheet (a draft dated 2026-12-03)" | A sheet the lab does not have; "the forecast sheet's own test" and "pSTAT1/3" refer to it. |
| T4 | Sec 3, 5, 7, 13 | "the project's note on the null" ; "as carried in the project's earlier design text" ; "the project's own notes" | Internal notes not supplied; Ludes-Meyers 2009 is "as quoted" and was not re-opened. |
| T5 | Sec 2 | "Exact permutation test: ... re-labelling the animals in every possible way" | Within litter or across litters? Unpaired animal-level and paired sign-flip are both used; which one yields the Holm p is not said at this definition. |
| T6 | Sec 5 | "wild-type age series (controls of P6, P12, P17 from A1 to A3)" | "Wild type" here means littermate control (floxed/floxed or Cre-positive floxed/wt). |
| T7 | Sec 4 | "at the planning value of 1.75 used in the project knockouts per litter of 7" | Garbled; read as 1.75 knockouts per litter of 7 pups. |
| T8 | Sec 5 | "DNA per aliquot of the lipid sample" ; "per microgram DNA" | How DNA is measured in the lipid aliquot is not said. |
| T9 | Sec 4 table | "(Stage 2)" in the B1/B2/S2 rows | Stage 1 and 2 appear in the table before the definition below it. |
| T10 | Sec 8, 10 | "PRESENT / ABSENT / NOT SHOWN / UNINFORMATIVE" | Used at three levels (question, cohort, block table) with different meaning; see C2. |
| T11 | Sec 5 | "delay-equivalent days" ; "about 1 delay-equivalent day with matched weight" | The cut-off is not tied to the days between arms; "matched weight" not defined. |
| T12 | Sec 2, 5 | "Holm ... across the four primary questions" with the R3 fallback | If R3 switches primary (PDGFR-alpha fraction), is it still the same question in the family? |

## 3. CONFLICTS

| id | location | quoted fragment | item |
|---|---|---|---|
| C1 | Sec 6.2 vs Sec 8 | "A pup of A1 or B1 with any event on video before harvest is excluded from the pre-seizure arm and reported" vs "UNINFORMATIVE if a seizure is seen on video in any harvested animal before its harvest age and the arm is not relabelled" | One animal excluded vs whole cohort UNINFORMATIVE; "any harvested animal" literally covers A2, A3, A4, B2 where seizures are expected. |
| C2 | Sec 7.3 vs Sec 8 vs Sec 10 | "can never be ABSENT" vs "ABSENT (valid cohort, positive controls pass, no readout passes) if no question is PRESENT" | A cohort where all four are NOT SHOWN is called ABSENT, while Sec 10 reads ABSENT as "no pathway difference detected ... at the power stated". The "finer grade" partly mends this; headline labels still disagree. |
| C3 | Sec 8 block table | rows 1 to 6 | Missing cells: A1 PRESENT, A2 larger, A4 no change from A2; any A1 NOT SHOWN (neither PRESENT nor ABSENT); A1 ABSENT with A2 NOT SHOWN; A1 PRESENT with A2 smaller than A1. |
| C4 | Sec 7.2 vs 7.3 | "break-even SD ... 0.85 at 8 per arm" vs "observed SD of its pair differences exceeds the break-even SD ... (0.85 ...; 0.43 for half)" | 0.85 and 0.43 come from the unpaired 1.51; the SD of pair differences is paired, where the same section uses 1.16: 1.29/1.16 = 1.11 (full) and 0.56 (half). The pilot threshold uses the wrong analysis. |
| C5 | Sec 4 lead vs table | "Every cell has 8 knockouts and 8 control littermates" | S1 and S2 have 4 controls. Table totals (36, 20) are consistent with 4. |
| C6 | Sec 8 block table vs Sec 5 | "read on log DI only" vs "the primary R3 at that age is then the PDGFR-alpha-positive fraction" | If P6/P7 CC1 is under the floor, log DI is undefined and rows 1 to 4 (A1 column) cannot be read as written. |
| C7 | Sec 7.1 vs Sec 8 | "the litter-matched analysis needs at least 7 pairs" vs "fewer than 5 knockout-control pairs survive" and PRESENT needing only "raw p at most 0.05" on the litter analysis | Seven pairs are justified by Holm on the litter test, but the PRESENT rule applies no Holm to it and the floor for survival is 5 (min p 0.031). The 7 and 5 do not agree. |
| C8 | Sec 4 Stage 1 vs A4 | "litter becomes the unit for A4 and the table of Section 7 does not apply to it" | If dosing goes through the dam, 8 knockouts per arm is about 5 litters, below the 7 units declared necessary; no replacement size is given. |
| C9 | Sec 5 vs Sec 12 | "no extra animals" ; "frozen on animals of another litter" (Sec 9) ; "(no animals needed)" | The age series and floor are said to need no extra animals, the detection thresholds need animals of another litter, and the preparation step says no animals. Which animals supply each is unclear. |

Minor notes (no numeric error): printed 0.53 vs recomputed 0.52; 0.89 vs 0.885.

## 4. NEEDS

| id | location | quoted fragment | item |
|---|---|---|---|
| N1 | Sec 2, 3 | "Neuron-targeted line", "Germline null" | Mouse lines, alleles, Cre driver, background, transfer agreement, animal permits for pup surgery and anticonvulsant dosing. |
| N2 | Sec 6.1 | "Continuous video ... from P4" | Cameras, infrared lighting, storage and scoring software for about 120 animals. |
| N3 | Sec 6.3 | "video-EEG, implanted from P5 to P7" | Pup-sized electrodes, stereotaxic frame, tether or telemetry, anaesthesia protocol. |
| N4 | Sec 4 | "one class of anticonvulsant chosen by the laboratory" | Compound, vehicle, route; an exposure assay for "ideally measured". |
| N5 | Sec 6.1 | "scored blind" | A scoring manual and a trained blind scorer. |
| N6 | Sec 5 | "a drop of trunk blood" | A glucometer validated for neonatal mouse drops. |
| N7 | Sec 5 | "split by weight into two aliquots" | Microbalance and handling protocol for very small frozen tissue. |
| N8 | Sec 5 | "sterols by mass spectrometry with isotope-labelled internal standards" | Platform, extraction, standards, limits of quantification per sterol and age; a core or vendor. |
| N9 | Sec 2, 5 | "antibody choice and validation are the laboratory's" ; "stimulated cells for STAT" ; "GSK-3 is inhibited ex vivo" | Antibodies (GSK-3 beta pSer9/pTyr216, beta-catenin phospho, pSTAT1/3, Akt, NeuN, Olig2, CC1, PDGFR-alpha, WWOX, GFAP, Iba1), a stimulated cell lysate, an ex vivo GSK-3 inhibitor; none named. |
| N10 | Sec 5 | "total-protein normalisation" ; "every litter on one gel or plate" | Gel or plate format and a total-protein stain not specified. |
| N11 | Sec 9 | "fixed detection algorithm and thresholds frozen on animals of another litter" | Image-analysis software, imaging system, section thickness; extra animals. |
| N12 | Sec 5 | "DNA per aliquot" | A DNA quantification method compatible with the lipid extraction. |
| N13 | Sec 7 | "exact noncentral t and exact permutation counts" | Software for exact stratified permutation; the script is not supplied. |
| N14 | Sec 4 | "53 to 68 litters" | Breeding capacity and a genotyping pipeline for Stage 2. |

## 5. CLINICAL

None found. Places checked: header paragraph ("Not medical advice ... No drug amount, schedule or concentration is given"), Sec 1 ("does not ask the laboratory to do: choose a drug"), Sec 4 A4 (anticonvulsant class chosen by the laboratory; lithium- and valproate-class excluded as a design reason, no dose), Sec 10 ("JAK- and GSK-3-directed compounds would fall to symptom-level probes as a premise for this stage": a programme premise, not a treatment recommendation), Sec 3 step 6 (no human age mapping), Sec 10 last row ("a human-age window, therapeutic benefit" listed as not shown). No statement addresses a patient or family; no dose is given.
