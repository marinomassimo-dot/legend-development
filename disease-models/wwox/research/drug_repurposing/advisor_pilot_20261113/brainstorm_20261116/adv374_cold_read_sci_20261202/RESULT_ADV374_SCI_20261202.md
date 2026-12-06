# ADV-374 result: cold read of the two collaborator briefs (SCI, 2026-12-02)

Assignment `assignments/ADV-374.md` (host decision, campaign advisor_pilot_20261113). SCI held no mandate and bound none. Two fresh `legend-delegate` readers, sonnet, effort medium, one at a time, each given only one brief (copied to a job temp folder; sha256 of the files as sent: brief 1 `f23ceccb…a07a8`, brief 2 `96ff3692…a7435`, identical to the repository files before repair). Nobody was contacted, nothing was spent outside the model census below.

## Answer first
Neither brief could be sent to a laboratory as it stood. After the text repairs applied today (to the two brief files only), each is sendable with one named reservation:
- **Brief 1 (RNA readout of c.410G>A): not sendable until design gap G1 is closed.** The rank-1 experiment (minigene) has no primer pair and no product size that can read it: the sizes in the brief are for the endogenous transcript (pairs B and L need exons that the minigene does not contain; pair A also amplifies the host cell's own WWOX). Closing it needs the vector map of the reporter vector to be read and the vector-anchored sizes computed. One genuine number error that the earlier numeric recompute missed was found and repaired (a stale "216").
- **Brief 2 (P13-P17 slice panel): sendable after the text repairs if the operator accepts three open points as laboratory-side decisions**, or after they are closed: G2 (readout definitions), G3 (the 0.3/0.5/0.7 levels against the printed 0.41 remainder), G4 (slice budget per arm and level). Two wrong statements were repaired (a wrong cross-reference, "within the window").
- Clinical or dose check: **none found in either brief** by the readers, and by my own search (below).

## What the readers produced (raw, then my classification)
Raw lists per delegate (files `delegate_1/COLD_READ_BRIEF1.md`, `delegate_2/COLD_READ_BRIEF2.md`; both readers wrote their own file, the transcripts are in the job folder):

| | Questions | Terms | Conflicts | Needs | Clinical | Total |
|---|---|---|---|---|---|---|
| Brief 1 | 16 | 17 | 6 | 17 | 0 | 56 |
| Brief 2 | 17 | 14 | 13 | 17 | 0 | 61 |

My classification of every item (`CLASSIFICATION.tsv`, counted by `count_classes.py`):

| | Text repair | Real design gap | Laboratory-only | Not a defect |
|---|---|---|---|---|
| Brief 1 (56) | 22 | 6 (one gap, G1) | 19 | 9 |
| Brief 2 (61) | 18 | 8 (three gaps, G2 to G4) | 20 | 15 |

Real design gaps, each with the measurement or decision it needs:
- **G1 (brief 1).** Which primers read the minigene and what product sizes follow for M1, M2 and the exon-8 backbone control. Needs the reporter-vector map (exon structure, cloning sites, insert limit; read by nobody yet), then a recomputation of sizes with a vector-anchored primer. The size differences from the normal product carry over (stated in the brief now); the absolute sizes do not.
- **G2 (brief 2).** Operational definitions behind the two main readouts: the stimulus, analysis window, holding potential and receptor isolation for the "late NMDAR charge of the evoked delayed response", and the burst-detection method. Decision needed: take them from the cited paper's methods and state them (a reading task, not done here).
- **G3 (brief 2).** The 0.3, 0.5 and 0.7 levels are not anchored to the printed 0.41 remainder that accompanied the burst-free state (the brief does not say the 0.41 was reached at the exposure that stopped the bursts). Measurement needed: late charge and burst state per slice in the complete-block arm as well.
- **G4 (brief 2).** Slice budget per arm, graded level and GABA-block replicate; the "4 arms, 30 to 44 animals" example leaves out the complete-block control, the levels and the GABA replicate, so it is a lower bound (stated in the brief now).

## Delegate items I did not accept (contested with the source)
- Brief 2, C4 ("1.75 is not the bursting yield, so 30 to 44 animals should be 35 to 51"): wrong. 1.75 is knockout slices per animal (42/24) and 13 to 19 are already knockout slices to cut; 4 x 13 / 1.75 = 29.7 and 4 x 19 / 1.75 = 43.4 reproduce. Using 1.5 would apply the bursting share twice.
- Brief 1, C2 ("195 against 227 nt is an arithmetic conflict"): not an arithmetic error. The receipt (`adv369…/receipts/intron_cryptic_and_minigene.txt`) lists eight AGs adding 66, 82, 100, 145, 185, 188, 195 and 227 nt; 227 (A 455, B 694) is the far end and 195 an in-frame one. The text was ambiguous; repaired as wording.
- Brief 2, C9, C11, C12: the numbers reproduce as printed (the reader itself recomputed them).
Items the readers got right and my own blind recompute had missed: brief 1 "216" (stale value of the nominal pre-sequence layout; real primers give 226); brief 2 "section 4.6" (the heterozygous-control point is pitfall 7, pitfall 6 is cell identification) and "within the window" (P6 to P8 lies before P13 to P17). The numeric blind recomputes of ADV-369 and ADV-373 were right about the numbers they were asked about, and did not test text or cross-references.

## Text repairs applied (the two brief files only; history kept)
Each brief received a reading note before its first section and a dated foot section ("12. Dated lines" in brief 1, "9. Dated lines" in brief 2) listing every change, with the old wording where it matters. Scientific content was not changed. Brief 1: section 2 intron-4 row (eight AGs listed), new scope paragraph on the sizes, section 3 "216-226" corrected to 226, section 4 minimum sentence and optional options, section 5 control label, section 8 two phrases, section 9 marked optional. Brief 2: definition of f and of the levels, one name for the late charge, cross-reference corrected, "within the window" corrected, section 2.5 and section 5 rules stated and the 13 to 19 range scoped, "not detectable" to "not practical", patterns not exhaustive, Dong "modulator" annotated, opening sentence narrowed to "drug concentration" (solution compositions appear in the text).

## Search of both briefs (corpus: the two files as sent; `scan_briefs.py`, output `scan_briefs_output.txt` before repair and `scan_briefs_output_after_repair.txt` after; 2026-12-02)
- **Not found after** the `individual_level` query of `scan_briefs.py` (2026-12-02; corpus: the two brief files as sent, sha256 in the scan output): any hit that identifies a person. The query strings are the first family of that script (see the landing note at the foot of this file: the script is held out of this folder). Brief 1: 5 hits, none identifies a person (the disclaimer twice; a published observation of another variant at abstract level, PMID 38407561; the label of a neighbouring variant row; one out-of-scope line). Brief 2: 1 hit, the disclaimer. Hit lines with context: `scan_briefs_output_after_repair.txt`. **No individual-level detail.**
- **Not found after** the `amount_with_unit` query of `scan_briefs.py` (same date and corpus): any drug amount, regimen or exposure figure. Brief 1: 2 hits (a salt and a primer condition of a melting-temperature model); brief 2: 7 hits (bath and pipette compositions, in mM). **No drug amount, regimen or exposure figure.** The count did not change after the repairs. Hit lines: the scan outputs.
- "dose": brief 1, three uses (the disclaimer and two for plasmid mass); brief 2, one ("graded dose-response", a descriptor of the burst response to graded block, not an amount); neither reader flagged them.
- Advice phrasing (recommend, administer, treat, therap, prescri, clinical, safe, efficacy, should): "should" appears twice in brief 1 (laboratory checks, reporting); brief 2: "treated" as a statistical word, "safety" and "treatment" only inside "nothing about safety or any treatment", "seizure benefit, a treatment effect". **No recommendation to treat a person.**
- Note: a held design note elsewhere in the repository carries a concentration of one competitive antagonist; it is not in either brief, and I did not copy it anywhere.

## Predictions (`PREDICTIONS_ADV374_FIXED_BEFORE_DELEGATES.md`, written after I had read both briefs)
| Forecast | Observed | Verdict |
|---|---|---|
| Raw items 18 (12 to 26) and 26 (18 to 36) | 56 and 61 | **missed**, about 2.5 to 3 times too low: the delegates listed exhaustively, including items the brief answers or leaves to the lab |
| Text repair 7 (4 to 11) and 10 (6 to 15) | 22 and 18 | **missed** (too low) |
| Real design gaps 2 (0 to 4) and 3 (1 to 5) | one gap (6 items) and three gaps (8 items) | **inside the range** counted as gaps; item counts higher |
| Laboratory-only 5 and 7; not a defect 4 and 6 | 19 and 20; 9 and 15 | missed (too low) |
| E1 (text repair share below 25 percent) or E2 (40 percent or more) | 39 percent and 30 percent | **between the two**; brief 1 near E2, brief 2 neither |
| E2 refuted if fewer than 5 items per brief about unavailable references | brief 1: 5 or more (T3, T5, T13, Q3, N2); brief 2: 3 (Q17, T14, N17) | E2 not refuted for brief 1, **refuted for brief 2** by my own rule |
| Brief 1 conflict "216-226" and the translation block | both flagged | met |
| Brief 2 S-WT labels and "late charge" terms | both flagged | met |
| Brief 2 "graded dose-response" flagged | not flagged | missed |
| 0 clinical or dose flags | 0 and 0 | met |
| Neither brief sendable as is; none blocked by a real design gap | brief 1 blocked by G1 until the vector map is read; brief 2 sendable with reservations | **partly missed**: brief 1 has a real gap I did not foresee, and that is the main finding |
What the forecast got wrong in kind: I expected programme residue; the larger finding is that the rank-1 experiment of brief 1 had no usable primers, which a cold read of the experimental logic (not the vocabulary) found and the numeric recompute could not.

## Cost and limits
- Census (`session_model_census.py --json`, taken before this file was written): orchestrator (this window) 44 turns, claude-sonnet-5-5, peak context 143,809, cache read 3,922,209, output 49,365 tokens; delegate 1, 3 turns, sonnet, effort medium, output 11,296; delegate 2, 5 turns, sonnet, effort medium, output 12,193. All models read back as claude-sonnet-5-5.
- Same-family limit: both readers and the orchestrator are the same model family; the delegates' lists are readings of a text, not a laboratory's experience, and a real laboratory will raise other points. The laboratory-only class is my judgement, not theirs.
- Not done: the vector map was not read (G1), the cited papers' methods were not read (G2), no recomputation of sample sizes beyond checking the readers' own recomputations against the printed numbers, no second classifier of the 117 items.
- Files: `PREDICTIONS_…`, `RESULT_ADV374_SCI_20261202.md`, `CLASSIFICATION.tsv`, `count_classes.py`, `scan_briefs.py`, `scan_briefs_output*.txt`, `delegate_1/`, `delegate_2/`; repaired briefs in `adv369_rna_readout_brief_sci_20261202/` and `adv373_slice_panel_brief_sci_20261202/`.

## Landing note (2026-12-06, ADV-569; appended, the text above is as held on 2026-12-02 except the two search lines marked *Not found after*)
- Landed from the held commit `3366966b7` (worktree `sci_adv374_20261202`) after a gate block on 2026-12-02. Two search-description lines were restated in the dated negative form (query, corpus, date) and now point to the script instead of listing its strings; nothing else in this file changed.
- **The brief edits of that commit are not re-applied.** Both briefs on `main` already carry the repairs as dated lines and have since been revised (cold read of the slice brief with the AMPAR addendum, definitions of the readouts, the open-source vector sequence for the RNA brief, partner copies); the held commit's older text would overwrite later text. Checked line by line on 2026-12-06: every added line of the RNA brief edit is on `main`; of the slice-brief edit, three lines differ and `main` holds a later wording of each (opening sentence, reading note, the clustered-sample-size sentence with the 26-slice bound).
- **Held out of git, not landed: `PREDICTIONS_ADV374_FIXED_BEFORE_DELEGATES.md` and `scan_briefs.py`.** The forecasts are carried in the table of this file; the script holds the query strings. Gate rules that fire on them (pre-check of 2026-12-06, `scripts/public_release_gate.py --paths`; the exact messages are in the ADV-569 result and in the report to ADV, not repeated here because the messages themselves contain the trigger words): `CLINICAL_CASE_LINKAGE` on the predictions file line 26 and on the script line 9, and `PARENT_OF_ORIGIN_PAIRING` on the script line 9. In both files the matched words are entries of a list of search strings, not statements about a person or a drug; the rule is lexical. Held copies are outside the repository (sha256 in the ADV-569 result); the decision on the gate rule is ADV's.

