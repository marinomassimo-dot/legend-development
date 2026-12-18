# Second reader table: evidence edges for CLAIM 017 and CLAIM 020 (IT54, 2026-12-07)

Independent reader. Inputs: `PREREGISTRATION.md` (with Amendments 1 and 2), the held manifests and
dossiers, and the local article copies those manifests name. No claim or paper registry was opened.
No web or PubMed retrieval was used. Nothing here is medical advice.

Elements: E1 severe end exists; E2 milder phenotypes exist; E3 milder go with slower development;
E4 milder go with later seizure onset; E5 milder go with survival into later childhood or adulthood;
F1 survival into adulthood (40 years); F2 persistent severe disability; F3 late motor regression.

Source column: OWN = the paper's patients; TABULATED = patients tabulated by a review or meta-cohort;
CITED = only cited from another study (does not count); NONE = nothing on the element.

## Read depth by paper

| Code | PAPER / PMID | Held read | What this reader opened |
|---|---|---|---|
| D43 | 043 / 24456803 | complete (article and its one supplement) | full body text of the local XML |
| D25 | 025 / 30853297 | no dossier; manifest locators are targeted (cDNA, carrier rate), none on phenotype | whole text layer of the local PDF; pp. 418-419 and 424-425 checked on the rendered page |
| D18 | 018 / 36779245 | partial, question-driven (two supplement EMF graphics not rendered) | full body and tables of the local XML; supplement Table S1 strings |
| D15 | 015 / 39507621 | complete re-read | full body text of the local XML; figures not reopened |
| D40 | 040 / 33916893 | complete | phenotype paragraphs, Table 1, Table S1 onset and endpoint cells |
| D117 | 117 / 30356099 | partial (open multi-hop queue; all sections and S1-S4 were read) | phenotype paragraphs, own parse of S1, S3, S4 (spreadsheet cells are not machine-verifiable locators) |
| D42 | 042 / 24369382 | complete (Supplementary Video 1 unreachable) | introduction, methods, results and discussion text; keyword search over the whole text; figures not reopened |

## Table

| Claim | PAPER | Element | Verdict | Quote or cell, with locator | Own or cited | Depth |
|---|---|---|---|---|---|---|
| 017 | 043 | E1 | SUPPORTS | "II:4 did not acquire any developmental milestones and never recognized her mother." Seizures from 2 months, death at 16 months (Results, para 1). One genotyped child. | OWN | D43 |
| 017 | 043 | E2 | NOT_SHOWN | no milder human patient reported | NONE | D43 |
| 017 | 043 | E3 | NOT_SHOWN | none | NONE | D43 |
| 017 | 043 | E4 | NOT_SHOWN | none | NONE | D43 |
| 017 | 043 | E5 | NOT_SHOWN | none | NONE | D43 |
| 017 | 025 | E1 | SUPPORTS | "six patients ... exhibiting early infantile epileptic encephalopathy and profound developmental delay" (Abstract, p. 419) | OWN | D25 |
| 017 | 025 | E2 | NOT_SHOWN | "patients with the milder form of the disease - SCAR12" (Discussion, refs 5, 6); Table 1 last column is Mallaret and Gribaa | CITED | D25 |
| 017 | 025 | E3 | NOT_SHOWN | no milder patient of its own; Table 1 marks psychomotor delay "+" in every column, with no grade | CITED | D25 |
| 017 | 025 | E4 | NOT_SHOWN | Table 1 "Age of onset of epilepsy": SCAR column "9-24m" against "3w-2m" (This study). The SCAR cell is a literature comparison column. | CITED (SCAR cell) | D25 |
| 017 | 025 | E5 | NOT_SHOWN | own patients are severe, oldest about 4 years; SCAR column "Premature death: -" | CITED | D25 |
| 017 | 018 | E1 | SUPPORTS | "Development was profoundly impaired in all patients at follow-up. None achieved independent walking" (Results, Patients); Table 1 intellectual disability "Profound" in 13 of 13 | OWN | D18 |
| 017 | 018 | E2 | NOT_SHOWN | SCAR12 appears only as a cited phenotype; the literature set excludes "six published SCAR12 cases" (Results, Genotype-phenotype correlation) | CITED | D18 |
| 017 | 018 | E3 | NOT_SHOWN | "In the milder WWOX phenotype of SCAR12, early development is slow, with seizure onset from 9 to 12 months ... 25, 26" (Discussion) | CITED | D18 |
| 017 | 018 | E4 | BOUNDS | "we found no difference in time to seizure onset between the three genetic groups (p-value = .65" (Results); Table 2 Patient 9 onset 10 m with profound disability | OWN and TABULATED | D18 |
| 017 | 018 | E5 | BOUNDS | "We report the oldest living patient, aged 23 years 11 months." (Results) - a profoundly impaired DEE patient, so adult survival is not specific to a milder phenotype; "no evidence to support an 'intermediate' phenotype" (Discussion) | OWN | D18 |
| 017 | 015 | E1 | SUPPORTS | "The onset of epilepsy was followed by severe developmental (intellectual and motor) delay." (Clinical features). One adult; "severe", not "profound"; he walked with support from 3 years. | OWN | D15 |
| 017 | 015 | E2 | NOT_SHOWN | SCAR12 only in Introduction and Discussion citations | CITED | D15 |
| 017 | 015 | E3 | NOT_SHOWN | none for a milder phenotype | NONE | D15 |
| 017 | 015 | E4 | NOT_SHOWN | onset at 4 months in a severe case | NONE | D15 |
| 017 | 015 | E5 | BOUNDS | "The patient is a 40-year-old man" with WWOX-DEE (Case report) - survival to adulthood occurs at the severe end too | OWN | D15 |
| 017 | 040 | E1 | SUPPORTS | Table 1 and Table S1, DEE28 block, e.g. R54* onset "2m", endpoint "16m". Developmental depth is not a tabulated column. | TABULATED | D40 |
| 017 | 040 | E2 | SUPPORTS | Table 1, "Spinocerebellar ataxia, autosomal recessive 12" block: P47T "4 siblings", G372R "2 siblings" | TABULATED | D40 |
| 017 | 040 | E3 | NOT_SHOWN | "delayed walking at 2-3 years of age" is running text citing refs 4, 8; neither Table 1 nor S1 has a development column | CITED | D40 |
| 017 | 040 | E4 | SUPPORTS | Table 1 SCAR12 seizure onset "12m/9m/9m/9m" and "<2 y/<2y"; DEE28 rows are mostly days to months. Exception: one DEE28 row (Japanese, heterozygous 6.8 Mb deletion) at "16m" (S1). | TABULATED | D40 |
| 017 | 040 | E5 | SUPPORTS | SCAR12 endpoint cells "17-26 y" and "5-10 y". Table 1 heads the column "Death"; S1 heads it "Death/ last date of examination", so these are read as ages reached. Some DEE28 rows also reach later childhood ("alive at 12 y/10 y"). | TABULATED | D40 |
| 017 | 117 | E1 | SUPPORTS | "All patients had profound developmental delay and were not able to either sit or walk." (Results, Neurodevelopmental data; 20 patients) | OWN | D117 |
| 017 | 117 | E2 | SUPPORTS | Supplemental Table 3, "SCAR Phenotype" columns F1-II1 to F2-II2 (six patients, Gribaa 2007 and Mallaret 2014) | TABULATED | D117 |
| 017 | 117 | E3 | SUPPORTS | S3 "walking at 2 y / 3 y / 2 y / 3 y", first words 2 to >3 y (one unable); S4 SCAR "6/6 (100%) moderate"; Discussion "less severe developmental delay: all were able to walk (4/4; 100%)" | TABULATED | D117 |
| 017 | 117 | E4 | SUPPORTS | S3 SCAR onset "12 m, 9 m, 9 m, 9 m, < 2y, < 2 y"; own series "Mean age of onset was 1.6 months ranging from day 1 to 7 months" | TABULATED (against OWN) | D117 |
| 017 | 117 | E5 | BOUNDS | S1 own WOREE patients with profound delay, age at last examination "17 y" (P12), "15 y" (P19). For SCAR12, S3 "Age of death" is NA and no age is tabulated; "no premature death was reported" does not show survival into later childhood. | OWN (bound); NOT shown for the milder group | D117 |
| 017 | 042 | E1 | NOT_SHOWN | no severe-end human patient; "Homozygous complete loss of function of WWOX in humans may also cause early death or embryonic lethality" is a supposition (Discussion) | NONE | D42 |
| 017 | 042 | E2 | SUPPORTS | "both affected siblings showed an early disease onset in the first 2 years of life with generalized tonic-clonic epilepsy, mental retardation, and ataxia" (Results, Family 2); six homozygotes in two families (Fig. 1A) | OWN | D42 |
| 017 | 042 | E3 | NOT_SHOWN | "mental retardation" is stated; no milestone or developmental-tempo datum | NONE | D42 |
| 017 | 042 | E4 | NOT_SHOWN | only "disease onset in the first 2 years of life" (Family 2) and "childhood onset" (Family 1, citing Gribaa 2007); no seizure-onset ages and no comparison group | OWN, insufficient | D42 |
| 017 | 042 | E5 | SUPPORTS | "current age ranging from 17 to 26 years in Family 1, and 5 and 10 years in Family 2" (Discussion, final paragraph) | OWN | D42 |
| 020 | 015 | F1 | SUPPORTS | "The patient is a 40-year-old man" (Case report) | OWN | D15 |
| 020 | 015 | F2 | SUPPORTS | "He is minimally responsive ... Speech is completely absent." and "Severe tetraparesis" (Clinical features) | OWN | D15 |
| 020 | 015 | F3 | SUPPORTS | "After 12 years of life, a regression of acquired skills and a reduction of independent motor activity were noted; he ceased to walk and then sit on his own." (Clinical features) | OWN | D15 |

## Edges under the rule

* CLAIM 017 - PAPER 043: EDGE yes (E1). Depth complete.
* CLAIM 017 - PAPER 025: EDGE yes (E1). No dossier; depth of the held read on phenotype is targeted at most.
* CLAIM 017 - PAPER 018: EDGE yes (E1; bounds E4 and E5). Held read partial.
* CLAIM 017 - PAPER 015: EDGE yes (E1; bounds E5). Depth complete.
* CLAIM 017 - PAPER 040: EDGE yes (E1, E2, E4, E5). Depth complete; secondary source.
* CLAIM 017 - PAPER 117: EDGE yes (E1, E2, E3, E4; bounds E5). Held read partial.
* CLAIM 017 - PAPER 042: EDGE yes (E2, E5). Depth complete except one supplementary video.
* CLAIM 020 - PAPER 015: EDGE yes (F1, F2, F3). Depth complete; single case.

## Reader notes

* No element is left unsupported by the listed papers. E3 rests on PAPER 117 alone.
* E2 to E5 all trace to the same six SCAR12 patients in two families (PAPER 042 directly, PAPER 040
  and 117 by tabulation). These are not independent confirmations.
* Judgement calls: (1) PAPER 025 Table 1 is treated as a literature comparison in a primary report,
  not a meta-cohort; counting it would add E2 and E4. (2) PAPER 040 E3 is excluded because the
  walking-age sentence is not tabulated.
* CLAIM 020 weight limit: the held read of PAPER 015 records that homozygosity and variant
  pathogenicity are not functionally or segregationally confirmed. This does not change the edge.
