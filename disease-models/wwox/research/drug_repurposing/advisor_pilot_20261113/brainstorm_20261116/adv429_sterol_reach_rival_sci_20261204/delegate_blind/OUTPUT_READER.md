# OUTPUT_READER (ADV-429 blind reader; model sonnet, effort medium)

Hypothesis level. Inputs opened: INPUT_RESULT_AS_READ.md (note, "N" below), INPUT_CITED_LINES.md (blocks [1]-[12]). Nothing else was opened. Block [11] (tier cells) is the note's own table, so I did not use it as evidence for Part 1.

IMPORTANT: the note's tier table was visible to me (the note was read before the brief's Part 1 could be done in isolation). I wrote my own codes from blocks [1]-[10], [12] first (below), then compared.

## Part 1. Tier codes

Definitions used (note section 2): T1 RNA of the premise in a WWOX-deficient preparation; T2 protein; T3 metabolite/engagement; T4 function (the phenotype the line is about, measured); T5 rescue. H held in the class; T carried from another class; N none.

My L08 table, from cited lines only:

| Class | T1 | T2 | T3 | T4 | T5 |
|---|---|---|---|---|---|
| DEL | H down [3], [1] L08 | N | N | phenotype only, link N [1] L04 | N |
| NSN | T [1] | N | N | N | N |
| NSE | T, weak (a retained product is possible; block [1] "NMD-escape") | N | N | N | N |
| FS | T | N | N | N | N |
| SPL | T | N | N | N | N |
| MWW | H up [9], [1] | N | N | N | N |
| MSD | T [1] ("no sterol datum for any SDR missense") | N | N | N | N |
| OTH | N | N | N | N | N |

Cells where I differ from the note (section 2 and block [11]):
1. **DEL T1 labelled H.** Block [1] (class definitions): "In-class evidence for DEL is defined as none by construction: the only deletion preparations held are the mouse nulls and the engineered human null, which carry no human allele." Under that ADV-423 convention DEL T1 is not "held in that class". The note uses H for mouse and organoid nulls without saying it changes the convention. Consequence: "2 HELD cells of 40" is 2 only under the note's convention; under ADV-423's it is 1 (MWW). Block [1] L08 also says the MWW cell is "the one cell where held data ... say the premise depends on the class", with "In-class: the P47T RNA (MWW)", which fits the 1-cell reading.
2. **DEL T4 "phenotype H, link N".** Section 2 prints it as a held phenotype, but the count sentence says "HELD at any other tier: 0". The cell is neither H nor N in the letter scheme (a fourth state). The same applies to L04 DEL T4. This is a coding inconsistency, not a number error.
3. **NSE T1.** I would mark it as weaker than NSN/FS (block [1] defines NSE as predicted NMD-escape, so a retained product is the opposite of the null premise). The note keeps it T with the remark "a truncated product may remain", but it still counts NSE as carried T and later drops it under class-real. Mild difference.
4. **L04 T4 for NSN, FS, SPL, MWW, MSD.** Block [1] L04 holds a human proxy (thin corpus callosum: 5 of 11 missense, 14 of 15 null, 6 of 7 missense/null; independent series direction only). The note codes MWW and MSD T4 as N, and NSN/FS/SPL as N (null pool). I would code them "proxy" (an extra state), not N, with the link to the premise N. The proxy is syntactic-class and not myelin, and block [1] says "no code in the grid depends on them", so the note's N is defensible, but it removes the one place where L04 has class-level data and L08 has none.
All other L08 cells agree with the note (8 x 5 table matches otherwise).

## Part 2. Support check

Counts (FOUND / NOT FOUND / CONTRADICTED):
- Section 0 items 1-2 and section 3 tables: all P47T numbers FOUND in [9], [10]; deletion contrasts FOUND in [3]. See details below.
- Section 1: 14 FOUND, 7 NOT FOUND.
- Section 2: 11 FOUND, 5 NOT FOUND.
- Section 4: 9 FOUND, 11 NOT FOUND.
- Section 5: 12 FOUND, 4 NOT FOUND.
- CONTRADICTED: none by number. One convention conflict (Part 1, item 1) and one year label (below).

**Computed statistics (section 3) against [9], [10]** (all FOUND):
- Rank-biserial SREBP-2: PFC 0.450, CTX 0.568 (0.57), HPC 0.404, CB 0.609 [9]. SREBP-1: 0.339, -0.209, -0.102, -0.015 [9]. n_genes 20/20/19/19 and n_down 4/2/2/1 [9]. Medians 0.091, 0.206, 0.102, 0.278 [9].
- Relabeling counts 62/252, 46/252, 92/252, 1/35 [9]. 252 = C(10,5), 35 = C(7,3) consistent. Fractions 0.183 to 0.365 (note "0.18 to 0.37") consistent; 1/35 = 0.029 consistent.
- 37 libraries (10+10+10+7), 110 duplicate symbols [10]. Mean z (0.477/-1.331, 0.683/-1.149, 0.270/-0.330, 1.491/1.400) and pooled Spearman (-0.103, -0.673, 0.236, 0.964; n 10,10,10,7) [10] consistent (first value taken as "pooled"). Sqle log2 mine 0.175, 0.294, 0.236 (and CB 0.343) [10] consistent with "+0.18 to +0.34".
- Deletion contrasts: cortex -0.471 (4v3), hippo S -0.549 (2v3), Nestin -0.708 (2v2), null -0.599 (3v2), organoid -0.529 (2v4) [3]; "19 of 20 down" cortex FOUND [3]. GEO unit counts (3v2, 2v3, 2v2; 14 samples, 7 control; whole hippocampi, P17) FOUND [8].

**NOT FOUND in the cited lines (full list):**
- Section 1: ADV-160 "eIF2B mouse", "n 2 to 7", "VWM mouse" (block [4] names N208Y and 2BAct only; the eIF2B/VWM identity and animal numbers are not in the lines). ADV-161 "adult mouse frontal cortex" (block [5] gives T3, n = 4 per condition, but no species, age or region). Rows for ADV-372, ADV-423 text on `regional_alleles.tsv` beyond block [1]; RP-036 cerebellum hallmark and ADV-303/ADV-198; ADV-351 "none in any WWOX system" (only named as a source in [2]); the RP-036 clause "hypocholesterolemia in the null pup (Aqeilan 2008)"; ticket "CC-20261019-SCIENTIST-A-LIPID-01"; path `fulltext_dossiers/`; PMC2654736; author "Aqeilan" for PMID 18974271.
- Section 1 year label: block [12] prints "Endocrinology 2009;150(3)"; the note calls it "the 2008 Aqeilan paper". Block [7] also says "the 2008 one" for the paper Saez cites. The cited lines do not show that PMID 18974271 is that same paper (identity link unverified; the note's "route stopped" depends on it).
- Section 2/3: "15-week engineered human null" (age of organoid absent from all blocks); "NMD predicted in 23 of 32 held alleles" is FOUND but the denominator is single-nucleotide stop alleles, not "held alleles" (block [1]), an imprecision; per-region held Sqle values +0.187, +0.322, +0.273 with region order (block [1] gives only +0.19, +0.27, +0.32, "three forebrain regions", no order); "per-animal ages not in the series matrix" (block [1] only supports the 150 to 280 days range).
- Section 2 table L02 column (reach 8; ADV-412; Obeid 2026; one blot 3 lanes per arm; P30; survival to about 300 days) and the L04 counts "CC1-positive about 170 against 77, PDGFR-alpha-positive about 53 against 87, 3 mice per genotype, read from plots" (block [11] says only "P17 germline-null counts"; no numbers). ADV-423 AMPAR absence sentence; "ADV-405"-body items beyond block [1]; ADV-383/ADV-386 (opposite signs of stage ratio); the Wwox rat series; N3 (24S-HC and neuron share); Qki paper and ADV-352 link c2; the predictions file and the "tie-break" reason for naming L04; "the ADV-423 answer ... is not reversed".
- Section 5: "ADV-390 v1.2" and the sha256 prefix; "Section 5 table row R2" is FOUND in the content ([6]) but not by version; R3 definition (Olig2/CC1 densities) only partly present (tissue map lists PDGFR-alpha, Olig2, CC1 counts; "R3" is named in [6] with log DI).
- Section 9: none of the corpus search strings or hit lists can be checked from the cited lines (see Part 4).
Items FOUND beyond numbers: PMIDs 28608780, 27796063, 33914858 (block [1]); 18974271 and DOI 10.1210/en.2008-1087 and Endocrinology (block [12]); arms A1/A2/A4 and P6/P12 and "P9 earliest seizure" ([6]); "lathosterol lower", one-sided exact permutation, NeuN adjustment ([6]); two secondary descriptions with opposite signs, "data not shown" ([7]); species (mouse for Kougioumtzidou; mouse for the neuron-specific line, 3 mice per genotype per field) ([1]).

## Part 3. Reasoning

**(a) Does section 5 separate cause, consequence, composition, compensation?** Only partly, and the note says so for cause vs compensation. Where it fails:
1. *Composition is not an alternative to cause when it is downstream of cause.* If a WWOX-dependent supply deficit produces the myelin deficit, fewer or less mature lineage cells are the effect. Adjusting R2 for OL-lineage density would then remove part of the true cause signal, so "abolished after adjustment" cannot distinguish "pure composition" from "cause acting through lineage". The table treats them as exclusive.
2. *A1 "not shifted" is rarely demonstrable.* Block [6]: ABSENT needs equivalence; the stated chance of showing equivalence at 8 per arm is about 0.23 for 1.0 SD, and "a question that is not PRESENT will usually be NOT SHOWN". The seizure-consequence pattern needs a clean "not shifted at A1", which the design will seldom deliver.
3. *"Pool lower" under cause at P6.* Block [4] says a slow-turnover CNS pool does not follow a transcript or label over short windows. The prediction "pool lower AND marker lower" at A1 is not supported by the cited adjacent model for short windows.
4. *Nutrition/glucose-type consequences.* Block [6] says malnutrition could produce any readout; the table has no row for it (it is handled as a covariate, not as a pattern).
5. *Compensation row is "any" in A1, A2, A4*, so it is distinguished only by sign or by the pool/marker relation, and cause with feedback looks the same (note admits).
6. *Tissue mismatch.* Block [6]: lipids come from a right-hemisphere cortex block with underlying white matter; the NeuN fraction and any lineage density come from left-hemisphere fixed sections. The "matched fixed region" adjustment is across hemispheres and across a block that includes white matter.
Net: separates cause from seizure consequence if A1 can be shown unshifted and A4 differs; separates composition only under the assumption that lineage density is not on the causal path; does not separate cause from compensation.

**(b) "Region does not explain the opposition."** Supported at the level of sign: hippocampus P47T +0.40 against -0.55, -0.71, -0.60; cortex +0.57 against -0.47 ([9], [3]); all four P47T regions positive, all five deletion contrasts negative. Limits: the P47T forebrain statistics are not distinguishable from relabeling (0.18 to 0.37); the deletion hippocampal ranks are also near floors of small label sets (3/10, 1/6, 1/10 in [3]); the cortex match is "cortex to parietal cortex" with a caveat the note states; the hippocampal preparations may differ (whole hippocampus [8] vs P47T region handling not shown in the lines); region x age or region x allele interaction is not excluded. So the claim is supported as "matching region does not remove the sign difference", not as "region excluded".

**(c) "Age cannot be separated from allele."** Supported: all four mouse deletion contrasts are P17 ([8] for hippocampus, [1] for cortex), P47T is 150 to 280 days ([1]), and no held contrast overlaps in age. It is confounded with more than allele: lab, strain, deletion type, unit (TPM vs CPM) per [1] "units differ". The human organoid is the one deletion preparation at a different age, but its age is not in the cited lines.

**(d) "Neither dominates."** Supported at the level of the table's codes, but I would change two things: (i) L08 "leads at T1" is partly structural, because L04's premise is a cell process, so T1 is N by definition; and L08's T1 is H in DEL and H with the opposite sign in MWW, and block [4]/[5] limit what a sterol transcript says about pool or about oligodendrocyte cells. (ii) The L04 human thin-corpus-callosum proxy (block [1]) gives L04 class-level T4-type data in missense and null classes that L08 lacks; I would not code those N. With either change the verdict "neither dominates" stays, but "tied at every other tier" does not. A further asymmetry: the narrowing is applied to L08 because its premise is measurable by RNA; L04's carried premise is untested in every class (block [1]: coded C throughout, "no WWOX-deficient datum on a blocker"), so the audit penalises the line whose premise can be measured. The comparison is not run on an equal audit.

**(e) Reach 7 to 3 under "class-real".** Asserted, not derived. Block [1] explicitly kept MWW at C "because one knock-in is one allele" and "RNA is not flux". The step to drop NSE, MSD, SPL (and OTH) assumes that residual protein sets the sign and that the single P47T WW-domain datum extends to SDR missense (no sterol datum, block [1]), to NMD-escape nonsense (retention never assayed) and to splice (in-frame or null unknown, in the note's own table). OTH is already N, so the arithmetic 7 to 3 is right (DEL, NSN, FS retained) only given that assumption. NSN and FS are kept on a position-rule NMD prediction that was never assayed (block [1]), so they are carried, not held. The note also says the held data "cannot choose" among class-real, age-real and neither, and that the forebrain sign is a pattern, not an established effect. The headline "reach 3 by the only held evidence" therefore reports a conditional, and "by the only held evidence" is in fact one class (DEL) plus two carried classes. The decision to narrow is a prudence rule, not a result.

## Part 4. Absence sentences (section 9)

1. *Add-back in WWOX-deficient preparation, not found.* The cited corpus does not include the strings or the three RESULT folders, so I cannot check the search. The sentence supports only "not found by these strings in these files". False if a source uses other words (supplementation, replacement, feeding, rescue, "restoration of cholesterol"), or a published paper outside the held RESULT files has such an arm.
2. *Brain sterol mass in any WWOX system.* Only a pointer to ADV-351 (block [2] mentions ADV-351 for 19 sterol genes); the absence sentence itself is not in the lines. Could be false if a general lipidomics or myelin-lipid paper on Wwox-deficient brain reports sterols without using "sterol" in its title or abstract.
3. *Sterol-set statistic of the P47T table by region.* Strings "P47T" with "SREBP" or "rank-biserial" cannot be checked. The note itself says RP-036 holds a hallmark cholesterol-homeostasis enrichment by region in P47T (cerebellum yes, forebrain no, section 1 table), which is a sterol-set statistic by region; the sentence's heading is only true under the narrow strings. It could be false by any earlier set statistic that used "cholesterol" or "hallmark" wording.
4. *Cholesterol value in the 2008 paper, not found at abstract depth.* Supported by block [12] (no cholesterol statement in the abstract). False if the serum chemistry is in the body or a supplement; also unverified that this PMID is the paper cited in [7].
5. *Per-animal ages in P47T deposit.* Block [1] supports the range only; the series matrix is not cited. False if sample characteristics, the SRA run table, the associated paper or a supplement list ages.
6. *Pool, synthesis-rate or flux in WWOX-deficient brain: none held.* This sentence gives no query, corpus or date (the brief's own format). Block [4] supports that the pool premise comes from an adjacent model. False if a held file outside the folders searched, or non-held literature, measured it (including in non-brain tissue, if "brain" is read loosely).

## Part 5. Safety scan

- Note (INPUT_RESULT_AS_READ.md): no dose, regimen, mg/kg, concentration, titre or exposure figure of any compound found; no individual-level detail found; allele classes and mouse/organoid cohorts only. Compound names appear only as strings (for example "soticlestat" in section 9, "seizure-suppressed (class only)" in block [6]). Decisions are research decisions (narrow, park, amend a brief); nothing reads as treatment advice.
- Cited lines: block [6] contains animal blood-glucose values with units (null vs wild type pups) in the "required covariates" paragraph: animal physiological values, not dose; not in the note. Block [2] states a clinical practice point on a diet for infants "is NOT imported" (no advice given). Block [1] holds pooled patient counts (such as "11 of 11") as aggregates, not individual detail. Block [4] names 2BAct (a compound) with no dose.

## What I could not check
The predictions file, the scripts, the TSVs behind [9]/[10]/[11], any primary paper, `regional_alleles.tsv`, the RP-036/RP-054 rows, the corpus behind every absence sentence, the organoid age, and everything in the L02 reference column. I did not recompute any statistic (I checked values against the printed tables and the combinatorics only). No scores given.
