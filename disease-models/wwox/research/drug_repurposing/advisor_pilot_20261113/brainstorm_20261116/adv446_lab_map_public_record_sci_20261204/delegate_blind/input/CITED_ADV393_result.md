# RESULT ADV-393 (SCI, 2026-12-03): is a class-selective Wwox deletion arm feasible? Public catalogues only

Non-canonical. Not medical advice. Mouse-line and allele level; no individual-level detail; no drug, dose, regimen, concentration or exposure figure anywhere in this folder. No outside contact, no purchase, no spend, no mandate bound or touched. Predictions fixed before any catalogue was opened: `PREDICTIONS_ADV393_FIXED_BEFORE_ANY_CATALOGUE_CHECK.md`.

## Decision first

1. **Feasible from the catalogues, as a slow optional Stage 4, not a Stage 1.** Orderable alleles exist for a floxed Wwox and for six of seven named drivers; the cross is unlinked; the arithmetic is two breeding generations after the carriers arrive. First class-selective P13-P17 slice: about week 28 to 32 after ordering (6.4 to 7.4 months, assumed mouse biology, section 6). **Recommendation: add it to the slice brief as an optional last stage, never a gate on computation or on Stages 1 to 3 (decision for the brief's owner; not edited here).**
2. **The platform's own floxed allele is not catalogued.** The floxed allele of the published slice platform (Breton 2021, PMID 34634460, Methods 5.1: "Wwox flox/flox ... flanking Exon 1 ... previously documented (Abdeen et al., 2013)", Abdeen 2013 = PMID 23254685 = PMC3943428 = DOI 10.1002/jcp.24308) is MGI Wwox<tm2Ria>; the MGI allele page lists **0 strains and 0 cell lines available** (2026-12-03). The only orderable floxed line is a different allele, Wwox<tm1Mald> (Aldaz; JAX 028057, **cryorecovery**, "typically recovered in 12-16 weeks", delivered as "Heterozygous or Wildtype"). So the arm needs a **mandatory bridging arm**: Syn1-Cre crossed to the JAX allele must reproduce the published reference (36 of 42 knockout slices bursting) before any class arm can be read. Genetic background also differs (JAX: about 99 percent C57BL/6 congenic; the Repudi 2021 conditional colonies: C57BL6/J;129sv mixed; the JAX page itself warns the congenic phenotype "could vary").
3. **Size.** Two class arms (Emx1-class and pan-GABAergic) plus the bridge: about 82 knockout-genotype animals, 328 pups from the 1/4 cross, 55 litters at 6 pups per litter (assumptions in section 6). Each further class arm (PV, SST): +34 animals, +136 pups.
4. **What would settle it that no catalogue can:** class knockout survival and fertility, Wwox loss per class (protein or RNA, not a Cre reporter), the laboratory's slice yield per animal.

## 1. Predictions against the read (failures first)

| # | Prediction (p) | Outcome |
|---|---|---|
| 2 | JAX lists a floxed Wwox as orderable (0.30) | **MISSED (wrong low):** JAX 028057 exists, cryorecovery |
| 4 | EMMA/IMPC lists a tm1a/tm1c mouse line (0.70) | **MISSED:** IMPC gene record `null_allele_production_status` "Withdrawn", `es_cell_production_status` "ES Cells Produced", `phenotyping_data_available` false; IMSR lists no EMMA row for Wwox; MMRRC holds KOMP tm1a/tm1e **ES cell lines**, not mice |
| 7 | all seven drivers on JAX with a live or cryo status (0.85) | **MISSED for one:** Emx1-Cre JAX 005628 tagline "Available for Registering Interest", summary "Not available for ordering yet". IMSR says `live` for the same stock. Both reported, not reconciled. Vgat-ires-Cre 016962 is cryorecovery but a live alternative exists (028862) |
| breeding | 3 to 4 months from first cross; 150 to 300 pups per arm | **MISSED:** I omitted the 12 to 16 week cryorecovery. From ordering: 28 to 32 weeks. Pups per class arm: 112 to 160 at the 1/4 cross, 224 to 320 at the 1/8 cross |
| 10 | germline null listed (0.50) | **PARTLY:** no live null strain; CRISPR nulls exist as sperm only (SMOC em1, em2; GPT em1Cd); tm1Ria, tm1.1Mald, tm2.1Ria show no IMSR strain; JAX describes making the null by crossing 028057 to EIIA-Cre (stock 003724) |
| 8 | no driver linked to chr8 (0.85) | **PARTLY / NOT TESTABLE for two:** knock-ins on chr2, chr6, chr15, chr16, chr2; Syn1-Cre "Chr6, Syntenic"; Camk2a T29-1 and Nkx2.1-Cre "Location: unknown" on MGI |
| 11 | no published Wwox x Emx1/Gad2 cortical-slice cross (0.85) | **MET** (strings and corpus in section 2); but I had forgotten that non-neuronal and pan-neuronal class arms **are** published (Repudi 2021) |
| 1, 3, 5, 6, 9 | conditional allele in MGI; MMRRC listing; platform allele identified; Syn-Cre a JAX stock; driver off-target notes | **MET** (section 2, 3) |

Explanation test (E1 catalogue lookup versus E2 lab transfer): **both partly true.** E1 holds for a different floxed allele (JAX 028057); E2 holds for the platform's own allele (tm2Ria, 0 strains). The counterexample I named (a JAX strain page for a Wwox flox with a live or cryo status) was found, so E2 is wrong for "any floxed allele" and right for "the allele of the reference data".

## 2. Answer 1: Wwox alleles and models, with page and date

All rows machine-extracted from saved pages by `receipts/extract_catalogue_rows.py` into `receipts/catalogue_extracts_20261203.tsv` (138 rows, with raw-file SHA-256 prefixes; raw pages are not copied into git). Fetch time 2026-12-03, 19:27 to 19:35 UTC. "Catalogue says" means the quoted words, not an inference about stock on a shelf.

| Allele or model | Catalogue and page | What the page says (2026-12-03) |
|---|---|---|
| Wwox<tm1Mald>, "Wwox flox", Aldaz (PMID 19936220) | MGI_PhenotypicAllele.rpt row MGI:4415791; MGI allele page; IMSR report.txt; JAX 028057 | "Conditional ready, No functional change"; MGI IMSR block "1 strain available"; IMSR: JAX:028057 B6.129S6-Wwox<tm1Mald>/J, state **sperm**; JAX page tagline **"Cryorecovery"**, label "Mice are typically available in ~12 weeks", hover "Typically mice are recovered in 12-16 weeks", cryo genotype "Heterozygous or Wildtype for Wwox<tm1Mald>", "2 carriers minimum", "Typically, eight or more animals are produced ... Additional breeding may be required"; description: homozygotes "viable and fertile with no reported abnormalities"; crossed to EIIA-Cre "all die by 3 weeks of age ... epileptic seizures (spontaneous and audiogenic)"; loxP upstream of exon 1 and a second loxP in intron 1; chr8, 60.99 cM, cytoband E1 |
| **Wwox<tm2Ria>, "Wwox flox", Aqeilan (PMID 23254685)** = the Breton platform allele | MGI allele page MGI:5499851; IMSR | "Conditional ready, No functional change"; **"0 strains available", "0 lines available"** |
| Wwox<em2Gpt> (MGI synonym Wwox<em1Cflox>), GemPharmatech | MGI allele page MGI:7377501; IMSR | MGI IMSR block "0 strains available"; IMSR gene-level report has a strain **GPT:T026095 C57BL/6JGpt-Wwox<em1Cflox>/Gpt, state sperm**, which MGI does not link to that allele page (nomenclature mismatch, not resolved; the link here rests on the MGI synonym only) |
| Wwox<tm1a(KOMP)Wtsi>, Wwox<tm1e(KOMP)Mbp> | IMSR (MMRRC) | ES cell lines MMRRC:064818-UCD and 064819-UCD, state "ES Cell"; no mouse |
| Germline nulls | MGI rows; IMSR | tm1Ria (Aqeilan KO, PMID 17360458), tm1.1Mald, tm2.1Ria: no IMSR strain found; em1Gpt "Wwox<em1Cd>" GPT:T035455 sperm; SMOC em1, em2 sperm (NM-KO-202150, NM-KO-231792) |
| S-KO line | not a catalogued strain | a cross: Syn1-Cre (JAX 003966) with the floxed allele (Breton Methods 5.1; Repudi 2021 held text: S-KO, N-KO, O-KO, G-KO conditional models, all with a Rosa26-loxP-STOP-tdTomato reporter, mixed C57BL6/J;129sv) |
| Syn1-Cre | JAX 003966; IMSR | "Available", live; "transgene expression is active in the male germline ... can result in germline recombination"; "Female germline expression may also be observed"; MGI: "Chr6, Syntenic" |
| IMPC | gene record, solr query 2026-12-03 | Wwox chr8; null allele production Withdrawn; phenotyping data not available |

**Not found after** (negative with date, query, corpus): a published Wwox cross to Emx1-Cre, Gad2-Cre, Dlx5/6-Cre, Pvalb-Cre, Sst-Cre, Vgat-Cre, Nex-Cre or CaMKIIa-Cre: PubMed queries "Wwox Cre" (8 PMIDs: 38182577, 22574198, 31275852, 23254778, 38499540, 23254685, 19936220, 19918364) and "Wwox conditional knockout" (6 PMIDs: 41984841, 23254685, 22574198, 27550453, 19936220, 23254778), 2026-12-03; held full text of Repudi 2021 (PMID 33914858) searched for Emx1, Gad2, Dlx, Pvalb, interneuron: 0 hits; 791 held XML files scanned for Wwox with flox and Cre within 300 characters: 33 files, none naming a class driver (Cre names found: K14, Alb, Cd19, BK5, Nestin, GFAP, Olig2, EIIA, Osterix). The two PubMed queries are narrow (PubMed returns only strict matches), so this is a negative for those strings and that corpus, not for the literature. **Published class arms that do exist** (Repudi 2021, held text read as extracted from a two-column PDF): Nestin-Cre (N-KO), Syn1-Cre (S-KO), Olig2-Cre (O-KO), GFAP-Cre (G-KO). N-KO and S-KO: "severe epilepsy, ataxia and premature death by 3-4 weeks"; O-KO and G-KO: "no phenotype abnormalities", validation of deletion by immunofluorescence for CC1 and GFAP (Supplementary Fig. 1E and F, legends not read). This lowers, but does not exclude, a glial contribution to the bursts.

## 3. Answer 2: class-selective Cre drivers, catalogue status and recombination notes (JAX pages, 2026-12-03)

| Driver | JAX stock; page status | IMSR (2026-12-03) | Locus (MGI) | Page notes relevant to the arm |
|---|---|---|---|---|
| Emx1-Cre | 005628; **"Available for Registering Interest"; "Not available for ordering yet"** | live (005628); sperm (022762, a compound line) | Chr6 37.21 cM | recombination "approximately 88% of the neurons of the neocortex and hippocampus, and in the glial cells of the pallium"; expressed "in a subset of male germline cells" |
| Gad2-IRES-Cre | 010802; "Available"; live, sperm, embryo | live 010802, 028867; sperm 019022 | Chr2 15.15 cM | "Gad2 expression from the Gad2-IRES-Cre allele has not been evaluated"; investigator did "not examine cre expression in tissues other than brain" |
| Pvalb-Cre | 017320; "Available Now" | live 017320 and others | Chr15 36.93 cM | "more than 90% of neurons that express parvalbumin"; "use of male PV-Cre mice may result in unwanted germline recombination" |
| Sst-IRES-Cre | 013044; "Available Now" | live 013044, 018973 | Chr16 15.0 cM | "significantly diminished endogenous Sst expression" |
| Vgat/Slc32a1-Cre | 016962 cryorecovery (12-16 weeks); **028862 "Available Now"** (C57BL/6J) | 016962 sperm; 028862 live | Chr2 78.72 cM | pan-GABAergic alternative to Gad2 |
| CaMKIIa-Cre T29-1 | 005359; "Available" | live | location unknown | "Cre recombinase expression in the forebrain, predominantly in the CA1 pyramidal cell layer in the hippocampus during the third to fourth postnatal week" (the page quoting Tsien 1996, PMID 8980237): **recombination arrives at or after the P13-P17 window and is hippocampal-biased: unsuitable as the excitatory driver for this window on the page's own statement** |
| Nkx2.1-Cre | 008661; "Available" | live | location unknown | first detectable Cre expression "on embryonic day (E)10.5 in the basal telencephalon": a MGE-lineage driver, not a PV-or-SST-only driver |

Linkage (arithmetic on MGI positions): Wwox chr8, 60.99 cM; no knock-in driver shares chr8; Syn1-Cre is on chr6; two transgenes have no MGI location, so independence from chr8 is **not verified for CaMKIIa-Cre T29-1 and Nkx2.1-Cre**. Emx1 (chr6, 37.21 cM) and Rosa26 (chr6, 52.73 cM, MGI marker page) are 15.52 cM apart: keep the reporter homozygous so it does not segregate against Emx1-Cre.

**Breeding consequence of the germline notes:** Syn1-Cre, Emx1-Cre and Pvalb-Cre carry a male-germline warning. For Wwox this matters because a germline deletion gives the null (die by 3 weeks). Pass the Cre through the dam where the page says so and genotype every pup for the recombined allele (a genotyping step, not a new generation).

## 4. Answer 3: the Cre-independent reporter problem (ADV-373 pitfall 6)

The problem as stated: in the pan-neuronal reference arm a Cre-dependent reporter is recombined in every neuron, so it cannot identify PV or SST cells. In a class-selective arm the reverse holds and a Cre-dependent reporter is useful, but it marks Cre history, not Wwox loss (Rosa26 is on chr6, Wwox on chr8; recombination efficiency differs per locus), so Wwox loss must be read directly in the target class.

| Need | Strategy | Catalogue or literature status (not a read of the paper unless said) |
|---|---|---|
| Identify PV cells without Cre | Pvalb-tdTomato transgenic | JAX 027395, "Available", live |
| PV-subclass basket cells without Cre | GAD67-GFP G42 | JAX 007677, cryorecovery; page: EGFP in the "parvalbumin (Pv)-expressing subclass of basket interneurons" |
| SST-subset interneurons without Cre | GIN | JAX 003718, cryorecovery; page: "specific subpopulation ... that express somatostatin" |
| Interneuron-selective vector | mDlx enhancer AAV | Dimidschstein 2016, PMID 27798629 (Corrigendum 28653691, Addendum 28653689); **not read** |
| PV or other class vectors | enhancer AAV | Vormstein-Schneider 2020, PMID 32807948; Mich 2021, PMID 33789096; **not read**; whether a vector injected at birth is expressed by P13-P17 is an assumption to check |
| Post hoc | immunolabelling of biocytin-filled cells (PV, SST, GABA, CaMKII) | the laboratory's validated method (ADV-373 section 4) |
| Recombination check in a class arm | Cre-dependent reporter (Ai14 JAX 007914, Ai9 007909, both "Available Now") **plus** WWOX immunostaining with a class marker | precedent: Repudi 2021 validated glial deletion by immunofluorescence (CC1, GFAP); the held colonies all carried a Rosa26-loxP-STOP-tdTomato allele |
| Not usable here | mT/mG (JAX 007576, cryorecovery) | Cre-dependent, same conflict in the pan-neuronal arm |

## 5. Answer 5: what the arm would and would not discriminate

Outcomes and thresholds are those of ADV-387 section 5 (unit: slice nested in animal, animal as the unit of analysis; reference 36/42 = 86 percent; wild type 0/11; heterozygote 4/23 = 17 percent), unchanged here.

| Would discriminate | O-PYR (excitatory class alone at or above 43 percent, pan-GABAergic at or below 17 percent), O-INT (reverse), O-MIX (neither alone reaches 43 percent), each by animal-level burst incidence |
|---|---|
| Would **not** | (a) pyramidal versus glia inside the Emx1 lineage (the page: neurons **and** pallial glia; the glial-only arms of Repudi 2021 had no phenotype, which lowers but does not remove this); (b) excitatory neurons outside the Emx1 domain (thalamic, midbrain: the ADV-387 caveat); (c) PV versus SST (two more arms, +34 animals each); (d) cell-autonomous versus network effect of a deleted class; (e) subunit identity (Stage 2 of the brief); (f) the in vivo spike-wave phenotype at P14-P21 without EEG, which this order did not size; (g) Wwox loss per class unless it is measured directly |
| Prior after this order | unchanged: O-PYR 0.35, O-MIX 0.45, O-INT 0.20 (ADV-387). The catalogue facts add no evidence about Wwox; they change feasibility only |

## 6. Answer 4: breeding scheme, generation count, litter structure, numbers

Arithmetic: `receipts/breeding_arithmetic.py` (stdlib, `python3 -I`), output `receipts/breeding_arithmetic.txt`. Standard Mendelian fractions, unlinked loci. Named assumptions: litter size 5, 6 or 8 pups (ASSUMED), within-animal burst correlation 0, 0.3 or 0.6 (ASSUMED, unprinted; the design-effect convention is ADV-373's 1 + (1.75 - 1) x correlation), 1.75 slices per animal (42 slices, 24 mice, Breton), 80 percent power, alpha 0.05, gestation 3 weeks, weaning 3 weeks, breeder maturity 8 weeks from birth (ASSUMED).

| Cross | Result |
|---|---|
| A: flox/flox x flox/+;Cre | 1/4 flox/flox;Cre (class knockout), 1/4 flox/+;Cre (heterozygote class), 1/4 flox/flox (Cre-negative control), 1/4 flox/+ |
| B: flox/+ x flox/+;Cre | 1/8 knockout, 1/4 flox/+;Cre, 1/8 flox/flox |
| C: flox/flox x flox/flox;Cre | 1/2, only if class knockouts are viable and fertile: **not known** (Syn1-Cre and Nestin-Cre knockouts die at 3-4 weeks, so there are no breeders in those arms) |

- **Generations after the carriers arrive: 2.** G1 = flox/flox and flox/+;Cre from the carriers; G2 = class knockouts. Clock: cryorecovery 12 to 16 weeks, G1 born +3, mature +11, G2 born +14, slice +16: **week 28 (short) to week 32 (long) from ordering, 6.4 to 7.4 months**.
- **Animals per class arm** (knockout genotype, to separate 43 from 17 percent): 28 / 34 / 40 at correlation 0 / 0.3 / 0.6 (48 / 59 / 69 slices); **pups born at cross A: 112 / 136 / 160; litters at 6 pups: 19 / 23 / 27 (14 to 32 across 5 and 8 pups)**; at cross B double that; at cross C half.
- **Bridging arm** (separate 0.857 from 0.43): 11 / 14 / 16 animals.
- **Two class arms plus bridge** (middle case): 82 knockout animals, 328 pups, 55 litters at 6.
- Compared with ADV-377 stages: the three stages of the drug design (30 to 75 animals each) are of the same order as one class arm; the class arm is a separate cohort, not a stage-1 add-on, because its animals carry a different genotype.
- A driver ordered live runs in parallel and adds no time; the cryorecovery of the floxed line (and of Vgat-ires-Cre 016962 if chosen over 028862) is the critical path. Orders are placed by the laboratory; none was placed here.

## 7. Verification

One blind verifier (`legend-delegate`, asked sonnet / medium, read back Sonnet 5.5 / medium), given only the formulas and inputs for the arithmetic and the local raw page paths for the quoted strings (`delegate_blind/RESULT_BLIND_VERIFY.md`, `compute.py`, `partb.py`). **Part A: every number reproduced** (animals 28/34/40 and 11/14/16; pups at 1/4 112/136/160; total 82 animals, 328 pups, 55 litters at 6; first slice week 28 and 32, 6.44 and 7.36 months). **Part B: claims 1 to 11 VERIFIED verbatim**; claim 4 returned both statements (JAX page "Available for Registering Interest" and IMSR state live), not reconciled; claim 12: the IMSR gene-level report has 4 distinct strain-state pairs with a `Wwox<` allele, all sperm (GPT:T026095, GPT:T035455, NM-KO-202150, NM-KO-231792), none JAX, while the allele-level query lists JAX:028057 sperm: the gene-level report is incomplete for allele-linked strains, so **allele-level queries were used for the decision** and both are reported. Delegate ambiguities (six, all stated in its file): rounding order, no breeding losses, mating delay not modelled, constant slice yield; they push every number slightly up or down by one unit at most and none changes a decision. What the verifier did not test: that the pages describe stock actually on a shelf, the drivers' primary literature, and the Wwox biology.

## 8. Cost and read-back

Main window (`session_model_census.py --json --dir <own project folder>`, read before landing): 56 turns, claude-sonnet-5-5 x56, effort read back `high` x56, no model change, first-turn context 32,610, peak context 207,319 (below the 250k line), mean 108,318, cache read 5,869,100, cache creation 196,613, output 70,230. Delegate: 36,899 subagent tokens, 6 tool uses, about 42 s; requested sonnet / medium, read back Sonnet 5.5 / medium. No paid service, no spend.

## 9. Proposed dated lines (not landed here; owners decide)

RP-019, RP-024, RP-059 and the slice brief (ADV-373/377 text): "ADV-393 2026-12-03: class-selective Wwox arm feasible from public catalogues as an optional last stage (Aldaz flox, JAX 028057, cryorecovery; the platform's own Aqeilan allele tm2Ria has 0 catalogue strains; bridging arm Syn1-Cre x JAX allele needed first; about 28 to 32 weeks and about 82 knockout animals for two class arms plus bridge); no change to P3, P7 or the resume conditions; see `adv393_class_deletion_feasibility_sci_20261203/RESULT_ADV393_SCI_20261203.md`."

## 10. Limits

Catalogue statements are what pages said at the fetch time, not stock on a shelf; JAX tagline and IMSR state disagree for Emx1-Cre. The MGI to IMSR link for the GemPharmatech floxed strain is by synonym only. EMMA was read through IMSR and IMPC only, not directly. The drivers' own literature (Gorski 2002 PMID 12151506; Taniguchi 2011 PMID 21943598; Xu 2008 PMID 17990269; Zhu 2001 PMID 11297510; Tsien 1996 PMID 8980237) was identified, not read; the recombination notes are the JAX pages' words. The Repudi 2021 text was read as extracted from a two-column PDF (words can interleave). The slice-yield, litter size and correlation inputs are assumptions. The ADV-387 premise that the correction (PMID 43077319) is unread is untouched.

## 11. Files

`PREDICTIONS_ADV393_FIXED_BEFORE_ANY_CATALOGUE_CHECK.md`, `DELEGATE_BRIEF_BLIND_VERIFY.md`, `delegate_blind/`, `receipts/` (`breeding_arithmetic.py`, `breeding_arithmetic.txt`, `extract_catalogue_rows.py`, `catalogue_extracts_20261203.tsv`).
