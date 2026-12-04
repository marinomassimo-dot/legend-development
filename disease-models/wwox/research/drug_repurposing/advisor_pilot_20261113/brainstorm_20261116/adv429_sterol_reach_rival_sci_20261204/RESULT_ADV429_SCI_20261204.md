# ADV-429 result: what the sterol line's reach rests on, the strongest rival on the same tiers, and the cheapest separating measurement (SCI, 2026-12-04)

Hypothesis level. Not medical advice; it supports discussion with a treating clinical team and never replaces one. Allele-class level only; no individual-level detail; no dose, regimen, concentration or exposure figure of any compound anywhere in this folder. Research decisions only. No outside contact, no spend, no mandate bound; Codex dossiers read only through held files; the ADV-407 worktree, the sealed ADV-174/ADV-175 material and RP-045 not read or touched. Predictions fixed and committed before any new value: `PREDICTIONS_ADV429_FIXED_BEFORE_COMPUTING.md` (commit 697af352a). Computation: `adv429_sterol_sets_p47t.py`, outputs in `results/`. Cells: `cells_tiers_adv429.tsv`.

## 0. Decision first

1. **Narrow the sterol line (RP-054c) from "reach 7 classes" to "reach 3 classes by the only held evidence" (DEL, NSN, FS: the null-like classes), at the juvenile window, and keep it as one measurement column, not as a lever.** The 7-to-3 step is a conditional derivation, not a finding: it holds only if residual protein sets the sign (UNVALIDATED HYPOTHESIS, one allele, one laboratory); NSN and FS stay only on a never-assayed NMD prediction; ADV-423 kept MWW at C because one knock-in is one allele. The narrowing is a decision about how the line is carried, chosen because the held contradicting datum outweighs a carried premise. Of 40 class-by-tier cells it has 2 HELD cells: DEL tier 1 (RNA, juvenile mouse and engineered human null, direction down) and MWW tier 1 (RNA, adult knock-in, direction UP). No cell is held at protein, metabolite, rescue; the one phenotype it is about (hypomyelination) is held only in DEL-like mice and has no held link to sterol. If the sign opposition is a property of the allele class, the retained-protein classes (NSE, MWW, MSD, SPL, OTH) lose their carried premise: reach 7 becomes 3.
2. **The knock-in sign opposition is more than the one gene Sqle.** On the held P47T count table (GSE215425; animal = unit; same statistic and list as ADV-352) the 20-gene SREBP-2 target set has a positive rank-biserial in all four regions: PFC +0.45, parietal cortex +0.57, hippocampus +0.40 (5 v 5), cerebellum +0.61 (4 v 3); the five deletion contrasts are -0.47 to -0.71. The SREBP-1 lipogenic list does not share this (PFC +0.34, cortex -0.21, hippocampus -0.10, cerebellum -0.02). **Region does not explain the opposition** (hippocampus and cortex exist on both sides, same signs as the whole). **Age cannot be separated from allele on held tables**: all four mouse deletion contrasts are P17 (GEO design text, checked 2026-12-04), P47T is 150 to 280 days with no per-animal age.
3. **Strongest rival (named before the tables): L04, the AMPAR-antagonist myelination arm.** On the same five tiers neither line dominates: L08 leads at tier 1 (RNA); both hold the same phenotype at tier 4 (hypomyelination in DEL-like mice) and neither holds a link from its premise to the phenotype, nor tiers 2, 3, 5. L08's counter-evidence is a held sign opposition in a class; L04's is an external direction conflict (two routes predict opposite signs of the stage ratio). **The cheaper discriminating test is L08's**: its measurement is already a column of the existing pup brief (R2) and needs no new animal and no compound; L04's Stage 1 needs a separate wild-type cohort and a test compound.
4. **Cause, consequence, compensation: the existing pup brief (ADV-390 v1.2, R2, arms A1 P6 / A2 P12 / A4 P12 suppressed) can separate them, but as written it does not.** It tests lathosterol in ONE direction (lower) with a one-sided test and assigns no outcome pattern to any of the three readings (section 4). Two text amendments, no animal and no assay added, fix this; they are proposed, not applied (the brief is another assignment's file).
5. **Inconclusive use** (section 7): if R2 comes back flat, normal or not shown in A1 and A2, the sterol line is parked with a reopening condition, and nothing else in the portfolio moves.

## 1. Duplicate check by content (what is already held, before the audit)

Query 2026-12-04; files: RESULT of ADV-160, ADV-161, ADV-352, ADV-372, ADV-423; portfolio rows RP-036, RP-054; `COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md`. Held on the sterol line, each one line, replicate unit and species stated:

| Held | Source, system, unit | What it says | Depth |
|---|---|---|---|
| Sterol transcripts, pool and labelled synthesis in an adjacent model | ADV-160, eIF2B mouse, animal, n 2 to 7 | chronic genotype contrast: transcripts, free cholesterol (about 0.8) and labelled synthesis (about 0.76) agree in direction; acute withdrawal moves transcripts, not pool or label | full text and workbook |
| Sterol genes in oligodendrocyte-lineage nuclei | ADV-161, adult mouse frontal cortex, T3, 4 animals per condition | genes detected in 1.6 to 4.5 percent of nuclei; no sterol gene listed in OPC or oligodendrocyte states; Hmgcr and Hmgcs1 lower in one astrocyte state | tables read in full |
| SREBP-2 target set in Wwox deletion | ADV-352, four mouse contrasts (animals 2 to 4 per arm) and one engineered human null (libraries 2 v 4) | set falls in all five (rank-biserial -0.47 to -0.71); no transcript sign of raised GSK-3 or Fbw7; composition bounds a share-only effect under one fifth; lineage maturity not excluded | own recompute plus blind recompute |
| Sign opposition | ADV-372, ADV-423; held `regional_alleles.tsv` (Codex-owned, read only) | Sqle up in adult P47T (three forebrain regions, 5 v 5) | one gene |
| Cerebellum hallmark | RP-036 (ADV-303, ADV-198) | cholesterol homeostasis enriched in P47T cerebellum, not forebrain; composition not rejected | held GSEA |
| Brain sterol measured | ADV-351 | none in any WWOX system | absence sentence there |

**Correction found by content (RP-036 text).** The RP-036 row relays "hypocholesterolemia in the null pup (Aqeilan 2008)". The held reading says otherwise: two secondary descriptions of the null mouse's cholesterol have opposite signs (hyper-, hypo-), the 2007 primary prints "data not shown", and the 2008 paper's serum chemistry was never opened (`fulltext_dossiers/PMID21444760.md` item 4; `CC-20261019-SCIENTIST-A-LIPID-01`). PubMed check today: an Aqeilan paper in Endocrinology (electronic 2008-10-30, print 2009 Mar; PMID 18974271, DOI 10.1210/en.2008-1087; PMC2654736) is the likely "2008 paper", but nothing in the held lines proves it is the one the secondary sources cite, so the identification is UNCONFIRMED; its abstract is about gonadal steroidogenesis and states no cholesterol datum; PMC returned no full text (2026-12-04); route stopped. **So the systemic cholesterol datum is UNRESOLVED and is not counted at tier 3.** A dated line on RP-036 is proposed (section 8).

## 2. (a) What the sterol line's reach rests on, cell by cell

Tiers: T1 RNA signature of the premise in a WWOX-deficient preparation; T2 protein of the premise; T3 metabolite or direct engagement; T4 function (the WWOX-deficient phenotype the line is about, measured); T5 rescue (the intervention in a WWOX-deficient preparation, with a readout). H held in that class; T carried from another class; N none. Classes as ADV-423: DEL, NSN, NSE, FS, SPL, MWW, MSD, OTH. All numbers are held numbers with their locator; no new reading of any paper in this section.

| Class | T1 RNA | T2 protein | T3 metabolite | T4 function | T5 rescue | What carries the ADV-423 code C |
|---|---|---|---|---|---|---|
| DEL | **H, down** (P17 mouse: cortex 4 v 3, hippocampus 2 v 3, 2 v 2, 3 v 2 animals; 15-week engineered human null 2 v 4 libraries; set -0.47 to -0.71) | N | N (systemic cholesterol datum unresolved, section 1) | phenotype H (hypomyelination by EM, neuron-targeted P17, 3 mice per genotype per field); link to sterol N | N | the only column with held evidence |
| NSN | T (from DEL; NMD predicted in 23 of the 32 held single-nucleotide stop alleles, never assayed; NSE is weaker than NSN and FS because a retained truncated product is possible) | N | N | N | N | null-likeness is a position-rule prediction |
| NSE | T (a truncated product may remain) | N | N | N | N | residual product unmeasured |
| FS | T (from DEL) | N | N | N | N | NMD status unmeasured |
| SPL | T | N | N | N | N | in-frame or null unknown |
| MWW | **H, UP** (adult P47T: set +0.40 to +0.61; Sqle +0.18 to +0.34; 5 v 5 and 4 v 3) | N | N | N | N | the held datum contradicts the premise |
| MSD | T | N | N (no sterol datum for any SDR missense) | N | N | premise carried only |
| OTH | N | N | N | N | N | nothing held |

**Convention note (blind reader).** ADV-423 defines in-class evidence for DEL as none by construction (the deletion preparations carry no human allele). Both counts are given: **preparation-level HELD cells 2** (DEL T1 in the mouse nulls and the engineered human null; MWW T1 in the knock-in); **in-class HELD cells by the ADV-423 convention 1** (MWW T1 only, and it contradicts the premise). The decision does not depend on which is used.

**Count.** HELD at tier 1: 2 of 8 classes; HELD at any other tier: 0 (the DEL phenotype cell is the phenotype alone, shared with every line about hypomyelination; the line's own link is N). TRANSFERRED: 5 cells. NONE: remaining. Reach as coded in ADV-423 (A or C) is 7 because every non-OTH class is C by a named unmeasured property; it rests on one preparation class (juvenile mouse and one engineered human null) plus one opposing preparation.

**Which cells fall if the knock-in sign opposition is real.**

| Reading | MWW | MSD, NSE, SPL, OTH | NSN, FS | DEL | Reach after |
|---|---|---|---|---|---|
| **Class-real** (allele or residual protein sets the sign) | T1 flips: premise contradicted (C to X or U) | carried premise contradicted by the only residual-protein datum (C to U) | stay C (null-like by prediction, NMD unmeasured) | stays | **3** (DEL, NSN, FS) |
| **Age-real** (P17 juvenile against 150 to 280 days) | T1 is an adult datum, not a test of the juvenile premise: no class falls | no class falls; every T1 cell gains the condition "juvenile only" | same | same | 7, all conditional on a window that is held only at P17 |
| **Neither** (strain, laboratory, unit TPM against CPM, whole hippocampus against dissected region) | no cell falls | none | none | none | 7, with the confounds named |

The held data cannot choose among the three: allele, age, laboratory, strain, tissue handling and unit all differ at once. What the computation below adds is that the opposition is **not one gene and not a region effect**.

## 3. Computed now on held tables (replicate unit and species beside each number)

Mouse, adult P47T knock-in against wild type, bulk RNA, GSE215425 count table (37 libraries, one per animal per region; mean CPM at least 1; log2(CPM+1); effect = knock-in minus wild type), the 20 SREBP-2 target genes frozen in ADV-352, rank-biserial against all other expressed genes. Permutation = all relabelings of animals (252 for 5 v 5; 35 for 4 v 3). Output `results/set_statistics_p47t.tsv`.

| Region (WT v knock-in animals) | Genes found | Genes down | Median log2 effect | Rank-biserial, SREBP-2 targets | Relabelings with statistic at or above observed | SREBP-1 lipogenic list (10), rank-biserial |
|---|---|---|---|---|---|---|
| PFC (5 v 5) | 20 | 4 | +0.091 | **+0.450** | 62 of 252 | +0.339 |
| Parietal cortex (5 v 5) | 20 | 2 | +0.206 | **+0.568** | 46 of 252 | -0.209 |
| Hippocampus (5 v 5) | 19 | 2 | +0.102 | **+0.404** | 92 of 252 | -0.102 |
| Cerebellum (4 v 3) | 19 | 1 | +0.278 | **+0.609** | 1 of 35 (the floor) | -0.015 |

Same statistic, deletion contrasts, from ADV-352 `results/set_statistics.tsv` (not recomputed here): cortex, neuronal deletion, P17 (4 v 3 animals) -0.471; hippocampus S-deletion (2 v 3) -0.55; Nestin deletion (2 v 2) -0.71; germline null (3 v 2) -0.60; engineered human null organoid (2 v 4 libraries) -0.53.

Readings, each labelled:
- **Sign.** 4 of 4 P47T regions positive; 0 of 5 deletion contrasts positive. The regions are the same animals, not independent. In the forebrain the observed statistic is not distinguishable from relabeling (one-sided rank fractions 0.18 to 0.37); only cerebellum reaches its floor (1 of 35) and that floor is 0.029. This is a sign pattern, not an established effect.
- **Region-matched.** Hippocampus: P47T +0.40 against -0.55, -0.71, -0.60. Cortex: P47T parietal +0.57 against the deletion cortex -0.47 (the deposit says "cortex"; subregion not stated, so the match is cortex to parietal cortex with that caveat). Region does not explain the opposition.
- **Age.** NOT COMPUTABLE. GEO design text of GSE158681 (checked today): "whole hippocampi ... at P17" for all 14 samples, and the cortex deposit is P17 (ADV-351); the organoid is 15 weeks. P47T: 150 to 280 days, per-animal ages not printed. Within the deletion data the age does not vary; within P47T it is not given. **Correction to ADV-372 and ADV-423 ("age of the other contrasts not printed"):** it is printed at GEO; all four mouse deletion contrasts are P17.
- **Composition inside the knock-in** (frozen mature-oligodendrocyte marker list of ADV-303, 11 genes; per-library z scores within each region; Spearman, animals; `results/per_animal_scores_p47t.tsv`, `results/run_facts_p47t.tsv`): mean z knock-in minus wild type, sterol set / mature markers: PFC +0.48 / -1.33, parietal cortex +0.68 / -1.15, hippocampus +0.27 / -0.33, cerebellum +1.49 / +1.40. Pooled Spearman: PFC -0.10, cortex -0.67, hippocampus +0.24 (n = 10 each), cerebellum +0.96 (n = 7). **Forebrain:** the sterol set rises where mature markers fall; a share-only effect of fewer mature oligodendrocytes would predict a fall, so composition of that kind does not generate the forebrain rise (the sterol signal may be carried by other cell types; not tested). **Cerebellum:** both rise together and co-vary (0.96): composition is not excluded there (same disposition as ADV-198 and ADV-303).
- **Cross-check** of the Sqle value against the held table (`regional_alleles.tsv`): mine +0.175, +0.294, +0.236 (PFC, cortex, hippocampus); held +0.187, +0.322, +0.273. Same sign and similar size; the normalisation differs (CPM on collapsed symbols against the held pipeline; 110 duplicate-symbol rows collapsed by larger total count).

## 4. (b) The strongest rival on the same tiers, with counter-evidence for each

**Rival named before the tables: L04, AMPAR-antagonist myelination arm** (reasons in the predictions file: it takes the place under the ADV-423 tie-break; same observation and preparation, RP-054; same reach 7 and DEL coded C). Reference only, not rival: L02 gene replacement (reach 8; tier 4 and 5 held in the null mouse, one laboratory, ADV-412).

| Tier | L08 sterol add-back | L04 AMPAR myelination arm | L02 gene replacement (reference) |
|---|---|---|---|
| T1 RNA premise | H, DEL down (set -0.47 to -0.71); H, MWW up | N (the premise is a cell process, not a transcript) | H, vector expression in null mouse (one blot, 3 lanes per arm; ADV-423 card) |
| T2 protein premise | N | N (no AMPAR datum in any WWOX preparation, ADV-423 absence sentence) | H, forebrain protein above wild type at P30 in the null (Obeid 2026, one laboratory) |
| T3 metabolite or engagement | N | N (no AMPAR blocker applied to any WWOX preparation) | N for sterol; vector protein measured |
| T4 function | phenotype H in DEL-like mouse; link to sterol N | phenotype H in DEL-like mouse (EM deficit P17, 3 mice per genotype; P17 germline-null counts CC1-positive about 170 against 77, PDGFR-alpha-positive about 53 against 87, 3 mice per genotype, read from plots); link to AMPAR N | H, survival to about 300 days (one laboratory); myelin in treated animals as images only |
| T5 rescue | N | N | H (null mouse, neonatal injection) |
| Class evidence outside DEL | MWW T1 H, opposite sign | none (a pooled human proxy, thin corpus callosum: missense 5 of 11 against null 14 of 15; independent series direction only, interval -0.58 to +0.20; ADV-415, ADV-417) | none; replacement never tested on a mutant-protein background (ADV-412) |

**Counter-evidence for each (in the cited form).**
- **L08:** (i) the held opposite sign in the one missense knock-in (section 3); (ii) the transcript is not the pool: tracks it in the VWM mouse chronic contrast, not in the acute one, and sterol genes are detected in only 1.6 to 4.5 percent of oligodendrocyte-lineage nuclei (ADV-160, ADV-161); (iii) 24S-HC falls with neuron share alone (N3, carried in RP-054); (iv) lineage maturity and composition not excluded (ADV-352; cerebellum, section 3); (v) a Qki deletion paper (abstract level) reports lower cholesterol and defective myelinogenesis without blocked differentiation: sterol limits myelin assembly, not the stage the pup brief scores (ADV-352 link c2); (vi) the brain sterol itself has never been measured in a WWOX system.
- **L04:** genetic removal of AMPAR subunits from the lineage lowers differentiated-cell density about 26 percent at P14, progenitors unchanged (Kougioumtzidou 2017, PMID 28608780, body, mouse); a blocker in P8 cortical slice cultures changes neither number nor myelin protein (Hamilton 2017, PMID 27796063, body); two routes predict OPPOSITE signs of the stage ratio (ADV-383, ADV-386: direction under a blocker undecided, not neutral); the one Wwox rat hypomyelination series cannot separate pre-seizure block from seizure consequence.

**Caveats on the table (blind reader).** (i) L08's lead at tier 1 is partly structural: L04's premise is a cell process, so its T1 is N by definition; the lead says L08's premise is measurable at transcript level, which is also why its premise can be contradicted and L04's carried premise cannot yet be, in any class. (ii) Tier 4 carries a human proxy shared by both lines: thin corpus callosum in pooled null and pooled missense patients (ADV-415, ADV-417; direction only replicated, interval -0.58 to +0.20); it is a phenotype proxy of the shared hypomyelination premise and links to neither line's mechanism, so it does not break the tie. (iii) The L02 reference column and the counts quoted for L04 (170/77, 53/87) come from the ADV-423 card and the ADV-390 brief section 3, outside the blind reader's extract.

**Verdict.** L04 does not dominate L08 (L08 leads at T1; every other tier ties or is empty for both) and L08 does not dominate L04. They differ in the **kind** of counter-evidence (a held contradicting datum in a class for L08; a direction conflict from other models for L04) and in the cost of the first discriminating test (a column in an existing brief against a separate cohort and compound). The ADV-423 answer that depended on one recoding is not reversed by this table: on the same tiers the two lines are tied at the tiers that decide, and L08 has the opposing datum.

## 5. (c) Cause, compensation, consequence: the cheapest separating measurement

**Question a laboratory can answer (hypothesis level, mouse, no compound):** in litter-matched pups of the neuron-targeted line, is the brain sterol-synthesis marker (lathosterol), with total cholesterol and 24S-hydroxycholesterol, different from controls at P6 (before the earliest documented seizure, P9), at P12, and at P12 after seizure suppression, once adjusted for neuron share and oligodendrocyte-lineage density in the matched fixed region, and in which direction?

This is the existing brief's R2 in arms A1, A2, A4 (`COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md`, sha256 prefix 5ab3c4e3b7c50d6c, Section 5 table row R2; arms table Section 4). It adds no animal and no assay.

**Outcome patterns the three readings predict** (my construction; each pattern states what it favours; the brief has none):

| Reading | A1 (P6) | A2 (P12) | A4 (P12, suppressed) | Adjustment for OL-lineage density and NeuN | Pool against synthesis marker |
|---|---|---|---|---|---|
| **Cause** (a WWOX-dependent supply deficit upstream of the myelin deficit) | shifted | shifted | still shifted | survives | pool lower AND marker lower (VWM-like concordance) |
| **Consequence of seizures** | not shifted | shifted | abolished or reduced | n/a | any |
| **Consequence of composition** (fewer or less mature lineage cells) | shifted if composition shifted at P6 | shifted | still shifted | **abolished** | marker tracks lineage density across animals |
| **Compensation** (feedback or adaptation to another primary change) | any | any | any | survives | pool normal or higher while the marker is shifted, or marker UP with pool low (the knock-in direction) |

What this separates: cause from consequence (A1 and A4), and composition from both (the adjustment). What it does **not** separate: cause from compensation when pool and marker both fall; a deficit and its feedback look alike at one time point, and only an add-back arm or a time series would split them. **Stated limit: decisive for two of the three pairs.**

**Limits of the pattern table (blind reader; accepted).** (1) "A1 unshifted" is hard to show at 8 per arm (absence of a difference is not equivalence; the brief's own equivalence margin is a convention). (2) Composition is not an alternative to cause when lineage loss lies on the causal path: adjusting for lineage density can remove a real effect, so an adjusted-away shift is "composition-compatible", not "composition-caused". (3) A pool lower at P6 conflicts with slow turnover of the brain pool (ADV-160): the synthesis marker may move before the pool; the table assigns pool and marker jointly and a mismatch is itself informative. (4) The lipid aliquot (right hemisphere, with white matter) and the fixed region used for lineage density (left hemisphere) are different tissue, so the adjustment is across hemispheres. (5) Cause against compensation is not separated (stated above).

**Two defects of R2 as written (reading of the brief, no new datum):** (1) the test is one-sided in the direction "lathosterol lower", taken from the deletion sign; an UP shift (the adult knock-in sign, or feedback) is not scored as PRESENT, and the equivalence test against a symmetric margin would fail, so the cohort label for a rise is NOT SHOWN, not a named finding. (2) No outcome pattern is assigned to cause, consequence and compensation, and the Olig2 and CC1 densities that R3 measures are not used to adjust R2 (R2 is adjusted for NeuN fraction only). **Proposed amendment (not applied; the brief belongs to another assignment):** a two-sided secondary test for R2 and a pre-registered pattern table (above) with the OL-lineage-density adjustment as a second secondary; no animal added.

**Public data, computed now:** section 3 (region and composition). **Not computable now:** age (confounded with allele on held tables), pool (no sterol mass in any WWOX preparation), cell-type-resolved sterol expression (detection too low in oligodendrocyte-lineage nuclei, ADV-161; the P47T deposit is bulk).

## 6. (d) Use of an inconclusive result

An inconclusive R2 (not shown in either direction, or the positive control fails) does **not** move the line toward either "cause" or "no effect". Use: (i) the sterol line stays at its narrowed reach (3 classes, juvenile window) with the label "premise not measured in any WWOX system"; (ii) no sterol or oxysterol add-back design names an allele class (carried from RP-054, ADV-372); (iii) the computed forebrain-versus-cerebellum split (section 3) is kept as the one candidate for a **composition-aware cerebellum comparison** only if class fractions in the same animals become available (RP-036's existing reopening condition); (iv) L04's Stage 1 is not re-ranked on a sterol outcome.

## 7. Validation rule (research decisions only)

- **Decision named:** whether the sterol line (RP-054c) is kept as a seven-class reach line, narrowed to the null-like classes and the juvenile window, or parked with a reopening condition.
- **Minimum useful result:** a cell-by-cell tier table with every cell labelled H, T or N and a source per H cell; the strongest rival named before the comparison and compared on the same tiers; one named measurement with an outcome pattern for each of the three readings; one computation from held tables with its replicate unit; all four surviving a blind reader whose disagreements are recorded.
- **GO action (narrow):** ADV records the narrowing as a dated line on RP-054c ("reach 3 by held evidence: DEL, NSN, FS; adult knock-in sign UP; set-level, 4 of 4 regions; age and allele confounded") and assigns one text amendment of the pup brief (two-sided R2; outcome-pattern table; OL-lineage adjustment) to its owner. No laboratory work is implied.
- **NO-GO consequence:** the line stays at "reach 7, evidence level 1, sign opposite in one class" as in ADV-423; the proposed amendment is not applied; the rival comparison is cited as "tied on tiers".
- **Inconclusive use:** section 6.

## 8. Dated lines proposed (not applied here; ADV or the file owner lands them)

1. RP-054c (ADV decision): the narrowing in section 7.
2. RP-036: the "hypocholesterolemia in the null pup (Aqeilan 2008)" clause is unresolved (section 1); PMID 18974271 abstract has no cholesterol datum; replace by "systemic cholesterol of the null mouse: two secondary descriptions of opposite sign, primary not opened".
3. ADV-372 and ADV-423: the age of the four mouse deletion contrasts is P17 (GEO GSE158681 design text; cortex P17 per ADV-351); P47T 150 to 280 days.
4. ADV-390 brief: the amendment of section 5.

## 9. Absence sentences (negative: strings or query, corpus, date)

- A sterol, 24S-hydroxycholesterol or cholesterol add-back applied to a WWOX-deficient preparation with a readout: **not found after** "add-back" and "addback" on lines that also name Wwox or WWOX and one of "cholesterol", "24S", "sterol", "soticlestat", over the RESULT files of `brainstorm_20261116/`, `continuous_compounds/soticlestat/` and `research_portfolio.tsv`, 2026-12-04; every hit is a REGISTERED prediction or arm (the soticlestat pretest, ADV-353, ADV-354), none a result.
- A brain sterol or oxysterol mass measurement in any WWOX system: **not found** (ADV-351 absence sentence, held; not re-run beyond the above strings, 2026-12-04).
- A sterol-set statistic of the P47T count table by region, before this window: **not found after** "P47T" with "SREBP" or "rank-biserial" over the RESULT files other than this one, 2026-12-04; ADV-372 and ADV-423 carry one gene (Sqle), RP-036 carries the hallmark set (GSEA).
- A cholesterol value for the null pup in the 2008 Aqeilan paper: **not found at abstract depth** (PMID 18974271, 2026-12-04); full text not returned by PMC.
- Per-animal ages in the P47T deposit: **not found** in the series matrix (only the range 150 to 280 days), 2026-12-04.
- Pool, synthesis-rate or flux measurements in WWOX-deficient brain: **not found after** "sterol", "cholesterol", "24S", "lathosterol", "desmosterol" on lines naming Wwox or WWOX over the RESULT files of `brainstorm_20261116/` and the ADV-351 absence sentence, 2026-12-04; the sterol line's pool premise rests on an adjacent model (ADV-160).
- On the third sentence above: RP-036 holds a hallmark-set GSEA (normalised enrichment by region) on the same P47T data, which is a sterol-set statistic of another kind; the claim is only that none uses the frozen ADV-352 gene list with animal-level permutation by region.

## 10. Predictions scored (fixed before any value)

| # | Prediction | Result |
|---|---|---|
| 1 | Set positive in 3 of 3 forebrain regions (75 percent); cerebellum positive (60) | **Held**: 4 of 4 positive; forebrain not distinguishable from relabeling (rank fractions 0.18 to 0.37) |
| 2 | Region-matched comparisons both opposite (85); region refuted as explanation (85) | **Held**, cortex subregion caveat |
| 3 | Pooled Spearman with mature markers below 0.5 in each forebrain region (70) | **Held**: -0.10, -0.67, +0.24; cerebellum +0.96 (not predicted) |
| 4 | Age NOT COMPUTABLE (90) | **Held in substance; detail wrong**: the hippocampus age IS printed (P17); nothing varies within the deletion data and P47T gives no per-animal age |
| 5 | At most 2 HELD cells, 0 at T2, T4, T5; the two were DEL T1 and DEL T3 | **Partly wrong**: 2 HELD cells but they are DEL T1 and MWW T1; the T3 datum I counted is unresolved and is not held. Reach 7 to 3 under class-real, as predicted |
| 6 | L04 does not dominate (70 percent "neither dominates"); reason: L04 has one more tier (T4) | **Held, reason wrong**: tier 4 is the shared phenotype; the difference is T1 (L08 leads) and the kind of counter-evidence |
| 7 | Brief separates cause from consequence but not compensation, single direction; no pool-and-transcript pair | **Partly wrong**: the brief does carry a pool and synthesis-marker pair (cholesterol, lathosterol, 24S-HC); the real gaps are the one-sided direction and no assigned outcome pattern |
| 8 | Narrowed (60), kept (15), parked (25) | **Narrowed** (decision, section 0) |
| 9 | Reader finds at least two unsupported statements and one different code (85) | **Held**: several items NOT FOUND (all outside its extract), 4 coding differences, 2 factual corrections (year, "23 of 32"), 5 reasoning limits |

## 11. Blind reader, limits, cost

**Blind reader** (one delegate, `legend-delegate`, dispatched sonnet, effort medium; read back from its transcript: `claude-sonnet-5-5` on 3 of 3 turns, effort medium on 3 of 3, first-turn context 20,447, peak context 68,303, cache creation 59,371, cache read 77,464, output 22,130). Report unedited: `delegate_blind/OUTPUT_READER.md`; inputs as read: `delegate_blind/INPUT_RESULT_AS_READ.md` (sections 0 to 9 and Limits; predictions and their scoring withheld) and `delegate_blind/INPUT_CITED_LINES.md` (12 blocks). **Blindness was not preserved for Part 1:** the tier table was visible; the reader wrote its own codes first and compared. Disagreements, each handled: (1) DEL tier 1 held against "none by construction": both counts now given (convention note); (2) DEL tier 4 shown held but counted not held: relabelled "phenotype only, link N" (already) and counted separately; (3) NSE weaker than NSN and FS: accepted and written; (4) L04 human proxy coded N: accepted as a shared phenotype proxy (caveat ii), tie unchanged. Corrections made: year of PMID 18974271 (electronic 2008, print 2009) and identification UNCONFIRMED; "23 of 32" is of the 32 single-nucleotide stop alleles. Reasoning limits accepted: pattern table limits (five), the 7-to-3 step conditional, L08's tier-1 lead partly structural. Absence sentence 6 given its query. NOT FOUND items were outside the extract (ADV-160 and ADV-161 species, organoid age 15 weeks from ADV-351 line 41, held Sqle values from `regional_alleles.tsv`, L04 counts from the pup brief, L02 column from the ADV-423 card, ADV-383/386/N3 from RP-054): checked by me against those files, not by the reader. No numeric contradiction found by the reader. Safety scan: none found.

**Cost** (`session_model_census.py --json`, own project folder): orchestrator window 56 turns, model `claude-sonnet-5-5` on 56 of 56, effort high on 56 of 56, first-turn context 32,274, peak context 196,343, cache creation 185,635, cache read 6,714,711, output 63,692; plus the delegate above. No spend, no outside contact (PubMed abstract and one public GEO series page only).

## Limits

(1) Tier cells are readings of held notes at the depth they state; no primary paper, figure or supplement was opened in this window except the PubMed abstract and the GEO series text named above. (2) The set statistic is a transcript-level, bulk, descriptive result; its forebrain values are not distinguishable from relabeling at 5 v 5; the region sign pattern is not independent evidence across regions. (3) The frozen lists are those of ADV-352 and ADV-303; none was tuned. (4) Unit differs across the two sides (TPM in the deletion deposits, CPM here) and the normalisation of the deletion contrasts was not recomputed. (5) The outcome patterns of section 5 are my construction, not published predictions. (6) Tier T4 treats hypomyelination as shared between lines, so it cannot separate them by design. (7) The cerebellum contrast is 4 v 3 and its floor is 1 of 35.
