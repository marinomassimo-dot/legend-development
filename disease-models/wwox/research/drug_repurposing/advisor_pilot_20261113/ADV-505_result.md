# ADV-505 result: first blind reading of the fingolimod, stiripentol and relutrigine cards (after ADV-500)

Window: SCI fresh window, own worktree `worktree-sci-adv505`, 2026-12-05. No mandate bound. No delegate used.
Research use only; not medical advice. No dose, regimen, concentration or exposure figure of any drug is
written here (levels are named by order only). No individual-level detail. No edit to any card or any file
other than this record and its folder `ADV-505/`. No refusal by the auto-mode classifier occurred in this window.

## Headline

All three cards still carry REPAIR items; none has an arithmetic failure; three lead sentences say more than
their source does:

| card | REPAIR items | the one that matters most |
|---|---|---|
| fingolimod | 6 | lead: "fingolimod alone **added** approximately 2.8 percentage points of MBP/NFH colabeling": the source's own text says no obvious increase; the 2.8 comes from means read from a figure in healthy mice |
| stiripentol | 7 | lead: "A monotherapy effect is **credible** in a young Scn1a heat-challenge model": the dossier says "plausible", from six mice per age without an age-matched vehicle, and an independent laboratory found it only at an exposure above the human reference range; neither limit is on the card |
| relutrigine | 5 | additions: "arithmetic on **hypothetical inputs**": the 5.63 mV is a measured resting-potential difference in neuron-specific Wwox-knockout cortex (Breton 2021), not hypothetical; the lead "recombinant margin" omits that it is a potency ratio against a toxin-induced persistent current in HEK-293 cells |

Recommendation for the decision named in the assignment: send the three cards through a repair round; do not
deploy them as they are. The repairs are sentence-level and the three cards are the only changed cards.

## Build facts

| item | value |
|---|---|
| landed commit built | `f3f75a5b3d6336fc3f409e46252d6e8aa6ba8383` (contains ADV-500's `e1a3aa563`; merge of `development/main`, `fd534ad01` is an ancestor) |
| command | `python3 -B framework/scripts/repurposing_view.py package --pages-out <empty dir>` -> "Audited Pages publication with 42 files" |
| compound-analyses section SHA-256 (new) | `66f566d065607691e6bc564610053ca121bdd8d003cb65be3c6d252e6138ecf5`, 470,396 bytes |
| card count | 242 (as expected) |
| previous build | parent of the ADV-500 landing, `6cdca0289`, built the same way from `git archive`: section `7f081f7d8e531c066f1558dc8a011fb64272c30c007f290e5a21013a26f9f677`, 465,465 bytes, 242 cards |
| changed v previous (ADV-464 `section_check.py`) | `['fingolimod', 'relutrigine', 'stiripentol']`; added `[]`; removed `[]` (log: `ADV-505/LOG_section_check_prev_vs_new.txt`) |
| dose scan (ADV-476 `dose_scan.py <pages-out> --reviewed reviewed_nondosing.txt`) | unreviewed dosing hits 0; reviewed non-dosing hits 5; files scanned 42 (log: `ADV-505/LOG_dose_scan_new_build.txt`). My own pattern search of the three card texts for mg, nM, uM, ng, mL, dose, regimen found only the words "exposure" (no figure) |
| expected live section hash | the one above if the cards deploy unchanged; any repair changes it and the three cards stay the only changed cards if repairs touch only their sources |

Main moved before landing (merge `28ee15ca1`): later commits change the cards of other compounds (amlexanox, btx_a51, calcitriol, radiprodil and the `continuous_compounds/README.md` lines of others; checked by `git diff`: no line about fingolimod, stiripentol or relutrigine changed). The hash above is for `f3f75a5b3` and will differ on current main; rebuild before comparing with the live page.

Not run: `repurposing_view.py check` (no card or receipt was added by me; I changed nothing in the module).

## What I had seen before writing Part A

Seen: the ADV-505 assignment text (it names the watch items, the ADV-500 landing and the addition lengths), the
build output line, the visitor text of the three cards and the HTML tag skeleton with lengths. Not seen: the ADV-500
result, any reviewed_delta, any register row, any primary record, any earlier ADV result, the previous build.
Part A (`ADV-505/PART_A_blind_reading.md`) was written to disk before any of these was opened; predictions
(`ADV-505/PREDICTIONS_before_reading.md`) before the cards were opened.

## Predictions against outcome

| prediction (written first) | outcome |
|---|---|
| 2 of 3 cards carry at least one REPAIR item | **missed**: 3 of 3 (the fingolimod lead was predicted clean) |
| at least one number fails against its primary record | **partly**: no number fails arithmetically (every recomputation matches); one number (2.8 points) reproduces from the dossier's figure-read means but is "no obvious increase" in the source text; one label ("hypothetical") is wrong for a measured input |
| 242 cards; only the three change | **held** |
| counterexample (limits stated with their claims) | did not occur: the limits exist in all three sources and the cards drop or bury them |

## Part A in brief (full text in `ADV-505/PART_A_blind_reading.md`)

Blind questions that the sources then answered: Q-1 closest study = a healthy newborn mouse study, not WWOX (answered);
Q-3 "went from 107.6 to 135.9" = vehicle versus treated groups, not before-after (answered); Q-14 the 60-fold is not
a sponsor-slide row but a peer-reviewed table (the feared contradiction does not exist); Q-16 the 5.63 mV is measured
(a mislabel); Q-18 "broader trial" is broader than the pediatric trial NCT05818553 that is not on the card;
Q-8 the "one primary measurement exists" count has no stated search. Blind concerns the sources did **not** confirm:
a sponsor-slide number in the lead (no); a wrong ratio (no); "higher nominal level" wording on fingolimod (not in
the rendered card; nearest is "the highest of three tested levels", which is correct).

## Part B: every number against its primary record

Retrieval depth: PMC efetch XML with a body element (open full text) for Patnaik, Ashley, Soder, Kartalou, Brunello,
FINGORETT, Kalecky, Zhang; full text through the PubMed route for Kahlig, Berecki, Breton, Mistry; abstract only for
Gu; registry JSON for the trial; Deogracias has no body element in PMC (abstract-only; no card number depends on it).
Ratios recomputed from every printed row: script output in `ADV-505/LOG_recomputation.txt`.

### Fingolimod

| card number | source, locator, replicate unit and species | result |
|---|---|---|
| "approximately 2.8 percentage points of MBP/NFH colabeling", "larger descriptive contrast with neural stem cells" | Zhang 2019 (PMID 30804753, PMC6371042) Fig. 3B-C; healthy newborn mice, postnatal day 14, ventral lumbar spinal-cord white matter, litters (5 per arm per caption); the dossier's figure-read arm means 77.2, 80.0, 81.1, 94.7 give +2.8 and +13.6 | **number reproduces from the dossier's figure-read means; not testable from the figure here (image not read); the text prose reads ~77 vehicle, ~81 fingolimod, ~80 stem cells and "no obvious increase"**. Label: DIFFERENT NUMBER depending on figure or prose (prose gives about 4 points). REPAIR F-1 |
| 76% (Mecp2-null) and 45% (Cdkl5-null) of the vehicle deficit closed, wild-type treatment change subtracted | Patnaik 2020 (PMID 32349283, PMC7247704) Fig. 4 and Fig. 5; cultured mouse cortical neurons, replicate unit neurons pooled over cultures (F 3,560 and F 3,669 imply hundreds of neurons); Mecp2: (38.74 - 26.13 - (42.25 - 41.02)) / (41.02 - 26.13) = 76.4%; Cdkl5: (40.63 - 37.18 - (45.17 - 45.51)) / (45.51 - 37.18) = 45.5% | REPRODUCED both. The unsubtracted values (84.7%, 41.4%) are not on the card; "complete" for Mecp2 is the authors' wording, text: "completely rescued" |
| "within 30 minutes"; "highest of three tested levels" (surface TrkB); "BDNF-scavenging body blocked the coupling" | Brunello 2026 (PMID 42420746, PMC13631143) Fig. 1 and Methods; N2A cells (dimerisation), rat embryonic cortical neurons (phosphorylation, coupling, surface TrkB), three tested levels plus vehicle, 30 minutes; TrkB-Fc blocked the coupling in 18 wells per group | REPRODUCED; card gives neither species nor system (F-4) |
| "male APP/PS1 mice treated from 5 to 6 months", "slice late LTP (slices, three animals per group)", "107.6 to 135.9% of baseline" | Kartalou 2020 (PMID 33255764, PMC7734581) Fig. 3B legend: LTP groups 11/3 (wild-type vehicle), 8/3, 8/3, 8/3 slices/animals; 107.6 = APP/PS1 vehicle, 135.9 = APP/PS1 treated, 133.4 and 116.8 = wild-type vehicle and treated; treatment started at 5-6 months, slices cut at 6-7 months | REPRODUCED as numbers; wording "went from ... to" is wrong for a between-group contrast (F-2); the wild-type treated fall is not mentioned |
| "BDNF and TrkB signalling did not rise" | Kartalou supplementary Fig. S3 (not read by ADV-500 or me; main text states it) | not testable at panel level; limit not on the card (F-6) |
| "preprint ... same direction (treatment from 7 months, tested at 9)" | Kalecky preprint (PMID 39868189, PMC11761635) Methods: 7-month-old mice, four weeks of treatment; figure timeline: two months, tested at 9 months | REPRODUCED; the preprint's own duration conflict (four weeks v two months) is not on the card |
| "six-girl open-label Rett series ... BDNF and the clinical scales did not change" | FINGORETT (PMID 33407685, PMC7789265): six children with Rett syndrome, all female, mean age 11.3 years; conclusion "failed to support an effect on BDNF levels and clinical/imaging outcome" | REPRODUCED. The card's "below the detection of mass spectrometry" qualifies the CSF BDNF **levels** measured by antibody assay, not the association; the card's wording attaches it to the association (F-3) |
| "uncoupling peptide reduced epilepsy after status epilepticus in mice (abstract depth)" | Gu 2015 (PMID 26481038) abstract: the pY816 peptide inhibited temporal-lobe epilepsy and anxiety-like disorder after status epilepticus; the pathology there is *excessive* TrkB activation after injury | REPRODUCED at abstract depth; the card's inference "so raising that coupling is a candidate concern" is outside the abstract's state (F-5) |

### Stiripentol

| card number | source, locator, replicate unit and species | result |
|---|---|---|
| "a monotherapy effect is credible in a young Scn1a heat-challenge model" | `stiripentol/model_comparison.md` (Cao et al., Tables 2-3; six four-week-old Scn1a RX/+ mice, six older; exploratory reconstruction from rounded numbers; no age-matched vehicle; total plasma drug measured only in the older group); Hawkins et al. (PMC5420810) P14-16 Scn1a heterozygotes: 3 of 13 protected at the highest exposure, which exceeded the human reference range; no protection at lower exposure. Disposition file: "plausible" | **overstated: "credible" v "plausible", two limits dropped (S-1)** |
| "5 male 3-month-old APP/PS1 mice ... lactate fell by about 60% and Abeta40 by about 50% against each animal's own 24-hour baseline, no concurrent vehicle arm, no LDH-activity measure, no brain level of the drug" | Ashley 2026 (PMID 42035056, PMC13267632) Fig. 8 text, legend and Methods: n = 5 male mice; 24 h baseline then 24 h after one injection; Abeta40 by ELISA; vehicle group exists only for the separate 9-10-month five-day histology cohort; no LDH assay in the paper; Discussion: "other known mechanisms ... potentiating GABAergic signaling" | REPRODUCED, including all five limits |
| "Its PubMed record (2026-04-25) predates by six months the dated 2026-10-26 negative" | PubMed XML for 42035056: electronic publication date 2026-04-25, entered in PubMed 2026-04-26, received 2025-12-22, accepted 2026-04-16; 2026-04-25 to 2026-10-26 = 6 months | REPRODUCED; "PubMed record" should read "published online" (S-3) |
| "dated 2026-10-26 negative ... lactate half superseded, LDH-activity half stands" | `sada_ldh_precedent_p2a_20261026.md` line 79: "no animal result read here as primary data measures brain LDH activity or lactate after stiripentol", with a W1.3 nuance (two second-hand statements not read at source) | REPRODUCED; the nuance is not on the card (S-3) |
| "One primary measurement of brain lactate after stiripentol exists" | my search: PubMed query `stiripentol AND (lactate OR "lactate dehydrogenase") AND (brain OR microdialysis OR hippocamp*)` on 2026-12-05 -> 11 records: the cited paper; 6 glioma or tumour papers; one review; two zebrafish papers using stiripentol as comparator; one Science commentary; titles and abstract keywords only, none opened at body depth (so my result is a search census, not a read). Held corpus grep (`stiripentol` with `lactate`, analysis/ and research/ outside advisor_pilot): hits are the 2026-10 round files; no further primary brain-lactate measure seen | "exists" is a categorical count without strings, corpus and date on the card (S-2); I found no counterexample but did not open the six tumour papers |
| "13 slices from 5 animals v 11 from 2"; slices spared gamma oscillations at ordinary and lowered glucose | Soder (PMID 41048117, PMC12498266) Fig. 4 legend n/N (slices/animals): glucose plus lactate 13/5, glucose plus lactate plus the transporter blocker 11/2; rat organotypic slice cultures (male pups); also Fig. 2-3 no change; low glucose plus lactate: oscillations in 7 of 13 slices v 11 of 11 at ordinary glucose | REPRODUCED; groups, species and preparation not on the card (S-4); "lactate replaced most glucose": the paper lowers glucose and **adds** lactate, so "replaced" is loose |
| "in rat hippocampus pyruvate rescued the memory deficit of astrocytic-transporter knockdown but not that of the neuronal MCT2 knockdown" | Descalzi 2019 (PMID 31286064) Fig. 2: antisense knockdown, rat dorsal hippocampus, animals; delta lists p = 0.916 and 0.898 for the two non-rescue arms | REPRODUCED from the delta; Descalzi not re-opened by me (delta read at depth by ADV-500) |
| "LDHA/LDHB ratio contrast is positive in organoids and hippocampus and unstable in cortex, from opposite absolute LDHA directions" | GSE156243 / GSE158681 / GSE158682, held `expression.tsv` and ADV-500 `bulk_contrasts_recomputed.tsv`: ratio +0.354 (organoid: 2 control v 4 knockout libraries), +0.347 (hippocampus: 2 v 3), +0.045 with leave-one-out -0.129 to +0.161 (cortex: 4 v 3); LDHA +0.740 (organoid) v -0.541 (hippocampus) | REPRODUCED by two independent computations (the held file and the recompute agree to three decimals); I did not re-run the GEO matrices myself; library counts (2 v 4, 2 v 3, 4 v 3) are not on the card (S-5) |
| "Bulk and pooled neuronal receptor-subunit ratios disagree in WWOX hippocampus" | `model_comparison.md`: bulk Gabra3/Gabra1 log2 ratio rises by 0.506 in knockout hippocampus; nuclear aggregate UMI ratio falls from 0.319 to 0.281 (excitatory) and 0.392 to 0.339 (inhibitory); one pool per genotype | REPRODUCED as direction; subunits, species and "one pool per genotype" not on the card (S-6) |

### Relutrigine

| card number | source, locator, replicate unit and species | result |
|---|---|---|
| "recombinant margin over peak block falls from 60-fold to about two-fold" | Kahlig 2022 (PMID 35037706, PMC9304232) Table 1, human NaV1.6 in HEK-293 cells, wild-type channel, persistent current induced by a sea-anemone toxin; ratios of the fitted midpoints (the paper's "ratio to persistent" column) to the persistent-current midpoint, recomputed by me from the printed midpoints: tonic peak block 60.1, 10 Hz use-dependent block 1.92 (maximum block 75%), voltage-dependent block 2.25 (paper prints 60, 2, 2.2) | REPRODUCED, **not** a sponsor row; the card omits system, the toxin-induced persistent current and that "margin" is a potency ratio, not a safety margin (R-1). The midpoints themselves are drug concentrations and are not written here |
| "persistent current of 4.86% of peak against 1.06% for wild type, a 12.8 mV shift of the inactivation midpoint, faster recovery, unchanged peak density", "human NaV1.2 in CHO cells" | Berecki 2024 (PMID 38939966, PMC11706276) Table 1: F1651C 4.86 +/- 0.57 (n 7) v wild type 1.06 +/- 0.29 (n 22), ratio 4.58; inactivation midpoint -38.92 v -51.70, a **depolarising** shift of 12.78 mV; recovery time constant 0.67 v 1.19 ms (shown as faster); peak density 461.5 v 458.3 (not different); adult SCN2A isoform, CHO cells | REPRODUCED; direction of the shift not on the card (R-4) |
| "20% lower peak raises the ratio 1.25-fold" | 1/0.8 = 1.25 | REPRODUCED |
| "5.63 mV resting depolarisation ... published P14-15 and P21-24 inactivation fits ... about 5% and 13% (1% and 4%)" | Breton 2021 (PMID 34634460, PMC8609180) Table 1: layer II/III pyramidal resting potential -79.25 +/- 1.99 (13 cells, 5 animals, control) and -73.62 +/- 1.36 (40 cells, 15 animals, neuron-specific Wwox knockout), P13-17, 5.63 mV; Mistry 2014 (PMID 24434335, PMC3968814) Table 4 wild-type F1 hippocampal pyramidal neurons: P14-15 midpoint -58.2 slope 6.4; P21-24 -65.2, 7.3; 10 neurons each. Recomputed Boltzmann availability: relative loss 4.82% and 12.89% (absolute 4.65 and 11.25 points); with a 10 mV more negative resting potential 1.08% and 3.99% | REPRODUCED as **relative** losses; the 5.63 mV is a **measured** difference, so "hypothetical inputs" mislabels it (R-2); relative v points not stated |
| "NCT07010471 (phase 3, placebo-controlled, primary outcome seizure frequency at 16 weeks) ... active, not recruiting on 2026-12-05, last updated 2026-08-04, primary completion estimated 2026-12, no results, its record does not name WWOX" | ClinicalTrials.gov API v2, retrieved by me 2026-12-05: status ACTIVE_NOT_RECRUITING; last update posted 2026-08-04 (submitted 2026-07-31); primary completion 2026-12 (estimated), completion 2027-11 (estimated); phase 3; quadruple masking; estimated enrolment 160; ages 2 to 65 years; condition "Developmental and Epileptic Encephalopathy"; primary outcome seizure frequency v placebo at 16 weeks; hasResults false; the string "WWOX" absent from the whole JSON | REPRODUCED; the card does not say the trial is a broad DEE trial or what "broader" is broader than (R-3) |
| "SEC and sponsor hosts returned HTTP 403; route stopped" | delta section 4; not re-fetched (a 403 is a result and the route is stopped) | carried as recorded; not retested |

Numbers that failed: none arithmetically. Numbers whose **reading** the source does not support as worded: the fingolimod 2.8 points (F-1), the stiripentol "credible" (S-1), the relutrigine "hypothetical" input (R-2).

## REPAIR items (exact sentence, exact fix; ADV decides; I changed nothing)

Ordering within each card: the first item is the one to repair even if nothing else is done.

### Fingolimod (card id `analysis-fingolimod`; text sits in `continuous_compounds/README.md` and the card data it feeds)

- **F-1 (lead).** Sentence: "In the closest developmental study fingolimod alone added approximately 2.8 percentage points of MBP/NFH colabeling, with a larger descriptive contrast alongside transplanted neural stem cells."
  Problem: "added" claims an effect; the source (Zhang 2019, prose of Fig. 3) says "no obvious increase in myelination" with fingolimod alone, the 2.8 is a difference of means read from a figure, the system is healthy newborn mice (spinal-cord white matter at postnatal day 14), not WWOX.
  Fix: "In healthy newborn mice (spinal-cord white matter at postnatal day 14) fingolimod alone differed from vehicle by 2.8 percentage points of axons colabeled for myelin basic protein and neurofilament (means read from a figure; the authors report no obvious increase), and by 13.6 points when transplanted neural stem cells were also given. This is not a WWOX preparation."
- **F-2.** Sentence: "slice late LTP (slices, three animals per group) went from 107.6 to 135.9% of baseline". Fix: "late long-term potentiation in slices was 107.6% of baseline in vehicle-treated and 135.9% in fingolimod-treated APP/PS1 mice (8 slices from three animals in each group); in wild-type mice treatment gave 116.8% against 133.4% for vehicle, not significant".
- **F-3.** Sentence: "an association of CSF BDNF with the scores, below the detection of mass spectrometry, was left out of the round." Fix: "In the same series CSF BDNF measured by immunoassay was associated with the clinical scores, but the authors could not confirm those levels by mass spectrometry (they were below its detection threshold); this association is not used here." Drop "the round".
- **F-4.** Sentence: "The parent drug raised TrkB dimerisation, Y816 phosphorylation and TrkB-PLC-gamma1 coupling within 30 minutes and lowered surface TrkB at the highest of three tested levels". Fix: prefix "In mouse N2A cells that overexpress TrkB (dimerisation) and rat embryonic cortical neurons (the other readouts), ...".
- **F-5.** Sentence: "so raising that coupling is a candidate concern, not a benefit". Fix: "...; whether raising that coupling matters outside that post-injury state is untested."
- **F-6 (order of limits).** Move "None of this is a WWOX preparation" from the last sentence of the additions to the first sentence of the additions and add "healthy or non-WWOX mouse and rat preparations" to the lead; add after the TrkB/BDNF sentence "(the main text reports it; the supplementary panel was not read)". Gloss or drop undefined terms in the lead: "MBP/NFH", "first-sheath", "active phosphate", "late LTP".

### Stiripentol

- **S-1 (lead).** Sentence: "A monotherapy effect is credible in a young Scn1a heat-challenge model."
  Fix: "A monotherapy effect on the heat-seizure threshold is plausible, not established, in young Scn1a mutant mice (six mice per age group, reconstructed from rounded published numbers, no age-matched vehicle); an independent laboratory found protection only at an exposure above the human reference range."
- **S-2.** Sentence: "One primary measurement of brain lactate after stiripentol exists:". Fix: "One primary measurement of brain lactate after stiripentol was found (PubMed search 2026-12-05 `stiripentol AND (lactate OR \"lactate dehydrogenase\") AND (brain OR microdialysis OR hippocampus)`, 11 records, six of them tumour papers not opened at body depth; two second-hand reports of brain LDH change remain unread at source):".
- **S-3.** Sentence: "Its PubMed record (2026-04-25) predates by six months the dated 2026-10-26 negative, so that negative's lactate half is superseded and its LDH-activity half stands." Fix: "The paper was published online on 2026-04-25, six months before the earlier search note of 2026-10-26 that found no primary animal measurement of brain LDH activity or lactate after stiripentol; the lactate part of that note is superseded, the LDH-activity part stands."
- **S-4.** Sentence: "In hippocampal slices, ... (13 slices from 5 animals v 11 from 2)". Fix: "In rat organotypic hippocampal slice cultures, ... suppressed them when lactate was added at low glucose (13 slices from 5 animals without the blocker, 11 slices from 2 animals with it)". Replace "lactate replaced most glucose" with "glucose was lowered and lactate added".
- **S-5.** Sentence: "The LDHA/LDHB ratio contrast is positive in organoids and hippocampus and unstable in cortex, ...". Fix: define the contrast and the units: "The LDHA/LDHB transcript ratio (knockout minus control, log2, bulk RNA) is positive in human organoids (4 knockout v 2 control libraries) and mouse hippocampus (3 v 2) and changes sign when one library is left out in mouse cortex (3 v 4)".
- **S-6.** Sentence: "Bulk and pooled neuronal receptor-subunit ratios disagree in WWOX hippocampus." Fix: "In WWOX-knockout mouse hippocampus the GABRA3/GABRA1 transcript ratio rises in bulk tissue and falls in two nuclear pools (one pool per genotype)."
- **S-7 (structure).** The 1,645-character lead holds all additions and the disposition sentence ("parked for pediatric trial priority" in the register text) is absent from the visible text; the other two cards hold their additions behind "Evidence and scientific detail". Fix: move the additions into the collapsed block and restore a one-sentence disposition in the lead.

### Relutrigine

- **R-1 (lead).** Sentence: "The recombinant margin over peak block falls from 60-fold to about two-fold as channel state changes." Fix: "In human NaV1.6 channels expressed in HEK-293 cells (persistent current induced by a sea-anemone toxin, wild-type channel), the potency ratio of peak-current block to persistent-current block falls from 60-fold at rest to about two-fold with repeated or inactivated-state stimulation; a laboratory ratio, not a safety or therapeutic margin."
- **R-2.** Sentence: "Arithmetic on hypothetical inputs, not a measurement: ... a 5.63 mV resting depolarisation applied to published P14-15 and P21-24 inactivation fits from another mouse preparation lowers initial availability by about 5% and 13% (1% and 4% with an illustrative 10 mV offset)." Fix: "Arithmetic combining two measured sets from different mouse preparations, not a measurement: the 5.63 mV resting-potential difference between neuron-specific Wwox-knockout and control cortical pyramidal neurons (postnatal days 13-17) applied to the inactivation curves of wild-type hippocampal pyramidal neurons (postnatal days 14-15 and 21-24, Dravet-model littermates, room temperature) lowers initial channel availability by about 5% and 13% in relative terms (about 1% and 4% if the resting potential is assumed 10 mV more negative)."
- **R-3.** Sentence: "The broader trial NCT07010471 (...)". Fix: "The phase 3 placebo-controlled trial NCT07010471, in a broad group of developmental and epileptic encephalopathies (ages 2 to 65 years; primary outcome seizure frequency at 16 weeks), was active, not recruiting on 2026-12-05 ... its record text does not contain 'WWOX' (checked 2026-12-05)." Remove "broader" or name the pediatric trial it is broader than.
- **R-4.** Sentence: "so the variant is classed persistent-current-raised without the sponsor slide." Fix: "a 12.8 mV depolarising shift ... so the persistent-current rise of this variant rests on a peer-reviewed table, not on a sponsor slide." Introduce the sponsor slide before it is used: "Sponsor presentation rows (a wild-type channel system, a recovery protocol) could not be checked: the SEC filing and the sponsor's site returned HTTP 403 on 2026-12-05; they are not used." Write "US Securities and Exchange Commission filing" for "SEC".
- **R-5 (structure).** No strand line (the other two cards have one); the disposition is printed twice (lead and detail), as on fingolimod. Fix: add a strand line; keep the disposition once.

## Observation outside the three cards (not a REPAIR for ADV-505; flagged, not edited)

Two links on these cards lead to repository dossiers that print drug-level figures the operator's dose-line forbids
elsewhere: `continuous_compounds/relutrigine/state_selectivity_and_disposition_20261127.md` (a table of nominal midpoints,
a "historical ... mg cohort" phrase at line 33 and plasma ranges) and `continuous_compounds/fingolimod/development_and_disposition_20261127.md`
(a plasma, CSF and brain amount paragraph at line 22). `dose_scan.py` scans the Pages build, not these linked files, and the
ADV-476 source scan did not list these two paths among its 29 strict-hit files. I did not write the figures here. ADV may want
to decide whether the card's links should point to those files; I took no action.

## Validation rule

| element | content |
|---|---|
| decision named | whether the three cards deploy as they are or through a repair round; the expected live section hash |
| minimum useful result | a yes/no per card on "carries a REPAIR item" with the exact sentence and fix: given above (3 of 3 yes) |
| GO action | send the REPAIR items F-1..F-6, S-1..S-7, R-1..R-5 to an integration window (not me) as a repair round; rebuild; re-run `section_check.py` and `dose_scan.py`; expected changed cards: exactly these three |
| NO-GO consequence | deploying as built (`66f566d0...`) puts three lead statements live that are stronger than their sources (F-1, S-1) or mislabel an input (R-2) |
| inconclusive use | if ADV disputes F-1: the dispute is about whether a difference of figure-read means should be written as "added" when the authors' prose says "no obvious increase"; the Zhang figure image was not read by me, so a figure-level re-read would settle only the 2.8, not the wording |

## Files in `ADV-505/`

`PREDICTIONS_before_reading.md`, `PART_A_blind_reading.md`, `LOG_section_check_prev_vs_new.txt`, `LOG_dose_scan_new_build.txt`, `LOG_recomputation.txt`.
Source files fetched for reading live outside git in the job tmp folder (not committed): PMC XML, trial JSON, PubMed XML.
