# Cold read report (two parts)

Scope: I read ADDENDUM_V2.md, PARTNER_INDEX_V3_1.md and RNA_BRIEF.md (the whole brief, to check the addendum's citations). No other source was used. Science that cannot be checked from the pages is marked CANNOT CHECK. No dose, amount or concentration appears here.

---

# Part 1. Document 1: Addendum 1 (version 2) to the RNA brief

**Verdict: HELD. 3 BLOCKING items (B1 to B3).** Otherwise the design is complete. L and the rounds are fully defined and in a workable order, control 3 is readable, and the A5 table is arithmetically correct for the cases it lists.

## Checks requested

**(a) Controls, calls, L, rounds.**
- L_r is defined in A4: the largest of 0.05, the 2-nt series level from control 4 (made once per host), and twice the range of f over the parent's three control-condition preparations of the round. It is written down and frozen after the parent's traces of the round are read. A6 steps 1, 3 and 4 put the series before round 1 and L_1 and L_2 before the other lines are read, so the order of work is consistent. A round is defined in A4 (one route, every line, two conditions, three preparations each). The reading note and A5 agree with it.
- Control 3 can be carried out and read from the text: what to run, how "visible" and "decay-sensitive" are judged (on the level, not on f, which handles f being about 1), the platform choice with its acceptance test, and the four status words. Its tests depend on the L of the round, which is defined. Two small gaps are W3 and W4. A larger gap in the ARM call, with the same cause that control 3 solves, is B3.
- Controls 1, 4, 5, 6 and 7 can be carried out and read as written (apart from the W items). Control 2 is B2.

**(b) Arithmetic of A5, re-derived from A4 and A6.**
- One round, four lines: 4 x 2 x 3 = 24, as in the table. Five lines: 30, as in the table. Two rounds: 48 and 60, as in the table. Plus gate 0 (3): 51 and 63, as in the table. One ARM extension of one clone in one route: 3 + 3 + 3 + 3 = 12, as in the table. Largest: 2 clones x 2 routes x 12 = 48; 51 + 48 = 99 and 63 + 48 = 111, as in the table.
- The "largest possible" is not the largest the text allows; see B1.

**(c) Cross-references.** All resolve, checked against the addendum and the brief:
- A-numbers (A1 to A4, A8, A9), controls 1 to 7, "control 5" in A4, and "controls 2 and 7" in A1 item 2.
- Brief citations: 14.1 items 1 to 4, 15.1 items 2, 3, 5, 12 and 13, 14.3 item 2, brief sections 5, 6, 10 and 14.2, and brief section 4 options 3 and 5. Brief 15.1 item 3 does give the series component of L, as control 4 says.
- The one inexact pointer is "the first gate below" (A2), which is W9.

## BLOCKING

**B1. The A5 counts do not cover every extension the calling rules allow, so "largest possible 99 or 111" can be too low.**
Quoted: A5 "Largest possible extension (two clones x two routes, each called UNDECIDED on exactly one positive) | 48, giving 99 (four lines) or 111 (five lines)"; and "The extension is made only after exactly one positive of three... the donor-edit line and the mock-edited clone are not extended."
Why it blocks: A5 prices only the ARM extension (clone 3 + 3, parent 3 + 3). A4 gives the BASELINE call its own extension ("After exactly one positive of three, an extension round adds three new control-condition preparations of that clone and three new control-condition preparations of the parent"), with its own trigger. The text does not say these are the same preparations as the ARM extension's new control-condition preparations, or that the two triggers coincide. Control 5 also adds "a third clone" and "a second mock-edited clone", which A5 does not price. A laboratory planning from "at most 111" can run short, and the index repeats "at most 111".
Smallest fix: either state that the BASELINE extension uses the same new control-condition preparations as the ARM extension (then the figure stands), or add rows for the BASELINE extension, a third clone and a second mock-edited clone. State that 51 and 99 are four-line figures and 63 and 111 are five-line figures.

**B2. Control 2 cannot be evaluated on the scale given: the reference transcripts have no reference.**
Quoted: A3 rule "The scale is... the log2 of the ratio to the reference transcripts for any level (the ratio is the geometric mean of the ratios to at least two NMD-insensitive reference transcripts...)"; control 2 "Passes if the references are *unchanged* in the line".
Why it blocks: control 2 asks whether the reference transcripts themselves are unchanged, but the only scale given expresses a level relative to those same transcripts. A reference measured against itself, or against a mean that contains it, is constant by construction, so "unchanged" cannot fail on that part. Control 7 records the reference at harvest but sets no rule. The second clause of control 2 (the parent's f) still works.
Smallest fix: state in A3 what each reference is read against for control 2 (for example Cq at equal RNA input, or each reference against the mean of the others, which needs at least three), and apply the band rule on that scale.

**B3. The ARM call is undefined, and "NOT UNMASKED" misleading, when the clone's control-condition f is already high.**
Quoted: A4 "A preparation is positive if its f under the route minus the mean f of the same edited clone's control-condition preparations... is at least L_r... NOT UNMASKED: none positive, with controls 1 and 2 passed"; and table row 2, "ARM NOT UNMASKED says the visible part is not NMD-sensitive in the routes read".
Why it blocks: control 3 itself states that when f is about 1 it "cannot rise". The same ceiling applies to an edited clone that is BASELINE ABERRANT with a large or COMPLETE skipped fraction. If the control-condition f is above 1 minus L_r, no preparation can be positive, the call reads NOT UNMASKED, and row 2 turns that into "not NMD-sensitive", which is a wrong call. The A8 GO and NO-GO texts inherit it. A4 handles this ceiling nowhere.
Smallest fix: in A4 add that when a clone's control-condition mean f is above 1 minus L_r the ARM call is not made (state "ARM NOT READABLE, f at ceiling") and the level of the 121 product, read as in control 3, is reported instead. Add the same note to row 2.

## WORDING (10)

1. **W1.** A4 says "Four calls are made", but the list is BASELINE, ARM, LEVEL and "Control 3 status". A status is not a call in the sense used elsewhere (A8 says "the four calls"). Say "three calls and the control 3 status", or define it once.
2. **W2.** Control 2: "the parent's f moved by less than L". "Moved" is not defined (difference of the two condition means, or any single preparation?). Use the same wording as the per-preparation positive of the ARM call.
3. **W3.** Control 3 "Visible" needs all three preparations; the A4 status "NOT VISIBLE (no counted skipped product)" reads as none. Visible in one or two of three has no status. Define NOT VISIBLE as "not visible in all three".
4. **W4.** The status "NOT RUN" is not tied to any condition (line not made, round not run, or platform not set?). One line would settle it.
5. **W5.** The band rule with a range of zero (three identical values) makes any difference "rose" or "fell". Say whether the rounding of brief 15.1 item 1 is enough or state a minimum range.
6. **W6.** In an ARM extension it is not said whether the clone's control-condition mean is of the original three or of all six preparations, nor whether control 1 ("all three NMD-disabled preparations") becomes six of six.
7. **W7.** The reading note says f, delta and L are "used as defined in brief sections 14.1 and 15.1", which are written for wild-type and variant constructs. The mapping (parent to wild type, edited clone to variant, parent control-condition preparations to the wild-type preparations) is only implicit in A4. A one-line mapping would help.
8. **W8.** The header of the A4 table says "gate 0 and controls 1, 2, 4, 5 and 6 passed unless stated", but A8 says a GO on BASELINE alone needs only gate 0 and controls 4, 5 and 6. Say in the header that for the BASELINE rows controls 1 and 2 do not bear.
9. **W9.** A2 "if it passes the first gate below": only gate 0 is named, so "first" points at nothing else.
10. **W10.** A4 does not say whether the parent's NMD-disabled traces are read before L_r is frozen ("The parent's traces of the round are read first"). L does not depend on them, but the calls are "stated before the traces... beyond the parent's", so the order should be explicit.

CANNOT CHECK (not counted as defects): the Ensembl and RefSeq statements (4 of 12 transcripts, mismatch counts, the unusual identifier form ENST00001135986), the quoted PMIDs and their findings, and the claim that pair A is confined to the long transcript. The page is internally consistent on the product sizes of A1 item 1 (228, 121, 226, 211, 170, 294 to 455 reproduce from the brief's table by subtracting or adding the stated nt).

---

# Part 2. Document 2: Index of the five WWOX measurement briefs (version 3.1)

**Verdict: HELD. 1 BLOCKING item (B1).** Every figure I could re-derive from the page is correct.

## Checks requested

**(a) What the partner is asked to do.** The page says "answer the three questions below... nothing else is asked of you". The three questions are clear (null share of the line; wild-type slices; dissecting the stored remainder). The page does not say what the partner is meant to do with the five briefs; see B1.

**(b) Numbers re-derived**, using 7 pups per litter:
- Quarter cross (1.75 knockouts per litter): knockout animals 19, 33, 43, 58 need 11, 19, 25, 34 litters (10.9, 18.9, 24.6, 33.1, rounded up). Eighth cross (0.875 per litter): 22, 38, 50, 67 (21.7, 37.7, 49.1, 66.3). All agree.
- Pup cohort: 5 groups of 8 = 40 knockouts; 4 arms of 8 + 4 = 36 controls; 76 in all; 40 / 1.75 = 22.9 gives 23 litters; 40 / 0.875 = 45.7 gives 46. All agree.
- Pup null Stage 2: 24 knockouts at 19.5 percent, 24 / (7 x 0.195) = 17.6 gives 18; at 6.5 percent 52.7 gives 53; at 5.1 percent 67.2 gives 68; at one quarter 13.7 gives 14. All agree.
- Replacement: 53 nulls at one quarter 30.3 gives 31; at 19.5 percent 38.8 gives 39; at 6.5 percent 116.5 gives 117; at 5.1 percent 148.5 gives 149. Mode G with 10 to 20 percent loss gives 33.7 to 37.9, so 34 to 38. All agree. Sums: 14 + 31 = 45; 18 + 39 = 57; 53 + 117 = 170; 68 + 149 = 217. All agree.
- Myelin 24 + 8 = 32. Sharing 14 + 8 = 22; 7 rows + 1 note = 8; six shares listed. Decisions 22 + 3 = 25; 15 + 3 + 7 = 25. Row order by size (0, 32, 33, 64, 76) holds.
- Colony "34 to 113": 23 + 11 = 34 (quarter cross, smallest slice size) and 46 + 67 = 113 (eighth cross, largest slice size). It agrees but see W3.
- I could not follow, and cannot re-derive from the page alone: "24 litters if given through the mother" (myelin), "34 litters in mode R" (replacement), the 68 percent and 45 percent verification shares, the correlation of 0.5 and the 27 animals at 0, and how the replacement's 68 animals divide (53 nulls, so about 15 references). CANNOT CHECK without the briefs.

**(c) Terms used before they are defined.** See W1, W2, W4 and W6.

## BLOCKING

**B1. The page does not say what the partner does with the five briefs, and two statements point in different directions.**
Quoted: "What we ask of you: answer the three questions below... the lists of decisions belong to the funder and the brief owners, and nothing else is asked of you." Against this: the last column of the table ("laboratory choices: the plasmid's sequence read, the cloning route and a capillary platform"; "the laboratory's class L (a finding step outside the 64)") and the Decisions paragraph ("7 for the laboratory").
Why it blocks: a laboratory receiving "briefs" and an index cannot tell whether it is asked (i) only to answer three planning questions, (ii) also to assess whether it could run the work, or (iii) to run it. "Nothing else is asked of you" beside seven decisions assigned to the laboratory leaves the reader unsure which items it owes, and by when. A partner could answer three questions and consider the exchange finished while the funder expects the laboratory's choices.
Smallest fix: one sentence on the status of the briefs (offered for assessment and possible execution, or not) and whether the laboratory's own decisions are due now or only at the time of an order.

## WORDING (9)

1. **W1.** "null Stage 2" is used in the Terms before the pup row introduces it; "Stage 1" and "Stage 2" are never explained. Add "(the later, null-line stage of the pup brief)".
2. **W2.** "first-fill animals and pilot pairs" appear in the preamble but are defined only inside rows ("a first fill of 16 animals sets the spread"; "first 5 pairs set the spread"). Say once what they are.
3. **W3.** "34 to 113 in all" in the colony share mixes the two crosses in one range (low end at a quarter cross, high end at an eighth cross). Write the two ranges separately: 34 to 57 and 68 to 113.
4. **W4.** "L" is used for a vector class ("class L", "class-finding"), while the RNA addendum and brief use L for a detection floor, and the partner holds those. State "L here is a vector class, not the floor of the RNA brief".
5. **W5.** "floor" has three senses (the opening line's "a floor named on this page", "null floor", "engagement floor"). Say which floor the opening line means.
6. **W6.** "engagement floor", "activity index", "equivalence result", "existing budget only", "rig definition" and "given through the mother" are not glossed. Some terms are glossed in Terms (rate rule, calibration pups); these need a short phrase or a pointer to a brief section.
7. **W7.** In the RNA row "51 or 63 preparations, at most 111" does not say that 51 and 63 are four-line and five-line figures (parent, two edited clones, mock-edited clone, with or without the donor-edit line), nor that 111 is the five-line maximum; and see Part 1 B1 for the count itself.
8. **W8.** The Terms say "untreated nulls die before P30" and "the replacement brief's own null pups reach P15", while the replacement row has null pups harvested at P20 and P30 after injection at birth. The reader cannot tell which nulls reach P30, so the reason for a null floor resting on stored material at P20 and P30 is unclear. CANNOT CHECK against the brief.
9. **W9.** "The sheet" (Table C, "sent on request") and the "Lines behind the numbers" refer to files and line numbers the partner may not hold (S403, ADD, REP, PUP, MYE are abbreviated only in that sentence). Say that the line numbers are for the programme's cross-check and need not be followed.
