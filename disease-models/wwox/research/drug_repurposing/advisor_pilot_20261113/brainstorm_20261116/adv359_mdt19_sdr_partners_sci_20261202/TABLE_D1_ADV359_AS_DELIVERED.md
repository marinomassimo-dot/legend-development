# TABLE D1 (ADV-359), as delivered: partner domain mapping and neglected-source search

Producer: delegate D1 (sonnet, effort high), one pass, 2026-12-02. Hypothesis-level research support. Nothing here is medical advice. Public-edition scope: no individual-level detail.
Source attribution: According to PubMed (NCBI E-utilities and the PubMed MCP tool), PubMed Central page text, UniProt REST (Q9NZC7). DOIs are given per row; each is `https://doi.org/<DOI>`.

## 0. Read this first (what the table does and does not establish)

Depth words used below, and only these: **title** (title seen), **abstract** (PubMed abstract read), **full text, targeted** (PMC page text downloaded; passages located by keyword search and read, not read end to end), **secondary** (a statement about the paper made by a later paper or by UniProt, not seen in the paper itself). A "repo hits" figure is the number of files under `disease-models` whose text contains the PMID string (`grep -rl`); it counts mentions, including the ADV-359 brief files where they cite the PMID, and is not a record of a read. Replicate unit and n: "not stated" means I did not find it in the text I read, not that the paper omits it.

Route outcomes (recorded, not worked around):
- `jbc.org` article page: HTTP 403, "Just a moment..." challenge page (2026-12-02). Not retried by another route. Consequence: the JBC primaries (12514174, 16219768, 15126504) were read at abstract depth only; none has a PMC id.
- `nature.com/articles/onc2009120` (Oncogene, DVL2 paper 19465938): page loads, article body is behind subscription; abstract depth only; no PMC id.
- Europe PMC `fullTextXML`: HTTP 500 for PMC384759, PMC4211377, PMC3979411 (works for others). NCBI `efetch db=pmc` returned abstract-only for those three (not in the open-access subset). The PMC web article page (HTTP 200) gave the text for all three; that is the "full text, targeted" route for them.

Headline findings (each is a reading of the rows below, not a verified conclusion):
1. **DVL: the literature disagrees on the domain.** Abu-Odeh 2014 (24550385) maps DVL1 to WW1 (GST-WW1 yes, WW1 W44F/P47A mutant no, DVL1 Y553A attenuates, GST-SDR "very weakly") and says DVL2 "has recently been reported" to bind through the SDR (their ref 38 = Bouteille 2009, 19465938). I could not read Bouteille's mapping (paywall); the SDR statement for DVL2 is secondary. The same paper warns that GST-WW2 and GST-SDR fusions expressed poorly in HEK293, so a negative for SDR in that paper is confounded by fusion stability.
2. **p53 is the partner with a failed co-IP.** Aqeilan 2004 (15070730) could not co-IP p53 with human Wwox in 293 cells under conditions where p73 worked (their Fig 1C), while the Chang group reports a Tyr33-phosphorylated-WW1 to Ser46-phosphorylated-p53 interaction (16219768, abstract only; murine WOX1). UniProt's sentence "WW 1 domain mediates interaction with TP53" cites 15064722, 15070730 and 15548692; none of the three, as I read them, maps p53 to a WWOX region (PPxY ligand/WW1 in general; p73; AP-2gamma).
3. **Tau: no second independent mapping found.** The only mapping is the 2004 JBC paper (abstract: "Mapping analysis showed that WOX1 bound Tau via its COOH-terminal ... domain"; method not visible at abstract depth). Wang 2012 (22193544, held) reports no Tau co-IP from SH-SY5Y lysate and attributes the discrepancy to expression system. UniProt's "Region 125-414, Interaction with MAPT" is annotation, not a new experiment.
4. **A partner binding that does not need the WW domains has a precedent:** HTLV-I Tax binds WWOX with the Y33R mutant intact, and the paper states that deleting both WW domains does not change Tax binding ("data not shown") (21115974).
5. **GSK-3 in the oligodendrocyte lineage: the external report's empty search looks like a query failure.** A title-restricted query returns 19 PubMed records including in vivo work in both directions (Topic B1).
6. **C-terminal exon 9 region:** a 13-bp exon-9 deletion in the lde rat (frameshift, aberrant C-terminus) leaves no detectable Wwox protein on Western (19500159, abstract); a human homozygous Gly372Arg exon-9 missense family was reported without any protein-level test of that allele (24369382, full text, targeted). No structural study of 353-414 was found.

## Part A. Partner domain mapping

Format per row: PMID | DOI | PMC | species, cell type | replicate unit, n | region mapped | method | point mutant or fragment only | depth | repo hits (up to three files, paths relative to `disease-models/wwox/`).

### A1. p53 (TP53)

| Field | Chang 2005, JBC | Aqeilan 2004, PNAS (p53 as a negative; p73 mapped) | Ludes-Meyers 2004, Oncogene |
|---|---|---|---|
| PMID | 16219768 | 15070730 | 15064722 |
| DOI | 10.1074/jbc.M505590200 | 10.1073/pnas.0400805101 | 10.1038/sj.onc.1207680 |
| PMC | none | PMC384759 | PMC4143251 |
| Species, cells | murine WOX1; abstract names L929 mouse fibroblasts, U937 human monocytic cells and "several tested cancer cells" | human Wwox; HEK293 (human), NIH 3T3 (mouse), MCF-7, SAOS-2 | human WWOX; protein arrays, MCF-7 localisation |
| Replicate unit, n | not stated (abstract only) | not stated in the passages read | not stated (not read at that depth) |
| Region mapped | phospho-Tyr33 (first WW domain) form binds Ser46-phosphorylated p53; "mapping by yeast two-hybrid and co-IP" (abstract). Which p53 segment and whether any non-WW1 WWOX fragment was tested: not visible | for p73: WW1 and the p73 PPPPY (482-488) motif. For p53: **no binding detected**: "we were unable to demonstrate p53 binding to Wwox (Fig. 1C)" | WW1 recognises PPxY ligands (general rule, not a p53 mapping) |
| Method | yeast two-hybrid, co-IP, siRNA knockdown, dominant-negative WOX1 | Myc-Wwox / HA-p73 co-IP, Y33R and Y61R point mutants, GST-WW1(1-50) pull-down, p73 Y487A mutant | peptide ELISA, protein arrays |
| Point mutant or fragment | Tyr33 to Arg (point mutant) per abstract | point mutants (Y33R, Y34F, Y61R) and the GST first-50-residue fragment | PPxY point mutation in SIMPLE |
| Depth | abstract | full text, targeted | abstract |
| Repo hits | 39: analysis/wwox_nmd_assay_census_20260922.md; analysis/chang_aldaz_contradiction_packet_20260920.md; research/operator_pdf_wishlist_20261021.md | 134: disease_model.md; analysis/OVERNIGHT_CHECKPOINT_20260922.md; analysis/near_miss_cases/index.md | 93: analysis/interneuron_sparing_rule_test_20260923.md; analysis/lectin_readout_domain_dependence_20260921.md; analysis/data/pathograph_export.jsonl |

Further p53 sources seen: the Chang group's own review text (35883580, PMC9323965, secondary) repeats "pY33-WWOX binds pS46-p53"; 12514174 (JNK1 paper, abstract) states the dominant-negative WOX1 "bound p53 but could not interact with JNK1, as determined in yeast two-hybrid analysis". 2024 TRAF2 paper (39420317) uses WWOX/p53 yeast binding as a positive control with full-length WWOX only. Fragment-level p53 mapping (WW1 alone, WW2 alone, SDR alone, linker): **not found** in a source I could read. Dated negative: PubMed query Q-A1 and Q-A10 (section Query log), 2026-12-02.

### A2. JNK1 (MAPK8)

| Field | Value |
|---|---|
| PMID, DOI, PMC | 12514174; 10.1074/jbc.M208373200; none |
| Species, cells | murine WOX1 in L929 fibroblasts, human U937 cells and "other cell types" (abstract) |
| Replicate unit, n | not stated (abstract only) |
| Region mapped | Tyr33 of WOX1 (first WW domain): Tyr33-to-Arg "abrogated its binding interaction with JNK1"; a dominant-negative WOX1 "could not interact with JNK1" in yeast two-hybrid. No SDR fragment result visible |
| Method | co-IP (activated JNK1 with phosphorylated WOX1), point mutant, yeast two-hybrid |
| Point mutant or fragment | point mutant (Y33R) plus a dominant-negative construct |
| Depth | abstract. Secondary: 30158849 (Front Neurosci review) states the first WW domain binds JNK, phosphorylation-dependent |
| Repo hits | 52: analysis/wwox_nmd_assay_census_20260922.md; analysis/chang_aldaz_contradiction_packet_20260920.md; analysis/data/pathograph_export.jsonl |

### A3. NF-kappaB (p65/RelA, NFKB1)

No paper found that maps which WWOX region binds p65/RelA or NFKB1. Dated negative: Q-A3 (MCP, 0 hits) and Q-A11/Q-A16 (E-utilities, 15 and 21 hits, all read at title level and the five closest at abstract or full-text-targeted level), 2026-12-02. What exists:

| PMID | DOI | PMC | What it shows about p65 | Region mapped | Method | Depth |
|---|---|---|---|---|---|---|
| 21115974 (Blood 2011) | 10.1182/blood-2010-08-303073 | PMC3318777 | WWOX prevents Tax-induced IKKalpha recruitment to RelA and RelA Ser536 phosphorylation; no direct WWOX-RelA binding shown in the passages read. Tax binds WWOX with Y33R mutant intact; "N-terminal deletion of both WW domains does not affect WWOX binding to Tax (data not shown)" | none for p65; **WW-independent** for Tax | co-IP (293 cells, endogenous in HTLV-I T cells), Y33R point mutant | full text, targeted. Repo hits 70 (analysis/orchestration_reviews/2026-09-09_reconciliation_54.md; .../2026-09-11_scientist_due_diligence_as_is.md; .../data/2026-09-09_transfer_manifest.jsonl) |
| 32764489 (Cancers 2020) | 10.3390/cancers12082189 | PMC7464583 | co-IP of endogenous WWOX with NF-kappaB p65 in mouse lung lysates after peptide treatment; tissue co-IP, no domain mapping, BALB/c mice | not mapped | co-IP from organ lysates | full text, targeted. Repo hits 29 (analysis/sdr_missense_readout_assessment_20260920.md; analysis/peptide_intervention_audit_20260920.md; analysis/chang_ncku_wave1_20260920.md) |
| 19918364 (PLoS One 2009) | 10.1371/journal.pone.0007820 | PMC2771921 | co-activation in rat DRG neurons after nerve transection; association by expression/localisation, not binding mapping | not mapped | immunostaining | abstract (title-level relevance). Repo hits 50 |
| 17567906 (BMC Mol Biol 2007) | 10.1186/1471-2199-8-50 | PMC1904229 | Zfra binds TRADD and restrains NF-kappaB; not a WWOX-p65 binding paper | not mapped | co-IP of Zfra | abstract. Repo hits 42 |

### A4. TRAF2

| Field | Value |
|---|---|
| PMID, DOI, PMC | 39420317; 10.1186/s12964-024-01866-6; PMC11487720 (primary mapping paper). 25779665; 10.18632/oncotarget.3153; PMC4480731 (earlier TRAF2 paper, no WWOX-TRAF2 binding test found) |
| Species, cells | mouse Wwox cDNA constructs and human TRAF2 cDNA in yeast (CytoTrap); FRET and cell-death work in COS7 (monkey) and L929S (mouse) cells |
| Replicate unit, n | not stated for the yeast and FRET panels in the passages read |
| Region mapped | **indirect**: full-length WWOX binds full-length TRAF2; "TRAF2 did not bind the SDR domain of WWOX (Fig. 6E), suggesting that the N-terminal WW domains of WWOX interact with TRAF2". No WW1-only, WW2-only or point-mutant test reported |
| Method | Ras-rescue yeast two-hybrid (CytoTrap), FRET microscopy (association drops at 4 degrees C) |
| Point mutant or fragment | fragment (SDR) as negative; no point mutant |
| Depth | full text, targeted (both papers) |
| Repo hits | 39420317: 17 (analysis/legacy_reconstruction_sweep_20260922.md; research/wave4_batch_selection_20261019.md; analysis/wwox_missense_abundance_lysis_census_20260922.md). 25779665: 40 (research/surface_census.md; analysis/data/pathograph_export.jsonl; research/wave4_batch_selection_20261019.md) |

### A5. p16 (CDKN2A)

**Not mapped.** No paper found reporting a physical WWOX-p16 interaction. Dated negative: Q-A6 (MCP, 1 hit), Q-A13 (6 hits), Q-A17 (8 hits), 2026-12-02. The closest record, 37897534 (Cell Mol Life Sci 2023, DOI 10.1007/s00018-023-04950-1, PMC10613160), reports p16Ink4a among CDK inhibitors rising after serial passage in the context of WWOX loss and senescence escape; expression, not binding (full text, targeted; repo hits 95: analysis/wwox_missense_stability_census_20260922.md; analysis/earliest_lesion_developmental_timeline_20260921.md; analysis/data/pathograph_export.jsonl). Other hits are promoter methylation or copy-number papers (25720522, 24454681, 22855598, 32617189, 18519675, 17019711), title-level only.

### A6. HIF1alpha (HIF1A)

| Field | Value |
|---|---|
| PMID, DOI, PMC | 25012504; 10.1038/cdd.2014.95; PMC4211377 |
| Species, cells | mouse (Wwox WT and KO MEFs; mouse tissue); human HEK293/293T for pull-down and co-IP |
| Replicate unit, n | pull-down and co-IP panels: not stated. Other panels state n per genotype or per condition (e.g. glucose assays n=5 per genotype; qPCR WT=4, KO=4) |
| Region mapped | **WW1**: in GST fusions of truncated WWOX domains "only GST-WW1 domain-containing vectors were able to precipitate HIF1alpha" (Supplementary Fig S6A, not seen); full-length GST-WWOX precipitates HIF1alpha but the W44F/P47A mutant does not |
| Method | mammalian GST pull-down of domain fragments, GST pull-down of full-length vs mutant, co-IP of endogenous WWOX with endogenous HIF1alpha (HEK293T, proteasome inhibitor), lentiviral rescue of KO MEFs |
| Point mutant or fragment | both: fragments and the WFPA (W44F, P47A) point mutant |
| Depth | full text, targeted |
| Repo hits | 217: analysis/DISCOVERY_TRACE_lysis_chemistry_20260922.md; analysis/therapeutic_overclaim_closure.md; analysis/mechanism_intervention_map.md |

### A7. DVL2 (and DVL1/DVL3)

| Field | Bouteille 2009 (DVL2, primary) | Abu-Odeh 2014 (DVL1 mapped; DVL2 only mass spectrometry) |
|---|---|---|
| PMID | 19465938 | 24550385 |
| DOI | 10.1038/onc.2009.120 | 10.1074/jbc.M113.506790 |
| PMC | none | PMC3979411 |
| Species, cells | human; abstract names a two-hybrid system, co-IP and Wnt reporter work (cell lines not visible at abstract depth) | human HEK293 and HeLa |
| Replicate unit, n | not stated | proteomic pull-downs "repeated at least three times in two independent experiments"; blots: n not stated |
| Region mapped | abstract: "physical association between WWOX and the Dishevelled protein (Dvl) family"; region not given in the abstract. **Secondary**: 24550385 states DVL2 "has recently been reported to bind with WWOX through its SDR domain (38)" (their ref 38 is this paper) | DVL1: **WW1** (GST-WW1 pulls down FLAG-DVL1, WW1-W/P mutant does not; full-length WWOX W/P mutant attenuates it and DVL1 Y553A (PPxY) attenuates it "to a lesser extent"); GST-SDR "interacted very weakly with DVL1". DVL2 was a mass-spectrometry candidate (4 unique peptides) via WW1; not validated. DVL3: not reported in either paper as read |
| Method | yeast two-hybrid, co-IP | GST pull-down of domain fragments and mutants, endogenous co-IP (DVL1, ITCH, AMOT), MS and phage display |
| Point mutant or fragment | not visible | both (fragments GST-WW1, GST-SDR; WFPA point mutant; DVL1 Y553A) |
| Depth | abstract; full text paywalled | full text, targeted |
| Repo hits | 89: analysis/function_per_molecule_assay_design_20260922.md; analysis/wwox_activity_sensor_census_20260921.md; analysis/wwox_functional_readout_tractability_20260922.md | 80: analysis/wwox_nmd_assay_census_20260922.md; analysis/lectin_readout_domain_dependence_20260921.md; analysis/data/pathograph_export.jsonl |

Caveat from the 2014 paper itself: attempts to raise GST-WW2 and GST-SDR expression failed ("stability- and/or half-life-related behavior"); GST-WW1,2 pulled down less than GST-WW1 alone. UniProt Q9NZC7 lists "Interacts with DVL1, DVL2 and DVL3" with 19465938 as evidence and does not give a domain.

### A8. Tau (MAPT)

| Field | Value |
|---|---|
| PMID, DOI, PMC | 15126504; 10.1074/jbc.M401399200; none (Sze 2004). Comparator: 22193544; 10.1038/cdd.2011.188; PMC3354054 (Wang 2012, held) |
| Species, cells | Sze: human hippocampal tissue (AD vs control), human SK-N-SH neuroblastoma, COS cells, mouse cells (MeSH). Wang: human SH-SY5Y |
| Replicate unit, n | Sze: not stated (abstract only). Wang: neurite counts "mean +/- S.E. from three independent experiments"; co-IP panels: n not stated |
| Region mapped | Sze (abstract): "Mapping analysis showed that WOX1 bound Tau via its COOH-terminal short-chain alcohol dehydrogenase/reductase domain." Method of that mapping is not visible at abstract depth (the abstract lists yeast two-hybrid, co-IP and siRNA among its methods by MeSH) |
| Second independent method beyond the 2004 two-hybrid paper | **None found.** Wang 2012 reports the opposite for the endogenous-lysate co-IP: WWOX-HA was immunoprecipitated "Tau was not co-immunoprecipitated in the complex ... indicating that WWOX does not stably interact with Tau in SH-SY5Y cells" (Supplementary Figure A, not seen), and notes the inconsistency "may [be] due to the different expression systems used". Later Chang-group papers (27551439, 25650666, 30158849) restate SDR-domain binding of Tau as a prior result; no new mapping experiment located in the passages searched. UniProt "Region 125-414, Interaction with MAPT" is annotation |
| Point mutant or fragment | not visible for Sze; Wang used the L404A point mutant for GSK-3beta, not for Tau |
| Depth | Sze: abstract. Wang: full text, targeted |
| Repo hits | 15126504: 93 (analysis/sdr_missense_readout_assessment_20260920.md; analysis/wwox_nmd_assay_census_20260922.md; analysis/wwox_sdr_function_per_molecule_census_20260921.md). 22193544: 195 (analysis/DISCOVERY_TRACE_lysis_chemistry_20260922.md; analysis/sdr_missense_readout_assessment_20260920.md; analysis/OVERNIGHT_CHECKPOINT_20260922.md) |

### A9. ITCH

| Field | Value |
|---|---|
| PMID, DOI, PMC | 24550385; 10.1074/jbc.M113.506790; PMC3979411 (Abu-Odeh 2014) |
| Species, cells | human HEK293 (pull-down, co-IP, ubiquitination), HeLa (confocal); Itch-deficient cells described elsewhere |
| Replicate unit, n | not stated per panel; densitometry shown for some blots |
| Which protein carries the PPxY, which the WW domains | **ITCH carries the ligand motifs**: two LPxY motifs (Y623 and Y839 tested); **WWOX WW1 is the binding module**. GST-WW1 pulls down MYC-ITCH, the WW1 W44F/P47A mutant does not; full-length WWOX co-IPs about 35 percent of expressed ITCH; GST-NEDD4 does not bind WWOX; endogenous WWOX-ITCH co-IP in HEK293. ITCH-Y623A and ITCH-Y839A reduce GST-WWOX pull-down (the Y839A and double mutants also lowered ITCH expression, so this is confounded). ITCH's own four WW domains binding a WWOX motif was **not tested** in the passages read |
| Further | ITCH catalytic mutant C830A still binds WWOX; ITCH mediates Lys63-linked polyubiquitination of WWOX (Lys274 mainly) and favours nuclear localisation; phage display consensus (L/P)PxY |
| Method | GST pull-down of fragments and mutants, co-IP, point mutants on both proteins, MS, phage display |
| Point mutant or fragment | both |
| Depth | full text, targeted |
| Repo hits | 80 (see A7) |

## Part B. Neglected-source search

Each list is at most six papers. "Preparation" is the experimental system. "Depth" uses the section 0 words. "Reject if" is the observation that would remove the paper's relevance to the stated topic.

### B1. GSK-3 in the oligodendrocyte lineage and myelination

Query failure check: Q-B1a (title-restricted GSK-3 AND oligodendrocyte/myelin/OPC) returned 19 records on 2026-12-02; Q-B1b (title-or-abstract version) returned 66. A search returning "nothing on topic" for this subject was therefore very likely a query defect (for example a MeSH-only or exact-phrase query), not an empty literature. Direction of effect is **not uniform across papers** (row 4 is opposite to rows 1 and 3).

| # | PMID | DOI | Species, preparation | Depth | What it shows | Reject if |
|---|---|---|---|---|---|---|
| 1 | 21319221 (Glia 2011) | 10.1002/glia.21122 | mouse (postnatal ventricular injection in vivo; ex vivo organotypic rodent optic nerve) | abstract | Several GSK-3beta inhibitors (lithium and others) increase OPs and OLs and promote myelination; inhibition raises OL differentiation, acts in the adult, and stimulates remyelination after chemically induced demyelination; GSK-3beta is called a negative regulator | the effects are lost with a structurally unrelated GSK-3 inhibitor, or are shown to be off-target kinase effects. Repo hits 41 (research/receipt_staging/inv06/FTR-20261107-21319221-95.json; research/drug_repurposing/gsk3_inv09_20261107/BRIEF.md; .../verify/audit_k.md) |
| 2 | 29761559 (Glia 2018) | 10.1002/glia.23453 | mouse, inducible conditional Gsk3b knockout in mature oligodendrocytes, acute cuprizone model | abstract | Gsk3b depletion has no effect on survival of uninjured OLs but increases survival of OLs under cuprizone, preserves myelinated axons and reduces glial activation; nuclear active GSK3b linked to caspase-dependent apoptosis | the survival benefit disappears when Gsk3b is deleted before injury rather than after, or is shown to be an inducer (tamoxifen-Cre) artefact; reject its relevance to developmental myelination in any case, because it concerns mature OL survival under injury, not differentiation. Repo hits 11 (research/receipt_staging/inv06/FTR-20261107-29761559-95.json; research/drug_repurposing/myelin_inv06_20261107/output/levels.tsv; .../verify/audit_m.md) |
| 3 | 29940337 (Neurobiol Dis 2018) | 10.1016/j.nbd.2018.06.015 | premature rabbit pups, intraventricular hemorrhage model; human preterm autopsy samples | abstract | GSK-3beta inhibition accelerated OPC maturation, myelination and neurological recovery; recombinant Wnt3A did not; Notch signalling and inflammation lowered with inhibition | the benefit is absent in a model without hemorrhage-driven inflammation, or is reproduced by anti-inflammatory treatment alone (then it is not a GSK-3 effect on OPCs). Repo hits 29 (analysis/data/pathograph_export.jsonl; research/surface_census.md; research/repurposing_10h_scientist-c_20261022c.md) |
| 4 | 24691545 (Mol Neurobiol 2014) | 10.1007/s12035-014-8678-9 | rat OPC culture | abstract | **Opposite direction**: pharmacological inhibition and knockdown of GSK3beta suppressed OPC differentiation; activated GSK3beta promoted it | an in vivo conditional deletion in the OL lineage that raises differentiation would show the culture result does not carry over. Repo hits 8 (research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/gsk3_shared_premise_sci_20261120/GSK3_OPC_DIFFERENTIATION_DIRECTION_READING_SCI_20261120.md and two others) |
| 5 | 21706018 (Nat Neurosci 2011) | 10.1038/nn.2855; PMC3145042 | mouse and rat; human newborn and MS lesion tissue | abstract | Axin2, the scaffold that organises GSK-3 in the destruction complex, is expressed in immature OLPs in lesions; tankyrase inhibition stabilises Axin2 and speeds OLP differentiation and myelination after hypoxic and demyelinating injury | Axin2 effect proves independent of GSK-3 activity (e.g. persists with a catalytically dead GSK-3), then it says nothing about GSK-3. Repo hits 4 (research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv349_dismech_reports_06_09_sci_20261129/RESULT_ADV349_SCI_20261129.md and two others) |
| 6 | 25080600 (J Neurosci 2014) | 10.1523/JNEUROSCI.0710-14.2014; PMC4115145 | mouse, CNP-Cre Cdk5 conditional knockout, lysolecithin lesions, slice cultures | abstract | loss of Cdk5 in OLs delays remyelination with reduced Akt signalling and enhanced Gsk-3beta signalling: an indirect, upstream-of-GSK-3 genetic result | enhanced pGSK3beta signal is shown not to change when GSK-3 is inhibited pharmacologically in the same lesions. Repo hits 12 (research/receipt_staging/inv06/FTR-20261107-25080600-95.json; research/drug_repurposing/myelin_inv06_20261107/output/levels.tsv; .../output/README.md) |

Additional seen, not in the six: 25451297 (Neuroscience 2015, 10.1016/j.neuroscience.2014.10.064; lithium chloride raises PLP/MBP expression in mouse oligodendrocytes and promotes remyelination in lysolecithin-treated cerebellar slice cultures; abstract; repo hits 0) and 28256546 (Sci Rep 2017, 10.1038/srep43545, PMC5335257; dual PDE7-GSK3 inhibitor improves remyelination in mouse; abstract; repo hits 0). A bridging observation from outside the query: Wwox knockout mice show severe CNS hypomyelination together with increased GSK3beta activation (32000863, see B5). I found no genetic double deletion of Gsk3a and Gsk3b in the oligodendrocyte lineage in the PubMed records returned (Q-B1d: 3 hits, none on topic).

### B2. Tau phosphorylation at Ser396 and Ser404 (or other sites) in Wwox-deficient or mutant neural material

Dated negative for patient-derived neurons and organoids: Q-B2b (2 hits, neither measures Tau phosphorylation). No study measuring Tau phospho-sites in WWOX patient-derived neurons was found.

| # | PMID | DOI | Species, preparation | Depth | What it shows | Reject if |
|---|---|---|---|---|---|---|
| 1 | 22193544 (Cell Death Differ 2012; held) | 10.1038/cdd.2011.188; PMC3354054 | human SH-SY5Y, retinoic-acid differentiation, WWOX overexpression and RNAi | full text, targeted | WWOX knockdown raised pTau Ser396; overexpression lowered pTau Ser396 and Ser404 (Ser422 unchanged); GSK3beta-dependent; WWOX L404A fails to restore Tau-dependent microtubule assembly and neuronal differentiation | pTau change persists when GSK3beta is knocked down (then not GSK3beta mediated). Repo hits 195 |
| 2 | 15126504 (JBC 2004) | 10.1074/jbc.M401399200 | human SK-N-SH siRNA knockdown; AD hippocampus | abstract | knockdown induced Tau phosphorylation at Thr212/Thr231 and Ser515/Ser516 (not Ser396/404), with enhanced pGSK-3beta and ERK; sites differ from the question | the same sites do not rise in a second knockdown cell line or in tissue. Repo hits 93 |
| 3 | 25650666 (Oncotarget 2015) | 10.18632/oncotarget.2876; PMC4414138 | mouse Wwox knockout, about 3-week-old cortex and hippocampus, immunohistochemistry | full text, targeted | TPC6A-delta plaques and pT181-Tau aggregates in the cortex of Wwox knockout mice (a different Tau site: Thr181) | the pT181 signal is also present in wild-type littermates at the same age. Repo hits 60 (analysis/sdr_missense_readout_assessment_20260920.md; analysis/wwox_myelin_oligodendrocyte_census_20260921.md; analysis/generative_hypothesis_cycle_20260922.md) |
| 4 | 27551439 (Cell Death Discov 2015) | 10.1038/cddiscovery.2015.3; PMC4981022 | human neuroblastoma cells, WWOX knockdown; mouse knockout MEFs | full text, targeted | WWOX deficiency leads to sequential aggregation of TRAPPC6A-delta, TIAF1, Tau and amyloid beta; Tau tangles reported in Wwox-/- MEFs ("data not shown") | the sequence is not reproduced with a second siRNA, or aggregation is not Tau-specific. Repo hits 66 |
| 5 | 35984507 (Cell Mol Life Sci 2022) | 10.1007/s00018-022-04508-7; PMC11071800 | human SH-SY5Y, high-glucose model, Zfra1-31 peptide to inhibit WWOX; T2D rat brain homogenates | full text, targeted | high glucose raised pTau (Ser396) about twofold and activated WWOX; the WWOX-inhibiting peptide lowered pTau (Ser396): WWOX activation, not deficiency, tracks pTau Ser396 in this system | the peptide effect is shown to be WWOX-independent. Repo hits 94 |
| 6 | 32000863 (Acta Neuropathol Commun 2020) | 10.1186/s40478-020-0883-3; PMC6990504 | mouse Wwox knockout brain | full text, targeted | Ser9 dephosphorylation (active GSK3beta) in Wwox-/- cortex, hippocampus and cerebellum; Tau phosphorylation not reported in the passages searched | Ser9 change is not reproduced in a second cohort. Repo hits 587 (see B5) |

### B3. Does a short helical docking motif of the Axin/FRAT/GSKIP type need the folded core of its own protein? (words only)

Finding in words: all three precedents show that the GSK-3 binding motif **works as an isolated peptide**, so the motif itself does not require a folded domain of the protein that carries it. I found **no experiment** (Q-B3d and Q-B3e, 2 and 0 hits) that tests the opposite situation, a motif embedded in a protein whose neighbouring folded domain is destabilised, so whether such a motif stays accessible and populated is untested in the sources searched. This is a precedent for the peptide level only.

| # | PMID | DOI | Species, preparation | Depth | What it shows | Reject if |
|---|---|---|---|---|---|---|
| 1 | 11738041 (Structure 2001) | 10.1016/s0969-2126(01)00679-7 | crystal structure, GSK-3beta with the FRATtide peptide | abstract | FRATtide forms a helix-turn-helix on the C-terminal lobe of the kinase, near but not blocking the substrate channel | a full-length FRAT1 structure shows the motif buried and not helical. Repo hits 0 |
| 2 | 10481074 (FEBS Lett 1999) | 10.1016/s0014-5793(99)01161-8 | in vitro and cells; FRAT1 residues 188-226 peptide | abstract | the isolated peptide binds GSK3, blocks Axin binding and blocks Axin/beta-catenin phosphorylation while sparing primed substrates | peptide activity requires flanking folded sequence (not shown). Repo hits 0 |
| 3 | 16981698 (Biochemistry 2006) | 10.1021/bi061147r | yeast two-hybrid, in vitro kinase, HeLa cells | abstract | a 25-residue C-terminal region of GSKIP, homologous to the Axin GSK3-interaction domain, binds GSK3beta; synthetic GSKIPtide competes like Axin GID(381-405) and FRATtide | removal of the motif leaves binding intact. Repo hits 0 |
| 4 | 20043192 (Mol Cell Biochem 2010) | 10.1007/s11010-009-0366-0 | mutagenesis on GSK3beta (residues 260-300) | abstract | GSKIP, Axin GID and FRATtide share overlapping binding sites on GSK3beta | different sites for the three peptides. Repo hits 0 |
| 5 | 11707456 (JBC 2002) | 10.1074/jbc.M109462200 | surface-scanning mutagenesis of GSK-3, Xenopus, Dictyostelium | abstract | residues that disrupt Frat and Axin binding cluster at the GSK-3 dimer interface | n/a for motif accessibility; reject if the binding site is unrelated to the motif-bearing protein's fold. Repo hits 0 |

Note for the WWOX case (held, not re-derived): Wang 2012 (22193544) identifies residues 296-320 and 388-412 as FXXXLI/VXRLE-type GSK3beta-binding motifs, shows a synthetic WWOX 388-407 peptide inhibiting GSK3beta in vitro, and shows L404A loses binding in cells. Residues 388-407 lie within the SDR-domain C-terminal segment, so whether that segment is accessible when the Rossmann core is destabilised is the open question; the precedents above address only the isolated-peptide level.

### B4. Residues 353-414 (exon 9) or isoforms lacking them

Dated negative: no crystal or cryo-EM structure of WWOX and no study isolating residues 353-414 was found (Q-B4a 21 hits, Q-B4b 3 hits, Q-B4c 5 hits, Q-B4d 12 hits, 2026-12-02; hits read at title level, closest at abstract). UniProt Q9NZC7 (read 2026-12-02): isoform 2 replaces 353-363 and drops 364-414 (evidence PMID 10861292); isoforms 3-7 are shorter at 190, 214, 137, 37 and an internal 173-352 deletion; natural variant Gly372Arg (SCAR12, evidence 24369382).

| # | PMID | DOI | Species, preparation | Depth | What it shows | Reject if |
|---|---|---|---|---|---|---|
| 1 | 19500159 (Genes Brain Behav 2009) | 10.1111/j.1601-183X.2009.00502.x | lde/lde rat; testis and hippocampus Western blot | abstract | a 13-bp deletion in exon 9 gives a frameshift with aberrant C-terminal amino acids, and **both full-length and isoform bands are undetectable** in mutant testis and hippocampus | the missing signal is an antibody-epitope artefact (epitope in the lost C-terminus) rather than absent protein. Repo hits 191 |
| 2 | 24369382 (Brain 2014) | 10.1093/brain/awt338; PMC3914474 | human families; mouse knockout seizures | full text, targeted | homozygous p.Gly372Arg (c.1114G>C, exon 9) in a Palestinian family with an epilepsy, intellectual disability and ataxia phenotype; Gly372 sits in the C-terminal part of the SDR; homology modelling to bacterial 3RD5 was judged unreliable around Gly372; **no functional test of Gly372Arg** reported | a second family with a hypomorphic exon 9 allele and normal phenotype. Repo hits 178 |
| 3 | 22193544 (held) | 10.1038/cdd.2011.188; PMC3354054 | human SH-SY5Y | full text, targeted | the only functional study of a residue inside 353-414: L404A loses GSK3beta binding and Tau-dependent effects | see B2 row 1. Repo hits 195 |
| 4 | 10861292 (Hum Mol Genet 2000) | 10.1093/hmg/9.11.1651 | human cell lines; transcript analysis | abstract | alternatively spliced FOR transcripts (FOR I, II, III) share N-terminal WW domains and differ at the C-terminus, with FOR III having a truncated oxidoreductase domain | an isoform-specific antibody study shows the C-terminal-different isoform is not made as protein. Repo hits 55 |
| 5 | 11719429 (Cancer Res 2001) | none in PubMed record (no DOI listed) | human; transcript | title | cited by UniProt as evidence for isoforms 5 and 6 (loss of 173-352; alternative C-terminus). I did not read it | n/a. Repo hits 96 |

Not located: the Chang-group review text (34359949) names "a proapoptotic C-terminal tail termed D3"; my query Q-B4e (1 hit) did not return a primary paper for it. I did not search further.

### B5. WWOX with GSK-3beta, Tau or DVL2 in neurons, brain tissue or iPSC-derived neurons, 2019 onward

Q-B5 (2019-2026, 9 hits). **No 2019-onward paper tests a direct WWOX interaction (co-IP, pull-down, proximity) with GSK-3beta, Tau or DVL2 in neurons or brain tissue.** What exists is functional or expression work:

| # | PMID | DOI | Species, preparation | Depth | What it shows | Reject if |
|---|---|---|---|---|---|---|
| 1 | 32000863 (Acta Neuropathol Commun 2020) | 10.1186/s40478-020-0883-3; PMC6990504 | mouse Wwox knockout brain; peripheral nerve | abstract and full text, targeted | knockout shows microcephaly, cerebellar and peripheral nerve pathology, **severe CNS hypomyelination**, and increased GSK3beta activation (Ser9 dephosphorylation in cortex, hippocampus, cerebellum); lithium suppressed seizures in the knockout. Association, not binding | Ser9 change is not reproduced, or seizure rescue also occurs in wild-type mice. Repo hits 587 (analysis/OVERNIGHT_CHECKPOINT_20260922.md; analysis/cerebellar_functional_readout_census_20260922.md; analysis/purkinje_cerebellar_celltype_wwox_census_20260922.md) |
| 2 | 34268881 (EMBO Mol Med 2021) | 10.15252/emmm.202013610; PMC8350905 | human ES cells (CRISPR WWOX knockout) and patient-derived iPSC organoids | abstract | Wnt pathway and DNA-damage-response impairment, cortical differentiation defects; ectopic WWOX rescues; no partner-binding test | pathway change is absent in isogenic controls. Repo hits 419 |
| 3 | 42397075 (Brain 2026) | 10.1093/brain/awag239 | iPSC cohort: wild-type, isogenic WWOX knockout, patient-derived neural organoids | abstract | radial glia affected, MYC overexpression, concomitant Wnt dysregulation; patient organoids milder than knockout; gene therapy restores neuronal function; no GSK-3beta/Tau/DVL2 binding test in the abstract | the Wnt result does not hold across the patient lines. Repo hits 521 |
| 4 | 35984507 (Cell Mol Life Sci 2022) | 10.1007/s00018-022-04508-7; PMC11071800 | human SH-SY5Y, rat brain | full text, targeted | WWOX activation by high glucose and pTau Ser396 increase (see B2) | see B2 row 5. Repo hits 94 |
| 5 | 32581702 (Front Neurosci 2020) | 10.3389/fnins.2020.00644; PMC7300205 | mouse Wwox loss, cortical development | title | neuronal migration and early cortical development perturbed; not a partner-binding paper (surfaced by Q-B4a) | n/a. Repo hits 137 |
| 6 | 42128308 (Neurobiol Dis 2026) | 10.1016/j.nbd.2026.107446 | review of WWOX in brain development and disease | title | candidate secondary source for current partner statements; **not read** | n/a. Repo hits 114 |

## Query log (verbatim, date 2026-12-02 for every row; hits as returned by the service)

Aliases used inside strings (each alias is the exact text it stands for):
- P_A = `(WWOX[tiab] OR WOX1[tiab] OR "WW domain-containing oxidoreductase"[tiab] OR "WW domain containing oxidoreductase"[tiab])`
- P_B = `(WWOX[tiab] OR WOX1[tiab] OR "WW domain-containing oxidoreductase"[tiab] OR "WW domain containing oxidoreductase"[tiab] OR Wwox[tiab])`
- P_C = `(WWOX[tiab] OR WOX1[tiab] OR Wwox[tiab] OR "WW domain-containing oxidoreductase"[tiab])`
- P_D = `(WWOX[tiab] OR WOX1[tiab] OR Wwox[tiab] OR "WW domain-containing oxidoreductase"[tiab] OR "WW domain containing oxidoreductase"[tiab])`
- P_E = `(WWOX[tiab] OR Wwox[tiab])`
- P_F = `(WWOX[tiab] OR WOX1[tiab] OR Wwox[tiab])`

MCP PubMed tool (`search_articles`; returns a truncated list, total reported):

| ID | Query | Hits |
|---|---|---|
| Q-A1 | `WWOX p53 WW domain interaction` | 25 |
| Q-A2 | `WWOX JNK1 WW domain` | 10 |
| Q-A3 | `WWOX p65 RelA NF-kappaB` | 0 |
| Q-A4 | `WWOX TRAF2` | 2 |
| Q-A5 | `WWOX HIF1alpha` | 17 |
| Q-A6 | `WWOX p16 CDKN2A interaction` | 1 |
| Q-A7 | `WWOX ITCH PPxY WW domain` | 1 |
| Q-A8 | `WWOX Dishevelled` | 4 |

E-utilities `esearch` (PubMed):

| ID | Query | Hits |
|---|---|---|
| Q-A9 | `WWOX[tiab] AND (p53[tiab] OR TP53[tiab])` | 75 |
| Q-A10 | `P_A AND (p53[tiab] OR p73[tiab]) AND (bind*[tiab] OR interact*[tiab]) AND 1999:2012[dp]` | 21 |
| Q-A11 | `P_B AND (p65[tiab] OR RelA[tiab] OR NF-kappaB[tiab] OR "NF-κB"[tiab] OR NFKB1[tiab] OR p50[tiab]) AND (bind*[tiab] OR interact*[tiab] OR associat*[tiab] OR complex[tiab])` | 15 |
| Q-A12 | `P_B AND (TRAF2[tiab] OR "TNF receptor-associated factor 2"[tiab]) AND (bind*[tiab] OR interact*[tiab] OR associat*[tiab] OR complex[tiab])` | 1 |
| Q-A13 | `P_B AND (p16[tiab] OR CDKN2A[tiab] OR "p16INK4a"[tiab]) AND (bind*[tiab] OR interact*[tiab] OR associat*[tiab] OR complex[tiab])` | 6 |
| Q-A14 | `P_B AND (HIF1[tiab] OR HIF-1[tiab] OR HIF1alpha[tiab] OR HIF1A[tiab]) AND (bind*[tiab] OR interact*[tiab] OR associat*[tiab] OR complex[tiab])` | 17 |
| Q-A15 | `P_B AND (ITCH[tiab] OR "Itchy"[tiab]) AND (bind*[tiab] OR interact*[tiab] OR associat*[tiab] OR complex[tiab])` | 4 |
| Q-A16 | `P_C AND (p65[tiab] OR RelA[tiab] OR NF-kB[tiab] OR NFkB[tiab] OR "nuclear factor kappa B"[tiab] OR "NF-κB"[tiab] OR "NF-kappaB"[tiab] OR NF-kappa[tiab])` | 21 |
| Q-A17 | `P_C AND (p16[tiab] OR CDKN2A[tiab] OR INK4a[tiab] OR p16INK4a[tiab] OR "p16(INK4a)"[tiab])` | 8 |
| Q-A18 | `P_C AND (tau[tiab] OR MAPT[tiab])` | 18 |
| Q-B1a | `(GSK3*[ti] OR GSK-3*[ti] OR "glycogen synthase kinase"[ti]) AND (oligodendrocyte*[ti] OR myelin*[ti] OR OPC[ti])` | 19 |
| Q-B1b | `("glycogen synthase kinase"[tiab] OR GSK3[tiab] OR GSK-3[tiab] OR GSK3beta[tiab] OR "GSK-3beta"[tiab]) AND (oligodendrocyte[tiab] OR oligodendrocytes[tiab]) AND (myelination[tiab] OR myelin[tiab] OR differentiation[tiab])` | 66 |
| Q-B1c | `(GSK3[tiab] OR GSK-3[tiab] OR "glycogen synthase kinase 3"[tiab]) AND (oligodendrocyte[tiab] OR OPC[tiab]) AND (knockout[tiab] OR conditional[tiab] OR deletion[tiab] OR inhibitor[tiab] OR inhibition[tiab] OR lithium[tiab]) AND (mice[tiab] OR mouse[tiab] OR rat[tiab] OR rats[tiab])` | 10 |
| Q-B1d | `(Gsk3a[tiab] OR Gsk3b[tiab] OR GSK3[tiab] OR "GSK-3"[tiab]) AND (myelin*[tiab] OR oligodendro*[tiab]) AND (knockout[tiab] OR "knock-out"[tiab] OR "double knockout"[tiab] OR cKO[tiab] OR "genetic deletion"[tiab] OR ablation[tiab] OR "conditional deletion"[tiab])` | 3 |
| Q-B1e | `(Gsk3[tiab] OR GSK3beta[tiab] OR GSK3b[tiab]) AND (Olig2[tiab] OR Cnp[tiab] OR Pdgfra[tiab] OR Plp[tiab] OR NG2[tiab]) AND (Cre[tiab] OR conditional[tiab])` | 1 |
| Q-B1f | `(lithium[tiab] OR GSK3[tiab] OR "GSK-3"[tiab]) AND (remyelination[tiab] OR hypermyelination[tiab] OR hypomyelination[tiab]) AND (cuprizone[tiab] OR lysolecithin[tiab] OR LPC[tiab] OR "in vivo"[tiab])` | 8 |
| Q-B1g | `(Axin2[tiab] OR tankyrase[tiab] OR XAV939[tiab]) AND (oligodendrocyte[tiab] OR myelin*[tiab]) AND (GSK3*[tiab] OR "beta-catenin"[tiab])` | 13 |
| Q-B1h | `(lithium[ti] OR GSK3[ti] OR "GSK-3"[ti]) AND (myelination[tiab] OR remyelination[tiab]) AND (oligodendrocyte[tiab] OR OPC[tiab])` | 3 |
| Q-B2a | `P_D AND (phosphorylat*[tiab] OR hyperphosphorylat*[tiab]) AND (tau[tiab] OR neurofibrillary[tiab])` | 10 |
| Q-B2b | `P_D AND (iPSC[tiab] OR "induced pluripotent"[tiab] OR organoid*[tiab] OR neurons[tiab]) AND (tau[tiab] OR GSK3[tiab] OR GSK-3[tiab] OR "GSK3beta"[tiab] OR "GSK3β"[tiab])` | 2 |
| Q-B3a | `(FRAT[tiab] OR FRATtide[tiab] OR Axin[tiab] OR GSKIP[tiab]) AND (GSK3[tiab] OR GSK-3[tiab]) AND (helix[tiab] OR helical[tiab] OR "crystal structure"[tiab] OR peptide[tiab]) AND (binding[tiab])` | 13 |
| Q-B3b | `("short linear motif"[tiab] OR "short linear motifs"[tiab] OR SLiM[tiab] OR "linear motif"[tiab]) AND (unfolded[tiab] OR destabili*[tiab] OR "misfolded"[tiab] OR "missense"[tiab]) AND (binding[tiab] OR interaction[tiab])` | 21 |
| Q-B3c | `(GSKIP[ti] OR "GSK3 interaction protein"[ti] OR "GSK3-binding"[ti] OR "GSK-3 binding"[ti])` | 29 |
| Q-B3d | `(p53[tiab]) AND ("DNA-binding domain"[tiab] OR "core domain"[tiab]) AND (destabilizing[tiab] OR destabilized[tiab] OR unfolded[tiab]) AND (MDM2[tiab]) AND ("transactivation domain"[tiab] OR "N-terminal"[tiab]) AND (binding[tiab]) AND (mutant[tiab])` | 2 |
| Q-B3e | `("intrinsically disordered"[tiab] OR "disordered tail"[tiab] OR "disordered region"[tiab]) AND ("folded domain"[tiab]) AND (unfolding[tiab] OR destabilization[tiab] OR "destabilizing mutation"[tiab]) AND ("motif"[tiab]) AND ("retain*"[tiab] OR "independent"[tiab]) AND (binding[tiab])` | 0 |
| Q-B4a | `P_C AND ("C-terminal"[tiab] OR "C-terminus"[tiab] OR "carboxy-terminal"[tiab] OR "COOH-terminal"[tiab] OR "exon 9"[tiab] OR "last exon"[tiab] OR "final exon"[tiab]) AND (truncat*[tiab] OR deletion[tiab] OR isoform*[tiab] OR tail[tiab] OR variant*[tiab] OR domain[tiab])` | 21 |
| Q-B4b | `P_C AND (isoform*[tiab] OR splice[tiab] OR splicing[tiab]) AND (WWOX2[tiab] OR WWOX3[tiab] OR WWOX4[tiab] OR WOX2[tiab] OR "WWOX isoform"[tiab] OR "exon 9"[tiab] OR "exons 6"[tiab])` | 3 |
| Q-B4c | `P_E AND ("exon 9"[tiab] OR "exons 9"[tiab] OR "p.Gly372"[tiab] OR "G372R"[tiab] OR "Gly372Arg"[tiab] OR "c.1114"[tiab] OR "exon 8-9"[tiab] OR "C-terminal truncation"[tiab])` | 5 |
| Q-B4d | `P_E AND (SCAR12[tiab] OR WOREE[tiab] OR DEE28[tiab] OR "epileptic encephalopathy"[tiab]) AND (functional[tiab] OR "protein level"[tiab] OR expression[tiab] OR stability[tiab] OR localization[tiab]) AND (variant*[tiab] OR mutation*[tiab])` | 12 |
| Q-B4e | `P_F AND (D3[tiab] OR "C-terminal tail"[tiab] OR "carboxyl-terminal"[tiab] OR "last 30"[tiab])` | 1 |
| Q-B5 | `P_F AND (GSK3[tiab] OR GSK-3[tiab] OR GSK3beta[tiab] OR "GSK-3β"[tiab] OR "GSK3β"[tiab] OR tau[tiab] OR Dvl2[tiab] OR DVL2[tiab] OR Dishevelled[tiab] OR Wnt[tiab]) AND (neuron*[tiab] OR brain[tiab] OR cortex[tiab] OR hippocamp*[tiab] OR iPSC[tiab] OR organoid*[tiab]) AND 2019:2026[dp]` | 9 |
| Q-U1 | `24369382[uid]`, `11719429[uid]`, `15064722[uid] OR 16288044[uid] OR 19366691[uid]` (id resolution; DOI/PMC lookups) | 1, 1, 3 |

Non-PubMed routes: UniProt REST `Q9NZC7.json` (2026-12-02, HTTP 200); PMC article pages for PMC384759, PMC4211377, PMC3979411, PMC3318777, PMC10779412, PMC7464583, PMC10970703, PMC4715152, PMC10613160, PMC4981022, PMC6104168, PMC5651433, PMC3354054, PMC11071800, PMC4414138, PMC6990504, PMC3914474 (all HTTP 200); Europe PMC full-text XML for PMC4480731, PMC11487720, PMC8304785, PMC9323965, PMC6637503 (HTTP 200) and the three HTTP 500 cases above; `jbc.org` 403 challenge; `nature.com` subscription page.

Resolution note: DOI and PMC id were resolved from the PubMed record (esummary) for every PMID in Parts A and B; where the record carries none (no PMC for the JBC and Oncogene papers; no DOI for 11719429) the table says so. Papers held in the repository by PMID (all Part A rows have repo hits) are not claimed as new anywhere in this table; those with 0 repo hits (11738041, 10481074, 16981698, 20043192, 11707456, 25451297, 28256546) are new to the repository by that test only.

NOT DONE / not reachable: JBC primaries 12514174, 16219768, 15126504 beyond abstract (jbc.org 403 challenge, no PMC copy, so the Tau mapping method, the p53 segment, and replicate n are not read); Oncogene 19465938 beyond abstract (subscription), so the DVL2 domain claim is secondary; DVL3 and any DVL2 fragment mapping not found; fragment-level p53, JNK1, TRAF2, p65 and p16 mapping not found in readable sources (p16 and p65 recorded as not mapped by dated query, not by exhaustive full-text search, since PubMed title/abstract searching cannot see a binding result reported only in a results section); supplementary figures (S6A of 25012504, Supplementary Figure A of 22193544) not seen; replicate unit and n not extracted for binding assays; Part B papers mostly at abstract depth (none read end to end); 11719429 has no DOI in its PubMed record; the D3 C-terminal tail primary paper not located; no search of preprint servers, conference abstracts or patent literature; no non-English literature search.
