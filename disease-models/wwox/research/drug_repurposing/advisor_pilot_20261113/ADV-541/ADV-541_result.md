# ADV-541 result: third cold audit of four unread live Compound Analyses cards

Date 2026-12-05. Window: SCI (ACTOR_ID orchestrator by stated assumption), no mandate bound, own worktree `worktree-sci-adv541`, no delegate, no outside contact (public literature records fetched read-only), SCI_CODEX not contacted.
Path note: the assignment text says to write `ADV-538/ADV-538_result.md`; that is the previous assignment's path (its result was refused). This file is written in the ADV-541 folder only, so nothing of ADV-538 is touched.
Cost line (session_model_census.py) is given in the message to ADV.

## Headline

Four cards read cold as the live build renders them (section sha256 `ccadac4061db...`, 482,868 bytes, 242 cards = the live hash), then every sentence traced to its source:
**riboflavin, citicoline, RRR-alpha-tocopheryl acetate, levocarnitine. All four: DEPLOY AFTER THESE EXACT WORDING FIXES. No HOLD: no card misdescribes its subject and no claim is wrong against its source in a way that reverses the reading.**
One item is factually unsupported as worded (riboflavin, "normal whole-cell FAD" is attached to WWOX but is a finding in one child with an FAD-synthase disorder). Everything else is "no referent", "direction missing" or "ambiguous term".
Pattern: **not a generator fault.** The four visible "What the analysis found" paragraphs are the register's checkpoint lines **verbatim** (README lines 642, 688, 690, 696 of `continuous_compounds/README.md`), written for a reader who holds the dossier: results are named by role ("the adult study", "the RNA signal", "three reported profiles"), with no PMID, no species and no comparator. The cause lives in register wording; ADV-536's two causes (fused label, pending-card working-log text) do not recur.

## 1. Selection (rule as applied)

Build: `repurposing_view.py package --pages-out` on the merged main 6b0829225; `ADV-536/extract_cards.py` gave 242 cards and the section hash above. Scripts and logs are in this folder.

| step | rule | result |
|---|---|---|
| (a) | slug or displayed title in any ADV-4xx/5xx result file or folder (`exclusion_scan.py`, duplicate check by content) | pool A = 29 cards with no hit; 98 more are named only in mass lists of at least 25 cards (ADV-520/changes.tsv 146, ADV-520_result 39, ADV-486_result 26; tier B, excluded as in ADV-538); 115 are named in a non-list file |
| interpretation | ADV-536 and ADV-538 pool lists and the ADV-539 `LOG_*` are ignored: they enumerate pools or give a mechanical old/new comparison of the 64 cards that received a Decision box; no card was read from them. **Strict literal run** counting ADV-539 logs as hits leaves only 5 cards (`LOG_exclusion_scan_strict.txt`) | the 29 of the adapted run match ADV's "about 30 never-mentioned cards" |
| (b) | ADV-536's four, ADV-537's twelve changed, ADV-538's four, taurine | none of them is in pool A; pool stays 29 |
| rank | distinct link targets in the register cell (checkpoint line), counts only printed before reading | riboflavin 4, citicoline 3, then five tied at 2: d_bhb, docosahexaenoic_acid, levocarnitine, tocopheryl_acetate, d_galactose; all others 1 |
| tie-break (declared before reading) | rendered links, then more words in the card | tocopheryl_acetate (3 links, 102 words), levocarnitine (3, 93) over d_bhb (3, 83) and docosahexaenoic_acid (3, 47); d_galactose (2) drops |

**Selected: riboflavin, citicoline, tocopheryl_acetate, levocarnitine.** Runner-ups in order: d_bhb, docosahexaenoic_acid, d_galactose, then the one-target cards (calcium_alpha_ketoglutarate, d_pantothenate, ...).
Limits of the rule: no card in the pool has a registered source row (all are checkpoint lines), so that preference did not discriminate; the "sources" counted are the card's own dossier pages, not papers, so the count measures dossier structure, not citation density.

## 2. Predictions (fixed before reading; `predictions_before_reading.md`) against what was found

| card | predicted | found |
|---|---|---|
| riboflavin | subject drift to flavin cofactors or culture medium | **not found** (subject is right); the real fault was a presupposition (FAD "normal") attached to WWOX |
| citicoline | tracer result told as uptake into WWOX-relevant myelin | **not found**; actual fault: "precursor" used in two senses |
| tocopheryl acetate | ester versus vitamin E confusion; trial stated without comparator | **found** (only one of the three trials used the titled ester; comparators and result direction absent) |
| levocarnitine | compartment confusion (plasma versus brain) | **partly**: the card keeps the compartments apart; the faults are missing direction of the ammonia result and "profiles" for statements that say "normal" |
| general | no PMID, no species; Decision box adds no reason; generic move-forward | **all confirmed** (no PMID/species/author in any of the four; Decision is one sentence without a reason; move-forward boxes are specific, not generic: that part was wrong) |

Counterexample to the "generator pattern" guess: none of the four had a clean claim with species and comparator given. Two explanations: E1 faithful compression, E2 compression past the source. Observable that separated them: species/system/comparator beside each claim. E1 held for riboflavin S1 and levocarnitine S2/S3; E2 for riboflavin question, tocopheryl S2.

## 3. Per card

Cold-read notes (before any dossier) are in `cold_read_notes.md`. Source depth: V = body read (held full text, a PDF fetched read-only to a private folder, or an XML held in `files/`); A = abstract only (stated). Concentrations and doses of any drug are not copied.

### 3.1 Riboflavin (tag Follow-up deferred; strand: cellular uptake and flavin-dependent mitochondrial enzymes)

| # | card sentence | number or claim; unit, species, comparator | source and verdict |
|---|---|---|---|
| R0 | Decision: "Parked for WWOX trial prioritization." | status | label of the register line; confirmed as the dossier's disposition; no reason given |
| R1 | "The RNA signal failed independent adult transfer" | transcripts of the riboflavin transporter SLC52A2, riboflavin kinase RFK, FAD synthase FLAD1: lower in human KO organoid and two juvenile mouse bulk tissues; in adult P47T mouse hippocampus (GSE215425, 5 WT vs 5 P47T libraries, sexes unevenly split 2F+3M vs 3F+2M) log2 CPM difference P47T minus WT: SLC52A2 +0.089, RFK +0.114, FLAD1 -0.132 | **Confirmed, independently recomputed** from the raw count file with my own code (`recompute_flavin_adult.py`, `LOG_recompute_flavin.txt`; file sha256 matches the dossier's check): same four values as `adult.tsv`; two of the three genes rose, not fell, in the adult. The juvenile TPM tables (GSE158681/2) use transcript names; **not recomputed**: the discovery side rests on the dossier. **No referent in the card**: which RNA, which tissue, which adult |
| R2 | "compound-specific neural rescue was limited even in the positive-control disorder" | motor neurons from iPSC of two people with SLC52A2 (riboflavin-transporter) variants; neurite length, bar means read off Fig. 6C of Niceforo et al. (PMC7927654) by the dossier: control about 145, patient lines 62 to 89 and 36 to 54 with riboflavin alone; closes about 32% and 17% of the gap; the antioxidant alone closes 38% and 17% | **Confirmed against the figure** (I viewed Fig. 6: riboflavin-treated bars stay significantly below control; digitisation agrees within a pixel or two). **But**: the authors' own text reads this as rescue ("RF and/or NAC produced an improvement"; calcium response "reaching Ctrl levels"), the calcium assay used an ionophore (not evoked activity), and the dossier's closure percentages are LEGEND's digitisation, which the card does not say. "Limited" is the program's reading, not the paper's. V |
| R3 | "Direct WWOX cofactor formation and neural recovery remain open." | absence | **Supported by the absence below**; "not found after: grep for flavin and riboflavin over `analysis/`, `registries/`, `research/` (md and tsv), 2026-12-05, outside the riboflavin folder; hits are precedents for other proteins and screening lists, none is a flavin or FAD measurement in a WWOX preparation (title-level scan, not every hit opened)". Dossier also notes the profiling service's metabolite set cannot be shown to have excluded flavins |
| R4 | move-forward: "...reveal a reversible bottleneck despite normal whole-cell FAD?" | "normal whole-cell FAD" | **Unsupported as worded for WWOX.** The only FAD measurement in the dossier is fibroblasts of one child with biallelic FLAD1 variants (Olsen et al., PMC4908180, Tables 2 and 3; V): whole-cell FAD 111.4 against control line means 111.7, 171.2, 105.8 (86% of their mean, "within the control range" in the authors' words), FAD synthesis rate 25% of control mean, mitochondrial FAD reduced. I recomputed 86% and 25% from the table. In WWOX no FAD was measured. The sentence is copied from the programme table question |

Verdict **DEPLOY AFTER THESE EXACT WORDING FIXES**:
1. R4 (factually unsupported): replace with "Can new cofactor synthesis and functional recovery reveal a reversible bottleneck even when the whole-cell FAD pool looks normal, as it did in a child with an FAD-synthase disorder?"
2. R1 (no referent): "In adult mouse hippocampus the lower RNA of the riboflavin transporter and the two enzymes that make FAD seen in mouse juvenile tissue and human organoid did not reproduce (two of the three rose)."
3. R2 (overstated as the paper's view): "In neurons from two people with a riboflavin-transporter disorder, riboflavin alone closed about a fifth to a third of the neurite-length gap (our reading of the figure); the paper reports a calcium response with an ionophore, not evoked activity."
Not a hold: none of the sentences reverses the reading (parked, WWOX cofactor formation open).

### 3.2 Citicoline (strand: phosphatidylcholine supply and developmental myelin)

| # | card sentence | claim; species, comparator | source and verdict |
|---|---|---|---|
| C0 | Decision "Parked for WWOX trial prioritization." | status | as the register label; no reason |
| C1 | "Mouse evidence supports remyelination in defined non-WWOX settings." | two mouse sources: (i) Skripuletz et al., Brain 2015, PMID 25524711 (cuprizone-fed mice, treated versus untreated, n=6 per group): more myelin (PLP) staining and mature oligodendrocytes after demyelination, but **only when given in the middle of the cuprizone period (three of five schedules); earlier or later schedules did nothing**; (ii) Chen et al. 2025, Fig. 7, conditional Slc44a1 knockout mice, 3-4 mice per panel | (i) **Confirmed** (V: I fetched the paper PDF read-only; abstract and Fig. 4 text read; also tested in an autoimmune demyelination model, n=6). (ii) Figure caption read from the held ZFIN page (caption level only; Chen body not held): "rescues the developmental myelination deficits"; the treated means rise but stay below control (dossier). So "remyelination" is exact only for (i); (ii) is a **developmental rescue in a mouse with a choline-transporter defect**, and the **timing dependence** of (i) is not stated. Wording unclear, not wrong |
| C2 | "Precursor proliferation can also raise myelin markers." | Skripuletz: the added myelin arose from more proliferating oligodendrocyte precursor cells and oligodendrocytes (A for the abstract line; V for Fig. 4/5 text: phosphatidylcholine itself did not raise proliferation, protein-kinase-C inhibitors blocked it) | **Confirmed, but ambiguous**: "precursor" here means oligodendrocyte precursor cells, while the strand and the move-forward box ("precursor availability") mean the lipid precursor supply. The two uses sit one paragraph apart |
| C3 | "A fixed cohort of mature WWOX cells with simultaneous flux, new sheaths and conduction would reopen the question." | reopen condition | **No source claim**; matches the dossier's reopening test. "fixed cohort" and "flux" are jargon for an outsider ("flux" of labelled lipid precursor). Dated note in `myelin.md` (ADV-298, 2026-11-28): no Wwox-deficient preparation has a conduction readout with a drug arm; consistent |
| C4 | silence on human data | the card links "Human clinical audit" yet says nothing about it | not a fault of fact; the fold hides the only clinical content (oral plasma choline/uridine in 12 adults; brain spectroscopy in older adults; an intravenous neonatal trial whose registry and paper name different primary outcomes) |

Verdict **DEPLOY AFTER THESE EXACT WORDING FIXES**:
1. C2: "More myelin can also come from more dividing oligodendrocyte precursor cells rather than from more lipid supply (cuprizone mouse)."
2. C1: "In mice, citicoline increased remyelination after cuprizone-induced demyelination, only when given in the middle of the cuprizone period, and improved myelin in a mouse with a choline-transporter defect; neither is a WWOX model."
3. C3: "Reopen if, in WWOX cells at a fixed number of mature oligodendrocytes, labelled-lipid synthesis, new sheaths and conduction all recover."

### 3.3 RRR-alpha-tocopheryl acetate (strand: nonenzymatic lipid oxidation)

| # | card sentence | claim; species, comparator | source and verdict |
|---|---|---|---|
| T0 | title "RRR-alpha-tocopheryl acetate"; Decision "Parked for an unselected WWOX trial." | | "unselected" = no preselection by genotype or oxidation state (dossier disposition); undefined for an outsider |
| T1 | "Small epilepsy trials differ by age, formulation and endpoint." | (a) Ogunmekan & Hwang 1989, PMID 2643513, 24 children, add-on, **D-alpha-tocopheryl acetate**: seizure reduction in 10 of 12 versus 0 of 12 on placebo; (b) Raju et al. 1994, PMID 8156959, 43 adults, crossover, **D-alpha-tocopherol (free)**: no significant difference from placebo (p > 0.1); (c) Mehvari et al. 2016, 65-66 adults randomised 33 versus 33, add-on, **"vitamin E", ester and stereoisomer unspecified**: EEG improved in 16/32 versus 4/33 | **Confirmed** (a, b at abstract level A; c body read V, held XML). Two faults of omission: **only trial (a) used the ester in the title**, so most "small epilepsy trials" are not trials of the titled compound; and **the result direction is not stated** (two positive, one null), which is the fact a clinician wants |
| T2 | "The adult study reports discrepant lipid-marker analyses" | Mehvari 2016: serum malondialdehyde (a thiobarbituric-acid lipid-peroxidation assay, no parent-lipid denominator): difference of changes between arms P = 0.07 in the text and Table 2, P = 0.003 for the "trend" in the Fig. 2 caption; baseline malondialdehyde was already **lower in the vitamin E arm** (P = 0.001) | **Confirmed** (V). "The adult study" is ambiguous among two adult trials and the adult-mouse paper the dossier also calls "the adult" study; "lipid-marker analyses" is jargon; the baseline imbalance is not mentioned |
| T3 | "the transport-deficient mouse separates spinal inflammatory RNA from detectable lipid injury" | Ranard et al., PMC7947595, **male** Ttpa-null (alpha-tocopherol transfer protein) mice, 40 weeks, 5-7 per group: spinal Tnf RNA up on the vitamin-E-deficient diet (P = 0.02) and normalised by natural or synthetic alpha-tocopherol diets; spinal 4-HNE (lipid peroxidation product) similar across diets; cerebellar 4-HNE non-significantly higher in deficient mice (P = 0.31) | **Confirmed** (V, held XML). The authors add that 10 months may be too young to see the 4-HNE change and an earlier study reported it at about 20 months, which the card omits. "transport-deficient" has no referent |

Verdict **DEPLOY AFTER THESE EXACT WORDING FIXES**:
1. T1: "Three small add-on epilepsy trials of vitamin E gave a positive result in 24 children (the only one using this acetate), no difference in 43 adults, and a positive EEG result in 65 adults (ester not stated)."
2. T2: "In the 65-adult trial the blood marker of lipid peroxidation changed by P = 0.07 in the table and P = 0.003 in the figure caption, and was already lower in the vitamin E group at the start."
3. T3: "In 10-month-old male mice lacking the alpha-tocopherol transfer protein, spinal inflammatory RNA rose on a vitamin-E-deficient diet and was normalised by alpha-tocopherol, while the spinal lipid-peroxidation marker did not differ (the authors note the mice may have been too young)."
4. T0: "Parked: no trial in children with WWOX loss unless a high-oxidation state is shown."
No hold: the card does not claim a benefit; it understates the evidence rather than overstating it.

### 3.4 Levocarnitine (strand: mitochondrial long-chain substrate use)

| # | card sentence | claim; species, comparator | source and verdict |
|---|---|---|---|
| L0 | Decision "Parked for trial prioritization." | | the only Decision without the word WWOX; no reason |
| L1 | "A randomized pediatric valproate study supports a short-term difference in ammonia." | Sidiartha et al., Mol Cell Biomed Sci 2021;5(1):18-21 (PubMed queries returned no record: "Sidiartha carnitine valproate ammonia children" and "carnitine valproate ammonia children randomized placebo", 2026-12-05, zero hits; PDF fetched read-only from the dossier's link, 4 pages, body read V): double-blind placebo-controlled, children aged 1-18 on valproate for more than 6 months, 38 randomised (19 per arm), 3 lost per arm, **32 analysed**; one end-of-study ammonia value: about 45% lower mean with carnitine, 95% interval of the difference not reaching zero, p = 0.007; no baseline ammonia | **Confirmed against the paper.** Faults: **direction missing** ("a difference"), the drug under test **not named** (a reader takes valproate as the tested drug), single time point and no baseline unstated. Also an internal unit inconsistency in the paper: abstract and table give different mass-per-volume units for the ammonia values (the card quotes none) |
| L2 | "CNS substrate-specific functional rescue in WWOX remains unmeasured." | absence | **Supported by the absence below**; "not found after: title-level scan for carnitine over `analysis/`, `registries/`, `research/` outside the two carnitine dossiers, 2026-12-05: 12 files named it; a text grep of the intervention map, the therapeutic-hypotheses ledger and the resilience-node note for levocarnitine, L-carnitine or carnitine supplement returned no line; the other nine files not opened". A second reader would be needed if a decision rested on it |
| L3 | "Three reported WWOX profiles ... constrain how peripheral measures can be interpreted" | Shaukat et al. 2018 (PMID 30361190, held full text V): in two WWOX children the investigations "normal" list includes acylcarnitine; Serce Pehlevan et al. (PMC13378201, body read V): third child, "acylcarnitine profile ... revealed no abnormalities" | **Confirmed in substance, overstated in word**: they are three statements "normal" inside lists of investigations, **no values, no timing relative to valproate** (the dossier says so), so "profiles" suggests data that do not exist |
| L4 | "and a CNS-specific control" | pan-brain Cpt2 conditional knockout mouse (PMC7189099): long-chain acylcarnitines accumulate in brain | **Abstract only (A)**: the body is not retrievable here (NCBI efetch returned an abstract-level record, Europe PMC 500), so the dossier's blood claims (free carnitine and acetylcarnitine down, circulating long-chain species not mirroring brain) are **not re-opened**. The dossier itself records a four-hour-fast versus "fed" mismatch between legend and text |

Verdict **DEPLOY AFTER THESE EXACT WORDING FIXES**:
1. L1: "In a placebo-controlled trial in 32 children on long-term valproate, those given oral carnitine had lower blood ammonia at one end-of-study measurement (no baseline)."
2. L3: "Three published WWOX case descriptions list a normal acylcarnitine screen without values, and a brain-only Cpt2 knockout mouse shows that blood and brain long-chain species need not agree."
3. L0: add "WWOX" for consistency: "Parked for WWOX trial prioritization."
No hold.

## 4. Pattern (step 5)

| shared feature | evidence | generator or register? |
|---|---|---|
| the visible paragraph equals the register checkpoint line | `grep` of the four sentences: README lines 642, 688, 690, 696; the generator takes the text before the first link as the paragraph | **register-level**: the lead sentence is written once for the dossier reader and then shown alone |
| results named by role, not by measurement | "the adult study", "the RNA signal", "three reported profiles", "the transport-deficient mouse" | register wording |
| no PMID, species or author in any visible box; the fold holds repository pages only | 0 PMIDs in every row of `LOG_rank_pool.txt` | register plus design: a card cannot be traced without opening the repo |
| Decision phrased three ways | "WWOX trial prioritization" (2), "an unselected WWOX trial", "trial prioritization" | the Decision box is generated from the register label (ADV-539), so the variation is the label's |
| a number carried in the move-forward box without its source | riboflavin "normal whole-cell FAD" is the programme-table question verbatim | register |

Against ADV-536's two causes: the fused link label and the pending-card working-log text were generator faults and are **not** present here (labels read cleanly in all 15 links; none of the four is a pending card). The "misdescribes its subject" fault of ADV-536 is **not** present. What matches is the broader class ADV-536 flagged: a card that cannot be checked by a reader. Proportion: 4 of 4 need a wording fix, 1 of 4 has a factually unsupported phrase, 0 of 4 are holds.
Possible repair (not done; no edit allowed): a one-line "Source:" showing first author, year and PMID per sentence from the dossier's own links, or an edit of the four register lines; both are for ADV to decide.

## 5. Length (step 6)

Unit: **characters of the "What the analysis found" paragraph** (ADV-531 median 262.5 over 166 cards).

| card | characters | words | against 262.5 |
|---|---|---|---|
| riboflavin | 196 | 26 | below |
| citicoline | 236 | 33 | below |
| tocopheryl acetate | 218 | 28 | below |
| levocarnitine | 262 | 34 | at the median |

The fixes above lengthen each paragraph by roughly 15 to 30 words, so the cards would sit near or above the median. **One least-loss claim to move out of each paragraph into the fold**: the last sentence of riboflavin ("remain open") and of levocarnitine ("remains unmeasured") duplicate the move-forward box; for citicoline the reopen sentence duplicates it; for tocopheryl acetate the transfer-protein mouse sentence can go to the fold as the card's second-order result. Referents should be added before anything else is trimmed.

## 6. Retrieval and negatives (dated 2026-12-05)

| item | route and depth |
|---|---|
| Olsen (PMC4908180), Niceforo (PMC7927654 + Fig. 6 image), Mehvari, Ranard, Shaukat, Chen Fig. 7 caption | held files read as body (Chen: caption only) |
| Skripuletz 2015 (PMID 25524711), Sidiartha 2021, Serce Pehlevan | body read from a read-only fetch of the dossier's own link or Europe PMC XML into a private job folder (no 403 or challenge met) |
| Ogunmekan 1989 (2643513), Raju 1994 (8156959) | PubMed abstract record (abstract only) |
| Cpt2 mouse (PMC7189099) | abstract only; body route failed (publisher bars XML; Europe PMC 500) |
| negatives | R3, L2: scope and strings as stated in the tables; not-held checks: PMC and PMID resolved for every paper above before any "not held"; Sidiartha has no PubMed record (two queries, zero hits) but is held as a PDF |
| not done | juvenile TPM recompute for the riboflavin discovery side; Chen 2025 body (only the ZFIN figure pages are held); citicoline neonatal-trial and brain-spectroscopy claims (human.md, not behind any card sentence) |

No dose, regimen or drug concentration is copied anywhere in this folder; the dossier figures read were described, not carried. No private table was quoted. No card, register, generator or link was edited.
