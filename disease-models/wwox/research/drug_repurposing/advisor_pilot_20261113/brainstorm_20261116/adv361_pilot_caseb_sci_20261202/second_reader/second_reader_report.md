# Blind second reader report (ADV-361 case B)

Run date: 2026-12-02. Window: 2026-09-01 to 2026-12-02. Corpora: PubMed (tool; pdat = publication date, edat = entry date), Europe PMC REST (FIRST_PDATE window; MED and PPR sources, PPR = preprints incl. bioRxiv/medRxiv), PMC full text where open access. Client name research-client/1.0. No 403 or challenge page occurred. Nothing here is medical advice.

## 1. Query table

Gene block G = Wwox OR WWOX OR WOX1. FAST = fasting, caloric/calorie restriction, dietary/food restriction, ketogenic, ketone, beta-hydroxybutyrate, glucose restriction/deprivation, starvation. SZ = seizure(s), epilepsy, epileptic, epileptiform, EEG, PTZ, pentylenetetrazol, kainate, flurothyl, audiogenic, spike-wave, electrographic.

| # | String (abbreviated) | Corpus | Window hits | No-window hits |
|---|---|---|---|---|
| P1 | G AND (fasting, caloric restriction, dietary restriction, ketogenic, ketone, glucose restriction) AND (seizure OR epilep*) | PubMed pdat | 0 | 1 (PMID 36537114) |
| P2 | same | PubMed edat | 0 | (same as above) |
| P3 | G OR "WW domain-containing oxidoreductase" AND (seizure, epilepsy, epileptic, EEG) | PubMed pdat | 4 | 78 |
| P4 | same | PubMed edat | 3 | 78 |
| P5 | (WOREE OR SCAR12 OR DEE28 OR "WWOX-related epileptic encephalopathy") AND (diet, ketogenic, fasting, ketone) | PubMed pdat | 0 | 1 (36537114) |
| E1 | G AND FAST AND SZ | Europe PMC | 2 | 92 |
| E2 | (G OR "WW domain-containing oxidoreductase") AND SZ | Europe PMC | 8 | 464 |
| E3 | (WOREE OR SCAR12 OR DEE28) AND (diet OR ketogenic OR fasting OR ketone) | Europe PMC | 1 | 40 |
| E4 | G AND FAST | Europe PMC | 5 | 314 |
| E5 | G AND (PTZ, pentylenetetrazol, kainate, flurothyl, audiogenic, spike-wave, electrographic, burst) | Europe PMC | 4 | 168 |
| E6 | G AND (zebrafish, Drosophila, organoid, knockout, null mouse, knockdown, Wwox-/-) AND FAST | Europe PMC | 5 | 303 |
| E7 | G AND SZ AND SRC:PPR | Europe PMC preprints | 0 | 13 |
| E8 | G AND SRC:PPR | Europe PMC preprints | 3 | 66 |
| E9 | G alone | Europe PMC | 35 | 3395 |

Notes: the PubMed tool joins terms with AND and I could not run a separate bioRxiv/medRxiv site search; preprints were covered only through Europe PMC SRC:PPR. Europe PMC window hits are largely noise because WOX1 and WWOX also match plant WOX genes and unrelated papers; each window hit below was screened by title and the relevant ones opened.

## 2. Instrument check

Every string family returns nonzero counts without the window (column "No-window hits": 1, 78, 1, 92, 464, 40, 314, 168, 303, 13, 66, 3395). The PubMed fasting-plus-seizure string finds exactly one record without a window (PMID 36537114, a 2023 clinical case series, outside the window), so the selector does match known items and a window zero is not an artefact. Europe PMC preprint string E7 has 13 records overall and 0 in window.

## 3. Per-hit table (in-window items opened)

| ID | Species / preparation | Replicate unit | Exposure | Readout | Verbatim sentence | Meets question? |
|---|---|---|---|---|---|---|
| PMID 42422765 (Mol Ther Adv, e-pub 2026-06-18, issue date 2026-09-10; PMC13343157, full text read, searched for fasting/diet terms: none) | Wwox-null mouse; AAV9-hSynI-WWOX gene therapy | pups per genotype | gene therapy (not a fasting-type intervention) | ECoG epileptiform spikes and spike-wave discharges | "Importantly, electrophysiological analyses revealed that Wwox-null pups display early-onset neuronal hyperexcitability, characterized by frequent interictal-like spikes and SWDs, which are hallmarks of epileptic encephalopathy." | NO (WWOX arm with seizure readout, no fasting arm). Listed under section 4. |
| PMID 43036373 (Epilepsy Curr, 2026-11-14; PMC13769701, full text read) | Commentary on WWOX-deficient human cerebral organoids (WOREE and SCAR12 patient-derived, knockout) | not stated in commentary | none | neuronal hyperexcitability | "Importantly, all WWOX-deficient organoids showed neuronal hyperexcitability, with more severe abnormalities in WOREE organoids compared to SCAR12, demonstrating their ability to recapitulate disease-relevant phenotypes." | NO (WWOX arm, no fasting arm). Section 4. |
| PMID 42721537 (Seizure, e-pub 2026-08-30, issue Nov 2026) | Clinical retrospective series, 7 patients, WOREE | patients | not a fasting arm in abstract (abstract only; full text not reachable) | seizures, EEG | "Epilepsy was drug-resistant in all." | NO on abstract; clinical item. Section 4. Diet not mentioned in the abstract; full text not read. |
| PMID 42991897 (Front Genet, 2026-10-23; PMC13739471) | In silico ClinVar/gnomAD analysis | variants | none | allele frequency | "Thirteen of the seventeen variants reside in seven autosomal recessive genes, namely, ALDH7A1, ST3GAL5, GOSR2, AARS1, BRAT1, WWOX, and UBA5." | CO-MENTION (gene in a list) |
| PMID 42720877 (Curr Neurol Neurosci Rep, 2026-09-10; PMC13562175, full text read) | Review of genetic diagnosis in epilepsy | none | ketogenic diet discussed generally (8 mentions in text) | none for WWOX | WWOX appears only as a table row: "WWOX DEE28, spinocerebellar ataxia 12 ... AR MedPath Trial of gene replacement". | CO-MENTION |
| PMID 41135097 (Aging Dis, 2026-10-13; PMC13653708, full text read; 0 mentions of fasting, ketogenic, starvation, caloric) | Review of cerebral organoid models | none | none | epileptiform features in WWOX-KO organoids (cited work, 4-aminopyridine challenge) | "LFP monitoring in 7-week WWOX KO cortical hCOs exhibits significantly increased slow-wave oscillation (SWO, 0.25-1 Hz) power spectral density under baseline conditions." | NO (WWOX arm, no fasting arm; secondary review). Section 4. |
| PMID 42909904 (Brain Commun, 2026-10-09; PMC13684411, full text read; 0 mentions of fasting, ketogenic, seizure) | Drosophila neuronal/glial Wwox knockdown, Abeta42 model | flies | none (no fasting-type intervention) | lifespan, locomotion, lactate | "Neuronal and glial knockdown of Wwox reduced lifespan and increased sleep drive, indicating a role in brain homeostasis." | NO (WWOX-deficient model, no fasting arm, no seizure readout) |
| PMID 42939870 (Antioxidants, 2026-10-07) | PTZ and kainate seizure models, not WWOX-deficient | animals | CDDO-EA drug | seizure severity | abstract only: "CDDO-EA was evaluated in the pentylenetetrazol seizure model and a kainic acid-induced post-status epilepticus model." | NO (no WWOX model; Europe PMC match presumably from author-address or text mention; abstract only) |
| PMID 42942135, 42807679, 42770556, 43004178, 42929001, 43089347 | various reviews or unrelated (microRNAs review, Tunisian corpus callosum cohort, craniofacial, pig, ferroptosis, plant) | | | | not opened beyond title and abstract screening | NO by title (unrelated or gene-name collisions). Abstract/title level only. |
| Preprints PPR1316475, PPR1380578, PPR1318786 | GWAS, software, plant GWAS | | | | titles only | NO (unrelated gene-name matches) |

## 4. Window items with a WWOX arm but no fasting arm, or clinical (listed without judgement)

- Clinical: PMID 42721537 (WOREE case series, Argentina; abstract only).
- WWOX arm, no fasting arm: PMID 42422765 (Wwox-null mouse ECoG, gene therapy); PMID 43036373 (commentary on WWOX-deficient organoids and hyperexcitability); PMID 41135097 (review citing WWOX-KO organoid electrophysiology); PMID 42909904 (Drosophila Wwox knockdown, no seizure readout).
- Outside window, noted for the instrument check only: PMID 36537114 (2023), reporting a ketogenic-diet response in patients ("epilepsy that responded to a ketogenic diet in three patients").

## 5. Limits

PubMed tool searches ran with the AND-joined syntax; Europe PMC full-text search was not run separately from the default index, so open-access full text outside the indexed fields could contain a fasting arm unseen by the strings above. bioRxiv/medRxiv were searched through Europe PMC only. Abstract-only items are labelled above.

## Closing line

NOT FOUND AFTER the strings above (PubMed pdat and edat, Europe PMC including SRC:PPR preprints and open-access full text of the opened hits; run 2026-12-02).
