# ADV-512 result: second blind reading of the fingolimod, stiripentol and relutrigine cards after the ADV-509 repairs

Window: SCI fresh window, own worktree `worktree-sci-adv512`, 2026-12-05. No mandate bound. No delegate used. Research use only; not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in this record or its folder `ADV-512/`; sources that print such figures were read through a masking filter and are described by count and class only. No individual-level detail. No edit to any card or any file other than this record and `ADV-512/`. No classifier refusal occurred. One host returned HTTP 403 (below) and that route was stopped.

## Headline

| item | result |
|---|---|
| Build | landed `main` `8c8668468` (contains ADV-509 `e8bf5566d`): 42 files, **242 cards**, section SHA-256 `22b15400ec10b4115ead17447cda61e712330db1d80b1f6311f5dd4df01713a4`, 484,646 bytes. This is the value ADV-509 predicted. Previous build (`8aa9574a2`, the parent of the repair commit): `3d91ae5a95c2c32c204df770ed41b6d4abf7207ea8ccf8f7e97cb274cbccc28b`, 480,363 bytes. `section_check.py`: added `[]`, removed `[]`, changed `['fingolimod', 'relutrigine', 'stiripentol']` only. `dose_scan.py --reviewed`: unreviewed dosing hits 0, reviewed non-dosing 5, 42 files. |
| Do any of the three cards say more than their source? | **No.** All three lead sentences now put the preparation and the limit before or with the number; no number fails against its primary record; no dosing, regimen, concentration or exposure figure is on any card. |
| Do they still carry REPAIR items? | **Yes, all three, none of them an over-read of a source.** 12 items: 5 of MED or MED-LOW class (fingolimod lead number F-B1; relutrigine counts and sign R-B1, the unexplained NaV1.2 table R-B2 and the eligibility silence R-B4; stiripentol "stands" S-B1), the rest wording or readability (list below). |
| One number whose label is unresolved | The fingolimod lead carries "2.8 from means read from a figure": the held dossier's figure-read arm order (80.0 fingolimod, 81.1 stem cells) is the reverse of the authors' text (about 81 fingolimod, 80 stem cells). With the text order the same figure reading gives 3.9, equal to the "about 4" from the text, so "3 to 4" may be one measurement counted twice. The figure host stayed closed (403), so it is not resolved here. |
| ADV-509 against the rendered card | Of the 18 ADV-505 items I re-read cold: **14 settled, 3 partly (F-1, F-6, R-2), 1 not settled (R-5)**. ADV-509 reported F-6 and R-2 settled; two things it lists are not on the rendered card (below). |
| Linked files | Four linked repository files (not two) print drug-level unit tokens: 31 tokens, classes below. The three reviewed-delta files print none by the same count. |
| Recommendation | **GO as built** for the deploy of `22b15400…` (no over-read, no dosing figure, no failing number). Take F-B1 before deploying if one clause can be changed cheaply (delete "2.8 from means read from a figure"); the rest is a next-round list. The decision on the four linked dossiers is separate and is ADV's. |

## What I had seen before writing Part A (stated as the assignment asks)

The assignment text (it names the three lead sentences, the lactate result, the narrowed 2026-10-26 negative, "higher nominal level" wording, "sponsor slide, unverified" and the two dossiers with unit tokens); the build and the two scripts; the visible text and raw HTML of the three cards. **Not opened before Part A:** ADV-505_result.md, ADV-509_result.md, any reviewed delta (a `grep -o` count of unit tokens was run on each linked file; no line was read), any register row, any source. Part A is `ADV-512/PART_A_cold_reading.md`, written to disk first (sha256 prefix `84c3bccaa5104bdd` at first write; the only later change is the wording of four unit-token counts in its links table, rewritten as words so that no number-unit string stays in the file); the predictions are `ADV-512/PREDICTIONS_before_extraction.md`, also first.

## Predictions against outcome

| prediction (written first) | outcome |
|---|---|
| P1: 2 of 3 cards carry a REPAIR item | **missed upward**: 3 of 3 carry at least one item, but none is an over-read of a source (the cold reading found 14 candidates; 2 were withdrawn or moved after the sources were opened) |
| P2: 0 to 1 number fails, most likely a missing unit or panel label | **held**: 0 fail; 1 number (2.8) has an unresolved arm label; 1 replicate unit (the 5.63 mV counts) is missing from the card |
| P3: a linked dossier with unit tokens reachable by a blob URL | **held and wider**: 4 files, not 2 |
| P4: either the repairs removed the over-reads (a) or the body restates the claim without the limit (b) | **(a) holds**: no body sentence restates a claim without its limit; the nearest counterexample is a claim-before-limit order inside one sentence (S-B3, polish) |

## Part A in brief (full text in `ADV-512/PART_A_cold_reading.md`)

Cold reading, before any source: what a visitor learns, 14 candidate items A-1 to A-14, every number with its apparent source, whether each card reads as a whole, links with unit-token counts. What the sources then did with the candidates:

| cold item | after the sources |
|---|---|
| A-1 "Parked for pediatric WWOX trial priority" / "defer pediatric WWOX trial priority" could read as "reserved for a trial" | **Page-wide vocabulary, not these cards**: the same phrasing opens 13 leads ("Parked for"), 10 ("Park for") and "defer pediatric" appears in 42 of the 242 leads (counted on the built page). The stiripentol dossier uses the imperative "Park for pediatric WWOX trial priority". ADV's call for the whole page; not a REPAIR item of the three cards |
| A-2 "LDH part stands" beside two unread second-hand reports | **kept** (S-B1) |
| A-3 claim before limit in the lactate sentence | **kept as polish** (S-B3); all five design limits are present and correct |
| A-4 direction not stated | **kept, LOW** (S-B2); source says the threshold temperature rose |
| A-5 no sentence says why LDH and GABRA3/GABRA1 bear on the drug | **kept** (S-B4) |
| A-6 "the contrast", no significance statement | **replaced by the sharper finding F-B1** (arm order); the source gives a p value only for the co-treatment group |
| A-7 "treated from 5 to 6 months" | **confirmed** (F-B3): the paper says a one to two months long treatment started at five to six months |
| A-8 safety inference built on an uncoupling peptide | **withdrawn**: the Gu abstract itself says PLCγ1 is the dominant effector by which excessive TrkB activation promotes epilepsy, so the card's hedged sentence stays inside it |
| A-9 undefined terms | **confirmed** (F-B2); and shows ADV-509's F-6 is only partly done |
| A-10 sign and replicate unit of the 5.63 mV | **confirmed** (R-B1): the knockout group is the more depolarised; ADV-509 lists "13 cells from 5 animals against 40 from 15" but it is not on the card |
| A-11, A-12, A-13 | **kept** (R-B2, R-B3, R-B4) |
| A-14 no source named on any card | **kept as an observation**, not a REPAIR |

## Part B · every number against its primary record

Depth: full text read from PMC (efetch XML, body present) for Zhang, Patnaik, Brunello, Kartalou, FINGORETT, Kalecky, Ashley, Soder, Hawkins, Kahlig, Berecki, Breton and Mistry, through a masking filter that hides any drug amount; PubMed abstract (via the PubMed tool) for Gu and Descalzi; registry API for the trial; held tables for the transcript ratios and the stiripentol monotherapy reconstruction (derived tables: the GEO matrices were not re-run by me). Replicate unit and species are beside each number.

### Fingolimod

| card number | primary record, locator, unit, species | result |
|---|---|---|
| about 4 points (81% against 77%), five litters per arm, postnatal day 14, "no obvious increase" | Zhang 2019 (PMID 30804753, PMC6371042) Results on Fig. 3 and Fig. 3C legend: "up to 77% … ~81% and 80% … FTY720 or NSCs alone, respectively … no obvious increase"; 5 mouse litters per group, ventral lumbar white matter; healthy newborn mice | REPRODUCED. The only p value in the text for this figure is for the co-treatment group against each single arm (p < 0.05) |
| 2.8 (figure-read means) | held dossier `development_and_disposition_20261127.md`: arm means 77.2 vehicle, 80.0 fingolimod, 81.1 stem cells, 94.7 combination | **NOT RESOLVED / label conflicts with the text**: text order gives fingolimod 81 and stem cells 80. With the text order, fingolimod minus vehicle from the same figure reading is 3.9 (arithmetic on the dossier's numbers). The figure image is behind HTTP 403 (my attempt: Europe PMC figure URL, 2026-12-05, 403; stopped; ADV-509 recorded the same on another host) |
| 76% and 45% of the vehicle deficit closed (wild-type treatment change subtracted) | Patnaik 2020 (PMID 32349283, PMC7247704) Figs. 4G and 5G: Mecp2: (38.74 − 26.13 − (42.25 − 41.02)) / (41.02 − 26.13) = 0.764; Cdkl5: (40.63 − 37.18 − (45.17 − 45.51)) / (45.51 − 37.18) = 0.455; cultured mouse cortical neurons, unit neurons within cultures | REPRODUCED. Not on the card: the unsubtracted values (85% and 41%); the authors call the Cdkl5 change in intersections "only slightly higher" and the rescue "partial" (F-B4) |
| "within 30 minutes"; "highest of three tested levels" lowered surface TrkB; N2A for dimerisation, rat embryonic cortical neurons for the rest | Brunello 2026 (PMID 42420746, PMC13631143) Fig. 1 text and Methods: 30 min; three tested levels plus vehicle; surface TrkB unchanged at the lowest and reduced at the highest (checked by position, level not written) | REPRODUCED |
| 107.6, 135.9 (APP/PS1 vehicle, treated), 133.4, 116.8 (wild-type vehicle, treated), 8 slices from three animals, "not significant" | Kartalou 2020 (PMID 33255764, PMC7734581) Fig. 3 text and legend: 133.4 ± 4.65, 107.6 ± 3.2 (n = 8), 135.9 ± 6.1 (n = 8), 116.8 ± 5.7 (p > 0.05 against wild-type vehicle); male APP/PS1 and wild-type, slices | REPRODUCED. "treated from 5 to 6 months" is the start age; the paper says one to two months of treatment from five to six months |
| "BDNF and TrkB signalling did not rise (main text; supplementary panel not read)" | Kartalou main text cites Supplementary Figure S3; not read here either | NOT TESTABLE at panel level; limit stated on the card |
| preprint "same direction (treatment from 7 months, tested at 9)" | Kalecky preprint (PMID 39868189, PMC11761635) Methods: 7-month-old mice, four weeks; Supplementary Fig. 3: two months, tested at 9 months | REPRODUCED; the duration conflict inside the preprint is not on the card |
| six-girl open-label Rett series; BDNF and clinical scales unchanged; CSF immunoassay association; mass spectrometry below detection | FINGORETT (PMID 33407685, PMC7789265): six children, all female, mean age 11.3 y; conclusion "failed to support an effect … on BDNF … and on clinical/imaging outcome"; "levels … below the detection threshold of LCMS"; CSF BDNF by ELISA correlated with all clinical scores | REPRODUCED |
| uncoupling peptide inhibited later epilepsy after status epilepticus in mice | Gu 2015 (PMID 26481038), abstract (via PubMed): excessive TrkB activation after status epilepticus; PLCγ1 the dominant effector; peptide "inhibited TLE" | REPRODUCED at abstract depth; the card's "candidate concern, untested outside that state" stays inside the abstract |

### Stiripentol

| card number | primary record | result |
|---|---|---|
| six mice per age group, rounded-number reconstruction, no age-matched vehicle | held `stiripentol/model_comparison.md` (Cao et al., Tables 2 to 3; six four-week-old and six older mutants) | REPRODUCED from the held dossier (it is a held reconstruction; not recomputed) |
| independent laboratory: protection only above the human reference range | Hawkins (PMC5420810) Fig. 2C text: significant protection only at doses with "supratherapeutic plasma concentrations"; 23% (3/13) protected at the highest; no protection at the therapeutic-range dose | REPRODUCED (figures not written) |
| 5 male 3-month-old APP/PS1, lactate −60%, Aβ −50%, 24 h baseline, no vehicle arm, no LDH measure, no brain drug level | Ashley 2026 (PMID 42035056, PMC13267632) Fig. 8 legend and Methods: n = 5 male mice; 24 h baseline then 24 h after one injection; the vehicle arm exists only in the separate 5-day histology cohort (9 to 10 months); the authors state stiripentol "among other roles, inhibits the LDH complex" citing earlier reports and do not assay LDH | REPRODUCED. The "authors' assumption" is more exactly "the authors' premise from earlier reports, not measured here" (S-B3) |
| published online 2026-04-25 | PubMed electronic date (ADV-505; not re-fetched) | carried |
| PubMed 2026-12-05, 11 records, six tumour papers | I re-ran the query today: **11 records** (11 PMIDs). Titles/abstracts of five of them read: two glioblastoma papers (stiripentol lowering lactate-linked tumour growth in experimental models; one glioblastoma cell study whose abstract says LDH inhibition by stiripentol was "moderate but not potent"), two zebrafish Dravet papers, one brain-tumour macrophage paper; none measures brain lactate after stiripentol in a non-tumour brain | REPRODUCED at title/abstract depth; the 2026 cell study is a **lead** for the LDH question (abstract depth, not entered anywhere) |
| 13 slices from 5 animals, 11 slices from 2 animals; spared at ordinary and lowered glucose; suppressed with lactate added | Soder (PMC12498266) Fig. 4 legend "n/N (slices/animals): Glc + Lac, 13/5; Glc + Lac + AR-C, 11/2"; "AR-C fully suppressed gamma oscillations"; text: transport "not required … even when supply with glucose only is lowered"; rat organotypic slice cultures | REPRODUCED |
| pyruvate rescued the astrocytic-transporter knockdown, not the neuronal MCT2 knockdown | Descalzi 2019 (PMID 31286064), abstract: glial MCT1 and MCT4 knockdown rescued, neuronal MCT2 not; rats, dorsal hippocampus | REPRODUCED at abstract depth ("astrocytic-transporter" = MCT1 and MCT4) |
| LDHA/LDHB log2 ratio positive: organoids (4 knockout v 2 control), hippocampus (3 v 2); cortex (3 v 4) changes sign on leave-one-out; opposite absolute LDHA directions | held `ADV-500/bulk_contrasts_recomputed.tsv`: organoid +0.354 (2 control, 4 knockout; leave-one-out 0.117 to 0.591), hippocampus +0.347 (2, 3; 0.213 to 0.553), cortex +0.045 (4, 3; −0.129 to +0.161); LDHA +0.74 and −0.541 | REPRODUCED from the derived table (library counts on the card are knockout v control, matching); GEO matrices not re-run |
| Gabra3/Gabra1 rises in bulk, falls in two nuclear pools, one pool per genotype | `model_comparison.md`: bulk log2 ratio +0.506 in knockout hippocampus; nuclear UMI ratio 0.319 to 0.281 and 0.392 to 0.339; one pool per genotype | REPRODUCED from the held dossier |

### Relutrigine

| card number | primary record | result |
|---|---|---|
| about 60-fold at rest, about two-fold with repeated stimulation or at the inactivated state | Kahlig 2022 (PMID 35037706, PMC9304232) Table 1 "ratio to persistent": 60 (tonic peak block), 2 (10 Hz use-dependent block, maximal block 75% in that fit), 2.2 (voltage-dependent); human NaV1.6, HEK-293, wild-type channel, toxin-induced persistent current; a table of fitted midpoints (drug concentrations, not written) | REPRODUCED; "potency ratio, not a margin" is correct. The two-fold arm comes from a fit whose maximal block is 75% (not on the card; LOW) |
| 4.86% v 1.06% of peak, 12.8 mV, faster recovery, unchanged peak density; NaV1.2 adult isoform, CHO | Berecki 2024 (PMID 38939966, PMC11706276) Table 1: F1651C 4.86 ± 0.57 (n 7) v wild type 1.06 ± 0.29 (n 22); inactivation midpoint −38.92 v −51.70 (+12.78 mV, depolarising); recovery constant 0.67 v 1.19 ms; density 461.5 v 458.3, not different | REPRODUCED |
| 20% lower peak gives 1.25-fold | 1/0.8 = 1.25 | REPRODUCED (labelled illustrative) |
| measured 5.63 mV resting-potential difference; postnatal days 13 to 17 | Breton 2021 (PMID 34634460, PMC8609180) Table 1: layer II/III pyramidal neurons, neuron-specific (Synapsin-Cre) Wwox knockout −73.62 ± 1.36 mV against control (S-WT) −79.25 ± 1.99 mV (p < 0.05); difference 5.63, **knockout more depolarised**; cell and animal counts per ADV-505 (13 cells, 5 animals v 40, 15) | REPRODUCED; **sign and counts are not on the card** (R-B1) |
| about 5% and 13% relative (about 1% and 4% if 10 mV more negative) | Mistry 2014 (PMID 24434335, PMC3968814) Table 4, F1.WT hippocampal pyramidal neurons: P14–15 inactivation midpoint −58.2 mV, slope 6.4 (n 10); P21–24 −65.2, 7.3 (n 10); Boltzmann availability recomputed by me: relative loss 4.82% and 12.89% (absolute 4.65 and 11.25 points); 1.08% and 3.99% with the 10 mV offset | REPRODUCED; the pairing of 5% with the younger and 13% with the older age is by order only; neuron counts (10 per age) not on the card |
| NCT07010471: phase 3, ages 2 to 65 years, 16 weeks, active not recruiting 2026-12-05, updated 2026-08-04, completion estimated 2026-12, no results, no "WWOX" | ClinicalTrials.gov API v2 fetched by me 2026-12-05: ACTIVE_NOT_RECRUITING; last update 2026-08-04 (actual); primary completion 2026-12 (estimated); phase 3; ages 2 to 65 years; condition "Developmental and Epileptic Encephalopathy 1"; primary outcome seizure frequency against placebo at 16 weeks; hasResults false; "WWOX" absent from the JSON | REPRODUCED |
| HTTP 403 for the filing and the sponsor site | not re-fetched (a 403 is a result; route stopped) | carried |

**Numbers that fail: none.** One number with an unresolved label: the fingolimod 2.8.

### Limit sentences against their source

Every limit on the three cards has a source behind it: "healthy newborn mice, not WWOX" (Zhang); "five litters" (legend); "no obvious increase" (Results and Discussion); "no age-matched vehicle", "rounded published numbers" (held reconstruction); "no concurrent vehicle arm", "no LDH-activity measure", "no brain level of the drug" (Ashley); "one pool per genotype" (held nuclear table); "a lab potency ratio, not a margin" (Kahlig; ratio of fitted midpoints); "not a WWOX preparation" for the NaV1.2 table (Berecki). The lactate negative carries date, query (in words), corpus (PubMed) and count; my re-run today returns the same 11.

### The ADV-505 items re-read on the rendered card

| item | state on the rendered card |
|---|---|
| F-1 | **partly**: the lead is now limit-first and honest about "no obvious increase", but carries 2.8 (F-B1) |
| F-2, F-3, F-4, F-5 | settled |
| F-6 | **partly**: non-WWOX limit first, supplementary-panel limit, "late long-term potentiation" spelled out; but "At verified active phosphate exposure" is still in the Research question line and "first-sheath" is used in the strand before its gloss (F-B2) |
| S-1, S-2, S-3, S-4, S-5, S-6, S-7 | settled (S-3 with a residual, S-B1) |
| R-1, R-3, R-4 | settled (R-3 is silent on eligibility, R-B4) |
| R-2 | **partly**: "measured", "illustrative", "relative", the Mistry preparation are on the card; the replicate unit of the 5.63 mV and its sign are not (R-B1); ADV-509's table lists the counts as done |
| R-5 | **not settled** (as ADV-509 said): no strand line, no Research question line |

Total: 14 settled, 3 partly, 1 not settled.

## REPAIR items (exact sentence, exact fix; ADV decides; I changed nothing)

### Fingolimod
- **F-B1 (lead, MED).** Sentence: "…was about 3 to 4 percentage points higher with fingolimod alone than with vehicle (2.8 from means read from a figure, about 4 from the percentages in the authors' text; five litters per arm), and the authors report no obvious increase; the contrast was larger when transplanted neural stem cells were also given." Problem: the figure-read arm order in the held dossier is the reverse of the text; with the text order the two numbers coincide; "the contrast" is undefined. Fix: "…was about 4 percentage points higher with fingolimod alone than with vehicle (about 81% against about 77%, from the authors' text; five litters per arm); the authors report no obvious increase and give no test for that pair; the added effect of fingolimod was larger when transplanted neural stem cells were also given. A figure reading held in the project gives a different number with the two single-treatment arms in the opposite order; it is not used."
- **F-B2 (LOW).** Research question: "At verified active phosphate exposure" → "At verified exposure to the active phosphorylated metabolite"; expand S1P once ("sphingosine-1-phosphate (S1P)") in the strand; gloss "first-sheath (first myelin wrap)" at its first use in the strand, not only in the reopen sentence.
- **F-B3 (LOW).** "In male APP/PS1 mice treated from 5 to 6 months" → "In male APP/PS1 mice treated for one to two months starting at 5 to 6 months of age"; "a preprint reports the same direction" → "a preprint reports a recovery of the same readout (treatment from 7 months, tested at 9)".
- **F-B4 (LOW).** "closed 76% … and 45% … (two comparators, both kept)" prints one comparator. Fix: "closed 76% and 45% when the wild-type treatment change is subtracted (85% and 41% against vehicle wild type, the authors' comparison; the authors call the Mecp2 rescue complete and the Cdkl5 rescue partial)".

### Stiripentol
- **S-B1 (MED-LOW).** "the lactate part of that note is superseded and the LDH-activity part stands" beside "two second-hand reports of brain LDH change remain unread at source". Fix: "the lactate part of that note is superseded; the LDH-activity part is unchanged so far, and the two second-hand reports of a brain LDH change have not been traced to a primary measurement".
- **S-B2 (LOW).** "A monotherapy effect on the heat-seizure threshold is plausible" → "A monotherapy rise in the heat-seizure threshold is plausible".
- **S-B3 (LOW, optional).** Limit first: "with no vehicle arm, so a change over time cannot be separated from a drug effect, interstitial lactate was about 60% below each animal's own 24-hour baseline and Abeta40 about 50% below"; "an LDH attribution that is the authors' assumption" → "an LDH action the authors take from earlier reports and did not assay".
- **S-B4 (readability).** Add one sentence before the lactate or the transcript results: "Stiripentol is reported to act on GABA-A receptors and to inhibit lactate dehydrogenase; the transcript results below ask whether WWOX loss changes the targets of each, and neither tests the drug." Optional lead: a 2026 glioblastoma-cell abstract (PMID 42035940) reports LDH inhibition by stiripentol as "moderate but not potent" (abstract depth; not entered).

### Relutrigine
- **R-B1 (MED).** "the measured 5.63 mV resting-potential difference between neuron-specific Wwox-knockout and control cortical pyramidal neurons (postnatal days 13 to 17)" → "…the measured 5.63 mV difference in resting membrane potential (knockout more depolarised; 40 cells from 15 animals against 13 cells from 5 animals; neuron-specific Wwox-knockout and control cortical pyramidal neurons, postnatal days 13 to 17)"; add "10 neurons per age" after the Mistry preparation; say "membrane resting potential" there so it does not collide with "block at rest" (a channel state).
- **R-B2 (MED).** "An independent peer-reviewed table for the F1651C sodium-channel variant (human NaV1.2, adult isoform, in CHO cells) …" never says why it is there. Fix: add "(a different channel and a disease variant, not a WWOX result; kept because the sponsor slides made a claim about variant classes that could not be checked)".
- **R-B3 (LOW).** Use one name for the quantity: "persistent (late) current" at first use, then "persistent current" throughout; also the lead's "about two-fold" arm comes from a fit whose maximal block is 75%, optional "(maximal block 75% in that fit)".
- **R-B4 (MED-LOW).** After the trial sentence add: "This card makes no statement about who could take part." The sentence carries ages 2 to 65 and "developmental and epileptic encephalopathy in general" and says "does not contain WWOX"; a reader can infer eligibility either way.
- **R-5 (carried, scope).** No strand line, no Research question line (ADV-509: needs a programme-table row).

### Page-wide, not a REPAIR of these cards
- Disposition phrasing "Parked for / Park for / defer pediatric WWOX trial priority" (A-1; counts above). A two-line decision for ADV: leave, or reword page-wide to "No pediatric WWOX trial priority is assigned now".

## The links: what each opens, and the unit-token classification (classified, not judged)

| card | link | opens | unit tokens (count; class) |
|---|---|---|---|
| all three | "Link to this analysis" | package page, `#analysis-<drug>` | none |
| fingolimod | Disposition and replay | repository file on `main` (GitHub blob URL) | **7**, all on one line: measured animal CSF, plasma and brain amounts from one paper; a human median systemic concentration from the label |
| fingolimod | Reviewed additions of 2026-12-05 | repository file | 0 |
| stiripentol | Full dossier | repository file | **4**: in vitro nominal bath concentrations and fitted values of a companion drug and its metabolite |
| stiripentol | Model comparison and controls | repository file | **5**: in vitro nominal bath concentrations; mouse plasma metabolite levels from one experiment |
| stiripentol | Reviewed additions of 2026-12-05 | repository file | 0 |
| relutrigine | Dossier and replay | repository file | **15** on eight lines: in vitro potency midpoints (a table); a mouse-effect free plasma and brain figure; a human cohort labelled by a dose and a plasma reading from its figure; calculated free-brain ranges at assumed partition values; calculated total plasma "required" to reach in vitro midpoints |
| relutrigine | Reviewed additions of 2026-12-05 | repository file | 0 |

No linked file is in the Pages package; each is a GitHub blob URL on the moving `main` branch of the development repository. Whether a visitor can open those URLs was not tested (no outside contact). The classes that sit closest to the operator's dose line are the human-cohort dose label and the "required plasma" calculation in the relutrigine dossier, and the human label concentration in the fingolimod dossier. Not written here. ADV-509's three options (leave; dated redaction of the figure-bearing lines in the frozen dossiers; point the links at the deltas only) stand; the stiripentol links must be added to that decision, since they are two more files with tokens.

## Cost

`session_model_census.py --json --dir /home/desktop/.claude/projects/-home-desktop-legend-development--claude-worktrees-sci-adv512`, run before this line: 76 turns, model claude-sonnet-5-5 only, effort high, birth context 32,489, peak context 217,625, cache creation 206,919, cache read 8,276,963, output 81,589 (no delegate; a few turns follow for the landing).

## Validation rule

| element | content |
|---|---|
| decision named | whether the fingolimod, stiripentol and relutrigine cards go to the deploy as built; the expected live section hash |
| minimum useful result | a cold reading written before any source, then every number against its primary record, every ADV-505 item re-read on the rendered card, and a yes/no per card on "carries a REPAIR item": **met** |
| GO action | deploy `main` at or after `8c8668468`; compare the live compound-analyses section SHA-256 with `22b15400ec10b4115ead17447cda61e712330db1d80b1f6311f5dd4df01713a4` (rebuild first if `main` moved in other card text); optionally change the one clause in F-B1 first, which changes the hash and only the fingolimod card; decide the linked-dossier options |
| NO-GO consequence | withholding the deploy would keep the previous build live (`3d91ae5a…`), whose three leads carry the over-reads ADV-505 found ("added", "credible", "hypothetical"); nothing in this reading is a reason to do that |
| inconclusive use | if ADV disputes F-B1: the figure image (Zhang Fig. 3C) is the only thing that settles the 2.8; the text-only wording in the fix does not depend on it |

## Files in `ADV-512/`

`PREDICTIONS_before_extraction.md`, `PART_A_cold_reading.md`. Working extracts (rendered card text, PMC XML, registry JSON) live outside git in the job tmp folder.
