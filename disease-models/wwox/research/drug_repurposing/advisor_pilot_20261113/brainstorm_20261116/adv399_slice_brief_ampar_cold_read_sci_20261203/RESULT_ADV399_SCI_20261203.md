# ADV-399: cold read of the P13 to P17 slice-panel brief with the AMPAR addendum appended (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug anywhere. No mandate bound or touched, no outside contact, no spend, no frozen or sealed item touched (RP-045, ADV-174, ADV-175 untouched), no SCI_CODEX file opened or contacted. External-contribution intake: none (no report received). Cost: last section.

## Decision first

1. **The slice brief with the AMPAR arm is handover-ready in part, not whole.** A receiving laboratory could start without a call the time control, the complete-block control and the graded competitive-antagonist arm (Stage 1 core of brief section 10.3); it could not start the AMPAR arm, the native-fraction arms, the PV and SST arms or the E_GABA arm without choices the document leaves to it. After the repairs below the blockers for the AMPAR arm are design questions, not wording.
2. **Four real design gaps**, each with what it needs:
   - **G1, the verified-block criterion (g of at least 0.9) cannot be checked as written and may not be reachable.** Three definitions of g (current, slope, charge), no preparation for the burst slice, no stability criterion, no per-slice rule, and the held datum is below the criterion: the same-pocket tool gave 80.5 percent (entorhinal, 5 cells) and 89 percent (barrel cortex layer V, 5 cells) at the exposure used and about 94 percent at the top of one curve (3 cells; Digby 2017, PMID 27838344; held audit in `ampa_comparison_it41_20261109/`); no datum exists for the clinical-class compound in P13 to P17 slices at 35 degrees. Text now fixes one definition (fEPSP slope in the burst slice, whole-cell EPSC as corroboration), a per-slice rule (default, UNCONFIRMED) and the laboratory's duty to pre-state stability and a rule for responses that coincide with a burst. **Needs:** a pilot of the block curve on the fEPSP slope in the burst bath (time to stable block, share of slices reaching 0.9, whether the evoked stimulus disturbs bursts); a funder or laboratory decision on whether g of at least 0.9 is the right floor if the pilot tops out near 0.85 to 0.9.
   - **G2, B for arms that cannot be washed out.** B needs A_complete block in the same slice; a slice that carried a non-washable compound (GluN2B-class modulator, AMPAR arm) cannot give it, and in the time control B is undefined. Default now written: the competitive antagonist is the last step of the slice (one more window per slice, not in the budget, UNCONFIRMED); time-control amplitudes are reported as a fraction of own baseline. **Needs:** a laboratory decision (last step, or the group plateau of the complete-block arm, which loses the same-slice definition) and the extra window added to the budget table.
   - **G3, sizing of the second condition of the decision rules.** Every bursting-slice table counts the silent share only; the rate-ratio condition (0.65 either direction, brief section 2.3 and addendum section 5) is not sized. **Needs:** a computation (joint rule, simulation or exact enumeration); I did not run it here (one bounded increment).
   - **G4, numerical cut-offs of the native-fraction patterns** (low, high, similar, larger, brief section 3). **Needs:** the cut-offs stated in percentage points with intervals before unblinding, from the laboratory's pilot SDs (the section 5 table says what is resolvable). Until then no pattern label is used (now written in the text).
3. **Predictions** (file `PREDICTIONS_ADV399_FIXED_BEFORE_THE_DELEGATE.md`, written before the delegate was dispatched): E2 (the seam between the documents is the defect) held; E1 (the brief proper is clean) was falsified by one real internal error and one overclaim in the brief proper (below). Scored in section 2.
4. **Text repairs applied**: 19 repair ids in the two documents (brief section 11, addendum section 9; history kept). 71 of 144 delegate items (49 percent) were text repairs.
5. **Two of my own first readings were wrong and verification overturned them** (section 3): the "11 slices to cut" in the addendum is not an arithmetic error, and the reader's complaint about the label "13" was also wrong. The Mg error is real but runs the other way from my first reading: the brief overclaimed, the addendum was right.
6. **Safety search**: 0 individual-level details, 0 drug amounts, 0 clinical-advice sentences in either document, before and after repair (section 5).

## 1. The cold read

One fresh delegate (`legend-delegate`, sonnet, effort medium; the census reads back the model actually run), given only `delegate_input/BRIEF_WITH_ADDENDUM_APPENDED.md`: **the addendum appended after the brief in one file, each as it stands in the repository** (brief sha-256 `8522ecb84c47...`, addendum sha-256 `8d4ac4807b14...`, combined file `95d5f70ea53c...`; a separator line and a label "document 2 of 2" were the only additions). No merge was made in the repository: the two files stay separate and both were repaired in place. The order was the ADV-374 / ADV-395 one: five lists, recompute every count, check every cross-reference, plus a step-by-step check of the verified-block criterion. Report: `delegate_output/COLD_READ_SLICE_BRIEF_AMPAR.md`.

Counts: QUESTIONS 36, TERMS 34, CONFLICTS 30, NEEDS 25, CLINICAL 8 rows (no recommendation to treat a person, no dose), 19 recomputation rows (15 held, 2 held in part), 11 verified-block points. Its arithmetic held for sections 2.5, 5 and 10.3 of the brief (events, cells, bursting and cut slices, animals, the 4 to 7 fold, the 10.3 table).

`CLASSIFICATION.tsv` (built by `build_classification.py`): of the 133 items of the five lists, **64 TEXT_REPAIR (48 percent), 6 DESIGN_GAP, 36 LAB_ONLY (27 percent), 27 NOT_DEFECT (20 percent)**; with the 11 verified-block points, 71 / 8 / 38 / 27 of 144 (49 percent text repair). For comparison ADV-374: 39 and 30 percent; ADV-395: 56 percent. The 6 to 8 design-gap items collapse to the 4 distinct gaps above.

## 2. Predictions against what came out

| Prediction | Result |
|---|---|
| P-1: 55 to 85 items; CLINICAL 0 or 1 | **Missed on size**: 133 items (the document is two documents and about 9,650 words); **hit on substance**: no sentence recommends treatment or gives a dose (the 8 CLINICAL rows are disclaimers and places where treatment words appear) |
| P-2: at least 3 seam items; O-1, O-2, O-3 raised | **Hit**: C1, C2, C3, C8, C9, C13, T2, T17, T18; O-1 (f), O-2 (Mg) and O-3 (counts) all raised |
| P-3: an explicit item that g of at least 0.9 cannot be checked as written | **Hit** (C6, C7, V1 to V11) |
| P-4: text-repair share 40 to 60; design-gap items 4 to 8; lab-only 25 to 40; not-a-defect 0 to 5 percent | text repair 48 (hit); design-gap items 6, or 8 with the verified-block points (hit); lab-only 27 (hit); **not-a-defect 20 percent missed**: the reader listed many true arithmetic and clinical rows that were not defects |
| P-5: vendor and protocol items, lab-only | **Hit** (N1 to N25) |
| P-6: safety search 0 hits of the first two kinds | **Hit** (section 5) |
| P-7: could start Stage 1 core; not the AMPAR and whole-cell arms | **Hit** (the reader's own answer) |
| P-8: every gap has a stated need | **Hit** (above) |

Explanation test. **E2 held**: the seam is where most real defects sat (retired symbol f and the name late-recurrence charge, three definitions of g, the 0.65 direction, the budget convention, the Mg statement). **E1 was falsified for the brief proper**: pitfall 1 said the published bursts occur at 1.3 mM Mg, which the programme's own held note (`therapeutic_hypotheses_ledger_current.md`, evidence-contra line of the hypothesis: "the recording bath is not stated; that the bursting occurs at 1.3 mM is an inference") contradicts, and the "Stages 1 to 3" row of the section 10.3 table had an empty third column. The counterexample sought (an internal conflict in the brief proper) was found. Both explanations stand.

Found by me before the delegate and also by it: O-1, O-2, O-4 to O-8. Found by me only (from held notes, not from the reader): the direction of the Mg error, the held 80.5 / 89 / about 94 percent block data behind G1 (the reader noted that 0.8 is below 0.9 but had no datum on reach), and the identifier of the Banke paper (PMID 40994429, Fig. 1G recovery figure, abstract-level in the programme's notes).

## 3. Overturned first drafts (verification, kept visible)

- **O-3, "11 slices to cut is an unconverted bursting count."** Wrong. The addendum's reference is 9 bursting slices per arm (its own rule for ending E1 at 70 percent silent, `receipts/ampa_arm_numbers.py` in the ADV-382 folder), which need 11 to cut; the clustered case is 9 x 1.375 = 13 bursting, 16 to cut. All its animal counts reproduce (`own_checks/animal_counts_check_output.txt`). The brief's 30 to 44 uses its own references (11 to 16 bursting). The defect is that the addendum never says which reference it uses; now stated. The reader's C10 and C11 made the same error (taking 11 as the brief's bursting number) and its C12 ("the label 13 is wrong") was also wrong: 13 bursting needs 16 to cut, as printed.
- **The reader's claim that the g cell counts 15 and 6 do not reproduce** is explained: they are t-based; the normal approximation gives 12 and 3 (`own_checks/g_cells_check_output.txt`). Now labelled.
- **O-2, direction.** My first reading was neutral on which document was right; the held note shows the brief overclaimed.

## 4. Repairs applied (text only; no number of the sections 2.5, 5 or 10.3 changed except the added third column of one row)

Brief (`../adv373_slice_panel_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md`, new section 11): R1 terms (ticket labels, S-KO, silent slice, graded and threshold mapping, q0, design effect, DF, plateau, graph read, A and its variants, "section 4.N"); R2 Mg; R3 Banke; R4 peak-time count; R5 B = 1 and the last-step complete block; R6 GABA-B; R7 pattern cut-offs named as a gap; R8 units, crude SD, correlations; R9 third column; R10 stages and GABA-block; R11 opening sentence on solution compositions. Addendum (`../adv382_perampanel_ampa_arm_sci_20261203/ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md`, new section 9): A1 f retired; A2 g defined once with a verification rule; A3 order in the slice; A4 reading zones; A5 section 6 reference and arms; A6 "near-complete"; A7 pitfall notes; A8 mEPSC wording; A9 plain words. The rules that are mine and that ADV may veto (fallback: restore the earlier sentence, kept in `delegate_input/BRIEF_WITH_ADDENDUM_APPENDED.md`): the fEPSP slope as primary g, the per-slice verification default, the last-step competitive antagonist, and the reading zones (10, 40, 60 percent silent, built only from numbers already in the addendum).

## 5. Search of the two documents by topic

Corpus: the brief and the addendum, before repair (as delegated) and after repair, 2026-12-03, regular expressions run in the shell and not saved. Topics (the word lists are deliberately not recorded): individual-level detail, variant or database identifiers of a person, drug amounts (a number followed by a mass, volume, molar or dose unit), clinical-advice phrasing addressed to a person. Result: no person-level terms, no variant identifiers, no drug amounts (the only amount-like numbers are bath and pipette salts in mM, recording conditions, and the resting potentials in mV); the treatment words describe experimental arms, the instruction "treat it as not washable" (a laboratory handling instruction), the disclaimers and "what the result would not show"; one phrase "should take" is an instruction to the laboratory about reading definitions. The reader's own CLINICAL check found none.

## 6. What I did not do, and limits

- One delegate only; the repaired text has not been cold-read again (the ADV-374 and ADV-395 practice). A second read before the funder decides G1 to G4 would find decisions, not wording.
- G3 is not computed (a bounded increment).
- No outside source was opened. The block percentages of the same-pocket tool and the Mg statement come from the programme's held notes, not from the papers themselves; the Banke figure is abstract-level in those notes.
- The reader's own recomputation of the 5.4 to 10.1 fold (control resting potential) was not independently checked by me; the addendum labels it as the reader's.
- The two documents are not merged in the repository. If ADV wants one document for the laboratory, the merge is a mechanical step; the cross-references now use the same symbols (B, g) in both.

## 7. Proposals (ADV decides; fallback: leave as is)

1. Treat the brief as "handover-ready for Stage 1 core; not for the AMPAR arm" until G1 and G2 are closed; record G1 to G4 and their needs in RP-024 and RP-016.
2. G1 first: it is the question ADV-396 called decisive for perampanel. A pilot on one animal cohort would settle whether g of at least 0.9 is reachable in the burst slice before any burst arm is cut; put that pilot first in the handover letter.
3. G3 is a computation SCI can run next (joint rule), if ADV wants it before handover.
4. Decide whether to send one merged document (brief with the addendum as its last section) so the cross-references are internal.

## 8. Measured cost (session_model_census.py, read back from the transcripts)

| Window | Model run | Turns | Effort read back | Cache creation | Cache read | Output | Peak context |
|---|---|---|---|---|---|---|---|
| This session (own project folder, `--json --dir`), taken before the commit | claude-sonnet-5-5 (all turns) | 48 | high | 179,094 | 5,364,505 | 68,549 | 189,800 |
| The single delegate (its subagent transcript) | claude-sonnet-5-5 (all turns) | 13 | medium (as asked) | 89,494 | 748,767 | 43,576 | 89,496 |

A few turns after the census (commit, message to ADV) are not counted.

## 9. Files

`PREDICTIONS_ADV399_FIXED_BEFORE_THE_DELEGATE.md`; `delegate_input/BRIEF_WITH_ADDENDUM_APPENDED.md`; `delegate_output/COLD_READ_SLICE_BRIEF_AMPAR.md`; `CLASSIFICATION.tsv` and `build_classification.py`; `own_checks/animal_counts_check.py` and output; `own_checks/g_cells_check.py` and output. Repaired documents: `../adv373_slice_panel_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md` (section 11) and `../adv382_perampanel_ampa_arm_sci_20261203/ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md` (section 9).
