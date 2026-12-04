# Screening log, ADV-417 (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Aggregate and paper-level information only: no per-patient row, age, identifier or family detail. No dose or exposure of any drug.

## Queries (negatives carry date, query, corpus)

| # | Corpus | Query | Date range | Hits | Date run |
|---|---|---|---|---|---|
| Q1 | PubMed (MCP search_articles) | `WWOX AND (encephalopathy OR WOREE OR epilepsy OR SCAR12)` | 2007/01/01 to 2026/12/04, newest first | 122 (first 100 screened by title through Europe PMC lite records) | 2026-12-04 |
| Q2 | PubMed | `WWOX AND (patients OR siblings OR family OR variants) AND (biallelic OR homozygous OR compound heterozygous)` | same | 49 (all screened) | 2026-12-04 |
| Q3 | Europe PMC REST (`/europepmc/webservices/rest/search`, core record per PMID) | `EXT_ID:<pmid> AND SRC:MED`, for the 7 candidate series | n/a | open-access status read for each | 2026-12-04 |

Hits 101 to 122 of Q1 (older than 2015, ranked after the first 100) were not title-screened: not found after Q1 and Q2 beyond the first 100 of Q1 for Q1 and all 49 of Q2; the 2007 to 2014 series are known from the Weisz-Hubshman 2019 comparison table (Gribaa 2007, Mallaret 2014 and Abdel-Salam 2014, Ben-Salem 2015, Mignot 2015, Tabarki 2015, Valduga 2015, Elsaadany 2016).

Of roughly 120 distinct hits, about 85 are not clinical reports of biallelic WWOX patients (cancer, Alzheimer disease genetics, mouse and cell models, reviews). The clinical reports screened are in the next two tables.

## Route stops (a 403 or a challenge page is a result; the route is stopped)

| Paper (PMID) | Series size per abstract | Europe PMC full text | Publisher route tried once (HTTP via doi.org) | Result |
|---|---|---|---|---|
| Gao 2025, Neurology (40875931) | 50 individuals, 45 families, classes null/null 56.8 percent, null/missense 29.5, missense/missense 13.6 (of those classified) | not in PMC | neurology.org | **403, route stopped** |
| Mignot 2015, J Med Genet (25411445) | 5 new patients, 4 families | not in PMC | jmg.bmj.com | **403, route stopped** |
| Tabarki 2015, Am J Med Genet A (26345274) | 5 patients | not in PMC | onlinelibrary.wiley.com | **403, route stopped** |
| Neurol Res 2021 (34034642) | 6 patients | not in PMC | tandfonline.com | **403, route stopped** |
| Wang 2024, Chin J Pediatr (39039877) | 12 children, all compound heterozygous | not in PMC | not tried (abstract in Chinese journal; class sizes not stated in the abstract) | abstract depth |
| Guevara 2026, Seizure (42721537) | 7 patients (the abstract names 5 with one splice-site variant) | not in PMC | linkinghub.elsevier.com HTTP 200 (landing page, no full text opened) | abstract depth, not countable |
| Serin 2018, Neurol Sci (30094525) | 1 patient (homozygous missense) | not in PMC | link.springer.com HTTP 200 (landing page) | abstract depth, not countable |

Abstract-level facts that matter and are **not** counted: Mignot 2015 reports a milder, intermediate picture for two siblings with one null and one missense allele and a severe picture with absent eye contact for four patients with two null alleles (qualitative, at abstract depth); Gao 2025 reports by class that null/null patients had more often hypertonia, seizures and respiratory complications than null/missense or missense/missense (outcomes different from the nine contrasts; the cells are in the paper's tables, behind the 403); the Argentina 2026 and the Peking 2024 abstracts state imaging counts for the whole series, not by class. Gao 2025 shares a last author's group with the held OLI series (a co-author of OLI); its patients may overlap held patients, which an abstract cannot test.

## Reports read at text depth (held full texts, Europe PMC XML or PDF text)

Columns: class sizes are counts of own patients (M both missense; N both null; X one of each; I in-frame; None not classable). A single-case paper is listed without outcome cells.

| Report (PMID) | Own patients with a class | Pool | Note |
|---|---|---|---|
| Weisz-Hubshman 2019 (30853297) | N 4, X 2 | primary (6 own) | 3 families; no M |
| Ehaideb 2018 (30746283) | N 3 | primary (3 own) | its own table also lists literature cases, not counted |
| Johannsen 2018 (29808465) | M 2 (two related patients) | secondary | recurrent Q230P |
| Shaukat 2018 (30361190) | N 2 | secondary | |
| Elsaadany 2016 (27495153) | N 2 | secondary | |
| Sunnetci-Akkoyunlu 2025 (41153369) | M 2 (siblings) | secondary | outcome fields in its Table 1 are minimal |
| Nagarajan 2023 (37583270) | N 2 (variant table rows) | secondary | outcomes minimal |
| Abdel-Salam 2014 (24456803), Tarta-Arsene 2017 (28721938), Davids 2019 (30362252), You 2024 (39101447), Dong 2023 (37974179), Riva 2022 (35573960), Sapuppo 2026 (42193054) | N 1 each | secondary | single-case reports |
| Feng 2024 (39416860), Sukkar 2022 (35712340), Teplyshova 2024 (39507621) | M 1 each | secondary | single-case reports; one is an adult, one a mild phenotype |
| Bayanova 2023 (37095367), Burgess 2019 (31618474), Yang 2022 (35715422) | X 1 each | secondary, X not contrasted | |

Excluded by the eligibility rule: Mallaret 2014 (24369382) and Hengel 2020 (32214227), families with the ataxia phenotype (SCAR12) and homozygous missense variants, not the DEE phenotype; this is a decision of eligibility, stated before their outcomes were counted, and it removes missense patients who walk (their inclusion would move the M class toward milder outcomes, not toward the DEE class). Mori 2019 (31353122): a 16q deletion in an infant with West syndrome, not shown to be biallelic. Battaglia 2023 (38161429), Spagnoli 2021, Aqeilan 2021, Sapuppo's literature table: reviews of already published patients, duplicates by construction, not countable. Held three (OLI 36779245, PIA 30356099, ALB 35792847): not new.
