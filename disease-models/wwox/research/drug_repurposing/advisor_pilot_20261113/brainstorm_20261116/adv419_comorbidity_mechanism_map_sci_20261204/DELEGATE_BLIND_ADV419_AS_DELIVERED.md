# Blind check of MAP_ADV419.md against SOURCE_LINES_ADV419.md (ADV-419 delegate, as delivered)

Inputs read: only `MAP_ADV419.md` and `SOURCE_LINES_ADV419.md`. No web, no PubMed, no other file. Judgements are against the quoted source lines only. Outside knowledge is labelled.

Totals: MATCH 56, MISMATCH 0, CANNOT 17 (73 checked statements).

Scope note: the map header says "S01 to S22" but cites S23 to S26 as well (S23, S24 in section 4, S25 in section 2(a), S26 in section 2(b)). The source file has S01 to S26. Query record counts (12, 2, 8, 0, 20, 12) have no source line, so they are not rows; they are treated in (c).

## Table

| # | Map location | S | Verdict | One line |
|---|---|---|---|---|
| 1 | s0 sleep not empty: human locus + two fly datasets | S06,S07,S18-20 | MATCH | All present in the lines. |
| 2 | s0 "empty is ... any sleep measurement in a child (A3)" | S21 A3 | CANNOT | A3: "No sleep outcome row in the held cohort tables"; it says nothing on vertebrate data or on any child measurement beyond held tables (and notes polygraphy channels "unanalysed"). |
| 3 | s0 Chang 2005 in the localisation audit | S26 | MATCH | S26:237 names 15664696 (Chang lineage, 2005). |
| 4 | s0 tx007 regional file line 83 | S23 | MATCH | S23 is at line 83. |
| 5 | P1 rat and mouse retina localisation | S01 | MATCH | "retina" localisation in rat/mouse. |
| 6 | P1 Wwox-null optic nerve atrophy | S02 | MATCH | "optic nerve atrophy" in Wwox-/- mice. |
| 7 | P1 optic tract in adult mouse | S03 | MATCH | "optic tract" in adult brain, low to moderate. |
| 8 | P1 rat retinal mRNA after immune injury | S05,S13 | MATCH | Wwox among downregulated probes (S05); 0.24-fold, rat (S13). |
| 9 | P1 diabetic mouse photoreceptors | S04,S22 | MATCH | Increased in photoreceptors of mice diabetic 2 months (S04); S22 line is cut off after "WWOX is". |
| 10 | P2 two functional fly datasets | S06,S07 | MATCH | Fly sleep phenotypes in both abstracts. |
| 11 | P2 OSA list names WWOX | S08 | MATCH | "seven overlapping genes: ... WWOX". |
| 12 | P4 rat PND21 hypothalamus | S17 | MATCH | Table row "PND 21 | rat forebrain | ... hypothalamus". |
| 13 | P4 mouse fetal brainstem | S03 | MATCH | "prevalently in the brainstem" in fetuses. |
| 14 | P4 neuron-restricted restoration moves growth and glucose | S14 | MATCH | "normalises blood glucose, growth, fertility and bone". |
| 15 | P4 muscle deletion moves glucose | S15 | MATCH | Higher glucose, insulin-resistant. (Growth is not in S15; it is carried by S14.) |
| 16 | P5 "optic nerve is CNS white matter" | S02,S03 | CANNOT | S02 lists CNS hypomyelination and optic nerve atrophy separately; S03 says "optic tract". No line calls the optic nerve white matter (true anatomy, but OUTSIDE KNOWLEDGE, unverified here). |
| 17 | P5 vision shares a readout with myelin brief; growth/feeding with pup cohort (weight, glucose) | none | CANNOT | The briefs are in no source line; sharing is uncheckable. The map labels it inference/UNCONFIRMED. |
| 18 | s2(a) eye contact 13 of 13; 27 of 34 | S21 | MATCH | "100% (13)" and "27 of 34 (80%)". |
| 19 | s2(a) abnormal ERG or VEP 10 of 20 | S21 | MATCH | |
| 20 | s2(a) altered fundus 12 of 24 | S21 | MATCH | |
| 21 | s2(a) retinal anomalies 7 of 31 | S21 | MATCH | |
| 22 | s2(a) optic nerve anomalies 13 of 31 | S21 | MATCH | |
| 23 | s2(a) optic atrophy on MRI 7 of 13 | S21 | MATCH | |
| 24 | s2(a) MIG "possible retinal degeneration", prose | S21 | MATCH | |
| 25 | s2(a) instruments printed ERG, VEP, fundus; "No cortical visual impairment scale" | S21 | CANNOT | S21 does not state that no such scale exists; ARG "impaired visual attention" is also in the line. |
| 26 | s2(a) single case: optic atrophy, abnormal retinal pigmentation, reduced ERG and VEP | S25 | MATCH | Exact row. |
| 27 | s2(a) "its abstract is S12" | S12 | MATCH | Same case (R54*, girl, retinopathy); S12 does not itself list ERG/VEP. |
| 28 | s2(b) WOX1 inner retina perinatal; raised, Tyr33-p in RGC in adults; raised in degenerating outer retina and rd mice with age | S01 | MATCH | Note S01 says overexpression in "damaged inner and outer nuclear layers"; map names only outer. |
| 29 | s2(b) hypomyelination, optic nerve atrophy, motor and seizure phenotypes | S02 | MATCH | |
| 30 | s2(b) optic tract low to moderate; fetal brainstem | S03 | MATCH | |
| 31 | s2(b) rat male Lewis, day 28, 0.24-fold, n = 3-4, whole retina, no cell type, speculation | S13 | MATCH | Lines 13, 18, 19, 26. |
| 32 | s2(b) diabetic mouse proteomics, siRNA in vitro, 2-month | S04,S22 | MATCH | "opposite to loss" is interpretation; S22 "counter-directionally" supports; S22 line truncated. |
| 33 | s2(b) Chang 2005 is a stress-state change, not loss of function | S01 | MATCH | Abstract frames activation after light/inherited injury. |
| 34 | s2(b) retina vs testis comparison, two confounds tissue and state | S26 | MATCH | |
| 35 | s3(b) two intronic variants, p = 1.11e-7, 2.05e-7 | S06,S19 | MATCH | |
| 36 | s3(b) gene did not reach conventional genome-wide significance | S19 | MATCH | |
| 37 | s3(b) effect moves with time in bed, not habitual efficiency | S19 | MATCH | |
| 38 | s3(b) no human WWOX expression measured | S19 | MATCH | |
| 39 | s3(b) Korean cohorts n = 4,635 and 4,205 | S06,S18 | MATCH | "adults" is not in any line (see (a)). |
| 40 | s3(b) hypomorph mRNA ~0.08; day ~500 to ~300; night ~560 to ~650; daytime bout shorter; free-running period unchanged; males 2-5 d | S18 | MATCH | |
| 41 | s3(b) n = 32 per genotype; beam-break monitoring; 12:12 light-dark | S18 | CANNOT | None of the three is in the S18 lines. |
| 42 | s3(b) neuronal and glial knockdown: increased sleep pressure; reduced lifespan | S07,S20 | MATCH | S07: "reduced lifespan and increased sleep drive". |
| 43 | s3(b) knockdown increases "mean sleep episode duration" | S07,S20 | CANNOT | Neither S07 nor S20 states episode duration; S20: lowers activity per time awake, raises sleep pressure. |
| 44 | s3(b) males 0-6 days, N 31-80 (neuronal) | S20 | MATCH | |
| 45 | s3(b) fly readout "beam-break monitoring" | S20 | CANNOT | S20 says "DAM"; beam-break is OUTSIDE KNOWLEDGE, unverified. |
| 46 | s3(b) OSA: "no WWOX-specific result"; "human GWAS summary data" | S08 | CANNOT | S08 is a partial abstract (begins at "Steiger tests"); absence of a WWOX result cannot be shown from it. |
| 47 | s3 "held integration note already says 'partly different'" | none | CANNOT | No such line in S01-S26. |
| 48 | s3(a) "No child cohort reports sleep" | S21 A3 | CANNOT | A3 is about held cohort tables and abstracts only; wording reaches all child cohorts. |
| 49 | s3(c) E4 "the two children with dysphagia and hypertonia (S10) are the only clinical co-occurrence" | S10 | CANNOT | S10 matches the two children, but "only" is contradicted in scale by S21 (feeding problems 85%, tube 11 of 13). |
| 50 | s3(c) E3 fetal brainstem expression as only pointer | S03 | MATCH | |
| 51 | s4(a) feeding problems 85% and 85% | S21 | MATCH | "literature" label for 62 is on line 62, not line 61. |
| 52 | s4(a) feeding tube 11 of 13; 13 of 19 | S21 | MATCH | |
| 53 | s4(a) acquired microcephaly 10 of 13 vs 11 of 36 | S21 | MATCH | |
| 54 | s4(a) growth retardation 8 of 31 | S21 | MATCH | |
| 55 | s4(a) feeding tube per class M 2/2, N 6/7, X 3/4 | S21 | MATCH | |
| 56 | s4(a) two children dysphagia, hypertonia | S10 | MATCH | |
| 57 | s4(b) reduced size, die 2-3 weeks, hypoglycaemia, low calcium, osteoblast delay cell-autonomous ex vivo | S09 | MATCH | |
| 58 | s4(b) restoration 50 to 70% of neurons normalises glucose, growth, fertility, bone; P0 | S14 | MATCH | |
| 59 | s4(b) seizures, feeding, growth as intermediaries not tested | S14 | MATCH | |
| 60 | s4(b) glucose on one appendix panel, n = 5 per group, single tail-prick; glucometer | S14 | CANNOT | S14 lines cite "Appendix S2" only for immunostaining; panel, n = 5, tail-prick, glucometer absent. |
| 61 | s4(b) muscle deletion opposite glucose; hepatocyte and adipocyte no fasting change | S15 | MATCH | |
| 62 | s4(b) small gonads, undetectable testosterone, reduced pituitary Fsh and Lh | S16 | MATCH | |
| 63 | s4(b) species "mouse"; "no growth hormone or IGF1 measurement found" | S16 | CANNOT | S16 names no species and says nothing on GH or IGF1; a verdict line does not list every measured hormone. |
| 64 | s4(b) Wwox in hypothalamus and thalamus, rat, PND21 | S17 | MATCH | |
| 65 | s4(b) "in hypothalamus and thalamus, in neurons, astrocytes and oligodendrocytes, not microglia" | S17 | CANNOT | Cell types are given for the pooled PND21 forebrain row, not by region; the map ties them to hypothalamus and thalamus. |
| 66 | s4(b) "+/+ and +/lde" | S17 | CANNOT | No genotype in the S17 lines. |
| 67 | s4(b) WOX1 prevalent fetal brainstem, decreasing after birth | S03 | MATCH | |
| 68 | s4(b) hypothalamus "NOT ASSAYED at all" in AAV paper | S23 | MATCH | |
| 69 | s4(b) hypothalamus, brainstem, thalamus, striatum "NEVER assayed" | S24 | MATCH | |
| 70 | s4(b) S24 statement "scoped to that one paper" | S24 | CANNOT | The S24 line names no paper (the S24 header gives a scope the line itself does not show). |
| 71 | s4(c) E2 revival trigger "already written in S14" | S14 | MATCH | Fed and fasted glucose, insulin, ketones, treated vs null, matched seizure state. |
| 72 | s4(c) E4 osteoblast and muscle roles | S09,S15 | MATCH | Roles exist; S15 also says muscle loss reproduces neither null glucose sign nor lethality (see (b)). |
| 73 | s4(d) replacement brief reads growth, glucose, bone downstream in neuron-restricted arm | S14 | CANNOT | S14 supports the rescue endpoints; the brief is in no source line. |

## (a) Numbers, species, ages, units not in the cited line

- Row 41: n = 32 per genotype, beam-break, 12:12 (S18).
- Row 43: "mean sleep episode duration" (S07, S20). It also feeds the "direction differs" paragraph in section 3, which therefore rests on an unsourced claim.
- Row 45: beam-break (S20 says DAM).
- Row 39: "adults" for the Korean cohorts.
- Row 60: appendix panel, n = 5 per group, tail-prick, glucometer (S14).
- Row 63: "mouse" and "juvenile" species/readouts for S16; the line names neither species nor histology readout.
- Row 66: "+/+ and +/lde" (S17).
- Row 28/S01: species for the perinatal and ganglion-cell findings is not given in the abstract (only the 1-2 month light exposure is "rats"; rd is "mice"). The map's "rat and mouse, perinatal to adult" is a pool.
- Header: "S01 to S22" vs locators up to S26.

## (b) Mechanism stated as established where the source associates or speculates

No place states a mechanism as established; E1 to E4 are labelled competing and speculative. Cautions:
- Row 72, E4: the map lists muscle (S15) among "peripheral tissue failure" roles supporting a secondary-to-systemic route. S15 says muscle loss gives the opposite glucose sign and does not reproduce null lethality; it supports a muscle role, not a systemic-failure cause of null growth.
- Section 3 title row: the human variant "associated with sleep duration" is framed correctly; S06 abstract's "WWOX expression is associated with sleep duration" is an overstatement the map avoids (S19(b)).
- Row 65: tying cell types to hypothalamus and thalamus makes the expression datum look region-and-cell specific; the source is pooled forebrain and the S17 quote about all neural stem-cell lineages is "suggest ... may be".
- S16 itself warns that "Wwox is essential for steroidogenesis" is less specific than the observation; the map reports observations only. Good.

## (c) Absence sentences whose query would not justify the wording

- Vision, section 2 after-table: "No Wwox conditional or cell-type-specific knockout in retina, optic nerve or oligodendrocyte lineage was found". Neither stated query contains an oligodendrocyte, myelin or glia term, so the oligodendrocyte-lineage clause is not covered.
- Section 2(e): "no pattern ERG and no VEP in any Wwox animal" is based on a 2-record query; S13 shows an ERG was run in rats in the immune-glaucoma study, so "ERG" papers exist in the corpus; the sentence is acceptable only because those are not Wwox manipulations, which the sentence does not say.
- Section 2(e): "no human WWOX retinal tissue datum" from a retina/optic query: acceptable but cannot cover the lde/lde rat retinopathy reference in S12 ("phenotype highly similar to ... lde/lde rats"); the map's model-system table has no lde-rat retina row and does not say it searched for one.
- Section 4(e): "no brainstem swallowing-circuit datum" - the query contains `dysphagia` and `brainstem` but none of swallow, deglutition, bulbar, nucleus tractus; wording is stronger than the query.
- Section 4(e): "no food-intake study of a Wwox mutant" and "no hypothalamic cell-type-specific Wwox study" - the second query was read at titles only (12 records, "mostly GWAS and oncology"); a title read cannot exclude a feeding measurement inside a mouse paper. Also the map's own row for S17 reports hypothalamic cell types, so "no hypothalamic cell-type-specific Wwox study" needs the qualifier "knockout" or "manipulation".
- Section 4(e) and row 63: "no GH or IGF1 study" and "no GH/IGF1 measurement found" in S16: 16 of 20 records read at title level only.
- Section 3(e): "no vertebrate Wwox sleep study" rests on the 8-record query read at abstract level: adequate for the stated terms.
- Section 3(a) / row 48 and section 0 / row 2: wording ("no child cohort reports sleep"; "any sleep measurement in a child") exceeds A3, which concerns held cohort tables and abstracts.
- Record counts (12, 2, 8, 0, 20, 12) are not verifiable from the source lines.

## (d) Competing explanations where the stated separation would not work

- Vision E1 vs E3: reduced pattern ERG or VEP amplitude (E1) also follows axon loss secondary to hypomyelination (E3), and S02 shows severe hypomyelination and optic nerve atrophy together in the null. The pattern ERG test does not isolate a direct RGC role in the null; only the RGC-restricted deletion question can, and that needs a non-seizure mouse.
- Vision E3 "myelin thickness reduced before axon count falls": the null dies at 2-3 weeks (S09), so the timeline resolution is very short; order of events may not be measurable.
- Vision E3 vs E2: normal ERG with abnormal VEP is predicted by both E2 (cortical) and E3 (conduction); the E3 counterexample ("ERG-normal VEP-latency pattern") does not exclude E2 in a seizing null. Latency vs amplitude may separate them, but the map does not say so for E2.
- Vision E2 question: "do ERG and VEP findings precede drug exposure" tests drug timing, but the observable also mentions seizure onset, and seizure onset is early and confounded with disease onset (S10: early infantile onset).
- Sleep E1 vs E2: the question needs a mouse "in the absence of seizures"; a neuron-restricted or heterozygous mouse may seize or not seize, so separation depends on a phenotype not yet known. The child arm (E2 question) uses seizure-free nights in drug-resistant epilepsy (S10) where such nights may be rare and medication stays constant, so it does not separate seizure from medication class.
- Sleep E3 and E4: no separating question is stated; none claimed.
- Feeding E1: the question asks whether WWOX protein is present in appetite hypothalamic or swallowing brainstem nuclei; presence does not separate E1 from E2 to E4. The restricted-deletion arm only works if seizures are controlled, which the observable ("matched seizure state") assumes.
- Feeding E2 "treated-null vs null at matched seizure state": S14 says treated mice "stop seizing, feed and grow normally", so seizure state cannot be matched across those arms.
- Feeding E3 "swallowing correlates with MRI myelination score in the same child": a correlation across children can come from global severity; it does not separate E3 from E1, E2 or E4.
- Feeding E4: peripheral-only restoration normalising growth would separate E4 from E1 and E2 if it works; fine as worded.
- Section 4 counterexample ("neuron-only growth normalises despite persistent hypoglycaemia favours a non-glucose route"): this would not separate E1 from E2, and S14 reports glucose normalised in the neuron-restricted arm, so the premise is counterfactual.

## (e) Section "1. Predictions against outcomes": verdicts vs table

- P1: holds, more (5 vs at least 2): follows.
- P2: refuted (8 records vs at most 3; two functional fly datasets): follows. The statement "counterexample sought and found" is process, not in the table.
- P3: holds (0 vs 0 or 1): follows. The second query's "2 records, both already counted" has no further evidence.
- P4: "partly refuted" is fair, but the outcome cell introduces "never assayed held only for the AAV paper", which is not in the prediction cell; the prediction text has no "never assayed" clause. The S24 scope claim is also not shown by its line (row 70).
- P5: "holds, with sleep qualified": the prediction says "sleep none", while the outcome cell says sleep may share EEG (UNCONFIRMED). The verdict should read "partly holds"; "holds" overstates. Both domain claims also depend on briefs that are outside the sources (row 17).
- P6: "holds" follows from "none found", though section 5 sets a goal of one measurement per domain that separates E1 from E3 or E4, which is not a contradiction but is not tested here.
- The header "file frozen before the PubMed queries" cannot be verified from either file.
