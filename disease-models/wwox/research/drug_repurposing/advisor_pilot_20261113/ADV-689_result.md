# ADV-689 — what does the held clinical record say about response to sodium-channel blockers in WWOX-DEE?

**Window:** IT Orchestrator, 2026-12-19. **Held material only; no external search, acquisition or contact.** Aggregate counts only: no individual-level description, no age, sex or variant-plus-phenotype pairing; reference genotype class. Not medical advice; no dose, regimen, concentration or exposure figure is written here.

## Answer first

**The held record is too thin and too heterogeneous to tabulate a direction of response, and its silence has a denominator.**

* Of **35** held clinical-report sources that are WWOX-focused (clinical features and at least 20 WWOX terms), **26 contain no term for carbamazepine, oxcarbazepine, lamotrigine, another sodium-channel blocker or the class** (74%). **9 contain at least one**; in 2 of those 9 the mention is not about a WWOX patient (a row of a multi-gene review table; a general sentence in an introduction). That leaves **7 patient-level sources**.
* In those 7: **0 attribute benefit to a named sodium-channel blocker given alone; 0 report aggravation by one.** What they report is polytherapy: a partial response under a regimen that contains one (2 sources, one of them a compilation that restates earlier reports), a stated non-response or resistance (3 sources), and trials listed without any per-drug outcome (3 sources; one source counts in two rows).
* The one cohort that tabulates trials (13 children, a flattened table I parsed) lists carbamazepine for 3, oxcarbazepine 2, lamotrigine 4, phenytoin 2, lacosamide 3, rufinamide 2; **8 of 13 have at least one of these six, 7 of 13 at least one of the first three; 12 of 13 are reported drug-resistant**. No per-drug response is stated.

So the record **cannot support or contradict** a claim that a metabolite state reduces the effect of these drugs: it contains no isolated single-agent effect of any of them in this genotype class to be reduced. That silence bounds every inference built on the deposit; it is not a negative about the drugs.

## Step 0 (both perimeters: repository text and `files/` by name)

The brief asked me to quote and stop if the coverage record or the census already answered. **Neither does**: the coverage record has 37 rows named after sodium-channel blockers or related antiseizure drugs (topiramate, zonisamide among them), **all with 0 pertinent assertions** (assertions there come from cards only, so this says no card carries one, not that the literature is silent); the seizure-ascertainment census is on rodents; the WOREE therapeutic-class census counts allele classes and contains none of these drug names; the A1 table (`batch_sci_20261105/a1_wwox_reports`) tabulates four classes (vigabatrin, ketogenic diet, hormonal, cannabidiol) and **excludes sodium-channel blockers by design**, so its silence is not a finding.
**Partial prior art, per drug, that I did not find before reading the strands:** `continuous_compounds/lamotrigine/clinical_review.md` (ADV 2026-11-24, SCI 2026-11-25: three primary studies, none isolates lamotrigine, not independent monotherapy results, "no attributable WWOX-specific efficacy estimate") and `continuous_compounds/oxcarbazepine/clinical_count.tsv` (2 of 13 children list oxcarbazepine, 12 of 13 drug-resistant). Both agree with this result and I checked mine against the second: my parse gives the same 2 of 13 and the same 12 of 13. What did not exist is the **cross-drug aggregate with a denominator of held clinical sources**; I went on for that and flag it, so ADV can say the brief was partly obsolete.

## Method

`ADV-689_sweep.py` over `files/fulltext` and `files/supplement` (text and PDF, unique text only: 2,445 distinct texts; **731 files = 388 distinct papers mention WWOX**). Two definitions of a clinical-report source, reported side by side because the denominator depends on them: **strict** (at least 5 WWOX terms, 10 patient terms, 3 genotype notations, 5 seizure terms: 44 papers) and **loose** (1 WWOX term, 3 patient terms, 1 seizure term: 163 papers).

The report-term list is patient, individual, child, children, case, sibling, infant: **seven nouns, so the column `n_patient_terms` counts seven, not the nine of the first run**.

The two removed were `proband` and `subject`.

The publication gate flagged the word-list line (a false positive: no data about anyone); only `proband` was the gate's noun, and `subject` went as well because the block names a line, not a word.

The harness seat measured the effect on the column (ADV-690): 20,601 to 19,653 across 248 of 731 documents (a drop of 948).

Split of that drop by removed noun: `proband` 350, `subject` 598.

Ten documents crossed a threshold of the combined rule, all ten from `subject`; none changed label, because other conditions of the rule decided them.

**My re-run showed every denominator and the 14-paper set identical, which is true and insufficient: it cannot show that the instrument itself narrowed, and it did.** The same statement stands beside the table in `ADV-689_docs_NOTE.md` (the structured-data suite refuses comment lines inside a TSV).

The column name is kept (imprecise, not false; a rename would make the published output copies incomparable); `subject` is not restored.

Terms: core = carbamazepine, oxcarbazepine, lamotrigine (and abbreviations, brands); other = phenytoin, fosphenytoin, lacosamide, rufinamide, eslicarbazepine, cenobamate, mexiletine, lidocaine, relutrigine; class = the phrase "sodium channel blocker/inhibitor/…".

Mixed-mechanism drugs (valproate, topiramate, zonisamide) are counted but not treated as sodium-channel blockers here. `ADV-689_aggregate.py` turns the per-file counts (`ADV-689_docs.tsv`: paths and numbers, no text) into distinct papers; copies of one paper under other names were mapped (three cases, listed in the script).

**I read the windows of 300 characters around each term for the 14 strict papers with a mention** (mention windows stay in scratch, no third-party text in the repository).

## Denominators

| set | papers | with any term | silent |
|---|---:|---:|---:|
| held papers mentioning WWOX | 388 | | |
| loose clinical-report | 163 | 32 | 131 (80%) |
| strict clinical-report | 44 | 14 | 30 (68%) |
| strict and at least 20 WWOX terms ("WWOX-focused") | 35 | 9 (core 8, other 5, class 0) | **26 (74%)** |

Check on the strict definition: of the 14 reports named in the A1 table, 11 are held as WWOX text, **10 of them strict and 1 loose**; the other 3 are not held as full text (abstract only), so they cannot be searched.

## By direction, by source (WWOX-patient sources only)

| direction as the source states it | sources | note |
|---|---:|---|
| benefit attributed to a named sodium-channel blocker alone | **0** | |
| partial response under a regimen containing one | 2 | lamotrigine with valproate in one family report; the same row restated in a compilation of reported cases, with carbamazepine and phenytoin inside other multi-drug rows. Not attributable to the blocker. |
| non-response or resistance stated | 3 | rufinamide among drugs called ineffective (one case report); a compilation row labelled resistant to sodium-channel drugs; carbamazepine among several prior drugs with "no sustained positive effect" taken together (one case report) |
| aggravation by a sodium-channel blocker | **0** | |
| trial or exposure listed, no per-drug outcome | 3 | the 13-child cohort table; a case series with a review table; one report in which carbamazepine was added with no outcome stated |

The 7 are **not 7 independent sources**: the compilation and the review table restate earlier reports, and children are not de-duplicated across sources here (the A1 work did that for its four classes; I did not).
Five further strict papers with fewer WWOX terms carry a mention (multi-gene cohorts, a review, a KCNQ2 table): general statements that sodium-channel blockers may help gain-of-function and worsen loss-of-function channelopathies, and per-gene resistance or avoidance for other genes. WWOX is not a channel gene; they are context, not evidence about this class.

## What this means (inference, marked as such)

1. **Silence with a denominator:** 26 of 35 WWOX-focused clinical sources do not mention these drugs at all; of the 9 that do, none gives an isolated single-agent effect. A mechanism that predicts "a smaller effect of carbamazepine, oxcarbazepine and lamotrigine" has **nothing in the held record to be tested against**, and the record cannot provide it without new data (a within-patient comparison against stable background therapy, as the lamotrigine review already says).
2. **The 12-of-13 drug-resistant figure is not a response rate**: it is compatible with a reduced effect of sodium-channel blockers and equally with ascertainment of a severe-pole cohort (the WOREE census states that severe-pole ascertainment applies); the record cannot discriminate. I do not state a hypothesis; that is ADV's.
3. **No signal means no pattern to formulate**: the decision the brief names ("whether the programme holds any signal about sodium-channel ASM response at all") resolves to *no*, at the stated depth and perimeter.

## Limits

* **Terms are not reading.** "Silent" means no term of my list in the text; I read only the windows around terms, not the 14 papers in full, and I did not read the 26 silent ones.
* The strict and loose definitions are mine; the loose one gives 80% silent, the strict 68%, the WWOX-focused 74%. Whichever is used, most of the record is silent. WWOX-focused includes multi-gene tables (a review table row was one of the 9).
* **Perimeter:** `files/fulltext` and `files/supplement` (5,217 files): 2,546 files of non-text type (images, archives) and about 400 Word/Excel files were not searched (ADV-679 decision); sources held only as abstracts are outside; so is anything not under those folders.
* The 13-child table is flattened text; I assigned cells by the comma structure (13 cells found, as the table has 13 columns) and checked one drug against an independent count (oxcarbazepine, 2 of 13, matching `clinical_count.tsv`); the other drug counts are mine alone.
* Drug names in other languages, spelling variants beyond the list, and brand names other than two were not searched.

## Files

`ADV-689_sweep.py`, `ADV-689_aggregate.py`, `ADV-689_docs.tsv` (per-file counts and paths), `ADV-689_sweep_output.txt`, `ADV-689_aggregate_output.txt`. No commit candidate: nothing here corrects a record. No re-ranking; no compound proposed or demoted.
