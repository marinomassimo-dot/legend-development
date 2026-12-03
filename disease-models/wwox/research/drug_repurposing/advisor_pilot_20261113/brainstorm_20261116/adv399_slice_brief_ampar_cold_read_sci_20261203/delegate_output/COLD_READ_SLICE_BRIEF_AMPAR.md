# Cold read of a slice-electrophysiology brief and its AMPA-receptor addendum

Reader: a slice electrophysiology laboratory with no prior contact. Input: one file holding Document 1 (the measurement brief, sections 0 to 10) and Document 2 (the addendum, sections 0 to 8). Location codes: D1 = document 1, D2 = document 2, then the section number or the table/row. Nothing outside the file was opened. Scripts (stdlib python) were run only to recompute the document's own counts. No drug amount is written in this report.

## ANSWER FIRST

Counts: QUESTIONS 36; TERMS 34; CONFLICTS 30 (C1 to C30, a few of them minor rounding or cosmetic) plus 19 recomputation rows (R1 to R19: 15 held, of which R14 and R17 only in part; failed or mislabelled: R16 label "13", R14 for the 15 and 6 figures); NEEDS 25; CLINICAL 8 rows (no treatment recommendation and no dose; one borderline in vitro duration item).

The five items that would most delay a start:
1. Q1/Q2 and C1: the addendum still uses f ("late NMDAR recurrence charge") and defines it by pointing to "brief, reading note", but the brief's current reading note no longer defines f (it defines B, the block share, and says the paper measures no such charge). The matching axis of the addendum's central comparison (section 4) is therefore undefined as written.
2. Q9/C6 and the VERIFIED-BLOCK section: the g >= 0.9 criterion is defined three different ways (current, slope, charge), has no stated preparation, time, tolerance or uncertainty for the burst slices, and the only cited achieved block for a same-pocket tool is 80.5 percent, below 0.9.
3. N1/N2: the mouse line (synapsin-Cre plus floxed Wwox, with Cre-positive wild-type and heterozygous littermates) is not sourced, and PV/SST identification needs a Cre-independent reporter cross that "needs breeding time" (D1 4.6); animal numbers run to tens or hundreds (D1 10.3: 112 to 327 animals for the staged or full design).
4. Q14/C12: the slice-per-animal yield of 1.75 is the binding constraint, and the two documents count "slices to cut" differently (13 per arm in D1; 11 per arm in D2), so the animal totals (26 against 30 to 44 for the same four-arm design) disagree.
5. N5/Q20: the brief's decision rule rests on B = (A_baseline - A) / (A_baseline - A_complete block) "in the same slice", but a slice that receives a non-washable compound (NAM class; AMPAR class) cannot also carry a complete-block step before it, and the document does not say how B is obtained for those arms, the vehicle arm, or the AMPAR arm.

One sentence: No, the experiments could not be started without a call to the authors for the whole panel; the time-control, complete-block control and competitive-antagonist graded arms (D1 section 1, rows 1 to 3) could start after we fix the amplitude definition ourselves, but we could not start the AMPAR arm (D2) for the reasons in the verified-block section, nor the GluN2B/GluN2A native-fraction arms, the PV/SST identification, or the E_GABA arm without choices the document leaves to us (isolation method, holding potential, agonist, line).

---

## 1. QUESTIONS (cannot be answered from the document)

| id | location | quoted fragment | item |
|---|---|---|---|
| Q1 | D2 reading note | "f is the fraction of the late NMDAR recurrence charge removed (brief, reading note)" | Where is f defined? The current brief reading note does not define f; it defines B. Is f the same as B, as 1 - B, or something else? |
| Q2 | D1 reading note vs D2 section 4 | "a quantity the paper does not measure" (D1) vs "f (late NMDAR recurrence charge removed, as in the brief)" (D2 4) | If the paper does not measure a charge, what do we measure to obtain f in the AMPAR slices? |
| Q3 | D1 2.0 | "the sampling rate and the window over which the maximum is taken" (not printed) | What sampling rate, and what analysis window and maximum window, do the authors want standardised across laboratories? |
| Q4 | D1 2.0 | "peaked at 97 ± 31 ms (mean ± standard deviation, n = 6 animals)" | n = 6 animals here, but D1 2.1 says S3C is "6 slices from 3 animals". Which is it? |
| Q5 | D1 2.0/2.1 | "normalized to a stimulus strength of 100 μA"; "at the largest stimulus" | Which stimulus strength is the readout taken at in our slices? Is 100 µA the largest? What is the stimulus set? |
| Q6 | D1 2.1 | "0.41 and 0.42 at the two smaller ones, which are 0.45 and 0.49 of their own baselines" | What is the difference between "normalised amplitude" (0.41, 0.42) and "ratio to own baseline" (0.45, 0.49) at the same stimulus? Which one is A / A_baseline in B? |
| Q7 | D1 2.1 | "a printed bar of 0.07 to 0.10 whose type is not stated" | Is the bar SEM, SD or CI? (The document admits this changes slice numbers fivefold; it is unknown to the authors too.) |
| Q8 | D1 2.1 | "on the scale of the fraction of drive removed" | Is "fraction of drive removed" the same scale as B? A replay "recomputed blind" is cited but not shown. |
| Q9 | D2 reading note, table 1, section 4 | "fast evoked excitatory synaptic current removed"; "fast evoked EPSC or fEPSP slope"; "fast evoked excitatory charge removed" | Which of current, slope or charge is g? Which cell type or layer, which stimulus site and strength? |
| Q10 | D2 table 1 | "g measured in the burst-recording medium ... not in another medium" | Where (field or whole-cell) and in what temperature, Mg, K is it measured, relative to the burst recording? See verified-block section. |
| Q11 | D2 table 1, "Order in the slice" | "baseline window, AMPAR arm to a stable verified g, then the NMDAR antagonist if bursts persist" | Is g verified in the same slice that carries the burst recording (a field slice is not patched)? How is a patch placed in a bursting slice without disturbing it? |
| Q12 | D1 section 1 GABA row, D2 table 1 | "verified by the loss of spontaneous inhibitory currents in a patched cell" | Which cell type, which pipette (the KCl pipette of D1 4.8?), when relative to the burst recording? Does it also verify GABA-B block (no sIPSC signature)? Evoked inhibition is stated as abolished; how verified? |
| Q13 | D1 section 1, 2.1 | "B ... in the same slice" for NAM, GluN2A, AMPAR arms | How is A_complete block obtained in a slice that has received a non-washable compound? Is the competitive antagonist added afterwards? In the time-control arm B is undefined (A_baseline minus A_complete block cannot be measured without the antagonist). |
| Q14 | D1 5, D2 6 | "the only printed yield (1.75)" | What is the intended unit of the yield: knockout slices usable per animal after cutting, or slices with bursts? The authors' own cut protocol? |
| Q15 | D1 5 | "design effect 1 + 0.75 x within-animal correlation, correlation unprinted ... becomes 11, 13 or 16" | Which correlations give 13 and 16? Which of 13 or 16 is "the clustered version"? |
| Q16 | D1 3 | "Low native GluN2B-NAM-sensitive fraction ... High ... similar ... larger" | What numeric cut-offs separate low/high, similar/different, "larger"? |
| Q17 | D1 5 | "Cells per cell type for a native-fraction difference (two-sample...)" | Two samples of what: knockout against wild type, or one cell type against another? "per genotype" is used later in the animals sentence. |
| Q18 | D1 2.6/5 | "the ifenprodil-sensitive share was 14 percent (bootstrap interval 0 to 34 percent; 10 treated and 15 control cells)" | It is a between-group difference of means. How was a per-cell SD of "about 21" obtained and why is it valid for a within-cell fraction? |
| Q19 | D1 2.6 | Dong 2026 "n = 7 slices ... 4 mice" | The unit is slices; D1 5 then speaks of "cells". Which unit were the SDs computed on? |
| Q20 | D1 3 | "larger reduction of the delayed-response amplitude under the NAM than under the competitive antagonist at matched B" | How is matched B reached for a NAM whose "ceiling is partial" and which does not wash out? Is the complete-block amplitude measured in those slices? |
| Q21 | D1 3 | "a NAM that also reduces early inhibitory recruitment (early IPSC amplitude or latency in the same slices)" | Which recording supplies early IPSCs (D1 section 1 and 7 list none)? Whole-cell during the field burst? Which holding potential? |
| Q22 | D1 2.0 | "reversal potential of the current evoked by a selective GABA-A-receptor agonist" | Which agonist class, application method (puff, bath), blockers of voltage-gated channels and synaptic transmission, voltage protocol, perforation criterion? |
| Q23 | D1 4.5, section 1 E_GABA row | "stable perforation with series resistance ... logged" | What series-resistance and gramicidin-coupling acceptance criteria? Which cell types? |
| Q24 | D1 2.5 | "119 bursts, 18 slices, 9 animals" | What recording duration per slice produced 119 bursts? (119/18 = 6.6 bursts per slice would be 2.9 min at 2.29 per min or 7.9 min at 0.84 per min.) Which rate fits? |
| Q25 | D1 4.1, 4.5 | "35 degrees"; "30-minute recovery at 35 degrees" | Slicing temperature, slicing solution other than Mg, ACSF full composition, gas, osmolarity, flow rate, interface or submerged chamber? |
| Q26 | D1 2.0 | "Drug arms in the paper started only after 'at least three bursting events'" | In our time control and baseline windows (22 to 61 minutes) is the same inclusion rule applied? How is a "silent slice" defined (no burst in the full window; window length?) |
| Q27 | D1 2.3 | "pre-stated limit" (4.5) and "within 15 percent of baseline" | What baseline-drift limit are we to pre-state? |
| Q28 | D1 section 1 | "Graded partial block ... or a GluN2-subunit-independent NMDAR blocker" | Which blocker class is meant (channel blocker, glycine-site)? Do the authors prefer one? |
| Q29 | D2 table 1, Same-site cross-check | "a competitive AMPA/kainate antagonist (an independent site)" | Which? Does it wash out? Which g criterion applies to it? |
| Q30 | D2 section 2 | "at least 60 percent ... fall silent" (E1), "at most 10 percent fall silent; median rate ratio 0.65 or higher" (E2) | What is the reading for 10 to 60 percent silent, and for ratios in between? |
| Q31 | D2 section 5 vs section 6 | "at most 10 percent of slices silent ... ends it (E2)" vs "E1 rejected when the silent count is at most 40 percent of n" | Which threshold ends E1? Are these two different decisions? |
| Q32 | D2 section 6 | "7 arms ... three levels of each" | Which seven arms? (Vehicle? complete block? three partial NMDAR, three AMPAR?) Where is the GluN2B arm, the release-reducing control and the complete-block control from D2 section 4 and 5? |
| Q33 | D2 section 0 | "the miniature excitatory currents ... are larger (decay constant 4.84 against 5.18 ms ...)" | A shorter decay constant is not "larger"; which quantity is larger (amplitude, frequency)? |
| Q34 | D2 7.4 | "the recording Mg of the published paper is not stated (incubation bath 1.3 mM)" | D1 4.1 says the published ACSF was 1.3 mM Mg: which is it for the recording bath? What do the authors want us to use? |
| Q35 | D2 7.2 | "N = 6 samples, 3 patients; block not verified" | Not needed to start, but what does "N = 6 samples" refer to (slices?) |
| Q36 | D1 8 / D2 8 | "receipts/slice_panel_counts_and_samples.py", "result file" | Will the code and the printed numbers be provided to us for replication? |

---

## 2. TERMS (need a plainer form or a definition)

| id | location | quoted fragment | item |
|---|---|---|---|
| T1 | D1 reading note; D2 only mentions | "B = (A_baseline - A) / (A_baseline - A_complete block)" | A, A_baseline, A_complete block need a sentence each (baseline amplitude of the delayed field deflection, peak, mV, which stimulus). D2 never uses B. |
| T2 | D2 reading note, sections 3, 4 | "f" | Defined only by a pointer to D1 reading note that no longer holds it. |
| T3 | D2 reading note | "g" | Defined three ways (see C6). D1 never uses g. |
| T4 | D2 reading note | "E1 and E2 are defined in section 2"; "E3" | E3 is defined by one sentence below the table, not in the table. |
| T5 | D1 reading note | "Held", "the record", "receipts", "the result file" | Programme words. The note says so, but D2 reuses "receipts/ampa_arm_numbers.py" and "result file" without a note. |
| T6 | D1 reading note | "S-WT, S-HT and S-CTL" | The note defines them; D1 4.7 uses "S-KO" implicitly ("S-KO slices" quoted in 2.0) with no definition of S-KO. |
| T7 | D1 2.1 | "plateau", "ceiling of the readout" | Plain words: "the amplitude that remains with the antagonist at the highest effective exposure". |
| T8 | D1 2.1 | "graph read", "pixel analysis" | Values digitised from a figure; accuracy not stated. |
| T9 | D1 2.1 | "graded mapping", "threshold mapping" | Defined in half a sentence ("burst rate proportional to the remaining drive" vs threshold with spread); need a one-line model each. |
| T10 | D1 2.3 | "silent" slice | Used for "no burst in the full analysis window". D2 7.3 uses "silent synapses" (NMDAR-only) in the same document set: same word, two meanings. |
| T11 | D1 2.3, 5 | "q0" | "the share of slices that fall silent for reasons other than the drug" is given in words; the symbol first appears in the Section 5 sentence, never defined as a symbol in D2. |
| T12 | D1 2.5 | "exact conditional binomial test" | Say: compare counts in equal windows with a binomial test conditioned on the total. |
| T13 | D1 2.5, 5 | "power 0.80", "design effect" | Statistical terms; "design effect" used with a formula but with no definition. |
| T14 | D1 2.0 | "DF = E_GABA minus the resting potential" | DF (driving force) used once; not written out. |
| T15 | D1 1 | "NAM", "ifenprodil-site class" | NAM is defined in the note; "ifenprodil-site" is defined by example only. |
| T16 | D1 1 | "complete-block control", "positive control" | The competitive antagonist: no name of a compound class beyond "competitive NMDAR antagonist" (D-APV is named in 2.0). |
| T17 | D1 2.0 | "delayed negative field-potential deflection", "delayed-response amplitude" | Synonyms; D2 uses "late-recurrence charge" for the same thing. |
| T18 | D2 section 3, 4, 6 | "late-recurrence charge" | The earlier name of D1's amplitude, which D1 5 says was "renamed 2026-12-03". |
| T19 | D2 table 1 | "AMPAR quantum" (section 0), "fast evoked EPSC", "burst-recording medium" | "Quantum" has no standard single meaning for slice workers here; "medium" = the bath. |
| T20 | D2 table 1 | "Kainate part", "GluK5-containing" | Needs a plain line: slow non-NMDA, non-AMPA component. |
| T21 | D2 table 1 | "same-pocket tool", "2,3-benzodiazepine AMPAR NAM tool", "same site" | Name the compound class and the pocket in plain terms. |
| T22 | D2 section 4 | "release-reducing manipulation" | Needs an example (e.g. a presynaptic modulator) or an instruction ("the laboratory's own validated method"). |
| T23 | D2 section 2 | "persistent intrinsic current", "electrical coupling" | Fine for a slice laboratory, but "3.5 mM K" as a cause is not an explanation of E2. |
| T24 | D2 section 3 | "('investigated only' for incidence)" | Cryptic; what is "investigated only"? |
| T25 | D2 section 3 | "Early disynaptic inhibition" | How measured (evoked IPSC after a stimulus, latency)? |
| T26 | D1 2.2, D2 section 2 | "the Maheshwari pattern" | Defined in 2.2 only; in D2 it is used before the reader can see 2.2. |
| T27 | D1 4.6 | "putative pyramidal cells" | Criteria referred to the paper, not given. |
| T28 | D1 10.3, D2 6 | "arm-level", "series slices", "Stage 1/2/3" | "Arm-level" = one arm at one block level. "Series slice" = one slice carrying all levels in sequence; defined only in prose in 10.3. |
| T29 | D2 7.1 | "Up states" | Defined nowhere. |
| T30 | D2 7.4 | "Jahr and Stevens form" | A Mg-block equation; the form is not written; the document says "model arithmetic". |
| T31 | D2 reading note | "named by the question" | Whose question? A reader outside the programme sees none. |
| T32 | D1 section 9/10, D2 | "ADV-374", "ADV-377" | Programme ticket labels (D1 9, 10). |
| T33 | D1 4.4 | "Banke et al., ... Fig. 1G" | The reference is given without year or PMID, unlike every other citation. |
| T34 | D1 2.6 | "S-HT burst in 4 of 23 slices" and "S-CTL" | The brief says "S-CTL pooled" but D1 0 reports WT and HT only. |

---

## 3. CONFLICTS (internal conflicts and numbers that do not follow)

### 3a. Conflicts and failures

| id | location | quoted fragment | item |
|---|---|---|---|
| C1 | D2 reading note vs D1 reading note, sections 5, 9 | "f is the fraction of the late NMDAR recurrence charge removed (brief, reading note)" | The brief's current reading note has no f; D1 9 (2026-12-02 line) says f was added, then D1 (2026-12-03) removed the "late charge" for the "delayed-response amplitude" and block share B. D2 (also dated 2026-12-03) keeps the old vocabulary. The cross-reference points to a place that does not say it. |
| C2 | D2 section 3 table, section 4, section 6 | "late-recurrence charge", "matched f" | D1 5 says "(renamed 2026-12-03 from 'late-recurrence charge')" and the paper does not measure a charge; D2 therefore matches on a quantity the brief says is not measured. |
| C3 | D2 reading note, table 1, section 4, D1 5 | "f ... fraction ... removed" vs D1 "B = 0.25, 0.5, 0.75" | Convention clash: the brief (since 12-03) uses a share B of the removal by the complete block, with levels 0.25/0.5/0.75; D2 uses f and g as fractions of baseline removed with levels "about 0.5, 0.8 and at least 0.9". B = 0.9 of the complete-block amplitude is not g = 0.9 of the fast EPSC. |
| C4 | D2 section 5 with D1 2.3 | "a median rate ratio of 0.65 or higher ends it (E2)" | D1 2.3: threshold mapping rejected if "median rate ratio ... 0.65 or lower". Same number, opposite direction, different hypothesis; a reader cannot tell it is intended. |
| C5 | D2 section 2 vs section 5 vs section 6 | "at least 60 percent ... fall silent"; "at most 10 percent of slices silent ... ends it (E2)"; "E1 rejected when the silent count is at most 40 percent of n" | Three thresholds for the same decision. Section 5 ends E1 at 10 percent; section 6 sizes for 40 percent. The 10 to 60 percent zone has no reading. |
| C6 | D2 reading note / table 1 / section 4 | "fraction of the fast evoked excitatory synaptic current removed"; "fast evoked EPSC or fEPSP slope"; "fast evoked excitatory charge removed" | g is current in one place, slope in another, charge in a third. Slope, amplitude and charge need not remove the same fraction. |
| C7 | D2 section 6 vs 7.1 | "80.5 +/- 3.9 percent, n = 5 cells (Digby 2017 ...)" vs "a verified near-complete block by a same-pocket tool" | The cited block is about 0.8, not the g >= 0.9 required; "near-complete" is not supported by the printed number. The criterion g >= 0.9 may be unreachable in a slice with this class. |
| C8 | D2 7.4 vs D1 4.1 | "the recording Mg of the published paper is not stated (incubation bath 1.3 mM)" vs "Breton 2021 ACSF: 1.3 mM Mg" and D2 header "same ... bath" | D1 states the published bath as 1.3; D2 says it is not stated and also says "same bath". |
| C9 | D2 table 1 "Order in the slice" vs "Whether the AMPAR class washes out ... treat it as not washable" and D2 6 Stage 1 | "AMPAR arm to a stable verified g, then the NMDAR antagonist" vs Stage 1 "(vehicle, complete NMDAR block, AMPAR arm at g of at least 0.9; 3 slices per animal)" | The order puts the NMDAR antagonist in the same slice after the AMPAR arm, but the budget counts them as three separate slices. |
| C10 | D1 10.3 vs D2 6 | "knockout slices to cut per arm-level 13" (D1) vs "11 knockout slices per arm to cut" (D2) | For the same burst fraction (36/42 = 0.857), 11 bursting slices need 11/0.857 = 12.8, i.e. 13 to cut; D2 treats 11 as the number to cut. |
| C11 | D2 6 vs D1 5 | D2: "raises its animal count from 26 to 32" vs D1 5: "4 arms ... 30 to 44 animals per genotype group" | Same four-arm minimum: D1 gives 30 to 44 (13 and 19 slices per arm: 4 x 13 / 1.75 = 29.7; 4 x 19 / 1.75 = 43.4 using 19 as cut-per-arm? D1 says 4 x 13 and 4 x 19... in any case 30 to 44), D2 says 26 (= 4 x 11 / 1.75 = 25.1, rounded up to 26) and 37 (= 4 x 16 / 1.75 = 36.6). The two documents do not use the same slices-to-cut convention. |
| C12 | D2 6 | "(16 and 28 with the clustered reference of 13 bursting slices)" | 16 and 28 correspond to 16 bursting slices (3 x 16 / 1.75 = 27.4, 28), not 13 (3 x 13 / 1.75 = 22.3, 23). D1 5 gives 11, 13 and 16 as three cases; the wrong one is named. |
| C13 | D1 section 1 / D2 7.3 | "complete-block arm that does not eliminate the bursts means the slice batch has not reproduced the platform" vs D2 section 5 "a session whose complete-block control did not reproduce the platform is unresolved" | Not conflicting, but the criterion for reproduction is "eliminated bursts" in D1 and D2 4 adds "the NMDAR antagonist abolishing the survivors"; the AMPAR arm slice would therefore also need the antagonist at the end of every slice, which D1 section 1's panel does not contain in AMPAR slices. |
| C14 | D1 intro vs section 4.8 and 10 | "bath and pipette solution compositions do appear, as recording conditions" | Only the bath (1.3 Mg, 1.5 Ca, 3.5 K) and the 140 mM KCl pipette are given; no K-gluconate composition, no intracellular chloride, no full ACSF. Stated reversal "near -63 mV by arithmetic" cannot be reproduced. |
| C15 | D1 2.0 vs 2.1 | "n = 6 animals" vs "6 slices from 3 animals" | Same experiment? The animal count differs by a factor 2. |
| C16 | D1 2.1 vs 10.2 | "the earlier levels ... correspond to B = 1.18 (not reachable), 0.84 and 0.51"; "0.72 to 1.01 for the middle level across the bar edges" | Recomputation: 0.7/0.59 = 1.19 (1.186 printed 1.18, truncated), 0.5/0.59 = 0.847 (printed 0.84, truncated; rounds to 0.85), 0.3/0.59 = 0.508 (0.51 ok). Middle level across the bar edges (plateau 0.31 to 0.51): 0.5/0.69 = 0.72, 0.5/0.49 = 1.02 (printed 1.01). Minor rounding differences. |
| C17 | D1 2.5 | "276" and "13" in the table | 231/0.84 = 275.0 (276 only if 231.4 is used); 18/0.84 = 21.4 printed 22 (rounded up) but 11/0.84 = 13.1 printed 13 (rounded down). Rounding is not applied uniformly. |
| C18 | D1 5 "Bursting slices per arm" paragraph | "reference n of 11 becomes 11, 13 or 16"; "rejecting threshold mapping needs 14 to 20" | The reading rules in 2.3 have two conditions (silent share and rate ratio); the tables count only the silent share. The sample size for the full rule is not computed. |
| C19 | D1 10.3 table | row "Stages 1 to 3: 15 ... 195 / 390 | 112 / 223" | Only two of the three columns are given; the 4-bursting-slice column (5 x 15 = 75 slices; 43 animals) is missing. |
| C20 | D1 4.4 vs 10.3 | "Do not plan paired before-and-after arms with washout for it" vs "a cumulative titration within one slice with a measured B at each step" | For the NAM class: levels are said to need separate slices and also allowed as a cumulative titration in one slice; the second needs the complete-block amplitude (see Q13). |
| C21 | D1 1 row 5 vs table in 10.3 | "GABA-block arm ... added to each of the above in separate slices" | Full design (22 arm-levels) doubles every arm; stage 2 uses 6; so the "panel" in D1 1 is not what 10.3 recommends running. Stages 1 to 3 (15) omit GABA block with the time control and the complete block. |
| C22 | D1 5 vs D1 2.6 | "Cells per cell type" vs "n = 7 slices" | Dong's n are slices; the SDs (7.9 and 15.4) are from slice-level SEMs and are used as SDs of cells. The second step of the arithmetic (SD = SEM x sqrt(n)) holds (3.0 x sqrt7 = 7.94; 6.3 x sqrt6 = 15.43), but the unit of the replicate does not. |
| C23 | D1 5 | "(receipts file)" after "11 to 25" | The animal ranges depend on "receipts file", not part of the document. The ranges themselves were recomputed (below). |
| C24 | D2 section 0 vs D2 section 7.6 | "the miniature excitatory currents ... larger (decay constant 4.84 against 5.18 ms ..., p = 0.30)" | A shorter decay constant with p = 0.30 is neither larger nor a difference. |
| C25 | D2 section 1 table 1 | "Order in the slice" row has an empty "Required measured effect" cell; D2 section 3 row "none fits" has "none written" in all cells | The panel table is incomplete as written (cosmetic, but a reader cannot tell if a blank is deliberate). |
| C26 | D2 reading note | "the panel reads the class, not a treatment" vs title "perampanel" and "clinical class" | Names a marketed drug as the arm's class while stating no treatment; see CLINICAL. |
| C27 | D1 intro/Reading note | "Written 2026-12-02" vs "(updated 2026-12-03...)" and D2 "brief of 2026-12-02" | D2 cites a brief that has since changed vocabulary; the document it refers to is the 12-02 version, not the one in the file. |
| C28 | D1 4.4/4.5 style references ("section 4.4", "section 4.5") | "Arms that cannot be washed out (section 4.4)" | Section 4 holds a numbered list, not subsections; "4.4" means item 4. D1 9 itself notes a previous "section 4.6" pointer had to be changed to "pitfall 7 in section 4". D2 reuses "sections 4.4 and 4.5". They resolve correctly (washout; slice health) but only if the reader guesses the convention. |
| C29 | D1 2.1 | "In millivolts that is about 0.19 against a wild-type amplitude of about 0.11" | The complete block leaves the knockout response well above the wild type; with the floor-corrected scale (D1 10.2) it gives 0.21 (checked: (0.41 - 0.25)/(1 - 0.25) = 0.213). Not a conflict in arithmetic, but it conflicts with the framing of "complete block"; it should be stated whether B = 1 means the antagonist plateau or the wild-type floor. |
| C30 | D2 section 2 E2 / section 5 vs section 3 | "NMDAR antagonist abolishes the survivors" | In section 5 this is required for the E2 reading; in table 1 the NMDAR antagonist is added only "if bursts persist". Consistent, but then no arm of the budget includes it as a separate step (see C9). |

### 3b. Recomputation checks (what held and what failed)

| id | location | stated inputs | recomputation | result |
|---|---|---|---|---|
| R1 | D1 0, 5 | 36 of 42, 24 mice | 36/42 = 0.857; 42/24 = 1.75 | held |
| R2 | D1 2.0 | 26.2 s interval | 60/26.2 = 2.290 | held |
| R3 | D1 2.1 | plateau 0.41; B = 0.25, 0.5, 0.75 | 1 - 0.59 x B = 0.8525, 0.705, 0.5575 (printed 0.85, 0.70, 0.56); edges 0.31 to 0.51: 0.83 to 0.88; 0.655 to 0.755 (printed 0.65 to 0.75); 0.48 to 0.63 | held (rounding) |
| R4 | D1 2.1/10.2 | 0.19 mV, 0.11 mV, floor 0.25 | 0.19/0.41 = 0.463 mV baseline; 0.11/0.463 = 0.24 (printed 0.25); (0.41 - 0.25)/0.75 = 0.213 (printed 0.21) | held |
| R5 | D1 2.5 table | exact two-sided binomial test, alpha 0.05, power 0.80, equal windows, the "stable for the next 20 totals" rule | Recomputed: totals 405, 77, 23, 12; baseline events 231.4, 51.3, 18.4, 10.9; minutes at 2.29: 101.1, 22.4, 8.0, 4.8; at 0.84: 275.5, 61.1, 21.9, 13.0 | held (see C17 for rounding) |
| R6 | D1 5 bursting-slice table | rule: reject graded when silent >= ceil(0.3 n); error <= 0.05 at q0; power >= 0.80 at true silent share; stable for the next 9 n | Recomputed rows: q0 = 0.05: 22, 8, 4; q0 = 0.10: 22, 11, 11; threshold rejection 14 (no noise) and 20 (q0 = 0.05) | held, with the reading of the rule as I wrote it; the document states the rule only in words |
| R7 | D1 5 | SEM bars 0.07 and 0.10, 6 slices; difference 0.15 | SD = 0.07 x sqrt6 = 0.17; 0.10 x sqrt6 = 0.245; 2 x 7.85 x SD^2 / 0.0225 = 20 to 42 (plus a small-sample correction gives 22 to 43); SD 0.07 and 0.10 gives 3.4 and 7 (5 and 8 with correction) | held (approximate; the correction is not specified) |
| R8 | D1 5 table, SD 7.9/15.4/21 | difference 10, 15, 20 | 2 x 7.85 x SD^2/diff^2 + about 1 to 2 = 11, 39, 72; 6, 18, 33; 4, 11, 19 | held (approximate) |
| R9 | D1 5 | SD from interval: 0 to 34, n = 10 and 15 | half-width 17, SE = 17/1.96 = 8.7, SD = 8.7 / sqrt(1/10 + 1/15) = 21.3 | held |
| R10 | D1 5 animals | cells 6, 18, 33; 2 to 3 per animal; correlation 0 to 0.5 | 6/3 = 2, 6 x 1.5/2 = 4.5 -> 5; 18/3 = 6, 27/2 = 13.5 -> 14; 33/3 = 11, 49.5/2 = 24.75 -> 25 | held |
| R11 | D1 5 | 13 and 19 slices; 4 arms | 11/0.857 = 12.8 -> 13; 16/0.857 = 18.7 -> 19; 4 x 13/1.75 = 29.7 -> 30; 4 x 19/1.75 = 43.4 -> 44; 22/0.857 = 25.7 -> 26 | held |
| R12 | D1 10.3 table | 13, 26, 5 slices per arm-level; arm-levels 22, 5, 6, 4, 15; yield 1.75 | 22 x 13 = 286, 572, 110; animals 164, 327, 63; 12.6 x yield; 65/130/25 -> 38/75/15; 78/156/30 -> 45/90/18; 52/104/20 -> 30/60/12; 195/390 -> 112/223; 33/46 -> 19/27; 26 slices -> 15 animals; 110 to 305 min from 5 x 22 and 5 x 61 | held |
| R13 | D1 10.3 last paragraph | 6, 18, 33 cells | 57, 99, 114, 198, 66, 114; 12, 18 exposures; 6.9 and 10.3 x yield | held |
| R14 | D2 6 | n = 5, SEM 3.9; spread of the achieved block | SD = 3.9 x sqrt5 = 8.7; normal approximation for +/- 5 points: (1.96 x 8.7/5)^2 = 11.6 -> 12 (printed 12); +/- 10: 2.9 -> 3 (the printed 6 is a t-corrected figure that I could not reproduce from the text) | held for 12, not reproducible for 15 and 6 without the correction rule |
| R15 | D2 6 | E1 rule: silent count <= floor(0.4 n) rejects E1; error 0.05 at E1 silent share; power 0.80 | Recomputed: silent share 0.6, 0.7, 0.8 -> 21, 9, 6, unchanged for noise 0 to 0.20 | held (rule stated in words only; the E2 side [4 to 6, 13] not recomputed) |
| R16 | D2 6 | 11, 16 bursting; 1.75 | 3 x 11/1.75 = 18.9 -> 19; 3 x 16/1.75 = 27.4 -> 28 (printed 28 labelled "13"); 5 x 11/1.75 = 31.4 -> 32; 5 x 16/1.75 = 45.7 -> 46; 4 x 16 = 36.6 -> 37; 7 x 11/1.75 = 44.0; 7 x 16/1.75 = 64; 9 x 11/1.75 = 56.6 -> 57; 9 x 16/1.75 = 82.3 -> 83 | held except the label "13" (C12) |
| R17 | D2 7.4 | Jahr-Stevens form, Mg 1.0 to 2.0, rest -73.62 mV, -50 and -40 mV | fold 3.9 to 7.1 for rest -73.6; for rest -79.25: 5.4 to 10.1 | held for the lower rest only; the document does not say which rest was used (4 to 7 matches -73.6) |
| R18 | D2 7.6 | -73.62 against -79.25 | difference 5.63 (printed 5.6); open fraction at 1.3 Mg ratio 1.41 (printed 1.4) | held |
| R19 | D1 0 / 2.6 | HT and WT slices | 4/23 and 0/11; S-CTL pool would be 4/34 (not printed) | no conflict |

---

## 4. NEEDS (not already available, or unspecified)

| id | location | quoted fragment | item |
|---|---|---|---|
| N1 | D1 0, 6, 4.7 | "neuron-targeted, synapsin-Cre Wwox deletion", "Cre-positive wild-type littermates" | The mouse line (floxed Wwox, synapsin-Cre) is not sourced; no strain name or repository; mice that die at 3 to 4 weeks; breeding scheme unspecified; heterozygotes and Cre-only controls requested. |
| N2 | D1 4.6 | "use a Cre-independent fluorescent reporter line for PV and SST cells" | Reporter lines or post hoc staining; "the crosses need breeding time"; PV and SST identification in P13 to P17 pups unspecified. |
| N3 | D1 1, 2.6 | "GluN2B-selective NAM, ifenprodil-site class"; "GluN2A-selective inhibitor"; "competitive NMDAR antagonist"; "GluN2-subunit-independent NMDAR blocker" | No compounds are named (except D-APV in 2.0); each must be chosen, validated and sourced by us. |
| N4 | D1 1, D2 1 | "GABA-A plus GABA-B receptor antagonists" | Compounds not named; GABA-B verification missing. |
| N5 | D2 1 | "noncompetitive AMPAR NAM (perampanel)" | A marketed anti-seizure drug (controlled in several jurisdictions); legal, supplier and solubility issues are not mentioned; the "same-pocket tool" and the "competitive AMPA/kainate antagonist" are not named. |
| N6 | D2 4 | "one receptor-agnostic release-reducing manipulation titrated on the same axes" | No method named. |
| N7 | D1 2.0 | "the laboratory's own validated method" (AMPA isolation) | Isolation of the NMDAR EPSC is left to us; holding potential and temperature are left to us. |
| N8 | D1 2.0 | "gramicidin-perforated patch" | Gramicidin, perforation checks, agonist, recording protocol; the document says no positive control exists in Wwox and asks for "a known developmental or pharmacological shift of the laboratory's own". |
| N9 | D1 1 | "A complete-block arm ... bursts eliminated and recovering on washout" | A bursting slice platform in P13 to P17 pups; the burst filter (4 to 6 Hz FIR of order 10,000) and its code are quoted, not provided. |
| N10 | D1 2.0 | "an electrical stimulator was placed in layer V ... 0.1 ms stimuli ... every 30 s" | Stimulator, stimulus isolator, electrode types, field and patch rig in the same slice; 400 to 500 micrometre slices. |
| N11 | D1 4.5 | "400 to 500 micrometre slices, ... 35 degrees" | Interface or submerged chambers capable of 35 degrees and long (110 to 305 minute) recordings; the document leaves "how long a slice stays healthy" to us. |
| N12 | D1 2.5 | "baseline window of about 22 minutes (higher rate) to about 61 minutes" | Long baselines and equal drug windows in one slice; 25 percent changes need 101 to 276 minutes and "pooling over slices". |
| N13 | D1 10.3 | "5 windows of 22 to 61 minutes each" | Stable recording over 110 to 305 minutes plus washouts. |
| N14 | D1 5, 10.3 | "4 knockout slices from every animal"; "22 slices from every animal, 12.6 times the printed yield" | Slice yield well above 1.75 per animal, or 112 to 327 animals; the document says the yield is the "first number to report". |
| N15 | D1 section 1/7 | "Native fraction, whole-cell" | Whole-cell recordings in layer II/III pyramidal cells and in identified PV and SST cells in P13 to P17 pups at 2 to 3 cells per type per animal. |
| N16 | D1 3 | "early IPSC amplitude or latency in the same slices" | Evoked IPSC recording not listed in the panel. |
| N17 | D1 2.0 | "mean ± standard deviation" and "the paper's own criteria" | Need access to Breton 2021 and its methods (Methods 5.3, 6.1; supplement S3, S1), Mierau 2004, Dong 2026, Digby 2017, Maheshwari 2013. Citations are by PMID, but supplements and figures are cited as "graph read", not provided. |
| N18 | D2 table 1 | "mEPSC at -70 mV removed in step" | Miniature recording needs a TTX and a blocker of GABA-A; not named. |
| N19 | D2 table 1 | "NMDAR neutrality: isolated NMDAR EPSC in separate cells (AMPA and GABA-A blocked, holding potential and Mg stated)" | AMPAR block by which agent, in which holding potential; with the AMPAR NAM or another? |
| N20 | D2 table 1 | "Passive properties: current clamp, same cells" | Spike width, input resistance protocols; "same cells" means the cells in which g is measured. |
| N21 | D2 4 | "Match on two axes in the same slices" | f and g measured in every slice at every level: a field recording of the delayed response and a fast EPSC or fEPSP slope, in addition to the burst recording. |
| N22 | D1 7 | "Raw traces or the analysis files for the burst detection windows" | Data sharing format not given. |
| N23 | D1 2.4 | "analyse with animal as a random effect" | Mixed-model software and a pre-registered analysis plan. |
| N24 | D1 section 9/10, D2 6 | "replace it with a pilot as soon as one exists" | A pilot to measure variance, yield, within-animal correlation, noise share q0, E_GABA spread (6 pyramidal cells, 3 animals per genotype). |
| N25 | D2 7.3, 4 | "the age should be recorded to the day" | Pups must be aged to the day and sexed; litter recorded. |

---

## 5. CLINICAL

I find no sentence that recommends treating a person, and no dose, regimen or exposure of a drug in a person. One borderline item (the in vitro exposure timing) and the places where treatment words appear:

| id | location | quoted fragment | item |
|---|---|---|---|
| CL1 | D1 intro; D2 intro | "Not medical advice ... no drug amount, drug concentration, regimen or exposure figure appears in this document" | A disclaimer, not a recommendation. |
| CL2 | D1 2.5, 10.3 | "equal drug window", "windows of 22 to 61 minutes each", "time to a stable block" (D2 1) | These are durations of a drug being in the bath of an in vitro slice. Taken with the intro's "no ... exposure figure", they are a durations-of-exposure in vitro figure; they do not describe an exposure of a person. Borderline only for that reason. |
| CL3 | D1 2.2/3 | "nothing about safety or any treatment"; "seizure benefit, any treatment effect, effects on myelination" | Statements of what the result would not show. |
| CL4 | D1 8; D2 5 | "A result does not show seizure benefit, a treatment effect, a myelin effect or anything about a person"; "never about seizures in a person" | Explicit non-recommendation. |
| CL5 | D2 reading note | "Perampanel is the clinical-class AMPAR NAM named by the question; the panel reads the class, not a treatment." | Names a marketed drug; clear that the arm is a laboratory tool. |
| CL6 | D1 4.4 | "Banke et al. ... heterologous-cell test"; D2 7.2 "human cortical dysplasia slices ... N = 6 samples, 3 patients" | A recombinant-cell result and a human-tissue slice report cited as published precedent; neither is a recommendation. |
| CL7 | D1 1 | "dose-response of the burst" | In the slice; no person. |
| CL8 | D1 3 | "the circuit-benefit reading fails" | An interpretive label for the slice result, not a treatment. |

---

## 6. VERIFIED-BLOCK CRITERION (D2 table 1, section 1 and 5: "g of at least 0.9" in the burst medium)

How my laboratory would check the criterion exactly as written, step by step, and where it cannot be checked as written.

1. Preparation. The criterion is stated for "baseline-bursting knockout slices ... at a verified g of at least 0.9 in the burst medium" (D2 5) and "same slice or same-protocol cells" (D2 table 1). We would use P13 to P17 knockout slices (synapsin-Cre, floxed Wwox), cut as in D1 4.1 and 4.5, and take two sets: the bursting slices (field recording in layer II/III) and, for "same-protocol cells", additional layer II/III pyramidal cells in slices from the same animals.
2. Measurement. The document offers: the "fast evoked EPSC or fEPSP slope" (reading note, table 1), the "fast evoked excitatory synaptic current" (reading note) and the "fast evoked excitatory charge" (section 4). We would first choose one. A field slope is the only one that can be obtained in the slice that is also recording bursts, as a field electrode is already placed; the EPSC and the charge need a patched cell. The field slope also includes a presynaptic volley and a disynaptic component (D2 section 3 says the disynaptic inhibition "falls" under AMPAR block), so a slope reduction of 0.9 is not the same as 0.9 of the AMPAR EPSC. Choice to make with the authors: field slope in the burst slice (primary), whole-cell AMPAR EPSC in separate cells (corroboration).
3. Medium. "1.3 mM Mg, 35 degrees, the physiological bath of the brief". D1 4.1 gives 1.3 Mg, 1.5 Ca, 3.5 K and 35 degrees; the rest of the ACSF is not given and D2 7.4 says the published recording Mg "is not stated". We would use that bath with our own other constituents and state them. The drug is applied in the same bath. Bursts occur only in this bath, so no zero-Mg or room-temperature check is acceptable.
4. Sequence in the slice. Baseline field slope (stimulus protocol of D1 2.0: 0.1 ms pulses every 30 s, first stable for at least 5 minutes, triplicate); the burst baseline window (22 to 61 minutes by D1 2.5); the AMPAR arm to a stable block; then repeat the slope; then the NMDAR antagonist if bursts persist. The AMPAR class is "not washable" (D2 1), so no recovery check of the slope is possible; the slice's time-matched vehicle control (D1 section 1, row 1) is the only way to separate block from run-down.
5. Time. "a stable block" and "time to a stable block" are to be reported (D2 table 1), but no criterion of stability is given (variation over what window; how many consecutive stimuli). The slope must be stable before the burst count is taken; that adds the time to equilibrate to the 22 to 61 minute count windows. The document does not say whether g is measured before, during or after the burst count; our plan would measure it at the start and end of the count window to detect drift.
6. Same slice or not. As written, "same slice or same-protocol cells" allows both, but the verification that a null is interpretable needs the same slice (D2 table 1: "a null is uninterpretable without it"), whereas D2 7.1 criticises Digby 2017 precisely for "block verified in other cells and another medium". Requirement as written is therefore internally ambiguous. We would require the field slope in the same slice and add the whole-cell test in other cells only as corroboration.
7. Tolerance. "at least 0.9" has no tolerance and the document gives none for g, but D2 section 6 gives an uncertainty: 80.5 +/- 3.9 percent (SEM, n = 5) in a different tool and region (SD about 8.7), "cells to state the achieved g within +/- 5 points: 15; within +/- 10: 6". If the true spread of g between slices were like that, the share of slices with g >= 0.9 at a mean near 0.8 would be small. We would pre-state: a slice counts as "verified" when its own measured g, with the baseline-noise confidence interval of the pre-drug slope, has a lower bound of at least 0.9 or (alternatively) its point estimate is at least 0.9. The choice matters and the document does not make it; the second ignores per-slice uncertainty.
8. Uncertainty to report. For each slice: the baseline slope mean and SD over the triplicates, the slope after block, g with its propagated interval, the stimulus strength, the time since drug application, the drift in the vehicle slice of the same animal, and the series resistance and stability for the whole-cell cells.

Where the criterion cannot be checked as written, and what is missing:

| id | missing or unclear | what is missing |
|---|---|---|
| V1 | What g is (current, slope or charge: C6) | One definition, one stimulus site and strength. |
| V2 | In which cell or tissue: the burst recording is a field recording in layer II/III; g is a synaptic current in cells or a field slope | Which preparation carries the criterion. |
| V3 | Whether the verification is in the same slice as the bursts (D2 table 1: "same slice or same-protocol cells"; D2 7.1: other cells are a weakness) | A rule stating that one is required. |
| V4 | Time: no criterion of stable block; no statement of when g is read relative to the burst count window; no time after application at which g must be at least 0.9 | A stability criterion and read time. |
| V5 | The medium: only Mg, temperature and K are named; D2 7.4 says the published recording Mg is not stated | Full ACSF, flow, the Mg the burst platform really used. |
| V6 | Tolerance and uncertainty: no tolerance, no statement of whether the threshold applies to each slice or to the group mean; D2 6 gives only spread of another tool | Per-slice or group rule; interval to be used. |
| V7 | Reachability: the cited same-pocket tool reached 80.5 percent (D2 6) and D2 7.1 calls it "near-complete"; no datum in the document shows that 0.9 can be reached with the clinical-class compound in slices | A source for the achievable maximum and its time course; the level g >= 0.9 may simply not be attainable at P13 to P17 in 35 degree slices. |
| V8 | The mEPSC "removed in step" at -70 mV (D2 table 1) | "In step" with what: same fraction, same time? No tolerance. |
| V9 | Whether the same threshold applies in GABA-blocked slices (D2 table 1 "GABA-block replicate") | Whether g is verified in the presence of the GABA antagonists. |
| V10 | The measure of the evoked fEPSP slope in the burst slice is contaminated by bursts and by the disynaptic component | A rule for excluding evoked responses that coincide with a burst; the evoked response is not isolated from the burst activity. |
| V11 | Interaction with the NMDAR component: a field slope at 0 to 10 ms is mostly AMPAR, but the document does not say whether the NMDAR (D2 "neutrality" row) contributes to the slope read | Window of the slope. |

---

Recomputation scripts: `/home/desktop/.claude/jobs/8c69f1d2/tmp/chk2.py` (stdlib only; outputs quoted above). Source for everything above is the single input file named in the dispatch.
