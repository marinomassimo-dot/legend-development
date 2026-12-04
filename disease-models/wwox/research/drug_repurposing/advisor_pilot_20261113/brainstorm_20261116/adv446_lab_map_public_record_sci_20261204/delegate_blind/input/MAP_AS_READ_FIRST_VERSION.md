# Public-record map: which laboratories have published the closest capability to each of the seven briefs (ADV-446, SCI, 2026-12-04)

Hypothesis level. Research decisions only; nothing here is medical advice; no individual-level detail; no dose, regimen, concentration or exposure figure of any compound or vector. **Every row is a lead on the public record, not a recommendation, not a statement of availability, and not a statement that a laboratory would or could take the work.** No contact detail of any kind; names are the authors of the cited records (last author named as the group's lead only where the record prints it that way). No outside contact was made; the only services queried were the public PubMed (NCBI E-utilities), MGI, IMSR, Addgene, Infrafrontier and RGD pages, on 2026-12-04 (UTC).

Keys. **Depth:** BODY = full text read by the programme earlier (held record); ABSTRACT = title and abstract on PubMed read today, methods section not opened (stated per row); CATALOGUE = repository page read today. **Held** = already in the programme's registry (`paper_registry_current.md`). Records: `receipts/pubmed_records_batch1_20261204.tsv`, `receipts/pubmed_queries_batch{2,3,4}_20261204.tsv`, `receipts/mgi_wwox_alleles_20261204.txt`, `receipts/imsr_gene_level_wwox_20261204.txt`, `receipts/raw_page_sha256_20261204.tsv`. Predictions fixed beforehand: `PREDICTIONS_ADV446_FIXED_BEFORE_ANY_SEARCH.md`; scored in section 5.

## 0. What was checked first, by content (what is held)

- **Held, not repeated:** the mouse-line catalogue map of ADV-393 (2026-12-03: MGI, IMSR, JAX, IMPC pages for Wwox alleles and seven Cre drivers). It names alleles and stock status, not laboratories by brief. Quoted below as "ADV-393" where used; only new alleles were fetched today.
- **Held, by registry:** PMIDs 42422765 (Obeid 2026, neuron-specific replacement; full text read, receipts held), 36828035 (Hussain 2023, P47T knock-in), 31340538 (Tochigi 2019, rat), 32581702 (Iacomino 2020), 39868255, 42909904, 42128308 all appear in `paper_registry_current.md` (grep, 2026-12-04). They are therefore not "new"; their use per brief below is the new content.
- **Not held, searched for and absent:** a brief-by-brief laboratory map: grep of `RESULT*.md` under `advisor_pilot_20261113/` for "which laborator", "laboratory map", "lab map", "partner map" found only the ADV-359 result (SDR-partner table, not laboratories: `adv359_mdt19_sdr_partners_sci_20261202/RESULT_ADV359_SCI_20261202.md`, grep of its "laborator|group" lines, 2026-12-04). The partner index versions (v3.1, v3.2) and joint plan v1.2 to v1.3 name no laboratory.
- **The research-group knowledge base** named in `.claude/agents/research-group-analyst.md` is marked "not published" and is not in this repository: **not read**. This map therefore does not use it; entries below rest on PubMed and repository pages only.
- ADV-407 worktree: not read, not cited.

## 1. Capabilities each brief asks the partner to bring (from the briefs' own supply and return sections)

Source files (all under `brainstorm_20261116/`): RNA `adv369.../COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md` with decay addendum `adv425.../ADDENDUM_..._NMD_ARM.md` (A7, line 96); SLICE `adv373.../COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md` with AMPAR addendum `adv382.../ADDENDUM_AMPAR_ARM_...md`; PUP `adv390.../COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md` (section 12, line 171) with the comorbidity items of ADV-422 (`adv422.../RESULT_ADV422_SCI_20261204.md`, "Decision first" items 2 to 6); MYE `adv405.../COLLABORATOR_BRIEF_PERAMPANEL_MYELIN_STAGE1.md` (section 12); REP `adv414.../COLLABORATOR_BRIEF_REPLACEMENT_EXPRESSION_TIME_COURSE.md` (sections 11 and 12, lines 205 and following) with post-onset addendum `adv435.../ADDENDUM_A1_...POST_ONSET_ARM_AND_ROUTE.md` (section 3.2, line 78); INT `adv431.../COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md` (sections 11 and 12, lines 190 to 200).

| # | Brief | Capabilities the partner supplies (text of the brief) | Species and unit |
|---|---|---|---|
| B1 | RNA readout + decay arm | human cell lines carrying engineered mini-genes; reporter plasmid; capillary fragment analysis at single-nucleotide resolution; for the decay arm: a host line with edited clones (or the capability to edit), two routes that disable decay with evidence that each did, an NMD-sensitive and an NMD-insensitive control transcript, a quantification platform (ADD A7) | human cells; preparation |
| B2 | Slice panel + AMPAR arm | neuron-targeted deletion line (floxed allele plus a Cre driver), P13-P17 acute neocortical slices, whole-cell and field recording, receptor-subtype antagonists including an AMPAR block, post hoc deletion check | mouse; slice nested in animal |
| B3 | Pre-seizure pup panel (+ comorbidity items) | neuron-targeted line at P6, P12, P17 and a null Stage 2 line; video(-EEG) satellites; oligodendrocyte-stage antibodies and counting; mass spectrometry; weight and glucose per animal; optionally optic-nerve counts and retention of fixed remainder (ADV-422 item 6) | mouse; animal, litter |
| B4 | Myelin Stage 1 | healthy wild-type pups at P8 with a systemic AMPAR block given by the laboratory's chosen route; perfusion fixation; immunohistochemistry for oligodendrocyte stages (BCAS1, Enpp6, Pdgfra, Olig2, CC3, EdU, NeuN named in ADV-422 quote M4); sentinel animals and an activity index | mouse; pup or litter |
| B5 | Replacement time course + post-onset arm | null line or null supply; neonatal intracerebroventricular injection of two vector classes; later-age injection feasibility (R1 to R4); five landmark-dissected regions on a standard curve; antibodies against human and mouse WWOX; section counting | mouse; animal |
| B6 | Variant-interference test | WWOX-null human cell line (host verified by two antibodies), tagged wild-type and variant constructs for P47T, G372R, Q230P, graded ratios, fractionation, pull-down, one functional readout per domain | human cells; run |
| B7 | Comorbidity read-outs added to the pup brief | per-animal weight and glucose already collected; optic-nerve oligodendrocyte-stage counts; retention of fixed tissue | mouse; animal |

B7 is carried inside B3 below because ADV-422 placed the items in the pup brief; it has its own row where the lead differs.

## 2. Leads by brief (public record only)

Columns: **Lead** (record) | **What was published** (year, system, readout; depth) | **Line or reagent: repository status** (listed or not found, with page and date; never availability) | **Fit and gap to the brief** | **Conflict of interest the record shows**.

### B1. RNA readout and decay arm

No record in PubMed under the queries below describes a WWOX mini-gene or reporter splicing assay (absence: section 4, A1). The closest WWOX transcript-level work in human cells:

| Lead | What was published | Repository | Fit and gap | COI shown |
|---|---|---|---|---|
| Davids et al. 2019, Hum Mutat, PMID 30362252 (last author Malicdan, NIH-affiliated group; held; BODY via the programme's note of 2026-09-22) | cultured human fibroblasts, homozygous exon-6 deletion; junction-specific quantitative PCR and isoform-resolved protein blots; separate assays per transcript | none for a reporter; not applicable | fit: isoform-resolved WWOX RNA read-out in patient-derived cells. Gap: no engineered mini-gene, no capillary single-nucleotide fragment analysis stated in the abstract (methods not re-opened today), no decay arm | none shown |
| Johannsen et al. 2018, Neurogenetics, PMID 29808465 (Hamburg: Santer, Kortuem; ABSTRACT; the record's MeSH list includes HEK293 and RNA stability) | patient fibroblasts, one missense allele (Q230P class); transcripts by quantitative PCR normal, protein absent by Western blot | not applicable | fit: shows the programme's own allele class read at RNA and protein level. Gap: not a splicing-reporter design; one family | none shown |
| Smith et al. 2023, PLoS One, PMID 36893203 (last author Nguyen; held in ADD A9) | knock-in mouse of a nonsense allele in another gene; NMD factor deletion and agents did not raise the transcript in brain | not applicable | fit: the nearest published test of whether NMD blockade carries from a cell line to brain (ADD A9 text). Gap: another gene; mouse brain, not a human cell host | none |
| Contet et al. 2007, Genesis, PMID 17216605 (last author Kieffer; ABSTRACT) | knock-in mice reveal NMD in the brain | not applicable | generic NMD-in-brain precedent only | none |
| Reporter plasmid | the brief's own file needs a login and was never read (index row 1) | Addgene, query "WWOX" (2026-12-04): 3 results, none a mini-gene; two are bacterial expression plasmids of WW domains 1 and 2 (plasmid ids 104235, 104236; depositors Sidhu and Sudol; record text "Bacterial expression of WW domain"); query "WW domain-containing oxidoreductase": 2 results (same two); query "wwox AAV": 0 results | no deposited WWOX splicing reporter found after these three strings | none |

**Lead type for B1:** human-genetics or RNA-processing laboratories with cell-line splicing or NMD assays on any gene; none was found that has done it on WWOX. Neither mouse-line originator appears here (no WWOX splicing paper under the queries).

### B2. Slice panel with the AMPAR arm

| Lead | What was published | Repository | Fit and gap | COI shown |
|---|---|---|---|---|
| Breton et al. 2021, Neurobiol Dis, PMID 34634460 (Toronto: Carlen group; co-authors from the Aqeilan group; BODY, held: Methods 5.1 per ADV-393) | neuron-targeted deletion mouse (Syn1-Cre with floxed Wwox), whole-cell and field recordings in neocortical slices; spontaneous bursts, NMDAR and gap-junction dependent; excitatory and inhibitory currents in layer II/III pyramidal neurons; knockout versus heterozygote and wild-type littermates | the platform's floxed allele Wwox<tm2Ria>: MGI allele page "0 strains available, 0 lines available" (ADV-393, 2026-12-03; not re-fetched today); IMSR gene-level report today lists no Aqeilan strain (25 rows, all ES cells or sperm: `receipts/imsr_gene_level_wwox_20261204.txt`); Syn1-Cre JAX 003966 "Available" (ADV-393) | fit: the only published Wwox neocortical-slice burst platform, exactly the brief's preparation. Gap: no published AMPAR-block arm; line not in a catalogue | the group that holds the allele and colonies also published the neuron-targeted epilepsy and myelin claims (B3, B4) and the replacement claim (B5) |
| Hussain et al. 2019, Neurobiol Dis, PMID 30290271 (Aldaz group, Smithville TX; ABSTRACT) | germline-null mouse, 2 weeks old: reduced hippocampal PV and NPY interneuron numbers, glial activation, neurosphere transcriptome | allele: see B3 | not slice physiology; relevant to the interneuron arm of the slice question only | competing view on cause of hyperexcitability (interneuron loss versus the Aqeilan group's receptor-subunit question) |

Generic capability (immature-cortex slice recording with an AMPAR block) is widespread in the literature but **was not mapped here**: the strict PubMed queries of section 4 (A5) returned 0 and 1 records, which is a property of the query, not of the field; one query ("Wwox AND (slice OR patch-clamp)") returned 0 although Breton 2021 exists, so it is shown as unreliable.

### B3. Pre-seizure pup panel (and B7 comorbidity items)

| Lead | What was published | Repository | Fit and gap | COI shown |
|---|---|---|---|---|
| Repudi et al. 2021, Brain, PMID 33914858 (Aqeilan group, Jerusalem; BODY, held) | neuron-targeted deletions (Nestin-Cre, Syn1-Cre) and glial deletions (Olig2-Cre, GFAP-Cre) of Wwox; epilepsy and oligodendrocyte-maturation defects in the neuron-targeted lines | Wwox<tm2Ria> 0 strains (ADV-393); colonies are mixed C57BL6/J;129sv (held text) | fit: the brief's own platform and its reduced-maturation datum. Gap: no brief item re-run elsewhere | holds the published claim the brief tests; also the replacement claim |
| Cheng et al. 2020, Acta Neuropathol Commun, PMID 32000863 (last author Hsu LJ; held) | null mouse, seizures after P12, spike-wave P14 to P21, GSK-3beta link, knockout frequency | MGI: Wwox<tm1.1Lhsu> and <tm2.1Lhsu> "0 strains available, 0 lines available" (allele pages 2026-12-04) | fit: a second null line with an EEG phenotype and a published null frequency (PQ1 of the sheet). Gap: no live strain found | competing causal claim (GSK-3beta) on the same seizure question |
| Hussain et al. 2023, Prog Neurobiol, PMID 36828035 (Aldaz group; held) | P47T knock-in mouse: epilepsy, neuroinflammation, cerebellar degeneration | MGI Wwox<em1Mald> (= "Wwox P47T", MGI:7541100; strain of origin FVB/N): "0 strains available, 0 lines available" (2026-12-04) | fit: a missense-allele mouse; relevant to B6 and to the pup brief's null-frequency question only through the line | the group also holds the only catalogued floxed allele (below) |
| Ludes-Meyers et al. 2009, PLoS One, PMID 19936220 (Aldaz group; METADATA today, title and authors) | conditional allele Wwox<tm1Mald> | JAX 028057 B6.129S6-Wwox<tm1Mald>/J, **cryorecovery**, IMSR state sperm (ADV-393, 2026-12-03); MGI allele page "1 strain available" (ADV-393). Today's IMSR gene-level report does not list it (known to omit allele-linked stocks) | the only repository-listed floxed line; gap: not the platform's allele, so a bridging arm is required (ADV-393) | holds a competing line and competing claims on interneurons |
| Tochigi et al. 2019, Int J Mol Sci, PMID 31340538 (last author Suzuki, rat lethal-dwarfism-with-epilepsy model; held) | rat with Wwox loss: defective cortex development with hypomyelination | RGD and Infrafrontier pages returned client-rendered shells with no record text: **not read** (receipts raw hashes) | a second species with a myelin phenotype; no mouse line | claim on myelin overlaps B4 and the pup brief |
| Optic-nerve and weight/glucose items (B7) | weight and glucose already in Repudi 2021 (held, EMBO Mol Med PMID 34747138 glucose plots per the brief's source list) | not applicable | no optic-nerve counts in a Wwox mouse were found in the titles and abstracts read (not a negative for full texts) | none |

### B4. Myelin Stage 1 (healthy wild-type pups, systemic AMPAR block, oligodendrocyte stages)

No laboratory was found with both a Wwox paper and an AMPAR-block myelin paper (section 5, prediction 4). Wwox-specific myelin leads are B3's Repudi 2021 and Tochigi 2019. Generic AMPAR-oligodendrocyte leads, all ABSTRACT depth only:

| Lead | What was published | Fit and gap | COI shown |
|---|---|---|---|
| Allen et al. 2026, Glia, PMID 42334020 (last author Macklin; University of Colorado; PMC13288302) | mouse olfactory system, somatosensory cortex and corpus callosum; neuronal activity lowered by sensory deprivation or chemogenetics changed oligodendrocyte differentiation; ex vivo cortical slice culture identified AMPAR signalling as a regulator of later maturation | fit: early-postnatal oligodendrocyte stage counts and AMPAR dependence in mouse cortex and callosum. Gap: ex vivo block, not a systemic drug in pups; no Wwox | none |
| Chen et al. 2018, Cell Rep, PMID 30355492 (last author Kukley, Tuebingen) | title only: in vivo regulation of oligodendrocyte-precursor proliferation and differentiation by the AMPAR subunit GluA2 (abstract opened only to its author block; system not read) | genetic, subunit-level; not a pharmacological block | none |
| Hamilton et al. 2017, Glia, PMID 27796063 (last author Attwell) | title only: endogenous GABA controls oligodendrocyte lineage cell number, myelination and internode length (abstract not opened; hit of the NBQX query) | adjacent, not the question | none |
| Perampanel and oligodendrocytes | PubMed `perampanel AND (oligodendrocyte OR myelin)`: 5 records, none on perampanel's effect on oligodendrocyte stages in developing mice (titles read) | the brief's drug-class question has no published matching assay under this query | none |

### B5. Replacement time course and post-onset arm

| Lead | What was published | Repository | Fit and gap | COI shown |
|---|---|---|---|---|
| Repudi et al. 2021, EMBO Mol Med, PMID 34747138 (PMC8649866; Aqeilan group; BODY, held) | Wwox-null mouse; neonatal neuron-directed vector; two vector classes; P30 regional protein (held values in the post-onset addendum 3.3) | vector constructs: Addgene, three strings (section 4, A3): none found; Wwox<tm1Ria> null: no IMSR strain (ADV-393) | the reference study of the brief; the neonatal ICV route and region blots are its own. Gap: late-age injection not published in the record read | the claim the brief tests belongs to this group |
| Obeid et al. 2026, Mol Ther Adv, PMID 42422765 (last author Aqeilan; held, full text read) | neuron-specific WWOX replacement, titled dose-dependent and durable rescue in a model of the disorder | not found (same Addgene queries) | later and independent-of-brief evidence from the same group; no second laboratory | same group: both the reference and the follow-up come from one laboratory |
| Steinberg et al. 2026, Brain, PMID 42397075 (last author Aqeilan; Human Technopole Milan and University of Haifa co-authors; ABSTRACT) | organoids from wild-type, isogenic knockout and patient-derived iPSC lines; gene therapy restored neuronal hyperexcitability and maturation | not applicable | human neural material for the abundant-variant and replacement questions (B6) | same group |

### B6. Variant-interference test

| Lead | What was published | Fit and gap | COI shown |
|---|---|---|---|
| Mallaret et al. 2014, Brain, PMID 24369382 (Strasbourg, Koenig and Mandel group; Aldaz and Bedford named among authors; ABSTRACT) | P47T and G372R families; P47T loses WW1 peptide interaction in vitro; knock-out mouse seizures | fit: two of the three alleles of the brief, a WW1 binding assay. Gap: not a graded co-expression design | Aldaz group co-authors |
| Johannsen et al. 2018, PMID 29808465 (see B1) | Q230P class: transcripts normal, protein absent in patient fibroblasts | fit: third allele; the "scarce or masked" product-state datum | none |
| Hussain et al. 2023, PMID 36828035 (see B3) | P47T knock-in mouse | fit: in vivo datum of an abundant product; mouse | holds the allele and the abundance claim |
| Chang NS group (Chang et al. 2005, J Biol Chem, PMID 16219768; Hong et al. 2009, PMID 19484134) and Chen ST group (Lo et al. 2008, PMID 18371080); the Y33R detail is the brief's own statement at abstract level (INT section 3), titles only today | per the brief's section 3: an engineered Y33R "dominant-negative WOX1" blocked cell death in lines in which WWOX is expressed; the 2008 title concerns rat neuronal death and tyrosine-33 phosphorylation | fit: the only published dominant-negative construct (the brief's candidate control i). Gap: an upstream-phosphorylation block, not co-assembly; WWOX-expressing hosts | competing claim on what "dominant negative" means for WWOX |
| Steinberg 2026 organoids (see B5) | patient-derived organoids milder than knockout | human neural host for the follow-on | same group as B5 |
| Plasmids | Addgene: no full-length WWOX expression plasmid found by "WWOX" (3 results: two WW-domain bacterial constructs) | the order sheet's constructs would be built, not obtained | none |

### Summary of who recurs (counts are rows above, not laboratories' capacity)

| Group (record affiliation) | Briefs where it is the closest Wwox-specific lead |
|---|---|
| Aqeilan, Hebrew University-Hadassah, Jerusalem | B2 (co-author of the platform), B3, B4 (Wwox side), B5 (both papers), B6 (organoids) |
| Aldaz, MD Anderson, Smithville TX | B3 (floxed line, P47T knock-in), B6 (P47T), partly B2 |
| Hsu LJ (affiliation not read today) and Chang NS (National Cheng Kung University, Tainan, as printed in PMID 27551439) | B3 (second null line; GSK-3beta claim), B6 (dominant-negative construct) |
| Carlen (Toronto) | B2 |
| Suzuki group (rat) | B3, B4 (Wwox side) |
| Human-genetics groups with WWOX patient-cell RNA or protein work (Malicdan; Santer and Kortuem; Koenig) | B1, B6 |
| Generic oligodendrocyte-AMPAR groups (Macklin; Kukley) | B4 only |

## 3. Repository status table (listed or not found; not availability)

Fetched 2026-12-04 unless marked ADV-393. Raw hashes: `receipts/raw_page_sha256_20261204.tsv`.

| Item | Page and words | Status |
|---|---|---|
| Wwox<tm1Mald> (floxed, Aldaz) | JAX 028057, cryorecovery, IMSR state sperm (ADV-393, 2026-12-03) | listed, cryorecovery |
| Wwox<tm2Ria> (floxed, platform allele, Aqeilan) | MGI allele page "0 strains available, 0 lines available" (ADV-393) | not found as strain |
| Wwox<tm1Ria> (null, Aqeilan) | no IMSR strain (ADV-393) | not found |
| Wwox<em1Mald> ("Wwox P47T", Aldaz) | MGI allele page MGI:7541100: "Mouse Strains: 0 strains available; Cell Lines: 0 lines available" | not found |
| Wwox<tm1.1Lhsu>, <tm2.1Lhsu> (nulls, Hsu) | MGI allele pages: same words, 0 and 0 | not found |
| Wwox<em2Gpt> floxed; <em1Gpt> null (GemPharmatech) | IMSR gene-level: GPT:T026095 and GPT:T035455, state sperm | listed as sperm only |
| Wwox<em1Smoc>, <em2Smoc> nulls | IMSR: NM-KO-202150, NM-KO-231792, state sperm | listed as sperm only |
| KOMP and gene-trap lines | IMSR: 12 MMRRC ES-cell rows, 9 TIGM ES-cell rows (25 distinct rows in all) | ES cells only; no mouse |
| MGI count "carrying any Wwox mutation" | allele pages: "60 strains or lines available" (page text) | page statement, not re-derived |
| Addgene WWOX plasmids | queries "WWOX", "WW domain-containing oxidoreductase", "wwox AAV": 3, 2, 0 results; only two WW-domain bacterial constructs | no full-length, mini-gene or vector construct found |
| Infrafrontier, RGD | pages returned 200 and a client-rendered shell without record text | not read; not a negative |

## 4. Absence sentences (query, corpus, date)

- **A1** No WWOX mini-gene or reporter splicing assay found after PubMed queries `WWOX[Title] AND (splicing OR splice OR transcript OR isoform)` (136 records, first 20 titles read, none a variant splicing reporter), `WWOX AND (nonsense OR NMD)` (5 records), and an MCP query on "WWOX splicing minigene" (6,368 records because the query translated to "splice" alone; not usable), 2026-12-04, PubMed only.
- **A2** No second published Wwox neocortical-slice burst platform found after `Wwox knockout mice epilepsy` (6 records: 34634460, 33914858, 32000863, 30290271, 27551439, 24369382) and `Wwox[Title] AND (rat OR mouse OR mice) AND (neurons OR brain OR seizures)` (30 records, titles read), PubMed, 2026-12-04.
- **A3** No deposited Wwox replacement vector or WWOX mini-gene found after Addgene queries "WWOX", "WW domain-containing oxidoreductase", "wwox AAV", 2026-12-04, Addgene catalogue search page only.
- **A4** No pharmacological AMPAR-block study of oligodendrocyte stages in developing mouse found after `perampanel AND (oligodendrocyte OR myelin)` (5), `AMPA receptor antagonist AND oligodendrocyte precursor AND postnatal AND mice` (0), `NBQX AND oligodendrocyte precursor AND proliferation` (2), PubMed, 2026-12-04; the strict AND form is narrow.
- **A5** Generic slice capability not mapped: `neocortical slices AND spontaneous bursts AND AMPA AND NMDA AND mouse model epilepsy` (0), `neocortical slices AND spontaneous bursting AND knockout mice AND NMDA` (1: PMID 11683898), `Wwox AND (slice OR patch-clamp)` (0, shown unreliable), 2026-12-04.
- **A6** Wwox x class Cre crosses: held negative of ADV-393 (2026-12-03) stands; not repeated.
- **A7** No WWOX HEK co-expression of wild type with a variant (the brief's design) found after `WWOX AND "dominant negative"` (10 records, titles read: all Chang-group or other-gene records), `WWOX AND (P47T OR G372R OR Q230P)` (2: 39868255, 36828035), PubMed, 2026-12-04.
- **A8** Searches were by PubMed; PMC full texts, journal methods sections and Google Scholar were not queried today; so "not found" is for titles and abstracts indexed by these strings.

## 5. Predictions against the read (failures first)

| # | Prediction (p) | Outcome |
|---|---|---|
| 9 | at least one page returns a challenge or access failure (0.35) | **MISSED (as stated):** no challenge page; two pages (Infrafrontier, RGD) returned 200 with client-rendered shells and no record text: a route that gave nothing, recorded and not retried |
| 7 | Addgene lists at least one WWOX expression plasmid, none a mini-gene (0.70) | **PARTLY MISSED:** two WWOX WW-domain bacterial expression plasmids; no full-length expression plasmid, no mini-gene, no vector |
| 5 | splicing assay found for at most one laboratory (0.60) | **MET** trivially: zero found; the labs closest are transcript-level (Malicdan; Santer), not splicing reporters |
| 6 | HEK or neuronal variant assay for at least two laboratories (0.75) | **PARTLY MET:** two groups (Koenig and Bedford WW1 peptide assay; Santer and Kortuem fibroblast and MeSH-HEK293 work) plus Steinberg organoids; neither is a co-expression design |
| 1 | the two floxed-allele groups are the closest match in at least four briefs (0.80) | **MET with a limit:** the Aqeilan or Aldaz groups appear in B2, B3, B5, B6 (4 of 6), and are absent in B1 and B4 |
| 2 | no brief maps to more than five Wwox-specific laboratories (0.85) | **MET** (most is four) |
| 3 | exactly one Wwox slice platform (0.75) | **MET for the queries run** (Breton 2021 only); A2 and A5 limits stated |
| 4 | no laboratory with a Wwox paper and an AMPAR-block myelin paper (0.80) | **MET** |
| 8 | tm2Ria stays 0 strains (0.90) | **CONSISTENT, not re-tested at the allele page today:** IMSR gene-level lists no Aqeilan strain (25 rows) |
| 10 | a laboratory is a conflict of interest on two or more briefs (0.75) | **MET:** the Aqeilan group on B2 to B5 (holds the claim each brief tests); the Aldaz group on B3 and B6 |

**E1 versus E2.** E1 (concentrated) holds for the Wwox-specific pieces (lines, platform, replacement claim): two or three founding groups. E2 (dispersed) holds for B1 and B4 (generic capability: nothing Wwox-specific exists and the closest generic groups are not founders) but its second counterexample (a brief whose generic capability has one or two laboratories) could **not** be tested with strict PubMed queries. Both counterexamples named for E1 (a live strain outside the founders; a variant paper in neurons with no founder co-author) were **not found**.

## 6. What this map does not do

It does not rank laboratories, state capacity, funding, willingness or timing, and it does not infer a laboratory's current work from an old record. A repository "listed" statement is the page's words on its fetch date. Methods sections were opened for no new paper today (ABSTRACT depth); BODY depth is the held record only. The comorbidity items (B7) rest on ADV-422's design decisions, not on a new reading of the briefs.

## 7. Validation rule (research decision only)

- **Decision named:** which two or three laboratory types or sources are offered to the operator for decision 3 (which kind of laboratory to approach first) and decision 4 (where the floxed line and one null line come from).
- **Offer (types and sources, not laboratories):** for decision 3, (a) a human-genetics or RNA-processing laboratory with cell-line splicing and NMD assays (B1; no founder group has a published WWOX splicing assay) and (b) a protein-biochemistry laboratory with WWOX variant-protein work (B6; the closest leads are the Aldaz-linked and Koenig-linked records and carry the conflicts shown). For decision 4, (a) the one repository-listed floxed allele (JAX 028057, cryorecovery; a different allele from the platform's, bridging arm required, ADV-393), (b) a founder-laboratory colony (the platform allele and the null lines: not in any catalogue), (c) commercial sperm or ES-cell sources (GemPharmatech, SMOC, MMRRC/KOMP: listed, uncharacterized for these questions).
- **Minimum useful result:** the operator can say, for each of the two decisions, which type or source he approaches first without asking what to look for; and a blind reader can trace each map row to a cited record line.
- **GO action:** adopt the offered types and sources as the shortlist for the two decisions and record the choice by a dated line in the portfolio rows RP-040, RP-041 and RP-015.
- **NO-GO consequence:** the briefs go out without a stated laboratory type and decisions 3 and 4 stay open; nothing is lost except time.
- **Inconclusive use:** if the blind reader finds a row that is a recommendation, an availability claim or untraceable, repair and re-read; the repository table stands on its own.
