# ADV-411 result: an independent second coding of the ADV-409 pre-seizure reference class, and what it does to F3 (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Rodent literature at gene and readout-class level; no individual-level detail; **no dose, regimen, concentration or exposure figure of any compound appears in this folder** (grep of every file in the folder for amounts: no hit). No outside contact, no spend, no mandate bound, `mandate_watch` not touched, SCI_CODEX not contacted and no Codex file opened. RP-045 and the sealed ADV-174/ADV-175 material untouched. No external report is involved, so no report hash applies. Depth ceiling (operator, 2026-12-03): abstract or open full text, labelled; no PDF request. Predictions, comparator and counting rules fixed before the delegate ran and before I opened any source: `PREDICTIONS_ADV411_FIXED_BEFORE_DELEGATE.md` (commit 13e1d7c33). **Measured cost** (`session_model_census.py --json`, own project folder, 2026-12-04, taken just before landing): this window 57 turns, model claude-sonnet-5-5 throughout, effort high, first-turn context 32,125, peak context 198,697, cache read 6,681,927, cache creation 198,695, output 65,977 tokens; the one delegate (legend-delegate, sonnet, effort medium, read back on all 39 turns): 39 turns, 41 tool calls, first-turn context 19,834, peak 160,993, cache read 3,242,600, cache creation 160,991, output 46,484 tokens.

## Decision first

1. **F3 stands: 0.40 / 0.40 / 0.20, unchanged.** Under every coding I computed (ADV-409 as published, the second coder as returned, the second coder after the P35 rule, and the sentence-resolved table) **no PUP-class readout has a primary cell at n of 5 or more; the maximum is 1** (a PUP-oligo label the second coder gave to the mouse myelin paper; none under the resolved table). The pre-declared F3 rule needs n of at least 5, so it returns "no update" under all four. The recommendation on glial readouts (state ABSENT as the expected common outcome for stain-level glial and OPC readouts in a neuron-restricted cohort, give the OPC stage ratio its own line if the sheet is revisited) **stands**, and is slightly better supported than in ADV-409, because the two oligodendrocyte-lineage nulls are now verified at body depth (below).
2. **The headline direction share survives, but its composition and its stability do not.** Resolved table (set B, mouse, primary class, replicate unit: study cell): **deficit 2 of 6 = 0.333 (exact 95% 0.043 to 0.777)**; with the one tie coded `mixed` counted as deficit, 3 of 6 = 0.500 (0.118 to 0.882); any difference 6 of 10 = 0.600 (0.262 to 0.878). The same 2 of 6 as ADV-409 **by coincidence**: one of the two deficits changed (the KCC2 cell became a tie, a Gabrg2 NeuN cell entered). Across the defensible alternative calls on four cells the direction share runs from **1 of 7 (0.143; 0.004 to 0.579) to 3 of 6 (0.500; 0.118 to 0.882)** (`receipts/b_sensitivity.output.txt`). One miscoded cell moves the point estimate by 0.07 to 0.17, as the assignment suspected; the intervals overlap throughout and none excludes 0.333.
3. **Counts under the second coding (primary class, mouse unless stated).** Oligodendrocyte-lineage: **1 primary cell** (mouse Scn8a, 0 of 1, body depth) under the literal rule; the rat cell moves to sensitivity because its control is a Wistar strain and not a wild-type littermate (rule I5), giving 0 of 2 if a strain-matched control is accepted; the second coder itself also returned 1. **Germline (stratum G): 7 cells, deficit 2 of 5 with direction (0.400; 0.053 to 0.853), any difference 4 of 7 (0.571; 0.184 to 0.901)**, against 7 cells, 1 of 5 (0.200) in ADV-409; stratum N: 3 cells (was 2), 0 of 1 with direction (the tie), any difference 2 of 3.
4. **The three removals of I3 (checked against their sources by me, independently of the delegate): two stand, one does not.** The two Arx cells (apoptosis and Arx-positive density at P7) **stand**: the paper puts the apoptosis wave at the spasm onset in its own words. The Gabrg2 A105T cell **does not stand under the rule as it was committed**: the rule admits a measurement "at an age the paper itself calls pre-onset", and this paper calls its P1 and P7 readouts pre-onset; ADV-409's stated reason (Nissl staining after behaviour at 4 to 6 months) concerns a **different readout** from the abstract's pre-onset neuronal loss (a P7 NeuN count). What the paper does show is that its own onset statements contradict one another, a ground ADV-409 used but did not write into rule I3 before the search. Both treatments are shown (decision 2). Neither moves F3.
5. **ADV-409 needs five wording corrections, none of which changes a decision** (section 6): the oligodendrocyte count ("0 of 2" becomes "0 of 1 primary, 0 of 2 with the rat"), the Gabrg2 removal reason, the stratum of the Tsc1 inducible line, the KCC2 outcome, and the Gad67 outcome in the tier L row.
6. **The second coder itself made a rule slip that a reader should know about:** it did not apply the tier L rule (onset later than P35) and counted five papers as primary. I report its table as returned (set A, 23 cells) and after applying that rule to its own onset ages (set A', 12 cells, post hoc, labelled); neither is "the" second coding, and the sentence-resolved table (set B) is mine.

## 1. How it was run

| Step | What |
|---|---|
| Blind input | One delegate (legend-delegate, sonnet, effort medium, requested and read back as medium) received only `delegate/INCLUSION_AND_CODING_RULES.md` (sections 1 and 2 of the ADV-409 predictions file, extracted without edit, 21 lines), a shuffled list of 15 PMIDs with no label (primary, tier L or removed), and the brief. No ADV-409 file, forecast, F3 value, outcome, class or stratum. |
| Delegate routes | PubMed connector abstracts for all 15; PMC full text through the connector for 13 (read by keyword windows, not end to end); no free text for 38214769, and no PMC id for 39374769 and 30593850 (abstract depth). No challenge, refusal or failed route. |
| My source checks | Europe PMC `fullTextXML` for PMC13526221 (42615842), PMC8675202 (34877936), PMC13285258 (41841337), PMC4785342 (26961412): HTTP 200 each, one request each. PMC9076538 (35501379): request **timed out, route ended, not retried**; I read that paper through the PubMed connector `get_full_text_article` instead (a different tool, labelled as such, not a retry). PubMed connector full text also for PMC7132796 (Arx) and PMC12501280 (Gabrg2). Windows read by keyword (the script the keyword-window fetcher in the scripts folder of this directory and an inline connector-file search); **no paper was read end to end**, and a keyword window can miss a sentence. Third-party full texts were not kept in the repository. |
| Counting | the comparison-count script in the scripts folder of this directory (the ADV-409 definitions, stdlib, exact Clopper-Pearson) on four sets; `receipts/compare_counts.output.txt`. Set C reproduces ADV-409's published tables exactly (9 cells, 2 of 6, 5 of 9, stratum G 1 of 5). |

Files: `TABLE_ADV411_SET_B.tsv` (resolved table with every cell, primary, tier L and out), `delegate/TABLE_SECOND_CODER.tsv` (35 rows as returned), `delegate/SECOND_CODER_NOTES.md`.

## 2. Cell-by-cell comparison (all 15 papers)

Counted status is as in ADV-409 (P primary, L tier L, X removed or out). Outcome and class are shown only where they differ or where the cell exists on one side only.

| PMID, line | ADV-409 | Second coder (as returned) | Resolution |
|---|---|---|---|
| 26003087 Tsc1-GFAP cKO (cytokine mRNA, 2 wk) | P, astro, altered-other, A, body | P, signalling, altered-other, U, body | outcome agrees; class and autonomy: **D08** |
| 30593850 stargazer | P, neuronal, deficit, A, abstract | P, neuronal, deficit, U, abstract | agree (autonomy not decided by the abstract) |
| 41841337 Scn1a+/- | P, astro, none, X, body | P, astro, none, X, body; **plus** neuronal layer thickness, none | agree; extra cell: **D09** |
| 35501379 Scn8a mouse | P, oligo, none, X, abstract | P2, oligo, none, X, **body** | agree, now body depth (P21 given by the paper as "before seizure onset") |
| 35501379 Wag/Rij rat | P, oligo, none, X, abstract, onset unverified | **not counted** (control is a Wistar strain, I5), body | **D04** |
| 34877936 Tsc1 inducible | P, neuronal, altered-other, **G (assumed)**, abstract | P1, neuronal, altered-other, **N**, body | **D03**: second coder right |
| 42615842 Tsc1-GFAP cKO | P, neuronal, **deficit**, X, abstract | P1, neuronal, **mixed**, A, body; **plus** pS6 signalling | **D01**, **D02** |
| 39374769 Scn1a E1099X | P, signalling, altered-other, abstract | same, abstract | agree |
| 42424614 Scn1a+/- | P, neuronal, none, A, body | P2, neuronal, none, U, body; physiology row out | agree |
| 32033960 Arx (2 cells) | removed (I3) | all four rows out | agree: removal stands (section 4) |
| 41053028 Gabrg2 A105T (2 cells) | removed (I3) | **counted**: NeuN P7 deficit; chemokine and cytokine mRNA altered-other; two later rows out | **D06** (section 4) |
| 26961412 Pten cKO | L (2 cells; Gad67 deficit, sprouting altered-other) | counted as P1 (3 cells: neuronal mixed, Gad67 deficit, Gfap altered-other) | **D10** (tier), **D11** (outcomes) |
| 21962519 Cntnap2 | L (neuronal deficit, GAD1 deficit) | counted as P2 (neuronal altered-other, GAD1 deficit) | **D10**, **D11** |
| 34826216 Scn8a N1768D | L (GFAP none) | counted as P1 (GFAP none; two rows out) | **D10** |
| 38348743 Scn8a N1768D transcriptome | L (metabolic altered-other) | counted as P1 (4 rows; metabolic *opposite*, gliosis, CREB; BBB out) | **D10**, **D11** |
| 38214769 Synapsin II | L (signalling altered-other) | counted as P1 (metabolic and signalling, both altered-other; physiology out) | **D10** (class split, no outcome change) |

Matched cells (same paper, line and class on both sides): 16. **Identical outcome in 12 of 16 (75%)** (ADV-409 against the second coder as returned); differing outcome in four (KCC2, the sprouting and synapse-marker cell, the Cntnap2 positioning cell, the oxidative-phosphorylation cell). Counted status differs for 8 of 15 papers (five by the tier L slip, one by the rat control, one by Gabrg2, one by the extra layer-thickness cell). Rows with no ADV-409 counterpart: 16 of the second coder's 35 rows; 7 of them it counted as primary (the layer-thickness cell, pS6, Gfap in the Pten line, the Gabrg2 cytokine cell, and the gliosis, CREB and metabolic-split rows of two tier L papers) and 9 it did not count (physiology, microglia, glutamine-synthetase, blood-brain-barrier, RNA-seq and the Arx astro and cytokine rows).

## 3. Disagreements and their deciding sentences

Verdict: `1 RIGHT` (ADV-409), `2 RIGHT` (second coder), `BOTH PARTLY`, or `DOES NOT DECIDE`. Sentences are quoted from the text as retrieved and abbreviated.

| # | Disagreement | Deciding sentence (source, depth) | Verdict |
|---|---|---|---|
| D01 | KCC2 outcome, deficit against mixed (42615842) | "KCC2 expression was significantly decreased in hippocampus at P14 and in both cortex and hippocampus at P35" (Results 3.1; body); onset "approximately 4 weeks" (Methods) | **2 RIGHT.** At P14 only the hippocampus is lower; the abstract's "including prior to the onset of seizures" hides the cortex null. Merged by the ADV-409 counting rule (several readouts of one class in one line, modal outcome, tie `mixed`), the cell is `mixed`. |
| D02 | Extra pS6 cell (42615842) | "pS6 was correspondingly increased in the cortex and hippocampus of Tsc1 GFAP CKO mice" (Results; age of this panel not stated in the window) | **DOES NOT DECIDE** (age not confirmed); sensitivity only. |
| D03 | Stratum G (assumed) against N (34877936) | "Tsc1 fl/fl-Camk2a-Cre ERT2 ... resulting in Tsc1 deletion in CAMK2A neurons"; "On day 8 ... a time point when the first mice showed seizures" (Methods, Results; body) | **2 RIGHT.** A cell-type-restricted conditional deletion is stratum N by the rule; onset is numeric (day 8), so the cell is tier P1, not P2. |
| D04 | Rat oligodendrocyte cell counted or not (35501379) | "Before seizure onset, at 1.5 months of age, control rats and Wag/Rij (seizure) rats exhibit equivalent OPC proliferation"; seizures "spontaneously begin around 2 months"; "Wistar ... is used as a control for Wag/Rij rats" (Results; body) | **BOTH PARTLY.** ADV-409's "onset unverified" is resolved in its favour (pre-onset is stated, 1.5 against about 2 months); the second coder's exclusion is right on the literal I5 text (a related strain, not a littermate). Set B excludes it; the sensitivity includes it. |
| D06 | Gabrg2 A105T removed or counted (41053028) | Abstract: "neuronal loss and microglia activation prior to seizure onset"; Results: "significant reduction in NeuN-positive neurons in KI mice at P7 (Fig. 7F)"; "expression of ccl2 and ccl5 ... prior to the onset of seizures" at P1 and P7; against it, "dead mice had frequent generalized tonic-clonic seizures (GTCS) before their death", with about 75% dying before one week and a peak at P7; Introduction: seizures "as early as P14"; Discussion: "spontaneous seizures are first detected more than two weeks later" (than P14) | **2 RIGHT under the rule text** (own label admits the cell); ADV-409's stated reason was a different readout (Nissl after behaviour at 4 to 6 months), while its real ground, the paper's contradictory onset statements, is a reading the committed rule does not contain. The cell is flagged `onset-contradiction` and shown with and without it. |
| D08 | Class of whole-brain cytokine mRNA, astro against signalling (26003087) | "Only the mRNA levels of CCL2, IL-1β, and CXCL10 were increased in two-week-old Tsc1GFAPCKO mice" (Results, whole brain; per the second coder, not re-read by me) | **DOES NOT DECIDE.** The six classes do not name cytokine RNA. Set B uses `signalling` (the readout is pathway-level, not an astrocyte marker); the outcome (`altered-other`) is the same either way. |
| D09 | Extra layer-thickness cell (41841337) | "Pyramidal and granular cell layer thickness was generally unchanged except for a modest increase in the CA3 cell dispersion at disease aggravation" (Results; body) | **BOTH PARTLY.** The sentence supports `none` at the presymptomatic stage; the paper calls it "macroscopic structural" change, which I4 (cell number, density, position, maturation, morphology, synapse count) does not list. Excluded from B, included in the sensitivity. |
| D10 | Tier L papers counted as primary by the second coder (26961412, 34826216, 38348743, 21962519, 38214769) | Rule I2: "Models with documented onset later than P35 are tier L"; the second coder's own onset ages are 8 to 10 weeks, 8 to 16 weeks, about 3 months, over 6 months and after 2 months | **1 RIGHT.** A rule slip by the second coder, decided by the rule sentence it was given. |
| D11 | Outcomes in tier L rows | (a) Gad67, 26961412: abstract "decreased at 6-8 weeks"; Results "expressed at a lower level ... (P = 0.2817)", coded deficit by both coders on the abstract (verified in the body by me: not significant, so `none`). (b) Cntnap2 neuronal positioning: no deficit direction for positioning in the rule, so `altered-other` (the second coder). (c) Oxidative phosphorylation, 38348743: "females exhibited enhanced oxidative phosphorylation", the readout is sex-specific (abstract) | (a) **both coders wrong on the abstract; body decides `none`**; (b) **2 RIGHT**; (c) **BOTH PARTLY** (up in females is "opposite" for an energetic marker; males not stated). All tier L: no change to the primary class. |

D05 and D07 (Scn8a mouse and Arx rows) are agreements and are listed in section 2 only.

**The two explanations.** There are nine disagreement items (D01 to D04, D06, D08 to D11). Their causes: a gap or ambiguity in the rule text underlies five (D04 control type, D06 contradictory onset, D08 class of cytokine RNA, D09 layer thickness, D11c sex-specific direction); ADV-409 reading an abstract where the second coder read the body underlies four (D01, D03, D11a, D11b); one is a rule slip by the second coder (D10); D02 is undecided by the text. **D1 (the abstract does not decide):** *not supported as framed.* Of the six primary cells ADV-409 coded at abstract depth, four were re-read at body depth by the second coder and three of those four changed in at least one field (R07 counted status, R09 stratum and tier, R10 outcome); the two that stayed at abstract depth for both coders (stargazer, Scn1a E1099X) agreed on outcome. So disagreements follow depth asymmetry and rule gaps, not two coders reading one ambiguous abstract. **D2 (a first-pass coding error, at least two `1 WRONG`): present**: D01 and D03 in the primary class, D11a and D11b in tier L; D04 and D06 are partial. Where the two codings agree and both rest on the abstract, neither could check, and that part of the class remains unverified.

## 4. The three removals of rule I3, against their sources

| Removal | What the source says (my read; body depth) | Verdict |
|---|---|---|
| Arx(GCG)10+7 apoptosis, and NeuN survival at P14 (R02, 32033960) | "the onset of this wave coincides with the onset of the spasms phenotype"; apoptosis significant at P7, not at P1 or P4 (two-way ANOVA with Bonferroni); spasms "monitored daily from P7 to P11"; the abstract's "Neonatal presymptomatic treatment" refers to the treatment, not the measurement; the NeuN count is at P14, after the spasm period | **Stands.** P7 is the age of onset by the paper's words; no numeric onset and no pre-onset label for any readout. One undecided point: a P1 and P4 apoptosis reading precedes the stated onset, but the paper reports its null only through the P7 contrast, so no outcome sentence exists to code. |
| Arx-positive density at P7 (R03, same paper) | "Mean Arx+ density ... at P7 in the retrosplenial agranular region (P=0.0225) and motor cortex (P=0.0017) ... of mutants compared to WT"; ACTH given "after spasm recordings at ages P7-P10" | **Stands** (measured at P7, the age said to coincide with onset). |
| Gabrg2 A105T neuronal loss (R04, 41053028) | see D06: the pre-onset readouts are P7 NeuN and P1 and P7 chemokines; the Nissl count at 4 to 6 months is a different cell and is not pre-onset | **Does not stand under the committed rule text; stands only under a reading ("contradictory onset statements") that the rule does not contain.** Reported both ways. |

## 5. Counts under each coding (exact Clopper-Pearson 95%; mouse unless stated; the replicate unit is the study cell, not the animal)

Full tables: `receipts/compare_counts.output.txt`.

| Set | Cells (papers) | Strata | Direction share, lower (mixed not deficit) | Upper (mixed as deficit) | Any difference | Oligo cells | Germline cells, direction |
|---|---|---|---|---|---|---|---|
| C: ADV-409 as published | 9 (8); mouse 8, rat 1 | G 7, N 2 | 2/6 = 0.333 [0.043, 0.777] | same | 5/9 = 0.556 [0.212, 0.863] | 2 (0/2) | 1/5 = 0.200 [0.005, 0.716] |
| A: second coder as returned | 23 (14) | G 16, N 7 | 4/12 = 0.333 [0.099, 0.651] | 6/12 = 0.500 [0.211, 0.789] | 16/23 = 0.696 [0.471, 0.868] | 1 (0/1) | 3/9 = 0.333 [0.075, 0.701] |
| A': A with the P35 rule (post hoc) | 12 (9) | G 8, N 4 | 2/7 = 0.286 [0.037, 0.710] | 3/7 = 0.429 [0.099, 0.816] | 7/12 = 0.583 [0.277, 0.848] | 1 (0/1) | 2/6 = 0.333 [0.043, 0.777] |
| **B: resolved by sentence** | **10 (9)** | **G 7, N 3** | **2/6 = 0.333 [0.043, 0.777]** | **3/6 = 0.500 [0.118, 0.882]** | **6/10 = 0.600 [0.262, 0.878]** | **1 (0/1)** | **2/5 = 0.400 [0.053, 0.853]** |

Set B by class: neuronal 5 cells (2 deficit, 1 none, 1 mixed, 1 altered-other), oligodendrocyte-lineage 1 (none), astrocytic 1 (none), signalling 3 (all altered-other), interneuron 0, metabolic 0. By depth: abstract 2 cells (1 of 1 deficit), body 8 cells (1 of 5; 3 none, 1 mixed). Sensitivity of B to the literal calls (`receipts/b_sensitivity.output.txt`): rat accepted 2 of 7 (0.286); layer thickness accepted 2 of 7; pS6 accepted 2 of 6; Gabrg2 removed 1 of 5 (0.200; 0.005 to 0.716); Gabrg2 removed plus rat plus layer thickness 1 of 7 (0.143; 0.004 to 0.579); KCC2 left as deficit 3 of 6 (0.500; 0.118 to 0.882). Tier L (second coder after the rule slip): 11 rows in 5 papers, listed in set B with the corrected outcomes.

Reporting (second coder, primary rows): replicate unit stated as animal in 10 of 12 (A') and blinding stated in 4 of 12; both in 4; tier P2 (label only) 3 of 12; numeric gaps in 7 of 12 (1, 1, 2, 3, 7, 14, 14 days). The pattern is the reverse of ADV-409's reporting counts because the second coder read bodies; **the 3 of 9 in ADV-409 was a depth effect** (as it said), and the numeric gaps remain short in few cells only.

**E1 and E2 under the resolved table.** E1 (abstract direction share above body direction share, both n of at least 4): abstract n is 1, body n is 5, **not scorable**; one illustration outside the primary class: the Pten Gad67 abstract says "decreased" and the body gives P = 0.2817 (D11a), which is the E1 pattern in a tier L row. E2 (A above X, both n of at least 4): not scorable (A or X n of 1 to 3 with direction).

## 6. What in ADV-409 should read differently (corrections, none changes a decision)

1. Decision item 3 and section 8.2 ("oligodendrocyte-lineage 0 of 2", "pre-seizure nulls, abstract depth, onset age unverified"): the mouse cell is verified at body depth with its own pre-onset label (P21, onset about P21, n of 4 against 3 mice; all collection and analysis stated blinded); the rat cell is verified pre-onset (1.5 against about 2 months) but its control is a Wistar strain; so "0 of 1 primary at body depth, 0 of 2 if a strain-matched control is accepted".
2. The Gabrg2 removal reason (section 2, tier L and removed list): the abstract's pre-onset neuronal loss is the P7 NeuN count, not the Nissl count at 4 to 6 months.
3. R09 (34877936): stratum N (Camk2a-CreERT2, neuronal deletion), tier P1 (numeric onset day 8), body depth.
4. R10 (42615842): `mixed` (hippocampus lower at P14, cortex not), body depth.
5. L01 (26961412): Gad67 `none` on the body sentence (P = 0.2817), and the neuronal tier L cell also contains higher synapse markers (`opposite`, tie with the sprouting).

## 7. Predictions scored

| # | Prediction | Outcome |
|---|---|---|
| 1 | 8 to 12 primary cells returned (0.60); at least one cell only the second coder found (0.60) | **As returned: 23, no; after the P35 rule: 12, yes.** Cells only in the second coder: **yes** (8) |
| 2 | at least 80 percent identical outcome (0.55); at least one disagreement (0.92); at least three (0.55) | **75 percent: no**; yes; yes (4) |
| 3 | counted status differs on at least two papers (0.85), at least four (0.40); Gabrg2 counted as a deficit (0.70); Arx counted (0.55) | **yes; yes (8 papers); yes; no** (Arx out) |
| 4 | both oligo cells none and primary (0.40); not countable or other (0.45); one none and one other (0.15); oligo count 2 (0.40), 0 or 1 (0.60) | **The 0.15 branch** (mouse counted, rat none but not counted); oligo count **1** (the 0.60 branch) |
| 5 | direction share 0.20 to 0.50, sets A and B (0.55 each); every interval includes 0.333 (0.95) | **A 0.333, B 0.333: yes; yes** |
| 6 | stratum G cells 5 to 9 in B (0.75); stratum of 34877936 differs (0.40); stratum N 2 to 4 (0.70) | **7: yes; yes; 3: yes** |
| 7 | D1 present (0.60); D2 present (0.45) | **D1 no; D2 yes** |
| 8 | each removal stands (0.65 each); at least one does not stand (0.40); at least one undecidable (0.35) | Arx **stands (2 cells)**; Gabrg2 **does not stand under the rule text** (the 0.40 branch); undecidable: no |
| 9 | no PUP cell at n of 5 (0.95); F3 stands (0.93); wording change on glial readouts (0.30) | **yes; yes; yes** (oligo "0 of 2" corrected) |
| 10 | unit stated in fewer than half (0.80); blinding in fewer than half (0.85) | **No** (10 of 12 stated animal); **yes** (4 of 12) |
| 11 | a challenge, refusal or non-200 answer (0.15) | **Yes in the stop-rule sense**: one request timed out (no HTTP answer, route ended, not retried); no challenge or refusal |
| 12 | delegate under 80,000 tokens and 40 tool calls (0.70) | **No** (161,986 tokens as reported by the harness, 41 tool calls; context grew to 161,000 because full texts were searched inside the saved connector output) |

Calibration notes: I over-predicted the effect of abstract ambiguity (D1) and under-predicted the effect of the second coder reading bodies where ADV-409 read abstracts; the useful finding is that the headline held while two of its parts moved; I also did not anticipate that a model given the tier rule would not apply it.

## 8. Limits stated

- **The second coder is a model reading the same literature as the first**; agreement measures reproducibility, not truth. Where both rest on an abstract and agree (stargazer, Scn1a E1099X, the Pten abstract statements) neither could check, and the rows remain at abstract depth.
- **Set B is my resolution**, made by reading the rule literally (I3 own label, I4 listed readouts, I5 littermate control) and shown with its sensitivities; a different literal reading moves the share inside the range above.
- **I read by keyword windows**, and the delegate did the same; I opened no paper end to end, so a sentence outside the windows could change a cell. The Arx P1 and P4 apoptosis readings and the pS6 age remain undecided by the text I read.
- **Everything in ADV-409 section 7 still applies**: publication bias, "pre-seizure" is usually the paper's own label, the pup brief's window of days against weeks in the class, and that the class counts reports, not preparations. Nothing here concerns Wwox biology.

## 9. Recommendation to ADV (not an edit of any sheet)

1. **Leave F3 at 0.40 / 0.40 / 0.20.** Confirmed under four codings.
2. **Apply the five wording corrections of section 6 when ADV-409's text is next quoted;** the recommendation on the OPC stage ratio and on stating ABSENT as the expected common outcome stands, and is now backed by two body-depth pre-onset nulls (mouse P21, rat 1.5 months) plus the stain-level glial null at presymptomatic ages (Scn1a, body depth).
3. **Do not quote the direction share as a point value.** Quote "2 of 6 (0.04 to 0.78); 1 of 7 to 3 of 6 across defensible calls".
4. **If the class is ever reused, write into the rule before the search:** the tier L rule as a mechanical step; which control counts for a spontaneous (non-gene) line; whether tissue-layer thickness is a readout; how a paper whose onset statements contradict is handled; and where whole-tissue cytokine RNA belongs. Those five gaps caused most disagreements, not the abstracts.

Folder: `PREDICTIONS_ADV411_FIXED_BEFORE_DELEGATE.md`, this file, `TABLE_ADV411_SET_B.tsv`, `delegate/` (brief, rules, PMID list, second-coder table and notes), `scripts/` (comparison counts, sensitivity, keyword-window fetcher), `receipts/` (count outputs).
