# ADV-383 result: AMPA-receptor modulation on the oligodendrocyte lineage and myelination, evidence map for perampanel (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, regimen, mg/kg, concentration or exposure figure of any drug anywhere in this folder. Open material only (PubMed, PMC, Europe PMC, held files). No mandate bound. One delegate (sonnet, effort medium, one dispatch); its table is kept unedited beside this file as `DELEGATE_TABLE_ADV383_AS_DELIVERED.md` and is CORRECTED below where I read the sources myself.
Predictions were fixed before the search: `PREDICTIONS_ADV383_SCI_20261203.md`.
Cost (session_model_census --json, SCI window, 40 turns, model sonnet-5-5): peak context 155k, cache read 3.39M, cache creation 145k, output 41k tokens; plus one delegate (sonnet, medium): 155k subagent tokens, 33 tool uses, about 3 minutes.

## Decision first

1. **The balance of evidence, by model class, is not one direction.** Block of AMPA receptors is favourable (oligodendrocyte survival, myelin) in acute injury or inflammatory models, neutral in one healthy developing-slice model, and unfavourable where the receptor is removed from the oligodendrocyte lineage during development. Tally in section 2.
2. **There is no report of perampanel in a healthy developing, hypomyelination, remyelination or toxin-demyelination model with an OPC-stage or myelin readout.** Perampanel's myelin evidence is four records: one injury model in a preterm rabbit (favourable, n=5 per group in the held read), two adult rat status-epilepticus papers (seizure-confounded, one body-read here), one EAE paper with an immune mechanism and no myelin readout stated in its abstract.
3. **For RP-054 and P10 the sign of the effect on the OPC stage ratio is predicted OPPOSITE by the two best-founded routes, so the direction of perampanel is undecided, not neutral by cancellation.** Cell-autonomous loss of AMPAR input in the lineage (Kougioumtzidou 2017) predicts the progenitor-to-differentiating ratio goes UP (differentiating cells fewer, progenitors unchanged). Reduction of network activity in healthy early cortex (held Glia 2026 reading) predicts the ratio goes DOWN (progenitor fraction lower, later-stage fraction higher). A pre-onset perampanel arm is informative only if its stage-ratio sign is read against an arm with a different mechanism (an anticonvulsant that does not act on AMPA receptors), which RP-054 already specifies as "an anticonvulsant arm".
4. **Portfolio wording supported by this map:** perampanel carries a myelin **caution and an opportunity, both unproven in the Wwox setting**: caution from the genetic datum (about a quarter fewer oligodendrocytes after constitutive lineage-wide loss of AMPAR input), opportunity from injury models (rabbit). It does not carry a myelin-rescue claim. Both statements are model-class level, no individual-level reading, no treatment advice.

## 1. Predictions scored (from PREDICTIONS_ADV383_SCI_20261203.md)

| # | Prediction | Result |
|---|---|---|
| 1 | Favourable/neutral records concentrate in injury or inflammatory models, mostly non-perampanel | HELD: the favourable records are injury or inflammatory (NBQX or a GluA2-directed small molecule); perampanel favourable in one (rabbit) |
| 2 | Healthy developmental block: few records, unfavourable or neutral | HELD: Kougioumtzidou (unfavourable, genetic), Hamilton (neutral, slice), Fannon (mixed, abstract); none in vivo pharmacological |
| 3 | Perampanel-specific myelin records under 6; none in developmental-seizure or Wwox model | HELD: 4 myelin-relevant plus 1 without myelin readout |
| 4 | Almost no record matches P7-P17 in vivo with a pharmacological block and an OPC stage readout | HELD, and stronger: none found (section 3) |
| 5 | Overall NEUTRAL-TO-UNCERTAIN with caution | HELD, with a refinement not predicted: the two routes give opposite predicted signs of the stage ratio (decision 3) |
| Counterexample | Healthy developing in vivo pharmacological AMPAR block altering oligodendrocyte number or myelin | NOT FOUND (negative: section 5), so the prediction was not broken |

## 2. Evidence table (18 records, each with PMID)

Direction is for the AMPAR-block arm. Unit n and species are stated beside each number. Depth: **BODY** = results text and legends of the full text read by me this session; **BODY-held** = body read by an earlier window and held in this repository, not re-read here; **ABSTRACT** = abstract only. No concentration is given, by design.

| # | PMID (DOI; PMC) | Record | Species, age, model | Block | Readout, comparator, unit n | Direction | Depth, locator |
|---|---|---|---|---|---|---|---|
| 1 | 28608780 (10.7554/eLife.28080; PMC5484614) | Kougioumtzidou 2017 | mouse; lineage-conditional and germline knockouts; P3 to P70, key time P14 | genetic: GluA2 (Sox10-Cre), GluA3 null combined with GluA2 loss, triple GluA2/3/4 | Pdgfra+ OPC density unchanged P3-P70 (n=14 per group at P14, trend to transient reduction at P14); Enpp6+ newly differentiating density about 26% lower (Fig 7D, p=0.004, Mann-Whitney); about 25% fewer oligodendrocytes and about 20% fewer sheaths (abstract); littermate controls | UNFAVOURABLE (cell-autonomous, constitutive) | BODY: abstract, results on Fig 3 and Fig 7, legends 7 and 7-S2 |
| 2 | 42334020 (10.1002/glia.70157; PMC13288302) | Glia 2026 | mouse cortical slices from P4 pups, 8 days in culture; chemogenetic and TTX activity reduction; NBQX arm | activity reduction (TTX, Gi) and AMPA/kainate block (NBQX); AMPA add-back | held reading, Fig 5C, percentage points of Olig2+ cells, each against matched control: TTX PDGFRa -31.8, BCAS1 +7.6, PLP +16.4; Gi -2.1, -9.0, +23.6; NBQX -11.6, +0.7, +24.3; n 8 to 12 mice (Fig 5C), 8 (Fig S5C); Gi and NBQX controls near-identical, independence unverified | MIXED: early PLP-positive fraction up; add-back lowers PLP and raises BCAS1; says nothing on survival or lasting sheaths | BODY-held (SCI_CODEX read, `perampanel_developmental_activity_20261123/README.md`); abstract only here |
| 3 | 26985043 (10.1523/JNEUROSCI.4329-15.2016; PMC4792944) | Dohare 2016 | preterm rabbit, glycerol intraventricular haemorrhage; readout day 14 | perampanel (intramuscular) and NBQX | held read: MBP area and MBP and MAG protein higher than vehicle, n=5 per group for myelin measures; GFAP and vimentin stay high; no healthy treated group in Fig 8; apoptotic-OPC and cytokine lowering are NBQX measures only (abstract) | FAVOURABLE (injury, perampanel direct) | BODY-held (Fig 8, `perampanel_20261122/README.md`); abstract re-read here; PMC page returned a challenge page and Europe PMC an HTTP 500 to me, so not re-read |
| 4 | 31340538 (10.3390/ijms20143596; PMC6678113) | Tochigi 2019 | rat, lde/lde (13-bp frameshift in exon 9, Wwox-deficient, not "null"); PND 5, 10, 15, 21 | none (baseline) | MBP and CNP lower; APC-positive mature oligodendrocytes lower PND 15-21 (Fig 4H,I), sections from at least three rats; seizures and ataxic gait after PND 16 per the paper | not applicable; baseline hypomyelination whose timing overlaps seizures | BODY (held full text, results and discussion) |
| 5 | 27796063 (10.1002/glia.23093; PMC5214060) | Hamilton 2017 | mouse Sox10-GFP organotypic cortical slices, cut P8, drug days 3-14 in vitro | NBQX | Sox10-GFP cell number no change (Fig 2A,B); neurofilament -3 percent (P=0.81); MBP no change (delegate: +4 percent, P=0.75); slices pooled from 2 to 3 animals per experiment (Fig 3H: 2 experiments of 2 animals); untreated slices; mainly a GABA-A paper | NEUTRAL | BODY (NBQX passages and Fig 2, 3H legends re-read here) |
| 6 | 25739948 (10.1002/glia.22799) | Fannon 2015 | rodent cerebellar slice cultures (species not read) | AMPAR / activity block | OPC morphology, proliferation, differentiation, MBP, myelination (abstract) | MIXED leaning UNFAVOURABLE for myelination | ABSTRACT; no PMC id by id conversion; full text not reached |
| 7 | 11125001 (10.1523/JNEUROSCI.20-24-09235.2000; PMC6773002) | Follett 2000 | rat pups, hypoxia-ischaemia at P7; intracerebral AMPA | NBQX | loss of immature and MBP-expressing oligodendrocytes attenuated (abstract); n not read | FAVOURABLE (acute injury) | ABSTRACT; PMC page returned a challenge page and Europe PMC an HTTP 500 to me (results, not worked around) |
| 8 | 10613826 (10.1038/71555) | Pitt 2000 | adult mouse, EAE | NBQX | oligodendrocyte survival up; lesion size and inflammation unchanged (abstract) | FAVOURABLE (inflammatory demyelination) | ABSTRACT |
| 9 | 10613825 (10.1038/71548) | Smith 2000 | rat and other species, acute and relapsing EAE | AMPA antagonists | clinical score; no myelin outcome in the abstract | NEUTRAL for myelin (not tested) | ABSTRACT |
| 10 | 15130951 (10.1093/brain/awh156) | Kanwar 2004 | mouse, advanced chronic EAE | NBQX combined with other agents | oligodendrocyte survival and remyelination with the combination; NBQX-alone effect not separable | FAVOURABLE but confounded | ABSTRACT |
| 11 | 11205156 (10.1007/978-3-7091-6301-6_27) | Werner 2000 | mouse, acute EAE | NBQX | oligodendrocyte survival, axonal damage | FAVOURABLE; same group and model as row 8, probable overlap, do not count twice | ABSTRACT |
| 12 | 38064562 (10.1126/sciadv.adj6187; PMC10708182) | Zhai 2023 | mouse, EAE and cuprizone, adult | small molecule directed at GluA2, described as not blocking basal transmission (not a classical antagonist) | myelination, neurological function (abstract); cuprizone rotarod arm n=10 per group (legend) | FAVOURABLE (toxin and EAE); mechanism class differs from perampanel | ABSTRACT plus legend sentences read here (not a body read) |
| 13 | 40498853 (10.1126/scitranslmed.ads6434) | Wasser 2025 | mouse EAE (two strains) and human blood | perampanel | disease severity and T-cell egress; no oligodendrocyte or myelin readout in the abstract; benefit attributed to immune route | NEUTRAL for myelin (not tested) | ABSTRACT |
| 14 | 41766232 (10.4103/ijp.ijp_484_25; PMC13004574) | Sarangi 2026 | adult male Wistar rat, lithium-pilocarpine status epilepticus; EM at day 17 and day 29 | perampanel arm, vitamin D3 and combinations | EM grade of hippocampal myelin sheath damage and axons, n=3 per group (Fig 4 legend); text: myelin sheath and axonal integrity unaffected on day 17, deteriorated significantly by day 29 except in combination groups; abstract says vitamin D3 alone attenuated, text says combination groups only (they disagree); seizure suppression confounds | NEUTRAL for perampanel alone | BODY (ultrastructure paragraph, Fig 4 legend); graph not quantified |
| 15 | 43033961 (10.1016/j.brainres.2026.150645) | Sinha 2026 | adult Wistar rat, status epilepticus | perampanel in combination with PPAR agonists | myelin-sheath damage lower in drug-treated groups, not assignable to perampanel | NEUTRAL (confounded) | ABSTRACT |
| 16 | 41781676 (10.1038/s43587-026-01071-9) | Gao 2026 | mouse, lineage-conditional ACSS2 loss; development, adult, injury | indirect: lowers Gria2 expression | OPC pool and remyelination lower, described as acting through Gria2 | UNFAVOURABLE (indirect); abstract says Gria2 drives OPC proliferation, which conflicts with row 1 (proliferation unchanged); unresolved | ABSTRACT |
| 17 | 17342781 (10.1002/jnr.21245) | Redondo 2007 | rat fetal striatal neural stem cell cultures | AMPAR antagonist against agonist stimulation | BrdU in O4+ precursors | UNFAVOURABLE for precursor proliferation (in vitro) | ABSTRACT |
| 18 | 37428632 (10.1016/j.celrep.2023.112784; PMC10566302) | Yoon 2023 | mouse, forebrain deletion of a neurodevelopmental-disorder gene in cortical excitatory neurons and oligodendrocytes (Emx1-Cre); seizures | perampanel | cortical neuronal activity restored, partial survival rescue; no myelin or OPC readout in the abstract | NOT TESTED for myelin | ABSTRACT |

Not placed (candidates for the next reading): 29175488 Wang 2018 (OPC differentiation in epileptiform conditioned medium; antagonist identity and direction unclear in the abstract); 21880926 De Biase 2011 (NMDAR deletion in OPCs, AMPAR up-regulated); 25821912 Zonouzi 2015 (GABA-A, not AMPAR, in neonatal white-matter injury); 25130621 Bernal-Chico 2015 (indirect, AMPA excitotoxicity in EAE and toxin demyelination); 18579741 Manning 2008 (NMDAR block in preterm white-matter injury); 42865667 Tan 2026 (review).

## 2b. Held or new, row by row (ADV coordination note of 2026-12-03; the SCI_CODEX packages were read before the search and none of their panels was recomputed)

| Rows | Status | Where held |
|---|---|---|
| 1 (28608780 eLife 2017) | held as a one-line citation (the Enpp6+ figure, about 26 percent); body now read here: Pdgfra+ density unchanged P3-P70 (n=14 per group at P14), absolute counts and the 25 percent survival loss | `perampanel_20261122/README.md` |
| 2 (42334020 Glia 2026) | held in full (Fig 5C and S5C values) | `perampanel_developmental_activity_20261123/README.md` |
| 3 (26985043 rabbit) | held (Fig 8, n=5 per group, no healthy treated group) | `perampanel_20261122/README.md` |
| 4 (31340538 Wwox rat) | held; new here: ages PND 5-21, APC counts PND 15-21, seizure onset after PND 16, lde/lde frameshift not null | `perampanel_20261122/README.md`, `fulltext_dossiers/PMID31340538.md` |
| 5 to 18 | new (not found in the five perampanel packages by name or PMID: Hamilton 2017, Fannon 2015, Follett 2000, EAE records, Zhai 2023, the adult status-epilepticus papers, Wasser 2025, Gao 2026, Redondo 2007, Yoon 2023) | none |
| Section 3 (age-window match) and section 4 (opposite predicted signs of the stage ratio) | new | none |

Tally by model class, rows 8 and 11 counted once: injury, hypoxic or inflammatory (rows 3, 7, 8, 10, 12): 5 favourable; healthy developmental, genetic, slice or culture (rows 1, 5, 6, 16, 17): 3 unfavourable (rows 1, 16, 17), 1 mixed-unfavourable (row 6), 1 neutral (row 5); perampanel in a seizure model (rows 14, 15): neutral; immune or untested (rows 9, 13, 18): no myelin result. Counts of records are not weights: units differ (animals, slices, cultures), most rows are abstract depth, and several rows are one laboratory's NBQX work in 2000 to 2004.

## 3. Age gap against the P7-P17 window in the Wwox lines

| Window of the record | Rows | Matches P7-P17 in vivo with a pharmacological block and an OPC stage readout? |
|---|---|---|
| P3-P70 in mouse, constitutive lineage-wide genetic loss | 1 | Overlaps in age; genetic, constitutive, lineage-autonomous; not a reversible systemic drug |
| P4 slices plus 8 days in culture; P8 slices plus up to 14 days in culture | 2, 5 | Overlaps in age equivalent; ex vivo; no seizures; fraction (row 2) or cell number (row 5) readouts |
| P7 rat acute hypoxia-ischaemia | 7 | Age match; acute injury, not seizure-driven development |
| Preterm rabbit, day 14 after haemorrhage | 3 | Species and developmental stage differ; injury; the only direct perampanel myelin datum |
| Adult rat and adult mouse | 8, 9, 10, 11, 12, 13, 14, 15 | No match |
| Wwox rat PND 15-21 | 4 | Baseline phenotype is measured at and after the first seizures (after PND 16), so these data cannot separate a pre-seizure block from a seizure consequence (the P10 question) |

**Result: no record places a reversible pharmacological AMPAR block in vivo in a healthy rodent between P7 and P17 with an OPC-stage readout.** That gap is what RP-054's pre-onset arm would fill.

## 4. What it means for RP-054 and P10

Readout: OPC stage ratio (progenitor Pdgfra+ to differentiating Enpp6+, BCAS1+ or CC1+); unit animal or litter; mouse or rat pups P7-P10, before first seizure. Two explanations, the predicted observable and the counterexample:

| Route | Source | Predicted shift under AMPAR block | Observable that would show it | Counterexample |
|---|---|---|---|---|
| E1, cell-autonomous trophic loss | row 1 (mouse, constitutive) | Differentiating cells fewer by roughly the size seen genetically (about a quarter), progenitor density unchanged, ratio up; no change in proliferation | Pdgfra+ density flat, Enpp6+ or CC1+ density lower, EdU fraction flat | Differentiating density unchanged or higher under systemic block |
| E2a, activity reduction, healthy early cortex | row 2 (slices) | Progenitor fraction down, later-stage fraction up, ratio down | PDGFRa+ share of Olig2+ lower, PLP+ share higher at an early stage | Ratio up, or no change in a preparation whose firing is measurably lower |
| E2b, protection from excitotoxic overload | rows 3, 7, 8 (injury) | Only if the Wwox-null pup has an injurious glutamate overload before onset; then survival of new oligodendrocytes up | Fewer apoptotic OPCs, more Enpp6+ cells | No change in apoptotic OPC count or Enpp6+ density |
| Neutral | row 5 | No change in cell number or MBP | Intervals narrow enough to exclude a 20-26 percent change | A change of that size either way |

- **Would AMPAR block help, hurt or be neutral for the OPC stage ratio? Undecided by the open record.** E1 and E2a predict opposite signs; E2b is conditional on an injury state that no held Wwox datum demonstrates before onset (the held bulk cortex reading shows a lower, not higher, activity-response panel at P17, `perampanel_20261122/README.md`). A single perampanel arm cannot choose between them; the stage-ratio sign relative to a non-AMPA anticonvulsant arm can, and the same animals can carry absolute counts of Pdgfra+ and Enpp6+ cells, which separate "ratio" from "loss".
- **Ratio versus function:** row 1 shows loss of new oligodendrocytes without a change in synthesis per cell (abstract), so a ratio shift needs absolute counts and sheaths per surviving cell before it is read as a myelin effect (as `perampanel_20261122` already says).
- **P10 (myelin deficit upstream of seizures):** the Wwox rat shows reduced mature oligodendrocytes PND 15-21 (row 4), at or after seizure onset; no open datum puts the OPC stage ratio before onset in any Wwox line (ADV-365 P10 stays UNTESTED; unchanged by this result).

## 5. Absence sentences, with date, corpus and query

All 2026-12-03, PubMed through the MCP tool, plus my own reads of PMC and Europe PMC XML. "Not found after these searches" is a limit of the corpus searched, not proof of absence.
- Perampanel combined with the toxin demyelination model: 0 hits.
- Perampanel with myelin: 4 hits (two adult rat status-epilepticus papers, one case series, the rabbit paper); with oligodendrocyte: 2 hits (rabbit, the gene-deletion seizure paper); with multiple sclerosis: 6 hits, one of which tests perampanel in EAE (row 13); the others are news items, an adverse-event review and a retrospective epilepsy series (titles checked by me).
- Talampanel, GYKI-type compounds and selective calcium-permeable AMPAR blockers with a myelin readout: nothing found by the delegate (PubMed; 17 and 12 hits screened by title and, for 12, abstract). Europe PMC full-text search with synonyms was not run; this is the weakest part of the negative.
- Developmental (P0-P21) in vivo pharmacological block in a healthy rodent with an oligodendrocyte readout: none found (delegate: 0 hits for the activity-and-AMPAR query; the searches above).
- Two first-pass queries were mis-parsed by the search tool (operator precedence) and returned about 180 thousand hits; their results are discarded and not counted as searches of the topic.

## 6. Corrections to the delegate table (kept unedited beside this file)

- Row 4 (Tochigi): ages were "not read"; they are PND 5, 10, 15, 21, with APC counts PND 15-21 and seizures after PND 16 (my read of the held full text).
- Row 5 (Hamilton): NBQX statement confirmed by me in results and legends.
- Row 6 (Sarangi): text and abstract disagree on vitamin D3 alone; the perampanel-alone arm is among the "ASMs alone" groups whose myelin integrity worsened by day 29 (graph not quantified).
- Row 1 (Kougioumtzidou): now BODY; Pdgfra+ density unchanged P3-P70 (n=14 per group at P14), Enpp6+ density about 26 percent lower (Fig 7D, p=0.004).
- Row 15 (Gao 2026) against row 1: abstract-level conflict on whether AMPAR signalling drives OPC proliferation; unresolved, not used for a direction.
- The delegate's depth labels were not inflated: its two BODY rows are confirmed (27796063, 41766232).

## 7. Next reads (ranked by what they could change) and a proposed dated line for ADV

1. Follett 2000 (row 7) and Pitt 2000 (row 8) bodies: age, n and whether the oligodendrocyte change is an absolute loss; the injury evidence base for E2b.
2. Fannon 2015 (row 6) body: the only record where AMPAR block raises OPC differentiation and lowers myelination in the same preparation.
3. Zhai 2023 (row 12) body: why a GluA2-directed non-antagonist is favourable.
4. Europe PMC full-text search with synonyms, for the weakest negative.

Proposed dated line for the RP-054 / perampanel portfolio rows (ADV places it; I did not edit them): "ADV-383 (2026-12-03, SCI): AMPAR block on the oligodendrocyte lineage is favourable in injury and inflammatory models (NBQX; perampanel in preterm rabbit haemorrhage), unfavourable under constitutive lineage-wide genetic loss in mouse (about a quarter fewer oligodendrocytes, Enpp6+ density about 26 percent lower, OPC density unchanged), neutral in one P8 slice model; no perampanel report in a healthy developing, hypomyelination or toxin-demyelination model found (PubMed, 2026-12-03). The predicted sign of the OPC stage ratio under block is opposite by two routes (up under cell-autonomous loss, down under activity reduction); the pre-onset arm needs a non-AMPA anticonvulsant comparator and absolute counts. Perampanel myelin status: caution and opportunity, both unproven in Wwox."

## Provenance and cost

Read by me: held Tochigi full text; Europe PMC XML for PMC5484614, PMC5214060, PMC13004574 and (legend sentences only) PMC10708182; held perampanel dossiers of 2026-11-22/23; ADV-365 premise P10; RP-054 row. Challenge page or HTTP 500 (recorded, not worked around): PMC4792944 and PMC6773002. Source copies are in the job temp folder, not in git.

> **Correction lines, 2026-12-03 (ADV-396, SCI; the text above is kept as written).**
> 1. Row 3 (rabbit, PMID 26985043), line "BODY-held", the phrase "in the held read" in Decision 2, and Section 2b: the depth is ABSTRACT. No receipt exists for the PMID (ledger status, 2026-12-03), the SCI_CODEX dossier states it claims no new full reading, and four access routes failed in ADV-386. The n = 5 per group and the Fig 8 reading are the SCI_CODEX figure-level reading, carried by label.
> 2. Row 2 (Glia 2026, PMID 42334020), "BODY-held": the held items are a partial receipt (FTR-20261107-42334020-95) and the SCI_CODEX bar reading of Fig 5C; ADV-386 read the Results text, figure images not viewed. Depth: BODY-partial.
> 3. Decision 3 and the Section 4 table (E2a "progenitor fraction lower, ratio DOWN"): the progenitor fall is the slice fraction only. In vivo P2 to P8 (mouse, 7 and 8 animals) progenitors are unchanged and premyelinating cells are up (ADV-386). Both routes leave progenitors flat and differ in the sign of the absolute newly-formed count; read the numerator, not the ratio. The same paper has a direct NBQX arm, which "activity reduction" understated.
> 4. Section 6: "Row 6 (Sarangi)" and "Row 15 (Gao 2026)" use the delegate's numbering; in the table of Section 2 they are rows 14 and 16 (row 6 is Fannon 2015).
> 5. Rows 12 (Zhai 2023) and 18 (Yoon 2023): depth upgraded to BODY-partial by ADV-386 (Yoon: no lineage or myelin string outside the abstract); no sign changed.
