# Cold read of the Stage 1 myelin brief (read from BRIEF.md only)

## 1. Answer first

Counts: QUESTIONS 12, TERMS 7, CONFLICTS 7, NEEDS 12, CLINICAL 0 (none found).

Five items that would most delay a start:
1. N1/Q1: the compounds, strain and exposure are not in the document. They are in an "order sheet" I do not have. I cannot choose a route, window or exposure with no starting point, and the document gives no safe range.
2. N2/Q2: Section 14 (later ages, CC1/ASPA at P14, Stage 2) is cited several times and the document ends at Section 13.
3. N3/Q4: no numeric tolerance, no "verified" engagement floor and no activity-index validation. All are left to the lab, so the lab must develop and calibrate them before animal 1 (calibration animals "the laboratory's own number").
4. N4: the sentinel and engagement slice assay (AMPA-evoked response in P8 slices) and a matched-activity calibration both need method development. The brief gives no protocol for either.
5. C1/Q3: the age window is stated inconsistently (P7 to P17 in Section 1; P0 to P21 in Section 13; exposure window "the laboratory's choice"). The exposure window and the pulse age for the EdU cohort are also left open.

Could you start without a call: **only with named gaps closed** (order sheet, Section 14, the lab's pre-declared choices of Section 12, and the C1 and C4 conflicts).

References not available to the laboratory: the order sheet; Section 14; "the optional script" for Section 8 (not supplied); the programme's "outcome map" and "pre-mortem" (Section 10, 11); the programme's withheld expectation (Section 3); sources S1 to S9 (only the brief's summaries; I did not open any); "the funder".

## 2. Tables

### QUESTIONS
| id | location | quoted fragment | item |
|---|---|---|---|
| Q1 | Sec 2 | "the genetic background is stated by the funder in the order sheet" | Which background, compounds, classes? Where is the order sheet? |
| Q2 | Sec 2, 8.5 | "read at P14 only, Section 14" | Where is Section 14? What does the P14 arm and Stage 2 involve? |
| Q3 | Sec 4 | "The window of exposure is the laboratory's choice" | Any minimum duration or start age? Which of P2-P8 (S1) or P7-P17 (Sec 1) is meant? |
| Q4 | Sec 5 | "no tolerance is given here, by design" | Is any minimum acceptable instrument precision expected? What if the lab's tolerance is wide? |
| Q5 | Sec 6 | "a stated lower floor" | May the floor be any value? What E counts as meaningful engagement? |
| Q6 | Sec 4 | "Wild-type mouse pups of both sexes" | Is cross-fostering or a dam-only dosing allowed? Who decides when a compound can only go via the dam? |
| Q7 | Sec 4 | "a pre-written random list" | Who writes it, and is it concealed from scorers? How is the lab blind if arm codes are on the animal record and arms are dosed differently? |
| Q8 | Sec 7 | "genotype confirmation (wild type)" | Genotyping of what, if the strain is wild type? |
| Q9 | Sec 7 | "layer 4 of the somatosensory cortex (primary)" | Is layer 4 identifiable at P8 by a stated landmark? What section plane? |
| Q10 | Sec 7 | "a second scorer recounts a pre-declared share" | What share, what agreement statistic, what threshold? |
| Q11 | Sec 7 | "EdU pulse at a stated earlier age, long chase" | Is the survival-of-cohort read required or optional? Pulse age is left open. |
| Q12 | Sec 9 | "the permutation test is then run on the residuals" | Which model, and how are residuals permuted with litter blocks? |

### TERMS
| id | location | quoted fragment | item |
|---|---|---|---|
| T1 | Sec 1 | "O1 or O4" | O-labels used before Sec 10 defines them (defined in Sec 2 only as "O1 to O7 (Section 10)"). |
| T2 | Sec 4 | "(optional) C2" | C2 is an arm; in Sec 9 "C2: C against V" is a contrast. Same symbol, two meanings. |
| T3 | Sec 3 | "TCF7", "Enpp6", "BCAS1" | TCF7 is not defined. |
| T4 | Sec 4 | "SV2A-ligand class" | Not defined; no named compound. |
| T5 | Sec 4 | "sentinel" | Defined only implicitly (Sec 6). |
| T6 | Sec 2 | "I1, I2, I3" | Case labels appear in Sec 5 only; "UNCONFIRMED" defined as a feasibility mark, but used also for evidence statements. |
| T7 | Sec 10 | "[E:S#]", "[P:S#]", "[N]" | Source depth labels (BODY, ABSTRACT) defined only in the Sec 13 heading. |

### CONFLICTS
| id | location | quoted fragment | item |
|---|---|---|---|
| C1 | Sec 1 vs Sec 13 | "between P7 and P17" vs "between P0 and P21" | Absence-statement age range differs. Exposure ends at P8 so P7-P17 also does not match. |
| C2 | Sec 4 vs Sec 8.6 | "Litters with fewer than 4 live pups" vs "Litters with 3 pups cannot give a sentinel" | Consistent only if sentinels come from 4+ litters; the 4-pup minimum leaves 0 spare, while 3 spare are claimed for 7-pup litters. Not a numeric error. |
| C3 | Sec 8.3 | "for a 15 percent change (0.140) ... for 10 percent (0.095)" | log(1/0.85)=0.163, log(1/0.90)=0.105. 0.140 and 0.095 are log(1.15), log(1.10). The brief mixes "lower" (26%, 20%: log(1/0.74)=0.301, log(1/0.80)=0.223) and "up" (15%, 10%). Quotients 0.093/0.080/0.121 and 0.063/0.055/0.082 follow from the printed 0.140/0.095. |
| C4 | Sec 1 vs Sec 2 | "a short script that reproduces them is optional" | The script is not supplied. |
| C5 | Sec 8.3 | "pooled over the three arms ... 1.74" vs "unpaired two arms ... 1.51" | Different df (21 vs 14) with alpha 0.0167; stated but not explained. Value holds (below). |
| C6 | Sec 4 vs Sec 8.1 | "8 engagement sentinels" vs "One pup per litter supplies the sentinel" | 8 sentinels from 8 litters, 4 V, 4 T; but V and T arms each have 8 counted pups, so "4 + 4" sentinels cover only half the litters for each arm. Consistent but means engagement in 4 T pups only. |
| C7 | Sec 4 | "it is before any seizure could occur in a wild-type mouse (there is none)" | Reads as unfinished; the comparator is "chosen and dosed so that it lowers brain activity by the same measured amount" and seizure is not applicable. |

### NEEDS
| id | location | quoted fragment | item |
|---|---|---|---|
| N1 | Sec 2 | "an order sheet also names the test compound and the comparator" | The order sheet, compounds, exposure route and vehicle are not supplied. |
| N2 | Sec 2 | "Section 14" | Missing section. |
| N3 | Sec 5 | "none has a threshold in this document" | Activity index method, validation and tolerance. |
| N4 | Sec 6 | "AMPA-evoked response (field or whole-cell, laboratory's choice)" | Slice electrophysiology rig, medium, stability criteria. |
| N5 | Sec 7 | "antibody clones and validation" (Sec 12) | Antibodies for BCAS1, Enpp6, Pdgfra, Olig2, CC3, NeuN, cFos, EdU detection; none named. |
| N6 | Sec 7 | "thresholds frozen on animals of another litter" | Extra pups of the same cross for detector freezing. |
| N7 | Sec 8.6 | "8 litters with at least 4 live pups" | Breeding colony and time-mated dams; number of litters beyond 8. |
| N8 | Sec 5 | "continuous video of each pup" | Video set-up and scoring definition of "twitch". |
| N9 | Sec 5 | "surgery and a recording set-up in pups of P6 to P8" | EEG method if chosen. |
| N10 | Sec 12 | "anaesthesia for slices, euthanasia and fixation" | All unspecified. |
| N11 | Sec 6 | "a measured exposure marker in plasma or brain" | Assay for a reference fraction; none given. |
| N12 | Sec 12 | "the optional script" | Script absent; statistical software for permutation and covariate-residual test. |

### CLINICAL
none found. Places checked: whole document, Sec 1 ("No amount, concentration, schedule or exposure value of any compound is given anywhere in this document"), Sec 4 (comparator), Sec 5 (matching), Sec 6 (engagement). The words "dose" and "amount" appear only as statements that none is given, and as "dosed" in the Sec 1 description of the comparator. "Class used clinically as an anti-seizure medicine" is a descriptor, not advice. Sec 10 states "no ... benefit or harm in any person".

## 3. ARITHMETIC

Python with numpy only; exact noncentral t by numerical integration over the chi variable (about 4-digit accuracy, my own implementation, not an exact closed form). Scripts: delegate_output/chk.py and chk2.py.

| Check | Brief | Recomputed | Result |
|---|---|---|---|
| 24 counted = 3 x 8 | 24 | 24 | held |
| 8 sentinels = 4+4; litters 8 | 8 | 8 | held |
| Dam design 24 litters | 24 | 3 x 8 | held |
| Pilot 4 litters x 3 pups = 12, 4 per arm | 12 | 12 | held |
| Spare pups 7 - 3 - 1 | 3 | 3 | held |
| Unpaired two-sided min p, k=4,5,6,8 | 0.0286, 0.0079, 0.0022, 0.000155 | 0.02857, 0.00794, 0.00216, 0.000155 | held |
| One-sided k=4 | 0.0143 | 0.01429 | held |
| Sign-flip k=5,6,7,8 | 0.0625, 0.0313, 0.0156, 0.0078 | 0.0625, 0.03125, 0.015625, 0.0078125 | held |
| Holm 0.0167 needs >= 7 litters | 7 | k=7 0.0156 <= 0.0167; k=6 0.03125 > | held |
| 0.05 needs >= 6 litters | 6 | k=6 0.031; k=5 0.0625 | held |
| Holm thresholds | 0.0167, 0.0250, 0.0500 | 0.05/3, /2, /1 | held |
| Break-even unpaired 6, 8, 10, 14 per arm | 1.80, 1.51, 1.33, 1.10 | 1.796, 1.507, 1.325, 1.100 | held (rounding) |
| Pooled over three arms, alpha 0.0167, 8 per arm | 1.74 | 1.738 (df 21) | held; note a two-arm test with df 14 at 0.0167 gives 1.806 |
| Paired 8 litters alpha 0.05, 0.0167 | 1.16, 1.45 | 1.156, 1.450 | held |
| log 26% lower, 20% lower | 0.301, 0.223 | 0.3011, 0.2231 | held |
| log 15%, 10% | 0.140, 0.095 | 0.163, 0.105 if "lower"; 0.1398, 0.0953 if "up" | not held as a like-for-like set (C3); the printed values are log(1.15), log(1.10) |
| SD limits 26%: 0.200, 0.173, 0.260 | printed | 0.199, 0.173, 0.259 | held (rounding) |
| 20%: 0.148, 0.128, 0.193 | printed | 0.148, 0.128, 0.192 | held |
| 15%: 0.093, 0.080, 0.121 | printed | 0.093, 0.080, 0.121 (from 0.140) | held from printed 0.140 |
| 10%: 0.063, 0.055, 0.082 | printed | 0.063, 0.055, 0.082 (from 0.095) | held from printed 0.095 |
| 14 per arm: 0.274, 0.203 | printed | 0.2736, 0.2027 | held |
| TOST success probability, margin 1.0, 1.25, 1.5, 2.0 SD | 0.235, 0.537, 0.772, 0.969 | 0.235, 0.537, 0.772, 0.969 | held |
| Reach, 20% margin at SD 0.10, 0.15, 0.20, 0.30 | 0.99, 0.76, 0.38, 0.03 | 0.99, 0.76, 0.37, 0.03 | held (0.38 vs 0.37, within integration rounding) |
| Reach, 26% margin | 1.00, 0.97, 0.78, 0.24 | 1.00, 0.97, 0.78, 0.24 | held |
| SD for reach 0.80: 20%: 8, 14, 20 per arm | 0.145, 0.196, 0.237 | 0.145, 0.196, 0.237 | held |
| 26%: 8, 14, 20 | 0.196, 0.265, 0.320 | 0.195, 0.265, 0.319 | held (rounding) |
| "coefficient of variation near 20 percent" for log SD 0.20 | near 20% | about 20.2% | held |

Not reproduced: nothing in Section 8; my noncentral-t values are my own numerical integration, not an independent exact library, so agreement is to rounding only. The Section 8.2 "k=4 floor 0.0286" for the satellite group is the same quantity as the unpaired k=4 check.
