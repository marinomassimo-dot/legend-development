# Cold read of BRIEF.md (laboratory view)

Read only BRIEF.md. No other repository file, web or PubMed. Arithmetic helper written in this folder: `check_arith.py` (numpy only; run with `python3 -I`).

## 1. Answer first

Counts: QUESTIONS 20, TERMS 14, CONFLICTS 9, NEEDS 16, CLINICAL 0 found (borderline items noted in the CLINICAL table).

Five items that would most delay a start:
1. The **order sheet** (vector design, ratio, Wwox line and background, contact) is not in my hands; "Without it no work can start" (Q1, N1).
2. **Class L** must be found in our own colony first; no criterion for "shortened survival" and a class-finding step "not counted in this design" (Q2, N2).
3. **Mode G vs R** decision depends on a rapid P0 to P1 genotyping assay we would have to build and validate (Q3, N3).
4. **Antibody validation A1 to A4** (human vs mouse equal detection, second epitope, epitope positions, null floor, standard curve) all before the first animal (N4, N5).
5. **Statistical model and tests are not stated** (what "interval" is computed from, which unit for Q3, how blot and litter blocks enter), so the locked analysis file cannot be written (Q4, Q5, Q6).

Could you start without a call: **only with named gaps closed** (order sheet; class L evidence; analysis model; common-unit definition; fill rule for spare animals).

Reference not available to the laboratory: order sheet; `design_table_adv414_standalone.py`; `design_table_adv414.txt`; S1 to S6 papers (cited, not opened); S7 (ADV-412 evidence map, the document says it is not available); S8 (antibody census, not available); the "held map" and "blind critic of ADV-412"; Section 15 (announced, does not exist yet). The Section 8 numbers were reproduced here without the script.

## 2. Tables

### QUESTIONS

| id | location | quoted fragment | item |
|---|---|---|---|
| Q1 | header, §2 | "Without it no work can start." | Order sheet not supplied; need capsid, promoter, CDS identifier, line, ratio, contact. |
| Q2 | §4 Vector | "L must be a class that in the laboratory's own hands leaves null pups with shortened survival" | What survival counts as "shortened" (first death day, median)? How many nulls and how long in the class-finding step? Who chooses H once L is found (2.14 or about 2)? |
| Q3 | §4 Genotype | "a rapid assay on a tail or toe sample at P0 to P1, UNCONFIRMED" | Which assay, turnaround, acceptable error? What decides G versus R if feasibility is marginal? |
| Q4 | §6 | "evaluated in the natural-log scale per animal ... one-sided 95 percent bound" | What model produces the bound (t on per-animal logs? mixed model with blot and litter blocks)? §5.1 says blot "enters the analysis as a block", §7 says animals are independent: which? |
| Q5 | §5.1 / §6 Q3 | "the primary analysis uses the age-matched unit" | Q3 compares P10 with P30 level: in age-matched unit (fraction of W of same age) or common unit? RAMP could differ by unit. |
| Q6 | §8.4 | "with k animals per cell and σ the between-animal SD of the log ratio" | Test form behind the reach figures (one-sample on per-animal log ratio, df = k-1?). I reproduced the numbers only under that assumption. |
| Q7 | §5.1 | "one pooled wild-type lysate of one age and one region, made once" | Five regions are read: one common lysate for all, or one per region? A cortex lysate cannot be the denominator for cerebellum. |
| Q8 | §4 Arms table | "4 (scheduled 5 at P20 and P30: one spare)" | If all five survive, is the fifth harvested, analysed, or discarded? Which four are "counted"? Chosen how, blind? |
| Q9 | §4 | "the age of harvest is assigned after genotype is known (at the latest by P5)" | How is a P5 harvest assigned "by P5" in practice? What if a pup assigned to P20 dies at P12: reassigned or recorded as exit? |
| Q10 | §4 | "Never more than one animal of a litter in one cell where the supply allows" vs §7 "if an animal pair from one litter lands in one cell it is recorded" | Which rule when litter has 1.75 nulls on average; is this a constraint or a report? |
| Q11 | §6 Q4 | "the lower bound of the ratio of ratios exceeds 1 and the point estimate exceeds 2" | Reach of Q4 is not computed in §8. Which variance (cerebellum and cortex of the same animal, two ages, independent animals)? |
| Q12 | §6 Q6 | "in a region and age where Q5 holds" | Q5 is defined for cortex at P30 and weight at P10 only. How does Q6 apply to other regions and ages? |
| Q13 | §5.2 | "a count of at least a stated number of nuclei per field is stated before the first animal" | No number given; what is the minimum for share at 3 sections per region, 5 regions, 3 stains? |
| Q14 | §5.2 | "Purkinje cells (calbindin-positive somata, WWOX among them)" | Denominator and threshold for Purkinje share; how many cells per animal? |
| Q15 | §5.3 | "vector genome copies per diploid genome (a host-reference gene on the same sample)" | Which reference gene; absolute (ddPCR) or qPCR with standard? Copies "investigated only": how is a regional difference called "present"? |
| Q16 | §5.4 A3 | "equal signal within a bound the laboratory states" | Bound is ours, but what bound would the authors accept for "comparisons to wild type" to stay valid? |
| Q17 | §4 Timeline | "weigh every animal daily from P2 to its harvest (a minimal handling)" | Is daily handling of injected pups acceptable to dam acceptance and for N and W arms, and does it apply to the P5 cell from P2 only? |
| Q18 | §4 Arms, Sham | "vehicle injected as T" | Vehicle composition, one or both classes' volume, which class is mimicked? |
| Q19 | §7 | "milk spot at harvest" | Required, how scored? |
| Q20 | §6 V2 | "cerebellum / cortex protein ratio is below 1 in both classes" | Below 1 on point estimate or on a bound? With n = 4 and held values 0.13 and 0.04, V2 as written is nearly always passed; is that intended? |

### TERMS

| id | location | quoted fragment | item |
|---|---|---|---|
| T1 | §3 Table notes, §6, §8 | "reach" ("reach of the near-parity statement") | Used as power or probability of SHOWN; never defined in §2. |
| T2 | §2 | "**Cell** = one arm at one age." | Collides with biological cell ("per-cell level", "cells" in sections). |
| T3 | §1 | "the held study" / "held" values | "held" never defined (read as: carried by the programme from sources). |
| T4 | §3 | "[HELD-ANALYSIS: two earlier readers agree on all 32 printed numbers" | "earlier readers", "programme", "ADV-412", "blind critic" undefined. |
| T5 | §3 | "closure" ("Fraction of the gap between untreated null and wild type closed") | Formula for the fraction not given. |
| T6 | §5.5 | "stratum E" | Defined only by implication from "Early-exit animals". |
| T7 | §4 | "**bridge**" | Defined in the same paragraph, but the "held regional pattern" is not stated as a list. |
| T8 | §4 | "referenced to lambda" | Lambda (skull landmark) not defined. |
| T9 | §3 | "hSynI" / "FVB" | Not defined; FVB only as "background". |
| T10 | §14 | "spike-wave rate", "sentinel littermates" | Not defined; spike-wave readout has no method. |
| T11 | §7 | "milk spot" | Undefined. |
| T12 | §8 | "d", "σ", "k", "degrees of freedom" | d is the standardised difference only by context. |
| T13 | §10 | "pre-mortem" | Undefined. |
| T14 | §2 | "Per-cell level ... median of the same measure in wild-type tissue" | Median over which W cells: all NeuN-positive, or WWOX-positive only? |

### CONFLICTS

| id | location | quoted fragment | item |
|---|---|---|---|
| C1 | §8 first paragraph | "(median 0.32; cortex 0.29 for L ..." | Recomputed log SDs: cortexL 0.294, cortexH 0.152, hippL 0.349, hippH 0.322, midL 0.340, midH 0.188, cbL 0.189, cbH 0.499 (range 0.152 to 0.499 held; the 0.29/0.15/0.35/0.32/0.34/0.19/0.19/0.50 values held). **Median is 0.308 (mean of 0.294 and 0.322), not 0.32.** |
| C2 | §3 | "all 32 printed numbers" | The table shows 20 numbers (4 null, 8 means, 8 SDs). The remainder is not visible; cannot check. |
| C3 | §2 vs §3 | "protein level is roughly share multiplied by per-cell level" | Per-cell level is relative to W, share is absolute (W share not 1; S2 shares were 52 to 62 percent). The product equals protein relative to W only if W share is 1 or share is also relative. |
| C4 | §3 K row vs §6 Q3 | K predicts "L / H protein ratio lower at P5 to P10 than at P30"; Q3 tests "log(P10 level / P30 level)" per class | Q3 does not test the L/H ratio over age that K and O4 use. |
| C5 | §6 Q6 | "in a region and age where Q5 holds" vs Q5 "cortex protein at P30 ... weight at P10" | Q5 is not defined per region and age. |
| C6 | §8.3 vs §6 | "exact two-sided noncentral t at alpha 0.05" | Power uses two-sided 0.05 two-arm test; decision rules use one-sided 95 percent bounds and, for Q2/Q4, ratios of per-animal values. The d values do not apply to the §6 statements directly. |
| C7 | §4 Genotype | "age of harvest is assigned after genotype is known ... within arm, so that each cell fills" vs "scheduled animals are those picked, before any result" (§2) | Allocation after deaths could be result-dependent. |
| C8 | §1 vs §5.5 | "weight, clasping and glucose, which can be measured in the living pup" | Glucose is "at harvest, before tissue" (terminal) and clasping only for P20 and P30 animals; so P5 to P15 cells have only weight. |
| C9 | §2 S1 / §13 | "S1 ... **BODY** (complete read ...)" vs §3 "HELD-ANALYSIS: ... PMC text served has no figure legends" | Same source carries two depth labels. |

### NEEDS

| id | location | quoted fragment | item |
|---|---|---|---|
| N1 | header | "a one-page **order sheet**" | The sheet itself; the vector; the null line with its background. |
| N2 | §4 | "a short class-finding step (null pups, survival to about P30...)" | Vector in two preparations, titration run, animals not budgeted in the 64. |
| N3 | §4 | "rapid assay on a tail or toe sample" | Genotyping protocol and primers (mode G). |
| N4 | §5.4 | "a second anti-WWOX antibody of a different epitope" | Two validated anti-WWOX antibodies plus recombinant human and mouse WWOX; anti-NeuN, calbindin, optional Olig2/GFAP/S100B/Iba1. |
| N5 | §5.1 | "standard curve ... pooled wild-type lysate" | Total-protein stain system, imager, linear-range data for five regions at ages from P5 (very small tissue). |
| N6 | §4 | "Bilateral ICV at P0 to P1" | Stereotaxic or free-hand protocol for newborns, volume, rate, anaesthesia; "belong to the laboratory". |
| N7 | §5.3 | "vector genome copies per diploid genome" | qPCR or ddPCR primers/probes for the transgene and a host reference. |
| N8 | §5.2 | "automated" or "manual" counting | Imaging system, analysis software, thresholding method frozen on null sections. |
| N9 | §8 / §12 | "the statistical software" | Software and script for exact noncentral-t and permutation checks; the design script is not supplied. |
| N10 | §5.1 | "landmark the laboratory writes down" | Dissection landmarks for five regions at P5 to P30; brainstem and midbrain boundaries. |
| N11 | §4 Arms | "N ... P20 as well, if animals are alive" | Null tissue at P20 and P30 does not exist in the plan; stored null lysate and sections of matched age are required. |
| N12 | §4 | "Mode R ... needs more litters" | Breeding capacity of 31 to 38 litters (34 to 57 with remedies); a breeding colony of heterozygotes ("breeding confound"). |
| N13 | §5.5 | "clasping scale", "glucose meter" | Scoring scale and a neonatal-capable glucose meter. |
| N14 | §4 Roles | "key holder who does not inject, harvest or score" | At least three people (key holder, injector, scorer) and neutral labelling system. |
| N15 | §12 | "humane endpoints and welfare thresholds" | Ethics approval and endpoints for pups; none supplied. |
| N16 | §8.2 | "re-runs the formula with its own colony values" | Own pups per litter and null fraction; a loss estimate. |

### CLINICAL

none found. Places checked: header paragraph ("No amount, titre, concentration, volume or schedule of any vector or compound is given anywhere in this document"); §2 Vector class ("never written here"); §4 Vector and Injection; §5.3; §12 ("absolute amount of each class (never entering this document)"); §9 and §14 (research decisions only). Borderline, not amounts: "H about 2 times L (held 2.14)" (a ratio only); "Bilateral ICV at P0 to P1" (route and age in a mouse, no volume); "anaesthesia or hypothermia" named without an amount. No advice to a person found.

## 3. ARITHMETIC

Method: Python with numpy only. Noncentral-t was done by numerical integration over the chi variable with a table-based normal tail (grid 40001 points); results below agree with the document to the printed digits, but they are an approximation by integration, not a library routine.

| Check | Result |
|---|---|
| Counted: T-L 5 ages x 4 = 20; T-H 20; W 15; N 3 ages x 3 = 9; total 64 | held |
| With Sham 2 ages x 3 = 6, total 70 | held |
| Scheduled nulls 4+4+4+5+5 = 22 per class; 22+22+9 = 53 | held |
| Mode G litters 53/1.75 = 30.3 -> 31; wild types 31 x 7 x 0.25 = 54.25 -> 54 | held |
| Mode R: L 22/0.25 = 88, H 88, uninjected max(15/0.25 = 60, 9/0.25 = 36) = 60, total 236; 236/7 = 33.7 -> 34 | held |
| Loss 10 percent: 53/(1.75 x 0.9) = 33.65 -> 34; 20 percent: 37.9 -> 38 | held |
| Extension to 6 per cell: counted 30+30+15+9 = 84; scheduled 32+32+9 = 73; 73/1.75 = 41.7 -> 42; mode R 128+128+60 = 316/7 = 45.1 -> 46 | held |
| Extension to 8 per cell: counted 40+40+15+9 = 104; scheduled 42+42+9 = 93; 93/1.75 = 53.1 -> 54; mode R 168+168+60 = 396/7 = 56.6 -> 57 | held |
| Pilot fill: 2 classes x 2 ages x 4 = 16 | held |
| Permutation floors: 2/C(8,4) = 0.0286; 2/C(6,3) = 0.1000; 3 per cell cannot reach 0.05 | held |
| Sham arm: 6 | held |
| Held ratios: cerebellum/cortex L 0.63/4.73 = 0.133, H 0.47/11.13 = 0.042; cortex H/L 11.13/4.73 = 2.353 ("about 2.4") | held |
| Share ratios S2: 51.7/55.9 = 0.925, 56.5/61.5 = 0.919 ("about 0.92") | held |
| Wild-type loss 100 - 71.8 = 28.2 ("about 28 percent") | held |
| Log SDs by lognormal rule (see C1) | held, except median 0.308 vs printed 0.32: **not held** |
| d at 80 percent power, two-sided 0.05: 3.071 (3), 2.381 (4), 2.024 (5), 1.796 (6), 1.507 (8) | held (by integration) |
| Break-even SDs ln(f)/d: k=4: 0.170, 0.291, 0.320, 0.368, 0.461; k=6: 0.226, 0.386, 0.424, 0.488, 0.612; k=8: 0.269, 0.460, 0.505, 0.581, 0.729 | held |
| "3 of 8 cells with log SD up to 0.29": 0.152, 0.188, 0.189 (cortexL 0.294 is above 0.291) | held; "7 of 8 at 6 per cell" (limit 0.386, only cerebellum H 0.499 above) held |
| Q2 one age, k=4, true 0.92: 0.84, 0.69, 0.42, 0.29 at sigma 0.08, 0.10, 0.15, 0.20 (computed 0.836, 0.685, 0.421, 0.291; 0.992 at 0.05) | held under assumption of one-sample t with df = k-1 (Q6) |
| Sigma for reach 0.80: 0.085 (k=4), 0.118 (6), 0.143 (8) | held |
| Conjunction over four ages, k=4: 0.97, 0.49, 0.22, 0.03; k=6: 1.00, 0.91, 0.65, 0.15; k=8: 1.00, 0.99, 0.89, 0.34 | held |
| Five ages, k=4: 0.96, 0.41, 0.15, 0.01 | held |
| Pooled alternative, k=4, df = 12: 0.969 (sigma 0.15), 0.838 (0.20) ("at least 0.84 even at 0.20" printed; 0.838 rounds to 0.84) | held, marginally |
| Q1 reach: true 0.13, sigma 0.6, k=4: 0.952; true 0.3: 0.982, 0.621, 0.374 at sigma 0.2, 0.4, 0.6 | held |
| Pilot thresholds 0.291 (two-fold at k=4) and 0.085 (Q2) match break-even and Q2 sigma | held |
| Exact noncentral-t values to library precision | could not reproduce exactly (no scipy); reproduced only by numerical integration, agreement to printed digits |
| "32 printed numbers" | not checkable from the document (20 shown), see C2 |

Cross-references (all checked):
- Sections cited (3, 4, 5, 5.1, 5.3, 5.5, 6, 7, 8, 12, 13, 14, 2): exist and mean what the sentence needs. **Section 15** ("will be added as Section 15") does not exist (announced as future).
- Q1 to Q6 used in §3, §6, §9, §11: consistent set. Q1 tested at P10, P15, P20, P30 (not P5) though O3 uses P5 and §8.4 "P5 added".
- V1 to V5: V1 to V5 each defined once and cited in §9/§10/§11 correctly; V2 cited with Q5 correctly.
- O1 to O7: all defined; §9 closing paragraph admits unmatched cases ("not settled"). Gaps: Q2 NOT SHOWN with point estimate at or above 0.8 (not in O2); RAMP in class H only or in L at non-cortex regions (not in O4/O5).
- A1 to A6: all defined in §5.4; "controls A1 to A6" in §11 and A1 to A3 in §12 match. A4 refers to "P10 and P30 cells"; consistent with arms.
