# ADV-386 result: perampanel and the oligodendrocyte lineage, body reads, new records and a design that can reject the opposite-sign prediction (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, regimen, mg/kg, concentration or exposure figure of any drug anywhere in this folder (sources print some; none was copied). Open material only (PubMed, Europe PMC, NCBI efetch, OpenAlex metadata, held files). No mandate bound, mandate_watch not touched, SCI_CODEX not contacted (its two perampanel dossiers were read only), no spend, no outside contact, no external report (no report hash applies).
Predictions were fixed before any read or search: `PREDICTIONS_ADV386_SCI_20261203.md` (commit 82c163351). One delegate (sonnet, effort medium, one dispatch, Europe PMC search): its table is kept unedited as `DELEGATE_TABLE_ADV386_SEARCH.md`; the quotes I use from it were checked against the source (section 5).
Cost (session_model_census --json, SCI window, 62 turns, model sonnet-5-5): peak context 196k, cache read 6.82M, cache creation 185k, output 57k tokens; plus one delegate (sonnet, medium): 207k subagent tokens, 53 tool uses, about 23 minutes. The delegate's own model and effort read-back (delegation_budget section 6) was not run by it.

## Decision first

1. **The direction of perampanel on the OPC stage ratio is still undecided, but the two routes now have a sharper and different signature in absolute counts.** From the body of Glia 2026 (PMID 42334020, in vivo Fig 2): chemogenetic reduction of cortical excitatory activity P2 to P8 left PDGFRa+ progenitor numbers unchanged and raised BCAS1+ and TCF7+ premyelinating cells (7 control, 8 treated mice). The genetic route (Kougioumtzidou, PMID 28608780) leaves progenitors unchanged and lowers new oligodendrocytes (Enpp6+ about 26 percent, mouse, n=14 per group at P14). **Both routes leave progenitors flat; they differ in the sign of the differentiating-stage count (up versus down).** The ratio moves oppositely only because of that numerator, so the discriminating readout is the absolute differentiating-stage count, with the progenitor count as the flatness check.
2. **ADV-383 under-used a direct AMPAR-block arm that was already held.** In Glia 2026 the pharmacological AMPAR block (NBQX, P4 cortical slice culture, Fig 5C) itself raises the PLP+ fraction and lowers the PDGFRa+ fraction, the same sign as activity reduction, and the authors' stated model is "before myelination, glutamatergic activity through AMPARs suppresses differentiation" (Discussion). The 2026-11-07 partial receipt (FTR-20261107-42334020-95) already carries that sentence. So the E2a route is not only "activity reduction": it has a direct AMPAR-block arm in slice. What it lacks is an in vivo systemic block and a survival readout.
3. **The sign is also not uniform within the slice class.** P6 cerebellar slices with a non-NMDA antagonist: more NG2+, O4+ and LB1+ cells (percent after dissociation) and more BrdU labelling (Yuan 1998, PMID 9655812, abstract). P8 cortical slices: no change in Sox10-GFP cell number or MBP (Hamilton 2017, held). P4 cortical slices: progenitor fraction down, PLP fraction up (Glia 2026). Different region, age, readout and unit: not one effect.
4. **No record yet places a reversible systemic pharmacological AMPAR block in a healthy rodent between P7 and P17 with an OPC-stage count.** One abstract comes close and could not be verified: Follett 2004 (PMID 15128855) states that protective amounts of NBQX and topiramate "do not affect normal maturation and proliferation of oligodendrocytes either in vivo or in vitro" (readout, age, n and marker not stated in the abstract; body unreachable, section 2). It makes the gap statement "none found at abstract level, one unverifiable statement of neutrality", not "none".
5. **Wording for perampanel stays what ADV-383 proposed, with one change:** caution and opportunity, both unproven in Wwox; the opportunity is now two-part (injury protection in the rabbit; early-differentiation shift under activity reduction, unproven functionally) and the caution is one-part (constitutive lineage-wide loss, plus an in vivo GluA2-property study in which proliferation rose and differentiation fell, abstract only). The design in section 4 is what can turn the wording into a signed result.

## 1. Predictions scored (from the predictions file)

| # | Prediction | Result |
|---|---|---|
| R1 | Rabbit body: MBP area/protein only, no OPC-stage count under perampanel, no healthy treated group | NOT TESTABLE: body not lawfully reachable (section 2). Abstract-level wording unchanged |
| R2 | Adult SE papers: EM grade only, no OPC count | NOT TESTABLE for 43033961 (closed, no PMC). 41766232: unchanged from ADV-383 (EM grade, n=3 per group) |
| R3 | EAE perampanel paper: body may carry a myelin line; mechanism immune | NOT TESTABLE: closed (OpenAlex), no PMC, no preprint found (Europe PMC, 2026-12-03) |
| R4 | Fannon 2015: block raises proliferation, lowers myelination | NOT TESTABLE as a body (Europe PMC: not in EPMC; an OA location is listed by OpenAlex but I did not fetch it, section 2) |
| R5 | Follett 2000: absolute count of OLs rescued by NBQX | NOT TESTABLE: body unreachable |
| R6 | Pitt 2000: survival as a count in adult | NOT TESTABLE: closed |
| Part 2 count | 3 to 8 genuinely new records | MISSED on raw count: 36 new rows (most are injury or culture NBQX/CNQX protection records, which I had expected to be few); relevant to the sign: 7 (section 3) |
| Part 2 class | At least one in vivo developmental record ADV-383 missed (conditional GluA2 in OPCs) | HELD: Chen 2018 (PMID 30355492, abstract) |
| Part 2 gap | No reversible systemic pharmacological block in healthy P7 to P17 with an OPC-stage count | PARTLY BROKEN at abstract level only: Follett 2004 abstract claims neutrality in vivo; readout unknown; unverified |
| Part 2 talampanel/GYKI/CNQX | no new myelin record | HELD for talampanel (none); GYKI/CNQX add culture and OGD records only (no developmental in vivo) |
| Part 3 | E1 predicted differentiating DOWN, progenitors flat; E2a predicted progenitors DOWN, later stages UP | **E2a partly wrong in vivo**: in vivo progenitor numbers were flat, premyelinating cells up (Glia 2026 Fig 2); the progenitor-DOWN pattern is the slice fraction only |

Failures first: six of six body predictions in Part 1 could not be tested; the E2a signature I fixed was wrong on the progenitor count in vivo; the new-record count was off by a factor of four to nine.

## 2. Part 1: depth reached, row by row, and what was not reachable

Depth words: BODY = results text and legends of the full text read by me this session; BODY-held = read by an earlier window, receipt present; ABSTRACT = abstract only; Access results are results, not retried, not worked around.

| Row (ADV-383 #) | PMID | Before | Now | What I read, or why not |
|---|---|---|---|---|
| 2 | 42334020 Glia 2026 | abstract here; partial receipt held | BODY (partial, Results 3 to 5, Methods, Discussion, legends 2, 4, 5; figure images not viewed; no new receipt, the 2026-11-07 receipt covers the same sections) | Fig 2 in vivo; Fig 4 scRNA-seq; Fig 5C slices (section 3) |
| 18 | 37428632 Yoon 2023 | abstract | BODY partial | Perampanel arm: slices for activity, live mice for survival starting at P21; valproate (GABA route) did not change mortality in the same model; the whole text has no oligodendrocyte, OPC, myelin or Olig2 string outside the abstract and one introduction sentence (2026-12-03, PMC10566302). Receipt prepared |
| 12 | 38064562 Zhai 2023 | abstract and legends | BODY partial | Adult female mice, cuprizone, compound started after two weeks; Olig2+ density in corpus callosum, n=21 to 28 views from three mice per group (views are not independent); not a classical antagonist. Receipt prepared |
| 3 | 26985043 rabbit | "BODY-held" in ADV-383 | **ABSTRACT; the "BODY-held" label is not supported by any receipt** (receipt status for the PMID: none; the MDT verifier of 2026-11-29 records "abstract only"; the 2026-11-22 dossier says it claims no new full reading) | Europe PMC fullTextXML: HTTP 500; NCBI efetch (db=pmc): returns front matter only, "publisher does not allow downloading of the full text in XML form"; Europe PMC PDF render: 403; journal page through doi.org: Cloudflare challenge. Four routes, one try each, all results |
| 7 | 11125001 Follett 2000 | abstract | ABSTRACT | Same four routes, same results |
| 6 | 25739948 Fannon 2015 | abstract | ABSTRACT | Not in Europe PMC. OpenAlex lists a bronze OA publisher PDF location; my attempt to fetch it (and two journal PDFs) was refused by the auto-mode classifier before running; recorded, not retried and not routed around. If a reader with their own lawful access wants it, it is the decisive record for the sign, but nothing in this result depends on it |
| 8 | 10613826 Pitt 2000 | abstract | ABSTRACT | closed, no PMC |
| 13 | 40498853 Wasser 2025 | abstract | ABSTRACT | closed, no PMC; Europe PMC preprint search (2026-12-03) found none |
| 14 | 41766232 Sarangi 2026 | BODY (ADV-383) | unchanged | not re-read |
| 15 | 43033961 Sinha 2026 | abstract | ABSTRACT | closed, no PMC |

Two consequences. (a) The rabbit row, the only perampanel myelin datum in an injury model, is at abstract depth plus a second-hand figure reading; every statement about it (n=5 per group, Fig 8, no healthy treated group) is carried as "held, depth unverified" until someone reads the paper. (b) I did not ask the operator for a PDF (standing preference), so these rows stay at abstract depth and say so.

## 3. Part 2: new records, only those that bear on the sign or the design

Table fields: age, in vivo or ex vivo, block class, readout, unit n, direction for the AMPAR-block arm. All from `DELEGATE_TABLE_ADV386_SEARCH.md`; abstracts of rows marked (PM) were re-read by me through PubMed ("According to PubMed", DOIs below); BODY quotes of the five BODY rows were checked in the source XML (section 5).

| PMID (DOI) | Record | Age, preparation | Block, readout, unit n | Direction | Depth |
|---|---|---|---|---|---|
| 9655812 ([10.1242/dev.125.15.2901](https://doi.org/10.1242/dev.125.15.2901)) (PM) | Yuan 1998 | rat P6 cerebellar slices, organotypic | non-NMDA antagonist; percent of NG2+, O4+, LB1+ cells after dissociation and BrdU labelling; n not read | progenitor-stage percent and proliferation UP; CNP RNA UP (slice) | ABSTRACT |
| 30355492 ([10.1016/j.celrep.2018.09.066](https://doi.org/10.1016/j.celrep.2018.09.066)) (PM) | Chen 2018 | mouse corpus callosum in vivo "during the peak of myelination" (days not in the abstract) | pore-dead or unedited GluA2 in OPCs, C-tail; proliferation and differentiation; n not read | pore-dead or unedited: proliferation UP, differentiation DOWN (ratio UP, the E1 sign); C-tail: differentiation DOWN alone. A modified-receptor study, not a drug block | ABSTRACT |
| 15128855 ([10.1523/JNEUROSCI.0477-04.2004](https://doi.org/10.1523/JNEUROSCI.0477-04.2004)) (PM) | Follett 2004 | rodent HI model; age not in the abstract; also cultures | NBQX and topiramate, post-insult; statement of neutrality for "normal maturation and proliferation" in vivo and in vitro; n and markers not read | NEUTRAL in healthy (abstract statement, unverified); FAVOURABLE after injury. Topiramate is multi-target | ABSTRACT; body HTTP 500 |
| 15201401 ([10.1203/01.PDR.0000134249.92944.14](https://doi.org/10.1203/01.PDR.0000134249.92944.14)) (PM) | Cai 2004 | rat P5 injection; P8 myelin | systemic NBQX against an IL-1beta insult; developing-OL number, MBP; n not read | NEUTRAL for OL number (not prevented); apoptosis partly blocked. Injury model | ABSTRACT |
| 26439639 ([10.1038/ncomms9518](https://doi.org/10.1038/ncomms9518)) | Gautier 2015 | adult rat (10 to 14 weeks), cerebellar peduncle lesion; infusion from 3 days after the lesion; readout 21 days | local NBQX; blinded remyelination ranking; n=7 per group | UNFAVOURABLE for remyelination (P=0.039, Mann-Whitney), lesion size not changed; OPC counts only in the TTX arm (33 against 222 cells/mm2, n=3 and 4; that arm is an activity block, not an AMPAR block) | BODY (delegate; quotes verified by me) |
| 31934627 ([10.1126/sciadv.aax5936](https://doi.org/10.1126/sciadv.aax5936)) | Evonuk 2020 | mouse, inducible GluA4 deletion in mature oligodendrocytes at 6 weeks | EAE clinical score n=20 and n=22; naive myelin and axon integrity | FAVOURABLE in EAE; NEUTRAL in naive adult. Authors cite the developmental result: "Constitutive deletion of AMPARs during development results in a reduction in myelin thickness" (their ref 23 = Kougioumtzidou) | BODY (delegate; quotes verified) |
| 39350791 ([10.3389/fped.2024.1441891](https://doi.org/10.3389/fped.2024.1441891)) | Witherspoon 2024 | rat P7, readout 24 h | systemic perampanel; dying-cell counts by region, no oligodendrocyte marker; per-group n not located | NOT TESTED for the lineage; no excess cell death from perampanel; valproate (positive control) drove the drug effect | BODY (delegate; quote verified) |
| 33975920 ([10.1523/JNEUROSCI.2562-20.2021](https://doi.org/10.1523/JNEUROSCI.2562-20.2021)) | Piller 2021 | zebrafish gria4a mutant | OPC migration and myelination | UNFAVOURABLE; counts not stated in the abstract | ABSTRACT |

The other 28 new rows (injury, OGD, excitotoxin-agonist or culture models with NBQX, CNQX, GYKI or topiramate; 19 of them adult tissue or cell cultures) are FAVOURABLE or neutral in the injury class and add to the injury tally of ADV-383 (about 22 more favourable records by my count of the delegate rows, mostly 1997 to 2005, abstract depth, several from the same laboratories); they do not touch the healthy-development question and are not repeated here (see the delegate table, sections 2A to 2C).

Updated tally by model class (records, not weights; units differ; abstract depth for most): injury or insult models, FAVOURABLE: 5 (ADV-383) plus about 22 new; healthy developing preparations: UNFAVOURABLE or MIXED-UNFAVOURABLE 5 (Kougioumtzidou, Chen 2018, Piller, Fannon, Gao), FAVOURABLE or UP-shifting for differentiation 2 (Glia 2026 slices, Yuan 1998 for proliferation), NEUTRAL 2 (Hamilton 2017, Follett 2004 abstract statement); adult remyelination under NBQX: UNFAVOURABLE 1 (Gautier). Perampanel specifically: favourable in injury (rabbit, abstract-depth here), no myelin readout in the three seizure or EAE records, no healthy developing record.

## 4. Part 3: a design that can reject the opposite-sign prediction (P7 to P17, the Wwox lines)

Not a protocol: no dose or schedule; feasibility is UNCONFIRMED (animal numbers below are arithmetic from held group sizes, not a power calculation; assumptions stated). Routes: SCI (this document), experimental (laboratory, not available inside LEGEND).

### 4.1 Two explanations, now with their absolute-count signatures

| Route | Source | Progenitors (Pdgfra+) | Differentiating, newly formed (Enpp6+, BCAS1+, TCF7+) | Proliferation (EdU) | Survival (cleaved caspase-3 in Olig2+) | Ratio |
|---|---|---|---|---|---|---|
| E1 cell-autonomous trophic loss | Kougioumtzidou (genetic, constitutive); Chen 2018 (modified GluA2) | flat (mouse, P3 to P70) or UP with proliferation (Chen) | DOWN (about 26 percent at P14) | flat (Kougioumtzidou) or UP (Chen) | UP expected | UP |
| E2a, activity (or AMPAR) suppresses differentiation before myelination | Glia 2026 in vivo Fig 2 (P2 to P8) and slice Fig 5C | flat in vivo; fraction down in slice | UP | flat in vivo (Fig S2) | not measured | DOWN |
| E2b, protection from excitotoxic overload | rabbit (perampanel, abstract), Follett 2000 and 2004 (NBQX) | not predicted | UP only if a pre-onset glutamate overload exists | not predicted | DOWN | conditional; no held Wwox datum shows the overload |
| Neutral | Hamilton 2017, Follett 2004 abstract | flat | flat | flat | flat | flat |

Where the routes agree (progenitors flat) the progenitor count is a control, not a discriminator; where they disagree (differentiating-stage count) the ratio alone would hide whether the denominator or the numerator moved.

### 4.2 Readouts (what, at which unit)

- Per animal (litter as block, sex recorded), cortex layer 4 and midline corpus callosum, three sections averaged per animal, blinded manual counts as in Glia 2026: Olig2+ total; Pdgfra+; BCAS1+ and Enpp6+ (two newly-formed markers, to guard a single-marker artefact); mature (CC1 or ASPA) only at the later age; EdU pulse for proliferation and a pulse-chase for survival of the newly formed cohort; cleaved caspase-3 in Olig2+ cells. Absolute counts per area are primary; the ratio is secondary and never read alone.
- Normalisers: Olig2+ total and a neuron count (ADV-365 point 3); EEG or an activity index from before onset (the same animals, so that drug effect on activity is measured, not assumed).
- Engagement: an ex vivo check that the AMPA-evoked response is reduced in a sentinel slice from the same animals; without it, a flat result is UNRESOLVED, not negative.

### 4.3 Arms, comparator, ages

- **Genotype by treatment:** wild-type and Wwox-null littermates, each with vehicle, perampanel, and a non-AMPA anticonvulsant comparator. The wild-type treated cell is the healthy treated group that the rabbit paper lacks and the one that separates a drug effect from a genotype interaction.
- **Comparator choice (what the held evidence allows):** matched seizure suppression is impossible before the first seizure (there is none to suppress), so the match is on a measured activity index (EEG event rate or cFos+ neuron density as in Glia 2026 Fig S1), the same index in all arms. A second constraint from this search: Witherspoon 2024 (rat P7, body) shows the GABAergic comparator valproate drives neonatal cell death, and Yoon 2023 shows valproate did not rescue survival where perampanel did; so a GABAergic comparator is a poor oligodendrocyte-neutral control. Use an SV2A-type comparator (the held Codex dossier already names levetiracetam) and, if feasible, a second comparator with another mechanism; the neonatal oligodendroglial effects of either are NOT held (UNCONFIRMED) and must be checked before choice.
- **Age:** readout A at P8 (pre-onset in the neuron-targeted line, whose first seizure is at P9 in the held record; the window of the Glia 2026 manipulation; E2a window). Readout B at P14 (the Kougioumtzidou window, E1 survival; seizure-confounded in lines with early onset, and the comparator handles the confound). The germline null has no stated onset in the held record, so EEG from P7 is required to place P8 against onset. The rat lde/lde has seizures after PND 16 (held, Tochigi), so P14 is pre-seizure there.
- **Stage 1 (cheapest, decisive for the general question):** wild-type pups only, three arms (vehicle, perampanel, comparator) at P8, 8 animals per arm (the group size at which Glia 2026 detected the premyelinating shift): 24 animals. **Stage 2:** the same at P14, 14 per arm (the group size of the Enpp6+ change in Kougioumtzidou): 42 animals. **Stage 3, Wwox genotype:** two genotypes by three arms, 14 per cell: 84 per age, 168 for both ages (arithmetic recomputed twice: 3x8=24, 3x14=42, 2x3x14=84, 2x84=168). These are group sizes taken from held papers, not a power calculation; variance in the new lines is unknown.

### 4.4 What each outcome would favour (labelled priors, not findings; confidence low)

Priors for perampanel against vehicle in healthy pups, absolute newly-formed count: at P8 UP 0.35, flat 0.45, DOWN 0.20; at P14 DOWN 0.30, flat 0.45, UP 0.25. Reasoning: E2a needs only activity or receptor suppression for days; E1 needs lost survival, which accumulates; the exposure here is partial and reversible.

| Outcome (newly-formed counts, progenitors flat) | Perampanel | Comparator | Favours | Consequence for the wording |
|---|---|---|---|---|
| O1 | UP | UP, same size | E2a through activity; not receptor-specific | opportunity is generic to seizure suppression; perampanel is not distinguished on this axis |
| O2 | UP | flat | E2a through the AMPAR (the NBQX arm of Glia 2026) | receptor-specific early-differentiation shift; functional sheaths still unproven |
| O3 | DOWN, with more cleaved caspase-3 or lost EdU cohort | flat or UP | E1 | caution becomes a prediction supported in vivo; stage 3 priority falls |
| O4 | DOWN | DOWN | class effect or seizure-drug toxicity, not AMPAR-specific | comparator unsuitable; repeat with another |
| O5 | flat | flat | neither route operates at this age and exposure | only valid with engagement verified and intervals excluding a 20 to 26 percent change; otherwise UNRESOLVED |
| O6 | progenitors UP or EdU UP, newly-formed DOWN | any | a proliferation route (Chen 2018, Yuan 1998 pattern) | a third explanation; absolute counts needed to see it |
| O7 | ratio shifts with the numerator and denominator both moving | any | ratio artefact | the reason ratio is secondary |

Wwox baseline logic (stage 3): if untreated nulls already have fewer newly-formed cells than wild-type at P8, before the first seizure, and both perampanel and the comparator raise them, the early block is activity-driven and cheaply reversible; if neither does, the block is intrinsic to the genotype (this is the P10 question; P10 stays UNTESTED here). If nulls are normal at P8 and low by P14, the block follows onset.

**What a failure of both routes looks like:** progenitor, newly-formed, EdU and caspase-3 counts all equal to vehicle in both arms and both ages, intervals narrow enough to exclude 20 to 26 percent, engagement verified, comparator confirmed active on the activity index. Then neither the activity route nor the trophic route operates in healthy or Wwox pups at that exposure, and perampanel carries no myelin signal in either direction on this axis.

**Counterexample to the design logic:** if perampanel and the comparator differ in activity suppression (O-matching fails), or if the comparator itself changes newly-formed counts through a non-activity route, the comparison is void; this is why the activity index and a second comparator are listed.

## 5. Checks, corrections and absence sentences

- **Delegate quotes (verified in the source XML, 2026-12-03):** Gautier 2015 NBQX sentence and TTX counts; Evonuk 2020 naive and developmental sentences; Gensel 2012 "No significant differences were detected between NBQX and vehicle control"; Witherspoon 2024 "lack of significant cell death"; all matched. Not re-verified: Langner 2017 (in vitro line, not used for a direction).
- **Correction to ADV-383:** row 3 (rabbit) labelled BODY-held; no receipt and two independent records of abstract-only reading; depth restated as ABSTRACT with a second-hand figure reading. Row 2 labelled "abstract only here" while a 2026-11-07 partial receipt and Codex's Fig 5C reading are held; its E2a signature (progenitors down) holds for the slice fraction only. The framing "activity reduction" understated that the same paper has a direct NBQX arm.
- **Not reproduced, carried by label:** Fig 5C percentage-point values (PDGFRa, BCAS1, PLP: NBQX -11.6, +0.7, +24.3; mouse n=8 to 12; each against its matched control) are the SCI_CODEX reading from the figure bars; I did not view the figure image. The NBQX arm's control is media plus CNO (legend); the Methods do not state whether those slices carried the Gi vector (the legend says wild-type pups), so a confound with chemogenetic reduction is not excluded.
- **Absence sentences (date 2026-12-03; corpus Europe PMC title/abstract/MeSH plus one body probe; PubMed tool):** no record with a reversible systemic pharmacological AMPAR block in a healthy rodent P0 to P21 with absolute OPC or differentiating-stage counts, apart from the unverified Follett 2004 abstract sentence; no perampanel record with an OPC, oligodendrocyte or myelin readout beyond the held ones (185 perampanel hits paged); Yoon 2023 body: no oligodendrocyte-lineage or myelin readout under the strings oligodendro, OPC, Olig2, MBP, Pdgfra, myelin. Queries used the synonym classes AMPAR antagonists (named and class terms), GluA subunit deletion, OPC-synapse, calcium-permeable receptor block, neonatal white-matter injury, MeSH pairs and perampanel; only one query probed article bodies (a limit of the negative). Not found is not "never": the abstract-only search misses papers whose AMPAR arm is in the Results.
- **Access results (recorded, not retried):** PMC4792944, PMC6773002 (fullTextXML 500, efetch front matter only, PDF render 403, doi.org Cloudflare challenge); delegate: six more fullTextXML 500 (PMC8221590, PMC6729451, PMC6672529, PMC3209489, PMC6762765, PMC164527), all flagged not open access. A fetch of three OpenAlex-listed OA PDF locations (Fannon 2015, Follett 2000 and 2004) was refused by the auto-mode classifier; recorded, not retried or worked around.

## 6. Receipts and landing

Two partial receipts were prepared and trial-recorded (`fulltext_receipts.py record --dry-run`: OK, nothing written): `receipts/receipt_37428632_yoon2023.json` and `receipts/receipt_38064562_zhai2023.json`. They were NOT appended to the ledger: parallel windows run, and the hash-chained ledger is appended by the integrator in event-ID order (standing practice). The five delegate BODY rows have no receipts (I did not read them in full); Glia 2026 needs none (existing partial receipt, same sections).

## 7. Proposed dated line for ADV (I edited no portfolio row)

"ADV-386 (2026-12-03, SCI): RESULT_ADV386_SCI_20261203. Body of Glia 2026 (in vivo P2 to P8 chemogenetic activity reduction: progenitors unchanged, premyelinating BCAS1+/TCF7+ up, n=7 and 8 mice; slice NBQX arm: progenitor fraction down, PLP+ fraction up) puts the two routes' difference in the absolute newly-formed count, not the progenitor count: E1 (genetic loss, Enpp6+ about 26 percent lower, progenitors unchanged) predicts DOWN, E2a (activity or AMPAR suppression before myelination) UP. Slice AMPAR blocks disagree among themselves (P6 cerebellar slice: progenitor percent up, Yuan 1998, abstract; P8 cortical slice: no change, Hamilton 2017; P4 cortical slice: progenitor fraction down). No healthy P7 to P17 systemic block with stage counts found; one abstract (Follett 2004) says neutral, unverified. Rabbit row restated at abstract depth. Design: wild-type stage 1 at P8 (24 animals) with an SV2A-type comparator matched on a measured activity index, then P14, then Wwox genotype by arm; absolute counts primary, engagement verified; outcomes O1 to O7 in section 4.4. Perampanel myelin status unchanged: caution and opportunity, both unproven in Wwox."

## Provenance and cost

Read by me: Europe PMC XML of PMC13288302, PMC10566302, PMC10708182 (and, for quote checks, PMC4600759, PMC6949032, PMC11440516, PMC3302770); PubMed abstracts 15128855, 30355492, 9655812, 15201401; ADV-383 result, table and predictions; held perampanel dossiers of 2026-11-22 and 2026-11-23; MDT verifier table of 2026-11-29; RP-054 row; receipt ledger status for six PMIDs. Source copies are in the job temp folder, not in git. Delegate: sonnet, effort medium, one dispatch.

> **Dated correction (ADV host, 2026-12-04, from ADV-433; the text above is kept).** The Piller 2021 row (PMID 33975920; abstract depth, counts not stated) omits the NBQX arm on wild-type zebrafish; the PMC article page returns the full text (migrated precursors fewer, internodes unchanged in wild type). See `adv433_fish_side_arm_discriminating_power_sci_20261204/RESULT_ADV433_SCI_20261204.md`.

> **Dated line (ADV host, 2026-12-04, from ADV-437).** Dohare 2016 (PMID 26985043) is now read at full text (PMC article page): MBP and MAG higher than vehicle at D14, n = 5 per group; OPC survival and maturation are NBQX-only in that paper. See `adv437_abstract_depth_route_sweep_sci_20261204/RESULT_ADV437_SCI_20261204.md`.
