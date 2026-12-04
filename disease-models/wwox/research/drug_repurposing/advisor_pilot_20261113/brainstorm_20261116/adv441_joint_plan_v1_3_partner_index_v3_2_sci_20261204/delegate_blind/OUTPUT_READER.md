# Blind reader output on INPUT_INDEX_V3_2.md

Places are index line numbers (L11 = RNA row, L12 = interference row, L13 = myelin, L14 = slice, L15 = replacement, L16 = pup, L18 = questions, L20 = Sharing, L22 = Decisions).

## 1. Traceability

TRACED (line named):
- RNA 13 constructs, 39 = 13 x 3, 78 in two hosts: RNA:318; 13 constructs in round 1, first host: RNA:325.
- Interference: 4 qualification runs, 12 conditions per run, 48 in all: INT:77. 19 conditions per run for P47T and 27 for the other two, floor 3: INT:79, INT:122. Planning SD factor 1.73: INT:122, INT:147 (1.728). "k of 4 to 8": INT:145 and the 3-to-8 rule in INT:122. "At k = 3 unlikely": INT:145 (best case 0.70 at SD 0.06).
- Interference DERIVED: 48 + 57 + 81 = 186 (INT:79); 4 + 3 + 3 = 10 runs; 48 + 95 + 135 = 278 (INT:149); 4 + 5 + 5 = 14 runs. All correct.
- Myelin: 24 counted, 8 per arm, 8 litters: MYE:54; 8 sentinels (4 + 4): MYE:54, MYE:87; 24 litters through the mother: MYE:60; calibration pups: MYE:54. DERIVED 24 + 8 = 32. Correct.
- Slice: 11 + 11 + 35 = 57 slices and 33 animals, rho 0.5: S403:30; 33 slices from 19: S403:29; 74 from 43 at 0.68: S403:31; 100 from 58 at 0.45: S403:32. DERIVED: 33/1.75 = 18.9 gives 19, 57/1.75 gives 33, 74/1.75 gives 43, 100/1.75 gives 58 (yield 1.75 in ADD:55).
- Slice litters of knockouts, all eight values recomputed and correct. At 1.75 per litter: 19/1.75 gives 11, 33/1.75 gives 19, 43/1.75 gives 25, 58/1.75 gives 34. At 0.875 (7 x 1/8): 22, 38, 50, 67. The 1/4 rate is in PUP:62 and REP:161. The 1/8 rate is DERIVED from the index's own definition and is in no cited line.
- Replacement: 64 = 20 + 20 + 15 + 9 (REP:84); 4 spares gives 68 (REP:160, A1:143); 31 and 34 litters (REP:161: 53/1.75 gives 31, 236/7 gives 34); 34 to 38 at 10 to 20 percent loss (REP:161); first fill of 16 (REP:165). Late arm: 75, 66 scheduled nulls, 38, 38 (A1:135); 81 = 75 + 4 + 2 (A1:143); 42 and 48 (A1:143). Recomputed: 66/(1.75 x 0.9) gives 42, and /0.8 gives 48. Correct.
- Pup: 40 knockouts, 36 controls, 76 (PUP:62); 5 + 5 pairs (PUP:116); 24 + 20 = 44 (PUP:62); 18 and 53 to 68 litters (PUP:62, PUP:117). DERIVED: 40/1.75 gives 23; 40/0.875 gives 46. 24/0.195/7 gives 18; 24/(0.065 x 7) gives 53; 24/(0.051 x 7) gives 68. Correct.
- Sharing sums: 23 + 11 = 34, 23 + 34 = 57, 46 + 22 = 68, 46 + 67 = 113 correct. Coordination, without the late arm: 14 + 31 = 45; 18 + 39 = 57 (53/1.365 gives 39); 53 + 117 = 170 (53/0.455 gives 117); 68 + 149 = 217 (53/0.357 gives 149). With the late arm (66 nulls): 38, 49, 146, 185 give 52, 67, 199, 253. All correct as DERIVED from REP:161, A1:135 and PUP:117. The replacement terms 39, 117, 149, 49, 146 and 185 are in no cited line.
- Decisions: 25 + 3 = 28 and 18 + 3 + 7 = 28 correct. The Sharing counts 15 + 12 = 27 and 10 + 1 + 1 = 12 are correct.

NOT TRACED to the cited lines (cited line does not contain it):
1. L12: "at least two wells per condition"; not in INT:59-194.
2. L14: "27 animals at 0" (rho 0); not in S403:30 or ADD:55. S403:22 mentions only the rho 0 column.
3. L11: addendum figures 51 / 63 / 99 / 111 preparations, "3 of them the untreated parent", "four / five lines"; RNA:318 and 325 do not contain them. 222 nt is absent from RNA:318 (only 109 appears). "Second cell line needed after round 1 and before any NORMAL result (14.2)" is not in RNA:325, which cites 14.1 only.
4. L16: "S1 has 4 controls" (the 4 satellite controls); PUP:60 gives 4 only for S2. The 36 controls are consistent but S1 is CANNOT CHECK.
5. L18 Q3 and L20: the stored remainder is "at P17"; PUP:78 shows tissue and "4" but no age.
6. L13: "P8", and the order sheet and equivalence terms. CANNOT CHECK.
7. L20 and L22: the 27 / 15 / 12 rows, the 12 information requests, the 7 laboratory decisions and the 8 shares have no cited line. CANNOT CHECK.
8. L14: "28 to 32 weeks" and the allele facts come from an outside note. CANNOT CHECK.

Mismatches between the index and the cited lines:
- L7 "First fill / pilot pairs ... whose spread sets the later sample size": REP:165 and PUP:116 use the first fill only to pre-declare "underpowered / NOT SHOWN". The remedy (6 or 8 per group) is "not part of this brief". Only the interference brief sets k from spread (INT:122).
- L12 "186 conditions and 10 runs" excludes the qualification titration (5 conditions at three harvest times, INT:77, INT:149) and the extra wells for pull-downs and RNA reads (INT:79).
- L7 "margin M = the smallest shortfall": INT:122 has M as a ratio (0.80, never widened below 0.67), so widening lowers the number. The index definition reads the other way.
- L5 and L14: "33" is the animal count for the 57-slice sizing and also the slice count of the budget-only sizing (33 slices from 19 animals). The same number is used in two units.

## 2. Register

Reads as a request or as work to begin:
- L3 "answer the three questions below" (a request to answer, acceptable).
- L15 "ready for preparation, not for the first counted animal". This contradicts L3 "none is a request to begin work".
- L15 and L11 blocker cells ("vector manufacture, titration of both classes and injection set-up"; "the plasmid's sequence read, the cloning route and a capillary platform") read as a to-do list.
- L20 "Shares: antibody and counting protocols for three briefs; one anti-WWOX antibody panel ... a deletion check on slice remnants; the same rig definition ..." reads as proposed work.
- L18 Q6 "Which WWOX-null human host would it use or hold" asks for a choice, but it still reads as a question.

Reads as optional or deferred:
- L3 "four further questions (4 to 7) ... asked only if you hold the answer"
- L3 "fall due only if and when work on a brief is agreed, not now"
- L3 "the lists of funder and brief-owner decisions are not yours to answer"
- L11 "An optional separate addendum ... is not needed for these constructs"
- L15 "optional late arm", "if the gate fails the brief stands as printed"
- L18 "none a request to do work; an unanswered question blocks nothing else"

Questions 4 to 7 do read as questions (each ends in a question mark, none says "please do"). Q3 ("Can the stored remainder be dissected ...") is a question but implies a decision to store tissue.

## 3. Day one

(a) Replacement brief and late arm. First I would answer Q1 (null share), Q4 (earliest sign, survival) and Q5 (oldest ICV age). I could not decide from the page:
- how many class-finding animals to budget (outside the 64, no number);
- what "funder's choice of the main parity form" and "mode G or R" depend on;
- whether the observation step (6 untreated nulls followed daily, adding 6 animals and 4 litters, A1:31, A1:141) is needed. It is not on the page and not in 75 / 81 / 38.
I would misread "75 counted / 81 scheduled" as a ceiling. I would also read "ready for preparation" as permission to order vectors.

(b) Sixth brief. First I would answer Q6 and Q7. I could not tell:
- what a "functional readout per domain" has to show;
- what "pellet share" and the allele names (P47T, G372R, Q230P, "abundant-protein allele") mean;
- how many wells (at least 2 per condition, 48 conditions, hence at least 96 wells in qualification) one plate holds.
I would misread "186 conditions" as all of the work.

## 4. Length and load

No. The page is about 2,800 words with about 45 defined terms and a six-column table whose cells carry whole paragraphs. A laboratory can act on the three questions, but only after reading past the Terms, Sharing and Decisions text. Cut first: the Sharing paragraph and the Decisions paragraph (programme-internal, not the partner's to answer), then the Terms entries for funder-only items (order sheet, equivalence result, existing budget only, margin M), then the "Lines behind the numbers" footer.

## 5. Findings list

1. L15 "ready for preparation". Class: BLOCKING. It contradicts L3 "none is a request to begin work". Fix: "not ready for any work; sent for assessment".
2. L12 "at least two wells per condition"; L14 "27 animals at 0"; L11 "51 / 63 / 99 / 111", "222" and "14.2". Class: BLOCKING. These are NOT TRACED. Fix: add the line, or drop the number.
3. L12 186 / 278 conditions and 10 / 14 runs. Class: BLOCKING. They omit the qualification titration (INT:77, INT:149) and the extra pull-down wells (INT:79), so they read as the whole workload. Fix: say "plus titration and extra wells; not a ceiling".
4. L5 and L14 "33" is used as animals and as slices. Class: WORDING. Fix: write "33 animals (57 slices)" and "33 slices (19 animals)".
5. L13 "32 scheduled". Class: WORDING. It omits the satellite group needed if electrophysiology is the chosen index (MYE:54). Fix: add "no satellite group; more if electrophysiology is the index".
6. L14 "57" slices. Class: WORDING. It assumes every slice is verified (S403:30), unlike the 74 and 100 sizings. Fix: say "all slices verified".
7. L11 "78 preparations". Class: WORDING. It is not the workload: at least 160 capillary samples plus 117 standard injections, and optional additions of +24 and +6 (RNA:318). Fix: say "base set, not a ceiling".
8. L7 "first fill ... sets the later sample size". Class: WORDING. For the replacement and pup briefs it only flags "underpowered". Fix: "sets whether the study is declared underpowered".
9. L7 "margin M = smallest shortfall". Class: WORDING. The brief's M is a ratio (0.80, floor 0.67), so a wider M is a smaller number. Fix: define M as a ratio.
10. L15 and L7 A1 observation step (6 untreated nulls, +6 animals, +4 litters, A1:31, A1:141). Class: WORDING. It is absent from the 75 / 81 / 38. Fix: add the line.
11. L20 coordination sums apply 19.5 percent (day 3) and 5.1 to 6.5 percent (P5-P12) to the replacement brief, which counts nulls at P0-P1. Class: WORDING. The text says "one age" but mixes ages. Fix: state this.
12. L7 and L16 symbol collisions: "A1" is both the addendum and a pup arm; "L" is class L, L1 / L2 and the RNA floor; "R" is mode R and R / R2; "Stage 1" occurs in three briefs. Class: WORDING. Fix: rename the addendum "A1-add" and give each brief a prefix.
13. L20 "8 shares" and "one conditional row with no saving now". Class: CANNOT CHECK. Which of the three conditional shares is the "no saving" row is unclear. Fix: name it.
14. L12 "k of 4 to 8". Class: WORDING. At planning SD 0.15, even 8 is below 0.80 (INT:145) and the outcome is O8. Fix: add "above 8 at SD 0.15: reported not powered".
15. L16 and L18 Q3: the P17 age of the stored remainder is not in PUP:78. Class: CANNOT CHECK. Fix: cite the line with the age.

## Verdict

Yes after 3 fixes (findings 1 to 3 are BLOCKING). The remaining WORDING items (4 to 12, 14) should follow before it goes as a draft. The arithmetic I could recompute is correct throughout.

Given: INPUT_INDEX_V3_2.md and INPUT_CITED_LINES.md only. Not read: the briefs themselves, the sheet, the programme note, any other repository file, and the web or PubMed.
