# ADV-548 — fifth cold audit of six unread live cards (result)

Window: SCI, one bounded increment, 2026-12-05, own worktree `sci-adv548` (main merged at 0163f0d21). No delegate, no web-fetch helper, no card, register, generator or link edited, no mandate bound. No dose, regimen or concentration of any drug is written here (figures read in papers are described, not copied; one plasma figure printed on a live card is redacted, see 4.6). Predictions were fixed first in [`predictions_before_reading.md`](predictions_before_reading.md), the cards were read cold in [`cold_read_notes.md`](cold_read_notes.md), and only then were register cells, dossiers and primary sources opened.

Cost (`session_model_census.py --json --dir <own project folder>`, measured at 81 turns before landing): model claude-sonnet-5-5 on all 81 turns, effort high, no mid-run model change, no delegate; birth context 32,311, peak context 215,809, mean context 115,747; cache read 9,170,301 tokens, cache creation 205,103, output 83,202.

## 0. What was read

| Item | Value |
|---|---|
| Build read | `repurposing_shareable_package.py --pages-out` from main 0163f0d21; section `compound-analyses` sha256 `6c4065d1dd8653c2c2eda43c9798bd4fc426e251507447b49eb67493d1dd22ff`, 242 cards (`LOG_extract_cards.txt`) |
| Live page | https://marinomassimo-dot.github.io/legend-development/ fetched 2026-12-05 (HTTP 200); section sha256 `6774570bebf3...` differs from the build (other cards moved after the deploy), but the six cards are **byte-identical** live and in the build |
| Decision box | none of the six carries one (only deferred-decision cards do); the cards show tag, title, strand, two facts, permalink and a closed detail block |
| Bodied primary text opened (Europe PMC XML, NCBI efetch XML or the article page) | 25258696 (Kim 2014), 35740082 (Vujacic-Mirski 2022), 36251090 (Hung 2022, only the sentence on plasma vs brain BH4), 31063129 (Dimas 2019), 33596332 (Taraschenko 2021), 28724747 (Semple 2017, article page body), 34258226 (Tran 2021, main text), 40804080 (Sabir 2025), 38418090 (Schmidt 2024), 37594553 (Hardt 2023, main text) |
| Abstract only | 11325350 (Madeja 2001, abstract printed through efetch) |
| Not retrievable at body level | 25213568 (Arning and Bottiglieri CSF chapter: Europe PMC XML returned an error); every supplementary table or figure (Hardt Table S2, Tran Fig. S1A and Table S2, Schmidt Supplemental Data 1) |
| Challenge page (a result, route stopped) | `pmc.ncbi.nlm.nih.gov/articles/PMC7732241/` and `/PMC8536397/` returned a "Checking your browser - reCAPTCHA" page; I did not retry; 33596332 was read through the Europe PMC/NCBI XML route instead |
| Repository's own derived tables used only to check own-analysis clauses | `metformin/wwox_ampk_nuclear_coverage.tsv` (one added calculation, `psenen_exact.py`), `n_acetylneuraminic_acid/pediatric_plasma_digitization.tsv` (read, not copied) |
| GEO | GSE158684 series record: mouse, "hippocampal nuclei isolated from S-Control (3182 nuclei) and S-KO (2920 nuclei)", one ctrl and one ko matrix |

## 1. Selection (rule applied, how, runner-ups)

**(a) Exclusion by content, as in ADV-544.** `exclusion_scan.py` (same tiers, LOG and script files ignored, ADV-544/545/546 now scanned) and `rank_all.py` over the 242 slugs give, before any reading, the table of distinct link targets in each card's register cell. A slug is excluded when an ADV-4xx/5xx result or folder shows its card was cold-read blind or repaired (ADV-466 seven reviewed-delta cards; ADV-495/499/510 pridopidine, fenfluramine; ADV-500/505 stiripentol, fingolimod, relutrigine; ADV-526 soticlestat and three more; ADV-529 tiagabine, lacosamide, rufinamide; ADV-536 four; ADV-537 ten; ADV-538 four; ADV-541/542 riboflavin, citicoline, tocopheryl acetate, levocarnitine; ADV-544 six; ADV-545 six; ADV-546 two leaks and six cards). Kept as never read: a mention in a list, scan row, census or runner-up line, a round-claim content read that edited nothing, mass generator or wording changes (ADV-515, 520, 539). **This is a judgement and it widens the pool:** the literal slug grep (LOG and script files ignored) leaves 21 never-mentioned cards (`LOG_exclusion_scan.txt`). On that literal reading the six would be baclofen, phosphopantetheine, sodium selenite, uridine triacetate, cannabidiol and ubiquinol (one register link each except baclofen). The verdicts below do not depend on the choice; if the host wants the literal six, they are the next increment.

**(b)** The ADV-537 ten, ADV-536 four, ADV-538 four, ADV-541 four, ADV-544 six, tideglusib, the ADV-545 six and taurine are excluded.

**Rank.** Distinct link targets in the register cell (counts printed before reading), tie-break fixed in ADV-544: more rendered links, then more card words. No never-read card has more than **2** distinct targets in its cell (every card with 3 or 4 was read or repaired already: riboflavin, brivaracetam, citicoline, l-leucine, creatine, ergothioneine, pridopidine, DCA, topiramate, soticlestat). The chosen six, all in the "Targeted comparison" group with a checkpoint line, all 2 targets, 3 rendered links, in rank order by words:

| card | targets in cell | PMIDs in cell | rendered links | card words | prior involvement found by content |
|---|---:|---:|---:|---:|---|
| sapropterin | 2 | 0 | 3 | 128 | ADV-520 wording list and ADV-544's runner-up list only |
| metformin | 2 | 0 | 3 | 123 | round-claim content reads (ADV-473/478, nothing integrated), ADV-520, ADV-544 runner-up |
| anakinra | 2 | 0 | 3 | 120 | ADV-520, ADV-544 runner-up |
| RT001 | 2 | 0 | 3 | 119 | ADV-520, ADV-544 runner-up |
| sultiame | 2 | 0 | 3 | 118 | ADV-520, ADV-544 runner-up |
| free N-acetylneuraminic acid | 2 | 0 | 3 | 112 | ADV-520 |

**Runner-ups in order:** ribitol (109 words), acetylcysteine (99), ambroxol (96), cenobamate (90), acetazolamide (83), d-BHB (83), triheptanoin (81). **Finding about the rule:** the register cell of every selected card holds **zero** PMIDs and exactly two links, both to the programme's own dossier pages; "distinct sources in the register cell" therefore counts dossier pages, not literature, and a card with more of them is not better supported. All six cards cite no PMID, DOI or dataset identifier anywhere in their visible text.

## 2. Predictions scored (`predictions_before_reading.md`)

| Card | Predicted | Found | Score |
|---|---|---|---|
| sapropterin | "no referent" mechanism sentence; no BH4 source in WWOX tissue (E2 then E1) | no source mismatch: both sentences are the dossier's own calculations (adult-mouse anchor, assumed tissue mass, assumed BH4:BH2 ratio); the unexplained terms are the fault | partly hit (referent missing), E2 refuted |
| metformin | overstated claim from another model | hit twice: direction claim on one pool per genotype, and the FASN sentence generalised from one tissue | hit |
| anakinra | comparator problem, source in another syndrome | both sentences confirmed against their papers; only the identifiers are missing | refuted |
| RT001 | identity confusion | identity right (strand says 11,11-dideuterated ethyl linoleate); one sentence rests on a supplement I could not open | refuted / unresolved |
| sultiame | chloride sentence with no referent | no chloride sentence; instead a bath-reachability calculation and an absence sentence with no search record | partly hit |
| sialic-acid card | glycosylation argument without source | hit: the NCAM half of the donor sentence is not in its source; the exposure figure is digitised | hit |

Generic: (i) comparator undefined on at least one card: **hit** (metformin "assigned neuronal pools", sultiame "adult transfer scenarios"). (ii) no internal working-log text: **hit**. (iii) no fused link label: **hit**. (iv) 1 to 2 of six with an unsupported clause, 0 to 1 HOLD: **hit** (2 of six; 0 HOLD). (v) found paragraph under the ADV-531 median on at least four of six: **refuted** (5 of 6 above it). (vi) at least one card cites no PMID in its first block: **hit, to the maximum** (six of six).

## 3. Per-card audit (sentence level for "What the analysis found"; first sentence of each is the disposition, not a claim)

Verdict labels: confirmed · confirmed as the dossier's own calculation · overstated · not in source · unverified (source body or supplement not opened) · no search record. Replicate unit and species are given beside each claim. "Unclear" is kept apart from "wrong".

### 3.1 Sapropterin dihydrochloride — DEPLOY AS IS

| # | Card sentence | What it rests on (unit, species, comparator) | Verdict |
|---|---|---|---|
| S2 | "The low hippocampal planning scenario is below the published electrochemical BH4 quantification limit" | a calculation: the hippocampal BH4 value of adult male ICR mice (PMID 25258696, Table 4, mean ± SEM; n per region not stated in the table) times an **assumed** tens of milligrams of tissue (from a P15 C57BL/6 volume plot, not read here), compared with the on-column quantification limit of a rat-tissue electrochemical method (PMID 35740082, Table 1, "Limit of quantification, peak height and quantity of material (S/N = 10)", BH4 row). Arithmetic reproduced: the total BH4 in tens of milligrams of that tissue is below that on-column limit (figures not copied here) | confirmed as the dossier's calculation; not a measurement in a juvenile WWOX sample; the card does not say so beyond "planning" |
| S3 | "the more sensitive LC–MS/MS comparison can become limited by BH2 dilution and handling oxidation" | the dossier's grid: assumed BH4:BH2 molar ratio of 10, an extra fivefold dilution, full recovery, compared with the lowest calibration point of a CSF method (PMID 25213568, body not retrievable). The same grid's row built on the whole-brain anchor of PMID 36251090 stays above that point by about tenfold | confirmed as a conditional model result; method figures unverified at source (chapter body not opened) |

Unclear to an outsider, not wrong: "planning scenario", "paired matrix recovery", "BH2", "known P17 input". Optional KIND A (only if ADV wants the sentence self-standing): "A calculated tens-of-milligrams mouse hippocampus at the adult ICR-mouse BH4 level (PMID 25258696, Table 4) holds less BH4 than the on-column quantification limit of the electrochemical method (PMID 35740082, Table 1)". Given ADV-545's finding that most repair faults were introduced by repairs, I recommend leaving the card.

### 3.2 Metformin hydrochloride — DEPLOY AFTER THESE EXACT WORDING FIXES

| # | Card sentence | What it rests on | Verdict |
|---|---|---|---|
| S2 | "PSENEN RNA falls in the assigned neuronal pools and rises in OPC assignments." | GSE158684, mouse P17 hippocampus, neuron-specific Wwox knockout vs control, **one pooled nuclei sample per genotype** (GEO record: 3182 vs 2920 nuclei). Gene UMIs ctrl vs ko: excitatory 157 vs 109, inhibitory 27 vs 20, OPC 14 vs 31 (repository table, ratios match the dossier's CPM). A counting-noise exact test on those counts gives p = 0.15, 0.19 and 0.19 (`psenen_exact.py`, counting noise only; no animal-level variance can be estimated from one pool) | **overstated**: the directions are the arithmetic of the table but none separates from sampling noise, there is no replicate, and the dossier's own line says "Neither an OPC PEN2 deficit nor an across-lineage ACACA deficit is established" and "Treat deficits as compartment-specific hypotheses" |
| S3a | "The developmental reference detects ACC1 Ser79" | Hardt 2023 (PMID 37594553), mouse neurosphere-to-oligosphere culture from P0/P1 cortex, phosphoproteomics; the site is in Table S2 only | unverified: main text has no mention of ACC1 or Ser79; supplement not opened; the preparation is an in vitro differentiation, not developing white matter in vivo |
| S3b | "…and the FASN control distinguishes first ensheathment from existing sheath thickness." | Dimas 2019 (PMID 31063129), oligodendrocyte-lineage Fasn conditional knockout mice, n = 3 per arm. P14 **optic nerve**: unwrapped axons "84.08 ± 0.33% in mutants vs. 75.68 ± 0.77% in controls" (Fig. 3—fig. suppl. 2a,b, p = 0.0006) and g-ratio p = 0.4162 (suppl. 2c). In the same paper the P14 **spinal cord** shows both more unwrapped axons and thinner myelin ("overall hypomyelination", Fig. 3c, p = 0.0025) | **overstated**: right for the optic nerve at P14, opposite in the spinal cord of the same paper; "FASN control" is a genetic knockout from another laboratory, not a control of this programme |

**Fixes (exact).**
- S2, KIND A: replace the sentence with "In one pooled nuclei sample per genotype (GSE158684; P17 mouse hippocampus, neuron-specific Wwox knockout), PSENEN gene UMIs are lower in the excitatory and inhibitory assignments (157 vs 109 and 27 vs 20) and higher in the OPC assignment (14 vs 31); there is no replicate pool." Quoted passage: dossier `native_targets_and_disposition_20261127.md` row 1, "Two nuclear pools, one per genotype … based on 14 and 31 gene UMIs". KIND B alternative: delete the sentence and move it to the dated note.
- S3b, KIND A: replace with "In oligodendrocyte-lineage Fasn knockout mice (PMID 31063129), the P14 optic nerve had more unwrapped axons (84.08% vs 75.68%, n = 3 per arm) without a g-ratio difference (p = 0.42), whereas the P14 spinal cord also had thinner myelin (p = 0.0025)." Quoted: "P14 optic nerves of mutant mice displayed a higher percentage of axons not-yet encased by myelin compared to controls (84.08 ± 0.33% in mutants vs. 75.68 ± 0.77% in controls)". KIND B alternative: delete the FASN clause.
- S3a: no fix proposed (unverified, not wrong). If kept, add the identifier in a later round only after the supplement is opened.

### 3.3 Anakinra — DEPLOY AS IS

| # | Card sentence | What it rests on | Verdict |
|---|---|---|---|
| S2 | "The anti-NMDAR 60% EEG signal compares treated mice with their own baseline." | Taraschenko 2021 (PMID 33596332), C57BL/6 mice given patient anti-NMDAR IgG, mouse = unit: "anakinra reduced the number of seizures by 60% compared to the corresponding baseline counts in anakinra-treated mice (p = 0.02; … two-way ANOVA, Fig. 2A)" | confirmed; unclear to an outsider ("60% of what": daily seizure counts) |
| S3 | "Early anakinra after juvenile cortical injury did not detectably reduce late spontaneous EEG events." | Semple 2017 (PMID 28724747), male mice, controlled cortical impact at P21, acute treatment, 7-day video-EEG at 4 to 5 months; Fig. 6 legend: "A high incidence of spontaneous seizures … was not affected by acute rIL-1Ra treatment", and the discussion: "nonsignificant trend toward a reduced seizure frequency" | confirmed |

No fix needed. Identifiers are absent (unclear, not wrong); optional KIND A: add "(PMID 33596332)" and "(PMID 28724747)" inside the two sentences.

### 3.4 RT001 — DEPLOY AS IS

| # | Card sentence | What it rests on | Verdict |
|---|---|---|---|
| S2 | "Wild-type age shifts differ by intact PE species." | Schmidt 2024 (PMID 38418090), WT CD-1 mouse brain hemispheres, P2 vs P21, five specimens per age, mol% from Supplemental Data 1: the dossier table gives P21/P2 of 0.96 for one PE species and 2.88 for another | unverified: the species-level values are only in the supplement (not opened); the main text confirms only that the neural lipotype is built up over development, class by class |
| S3 | "Low D1 recovery can overlap blank under the idealized nominal isotope correction." | the dossier's replay (`replay_intact_pe.py`): with assumed ±1% peak-area perturbations a low D1 input returns an interval that includes zero and a blank returns an apparent D1 share. Spot check by hand with textbook natural abundances: the M+1/M+2 shares of the three-bin envelope for the stated formula come out within about 0.3 points of the dossier's 29.8% / 8.3% | confirmed as the dossier's own calculation, assumptions stated there ("do not establish real detection limits") |

No fix. S3 is a simulation, not a literature result; optional KIND A: prefix "In the dossier's isotope model,".

### 3.5 Sultiame — DEPLOY AS IS (one absence sentence flagged)

| # | Card sentence | What it rests on | Verdict |
|---|---|---|---|
| S2 | "A low nominal sodium-current bath might be reachable under some adult transfer scenarios." | Madeja 2001 (PMID 11325350, abstract only): acutely isolated guinea-pig hippocampal neurons, whole-cell, sodium current reduced by 13 to 25% over the stated nominal bath range. The dossier compares that range with **total** adult plasma values and an **assumed** free fraction of 0.71: required free brain-to-plasma ratios 0.15 to 0.75 (arithmetic reproduced); "neither measured transfer coefficients nor minimum effective concentrations" | confirmed as hedged arithmetic; the card does not say "guinea pig", "total plasma" or "assumed"; recording buffer and pH controls are unverified (dossier says no open full text) |
| S3 | "Free pediatric brain concentrations and an exposure-matched WWOX response are unknown." | an absence statement; the dossier states it as a limit (`disposition_20261126.md`) | **no search record**: no query, corpus or date in the card or in the files read for it (Three checks, clause 3); cannot be confirmed or refuted from the card |

No fix proposed; flag for ADV: S3 should carry "not found after: strings, corpus, date" when the card is next touched, and the search must be done, not asserted.

### 3.6 Free N-acetylneuraminic acid — DEPLOY AFTER THESE EXACT WORDING FIXES

| # | Card sentence | What it rests on | Verdict |
|---|---|---|---|
| S2 | "A comparison across donors shows why mature ganglioside and NCAM-associated chemistry must be measured separately from GM3 and the free parent." | the dossier's donor-line reanalysis of Sabir 2025 (PMID 40804080): iPSC-derived neural cells from **two** individuals with SLC17A5-deficient free sialic acid storage disease and **two** healthy donors; free Neu5Ac elevated in the affected lines; GM3 and downstream-ganglioside ratios per line overlap between groups (e.g. cortical neurons) ; "descriptive … not a statistical test". The body of PMID 40804080 mentions NCAM and polysialic acid only in its reference list | **partly not in source**: the gangliosides half is the dossier's descriptive reading of 2 vs 2 lines; the "NCAM-associated chemistry" half has no measurement in that study ("donors" also means cell-line donors, not sialyl donors) |
| S3 | "The two NANS-deficient siblings' sampled plasma maxima around [a micromolar plasma figure, redacted] leave oral CNS exposure and a WWOX-specific deficit unresolved." | Tran 2021 (PMID 34258226): two siblings aged 7 and 4 years, no control group, oral free Neu5Ac for three days. The main text prints only: "Oral administration of free NeuNAc increased plasma free NeuNAc over 2 h after supplementation and decreased rapidly within the same day (Day 1; Fig. S1 A)". The card's figure is the dossier's **digitisation of a supplementary panel** (`pediatric_plasma_digitization.tsv`), written with "≈" there and without it on the card | **not in source as printed** (digitised, supplement not opened); also an exposure-type figure of the compound itself on a public card (see 4.6) |

**Fixes (exact).**
- S2, KIND A: replace with "In iPSC-derived neural cells from two individuals with SLC17A5-deficient free sialic acid storage disease and two healthy donors (PMID 40804080), free Neu5Ac was higher in the affected lines while GM3 and downstream-ganglioside ratios overlapped between the groups, so GM3 or the free parent alone does not report mature ganglioside product." KIND B alternative (smaller): delete "and NCAM-associated" only.
- S3, KIND A: replace with "In two children with NANS deficiency, plasma free Neu5Ac rose within 2 h of an oral dose and fell again within the same day (PMID 34258226, Fig. S1A), which leaves oral CNS exposure and a WWOX-specific deficit unresolved." Quoted passage above. KIND B alternative: delete the figure clause and keep "oral CNS exposure and a WWOX-specific deficit remain unresolved".

## 4. PATTERN: do the six share a cause, and is it the ADV-536 one?

1. **No generator fault of the ADV-536 kind.** No fused link label, no internal working-log text on any of the six (`cards_as_rendered.txt`); those two causes were repaired and hold.
2. **Register-level cause, shared by 5 of 6: the "found" sentences are the programme's own calculations or re-analyses, written without subject, species, unit or identifier.** Sapropterin S2/S3, RT001 S3, sultiame S2, metformin S2 and S3(FASN) and sialic-acid S2 are dossier calculations or reanalyses of public tables placed in the "What the analysis found" slot; only anakinra's two sentences state a literature finding with a comparator. The sentences are clipped from the dossier's "Disposition" paragraph, where the referent sits in the paragraph above, and the register cell then carries no identifier. This differs from ADV-536 (a generator fault) and matches ADV-538/545 (referent lost between dossier and card). It is why the audit found "unclear" far more often than "wrong".
3. **Wrong or overstated claims are source-level, rare and concentrated:** 4 of the 12 finding sentences (metformin S2 and S3, sialic-acid S2 and S3), in 2 of the 6 cards (33%), none HOLD; 6 of the 12 confirmed as written; 1 sentence unverified at supplement level (RT001 S2) plus one unverified clause inside a faulty sentence (metformin S3a, ACC1 Ser79); 1 absence sentence with no search record (sultiame S3). The two faulty cards each stitched a statement from a different tissue or study onto the card's subject (FASN optic nerve for spinal cord; a ganglioside reanalysis for NCAM).
4. **Generator fallback, one card:** the sialic-acid card shows a question where the others show a reopening condition, and has no "Research question" paragraph. Cause: `repurposing_compound_analyses.py` line 233 (`next_step or card["question"]`) and line 246, triggered because its register line has no "Reopen" sentence (the line begins "…parked for pediatric WWOX trial priority"). Same fallback gives **61 of 242 cards (25%)** a forward block that ends with a question mark (slugs in `LOG_forward_question.txt`). Not an error of fact; a consistent-reading fault.
5. **Dose-line item for ADV:** `figure_scan.py` finds a unit-bearing figure (concentration or amount type; digits never printed in the log) in the visible text of **42 of 242** cards (`LOG_figure_scan.txt`). ADV-476's scan classes concentration-type figures as "counted, not removed" and ADV-546 removed one on the DMF card; the sialic-acid plasma figure is the only one among these six and is also a digitised value, so I propose its removal under S3 above. Whether the other 41 follow the ADV-476 or ADV-546 line is ADV's decision, not made here.
6. **The ranking rule degenerates** (see 1): distinct register links count dossier pages. A rule that counts distinct **cited primary sources** would need the cell to carry identifiers; at present no cell does.

Match with ADV-536: it found one misdescribed subject, one factual-wording fault and two generator causes in four cards; here: no misdescribed subject, two source-level overstatements, one generator fallback, one register-level cause. ADV-545's "13 of 16 faults introduced by repairs" does not apply: none of these six was repaired (they carry the 2026-11-26/27 first-round wording), and they show faults of their own.

## 5. Length (unit: words, characters in brackets)

Medians on the current build, 242 cards: card 120 words, first block 67, found paragraph 30 words (216.5 characters) over all cards and 40.5 words (283 characters) over the cards that have one, detail block 34 (`LOG_length_stats_all.txt`). The ADV-531 median of 262.5 characters is not reproduced on this build for all cards (216.5), only for cards with a found paragraph (283).

| card | card words | first block | found words (chars) | detail | least-loss claim to move |
|---|---:|---:|---:|---:|---|
| sapropterin | 128 | 70 | 43 (306) | 43 | the duplicated "no pediatric WWOX trial priority is assigned now" sentence (it is the card's disposition, also in the title block's tag) |
| metformin | 123 | 68 | 44 (317) | 42 | the ACC1 Ser79 clause S3a (unverified, not a finding) |
| anakinra | 120 | 72 | 41 (277) | 34 | none; already minimal |
| RT001 | 119 | 63 | 35 (233) | 42 | none; the only card below the ADV-531 median |
| sultiame | 118 | 68 | 40 (276) | 37 | "and it is retained as a mechanistic comparator" (repeats the strand) |
| sialic-acid card | 112 | 87 | 55 (377) | 11 | "Retained as a tracer and mechanistic comparator." (repeats the strand and the disposition) |

The sialic-acid card has the longest first block (87 words) and the shortest detail block (11 words: no research-question paragraph, see 4.4).

## 6. Validation rule

- **Decision named:** which of six never-read live cards need a repair round or a hold, and whether a systematic pattern shows.
- **Minimum useful result (met):** metformin and the sialic-acid card need wording repairs of four exact sentences (metformin S2 and S3b, sialic-acid S2 and S3); the other four may deploy as is; no HOLD; the pattern is register-level (own calculations clipped without referent, identifier-free cells), not the ADV-536 generator pair.
- **GO action:** repair round for metformin S2/S3b and sialic-acid S2/S3 using the KIND A or KIND B text above (verify each repaired sentence again against its source: ADV-545 showed repairs introduce faults); decide the 41 other unit-bearing figures; add "not found after" strings to sultiame S3 when searched; consider a register cell that carries one primary-source identifier per finding sentence.
- **NO-GO consequence:** the two cards keep a direction claim on one pool per genotype, a tissue-specific FASN reading stated generally, an NCAM statement without a measurement, and a digitised plasma figure on a public page.
- **Inconclusive use:** the three unverified items (metformin S3a, RT001 S2, sultiame S3) stay out of any claim about these cards until the supplements are opened or a search is recorded; the literal-rule six (section 1) are the next unread set.

## Files in this folder

`predictions_before_reading.md`, `cold_read_notes.md`, `cards_as_rendered.txt` (plasma figure redacted), `LOG_extract_cards.txt`, `LOG_exclusion_scan.txt`, `LOG_rank_all.txt`, `LOG_length_stats_all.txt`, `LOG_psenen_exact.txt`, `LOG_figure_scan.txt`, `exclude.json`, scripts `extract_cards.py`, `render_text.py`, `exclusion_scan.py`, `rank_all.py`, `length_stats.py`, `kwic.py`, `pmc_grep.py`, `html_grep.py`, `psenen_exact.py`, `figure_scan.py`.
