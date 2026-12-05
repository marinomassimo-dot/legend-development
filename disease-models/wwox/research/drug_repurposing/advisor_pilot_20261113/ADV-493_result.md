# ADV-493 result · repair of the seven rendered cards (baricitinib, creatine, radiprodil, ov329, calcitriol, amlexanox, BTX-A51)

Date 2026-12-05. Window: SCI, own worktree `worktree-sci-adv493`, no mandate bound, no delegate, SCI_CODEX not contacted. Research use only; not medical advice. No dose, regimen, per-body-weight amount, concentration or exposure figure is added anywhere; figures the cards already printed stay with their depth and limit.

| Header | |
|---|---|
| Outcome | **checked** the 35 REPAIR items of ADV-489 against primary or held sources; **confirmed** that no printed measured value fails; **changed** the seven cards (register paragraph and row text in `continuous_compounds/README.md` only; no other card or row, no generator change, no delta note edited). Of the 35 items: **28 settled from open sources and written on the card** (two of them carry a plain-words NOT SETTLED marker: B3 direction against wild type, R2 Banke values), **6 partly done** (readability items: B6, C7, R5, O4, Ca4, A4), **1 left as ADV-489 advised** (R6, no change). |
| Cost | `session_model_census.py --json --dir <own project folder>` at the time of writing: 1 transcript, 93 turns, model `claude-sonnet-5-5` only, effort `high`, birth context 32,415, peak context 201,047, cache_read about 11.76 M, output about 56.5k tokens. Final figure in the message to ADV. No delegate. |
| Routes recorded (a result, route stopped) | Banke 2026 (PMC12677382): no body in efetch and the PMC page returned a reCAPTCHA page (ADV-489, 2026-12-05); this window made **one** request to the Europe PMC REST full-text route, HTTP 500, not repeated. Han 2022 (PMID 35110392): the PMC record is a stub without body and the DOI redirect opened a publisher redirect page with a text-and-data-mining reservation; not pursued, so Han stays at ADV-489's same-day reading. Xuan et al. (calcitriol tissue assay): two PubMed queries (2026-12-05: "Xuan calcitriol human brain tissue postmortem LC-MS/MS"; "1,25-dihydroxyvitamin D brain regions postmortem Xuan[Author]") returned 0 hits; the meaning is restored at dossier depth. No refusal by a classifier or safeguard occurred. |
| Build and checks | Base: landed `main` `0c80b01ab` (includes ADV-492's rows; an earlier base `7479eda5b` gave section `c5a5e70e…` and the same seven changed cards). **Base section SHA-256 `6e533eede496364bcbfa4cc6dc6049cbdeaf35db9e33dc5fa914578aa1be1647`, 242 cards.** **New section SHA-256 `463228732e73693b829e09393c82c10ff0e08d47816af257ca476a078cfd251d` (461,492 bytes; base 455,681), 242 cards**, after merging that main into this branch (one conflict in the register: ADV-492's ganaxolone, tideglusib and lithium rows kept, my calcitriol, amlexanox and BTX-A51 rows kept). `ADV-464/section_check.py base new`: added none, removed none, **changed exactly the seven: amlexanox, baricitinib, btx_a51, calcitriol, creatine, ov329, radiprodil.** `ADV-476/dose_scan.py <pages-out> --reviewed reviewed_nondosing.txt`: 0 unreviewed dosing hits, 5 reviewed non-dosing hits, 42 files. `ADV-493/check_no_new_figures.py` (unit-bearing figures in the seven cards, base against new): none added except baricitinib's one existing CSF value re-rounded (below). `repurposing_view.py check`: both views current. Logs in `ADV-493/`. **Nothing is claimed live.** |

## Predictions against result (`ADV-493/PREDICTIONS_before_edit.md`, written before any source was reopened)

| Prediction | Result |
|---|---|
| P1: 31 of 35 settle from open sources (29 to 33); NOT SETTLED expected for Banke, Merege-Filho "26" and the Repudi direction | **28 settled, 6 partial, 1 unchanged.** Under-shot by three because six readability items were only partly done (no structural split of long blocks: that needs a generator change, outside this assignment). NOT SETTLED on the card: Banke 45%, 82%, their errors and oocyte numbers (R2) and the Wwox-null versus wild-type direction (B3). Merege-Filho "26 selected" and "water-referenced" could not be verified at primary and were **removed** rather than marked (C1). |
| P2: no repair changes a printed measured value; precision changes only | **Held, with four listed changes.** (a) the baricitinib CSF median that the card already printed to four figures is written to three figures ("about 19.5 nM") with its provenance (the paper prints a three-figure mass-concentration median; the molar conversion reproduces the old value); (b) creatine "about 10 points" now "about 10 percentage points" of a percent change (+9.1% against −0.7%, Kondo Table 2 printed means; "±3.5" unchanged); (c) radiprodil "6 animals" moved from the genotype comparison to the 97 ms latency it belongs to; (d) creatine "26 children" removed. No source contradicted 29%, 74%, 24% (Han level; model values), the +9.76/−0.10 pair, or ±3.5. |
| P3: ov329 poster named; link removed; note listed | **Poster named** (Lin et al., American Epilepsy Society meeting, 1 to 5 December 2023, confirmed as reference 8 of the phase 1 poster; title "Low, Repeat Dosing of OV329 Enhances GABA-AT Inhibition in Rodent Brain"); **link removed, with a surprise:** the Pages generator builds a card only from a register link, so removing the only link **dropped the ov329 card (241 cards)**. Replaced by a link to `ov329/pretest_20261127.md` (no amounts found in it; see the list below), which restored 242. |
| P4: calcitriol figure was a tissue mass; rewrite says so in words | **Held** (dossier "Tissue assay check": the extraction input and the smaller input are tissue masses). The card now says so without a numeral. |
| P5: 242 cards; only the seven cards change; section hash differs; scan 0 | **Held** (table above). |
| P6: no refusal; Banke stays closed | **Held.** |
| E1 against E2 | **Both, split by item.** E1 (referent held in a tracked file) fits most items (Repudi legend, Kondo table, Steinberg legend, Toledano rows, dossier tissue-mass paragraph). E2 (the fault is the short replacement written without its context) fits the two repair-created items, but the counterexample to E2 appeared too: calcitriol Ca2 was restored from the dossier paragraph beside the original. |

## The seven stop items and R2, re-read against source

| Item | Source and depth | What the card says now |
|---|---|---|
| **B1** baricitinib | Frémond 2023 (PMID 37171742, PMC10175907, full text): 5 patients, 11 CSF samples, a median and range printed as mass concentrations, "only 10–20% of those recorded in the blood", levels "seemingly dependent upon the time from last drug intake" | A "why it matters" clause first; the CSF value with its source, its provenance ("our molar conversion"), the 10 to 20% blood ratio and "not a WWOX exposure"; the duplicate CSF sentence in the summary is deleted. Fix text of ADV-489 not pasted: the molar value is kept (assignment: printed measured values stay with depth and limit). |
| **C1** creatine | Merege-Filho (PMID 28079396, abstract, PubMed 2026-12-05): 67 participants, 10 to 12 years, 7 days, random subsample for MRS, "Creatine content was not significantly different between groups" in three regions | Result added. "26 selected" and "water-referenced" removed (not verifiable without the paper; the repository note `mrs.md` carries them from a fuller read). Marked "read at abstract level only". |
| **O1, O2** ov329 | Two sponsor posters downloaded (one request each, own folder, `pdftotext`): mouse poster titled above; phase 1 poster (Tsai et al., healthy volunteers, TMS paired-pulse). The repository note `recovery_and_disposition_20261127.md` (figure readings of both) | O1: population, source type, group sizes (about 4 to 15), descriptive status, "not evidence about WWOX or children" added; "TMS" expanded. O2: sentence replaced by one that names the poster and says the dosing details are in it and not reproduced; link replaced. |
| **Ca1** calcitriol | de la Fuente 2015 (PMID 26644513, PMC4674280, full text): MBP "a protein expressed by mature OLGs"; the higher culture concentration (given in the text) raised MBP+ among Olig2+ cells by 80.1% (Fig. 3A–B, n = 4); neonatal Sprague-Dawley rat OPCs; conventional-serum cultures no difference (Fig. S2) | "OPC marker" replaced by "MBP, a marker of mature oligodendrocytes"; species, cells, culture history and n stated; the text-versus-figure split stated (the lower concentration and the series are read from the figure). |
| **Ca2** calcitriol | Dossier `calcitriol/README.md` "Tissue assay check" (the extraction input and the smaller input are tissue masses); Xuan et al. not located in PubMed (two queries) | "Tissue masses, not amounts of drug" in words, no numeral. |
| **R2** radiprodil | Han 2022 at ADV-489's same-day reading; Banke not openable | The 29% value "checked against the Han paper"; 45% and 82%, errors and oocyte numbers "copied from a repository table of the Banke paper, whose full text could not be opened ... NOT SETTLED against the paper itself". "Register" and "repair" are gone from the page. |

## All 35 items

Marks: S = settled and written; P = partly; N = NOT SETTLED marker on the card; U = unchanged.

| Item | Mark | Note (differences from ADV-489's proposal in bold) |
|---|---|---|
| B1 | S | above |
| B2 | S | programme-decision wording as proposed |
| B3 | S, N | Repudi PMC8649866 (full text): the Results sentence is "reduced activation of astrocytes and microglia in rescued KO mice at P19 (Fig 3E–G)" and the Fig. 3 title says restoration reduces astrogliosis; the text never states KO against wild type. Card now says restoration reduced activation, and that KO against wild type is **NOT SETTLED** (bar chart not viewed). The earlier dated delta note (`baricitinib/reviewed_delta_20261204.md` line 18) records "more ... in KO CA3" from a figure reading; **not edited**, listed for ADV |
| B4 | S | "In Mohammadnia 2026, Fig. 1A" |
| B5 | S | **no fold figure carried**: Traves 2021 (PMC8237188, full text) states a class-wide 7- to 11-fold difference for healthy donors (ADV-489 quoted 4 to 9 for baricitinib from Table 1: the two differ); card says only "in human whole blood ... differs between readouts". Steelman 2016 (PMID 27060559, abstract: oligodendroglial Stat3 "dispensable for developmental CNS myelination", mouse) and Laitman 2016 (PMID 27213272, abstract: gp130 inactivation, myelination fails, mouse) replace "conflicting Stat3 findings" |
| B6 | P | pSTAT, GFAP, Iba1 defined; the "Research report (PDF; version of 28 November ...)" label and the uncertainty block length left: the PDF is the open operator item (regenerate, keep the label or remove the link) |
| C1 | S | above |
| C2 | S | "percentage points", "+9.1% against −0.7%", "resting" deleted (strings `resting`, `rest` absent from the Kondo text; PMC4974294), PCr and β-NTP expanded |
| C3 | S | "independent recalculation", Gamt defined as a creatine-synthesis gene |
| C4 | S | as proposed |
| C5 | S | **two neural readouts named, not the one ADV-489 named.** (i) Lucas-Clarke 2026 (PMID 42909904): fly **head**, neuronal knockdown, lactate higher **only with amyloid-β42 (the interaction)**, knockdown alone did not raise it (log2 −0.43), ATP unchanged, Ldh contrast is the Aβ42 main effect (held note `p2b_pdh_trace_and_lactate_reconciliation_20261026.md`, §2). ADV-489's "raised lactate with neuronal Wwox knockdown" was stronger than the held record. (ii) **Carvalho 2022 (PMID 35984507)**, the second hit of ADV-489's own PubMed query (2 hits, 2026-12-05, re-run here): differentiated SH-SY5Y neuroblastoma cells under high glucose, impaired mitochondrial respiration and lower ATP production with activated WWOX, partly reversed by the WWOX inhibitor Zfra1-31; WWOX **inhibition** in a stress condition, not loss. The corpus is now written as analysis/, research/, continuous_compounds/. The narrow claim "no flux or enzyme-activity measurement in a WWOX-deficient neural system in the records read" stands |
| C6 | S | "which was lower after knockdown" (PMC6730490 at ADV-489's full-text reading) |
| C7 | P | process marker "Reviewed 2026-12-04:" removed; PCr, β-NTP, MRS, ATP, Gamt defined; the single long block is not split (generator) |
| R1 | S | "fitted in a supplementary figure", "a different protocol with the same assembly type" |
| R2 | S, N | above |
| R3 | S | raw capital "NOT SETTLED" removed; magnesium sentence rewritten; PMID 42596612 abstract confirmed (about 40% maximum inhibition, falling at higher concentrations, neonatal male rat substantia nigra dopaminergic neurons) |
| R4 | S | Bretón PMC8609180 full text: "peaked at 97 ± 31 ms (mean ± standard deviation, n = 6 animals)" belongs to the latency; card says so and sends the genotype and d-APV animal numbers to the supplement |
| R5 | P | "why it matters" lead added; "2B/2B and 2A/2B" glossed as GluN2 subunit combinations; SEM, Q05 and "late recruitment" not defined |
| R6 | U | as advised |
| O1 | S | above; the poster's figure p values and the descriptive status stated |
| O2 | S | above; link replaced |
| O3 | S | limit sentence added ("without WWOX tissue", "not evidence about WWOX or children"); the same paragraph still prints twice because the generator shows it in two sections |
| O4 | P | ABAT, TMS, "parent drug" and "safety bridge" glossed; "inactivation" not |
| Ca1 | S | above |
| Ca2 | S | above |
| Ca3 | S | covered by the Ca1 rewrite (rat cell culture, cell type, concentration kind) |
| Ca4 | P | OPC, VDR, stripped-serum conditioning, MBP, "adult brain hormone assay" glossed; "nominal", "matrix-qualified", "minerals controlled", "initially eligible deficient axon", "adult-sized signal" (partly) left |
| A1 | S | Toledano 2024 (PMID 39174735): row `WWOX_R264X`, untreated 0.165%, G418 2.404% (14.57×), 2,6-diaminopurine 2.308% (13.99×), clitocine 2.213% (13.41×): dossier and ADV-489's opening of the supplement agree; not reopened here. "About 13- to 15-fold", three compounds named, "reporter in a human kidney cell line, not WWOX in a neuron". **The "2- to 5-fold with five others" of ADV-489 is carried only as "smaller increases with others".** Amlexanox described in one clause |
| A2 | S | "no column in the per-variant screen table", "pilot of the whole reporter library ... could not reproduce its published readthrough (validation outcome No)", "not a test on WWOX"; **the reason the authors left it out is not stated as fact** (the paper's reason is not in the records read) |
| A3 | S | one-clause definition |
| A4 | P | "reporter scale", "isogenic corrected line", "transcript-null control", "organoid priority" not defined |
| T1 | S | Steinberg 2026 (PMID 42397075), held dossier `btx_a51/README.md` and the held legend: S7F–G, 4/4/6/7 organoids, the two knockout arms labelled alike, graphical reading; card states NEUN-positive share, "plotted supplementary panel", "statistical unit is not clear"; **"week 15" omitted** (the held dossier does not carry it) |
| T2 | S | primary wording confirmed in `analysis/a51_deconvolution_and_repurposing_20260921.md` line 73: "a multi-kinase inhibitor (A51) established to suppress Wnt and MYC expression" |
| T3 | S | "this card does not suggest any clinical use" |
| T4 | S | MYC glossed, "paired denominators" and "orthogonal MYC perturbation" put in words |

## For ADV (action items outside the seven cards, none done here)

1. **Notes the ov329 card used to link, which print per-body-weight or per-participant amounts** (do not edit from this window): `disease-models/wwox/research/drug_repurposing/continuous_compounds/ov329/recovery_and_disposition_20261127.md` (mouse per-body-weight amounts in its first table rows; human cohort amounts in "Human exposure and feasibility"); `.../ov329/first_comparison_20261127.md` (human cohort amounts in row 1). The card now links `.../ov329/pretest_20261127.md`, in which my scan found no amounts, but whose "Next step" paragraph links onward to `first_comparison_20261127.md` and whose "Selection" paragraph links the H02 class card: a click-through of two steps still reaches amounts. ADV decides whether the repository notes count under the dose rule (ADV-476's scan covered the Pages package only).
2. **Generator fact:** a card exists only while its register paragraph carries at least one markdown link into the compound folder; removing a card's only link removes the card.
3. Calcitriol: the original "juvenile inputs of [mass]" is a tissue-sample mass; ADV may reclassify it as non-dosing in `ADV-476/reviewed_nondosing.txt` (not edited: not my folder).
4. Open operator item B6: the baricitinib research-report PDF label.
5. B3: `baricitinib/reviewed_delta_20261204.md` line 18 holds "more ... in KO CA3" as a figure reading; the Repudi text does not. One look at the Fig. 3E–G bar chart settles it either way.
6. Banke 2026: any open copy of the Results table would settle R2 (45%, 82%, errors, oocyte numbers).

## Validation rule

- **Decision named:** whether the seven cards ship with the hard items repaired.
- **Minimum useful result:** the two repair-created errors (ov329 O2, calcitriol Ca2) and the five other hard items are corrected on the cards, each re-read against its source; new hash `46322873…` replaces the expected live hash.
- **GO action** (if ADV judges the six partial items and the two NOT SETTLED markers acceptable as disclosed): the role with Actions authorization re-runs the Pages workflow after this commit is on `main`, compares the live section hash with the new hash (a local build of exactly the landed commit is the comparison, because later register edits by other windows will move it), and ADV assigns one blind reading of the **ov329 and calcitriol cards and of the sentences changed here** (baricitinib "why it matters", creatine C1/C2/C5, radiprodil R2, amlexanox A1/A2, BTX-A51 T1).
- **NO-GO consequence:** hold the deploy; the open items are the six readability items and the two NOT SETTLED markers.
- **Inconclusive use:** Banke values and the Wwox-null against wild-type direction stay marked on the cards; Merege-Filho's imaging subsample and the fold values of A1 stay at the depth stated.


Dated line (ADV host, 2026-12-05, from ADV-493): the line "more GFAP/Iba1 in KO CA3" (baricitinib reviewed_delta_20261204.md line 18) is a figure reading; the Repudi text states only reduced astrocyte and microglia activation in rescued KO mice at P19 (Fig 3E-G). Direction against wild type is NOT SETTLED; ADV-498 re-checks it.
