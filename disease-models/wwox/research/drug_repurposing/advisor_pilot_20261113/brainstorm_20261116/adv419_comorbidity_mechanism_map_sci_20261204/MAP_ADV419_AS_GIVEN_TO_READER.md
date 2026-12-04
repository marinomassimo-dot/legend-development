# ADV-419 map: comorbidity mechanisms (vision, sleep, feeding and growth) in WWOX-related disease (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class and published aggregates only; no individual record; no dose, regimen or exposure of any drug. Depth labels: ABSTRACT (PubMed text, 2026-12-04), DOSSIER (held dossier, read earlier by another act), PANEL (a number read from a figure panel by the dossier author). Every locator is a line of `SOURCE_LINES_ADV419.md` (S01 to S22). Clinical counts are carried from the ADV-413 map (S21) and not recounted; cohorts overlap and are never summed.

## 0. Duplicate check by content (2026-12-04)

Searched: `analysis/`, `research/fulltext_dossiers/`, `research/discovery_ledger_current.md`, `research/dismissal_ledger_current.md`, `biomarker_endpoint/` and `disease_model.md` for retina, optic, hypothalamus, hypoglycaemia, growth, circadian, sleep, dysphagia (grep by words, registries not loaded). Result: no file consolidates the three domains as a map. Pieces exist and are scattered: the retina and optic dossiers (Reinehr 2022, Chang 2005 in the localisation audit), the hypothalamus and brainstem gaps (`discovery_survival_expression_mismatch_20260922.md`, `tx007_purkinje_frontier_20260922.md`, `tx007_regional_wwox_forebrain_cerebellum_20260922.md` line 83), the metabolic and growth dossiers (Aqeilan 2008 by citation, Repudi 2021, the 2019 muscle deletion), and a sleep lead (DL-MECH-013, two dossiers). **Correction of the assignment's premise: sleep is not empty in the held material.** It has a suggestive human locus and two fly datasets (S06, S07, S18 to S20); what is empty is any vertebrate sleep datum and any sleep measurement in a child (ADV-413 absence A3, S21). Not searched: the two large registries (read only by their tools), SCI_CODEX dossiers (read-only perimeter, none opened).

## 1. Predictions against outcomes (file frozen before the PubMed queries)

| # | Prediction | Outcome | Verdict |
|---|---|---|---|
| P1 | vision: at least 2 model-system tissue data points | 5 found: rat and mouse retina localisation (S01), Wwox-null optic nerve atrophy (S02), optic tract in adult mouse (S03), rat retinal mRNA after immune injury (S05, S13), diabetic mouse photoreceptors (S04, S22) | holds, more |
| P2 | at most 3 sleep or circadian records, none a functional sleep phenotype | 8 records for `WWOX AND (sleep OR circadian OR insomnia OR chronotype OR "sleep duration")`; 2 functional fly datasets (S06, S07) and one OSA genetics list that names WWOX without a WWOX analysis (S08); 0 records for the clock-gene query | **refuted**: counterexample sought and found |
| P3 | 0 or 1 conditional or cell-type-specific Wwox knockout phenotype in retina or optic nerve | 0 in the retina query (12 records) and the electroretinogram and visual query (2 records, both already counted) | holds |
| P4 | feeding has no direct circuit datum; growth data are systemic and cannot separate direct from secondary | no feeding or brainstem function datum. But expression exists (rat PND21 hypothalamus S17; mouse fetal brainstem S03) and two tissue-restricted manipulations exist (neuron-restricted restoration S14; muscle deletion S15) | **partly refuted**: "never assayed" held only for the AAV paper; the restricted manipulations move growth and glucose but still do not separate a direct role from seizure or feeding as intermediaries (S14) |
| P5 | at least one domain shares a readout with the briefs; sleep none | vision with the myelin brief (optic nerve is CNS white matter, S02, S03); growth and feeding with the pup cohort (weight, glucose). Sleep: shares EEG only if an EMG or video channel exists, UNCONFIRMED | holds, with sleep qualified |
| P6 | no domain is separated by one measurement | none found | holds |

## 2. Vision

(a) Clinical (human, patients, ADV-413 locators in S21): poor or absent eye contact 13 of 13 (OLI cohort Table 3) and 27 of 34 (PIA S4); abnormal ERG or VEP 10 of 20; altered fundus 12 of 24; retinal anomalies 7 of 31; optic nerve anomalies 13 of 31 (PIA S4); optic atrophy on MRI 7 of 13 (counted from OLI Table 2); "possible retinal degeneration" in the null/null patients is prose (MIG, abstract level). Instruments printed: ERG, VEP, fundus. No cortical visual impairment scale. Single-case clinical statement of optic atrophy, abnormal retinal pigmentation and reduced ERG and VEP: S25 (dossier, one genotyped child); its abstract is S12.

(b) Model systems:

| Datum | Species, age | Readout | Depth | Locator |
|---|---|---|---|---|
| WOX1 mainly in inner retina perinatally; raised and Tyr33-phosphorylated in retinal ganglion cells in adults; raised in degenerating outer retina after prolonged light exposure and in rd mice with age | rat and mouse, perinatal to adult | immunohistology and immuno-EM | ABSTRACT | S01 |
| Wwox^-/- mice: severe CNS hypomyelination and optic nerve atrophy, with motor and seizure phenotypes | mouse, systemic knockout; age not stated in the abstract | histology (per abstract) | ABSTRACT | S02 |
| WOX1 low to moderate in the optic tract (white matter), prevalent in fetal brainstem | mouse, fetal to adult | immunohistology, Western blot | ABSTRACT | S03 |
| Retinal Wwox mRNA 0.24-fold after immune-mediated glaucoma model; no cell type; mechanism is the authors' speculation | rat (male Lewis), day 28 after immunisation, qPCR n = 3 to 4 per group | RT-qPCR, whole retina | DOSSIER | S13 |
| WWOX raised in photoreceptors of diabetic mice by proteomics; siRNA reduces high-glucose superoxide in vitro; the direction is opposite to loss | mouse, 2-month diabetes | proteomics, siRNA | ABSTRACT, held line | S04, S22 |

No Wwox conditional or cell-type-specific knockout in retina, optic nerve or oligodendrocyte lineage was found for vision (P3). No human retinal or optic nerve tissue or cell datum was found. Chang 2005 (S01) describes a stress-state protein change, not a loss of function; the held localisation audit warns that its retina versus testis comparison carries two confounds, tissue and state (S26).

(c) Competing mechanisms and the question that would separate them:
- E1 direct role in retinal ganglion cells or optic nerve axons. Predicted observable: reduced retinal ganglion cell function (pattern ERG, or the VEP amplitude) with preserved photoreceptor flash ERG. Question: does a Wwox deletion restricted to retinal ganglion cells or retinal neurons reproduce optic nerve atrophy in a mouse that is otherwise seizure-free?
- E3 myelin or white matter. Predicted observable: prolonged VEP latency with preserved ERG amplitude and reduced optic nerve myelin thickness before axon loss. Question: in the null mouse, is optic nerve myelin thickness (EM g-ratio) reduced before axon count falls; in a child, is VEP latency prolonged with a normal ERG?
- E2 consequence of the seizure disorder or of a medication class (cortical visual impairment; a class-level drug effect on the visual field is general pharmacology, a PREMISE not read in this act and not a held WWOX datum). Predicted observable: normal ERG and optic disc with abnormal VEP, and timing that follows seizure onset or treatment start. Question: in a registry of a clinical partner, do ERG and VEP findings precede drug exposure?
- E4 nutrition or growth: not supported by any held datum.
Counterexample: optic nerve atrophy present in a conditional knockout that spares oligodendrocytes would favour E1 over E3; an ERG-normal VEP-latency pattern in the null would favour E3.

(d) Shared with the briefs (inference, feasibility UNCONFIRMED; assumption: the animals of the myelin and pup briefs are processed to tissue): myelin brief, optic nerve as a second white-matter site (EM, myelin stain) at no new animals; VEP in pups needs ages after eye opening. No shared readout with RNA, slice or replacement.

(e) Absence sentences: no Wwox cell-type-specific retinal knockout phenotype, no pattern ERG and no VEP in any Wwox animal, no human WWOX retinal tissue datum, after `WWOX AND (retina OR retinal OR "optic nerve" OR photoreceptor OR "optic atrophy")` (12 records) and `WWOX AND (electroretinogram OR "visual evoked" OR "retinal ganglion" OR "cortical visual impairment" OR "visual cortex")` (2 records), PubMed, 2026-12-04, titles and abstracts of all records read for the first query, titles only for second duplicates.

## 3. Sleep

(a) Clinical: none (S21, A3). No child cohort reports sleep. ADV-413 stands.

(b) Model and human genetic data:

| Datum | Species, age, unit | Readout | Depth | Locator |
|---|---|---|---|---|
| Two intronic WWOX variants associated with self-reported sleep duration, p = 1.11e-7 and 2.05e-7; the authors state the gene did not reach conventional genome-wide significance; effect moves with time in bed, not with habitual sleep efficiency; no human WWOX expression measured | human adults, Korean community cohorts, n = 4,635 (discovery) and 4,205 (replication) | questionnaire | ABSTRACT and DOSSIER | S06, S18, S19 |
| Wwox hypomorph (mRNA about 0.08 of control): daytime sleep about 500 to about 300 min; night about 560 to about 650 min; daytime bout length shorter; free-running period unchanged | Drosophila, males 2 to 5 days, n = 32 per genotype | beam-break monitoring, 12:12 light-dark | PANEL | S18 |
| Neuronal and glial Wwox knockdown increases sleep pressure and mean sleep episode duration; reduced lifespan | Drosophila, males 0 to 6 days, N 31 to 80 (neuronal) | beam-break monitoring | ABSTRACT and DOSSIER | S07, S20 |
| WWOX named among seven overlapping genes in a Mendelian-randomisation obstructive sleep apnoea analysis; no WWOX-specific result | human GWAS summary data | mapping tool | ABSTRACT | S08 |

The two fly datasets differ in direction of the sleep episode length (shorter daytime bouts in the hypomorph, longer mean episodes with knockdown): different manipulation, sex and age subset, and readout set; not reconciled here (the held integration note already says "partly different"). No rodent or other vertebrate sleep datum and no WWOX-DEE sleep datum was found. Clock-gene, melatonin and suprachiasmatic query: 0 records.

(c) Competing mechanisms:
- E1 direct circuit role (the fly data suggest a neuronal effect). Observable: sleep change from neuron-restricted knockdown without seizures. Question: does a sleep phenotype appear in a Wwox heterozygous or conditional mouse with EEG and EMG, in the absence of seizures?
- E2 epileptic discharges, seizures or medication class fragment or lengthen sleep. Observable: sleep architecture varies with seizure-free versus seizure nights. Question: in children, does a polysomnography or home actigraphy record show the same sleep metrics on seizure-free nights?
- E3 brainstem or white-matter change: no held datum; the fetal brainstem expression (S03) is the only pointer.
- E4 discomfort from feeding, reflux or hypertonia disturbing sleep: no held datum; the two children with dysphagia and hypertonia (S10) are the only clinical co-occurrence, not sleep.
Counterexample: a reduced-sleep phenotype in a Wwox mouse with normal EEG would favour E1.

(d) Shared with the briefs: pup and slice briefs share EEG only if a continuous recording with an EMG or video channel exists (UNCONFIRMED); RNA, myelin and replacement share nothing for sleep.

(e) Absence sentences: no sleep outcome in any held clinical cohort (S21); no vertebrate Wwox sleep study; no clock-gene study, after `WWOX AND ("circadian clock" OR PER2 OR melatonin OR suprachiasmatic OR "sleep-wake" OR "sleep architecture" OR actigraphy)` (0 records) and the broader query (8 records, all read at abstract level), PubMed, 2026-12-04.

## 4. Feeding and growth

(a) Clinical (S21; definitions differ, do not compare across papers): feeding problems 85% (OLI cohort 13) and 85% (literature 62); feeding tube 11 of 13 (counted, OLI Table 1) and 13 of 19 (PIA S4); acquired microcephaly 10 of 13 (counted) against 11 of 36 at or below minus 3 SD (PIA S4); growth retardation 8 of 31 (PIA S4). Per class: feeding tube M 2 of 2, N 6 of 7, X 3 of 4 patients (counted from OLI Table 1, S21). Two children with dysphagia and hypertonia: S10.

(b) Model systems:

| Datum | Species, age | Readout | Depth | Locator |
|---|---|---|---|---|
| Wwox^-/- mice reduced in size, die at 2 to 3 weeks, hypoglycaemia, reduced serum calcium, delayed osteoblast mineralisation (cell-autonomous in ex vivo calvarial osteoblasts) | mouse, systemic, 2 to 3 weeks | size, serum chemistry, micro-CT | ABSTRACT | S09 |
| Neuron-restricted restoration (50 to 70% of neurons) normalises glucose, growth, fertility and bone; seizures, feeding and growth as intermediaries were not tested; glucose rests on one appendix panel (n = 5 per group, single tail-prick reading) | mouse, P0 dosing | glucometer, body size, bone | DOSSIER | S14 |
| Muscle-specific deletion: glucose higher and insulin-resistant, opposite to the systemic null; hepatocyte and adipocyte deletions no fasting glucose change | mouse | glucose | DOSSIER | S15 |
| Juvenile systemic null: small gonads, undetectable testosterone, reduced pituitary Fsh and Lh; no growth hormone or IGF1 measurement found | mouse, juvenile | histology, hormones | DOSSIER | S16 |
| Wwox protein in hypothalamus and thalamus, in neurons, astrocytes and oligodendrocytes, not microglia | rat, PND21, +/+ and +/lde | immunohistology | quoted in a held audit | S17 |
| WOX1 prevalent in fetal brainstem, decreasing after birth | mouse, fetal to adult | immunohistology, Western blot | ABSTRACT | S03 |

The held regional audit records the hypothalamus as "NOT ASSAYED at all" in the AAV gene-therapy paper (S23), and a second held audit states hypothalamus, brainstem, thalamus and striatum "were NEVER assayed for WWOX" (S24); both statements are scoped to that one paper and are not a statement about the rat or mouse expression papers above.

(c) Competing mechanisms:
- E1 direct WWOX role in hypothalamic or brainstem circuits (feeding drive, swallow coordination, endocrine axis). Observable: food intake or swallow-related deficit in a null pup that persists at matched seizure state and glucose. Question: is WWOX protein present in appetite-regulating hypothalamic neurons and in brainstem nuclei that coordinate swallowing, and does a restricted deletion change intake or weight?
- E2 seizure burden or medication class lowers intake or alters growth. Observable: weight and glucose track seizure burden within animal. Question: at matched seizure state, do treated-null and null pups differ in fed and fasted glucose, insulin, ketones (the revival trigger already written in S14)?
- E3 bulbar white-matter or myelin delay causes dysphagia. Observable: brainstem myelin and swallowing abnormality co-vary across animals or children. Question: does swallowing assessment correlate with MRI myelination score in the same child?
- E4 secondary to systemic metabolic or peripheral tissue failure (osteoblast and muscle roles, S09, S15). Observable: peripheral-only restoration normalises growth. Question: does a peripheral-only restoration normalise bone and growth without seizure control?
Counterexamples: a null pup whose growth normalises with neuron-only restoration despite persistent hypoglycaemia would favour a non-glucose route.

(d) Shared with the briefs (inference, UNCONFIRMED): pup cohort already involves weighing and, if sampled, a glucose drop; adding hypothalamus and brainstem sections to the existing tissue; replacement brief reads growth, glucose, bone as downstream endpoints in the neuron-restricted arm (S14), so one added measurement (feeding assessment or insulin and ketones) inherits a validated rescue; myelin brief: brainstem myelin for E3.

(e) Absence sentences: no WWOX growth hormone or IGF1 study, no hypothalamic cell-type-specific Wwox study, no food-intake study of a Wwox mutant, no brainstem swallowing-circuit datum, after `WWOX AND (hypothalamus OR hypothalamic OR feeding OR dysphagia OR "body weight" OR "growth retardation" OR "growth hormone" OR brainstem)` (20 records) and `WWOX AND (arcuate OR POMC OR AgRP OR leptin OR appetite OR "food intake" OR obesity OR "growth hormone" OR IGF1 OR "IGF-1")` (12 records, mostly genome-wide association and oncology titles; titles read), PubMed, 2026-12-04. The first query's 20 records were read at title level for 16 and by held dossier or abstract for the rest.

## 5. Validation rule (research decisions only)

- Decision informed: whether a comorbidity measurement is added to an existing brief's protocol, or a new portfolio row is opened for one domain.
- Minimum useful result: one measurement per domain, on tissue or animals a brief already collects, that separates E1 from at least E3 or E4. Candidates at the lowest added cost: optic nerve EM and VEP latency with the myelin brief (vision); hypothalamus and brainstem WWOX immunostaining with the pup cohort's sections, plus weight and glucose at matched seizure state (growth and feeding). Sleep has no such candidate.
- GO action: add the named measurement as a labelled extra endpoint (investigated only, no predicted outcome unless it discriminates, per Standing method (5)), feasibility UNCONFIRMED with assumptions stated.
- NO-GO consequence: if no brief collects the tissue, no row is opened; the map stays a held lead and sleep stays DL-MECH-013.
- Inconclusive result: recorded as "investigated only", not read as support for any of E1 to E4; a negative on tissue expression leaves E2 to E4 open.

## Limits

Abstract-level for most model-system rows; the retina and optic nerve rows have no held full text in this act; the Korean cohort and the fly datasets are not WWOX-DEE; the fly sleep datasets differ in direction; the clinical counts overlap across cohorts and are carried, not recounted; the search is one day's PubMed and held-file grep, not a systematic review; "not found" sentences carry query, corpus and date above, and none is written as "never".
