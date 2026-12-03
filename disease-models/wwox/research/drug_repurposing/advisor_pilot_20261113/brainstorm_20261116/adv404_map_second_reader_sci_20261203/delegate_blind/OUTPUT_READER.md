# Second blind reading of the ADV-401 map

Files opened: DELEGATE_BRIEF.md, INPUT_MAP.md, INPUT_CITED_LINES.md (all 521 lines, in two reads). No other file, no search, no web.

Notation. Cell id = section/outcome/column, with columns Prem (premises moved), Rows, Next, Surp (surprise), Earl (earliest time). S1 = RNA, S2 = slice, S3 = pup, S4 = combinations, S5/S5b = corrections and extra cases. Locators use key + L-number from INPUT_CITED_LINES.md. Kinds: (a) number or name differs; (b) consequence does not follow; (c) contradiction inside the map; (d) unlabelled inference inside an E or P cell; (e) other.

## 8. Findings table

| Id | Cell | Kind | Map text | Cited line | Conf |
|---|---|---|---|---|---|
| F01 | S1/N/Prem [P:B391] | d | "P1 becomes MEASURED in that host only" (only "P2 and P5 unchanged" is marked inference) | T365 L21: P1 "UNMEASURED". B391 L263 speaks of release, never of P1 becoming "MEASURED" | medium |
| F02 | S1/S/Next [P:A380,T372] | d | "an endogenous-allele arm for the NMD question (ADV-380: the minigene cannot test it, endogenous arm unconfirmed)" | A380 L33: "GUARDED as a limit (minigene cannot test it; endogenous arm unconfirmed) \| none; keep the sentence in the report header". The proposal column says none, so the next assignment is the map's own | medium |
| F03 | S1/O/Surp [P:B369,F1c] | d | "...which ADV-381's definition would score as V, not O" | F1c L25: V = "the wild-type construct does not give the normal band". B369 L70: wild type "also shows skipping or aberrant products". A wild type can show extra products and still give its normal band, so the V scoring is not stated | medium |
| F04 | S1/O/Rows vs S5 item 2 | c | O row: "[N] none closes until the frame of the largest product is read from sequence". S5.2: "R1 S, C or O: RP-015 ..., class E of the lever table, the 'two alleles, two drugs' argument" | T372 L45: the drop rows are for "Aberrant = null-like (or an unpredicted product)". Nothing says O (product unknown) drops them | medium |
| F05 | S2/C/Rows [P:T365,RP] | b | "one of the three falsifications listed for rank 2 (ADV-355) is not met" | T365 L62: falsifications are (1) "low native NAM block similar across cell types", (2) "no extra reduction of recurrence at matched charge", (3) reduced early inhibitory recruitment. Pattern C (pyramidal selective, larger NAM reduction) defeats both (1) and (2); (3) is not read by C. So "one" understates; two are not met | medium |
| F06 | S2/X/Prem [P:B373] | c | "P3 stays CONSTRUCTED" | Same cell: "reported per cell type" (B373 L73: "reported as measured, per cell type"). A row says "P3 gets a native number in this line". T365 L23: the missing piece of P3 is the native fraction in this window. X also measures it | medium |
| F07 | S2 side arm, AMPAR rows (row labels) | e | "prior 0.6", "prior 0.3", "prior 0.1" | No cited block contains these priors. F2f L88-L89 has E_GABA 0.75/0.25 and burst mapping 0.35/0.25/0.40. A382 L18 has silent shares 0.7, 0.1, 0.6, 0.8 for power, not priors | medium |
| F08 | S2 side arm, E2 Owner [E:B382] | e | Owner tagged "[E:B382]" | B382 L24-L30 names no owner; an E tag on an owner cannot be checked. The Owner column holds source keys elsewhere too (S1-S4) | low |
| F09 | S3/PRESENT/Rows [P:T365,RP] | b | "RP-054 resume condition (a pre-onset preparation or OPC counts) met for that readout" | RP-054: "Operator supplies per-animal myelin data, a Wwox-null pup preparation becomes available, or a held paper reports OPC stage counts in Wwox-null brain before seizure onset". B390 L204: Stage 1 is the conditional (neuron-targeted) cross; the null is Stage 2, optional. The paraphrase drops "Wwox-null" and "held paper" | medium |
| F10 | S3/UNINF/Next [E:A395] | d | "close design questions G1 to G4 ..." | A395 L7: the brief "cannot start the first harvest ... until four design questions are closed". These are conditions before the run, not stated as the response to an UNINFORMATIVE result | medium |
| F11 | S3/UNINF Rows+Surp vs S5b third bullet | c | UNINF row (via F3c): seizure before sampling = UNINFORMATIVE. S5b: "the animal moves to the post-onset class and the arm follows the 5-pair rule" | F3c L100: "a seizure is recorded in any sampled animal before the sampling age" gives UNINFORMATIVE; fewer than three animals per arm. B390 L216: event animal is moved, arm continues if 5 or more pairs. Not reconciled | medium |
| F12 | S4/R1 N x R3 PRESENT, Reading and Surprise | c | "a pre-onset difference in the null says nothing about G137E"; "PRESENT sterol readout in the null" | B390 L204: Stage 1 is the neuron-targeted line; "If the null pre-seizure arm is not run, the brief's conclusions apply to the neuron-targeted line only". S3 intro says the line must be named | medium |
| F13 | S4/R1 S or C x R2 E2, Reading [P:T372] | d | "the burst source then lies in NMDAR, GABA, coupling or intrinsic routes, which exist in any genotype (class-independent by mechanism)"; the row covers C but only discusses skipping | T372 L51 supports only "transfer step shortens". The rest is inference. B382 L26 also lists "synapses carry no AMPAR" | low |
| F14 | S4/R1 S or C x R2 E2, Surprise [N] | c | "it closes the G137E protein arms and the AMPAR route together" | S1/S/Rows: "If the normal product still dominates ... the arms narrow, they do not close"; the same row's Reading says "partial: the arms narrow" | low |
| F15 | S5b bullet 1 [E:B391] | a | "first-exonic-base control or 2-nt series fails: that host cannot release a normal, and the result is reported as host-dependent" | B391 L277: "that host cannot release a 'normal' ... and the result is reported as such". "host-dependent" is L263's label for NORMAL in one host and anything else in the other. No line gives it for a 2-nt series failure (L264: control must pass for a release) | low |
| F16 | S5 item 4 | c | "R2 A or B: the label of P3 (CONSTRUCTED to a number ...)" | Pattern C (and X, F06) also measure the native fraction. A, B, C, X all give a number | low |
| F17 | Header vs S6 | e | Header: "compounds are named by class". S6: "The soticlestat line ... not opened" | A named compound appears despite the stated rule. No amount is given | low |
| F18 | S2/A/Rows [P:B373] | d | "RP-059 answered on its GluN2A side" | B373 L70 does not mention RP-059. RP resume text for RP-059: "a subunit-resolved pharmacology of the Wwox slice bursts appears". A native-fraction result is not obviously burst pharmacology. The cell does not show this part is inference | low |
| F19 | S2/B/Surp [E:F2f] | e | "pyramidal fraction at or above 40 (my 0.05 to 0.12)" in the B row (B = 0.06) | F2f L91(a) is a wider event (pyramidal at or above 40, any PV/SST) than B (F2c L74: all three at or above 40, pairwise below 15). The E tag restates the number but the event differs from the row | low |
| F20 | S3/PRESENT/Prem [P:T365,B390] | b | "P8 if the neuron-normalised sterol marker passes" | T365 L28: P8 = "Sterol supply ... is limiting"; B390 L151: a PRESENT "would not show ... that a sterol fall limits myelination". "Moves" is not given a direction | low |

Count by kind: (a) 1 [F15]; (b) 3 [F05, F09, F20]; (c) 6 [F04, F06, F11, F12, F14, F16]; (d) 6 [F01, F02, F03, F10, F13, F18]; (e) 4 [F07, F08, F17, F19]. Total 20.

## 1. E and P cells (sections 1 to 3 main tables, plus the side-arm table)

| Cell | Tag | Verdict | Locator |
|---|---|---|---|
| S1/V/Prem | P:F1c,T365 | SUPPORTED ("stays UNMEASURED" is a light inference, visible as such) | F1c L25; T365 L21 |
| S1/V/Next | P:A380 | PART-SUPPORTED: repair-and-repeat is marked inference. A380 asks for one first-exonic-base variant of known outcome, a 226/228 standard and a no-RT lane; "pair" is in B391 L277 | A380 L110; B391 L277 |
| S1/V/Surp | E:F1f | SUPPORTED | F1f L63(d) |
| S1/N/Prem | P:B391 | PART-SUPPORTED: release only if NORMAL in both hosts with controls is stated. "P1 becomes MEASURED in that host only" is not (F01) | B391 L263; T365 L21 |
| S1/N/Rows | P:T372,B391 | SUPPORTED for RP-015 (gains arm, class E dropped), RP-057/058, RP-054b, RP-024/059/026/054 chain. RP-055 "keeps its G137E half" is a loose paraphrase of "G137E enters the question". "Nothing closes" is unmarked | T372 L11, L49, L54, L56, L57 |
| S1/N/Next | P:T365,B391 | SUPPORTED | T365 L64; B391 L268 |
| S1/N/Surp | P:B369,T365 | SUPPORTED. Quote of T365 drops "in patient cells". The inference is labelled | B369 L64; T365 L72 |
| S1/S/Prem | P:T375 | SUPPORTED for computed stop at 138 and the 212 issue; "P1 becomes MEASURED aberrant, null-like" is inference not marked (as F01) | T375 L21(ii),(iii); T375 L66 |
| S1/S/Rows | E:T372 | SUPPORTED. "(ADV decides)" is the map's own (T372 L11: "the held record has not decided") | T372 L11, L49-L57 |
| S1/S/Next | P:A380,T372 | PART-SUPPORTED: limit and RP-037 cell are stated; the next assignment is the map's own (F02) | A380 L33; T372 L11 |
| S1/S/Surp | P:F1f | SUPPORTED (drops the clause "the base rate ... too low") | F1f L63(a) |
| S1/C/Prem | P:F1f | SUPPORTED ("unpredicted product" is T365 L72) | F1f L63(c); T365 L72 |
| S1/C/Rows | P:T372 | SUPPORTED | T372 L45 |
| S1/C/Next | P:B369 | SUPPORTED | B369 L67 |
| S1/C/Surp | E:F1f | SUPPORTED | F1f L63(c) |
| S1/C/Earl | P:B391 | SUPPORTED, inference marked | B391 L280 |
| S1/O/Prem | P:F1c | SUPPORTED | F1c L29 |
| S1/O/Next | P:B369 | PART-SUPPORTED: "sequence it" is for the cryptic row; "sequence each band" is the map's | B369 L67-L68 |
| S1/O/Surp | P:B369,F1c | B369 part SUPPORTED; V scoring NOT SUPPORTED (F03) | B369 L70; F1c L25 |
| S2/V/Next | P:A380 | SUPPORTED | A380 L44 |
| S2/A/Prem | P:B373 | PART-SUPPORTED: "GluN2A-carried" is B373 L70; "P3 gets a native number replacing one of three transfers" is from T365 L23, not B373, and not visibly inference | B373 L70; T365 L23 |
| S2/A/Rows | P:B373 | PART-SUPPORTED: null NAM uninformative is B373 L70; RP-059 part is not (F18) | B373 L70, L78 |
| S2/A/Next | P:B382 | SUPPORTED as a reading ("investigated only"); that Stage 1 is "next" comes from A382 L10 | B382 L33; A382 L10 |
| S2/A/Surp | P:B373,F2f | SUPPORTED parts (E_GABA conditional, 0.25 not joint). "Surprise" framing is inference | B373 L77; F2f L88 |
| S2/B/Prem | P:F2f | SUPPORTED, but the event there is the wider one (F19) | F2f L91(a) |
| S2/B/Rows | P:B373 | SUPPORTED | B373 L71 |
| S2/B/Next | P:B373 | SUPPORTED | B373 L71 |
| S2/B/Surp | E:F2f | SUPPORTED as number (0.05 to 0.12); event differs (F19) | F2f L91(a) |
| S2/C/Prem | E:B373 | SUPPORTED ("P7" label is the map's) | B373 L72 |
| S2/C/Rows | P:T365,RP | PART-SUPPORTED: GluN2B-sensitive time component (T365 L73) and RP-019 resume text (RP) are true. "One of three falsifications not met" is wrong in count (F05); "which PV and SST fractions supply" is inference, and it is not applied to A and B although those also measure PV/SST (internal inconsistency, low) | T365 L62, L73; RP-019 |
| S2/C/Next | P:B382 | PART-SUPPORTED: B382 L45 is section 4. A382 L10 says matched-curve stages run only if Stage 1 shows a reduction or a rise; not said in the cell | B382 L45; A382 L10 |
| S2/C/Surp | E:F2f | SUPPORTED | F2f L91(b) |
| S2/X/Prem | P:B373 | PART-SUPPORTED: "reported per cell type, no label" is B373 L73; "P3 stays CONSTRUCTED" contradicts it (F06) | B373 L73 |
| S2/X/Next | P:A382,B382 | SUPPORTED, inference marked | A382 L9; B382 L39 |
| Side/E_GABA 0.75/Prem | P:A382,RP | SUPPORTED | A382 L13; RP-045; T365 L29 |
| Side/E_GABA 0.75/Owner | P:F2f | not checkable (no owner in F2f) | F2f L88 |
| Side/E_GABA 0.25/Prem | P:B373 | SUPPORTED | B373 L77; F2f L91(c) |
| Side/E1/Prem | P:B382,A382 | PART-SUPPORTED: B382 L30 (abolition does not separate E1 from NMDAR-regenerative drive) and A382 L13 supported. The same section B382 L48 also states "60 percent or more silent supports E1", which the cell omits. Row-label prior 0.6 is not cited (F07) | B382 L27, L30, L48; A382 L13 |
| Side/E2/Prem | P:B382,A382 | SUPPORTED. "(not for seizures in a person)" is B382 L48. The N part omits "synapses carry no AMPAR" and the K option of B382 L26 | A382 L11; B382 L26, L48 |
| Side/E3/Prem | P:B382,A382 | SUPPORTED | B382 L29, L48; A382 L11 |
| S3/PRESENT/Prem | P:T365,B390 | PART-SUPPORTED: phosphorylation not activity (B390 L151); P10 rule (T365 L30; B390 L128; A380 L8). P8 direction (F20) | as cited |
| S3/PRESENT/Rows | P:T365,RP | PART-SUPPORTED: engagement premise T365 L74; RP-017 clause matches RP text; RP-054 "met" not supported (F09) | T365 L74; RP-017, RP-054 |
| S3/PRESENT/Next | P:B390 / P:T375 | SUPPORTED. "beyond the RNA contrast" is an addition (T372 L55 holds a P47T sterol RNA contrast) | B390 L128; T375 L59; T372 L55 |
| S3/PRESENT/Surp | E:F3f | SUPPORTED | F3f L114(a) |
| S3/PRESENT/Earl | P:B390 | SUPPORTED (76, about 23 litters). "brief section 4" is not in the cited lines | B390 L62 |
| S3/ABSENT/Prem | P:B390 | SUPPORTED | B390 L126, L153 |
| S3/ABSENT/Rows | P:F3f,B390 | SUPPORTED | F3f L114(b); B390 L153 |
| S3/ABSENT/Next | P:B390 | PART-SUPPORTED (the "read A1 against A2" is the map's wording of the block table) | B390 L128 |
| S3/ABSENT/Surp | P:A395 | SUPPORTED number (0.23 at 1.0 SD); "would be a surprise" is inference | A395 L9; B390 L123 |
| S3/UNINF/Prem | E:F3c; P:F3f,T365 | SUPPORTED | F3c L100; F3f L114(c); T365 L26, L47 |
| S3/UNINF/Next | E:A395 | NOT SUPPORTED as stated (F10) | A395 L7-L12 |
| S3/UNINF/Surp | P:F3f | SUPPORTED | F3f L114(c) |

Inference visible? For P cells, the unmarked inferences are F01 (S1/N/Prem), the "P3" clause of S2/A/Prem, F18, F20, the RP-019 clause of S2/C/Rows. A reader would not tell these from restatement.

## 2. N cells that need a source or look wrong

- S2/V/Prem: "premise P12 names the one lineage" cannot be checked; the cited lines show P1-P10, P13, P14 only. "P7 stays single-laboratory" is not in T365 L27. F2c L72 also makes V from an unstable time control or GABA-block saturation, not only "platform not reproduced in other hands".
- S2/V/Surp: "published yield (1.75 slices per animal)": A380 L44 says "'1.75 per animal' is slices analysed per mouse in the published experiment, not shown to be a yield"; F2f L85 and A382 L10 call it published/printed yield.
- S2/X/Rows: "RP-059 stays waiting": RP-059 resume text is "a subunit-resolved pharmacology of the Wwox slice bursts appears"; the X result gives per-cell-type fractions, so the map should say why this does not meet it.
- S2/X/Surp: linking "high in interneurons only" to the "Maheshwari-type reading, B373 cross-cutting": B373 L75 ties that pattern to burst changes under partial block and GABA block, not to native fractions.
- S1/N/Earl: "three preparations in two hosts": B391 L262 says "over three preparations"; per host or in total is not stated.
- S4/R2 A x R3 PRESENT: "loses its subunit route only if the sterol difference persists to P13 to P17" is hard to follow. A GluN2A-carried burst removes the GluN2B route whatever the sterol readout does; the direction of the condition is unclear.
- S4/R1 N x R2 E2: "G137E has a protein" holds only for NORMAL in both hosts (S1/N/Rows); one-host N releases nothing.
- S1/V/Earl, S2/V/Earl: fine.

## 3. Unlabelled inference inside E or P cells (beyond F01-F20)

- S1/S/Rows [E:T372]: "(ADV decides)".
- S1/N/Rows [P]: "Nothing closes", "RP-055 keeps its G137E half".
- S2 intro sentence after [E:B373]: "Mouse, neuron-targeted deletion, neocortical slices; unit cell for fractions, slice for bursts, animal for the sample". The platform is T365 L23; the units are in no cited block.
- S2/C/Premises [E:B373]: the "P7" label.
- S4/R1 N x R3 PRESENT [P:T372]: "so a folded allele is not predicted to copy the null" is stronger than one held P47T contrast (T372 L55), and the same row's Surprise says "not an expectation".
- S5 item 3 [P:T365]: "becomes active"; T365 L108 says the mandate wording "should carry" the phrase.

## 4. Internal consistency

- F04, F06, F11, F12, F14, F16 above.
- Category N: ADV-381 defines N by two independent transfections or preparations (F1c L26); the brief's NORMAL needs three preparations and two hosts (B391 L262-L263). The map notes this in its first paragraph; fine.
- S1/N intro line: "N in one host only is 'host-dependent'". B391 L263 says NORMAL in one host and anything else in the other (so not only N elsewhere).
- S2/C outcome label "at matched charge" and Next "ADV-382 section 4": B382 L38 says "matched total charge" was undefined and replaced by two axes. The label keeps F2c's wording (F2c L73) without saying so.
- Probabilities in S1-S3 match F1f L61, F2f L85, F3f L112. Sums: 1.00, 1.00, 1.00.
- Owner column holds source keys in S1-S4 and side arms, not owners.

## 5. Section 5 and Section 4

- S5.1 [P:A380]: SUPPORTED (A380 L8, L112). "0 hits" is the map's own check, labelled.
- S5.2: RP-015 lead sentence SUPPORTED (T365 L104); "O" included contradicts S1 O row (F04); "107-nt shortfall" is the exon 5 length (T375 L21), labelled N.
- S5.3: PART-SUPPORTED (T365 L108 wording); see §3.
- S5.4 [N]: see F16.
- S5.5 [E:F5]: SUPPORTED (F5 L128).
- S5b bullets: 1 PART (F15; UNDECIDED rule SUPPORTED B391 L262; no-product-from-variant SUPPORTED B369 L69); 2 SUPPORTED (B382 L48; B373 L67); 3 SUPPORTED against B390 L216, L138 but in tension with F3c L100 (F11).
- S4 rows: R1 S or C x R2 E2 (F13, F14); R1 N x R2 E2 (N, see §2); R1 N x R3 PRESENT (F12, §3); R1 S/C x R3 ABSENT [N], "null-like against Q230P" mixes the S4 header question with the P2 allele; R2 A x R3 (§2); last row fine.

## 6. Safety scan

No drug amount, dose, regimen, concentration or exposure figure found. Numbers present are measurement thresholds and counts (percent silent slices, g at or above 0.9, rate ratio 0.65, animal and litter counts, probabilities). One compound is named (soticlestat, S6), a naming-rule slip but no amount (F17). Compound classes (NAM, competitive antagonist, JAK-directed, GSK-3-directed) appear as research premises; no sentence reads as treatment guidance (the map repeats "not for seizures in a person"). Individual-level detail: none found; "patient tissue" is generic and the variants and lines are allele or model names.

## 7. Missing outcome-to-decision cells (up to five)

1. RNA: the PARTIAL against COMPLETE split of an ABERRANT call at the median f of 1 minus L, and the small excess between 0.03 and L (B391 L262) with the statement that the next step is "not decided by this brief" (B391 L263); no decision cell for the first hours.
2. Slice: one or two sessions, all unreadable (scored V only at three or more sessions, F2c L72); what the laboratory does after session 1.
3. Slice: pyramidal NAM fraction above 25 and below 40 percent (X by F2c L75-L76) with a first action; and the precedence C, then B, then A, then X (F2c L71) that decides overlaps.
4. AMPAR arm: block not verified or only partly reached, and the E_GABA depolarising effect on the AMPAR readings (B382 L41), with a next step; also the burst-mapping sub-forecast (F2f L89: graded, threshold, neither) has no row.
5. Pup: three or four animals per arm, an early event in the first harvest, and "A3 shows no deficit (R3 only)" (B390 L126), each with a decision.

## 9. Partial-reduction coverage

- S1: a non-reference product at 5 percent or more in only one preparation (F1c N needs "no ... product above 5 percent in at least two"; S/C need the largest at or above 5 percent). The main table does not place it; S5b gives only the brief's UNDECIDED rule. A Delta between 0.03 and L (B391 L262) is also unplaced. Skipping at 5 to below 50 percent is covered by the S row note (normal still dominates).
- S2 main table: pyramidal fraction above 25 and below 40 percent, or at or above 40 with a pairwise difference of 15 points or more that is not C. By F2c these go to X, but the X row describes only "A without its second clause" and interneuron-high (F2c L76 also lists a low fraction in all types). The map does not state the rest of X.
- S2 side arm: silent share above 10 and below 60 percent is not covered. B382 L48 defines: 40 percent or fewer silent rejects E1; between 10 and 40, "E1 is rejected but E2 is not confirmed (a mixture)"; between 40 and 60, "nothing is concluded". Also at most 10 percent silent but rate ratio below 0.65, and a rise at some but not every level.
- S3: three or four animals per arm (F3c L100 "fewer than three"; F3c L103 treats three as UNINFORMATIVE; B390 L126 "fewer than 5" pairs); the map intro says five pairs without saying how three or four score. Raw p at or below 0.05 but Holm-adjusted p above it falls to ABSENT by B390 L122, L126, not stated in the map.

Closing: the map is mostly faithful to its cited lines, with 20 findings (no wrong figure in the E cells, but several P cells carry unmarked inference and a few cross-table conflicts).
