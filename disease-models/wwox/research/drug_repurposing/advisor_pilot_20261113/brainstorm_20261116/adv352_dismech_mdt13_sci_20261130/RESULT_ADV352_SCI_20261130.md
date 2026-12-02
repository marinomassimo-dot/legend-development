# ADV-352: check of the external report MDT_13 (GSK-3beta, Fbw7, SREBP-2, ketones, myelin) (SCI, 2026-11-30)

Hypothesis level. Not medical advice. Reference genotype class only; no dose, ratio, regimen or exposure figure and no individual-level detail. The report (sha256 0227ccf54c55cf90ce68fe0cac665576bad26b1a439a4aa24c169a6b3090aa04) is an external reference case, never ground truth. Its Monte Carlo outputs, flux control coefficients, probabilities, animal numbers and effect-size multipliers are its own constructions from other systems and are not used here; the report itself states that none is an observation. Its clinical practice point on a diet for infants is NOT imported. Lists, criteria and predictions were committed before any new value (`PREDICTIONS_ADV352_FIXED_BEFORE_ANY_NEW_VALUE.md`, f0185ade2); not blind to ADV-351.

## 0. Decision first

1. **No node qualifies today as a dual-arm (seizure and myelin) target in WWOX.** GSK-3beta is the only one with a WWOX seizure datum (lithium, provoked seizures, germline null mice, one laboratory); none has a WWOX myelin datum for a treatment.
2. **The GSK-3beta to Fbw7 to SREBP-2 chain is a hypothesis with published support for pieces in other cells, not a measured WWOX route.** The report missed the closest brain study (PMID 38719751) and missed that in oligodendrocytes Fbxw7 also degrades MYRF and limits mTOR.
3. **The report is internally inconsistent on sign.** Its synthesis arm needs high GSK-3 (Wnt output low) to destroy SREBP-2; its ApoE arm takes from PMID 42684886 that Wnt ON suppresses APOE (and raises SREBF2). Both cannot act through one pool in one cell without a further assumption (section 3, link e).
4. **The deposits cannot decide the mechanism.** The frozen "SREBP-2-type" criterion is met formally (4 of 5 contrasts), but mouse bulk also lowers the lipogenic (SREBP-1-type) list, cortex more than the SREBP-2 list. Specificity rests mainly on the organoid, where the SREBP-2 score follows the neuron panel library by library. No transcript shows protein degradation.
5. **Proposal to ADV: a dated note only** on UNIT_C v2.2 / RP-054 (add-on readings in the same preparation, section 7). No new row, no card or ranking change.

## 1. Own recompute on the held deposits (animals for mouse bulk, libraries for organoid; own code and a blind delegate agree)

Rank-biserial of each set against all other filtered genes (negative = lower in knockout); rank = position among all sample-label reassignments.

| Contrast (control v knockout) | SREBP-2 targets (20) | lipogenic SREBP-1 list (10) | difference, rank | SREBP-2 non-synthesis (4) |
|---|---|---|---|---|
| cortex, Synapsin-I deletion (4v3) | -0.47, 4/35; 19 of 20 down | -0.69, 2/35; 10 of 10 | +0.22, 28/35 | -0.48 |
| hippocampus, same deletion (2v3) | -0.55, 3/10 | -0.19, 3/10 | -0.36, 3/10 | -0.54 |
| hippocampus, Nestin deletion (2v2) | -0.71, 1/6 | -0.49, 1/6 | -0.22, 2/6 | -0.69 |
| hippocampus, global null (3v2) | -0.60, 1/10 | -0.29, 2/10 | -0.31, 2/10 | -0.22 |
| human organoid (2v4) | -0.53, 2/15 | -0.19, 4/15 (8 genes; -0.07 if SCD is mapped, a deviation) | -0.34, 3/15 | -0.07 |

- No set difference reaches its label floor: the contrast between the two programmes is not established at the replicate unit.
- The SREBP-2 list overlaps the 19 sterol genes already known to fall (ADV-351); it is not an independent confirmation.
- Single genes, log2 knockout minus control, order cortex / hippo S / Nestin / null / organoid (`results/gene_effects.tsv`): Srebf2 -0.68 / -0.36 / -0.15 / -0.35 / -0.17; Srebf1 -0.58 / -0.32 / +0.02 / -0.01 / -0.17; Fbxw7 -0.22 / -0.41 / -0.14 / -0.05 / -0.24; Gsk3b -0.28 / -0.20 / +0.04 / +0.05 / +0.04; Insig1 -0.48 / -0.44 / -0.47 / +0.10 / -0.14; Scap flat except +0.43 (Nestin); Mbtps1 -0.19 / -0.99 / -0.26 / -0.62 / +0.62. No transcript sign of raised GSK-3 or Fbw7.
- Beta-catenin target transcripts (a proxy of Wnt output, not of GSK-3 activity): Axin2 -0.73 / -0.65 / +0.15 / -0.25 / +0.94. No consistent sign.
- Organoid, six libraries: SREBP-2 score against neuron panel r 0.98 (0.94 after removing genotype means), against astrocyte panel -0.38 (-0.84). Lineage or maturity is not excluded.
- Composition only (nuclear class shares, control profiles; one pool per arm): predicts median -0.11 (SREBP-2 list) and -0.02 to -0.05 (lipogenic) against -0.81 and -0.54 in hippocampal bulk, under one fifth. The delegate's own rule gives -0.15 and -0.10. This bounds a share-only effect from nuclei; it does not show the rest is within-cell regulation.
- Nuclei per class: set shifts are tiny (mean rank-biserial about 0.05 or less in size); Srebf2 detection falls in excitatory (0.42 to 0.26), astrocyte (0.30 to 0.20) and committed/newly formed nuclei (0.22 to 0.12), not in OPC or oligodendrocyte nuclei. Descriptive only.

**Which of the four readings fits.** "Lower nuclear SREBP-2 by degradation": NOT TESTABLE FROM THE DEPOSIT. "Lower SREBP-2 transcript": observed (all five), compatible with degradation plus autoregulation and with lower transcription alone. "Composition": a small part. "Lineage maturity": not excluded (organoid). A GSK-3/Fbw7 route acting on both SREBP isoforms would predict both lists to fall: seen in three of four mouse contrasts, not in the organoid by the frozen threshold (-0.19 against -0.2).

**Predictions scored.** Held: SREBP-2 list lower in all five; Srebf2 lower; Ldlr lower in mouse only; Wnt targets without a consistent sign; Acss2 lower in mouse. Wrong: the lipogenic fall in cortex is stronger, not weaker; the criterion was met where I expected no call; Mbtps1 (and in single contrasts Fbxw7, Scap, Gsk3a) not flat; Aacs does not fall with the sterol genes (+0.40 / +0.03 / +0.21 / -0.34 / -0.19); Oxct1 and Bdh1 fall in hippocampal contrasts; composition does not explain more of the lipogenic than of the sterol fall.

**Blind recompute.** legend-delegate, sonnet, effort medium, no report text and none of my values: bulk sets, ranks, set differences and organoid correlations agree to the printed digits; composition values differ by class rule as above (`BLIND_REPORT_ADV352_VERBATIM.md`). Its report arrived before my own run; the statistics were frozen beforehand, so nothing was tuned.

## 2. The chain, link by link

Labels: SUPPORTED AT STATED DEPTH / NOT SUPPORTED / CONTRADICTED / UNVALIDATED HYPOTHESIS.

| Link | Evidence, species and cell, experiment type, read depth | Label |
|---|---|---|
| (a) WWOX loss raises GSK-3beta activity in brain | 32000863 (held; targeted re-read): Ser9 dephosphorylation by western in germline Wwox-null mouse cortex, hippocampus, cerebellum; legend P20, Methods P14 (IT44 route check); legend "representative results of four independent experiments"; phospho/actin and total/actin ratios, one blot shown per genotype, no statistics. Kinase activity NOT measured; no substrate in null brain | SUPPORTED only as a lower Ser9 phospho-signal; "significantly increased activation" NOT SUPPORTED as a quantified result |
| (b1) GSK-3 phosphodegron and Fbw7: SREBP-1 | 19126544 (abstract; cell lines, HeLa by indexing): SREBP1a/1c, Ser434 primes Thr426/Ser430, insulin attenuates. 16825193 (abstract; cells): GSK-3beta recruited to target promoters, SREBP1. 26589965 (abstract; rat hepatoma and liver): SREBP-1c Ser73; GSK-3 inhibitor or siRNA slows degradation | SUPPORTED AT STATED DEPTH for SREBP-1, non-neural |
| (b2) the same for SREBP-2 | 16054087 (abstract; human cells, type not stated there): Fbw7 "also degrades nuclear SREBP1c and SREBP2"; Fbw7 inactivation stabilises nuclear SREBP-1 and -2 and raises cholesterol synthesis. The GSK-3 dependence in that abstract is stated for SREBP1a, not SREBP2. No in-vivo experiment in the abstract. 38719751 (targeted full text): mitochondrial-translation stress raises GSK-3beta Tyr216 phosphorylation, lowers nuclear Srebp2 and sterol genes; GSK-3 inhibitor restores nuclear Srebp2 and Srebp1; Fbw7 knockdown restores (MEF; one blot, n=1) | SUPPORTED AT STATED DEPTH for Fbw7 on SREBP-2; GSK-3 dependence of SREBP-2 rests on 38719751 |
| (c1) SREBP output limits oligodendrocytes | 27385127 (abstract; PMC route returned HTTP 500 twice; mouse primary OPC cultures; pharmacological S1P inhibitor, blocks SREBP-1 AND -2): less process growth and MBP; exogenous cholesterol rescued process extension (the abstract claims no MBP rescue) | SUPPORTED AT STATED DEPTH, not SREBP-2-specific; oligodendrocyte-autonomous in culture |
| (c2) Qki-5 / Srebp2 | 33942715 (abstract; PMC 503; neonatal mouse, Qki deletion in neural stem cells or OPCs): less cholesterol and defective myelinogenesis "without compromising their differentiation" into myelinating oligodendrocytes | CONTRADICTS the report's step "lower sterol synthesis, impaired OPC maturation" for DIFFERENTIATION; supports it for myelin membrane assembly |
| (d) GSK-3 or Fbw7 to SREBP-2 in oligodendrocyte lineage or astrocytes | 38719751: HOG human oligodendroglioma line (GSK-3 Tyr216, sterol genes, Srebp2 localisation) plus neuron-specific p32 knockout white matter. PubMed 2026-11-30: "(GSK3 OR glycogen synthase kinase) AND SREBP2 AND (oligodendrocyte OR astrocyte OR brain)" 1 hit (that paper); "Fbxw7 AND (oligodendrocyte OR astrocyte) AND (myelin OR SREBP)" 6 hits, 4 read at abstract level (none links Fbxw7 to SREBP in glia), 2 not opened; "WWOX AND (SREBP OR cholesterol biosynthesis)" 0 hits | Nothing in PRIMARY oligodendrocytes or astrocytes in this corpus; nothing in WWOX |
| (d2) what else Fbw7 does in oligodendrocytes (missing from the report) | 26538655 (abstract; zebrafish): Fbxw7 limits myelination through mTOR. 40841354 (abstract; zebrafish, mouse, OL cultures): FBXW7 degrades N-MYRF; loss lengthens sheaths and later gives myelin abnormalities. 29472293 (abstract; hepatoma cell line): MyRF degradation by SCF-Fbw7 depends on GSK-3 | A competing oligodendrocyte route for the same enzymes; UNVALIDATED for WWOX |
| (e) Wnt, GSK-3 and SREBF2 in astrocytes | 42684886 (abstract; inflammation and transgenic Wnt activation): Wnt raises astrocytic SREBF2 protein and cholesterol, lowers APOE and efflux. 15791206 (abstract; knock-in mice and cells): Wnt inactivates GSK-3 normally when Ser9/Ser21 cannot be phosphorylated | The SREBF2 sign is compatible with "less GSK-3, more SREBP-2"; the APOE sign is the opposite of what the report needs where GSK-3 is high |

**Competing explanations for (e), with the separating observable** (same preparation, per cell type): (i) one GSK-3 pool: a GSK-3 inhibitor in astrocytes raises nuclear SREBP-2 and lowers APOE; (ii) beta-catenin transcription independent of SREBP phosphorylation: stabilised beta-catenin reproduces both, and beta-catenin knockdown abolishes the inhibitor effect; (iii) separate pools (Ser9-regulated insulin/Akt pool, Wnt/Axin pool, Tyr216-activated pool): Ser9 signal changes without Axin2 or beta-catenin change. For link (a) the rival to "WWOX binds and restrains GSK-3" is systemic state: germline nulls are hypoglycaemic and failing at P14 to P20 and after seizure onset, and Ser9 phosphorylation follows insulin/Akt. Observable: Ser9, Tyr216 and Akt phospho-signal before the first seizure (P7 to P8) and in a neuron-restricted deletion without systemic metabolic disease.

**GSK-3 and myelin rows (ADV-349, ADV-350; MDT_07, MDT_09, MDT_10 not reopened).** No contradiction row closes. The route adds a mechanism by which GSK-3 inhibition could help lipid synthesis and MYRF stability in differentiating or mature oligodendrocytes, while stabilised beta-catenin can delay OPC differentiation (held reading of 2026-11-20). Predicted pattern under a GSK-3 inhibitor if both act: fewer newly differentiating cells, more membrane or MBP per differentiated cell. The UNIT_C v2.2 stage readout already measures the first half; a per-cell nuclear SREBP-2 or MYRF reading would measure the second.

## 3. AACS and acetyl-CoA (part 2)

| Claim | Check | Label |
|---|---|---|
| AACS activates acetoacetate in cytosol for lipid synthesis, bypassing citrate and ATP-citrate lyase; used by developing brain | 37356666 (review; targeted full text), citing rat suckling-period incorporation work not re-read here | SUPPORTED AT STATED DEPTH (review) |
| SREBP-2 regulates AACS; AACS rises E16.5 to E18.5 | 23000407 (abstract; Neuro-2a, primary neurons, mouse embryo brain) | SUPPORTED AT STATED DEPTH, neurons only |
| AACS present in both compartments of an astrocyte-to-oligodendrocyte relay | 15992942 (abstract; rat in situ: glial in cerebellum, neuronal in cortex; glial type not identified) | NOT SUPPORTED |
| Whole-brain carbon surplus shows two-carbon units are not limiting | arithmetic on borrowed inputs; no WWOX or brain-cell pool measurement | NOT TESTABLE; does not transfer to a cell or compartment pool |
| WWOX SDR loss predicts substrate accumulation, not a synthetic block | 21476439 (held, complete read): bacterially expressed SDR domain, steroid substrates; no cholesterol-synthesis intermediate tested | inference to the sterol pathway NOT SUPPORTED |

**Intracellular level.** Total energy supply, compartment and flux are four different questions. Cytosolic lipogenic acetyl-CoA can come from citrate (Slc25a1, Acly), acetoacetate (Aacs) or acetate (Acss2); mitochondrial and nuclear pools are separate; a peroxisomal contribution in oligodendrocytes was not assessed (no source read). In the deposits, Acly, Acss2 and Slc25a1 are lower in all four mouse bulk contrasts (several are SREBP targets, and composition applies), Aacs is not, and the organoid is flat for Acly and Acss2. mRNA says nothing about pool or flux.
**A source the report omits (POST HOC here).** N-acetylaspartate made in neurons and cleaved by aspartoacylase supplies acetate for myelin lipid synthesis (15784740, abstract; Aspa-null mouse and Canavan white matter). Nat8l (synthesis) is -0.81 / -1.28 / -0.43 / -0.52 / -0.01 and Aspa -0.91 / -1.40 / -0.60 / -0.92 / below filter. Aspa is oligodendrocyte-enriched (nuclear detection 0.67 to 0.34), so composition is the first explanation for it; Nat8l is a neuronal question. UNVALIDATED HYPOTHESIS; no WWOX brain NAA measurement was located by one PubMed query (2026-11-30, 7 hits, titles not screened in depth: no claim of absence).
**What would settle it:** isotope-labelled glucose, beta-hydroxybutyrate and acetate traced into sterols and fatty acids in Wwox-deficient and control oligodendrocytes and astrocytes, or in slices from the same animals.

## 4. Ketogenic diet and myelin, by process (part 3)

| Source (depth) | Process measured | Species, age, exposure | Cholesterol limiting? | Reading |
|---|---|---|---|---|
| 30919030 Pelizaeus-Merzbacher (targeted full text) | developmental hypomyelination model; separately, adult remyelination after cuprizone | Plp1-transgenic mouse, research diet from 2 to 12 weeks of age; wild-type adults 8 to 10 weeks | Cholesterol is sequestered with PLP in that disease; dietary cholesterol helped only with a leaky barrier; no ketone-carbon tracing found in the sentences searched | SUPPORTED AT STATED DEPTH; not a neonatal start |
| 42142545 BTBR (abstract) | g-ratio and MBP isoform in cerebellum; title says remyelination but no demyelinating paradigm | BTBR mouse, 5-week research diet, age not in abstract | not tested | myelin measures changed; "remyelination" NOT SUPPORTED by the design as stated |
| 33962394 spinal cord injury (targeted full text) | protection or growth of myelin at an injury site; RNA enrichment of sterol-synthesis genes | adult-type injury rats, research diet | not tested | SUPPORTED AT STATED DEPTH for RNA and staining; no sterol flux |
| 30733434 AMPK/Insig (abstract) | none (no myelin, no brain, no diet) | cell lines and mouse liver; SREBP-1 | not applicable | the report's brain brake NOT SUPPORTED |
| 42684886 (abstract) | oligodendrocyte differentiation and myelin genes under astrocytic Wnt activation | mouse; no diet | ApoE-delivered cholesterol | not a ketogenic study |
| 42157466 (abstract) | lipid spectroscopy, not myelin | rat, PRENATAL exposure, effects mainly in adult males | not tested | not a postnatal therapeutic exposure |
| 24168053 (abstract) | MRI volumes and growth | mouse, GESTATIONAL exposure with maternal ketoacidosis and fostering | not tested | not a postnatal therapeutic exposure |

No study here measures primary developmental myelination under a diet begun before myelination onset, and none is in WWOX. Research diets, prenatal exposure and a paediatric therapeutic regimen are not equivalent. LEGEND holds no measured brain sterol datum in any WWOX system. The 27239035 fasting-mimicking study was not checked (a different intervention by its own title in the report's quotation).
**Seizure side:** 40907095 (abstract; meta-analysis, infantile spasms of mixed causes) calls its own evidence predominantly low-certainty with publication bias, which the report omits; 40570615 (abstract; open randomised trial, infants 6 to 24 months, mixed causes) says "may not be inferior". Neither is WWOX. Held WWOX evidence for the diet stays case-level and uncontrolled.

## 5. Integration with ADV-351 (part 4)

| Observation of ADV-351 | Could a GSK-3/Fbw7 route explain it? | Distinguishing observable |
|---|---|---|
| Sterol-synthesis genes lower in five bulk contrasts | In part (lower nuclear SREBP-2, then autoregulation) | nuclear against precursor SREBP-2 protein, per animal |
| Lipogenic list lower in mouse, not in organoid | Mouse yes, organoid poorly | SREBP-1 and -2 nuclear protein in the same samples |
| Shift tiny and mixed per nuclear class; oligodendrocyte nuclei not down | Not explained | per-class protein or sorted-cell RNA with 3 or more animals per arm |
| Export genes down in bulk, up in nuclei | Not explained (lower sterol would lower LXR targets, matching bulk only) | ApoE and ABCA1 protein and efflux in astrocytes |
| ApoE/ABCA1 transport | Not explained; the report's Wnt argument has the wrong sign for a high-GSK-3 cell | link (e) observables |
| MYRF lower in mouse bulk, higher in organoid | A second route exists (Fbw7 on N-MYRF); mRNA cannot test it | N-MYRF protein in Olig2-positive nuclei |
| Sterol fall in the Synapsin-I deletion | GSK-3 was measured only in the germline null | Ser9 and Tyr216 in the neuron-restricted deletion |
| Cntn1 and composition findings | Not addressed by this route | as ADV-351 |

## 6. Final synthesis: nodes that could act on both seizures and myelin (hypotheses, no ranking)

| Node | WWOX-specific measurement held | Seizure arm | Myelin arm and process | Main contradiction | Cheap discriminating measurement | Fits RP-054 preparation? |
|---|---|---|---|---|---|---|
| GSK-3beta | Ser9 signal lower, germline null, one blot, P14/P20 | lithium abolishes provoked PTZ seizures in null pups (one lab; held ADV-051 reading: looks general) | none in WWOX; elsewhere sign differs by stage and system | beta-catenin delay of OPCs against SREBP/MYRF stabilisation | Ser9, Tyr216, Akt, Axin2 before first seizure | yes (add-on) |
| SREBP-2 / sterol supply | transcripts only | none | myelin membrane assembly (Qki), culture process growth; not differentiation | Qki: differentiation preserved without cholesterol synthesis; WWOX nuclei show fewer mature oligodendrocytes | per-animal sterol mass spectrometry and nuclear SREBP-2 | yes (as ADV-351) |
| ApoE / LXR | RNA: NR1H2/NR1H3 lower, APOE variable | none in WWOX (bexarotene dossier: systemic paediatric development deferred) | astrocyte-to-OL supply in an inflammation model; remyelination elsewhere | export RNA up in nuclei, down in bulk; Wnt sign | efflux and ApoE protein from Wwox-deficient astrocytes | partly (needs astrocyte cultures) |
| AMPK | AMPK phosphorylation changed in Wwox-loss skeletal muscle (metformin dossier); none in brain | none in WWOX | sign unfavourable for SREBP processing in liver cells | liver SREBP-1 result applied to brain SREBP-2 | brain phospho-AMPK per animal | add-on only |
| Ketone metabolism | RNA: Oxct1, Bdh1 lower in some hippocampal contrasts; Acss2, Acly lower; systemic hypoglycaemia | case-level in WWOX; general infantile-spasm evidence low-certainty | juvenile-start developmental model and adult remyelination elsewhere | gestational exposure restricts growth; no WWOX sterol limitation shown | labelled-ketone tracing into sterols | no as a first arm (a diet changes seizures and fuel at once) |
| NAA-derived acetate (new, post hoc) | Nat8l and Aspa RNA lower in mouse bulk | none | myelin lipid synthesis (Aspa-null) | composition for Aspa; organoid Nat8l flat | brain NAA and acetate by MRS or mass spectrometry | yes (same tissue) |
| Held, myelin only | clemastine and EBP-route material (ADV-351 B3) | none | differentiation or remyelination elsewhere | EBP confound | sterol profile per compound | not a dual-arm candidate |

## 7. What is new, what changes

**New to LEGEND (this pass):** 38719751 (GSK-3 to SREBP-2 in a brain model and an oligodendroglioma line); Fbw7 on MYRF and mTOR as a rival oligodendrocyte route; Qki evidence that cholesterol-synthesis loss spares differentiation; Ser9 phosphorylation not needed for Wnt signalling; the report's sign inconsistency; the SREBP-2 against SREBP-1 recompute; NAA-route RNA (post hoc).
**Already held:** sterol-set fall and its limits, composition, export genes down in bulk (ADV-351); the Ser9 limitation of 32000863 (IT44, ADV-325); the stage-dependent sign of GSK-3 inhibition (2026-11-20); lithium looks general (ADV-051).
**Proposed dated note for UNIT_C v2.2 / RP-054 (ADV decides):** "GSK-3 to SREBP-2 is an unvalidated route (Ser9-only WWOX datum; no WWOX SREBP or sterol protein measure). If the GSK-3 arm is run, add on the same animals: Ser9, Tyr216 and Akt signal before the first seizure; nuclear SREBP-2 and N-MYRF in Olig2-positive cells; sterols by mass spectrometry." No new row, card or ranking change.

## 8. Limits and route results

Most citations at abstract level; targeted sentence reads for 32000863, 37356666, 30919030, 33962394, 38719751; no figure image was viewed in this pass. Europe PMC returned HTTP 500 for 27385127 (twice) and 503 for 33942715; neither was retried further. 16054087, 19126544, 16825193, 23000407, 15992942 have no PMC copy. One read of a task output file under /tmp/claude-1000 was refused by the harness classifier (that path is off limits for this mandate); not retried. Nuclear data: one pool per arm. Sample overlap between mouse contrasts unknown. Abstract and PubMed-sourced statements: per PubMed records. DOIs: 32000863 10.1186/s40478-020-0883-3; 19126544 10.1074/jbc.M807906200; 16054087 10.1016/j.cmet.2005.04.010; 26589965 10.1042/BSR20150234; 16825193 10.1074/jbc.M604983200; 27385127 10.1111/jnc.13721; 33942715 10.7554/eLife.60467; 42684886 10.1016/j.celrep.2026.117871; 38719751 10.26508/lsa.202302423; 26538655 10.1523/JNEUROSCI.4968-14.2015; 40841354 10.1038/s41467-025-62715-9; 29472293 10.1074/jbc.RA117.000741; 15791206 10.1038/sj.emboj.7600633; 37356666 10.1016/j.jlr.2023.100407; 23000407 10.1016/j.bbrc.2012.09.076; 15992942 10.1016/j.bbaexp.2005.05.006; 15784740 10.1073/pnas.0409184102; 30919030 10.1007/s00401-019-01985-2; 42142545 10.1016/j.jnutbio.2026.110417; 33962394 10.18632/aging.202969; 30733434 10.1038/s41467-019-08585-4; 42157466 10.1021/acschemneuro.6c00111; 24168053 10.1186/1471-2393-13-198; 40907095 10.1016/j.seizure.2025.08.029; 40570615 10.1016/j.pediatrneurol.2025.05.027.
