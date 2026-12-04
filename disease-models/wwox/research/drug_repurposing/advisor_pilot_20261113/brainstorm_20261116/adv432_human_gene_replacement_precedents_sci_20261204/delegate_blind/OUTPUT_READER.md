# OUTPUT_READER: blind check of INPUT_MAP.md against SOURCE_LINES_ADV432.md

Scope: only the two named files were read. No PubMed, no web, no other repo file. Hypothesis level, not medical advice. S-numbers refer to the blocks in SOURCE_LINES_ADV432.md. A claim is one numeric, age, count, endpoint, safety or limitation statement in a cell. Pointers (PMC ids, file paths, receipt ids, PAPER numbers) are counted as CANNOT because no source block carries them, except where a block prints them.

## (a) Rows C1 to C13

### C1 (SMN1, presymptomatic, IV)
| Claim | Label | Source / note |
|---|---|---|
| Age at most 6 weeks | MATCH | S1 "<=6 weeks", S2 "within six postnatal weeks" (S4 says "<6 postnatal weeks") |
| 14 + 15 = 29 | MATCH | S1 (14), S2 (15), S4 (n = 14, n = 15, 29/29); sum recomputed: 29 |
| 29 also in PMID 37731145 | MATCH | S3 "29 babies" |
| Two-copy: sitting >=30 s by 18 months 14 of 14, 11 within window | MATCH | S1 |
| Survival without permanent ventilation at 14 months 14 of 14 | MATCH | S1 "All 14 ... All survived" |
| Three-copy: standing before 24 months 15 of 15, 14 within window | MATCH | S2 |
| Walking 14 of 15, 11 within window | MATCH | S2 |
| Comparator n = 23 (two-copy paper) | MATCH | S1 |
| Three-copy comparator size not in abstract | MATCH | S2 gives no comparator size |
| No SAE considered treatment-related (both papers) | MATCH | S1, S2 |
| No nutritional or respiratory support 14 of 14 (two-copy) | MATCH | S1 "No child used nutritional or respiratory support" |
| Body weight >=3rd percentile without feeding support to 24 months 10 of 15 | MATCH | S2 "ten (67%)". Not carried: S1 says 13 of 14 kept weight to 18 months |
| Bulbar composite 29 of 29 | MATCH | S4 |
| Delivery reach not reported | MATCH | nothing in S1 to S4 |
| Vector class AAV9 and "single intravenous administration" | CANNOT | S1 to S4 name neither capsid nor route (S9 first sentence mentions IV for <8.5 kg only). Needs the product label or full text |
| PMC ids, held pointer R50 to R53 | CANNOT | no block carries them |

C1: MATCH 14, MISMATCH 0, CANNOT 2.

### C2 (STEER)
| Claim | Label | Source / note |
|---|---|---|
| n = 126 (75 + 51) | MATCH | S7; 75 + 51 = 126 |
| Age 2 to under 18 | MATCH | S7 |
| Intrathecal, randomised, sham-controlled | MATCH | S7 |
| HFMSE LS-mean difference 1.88 (0.51 to 3.25), P = 0.0074, endpoint met | MATCH | S7 |
| At 52 weeks | MATCH | S7 "52-week" |
| AE, SAE, AESI "similar between groups" | MATCH | S7 |
| Transaminase "infrequent, most low grade and transient" | MATCH | S7 |
| Sensory symptoms 2 treated and 1 sham | MATCH | S7 |
| Review says "two notable cases ... suggestive of DRG toxicity" and omits the sham case | MATCH | S18 prints the quote and mentions no sham case |
| "symptomatic" | CANNOT | S7 says treatment-naive, able to sit, never walked; "symptomatic" is not printed |
| PMC12920101, XML path | CANNOT | not in blocks |

C2: MATCH 9, MISMATCH 0, CANNOT 2.

### C3 (STRENGTH)
| Claim | Label | Source / note |
|---|---|---|
| n = 27; age range 2.4 to 17.7 | MATCH | S8 |
| Previously treated (nusinersen or risdiplam), single-arm open-label, safety primary, no efficacy primary | MATCH | S8 |
| Intrathecal | MATCH | S8 |
| Any AE 27 of 27 | MATCH | S8 |
| Treatment-related AE 13 of 27 (48.1%) | MATCH | S8; 13/27 = 48.1% |
| SAE 4 of 27 (14.8%) | MATCH | S8; 4/27 = 14.8% |
| Thrombocytopenia 8 of 27 (29.6%) | MATCH | S8; 8/27 = 29.6% |
| Hepatotoxicity 4 of 27 (14.8%) | MATCH | S8 |
| DRG-suggestive signs 2 of 27 (7.4%) | MATCH | S8; 2/27 = 7.4% |
| No deaths | MATCH | S8 "No AEs leading to death" (narrower wording: AEs leading to death) |
| Review prints age cohorts 42 and 75, sham 29 and 51, "endpoint met" | MATCH | S19 (header "STRENGTH sentence as printed", text "n = 42, sham = 29 ... n = 75, sham = 51 ... was met"). The sentence that names the study is omitted in S18 and S19, so the attribution to STRENGTH rests on the S19 header |
| 75 and 51 are STEER's | MATCH | S7 |
| Review passage heading, "not edited here, reported to ADV", PMC id | CANNOT | not in blocks |

C3: MATCH 14, MISMATCH 0, CANNOT 1. Note: the review's cohorts do not add to anything shown (42 + 75 = 117; 29 + 51 = 80), and the map does not explain this. It is not an error in the map.

### C4 (SMART)
| Claim | Label | Source / note |
|---|---|---|
| Weight 8.5 to 21 kg, age not in abstract | MATCH | S9 |
| n = 24 | MATCH | S9 |
| IV, open-label, symptomatic | MATCH | S9. "single-arm" is not printed, but all three weight cohorts received the drug |
| Safety primary, motor secondary | MATCH | S9 |
| Most maintained or improved motor function | MATCH | S9 |
| 4 participants (all three-copy) new milestones | MATCH | S9 |
| Treatment-related AE 24 of 24 | MATCH | S9 "All participants had >=1 treatment-related AE" |
| Serious treatment-related AE 7 of 24 (29%) | MATCH | S9; 7/24 = 29.2% |
| Asymptomatic hepatotoxicity 20 of 24 (83%) | MATCH | S9; 83.3% |
| Thrombocytopenia 17 of 24 (71%) | MATCH | S9; 70.8% |
| No symptomatic hepatotoxicity, no DRG-related AE, no deaths | MATCH | S9 |
| Reach not reported / cargo not stated | MATCH | nothing in S9 |
| PMC11694182 | CANNOT | not in blocks |

C4: MATCH 14, MISMATCH 0, CANNOT 1.

### C5 (STRONG)
| Claim | Label | Source / note |
|---|---|---|
| 32 = 3 + 25 + 4 | MATCH | S32 (n = 3, 25, 4); sum 32 |
| Ages 6 to under 24 and 24 to 60 months | MATCH | S32 |
| Phase 1/2, dose-escalation | MATCH | S32 "phase 1/2, three dose levels" |
| Motor gain vs historic control in older cohort at one year | MATCH | S17, S32 |
| All 32 had AEs; one serious transaminase elevation; no deaths | MATCH | S17, S32 |
| Regulator hold on NHP DRG findings | MATCH | S17 "Concerns for DRG toxicity identified in NHPs ... FDA ... hold on further enrolment" |
| Quote "could not be modified sufficiently ... stopped before the high dose cohort was fully enrolled" | MATCH | S17 (the map's ellipsis drops only "it was") |
| Counts not re-checked against the review table; primary not opened | MATCH | S32 parenthetical states the same |
| Intrathecal route | CANNOT | S17 and S32 do not print the route (S17 contrasts with "earlier IV studies") |
| File and dossier paths | CANNOT | not in blocks beyond S32 header |

C5: MATCH 10, MISMATCH 0, CANNOT 2.

### C6 (CLN7)
| Claim | Label | Source / note |
|---|---|---|
| n = 4 | MATCH | S22, S20 |
| AAV9 with JeT promoter, intrathecal, single ascending dose, phase 1 open label | MATCH | S22 (title, type), S20 "AAV9/JeT-MFSD8" |
| Primary safety; secondary motor, neuropsychological, EEG, MRI | MATCH | S22 |
| Mullen, Vineland-3, GMFM, MRI declined; "to day 360, then plateau" | MATCH (scope caveat) | S22 prints "(to day 360, then plateau)" directly after Mullen only; the map attaches it to all four measures |
| EEG abnormal and unchanged | MATCH | S22 |
| Respiratory function and feeding preserved at 6 to 8 years vs G-tube dependence at 8 to 10 | MATCH | S22 |
| 3 of 4 families subjective myoclonic-seizure improvement | MATCH | S22 |
| 57 AEs | MATCH | S22 text. S22 also states Table 2 sums to 58 and the map does not carry that discrepancy |
| 2 judged possibly/probably related (vomiting; CSF pleocytosis) | MATCH | S22 |
| No grade 4 or 5 | MATCH | S22 |
| One participant on two immunosuppressants, asymptomatic CSF pleocytosis after steroid taper | MATCH | S22 |
| Three on three agents had none | MATCH | S22 (no positive ELISpot, normal CSF) |
| Serial nerve conduction showed no neuropathy | MATCH | S22 |
| Window "ideally pre-symptomatic" | MATCH | S22 |
| Weak promoter named as possible contributor | MATCH | S22 ("weak JeT promoter ... possible contributor to safety"); the word "minimal" is not in S22 |
| PMC12703863, doi 10.1016/j.ebiom.2025.106044 | MATCH | S22 |
| Receipt partial; figure panels and supplements not read | MATCH | S22 Evidence depth |
| Natural-history window comparison "ideally pre-symptomatic" repeated | MATCH | same S22 line |
| Age at treatment 4 to 5 years | CANNOT | S22 gives weights 15.5 to 24 kg and later ages 6 to 8, not ages at dosing |
| "scAAV9" (self-complementary) and "minimal" promoter wording | CANNOT | S22 and S20 say AAV9 and JeT only |
| Receipt id FTR-20261003-41314141-01 | CANNOT | not in blocks |

C6: MATCH 18, MISMATCH 0, CANNOT 3.

### C7 (SPG50)
| Claim | Label | Source / note |
|---|---|---|
| Age 4 years, single patient (n = 1) | MATCH | S21 |
| No clinical or electrophysiologic DRG toxicity | MATCH | S21 |
| No SAE through 12 months | MATCH | S21 |
| No appreciable anti-AP4M1 ELISpot response | MATCH | S21 |
| Safety primary, efficacy not primary | MATCH | S21 "primary endpoint was safety" |
| Reach not reported | MATCH | nothing in S21 |
| scAAV9 and intrathecal | CANNOT | S21 shows neither (the dose sentence that would carry them is omitted) |
| PMID 39358605, PAPER 167 | CANNOT | not in blocks |

C7: MATCH 6, MISMATCH 0, CANNOT 2.

### C8 (MPS I, ICM)
| Claim | Label | Source / note |
|---|---|---|
| AAV9, intracisternal (cisterna magna), single patient | MATCH | S23 §1 |
| Second year of life | MATCH | S23 §1 |
| No stem-cell transplant | MATCH | S23 §1 |
| CSF IDUA peaked about week 35 | MATCH | S23 §3 |
| Fell to 6.8% of control after immunosuppression weaning | MATCH | S23 §3 |
| CSF heparan sulfate did not rise appreciably | MATCH | S23 §3 |
| 23 AEs, 17 in year one, 16 of 17 possibly related to immunosuppression | MATCH | S23 §3. Part 2 says this was not re-derived; the map does not say so |
| Anti-IDUA antibodies rose after immunosuppression ended | MATCH | S23 §3 (peak 1:102,400 at week 85) |
| DRG toxicity not measured (no nerve conduction) | MATCH | S23 §2, §4, Part 2 |
| Reach not measured (no tissue) | MATCH | S23 §2 |
| Observation over more than 5.5 years | MATCH | S23 §3 "no neoplasms over >5.5 years" |
| "RGX-111" | CANNOT | S23 names AAV9.CB7.hIDUA only |
| "sustained neurodevelopment ... (authors)" | CANNOT | no S23 line states sustained neurodevelopment; S23 mentions age-equivalent scores in figures but no result |
| PMC13239742 | CANNOT | not in blocks |

C8: MATCH 11, MISMATCH 0, CANNOT 3.

### C9 (GAN)
| Claim | Label | Source / note |
|---|---|---|
| Participants older than 6 years | MATCH | S20 |
| scAAV9/JeT-GAN, intrathecal | MATCH | S20 "IT scAAV9/JeT-GAN" |
| MFM32 "possible benefit ... at some vector doses" | MATCH | S20 |
| "generally well tolerated, with few treatment-related SAEs" | MATCH | S20 |
| Enrolled AAV9-seropositive and seronegative participants | MATCH | S20 |
| n = 14 | CANNOT | S20 does not print a total (the "Four IT doses were tested in 14 participants" sentence is not among the blocks) |
| 2 + 4 + 5 + 3 = 14 across four dose levels | CANNOT | arithmetic is right (14); the breakdown is not in any block |
| Table range 3 to 99 | CANNOT | not in blocks |
| Expression across peripheral and central nervous systems in mice (PMID 29766026) | CANNOT | no block for that paper |
| JeT promoter chosen in the preclinical paper | CANNOT | same |

C9: MATCH 5, MISMATCH 0, CANNOT 5.

### C10 (AADC, GT-002)
| Claim | Label | Source / note |
|---|---|---|
| 16 screened, 2 failed anti-AAV2 titre, 1 consent withdrawn, 13 treated | MATCH | S14; 16 - 2 - 1 = 13 |
| Age 16 to 129 months | MATCH | S14 |
| Two youngest under 24 months | MATCH | S15 |
| Bilateral intraputaminal, MR-compatible cannula, phase 2 | MATCH | S5 |
| AAV2 capsid | MATCH (indirect) | S14 anti-AAV2 screen; S6 "rAAV2-hAADC" for the French cohort. S5 does not print "AAV2" |
| CSF HVA 22.5 to 55.3 nmol/L, n = 13 then 9 | MATCH | S5 |
| Milestones at 48 weeks (n = 12): head control 9, sitting 4, standing with support 2, walking 2 | MATCH | S5 |
| Natural-history cohort of 43 untreated, none reached a milestone, median age 7.2 years | MATCH | S15 |
| 260 TEAEs in 13 | MATCH | S5 |
| Dyskinesia 10 of 13 (76.9%) | MATCH | S16; 10/13 = 76.9% |
| Median onset 27.5 days, 12 of 16 events resolved | MATCH | S16 |
| No deaths | MATCH | S5 |
| Target is one nucleus (putamen) | MATCH | S5, S6 |
| French cohort of 6: recovery "did not correlate with the putaminal coverage volume", threshold effect | MATCH | S6 |
| French cohort GMFM-88, 18F-DOPA PET; frameless delivery, 2 patients | MATCH | S6, S27 |
| Two youngest "fastest and greatest gains", n = 2 against 11 | MATCH | S15; 13 - 2 = 11 |
| 21 serious events in 9 patients, 2 related to the product (dyskinesia, 1 patient) | CANNOT | S5 prints 260 TEAEs, 259 unrelated and one likely unrelated to the cannula; no SAE count. Table 3 or the Results SAE text would be needed |
| "no deleterious immune response" | CANNOT | not in blocks |
| PMC12925825 | CANNOT | not in blocks |

C10: MATCH 16, MISMATCH 0, CANNOT 3. Note: the MRI coverage and PET result belongs to the separate French cohort (S6, PMID 42389831), not to the n = 13 GT-002 trial. S5 says only that real-time MRI confirmed infusate coverage.

### C11 (MPS IIIA, AAVrh10)
| Claim | Label | Source / note |
|---|---|---|
| AAVrh10-SGSH (LYS-SAF302), intracerebral, AAVance, children | MATCH | S24 |
| Age and number not in abstract; report concerns one patient | MATCH | S24 |
| "near-normal development"; trial benefit-risk "will reveal" | MATCH | S24 |
| Lesions from 3 months, progression to 7 months, then stabilisation | MATCH | S24 (also "some regression", not carried) |
| No viral or immune cause, oligodendrocyte apoptosis, strong sulfamidase expression, hardly detectable heparan sulfate | MATCH | S24 |
| Authors' interpretation: local overexpression dysfunction of transduced cells near injection sites | MATCH | S24 INTERPRETATION |
| Preclinical: 78% (dog) and 97% (monkey) of volume above 20% over endogenous | MATCH | S25 |
| Expression level at the injection site mattered | MATCH | S24 |
| "stereotactic biopsy" | CANNOT | S24 says immunohistochemistry; the sampling method is not printed |
| PMC10270249 | CANNOT | not in blocks |
| Class H "halted, capped or narrowed" | MISMATCH | Map defines H as halted, capped or narrowed for a stated safety reason. S24 reports a lesion investigation and says "The AAVance trial results will reveal the potential benefit-risk ratio" (trial not reported as stopped or changed). The map's own cell says "trial outcome not retrieved" |

C11: MATCH 10, MISMATCH 1, CANNOT 2.

### C12 (TSHA-102)
| Claim | Label | Source / note |
|---|---|---|
| Part A ages 5 to 8 | MATCH | S10 |
| Part B ages 6 to under 22 | MATCH | S11 |
| Part A 6 participants | MATCH | S10 |
| Part B 12 treated at May 2025 cut (4 + 8) | MATCH | S11; 4 + 8 = 12 |
| All 6 acquired or regained at least one milestone unlikely in natural history (<6.7%, girls 6 or older) | MATCH | S10 ("highly unlikely"; the source adds ">=6 years") |
| Part B efficacy N = 10, 22 milestones, blinded video adjudication | MATCH | S11 |
| No treatment-related SAE, no dose-limiting toxicity | MATCH | S10 |
| Transient transaminase elevations, fever, lethargy | MATCH | S10 (pyrexia, lethargy) |
| Transient CSF NfL rises without decline | MATCH | S10 |
| scAAV9 truncated miniMECP2 with microRNA-responsive element; intrathecal lumbar | CANNOT | the dose sentence and vector description are not in S10 or S11 |
| Reach "unclear" which regions need targeting | CANNOT | not in blocks |
| Cargo or promoter mattered: truncation and autoregulatory element chosen to limit overexpression toxicity | CANNOT | not in blocks |
| Sponsor-sourced topline; PMID 38254921; PMC12864443 | CANNOT | S10 says "Topline Part A results released in 2024" only |
| Sections 4.1.1.2 to 4.1.1.5 locator | CANNOT | S10 and S11 cover 4.1.1.3 to 4.1.1.5 only |

C12: MATCH 9, MISMATCH 0, CANNOT 5.

### C13 (NGN-401)
| Claim | Label | Source / note |
|---|---|---|
| Intracerebroventricular route | MATCH | S12 |
| Arms 1 and 2 aged 4 to 10, arm 3 aged 11 or older | MATCH | S12 |
| Pivotal "arm 3 or older" | MISMATCH | S12: "Arm 4, the pivotal cohort, enrolls females aged >=3 years". The map's wording reads as arm 3, wrong on its face; it is probably "age 3 or older" |
| First four treated girls acquired 23 skills; <6.7% natural-history rate | MATCH | S12 |
| 10 to 100 times higher expression than lumbar IT in NHP | MATCH | S12 ("transgene RNA expression ... equivalent or even higher IT-L doses") |
| A participant died of complications of a hyperinflammatory syndrome despite steroids and immunosuppression | MATCH | S13 "succumbed to complications of the inflammatory syndrome"; HLH/MAS named in S13 |
| Infection screening added | MATCH | S13 |
| "one of 3 high-dose participants", "days after dosing", "the other two had none" | CANNOT | the sentences that would carry them are omitted in S13 |
| Three treated at the high dose; first four at the lower dose | CANNOT | S12 says "first four" only |
| High dose discontinued and maximum capped | CANNOT | omitted in S13 |
| AAV9 full-length MECP2 with synthetic expression-feedback circuit | CANNOT | not in S12 or S13 |
| Cargo or promoter mattered: regulated circuit against overexpression toxicity | CANNOT | not in blocks |
| Sponsor-sourced preclinical; PMID 40173263 | CANNOT | not in blocks |
| "juvenile cynomolgus" and "preclinical" | CANNOT | S12 does print "juvenile cynomolgus macaques" (counted in the 10 to 100 line); "sponsor" is not in S12 |

C13: MATCH 7, MISMATCH 1, CANNOT 7 (the last row is a note, not a separate count; sponsor label is folded into the PMID row).

## (b) Section 2, recomputed from the map's own rows

- **P1 (holds, conditionally).** Controlled evidence: C2 randomised sham arm; C1 matched natural-history comparator (n = 23, compared in the abstract, S1). That gives 2 rows, both SMA. But C10's row also prints a "natural-history comparator of 43 untreated children" (S15, which reads as discussion text) and C6, C12 and C13 cite natural history. The map separates them as "discussion only"; that is a defined line the map does not state in the table. If C10's comparator counted, the total would be 3 with one non-SMA and the prediction would fail. Holds only under the map's implicit definition.
- **P2 (holds, with an internal inconsistency).** Non-SMA n from rows: C6 4, C7 1, C8 1, C9 14 (unsupported, see C9), C10 13, C11 at least 1, C12 6 (18 with Part B), C13 4 + 3 = 7 per its own row. The P2 cell prints "3 or 4" for C13, which contradicts the row (4 low-dose + 3 high-dose = 7). Sorted with C11 = 1, C12 = 6, C13 = 7: 1, 1, 1, 4, 6, 7, 13, 14, median 5. With C12 = 18: 1, 1, 1, 4, 7, 13, 14, 18, median 5.5. The cell's "median 4 to 6" is not exactly reproduced (I get 5 to 5.5, or 3.5 to 4 using the P2 cell's own "3 or 4"). The verdict holds (median <=10, largest 18 <=30) however it is computed.
- **P3 (first clause refuted: follows; second clause holds: follows).** Rows printing a hepatic or sensory-ganglion count: C2 (sensory 2 and 1; transaminase qualitative), C3, C4, C5 (one serious transaminase elevation) = 4. Explicit negatives: C6, C7 = 2, total 6. C12 is qualitative (7), C8 is "not measured" (would give 8 only by counting a non-measurement, which is not an aggregate). So fewer than 8 on any reasonable count, and "refuted" follows. Second clause: C5 hold (S17) alone satisfies "at least 1 death or halt"; C13's death is supported by S13 ("succumbed") although "cap" is not. C11 "lesions" is listed in the "Death or halt" cell but is neither (S24 reports no stop).
- **P4 (verdict follows, but the exception list is incomplete).** CSF-route rows C2, C3, C5 to C9, C12, C13: no human regional read-out in the rows, so "holds for CSF-route rows" follows. "Fails as written (C10)" follows on the map's logic. But C11 (intracerebral) also has a human regional read-out at the injection site (biopsy expression and heparan sulfate, MRI lesions, S24) and the same logic would name it. The map names only C10. Also the C10 coverage and PET readout is the French cohort (S6), not the GT-002 trial (S5 says only real-time MRI confirmation). The verdict "fails" is unaffected.
- **P5 (verdict does not follow as written).** The prediction is about promoter cell-type restriction or cargo size named as mattering in at most 2 rows. The map's own count: cell-type restriction 0 rows; cargo size at most 1 (C12 "truncation", and the row does not say truncation was for size). Under the prediction's words that is at most 1, which means P5 holds. The map instead redefines the category as expression-level regulation (promoter strength, autoregulation, truncation, feedback circuit) and counts 4 to 5, then calls P5 "refuted as a count". That is a different quantity from the one predicted. In addition, 3 of those rows (C12, C13, C9) rest on cells that CANNOT be checked against the blocks (C9's own cell does not say the promoter "mattered", only that it was chosen). The finding "level control, not cell type" can be reported as a new observation; "refuted" should read "holds as written; a different, unpredicted category occurs in 4 to 5 rows".
- **P6 (holds, one gap).** Rows: C10 minimum 16 months, C8 second year of life, C6 4 to 5 years (unchecked), C7 4 years, C12 5 and over, C13 3 or 4 and over, C9 over 6 years. C11's age is "children, not in abstract", so P6 cannot be confirmed for C11; the map does not mention this.
- **P7 (E2 follows; E1 is stated weakly and counts a contrast the limits section forbids).** E2: C5, C11, C13 = 3 listed. C11 has no halt or narrowing in S24, so the supported count is C5 plus C13 = 2, which still meets "at least 2". E1: within-programme strata with printed ordering: C10 only (n = 2 against 11; recomputed 13 - 2 = 11, follows). C5 is also an age-stratified row (older cohort 24 to 60 months showed gain against historic control, S17, S32), which is evidence in the opposite direction to "earlier wins", and the map does not list it in this cell. The "cross-programme SMA contrast" (C1 against C2) is offered as direction support while the Limits section says such contrasts "are not a comparison".
- **P8.** The verdict cell reads "see section 3" and gives no verdict. Section 3 reorders one mouse question (3a), leaves 3b and 3c unchanged, retires none, closes none. That is consistent with P8, but the verdict is not stated in section 2.

## (c) Section 3

### (a) Age window
- PRECEDENT "only rows where children reached motor milestones inside the normal developmental window are C1": supported by S1, S2, S4 for C1; "only" is an absence over the other rows, none of which print the phrase.
- PRECEDENT "Every non-SMA row dosed after symptoms, from 12 months to adulthood ... against a floor-level natural history (C10, C12, C13) or a continued decline (C6)": partly supported (C6 S22, C7 S21 symptomatic baseline, C10 S14 pre-treatment symptoms, S15 floor). Not supported for C8 (symptom status not in S23) and C11 (age and status not in S24). "Adulthood" rests on C9's unverified "3 to 99" and C12's upper bound of under 22. The sentence says "every non-SMA row" and goes beyond the rows.
- INFERENCE "first seizures arrive at a median 5 weeks": S28 prints "onset ... cohort median 5 weeks"; it does not say first seizures. Stated as inference, but the word "seizures" is an addition.
- INFERENCE "no clinical row shows the outcome of treating after seizure onset in an epileptic encephalopathy": the map's own rows C6 (3 of 4 families report subjective myoclonic-seizure improvement, EEG unchanged) and C12 (S10 "seizure control was maintained or improved") report seizure outcomes after treatment of children with seizures. Whether CLN7 and Rett count as "epileptic encephalopathy" is not defined in the map. This sentence reads as a finding about absence; it needs the definition.
- INFERENCE "neonatal ICV at P0 to P5 prevents the phenotype": S31 gives survival to P40 and P300 and a "window (P0 to P5 only)"; "prevents the phenotype" is stronger than survival.
- The disclaimer "Mapping a mouse day to a human week is not supported ... I do not make it" sits next to a sentence pairing the mouse window with a human presymptomatic row; the pairing is a counterpart claim, not a day-to-week map, but the two sentences are close to inconsistent.
- "Effect on a held question: reorders": an editorial decision, labelled as an effect; the section header does say "inference, not finding".

### (b) Regional reach
- PRECEDENT "no CSF-route row has a human regional read-out (P4)": follows from the rows.
- PRECEDENT "human reach evidence is CSF enzyme or biomarker (C8, C10 HVA)": supported (S23, S5). C10 is intraputaminal; HVA is a CSF marker.
- PRECEDENT "non-human-primate vector-genome counts (PMID 42136830: roughly one vector genome per diploid genome ... qPCR ... sponsor paper)": S26 shows only "48 animals ... five studies"; the rest is omitted. CANNOT. This is labelled PRECEDENT but it is a non-human, non-clinical datum (the sentence itself says "vector DNA not expression or cell type").
- PRECEDENT "one human imaging measure (C10, local route) found recovery not proportional to coverage": S6 says "did not correlate"; this is the French cohort, not C10's trial.
- INFERENCE "RP-040 unchanged": consistent with S29 (provisional lean, not a result). The map's "hSynI cerebellum lowest" is not in S29 (S29 says synapsin promoter, per-region read, and does not name the lowest region). CANNOT.
- INFERENCE "lumbar intrathecal ... is the more widely used human route": an unsourced factual claim inside an inference. The list "(C2, C3, C5, C7, C9, C12)" assigns "lumbar" to rows whose routes are not printed in the blocks (C5, C7, C12 route CANNOT; C2, C3, C9 print "intrathecal" or "IT", not "lumbar"); C6 (intrathecal, S22) is omitted from the list.

### (c) Allele-class limit
- PRECEDENT "stratify immunosuppression by predicted residual protein (C6: three agents ... two ...; RL-GT-002)": C6 supported (S22); also C7 (S21) and C9 (S20 CRIM-negative cohort) support the idea. RL-GT-002 CANNOT. "the clinical programmes treat recessive loss-of-function states" is broader than the blocks.
- PRECEDENT "SMN2 ... gives a reduced normal protein, not a mutant one": no block says this. It is background knowledge inside a PRECEDENT bullet (from memory this is correct; unverified). "SMN2 copy number ... modifier of outcome size": S1 and S2 report different endpoints in the two cohorts (sitting vs standing and walking), so "outcome size" is an interpretation.
- PRECEDENT "AADC French cohort reports genotype-independent motor improvement ... allele classes not stated in the abstract": MATCH S6 for the abstract. But S14 (Table 1) prints DDC genotypes for the GT-002 patients ("Twelve different DDC variants"), so C10's allele classes exist in the full text the map says it read.
- UNKNOWN "no clinical row applies replacement on a background of a stable mutant protein (A5)": the map's own C6 row has one participant "predicted to have residual protein", and S14 lists allele-level genotypes for C10. Residual protein is not necessarily mutant protein, and A5 is stated as "rows as written", but the claim of absence is a reading of the abstract-level rows. Labelled UNKNOWN, which is the right label, but A5 reads as stronger than the rows support.
- ADV-428 sentence: MATCH S30 ("no direct WWOX datum, in either direction"; G372R organoid arm "no reference arm").

### (d) Endpoints
- PRECEDENT (i) milestone checklists with blinded video adjudication plus global-improvement scale (C12, C13): S11, S12, S10 support.
- PRECEDENT (ii) bulbar composite C1 post-hoc: S4.
- PRECEDENT (iii) respiratory support and feeding-tube dependence against natural-history comparator (C1, C6): C6 S22; C1 S1 names a comparator for sitting, not for support. Partly supported.
- PRECEDENT (iv) CSF HVA (C10), CSF enzyme (C8), CSF NfL as safety marker (C12): S5, S23, S10.
- PRECEDENT (v) HFMSE 1.88-point separation in 126 children: S7.
- INFERENCE "feeding, growth and swallowing domain of ADV-419 and seizure and EEG domain of ADV-413 are the two with a published precedent for a first readout": ADV-419 is not in any block; the "seizure and EEG" precedent is weak (C6 EEG unchanged, subjective seizure change; C12 seizure control "maintained or improved" qualitative). Stated as inference, but "published precedent" reads as a finding.
- INFERENCE "33 of 33 not walking, 33 of 33 not speaking": S28 MATCH.
- INFERENCE "no WWOX fluid marker (A6)": A6's grep result is not in the blocks (S23 §6 says "WWOX has neither" a CSF enzyme and substrate pair for MPS I, which supports the idea only).
- "that absence is a design input, not a result": correctly labelled.

Cross-programme contrasts: section 3 itself avoids calling C1 against C2 a comparison. Section 2 P7 does use it as support for E1, which the Limits section says it is not.

## (d) Dose, titre, concentration, amount, advice
- No dose, titre, concentration or amount of a vector or drug is printed in the map. Items I checked that come near the line:
  - C5 "(3 + 25 + 4 by dose level)", C12 "(4 + 8 by dose arm)", C13 "lower dose", "high dose discontinued and the maximum capped": these state that dose levels, a cap and an escalation exist; they carry no amount. The "maximum capped" phrase implies a regimen limit without a number.
  - C13 and 3(b) "10 to 100 times higher expression": a ratio of transgene RNA expression between routes (S12), not a dose.
  - C4 body weight 8.5 to 21 kg: an eligibility weight band, not an amount (weight-based dosing is background knowledge, from memory).
  - C6 "three agents", "two agents": counts of immunosuppressants, no amounts.
  - C10 "failed an anti-AAV2 antibody titre screen": no threshold printed (S14 prints one; the map omits it correctly).
  - C13 "infection screening added": a safety-process note from S13; no regimen detail.
- Treatment advice: none stated. 3(a) "a dose at or before 6 weeks would need a diagnosis before or at birth" is a conditional about timing within a hypothesis, and 3(a) "reorders" a research priority; neither is clinical advice. The word "dose" in "dosed at most 6 weeks after birth" refers to the event, not an amount.
- The header says "No individual-level record", yet C7 (one four-year-old male, single-patient trial), C8 (single patient, time course) and C11 (one patient) are single-patient reports with no identifiers; they remain class-level, but the header and the rows sit close together.

## (e) Weakest statements and limit contradictions

Three weakest statements:
1. **P5 "refuted as a count (4 or more)".** The predicted quantity (cell-type restriction or cargo size) is not the counted quantity (expression-level regulation); on the predicted wording the map's own counts give 0 and at most 1, so P5 holds. Most of the 4 to 5 rows rest on CANNOT cells (C12, C13 "cargo mattered" cells, C9 "chosen", C6 "possible contributor").
2. **C11 class H / E2 count "C5, C11, C13 = 3".** S24 reports a lesion mechanism and says the trial results will show the benefit-risk ratio; no halt, cap or narrowing is printed, and the map's own cell says trial outcome not retrieved. Without C11 the E2 count is 2, which still passes, but C11 is also placed in the P3 "death or halt" cell.
3. **3(a) "Every non-SMA row dosed after symptoms ... no clinical row shows the outcome of treating after seizure onset in an epileptic encephalopathy".** C8 and C11 symptom status is not in the blocks, and C6 and C12 report seizure outcomes after treatment; the sentence depends on an undefined "epileptic encephalopathy". The inference that the next question is post-onset reversibility is plausible but rests on this absence claim.

Runner-up: the C13 safety cell ("one of 3 high-dose participants", the other two none, cap) is the highest-stakes entry and is mostly CANNOT; the map itself carries it at review level (A4).

Contradictions with the map's own Limits and header:
- Limits: "Cross-programme contrasts ... are not a comparison" against P7's use of the C1 against C2 contrast as direction support for E1.
- Limits: "No figure or supplement of any paper was opened" against S23 Part 2 (the source for C8), which says figures 1 to 3 as pixels and Documents S1 and S2 were read. The Limits text is wrong for C8, or the map does not count dossier re-reads.
- Header "every number is from the cited source line ... never from memory" against C10 "21 serious events in 9 patients", C13 "three at the high dose", C9 "14 ... 2 + 4 + 5 + 3", whose lines are not in the blocks I was given. This may be a limit of the blocks (dose-sentence omissions), but I cannot confirm it.
- C6 "57 adverse events" is carried without the S22 note that Table 2 sums to 58, though the Limits make no claim about reconciling counts.
- C8 "16 of 17" is carried as a number in the map; S23 Part 2 says it was not re-derived.
- P2 "3 or 4" for C13 against the C13 row (4 + 3 = 7).

## From memory, unverified (not counted as mismatches)
- I recall the NIH GAN intrathecal trial enrolling 14 participants; this would agree with C9's total, but no block states it.
- I recall eladocagene exuparvovec using an AAV2 capsid; consistent with C10.
- SMN2 yields a reduced amount of full-length SMN protein rather than a mutant product; consistent with the map's 3(c) sentence.
- RGX-111 is, from memory, an AAV9 IDUA product for MPS I; consistent with C8.
- DDC variants such as c.714+4A>T are, from memory, splice variants, which are not stable mutant protein, so A5 might survive the S14 genotype list; not checked.

## Totals
MATCH 143, MISMATCH 2, CANNOT 38 (rows C1 to C13 only; the two MISMATCH are C11 class H and C13 "pivotal arm 3 or older"; sections 2 to 5 are assessed in (b) to (e) above and are not in these totals).
