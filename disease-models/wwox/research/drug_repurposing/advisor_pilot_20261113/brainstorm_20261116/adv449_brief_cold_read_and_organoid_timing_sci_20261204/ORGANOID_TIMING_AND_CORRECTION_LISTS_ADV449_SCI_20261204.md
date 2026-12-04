# ADV-449 part B and the dated correction lists (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose or amount of anything.

## B. The organoid reading time: week 7 or week 16?

**Answer.** For the replacement arm of Steinberg 2026 (Brain, PMID 42397075, [doi 10.1093/brain/awag239](https://doi.org/10.1093/brain/awag239); PubMed metadata resolved 2026-12-04) the source supports **infection at week 10, six weeks of culture, reading at week 16**. **Week 7 is not a second reading of that arm**: it is the earlier, untreated baseline cohort of Fig 1 (cell-attached recording; immunofluorescence). ADV-412 therefore does not hold two conflicting reading times; it holds one reading time (week 16, R3 row and line 109) and one baseline sentence (item 5, "phenotype measured at week 7 in a different cohort") that is easy to read as a reading time. ADV-445 (K11, P17) read it that way.

**Primary-level evidence (a body was held; no outside route was needed, so none was tried).** Held accepted manuscript, `files/fulltext/PMID42397075_Steinberg2026_OUP-AM_layout.txt` (sha256 5ba982b8a42f4d5c...98e9ee; layout lines, not page lines):
- Results, lines 1107 to 1109: "we infected week 10 organoids with either AAV9-WWOX ... or AAV9-EGFP ..., followed by 6 weeks of culture"; lines 1114 to 1115: infection confirmed "in week 16 organoids".
- Fig 6 legend, lines 2733 to 2750: "Week 10 COs were infected ... and grown for 6 weeks"; A(i) "week 16 COs"; A(ii) "Ca2+ recording in week 16 COs"; B(i) "week 16 organoids". Legend n are organoids (WT 3, SCAR12 EGFP 6, SCAR12 WWOX 8, WOREE EGFP 6, WOREE WWOX 6 for the Ca2+ panel).
- Fig 1 legend, lines 2506 to 2516 (and Results 481, 517): "week 7 of culture", raster plots of "WT and WWOX-KO week 7 organoids" in cell-attached recording; no vector in that experiment.
- The held record agrees: `analysis/tx007_window_and_ceiling_20260921.md` GT-6 (line 96: readouts week 16; line 427: "infection at week 10, read at week 16"); ADV-140 RESULT lines 14 and 57 (text and legend week 10; the preprint's Methods say week 11, an internal inconsistency of the preprint that I did not re-open; the accepted manuscript has no Methods text on the infection stage, "see methods" only).
- Third context for "week 7": ADV-412 row R4 prints "first recording at week 7" for the **2021** lentiviral add-back (organoids at week 6 when infected). I did not open the 2021 paper; that statement is the programme's.

**What the week-7 baseline is used for.** It is why the week-10 infection counts as post-onset (hyperactivity present at week 7 in a separate cohort; the EGFP arms at week 16 show it again). The same cohort was never measured at week 10, so ADV-445's P17 verdict UNMEASURED stands; only its parenthesis changes.

**Does it change any sentence in ADV-428 or ADV-435? No.** By string (week, weeks, reading time, read at, organoid) neither RESULT file nor the ADV-435 addendum prints the organoid reading time: ADV-428 RESULT contains no "week" for the organoid arm and cites the held lines only for the SCAR12 line names and allele (c.1114G>C); ADV-435 mentions the organoid only through "ADV-412 states the post-onset arm exists only in the organoid" (RESULT line 9). Corpus and date of this negative: the three ADV-428/ADV-435 files named, grep of the strings above, 2026-12-04.

**A pointer in the assignment is off.** ADV-449 names "tx007_genotype_class_ceiling lines 134-136 and ADV-140 line 48" for the timing. In this checkout those lines hold the genotype and line pooling of the arm (no isogenic comparison across classes; lines pooled two per genotype), which is what ADV-428 cites them for; the timing is at the lines listed above.

## Dated correction lists (suggested edits; the authors' files are not edited here)

**List 1. Brief v1.1 (ADV-431), 2026-12-04.** D1 (BLOCKING): add "V3a and V3b passed" to the O4 and O8 paths of section 9 (else O7) and align L177 and L234. D5: k = 7 in the SD 0.12 row of Table 2b and in the worked example; "k = 5" for planning SD 0.086; add 7 to the receipt grid. D6, D7: state the row basis (20 of 35) and the candidate count. D2, D3: V3a/V3b failure blocks GO only; Tier-1-only configuration; "WW1 partner engagement per total tag A"; allele scope (Q230P Tier 1 only). D4: bin factor below 1.41. D8 to D10: Q2 scale, label words and letters, Table numbering, order sheet and reference sequences. D11: nine register rewrites after the operator's choice. Full table: `COLD_READ_V1_1_ADV449_SCI_20261204.md` section 4.

**List 2. ADV-412 map (owner: its author), 2026-12-04.** Item 5 last sentence: replace "week 10 infection, phenotype measured at week 7 in a different cohort" by "infection at week 10, six weeks of culture, read at week 16 (Fig 6; accepted manuscript text and legend); the untreated week-7 cohort (Fig 1) is the baseline, not a reading of the arm". Rows R3 and line 109 stand.

**List 3. ADV-445 synthesis v2.1 and change record (owner: its author), 2026-12-04.** K11 and P17: delete "the sources print two reading times ... I settle neither"; print "infection week 10, reading week 16, baseline cohort week 7 (separate, untreated)"; add that the preprint's Methods print week 11 (ADV-140). P17 verdict UNMEASURED unchanged.

**List 4. ADV-428 and ADV-435.** No change from part B.

**List 5. Assignment ADV-449 (ADV host).** The pointer "tx007 lines 134-136 and ADV-140 line 48" is for the arm's genotype, not for timing; timing is at tx007_window_and_ceiling lines 96 and 427 and ADV-140 RESULT lines 14 and 57.

## Limits

One accepted manuscript read at the lines named; the preprint and the 2021 paper were not opened; no PMC page was fetched because a held body answered the question.
