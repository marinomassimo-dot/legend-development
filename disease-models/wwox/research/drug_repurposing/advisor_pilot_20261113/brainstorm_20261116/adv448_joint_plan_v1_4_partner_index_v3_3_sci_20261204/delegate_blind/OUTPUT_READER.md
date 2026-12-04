# Blind reader output on INPUT_INDEX_V3_3.md

## Findings

1. Pup row, "Later null Stage 2: 44 animals, 18 to 68 litters". BLOCKING (a). The page's own rule (7 pups per litter, null share 19.5 %, 6.5 %, 5.1 %) gives 44 / 1.365 = 33 litters, 44 / 0.455 = 97 and 44 / 0.357 = 124. Printed 18, 53 and 68 correspond to about 24 to 25 nulls (18 x 1.365 = 24.6; 53 x 0.455 = 24.1; 68 x 0.357 = 24.3), so the 44 evidently includes non-nulls. The page never says how many of the 44 are null. Fix: state "44 animals, of which about 24 null" (or the real split) in the cell.

2. Pup row, "132 animals; 39, 52 or 78 litters" at 22 per arm. BLOCKING (a). The litters imply about 68 knockouts (39 x 1.75 = 68.25; 52 x 1.3125 = 68.25; 78 x 0.875 = 68.25). The page's design is 5 knockout groups, so 5 x 22 = 110 knockouts (63 litters at 1/4), and the 132 total cannot be rebuilt (8 per arm gives 40 + 36 = 76; scaling to 22 gives 110 + 99 = 209, not 132). Fix: give the knockout and control split at 22 per arm, or say which arms are sized at 22.

3. Decisions paragraph vs the first paragraph. BLOCKING (c). The page says 28 decisions (25 ready, 3 deferred; 18 + 3 + 7) and "7 laboratory decisions". The by-brief list contains only D1 to D25 (25 ids, all present once) and 15 L entries (L1 to L13, with 2a, 2b, 10a, 10b). So the 3 deferred decisions have no id, and 7 laboratory decisions cannot be told from the 12 information requests. The last column also names more than 7 laboratory choices. Fix: mark which D and L ids are the 3 deferred, which L ids are the 7 decisions, and which are the 12 information requests.

4. Question-to-item pointers. BLOCKING (c), partial. Questions 1 to 8 have no sheet id. Q2 (wild-type control slices) and Q3 (dissecting the remainder) have no D or L pointer. Q6 and Q7 (null host, functional readout) map to one id, L13. D12 "optional class-selective line" appears in no table row or question. Fix: put an id after each question and name the D12 line in a row or terms.

5. Arithmetic that rebuilds. No mismatch. Pup litters 40 / 1.75 = 22.9 (23), 40 / 1.3125 = 30.5 (31), 40 / 0.875 = 45.7 (46). Slices 11 + 11 + 35 = 57; 57 / 1.75 = 32.6 (33 animals); 46 / 1.75 = 26.3 (27). 33 / 1.75 = 18.9 (19), 74 / 1.75 = 42.3 (43), 100 / 1.75 = 57.1 (58). Litters for 19, 33, 43, 58 animals: 11, 19, 25, 34 at 1/4; 15, 26, 33, 45 at 3/16; 22, 38, 50, 67 at 1/8, all rebuild. Interference 48 + 3 x 19 + 3 x 27 = 186 (10 runs); 48 + 5 x 19 + 5 x 27 = 278 (14 runs). RNA 13 x 3 = 39, 78. Myelin 24 + 8 = 32. Replacement 6 nulls / 1.75 = 3.4 (4 litters); late arm 38 / 0.9 = 42, 38 / 0.8 = 48. Null colony: about 78 nulls at 1/4 gives 45 litters and 78 / 1.365 gives 57, and so on, consistent. Late-arm colony counts are consistent at about 91 nulls. Class: OK, no defect.

6. "1 trial in 6 at 8 per arm and 4 in 5 at 22 per arm". CANNOT CHECK. The page defines "chance of showing equivalence" (probability a flat result is shown when the true difference is zero), so "1 in 6" and "4 in 5" read as about 17 % and 80 %. But "trial" is undefined and the margin and spread behind the figures are not on the page, so neither figure can be rebuilt.

7. Replacement row: 64 counted / 68 scheduled; 31 / 34 litters; 34 to 38 litters at 10 to 20 % loss. CANNOT CHECK as to the animal split. 31 litters x 1.75 = 54 nulls is consistent with the colony note. 31 / 0.9 = 34.4 and 31 / 0.8 = 38.75, so "34 to 38" implies unrounded inputs; the upper end could be read as 39. The "loss" is not defined (animal loss presumed). Class: WORDING if the rounding is intended.

8. RNA addendum 51 / 63 / 99 / 111 preparations. CANNOT CHECK. 51 = 3 + 48 and 63 = 3 + 60 imply 12 per line, which the page does not state. The "not a ceiling" flag is correctly placed. No fixed figure is presented as a ceiling elsewhere; the "up to" values apply only to the RNA addendum.

9. Question 8 and the cost of each cross. Mostly clear. Litters are given for 1/4, 3/16 and 1/8 in both rows (23, 31, 46; slice table) and the question is which cross the laboratory would use. Gaps. (a) "Cross = a breeding pair", but litters are not converted to pairs or months. (b) The pup litters count knockouts only; the page does not say whether controls come from the same litters. (c) Q8 lists "23, 46 or 31", the table 23, 31, 46. Class: WORDING.

10. Which questions are now and which optional. Consistent, no contradiction. Questions 1 to 3 and 8 now; 4 to 7 optional ("asked only if you hold the answer"); the briefs are for assessment only; the laboratory's choices fall due only if work is agreed. The last column's heading ("if work were agreed") and the replacement row's "sent for assessment only" agree with this.

11. Undefined terms in table cells that a reader would need to answer the eight questions. None block the eight questions. Terms used but not defined (they affect only the later decisions): "NORMAL result" and "round 1" (RNA row), "undecided calls", "decay arm", "equivalence" margin ("how far an equivalence result must reach"), "activity index", "engagement floor", "A4", "class-finding animals", "loss". Class: WORDING (one combined item, see below).

## WORDING (one line each)

- Define or drop "NORMAL result", "round 1", "A4", "class-finding animals", "activity index", "engagement floor", "loss" or give each a pointer to the sheet B.3.
- "The sixth brief" is not marked in the table; label the interference row "(sixth brief)".
- Coordination note mixes "1/4" with percentages; write 25.
- Q8 order "23, 46 or 31" should match the table (23, 31, 46).

## Verdict

Clear enough to be sent as a draft: yes after 4 fixes (findings 1 to 4).

Given: only INPUT_INDEX_V3_3.md and the blind-reader brief. Not read: the sheet, the six briefs, any other repository file, the web and PubMed.
