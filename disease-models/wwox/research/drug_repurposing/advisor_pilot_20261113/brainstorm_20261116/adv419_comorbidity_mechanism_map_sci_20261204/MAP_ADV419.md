# ADV-419 map: comorbidity mechanisms (vision, sleep, feeding and growth) in WWOX-related disease (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class and published aggregates only; no individual record; no dose, regimen or exposure of any drug. Depth labels: ABSTRACT (PubMed text, 2026-12-04), DOSSIER (held dossier, read earlier by another act), PANEL (a number read from a figure panel by the dossier author). Every locator is a block of `SOURCE_LINES_ADV419.md` (S01 to S28). That file was extended after the blind reader had read it (lines the map used but the first version lacked, reader's CANNOT items 2 to 6); the version the reader saw and the map he saw are kept as `*_AS_GIVEN_TO_READER.md`. Clinical counts are carried from the ADV-413 map (S21) and not recounted; cohorts overlap and are never summed.

## 0. Duplicate check by content (2026-12-04)

Searched: `analysis/`, `research/fulltext_dossiers/`, `research/discovery_ledger_current.md`, `research/dismissal_ledger_current.md`, `biomarker_endpoint/` and `disease_model.md` for retina, optic, hypothalamus, hypoglycaemia, growth, circadian, sleep, dysphagia (grep by words, registries not loaded). Result: no file consolidates the three domains as a map (the file search is by words in the folders named; it does not cover files whose wording differs). Pieces exist and are scattered: the retina and optic dossiers (Reinehr 2022, Chang 2005 in the localisation audit), the hypothalamus and brainstem gaps (`discovery_survival_expression_mismatch_20260922.md`, `tx007_purkinje_frontier_20260922.md`, `tx007_regional_wwox_forebrain_cerebellum_20260922.md` line 83), the metabolic and growth dossiers (Aqeilan 2008 by citation, Repudi 2021, the 2019 muscle deletion), and a sleep lead (DL-MECH-013, two dossiers). **Correction of the assignment's premise: sleep is not empty in the held material.** It has a suggestive human locus and two fly datasets (S06, S07, S18 to S20); what is empty is any vertebrate sleep datum and any sleep outcome in the held cohort tables and abstracts (ADV-413 absence A3, S21; clinical sleep was not searched beyond them). Not searched: the two large registries (read only by their tools), SCI_CODEX dossiers (read-only perimeter, none opened).

## 1. Predictions against outcomes (file frozen before the PubMed queries)

| # | Prediction | Outcome | Verdict |
|---|---|---|---|
| P1 | vision: at least 2 model-system tissue data points | 5 found: rat and mouse retina localisation (S01), Wwox-null optic nerve atrophy (S02), optic tract in adult mouse (S03), rat retinal mRNA after immune injury (S05, S13), diabetic mouse photoreceptors (S04, S22) | holds, more |
| P2 | at most 3 sleep or circadian records, none a functional sleep phenotype | 8 records for `WWOX AND (sleep OR circadian OR insomnia OR chronotype OR "sleep duration")`; 2 functional fly datasets (S06, S07) and one OSA genetics list that names WWOX without a WWOX analysis (S08); 0 records for the clock-gene query | **refuted**: counterexample sought and found |
| P3 | 0 or 1 conditional or cell-type-specific Wwox knockout phenotype in retina or optic nerve | 0 in the retina query (12 records) and the electroretinogram and visual query (2 records, the same two already listed); record counts are as returned by the search tool and are not in the source lines | holds |
| P4 | feeding has no direct circuit datum (hypothalamus and brainstem WWOX were "never assayed" in the held audits); growth data are systemic and cannot separate direct from secondary | no feeding or brainstem function datum. Expression exists (rat PND21 hypothalamus S17, S27; mouse fetal brainstem S03), so "never assayed" is true of the gene-therapy paper only (S23, S24; scope from the audit files' subject, not shown in the cited lines). Two tissue-restricted manipulations exist (neuron-restricted restoration S14; muscle deletion S15) | **partly refuted**: the falsifier (a tissue-restricted deletion) is met by the muscle deletion and, as restoration, by S14; they move growth and glucose but do not separate a direct role from seizure or feeding as intermediaries (S14) |
| P5 | at least one domain shares a readout with the briefs; sleep none | vision with the myelin brief (optic nerve is CNS white matter, S02, S03); growth and feeding with the pup cohort (weight, glucose). Sleep: shares EEG only if an EMG or video channel exists, UNCONFIRMED | **partly holds**: vision with myelin and growth with the pup cohort rest on assumptions about the briefs (not in the sources, UNCONFIRMED); sleep shares nothing certain |
| P6 | no domain is separated by one measurement | none found | holds |

## 2. Vision

(a) Clinical (human, patients, ADV-413 locators in S21): poor or absent eye contact 13 of 13 (OLI cohort Table 3) and 27 of 34 (PIA S4); abnormal ERG or VEP 10 of 20; altered fundus 12 of 24; retinal anomalies 7 of 31; optic nerve anomalies 13 of 31 (PIA S4); optic atrophy on MRI 7 of 13 (counted from OLI Table 2); "possible retinal degeneration" in the null/null patients is prose (MIG, abstract level). Instruments printed: ERG, VEP, fundus. No cortical visual impairment scale. Single-case clinical statement of optic atrophy, abnormal retinal pigmentation and reduced ERG and VEP: S25 (dossier, one genotyped child); its abstract is S12.

(b) Model systems:

| Datum | Species, age | Readout | Depth | Locator |
|---|---|---|---|---|
| WOX1 mainly in inner retina perinatally; raised and Tyr33-phosphorylated in retinal ganglion cells in adults; raised in degenerating outer retina after prolonged light exposure and in rd mice with age | rat (light exposure 1 to 2 months) and mouse (rd); perinatal and adult findings are not assigned to a species in the abstract | immunohistology and immuno-EM | ABSTRACT | S01 |
| Wwox^-/- mice: severe CNS hypomyelination and optic nerve atrophy, with motor and seizure phenotypes | mouse, systemic knockout; age not stated in the abstract | histology (per abstract) | ABSTRACT | S02 |
| WOX1 low to moderate in the optic tract (white matter), prevalent in fetal brainstem | mouse, fetal to adult | immunohistology, Western blot | ABSTRACT | S03 |
| Retinal Wwox mRNA 0.24-fold after immune-mediated glaucoma model; no cell type; mechanism is the authors' speculation | rat (male Lewis), day 28 after immunisation, qPCR n = 3 to 4 per group | RT-qPCR, whole retina | DOSSIER | S13 |
| WWOX raised in photoreceptors of diabetic mice by proteomics; siRNA reduces high-glucose superoxide in vitro; the direction is opposite to loss | mouse, 2-month diabetes | proteomics, siRNA | ABSTRACT, held line | S04, S22 |

No Wwox conditional or cell-type-specific knockout in retina or optic nerve was found (P3); an oligodendrocyte-lineage deletion was not queried. The single-case paper S12 calls its phenotype "highly similar" to the lde/lde rat; a retina search of the lde rat was not made. No human retinal or optic nerve tissue or cell datum was found. Chang 2005 (S01) describes a stress-state protein change, not a loss of function; the held localisation audit warns that its retina versus testis comparison carries two confounds, tissue and state (S26).

(c) Competing mechanisms and the question that would separate them:
- E1 direct role in retinal ganglion cells or optic nerve axons. In the systemic null, hypomyelination and optic nerve atrophy occur together (S02) and a reduced ganglion-cell response would follow either, so a pattern ERG cannot separate E1 from E3 there. Only a manipulation can: does a Wwox deletion restricted to retinal ganglion cells (and, in a second line, one restricted to oligodendrocytes) reproduce optic nerve atrophy in a mouse that is otherwise seizure-free?
- E3 myelin or white matter. Predicted observable: prolonged VEP latency with preserved ERG amplitude. Question: in a child, is VEP latency prolonged with a normal ERG? (a prolonged-latency, normal-ERG pattern is also compatible with E2 at the cortex, so the latency pattern narrows but does not close it). In the null mouse the order of myelin thinning and axon loss may not be resolvable, because the animal dies at 2 to 3 weeks (S09); a hypomorph or a conditional line would be needed.
- E2 consequence of the seizure disorder or of a medication class (cortical visual impairment; a class-level drug effect on the visual field is general pharmacology, a PREMISE not read in this act and not a held WWOX datum). Predicted observable: abnormal VEP with normal ERG and optic disc, and findings that appear only after treatment start. Question: in a registry of a clinical partner, are there children whose first VEP and ERG predate any drug exposure? (seizure onset is early in most children, S10, so timing against seizure onset alone does not separate E2 from the disease itself).
- E4 nutrition or growth: not supported by any held datum.
Counterexample: optic nerve atrophy in a retinal-ganglion-cell-restricted deletion that spares oligodendrocytes would favour E1 over E3; its absence there, with atrophy in an oligodendrocyte-restricted deletion, would favour E3.

(d) Shared with the briefs (inference, feasibility UNCONFIRMED; assumption: the animals of the myelin and pup briefs are processed to tissue): myelin brief, optic nerve as a second white-matter site (EM, myelin stain) at no new animals; VEP in pups needs ages after eye opening. No shared readout with RNA, slice or replacement.

(e) Absence sentences (not found after): a Wwox cell-type-specific retinal knockout phenotype, a pattern ERG or VEP in a Wwox animal, a human WWOX retinal tissue datum, after `WWOX AND (retina OR retinal OR "optic nerve" OR photoreceptor OR "optic atrophy")` (12 records) and `WWOX AND (electroretinogram OR "visual evoked" OR "retinal ganglion" OR "cortical visual impairment" OR "visual cortex")` (2 records), PubMed, 2026-12-04, titles and abstracts of all records read for the first query, titles only for second duplicates.

## 3. Sleep

(a) Clinical: none in the held cohort tables and abstracts (S21, A3). ADV-413 stands within that scope.

(b) Model and human genetic data:

| Datum | Species, age, unit | Readout | Depth | Locator |
|---|---|---|---|---|
| Two intronic WWOX variants associated with self-reported sleep duration, p = 1.11e-7 and 2.05e-7; the authors state the gene did not reach conventional genome-wide significance; effect moves with time in bed, not with habitual sleep efficiency; no human WWOX expression measured | human, Korean community-based cohorts, ages not given in the cited lines, n = 4,635 (discovery) and 4,205 (replication) | questionnaire | ABSTRACT and DOSSIER | S06, S18, S19 |
| Wwox hypomorph (mRNA about 0.08 of control): daytime sleep about 500 to about 300 min; night about 560 to about 650 min; daytime bout length shorter; free-running period unchanged | Drosophila, males 2 to 5 days, n = 32 per genotype | Trikinetics activity monitor, 12:12 light-dark, bout defined as at least 5 min of inactivity | PANEL | S18 |
| Neuronal and glial Wwox knockdown increases sleep pressure and mean sleep episode duration; reduced lifespan | Drosophila, males 0 to 6 days, N 31 to 80 (neuronal) | activity monitor; with a clock-neuron driver the free-running period lengthened from about 25.2 to 26.4 h (Supp Fig 2T per the dossier), with rhythmicity and period unchanged for the neuronal and glial drivers | ABSTRACT and DOSSIER | S07, S20 |
| WWOX named among seven overlapping genes in a Mendelian-randomisation obstructive sleep apnoea analysis; no WWOX-specific result | human GWAS summary data | mapping tool | ABSTRACT | S08 |

The two fly datasets differ in direction of the sleep episode length (shorter daytime bouts in the hypomorph, longer mean episodes with knockdown): different manipulation, sex and age subset, and readout set; not reconciled here (the held integration note already says "partly different"). No rodent or other vertebrate sleep datum and no WWOX-DEE sleep datum was found. Clock-gene, melatonin and suprachiasmatic query: 0 records; yet a clock-driver knockdown lengthens the fly period in one dossier (S20), so the circadian arm is not empty, only unindexed by that query.

(c) Competing mechanisms:
- E1 direct circuit role (the fly data suggest a neuronal effect). Observable: sleep change from a neuron-restricted knockdown. Question: does a sleep phenotype appear in a conditional or heterozygous mouse with EEG and EMG, and does that mouse seize? (the separation holds only if it does not; whether it does is not known from the held data).
- E2 epileptic discharges, seizures or medication class change sleep. Observable: sleep metrics vary with night-to-night seizure burden within a child. Question: does the same child's sleep metric track seizure burden across nights? (seizure-free nights may be few in drug-resistant epilepsy and medication stays constant, so this separates seizure burden, not medication class).
- E3 brainstem or white-matter change: no held datum; the fetal brainstem expression (S03) is the only pointer.
- E4 discomfort from feeding, reflux or hypertonia disturbing sleep: no held datum; the two children with dysphagia and hypertonia (S10) are the only clinical co-occurrence, not sleep.
Counterexample: a reduced-sleep phenotype in a Wwox mouse with normal EEG would favour E1.

(d) Shared with the briefs: pup and slice briefs share EEG only if a continuous recording with an EMG or video channel exists (UNCONFIRMED); RNA, myelin and replacement share nothing for sleep.

(e) Absence sentences (not found after): a sleep outcome in the held clinical cohort tables and abstracts (S21); a vertebrate Wwox sleep study; a clock-gene study other than the fly paper above, after `WWOX AND ("circadian clock" OR PER2 OR melatonin OR suprachiasmatic OR "sleep-wake" OR "sleep architecture" OR actigraphy)` (0 records) and the broader query (8 records, all read at abstract level), PubMed, 2026-12-04.

## 4. Feeding and growth

(a) Clinical (S21; definitions differ, do not compare across papers): feeding problems 85% (OLI cohort 13) and 85% (literature 62); feeding tube 11 of 13 (counted, OLI Table 1) and 13 of 19 (PIA S4); acquired microcephaly 10 of 13 (counted) against 11 of 36 at or below minus 3 SD (PIA S4); growth retardation 8 of 31 (PIA S4). Per class: feeding tube M 2 of 2, N 6 of 7, X 3 of 4 patients (counted from OLI Table 1, S21). Two children with dysphagia and hypertonia: S10.

(b) Model systems:

| Datum | Species, age | Readout | Depth | Locator |
|---|---|---|---|---|
| Wwox^-/- mice reduced in size, die at 2 to 3 weeks, hypoglycaemia, reduced serum calcium, delayed osteoblast mineralisation (cell-autonomous in ex vivo calvarial osteoblasts) | mouse, systemic, 2 to 3 weeks | size, serum chemistry, micro-CT | ABSTRACT | S09 |
| Neuron-restricted restoration (50 to 70% of neurons) normalises glucose, growth, fertility and bone; seizures, feeding and growth as intermediaries were not tested; glucose rests on one appendix panel (n = 5 per group, single tail-prick reading) | mouse, P0 dosing | glucometer, body size, bone | DOSSIER | S14 |
| Muscle-specific deletion: glucose higher and insulin-resistant, opposite to the systemic null; hepatocyte and adipocyte deletions no fasting glucose change | mouse | glucose | DOSSIER | S15 |
| Juvenile systemic null: small gonads, undetectable testosterone, reduced pituitary Fsh and Lh; a growth hormone or IGF1 measurement was not found in the records read (see (e)) | mouse (dossier header, S16), juvenile | histology, hormones (per the verdict line) | DOSSIER | S16 |
| Wwox protein reported widely in forebrain regions including hypothalamus and thalamus; the authors suggest expression in all neural stem-cell lineages; the held audit's table lists neurons, astrocytes, oligodendrocytes and not microglia (that table line is S17:372) | rat, PND21, +/+ and +/lde (S27) | immunohistology | quoted in held audits | S17, S27 |
| WOX1 prevalent in fetal brainstem, decreasing after birth | mouse, fetal to adult | immunohistology, Western blot | ABSTRACT | S03 |

No metabolic measurement was made in that rat paper (S28). The held regional audit records the hypothalamus as "NOT ASSAYED at all" in the AAV gene-therapy paper (S23), and a second held audit states hypothalamus, brainstem, thalamus and striatum "were NEVER assayed for WWOX" (S24); the audit files are about the gene-therapy paper (their subject, not shown in the cited lines) and are not a statement about the rat or mouse expression papers above.

(c) Competing mechanisms:
- E1 direct WWOX role in hypothalamic or brainstem circuits (feeding drive, swallow coordination, endocrine axis). Presence of WWOX in those nuclei is necessary, not sufficient. Question: does a deletion restricted to hypothalamic or brainstem neurons change intake, weight or swallowing in an animal that is not seizing and not hypoglycaemic?
- E2 seizure burden or medication class lowers intake or alters growth. Observable: weight and glucose track seizure burden within an animal. Question: in null pups, do fed and fasted glucose, insulin and ketones vary with the animal's own seizure frequency over days? (S14 names a treated-versus-null comparison "at matched seizure state" as its revival trigger, but its own treated mice stop seizing, so that design cannot be matched by treatment alone; this is an unsolved design problem here).
- E3 bulbar white-matter or myelin delay causes dysphagia. Observable: brainstem myelin and swallowing abnormality co-vary. A correlation across children can reflect global severity, so it narrows but does not separate E3 from E1, E2 or E4; within-severity comparison or a brainstem-restricted myelin manipulation would be needed.
- E4 secondary to systemic metabolic or peripheral tissue failure (a cell-autonomous osteoblast defect, S09; muscle deletion moves glucose in the opposite direction to the null, S15, so muscle supports a tissue role rather than a cause of null growth failure). Observable: peripheral-only restoration normalises growth. Question: does a peripheral-only restoration normalise bone and growth without seizure control?
Counterexample: neuron-only restoration normalising growth is already reported with glucose also normalised (S14); persistence of hypoglycaemia in that arm would have been the discriminating observation, and it is not reported.

(d) Shared with the briefs (inference, UNCONFIRMED): pup cohort already involves weighing and, if sampled, a glucose drop; adding hypothalamus and brainstem sections to the existing tissue; replacement brief reads growth, glucose, bone as downstream endpoints in the neuron-restricted arm (S14), so one added measurement (feeding assessment or insulin and ketones) inherits a validated rescue; myelin brief: brainstem myelin for E3.

(e) Absence sentences (not found after): a WWOX growth hormone or IGF1 study, a hypothalamic Wwox knockout or manipulation, a food-intake measurement in a Wwox mutant, a brainstem swallowing-circuit datum (the queries contain brainstem and dysphagia but not swallow, bulbar or nucleus tractus; a title read cannot exclude a feeding measurement inside a mouse paper), after `WWOX AND (hypothalamus OR hypothalamic OR feeding OR dysphagia OR "body weight" OR "growth retardation" OR "growth hormone" OR brainstem)` (20 records) and `WWOX AND (arcuate OR POMC OR AgRP OR leptin OR appetite OR "food intake" OR obesity OR "growth hormone" OR IGF1 OR "IGF-1")` (12 records, mostly genome-wide association and oncology titles; titles read), PubMed, 2026-12-04. The first query's 20 records were read at title level for 16 and by held dossier or abstract for the rest.

## 5. Validation rule (research decisions only)

- Decision informed: whether a comorbidity measurement is added to an existing brief's protocol, or a new portfolio row is opened for one domain.
- Minimum useful result: one measurement per domain, on tissue or animals a brief already collects, that separates E1 from at least E3 or E4. Candidates at the lowest added cost: optic nerve EM and VEP latency with the myelin brief (vision); hypothalamus and brainstem WWOX immunostaining with the pup cohort's sections, plus weight and glucose at matched seizure state (growth and feeding). Sleep has no such candidate.
- GO action: add the named measurement as a labelled extra endpoint (investigated only, no predicted outcome unless it discriminates, per Standing method (5)), feasibility UNCONFIRMED with assumptions stated.
- NO-GO consequence: if no brief collects the tissue, no row is opened; the map stays a held lead and sleep stays DL-MECH-013.
- Inconclusive result: recorded as "investigated only", not read as support for any of E1 to E4; a negative on tissue expression leaves E2 to E4 open.

## Limits

PubMed record counts and the date of the queries are as returned by the search tool and cannot be checked from the source lines; the claim that the predictions were fixed before the queries rests on the file's own header and the order of events in this session. Abstract-level for most model-system rows; the retina and optic nerve rows have no held full text in this act; the Korean cohort and the fly datasets are not WWOX-DEE; the fly sleep datasets differ in direction; the clinical counts overlap across cohorts and are carried, not recounted; the search is one day's PubMed and held-file grep, not a systematic review; "not found" sentences carry query, corpus and date above, and none is written as "never".
