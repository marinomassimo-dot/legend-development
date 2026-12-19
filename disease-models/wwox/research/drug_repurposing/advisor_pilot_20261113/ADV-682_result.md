# ADV-682 — Does a public dataset measure polyamines, acetylated species in particular, in a WWOX perturbation or a neural/epilepsy comparator? One WWOX-perturbation metabolomics deposit exists and is already known to the package; whether it annotates any polyamine cannot be told from metadata; no epilepsy deposit is shown to list one, but that index reaches too few studies to count as absence

**Window:** IT Orchestrator, 2026-12-19. **Metadata only: nothing downloaded or acquired, no author or depositor contacted, no spend, no re-ranking, no compound, no therapeutic inference, nothing clinical, no dose or concentration figure.** Files: `ADV-682_search.py` (queries), `ADV-682_tables.py`, `ADV-682_ebi_results.json` (the saved index responses: accession, organism, technology only; no submitter fields), `ADV-682_search_output.txt`, `ADV-682_candidates.tsv` (57 accessions). Practice row 25: the population is in the sentence of every count.

## 0 · Step 0 (duplicate check)
- **RP-042 / INV-15** is the circuit and interneuron line (SfN and AES abstracts); **RP-043** is the human-organoid benchmark (Steinberg 2026, PMID 42397075) with E-MTAB-14792, a **single-cell organoid deposit that was access-limited on 2026-11-21** (Cloudflare 403, BioStudies API 403, FTP 404). **Neither covers a metabolite measurement.** Not a duplicate.
- **A prior scan exists for one deposit only, and it is the same deposit this search finds.** `research/capability_scout_log.md` (2026-11-03, scout_daily) records **MetaboLights MTBLS12344**, the metabolomics deposit of the Wwox-knockdown amyloid fly paper (PMID 42909904), with status "401 → 200" as a **reachability signal only**; the paper's deep-dive manifest declares it "not retrieved" ("full 85 and 86 annotated metabolite tables"), and the paper registry and `CC-20261026-SCIENTIST-A-LUCASCLARKE-01` list its retrieval as owed **for the pyruvate and PDH-adjacent rows**, not for polyamines. **No earlier scan asked about polyamines, and none searched other repositories for WWOX metabolomics.** So I went on.

## 1 · What each surface returned and what I examined
| Surface (metadata route) | Reached? | Records returned | Examined |
|---|---|---:|---:|
| **MetaboLights**, through EBI Search (index of ~3,840 public studies) and the study-metadata record of MTBLS12344 | **yes** | table in §2 | all returned entries (≤100 per query); 14 queries |
| **Metabolomics Workbench** REST (study by title, by id, by RefMet name) | **No usable answer: reached (HTTP 200) but returned an empty list for every query, including a known study id (ST000001) and the keyword "Diabetes"**, so the surface cannot say anything from here; **I did not work around it** | n/a | 0 usable |
| **BioStudies / ArrayExpress** | yes | quoted "WWOX": 849 hits (exact), 100 returned; with metabolite words: 77 hits | **100 and 77**: of the 100, 94 are literature records (S-EPMC), 5 are GEO expression series (E-GEOD), 1 other; of the 77, 74 literature, 1 expression series, 1 model record, 1 imaging record; **none is a metabolomics deposit** |
| **GEO** (E-utilities, DataSets) | reached; WWOX 301 records | count only | **0**: GEO holds expression; the held WWOX expression sets are already in the strand (ADV-680) |
| PRIDE and other proteomics, lipid-specific repositories | not queried | n/a | n/a (not asked; polyamines are small polar metabolites) |

## 2 · MetaboLights results (EBI Search, field and free-text queries)
| Query | Hits | Examined |
|---|---:|---:|
| WWOX, all fields | **1** (MTBLS12344) | 1 |
| metabolite name spermidine / spermine / putrescine / an acetylspermidine form | 458 / 230 / 264 / 128 | 100 each (first 100 only) |
| "polyamine(s)", all fields | 59 | 59 |
| epilepsy, epileptic or seizure, all fields | 12 (10 studies and 2 compound records) | 12 |
| **a polyamine name AND epilepsy/seizure** | **0** | 0 |
| a polyamine name AND brain, hippocampus, cortex, neuron or cerebellum (free words anywhere in the record) | 46 (organisms: 22 mouse, 8 human, 5 rat, 2 Drosophila, 9 others or non-organism entries; none is a WWOX study, since the WWOX query returns only MTBLS12344) | 46, listed by accession in the TSV, not read |
| MTBLS12344 AND a polyamine name; MTBLS12344 AND lactate (**control**) | 0; **0** | 0 |

**Two controls decide how much a 0 means.** (1) **The lactate control fails for MTBLS12344**: its paper reports lactate, yet the "metabolite name" field returns nothing for it, so **the index does not hold that study's metabolite assignment list, and the 0 for polyamines says nothing about it.** (2) **The "metabolite name" field is populated for a minority of studies:** of the 10 epilepsy studies (all public; mouse, rat, dog and human; lipidomics, plasma and CSF profiling), **only 2 return any of six common metabolite names** (glutamate, lactate, glucose, alanine, glutamine, glycine); across the index, **1,014 studies** return at least one of them. **So "polyamine AND epilepsy = 0" cannot be read as absence**; it means no epilepsy study is shown to list one in the part of the index that carries names.

## 3 · The one real candidate
**MTBLS12344**: public (status PUBLIC, released 2026-11, 7.5 GB in total), **Drosophila melanogaster head**, the Wwox-knockdown plus Aβ42 amyloid model of PMID 42909904, **untargeted LC-MS, HILIC, alternating polarity (Q Exactive)**, with a metabolite-assignment file declared (`m_MTBLS12344_…_maf.tsv`). It is **neural-tissue metabolomics under a WWOX perturbation**, which is what the question asked for.
- **Whether any polyamine is annotated in it cannot be told from metadata.** The held paper text and the held supplementary text contain **0** occurrences of polyamine, spermidine, spermine or putrescine, and the supplementary tables carry only the significant metabolites (the manifest says so), with N-acetyl compounds but no acetylated polyamine among the annotated names I could see in them; this does not say the polyamines were not annotated, only that the held record cannot show it.
- **What retrieval would be:** the small assignment file, not the 7.5 GB raw data. I did not test that route and did not download it; **ADV's retrieval decision**.
- **Limits for any use:** a fly head under neuronal knockdown with and without Aβ42; not the mammalian neuronal-deletion models the held expression sets come from, not a human line, and not an epilepsy model. It would answer "is an acetylated polyamine annotated, and does it move", not the drug-response question.
- **No new portfolio row from me:** the candidate is already named in the package (the owed retrieval above), and a duplicate row would be the failure ADV's step 0 exists to prevent; if ADV wants a row for the polyamine question on this deposit, that is a one-line upsert.

## 4 · Verdict
**Not "unanswerable without acquisition", and not null.** The public MetaboLights index holds **one** WWOX-perturbation metabolomics deposit (MTBLS12344), **already known to the package and already owed for another reason**; whether it annotates any polyamine is **not determined by metadata** and needs the assignment file. **For a neural or epilepsy comparator the metadata route cannot decide**: no epilepsy study is shown to list a polyamine, but metabolite names are indexed for 2 of 10 epilepsy studies; 46 brain-like polyamine-listing studies exist as a broad, unread list. **The Metabolomics Workbench could not be searched from here**, so a deposit there is neither found nor excluded.

## 5 · What I checked, beside what I infer
**[checked]** the counts and the controls (script output saved); the study-metadata record of MTBLS12344 (status, organism part, platform, assignment file named); the held paper and supplement text (0 polyamine words); the earlier scan in the capability log and the registries' owed-retrieval note. **[inferred]** that the assignment file is small (no file size seen for it; the 7.5 GB is the whole study); that the index field is populated for a minority of studies (from 1,014 of about 3,840 for six common names). **[not done]** no download, no assignment-file test; Workbench not usable; no epilepsy study opened; the 46 brain-like studies not read; ten studies' descriptions not read beyond titles.
