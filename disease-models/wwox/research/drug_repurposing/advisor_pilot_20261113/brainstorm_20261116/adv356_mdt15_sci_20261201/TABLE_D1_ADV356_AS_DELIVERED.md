# ADV-356 literature sweep (delegate, producer) — WWOX missense class, Tyr33, Src-family, SDR precedent

Date of every search: 2026-12-01. Hypothesis level. Not medical advice. Variant CLASSES only.
Tools: PubMed MCP (search / metadata / full text / id-convert) and public NCBI E-utilities pages
(esummary/efetch, used for titles and abstracts; one efetch abstract passed through a page-summariser,
marked "abstract via summariser"). One OUP page and one bioRxiv API call (both unproductive, recorded).
No log-in, no e-mail address given to any service, no spend. No 403/challenge page was met.
No drug dose, regimen, concentration or exposure figure appears below; brain exposure is qualitative only.
Read the two repository censuses first (verdict, tables, SDR section); nothing below repeats them.
READ DEPTH labels: FT = full text read; FT-kw = full text retrieved, read by keyword-targeted extraction
only; ABS = abstract only (PubMed record); TITLE = title/bibliographic record only, not opened;
EMPTY = PMC id exists but the PMC body was returned empty (so ABS).

---------------------------------------------------------------------------------------------------
## Q1. New measurement of stability / abundance / solubility / turnover of a WWOX missense variant

RESULT: nothing new beyond the two census files. Searches that should have caught it fired on known
records only (positive control: Zhang 2025 PMID 41124647 and Johannsen 2018 PMID 29808465 both returned).

| Item | PMID / DOI / PMC | Depth | What it is | Relation to census |
|---|---|---|---|---|
| Missense stability-type query, 62 hits, all pages scanned by title | (see search log S1, S8) | TITLE | Titles are oncology, WW-domain biophysics, GWAS, case reports; no missense protein assay besides held 41124647 / 29808465 / 24369382 | no new row |
| Zhang 2025 (P252A, P282A) | 41124647; PMC12767083 | not re-read | already census rows 9-10 | held |
| Gao 2025 Neurology, genotype classes null/null vs null/missense vs missense/missense, 50 individuals, 45 families, parent-reported survey | 40875931; DOI 10.1212/WNL.0000000000213883; no PMC | ABS | Clinical genotype-phenotype only; no protein measurement. Missense/missense genotypes had less hypertonia, seizures, respiratory complications than null/null | not a protein datum; see Q7 |
| Sukkar 2022 Cureus "Novel mutation with literature review" | 35712340 | TITLE | Case report title; no protein assay indicated by title; not opened | not evaluated |
| Heterologous expression of disease missense variants | none found | — | not found after S9, S10 (zero hits, expansion clean) | but method-invisibility applies (census section 3): a zero here is weak |

NEGATIVES (exact strings, PubMed, 2026-12-01):
- `WWOX AND (cycloheximide OR "protein synthesis inhibitor" OR "pulse-chase") AND (mutant OR variant OR missense OR mutation)` -> 0
- `WWOX AND (transfection OR transfected OR overexpression) AND (missense OR "patient variant" OR "patient mutation" OR "pathogenic variant")` -> 0
- `WWOX AND (HSP90 OR HSP70 OR chaperone OR "chaperone-mediated autophagy" OR proteasome)` -> 16, none a missense assay except the held Zhang 2025 (identified by PMID list: 41124647 present; the rest are oncology or WW biophysics by title where seen).
- HSP90/HSP70/CMA dependence of any WWOX variant other than P252A: not found after S3.

---------------------------------------------------------------------------------------------------
## Q2. Knock-in / CRISPR-edited cell or animal model carrying a WWOX patient missense allele

| Model | PMID / DOI / PMC | Depth | Finding | New? |
|---|---|---|---|---|
| Wwox P47T knock-in mouse (Hussain 2023) | 36828035; PMC10835625 | not re-read | the only missense knock-in found | held |
| Patient-derived iPSC lines (WOREE and SCAR12 genotypes), brain organoids, plus CRISPR WWOX-knockout isogenic lines (Steinberg 2026, Brain) | 42397075; DOI 10.1093/brain/awag239; no PMC | ABS; OUP page = "only available as PDF", variants not retrievable | Patient-derived organoids showed milder abnormalities than knockout: delayed neuronal differentiation and hyperexcitability rather than radial-glia expansion; neuron-directed gene replacement normalised hyperexcitability. The abstract does not name the patient variants | NEW to this sweep; check whether the repository holds it |
| Commentary on the above (Bedrosian 2026, Epilepsy Curr) | 43036373; DOI 10.1177/15357597261496145; PMC13769701 | FT | Confirms the design: donor-derived hiPSC organoids from WOREE and SCAR12 patients versus CRISPR knockout versus wild type; "residual WWOX function in patient cells permitted neurogenesis while leaving neurons functionally abnormal"; patient variant identities and protein status not given | NEW (secondary source) |
| Neuron-specific WWOX gene therapy in a Wwox-null mouse (Obeid 2026, Mol Ther Adv) | 42422765; DOI 10.1016/j.omta.2026.201791; PMC13343157 | ABS via summariser | Knockout model, not missense; efficacy when started in a P1-P5 window | not a missense model |
| CRISPR/knock-in of Q230P, G137E, G372R, P47R | none found | — | not found after S2, S7 (`WWOX AND (Q230P OR G137E OR G372R OR P47T OR P47R OR Gln230Pro OR Gly137Glu) AND (cell OR mouse OR model)` -> 2 hits: 39868255 and 36828035 only) | — |

Note: the census documented that "G372R" can be silently dropped from an expanded OR block (its trap f);
here G372R is inside the block and the translation echo shows only Q230P, G137E, P47T, P47R, Gln230Pro,
Gly137Glu — G372R was DROPPED again. So the G372R part of S7 is unsearched; see S7b below.
S7b `WWOX AND "Gly372"` was not run separately; treat G372R as UNSEARCHED here, not as negative.

---------------------------------------------------------------------------------------------------
## Q3. Class precedent: glycine-rich dinucleotide-binding fingerprint changes in SDR / Rossmann proteins

Plain answer: I could document SDR missense that give an expressed, catalytically dead enzyme, and many
that give reduced stability, but I could NOT find a source that tests a TGxxxGxG-fingerprint substitution
for abundance AND states the position relative to the fingerprint. The class evidence is therefore
two-sided and thin at the fingerprint itself. Whether cofactor binding itself stabilises the SDR fold:
not found after S27, S32, S33 (zero hits for apo/holo thermal-shift SDR queries; none of the sources
below tests it). Position-in-motif is stated only where the abstract says so.

| # | Protein (SDR family) | Substitution | Preparation | Finding | Depth | PMID / DOI / PMC |
|---|---|---|---|---|---|---|
| 1 | HSD17B4 / D-bifunctional protein, dehydrogenase unit | Gly16Ser, abstract places it "in an important loop of the Rossman fold forming the NAD+-binding site" | patient, cultured skin cells; enzyme-activity measurements | defect resolved as the D-3-hydroxyacyl-CoA dehydrogenase activity; protein abundance is NOT stated in the abstract | ABS (PMC19272 body EMPTY) | 9482850; 10.1073/pnas.95.5.2128 |
| 1b | same gene, 110 patients | many missense | patient cultured fibroblasts, structure modelling (rat and human crystal structures) | effects range from cofactor-contact residues to folding and dimerisation; milder presentations carried less structurally damaging changes | ABS (PMC1380208 body EMPTY) | 16385454; 10.1086/498880 |
| 2 | HSD17B3 (17beta-HSD type 3) | T54A, L194P: normal protein expression, activity abolished; M164T reduced activity; modelling predicts cofactor-binding disruption for T54A and M164T | human HEK-293, transient transfection, Western blot for expression, radiolabel conversion assay (a paper in 46,XY DSD patients) | the clean "expressed but dead" example in the sample; limitation stated by the authors: in-vivo stability cannot be predicted from this approach | ABS | 28859874; 10.1016/j.jsxm.2017.07.006 |
| 2b | HSD17B3 | A56T | patient allele, enzyme assay | "impairs enzyme function by affecting NADPH cofactor binding"; protein level not stated | ABS | 9709959; 10.1210/jcem.83.8.5052 |
| 3 | 11beta-HSD2 (HSD11B2) | deletion of Leu114-Glu115, first change found in the cofactor-binding domain | human HEK-293 transfection, enzyme kinetics | expressed and active but with much lower maximal velocity and altered affinity; authors attribute it to a disturbed cofactor-binding-domain conformation | ABS | 11238516; 10.1210/jcem.86.3.7334 |
| 4 | RDH5 (11-cis-retinol dehydrogenase), fundus albipunctatus | 11 patient missense, A294P the exception | COS cells, fractionation, cross-linking | all 11 showed decreased protein stability and mislocalisation; most lost activity; A294P retained substantial activity; dominant-negative co-expression effects | ABS | 11675386; 10.1074/jbc.M107337200 |
| 4b | RDH5 L310delinsEV (indel, not missense) | indel | cultured cells | much shorter half-life than wild type; switched from autophagy-lysosome to ubiquitin-proteasome degradation via AMFR | ABS | 41679585; 10.1016/j.exer.2026.110927 |
| 4c | RDH5 wild type | none | cultured cells, CRISPR HSP90alpha/beta deletion, HSP90 inhibitor | HSP90 stabilises RDH5; loss lowers protein not mRNA; rescue by autophagy inhibitors, NOT by proteasome inhibitor; mechanism via SQSTM1/p62 | ABS | 39725039; 10.1016/j.jbc.2024.108126; PMC11787647 |
| 5 | RDH12 | T49M, I51N (catalytically active mutants) | HEK cells, Western, ubiquitylation | accelerated ubiquitin-proteasome degradation, rate depends on mutant; T49M activity restored by proteasome inhibition and chemical chaperones, I51N not | ABS | 20006610; 10.1016/j.febslet.2009.12.009; 21232531; 10.1016/j.cbi.2011.01.001 |

Reading for WWOX: (a) the class does contain "folded, expressed, dead" alleles when the lesion is in the
cofactor site (HSD17B3 T54A, 11bHSD2 deletion), and (b) the class also contains cofactor-region and general
missense alleles that are unstable and are degraded with an allele-specific route (RDH5, RDH12), with
HSP90 as an SDR chaperone client (RDH5). Both outcomes are therefore live priors for a WWOX
SDR-domain missense; the class cannot choose between them. Positions of T54, A56, T49, I51 relative to
the TGxxxGxG motif of their proteins are NOT confirmed here (abstracts do not say).
Not applicable to WWOX without measuring: route (proteasome in RDH12, autophagy-lysosome for wild-type RDH5
and P252A-WWOX per census) differs by allele.

---------------------------------------------------------------------------------------------------
## Q4. WWOX Tyr33 / Tyr287 phosphorylation in brain tissue or neurons

| Paper | PMID / DOI / PMC | Species, preparation | What was actually measured | Kinase named | Depth |
|---|---|---|---|---|---|
| Sze 2004 JBC | 15126504; 10.1074/jbc.M401399200 | human, Alzheimer hippocampus vs age-matched controls; SK-N-SH cells | protein level of WWOX/WOX1, its Tyr33-phosphorylated form and WOX2 lower in AD neurons; knockdown raises tau phosphorylation | none | ABS; figure legend and description also read in Liu 2018 text (FT-kw) |
| Chen 2005 Neuroscience (light-induced retinal damage) | 15664696 | rat retina (in the repository list already) | pY33 upregulation and mitochondrial/nuclear translocation | none (per Liu 2018 text) | held; cited-through only |
| Lo 2008 Eur J Neurosci (MPP+) | 18371080 | rat brain (held) | pY33 upregulation and nuclear accumulation; an 11-residue phospho-Tyr33 peptide blocked the neuronal death (as summarised in Liu 2018) | none | held; cited-through only |
| Li 2009 (sciatic nerve transection) | PMID NOT RESOLVED — `WOX1 sciatic nerve transection neurons Li Chang 2009 Tyr33` -> 0 hits | rat, dorsal root ganglion neurons and large neurons, per Liu 2018 | rapid Wwox gene upregulation within minutes-hours, then WWOX and its Tyr33 phosphorylation in damaged neurons at 24 h; pY33-WWOX plus transcription factors in nucleus | none | cited-through only (FT-kw of Liu 2018) |
| Carvalho 2022 Cell Mol Life Sci (high glucose) | 35984507; 10.1007/s00018-022-04508-7; PMC11071800 (body EMPTY) | differentiated human SH-SY5Y; Goto-Kakizaki rat cortical and hippocampal homogenates, young vs older | "activated" WWOX (Tyr33 phosphorylation) higher with high glucose; higher in younger (6-month) diabetic rat brain than older; Zfra1-31 inhibition reversed damage | none stated in abstract | ABS |
| Liu 2018 Front Neurosci (WWOX phosphorylation and neurodegeneration review) | 30158849; 10.3389/fnins.2018.00563; PMC6104168 | review | the only sentence naming a Tyr33 kinase: Zfra binding "interferes with Tyr33 phosphorylation by tyrosine kinase Src (Aqeilan et al., 2004)"; also Ser14 phosphorylation, not Tyr33, increased in 3xTg brain lesions | Src (single citation to the held 2004 p73 paper, cell-line work) | FT-kw |
| Liu 2022 Cells (pY33-to-pS14 transition review) | 35883580; 10.3390/cells11142137; PMC9323965 | review | full text read: pY33 stated as the proapoptotic/normal form, pS14 accumulating in AD brain lesions, dephosphorylation at S14/Y33/Y61 on Zfra4-10 or T-cell differentiation; says WWOX "becomes Y33 phosphorylated" in response to TGF-b1/UV/hyaluronan but names NO kinase for Tyr33 anywhere in the body | none | FT |
| Hsu 2009 JBC (TGF-b1, Hyal-2) | 19366691; 10.1074/jbc.M806688200; PMC2708898 | human HCT116 and L929 cells | Tyr-33-phosphorylated WW domain binds Hyal-2 (FRET, co-IP) | none | ABS |
| Mahajan 2005 Cancer Res (Tyr287) | 16288044; 10.1158/0008-5472.CAN-05-1127 | human LNCaP prostate cells, nude-mouse xenograft, prostate tumour tissue | activated Ack1 tyrosine-phosphorylates Wwox mainly at Tyr287 (Y33F still phosphorylated and polyubiquitinated); no brain data | ACK1 (TNK2), non-receptor, not Src-family | ABS |
| Any paper on pY33 in developing / neonatal brain | none found | — | pY33 in neonatal or developing brain, or in Wwox-null / P-variant tissue: not found after S4, S16, S17, S19, S20 (7, 23, 7, 3, 19 hits; all titles scanned, none reports developing-brain pY33). Chang 2015 (27551439) uses 3-week-old Wwox-knockout mouse brain for TPC6AD aggregation, not for pY33 | — | TITLE |

Take-away for a Tyr33 reader: in brain/neuron work, pY33 is a read-out (antibody signal) after injury or in
disease; no brain paper I found names the kinase. The only named Tyr33 kinase is Src from non-neural cell
lines (via a review's citation). Tyr287 is ACK1 (non-Src) and is linked to degradation, with no brain data.

---------------------------------------------------------------------------------------------------
## Q5. Src-family inhibitors: qualitative CNS evidence, developing-brain evidence (no doses, no exposure numbers)

| Compound | Source | Species and preparation | Qualitative finding | Depth |
|---|---|---|---|---|
| Saracatinib (AZD0530) | Nygaard 2015; 25874001; 10.1186/s13195-015-0119-0; PMC4396171 | human, mild-to-moderate Alzheimer patients, phase Ib, CSF sampling | CSF drug was measured; authors report "substantial central nervous system penetration" and CSF levels corresponding to those active in transgenic AD mice; no efficacy change over the short course; one cardiac/pulmonary adverse event judged possibly related | ABS |
| Saracatinib | Kaufman 2015 Ann Neurol 25707991; Tang 2020 32611392; Morisot 2019 30536923; rat nerve-agent seizure papers Gage 2021 35052568 / 34720886, Massey 2025 40764938, Vasanthi 2025 40513390; Luo 2025 41364203 (epileptic mice, myelin regeneration) | mouse and rat in-vivo brain-outcome studies | brain-level pharmacodynamic effects reported in rodents, implying CNS activity | TITLE only (not opened; no exposure statement verified) |
| Dasatinib | Porkka 2008 Blood; 18477770; 10.1182/blood-2008-02-140665 | mouse intracranial leukaemia model; patients with CNS Ph+ leukaemia | efficacy against intracranial disease and clinical CNS responses; title asserts it crosses the BBB; authors contrast imatinib as poorly penetrating | ABS |
| Dasatinib | Ravi 2021 Leuk Lymphoma 33682631; PMC8855457 | mouse comparative PK, dasatinib vs ponatinib | abstract not available; direction of finding not read | TITLE only |
| Bosutinib | Pagan 2022 35662832; 10.1002/trc2.12296; PMC9157583 | human, dementia with Lewy bodies, placebo-controlled | measured in CSF; target Abelson inhibited; authors state it "penetrates the blood-brain barrier"; Src engagement stated in highlights | ABS |
| Bosutinib (SKI-606) and SKS-927 | Liang 2009 JPET 19741150; 10.1124/jpet.109.156562 | rat, transient and permanent focal ischaemia | "penetrate rat brain upon systemic administration", inhibit post-ischaemic Src activation and vascular leakage | ABS |
| Bafetinib (INNO-406; Lyn/Abl) | Portnow 2013 Eur J Cancer 23380277; 10.1016/j.ejca.2013.01.001; PMC4172445 | human, recurrent high-grade glioma, intracerebral microdialysis, 6 evaluable patients | drug essentially not detectable in brain extracellular fluid (even in enhancing tissue); authors conclude it "does not sufficiently cross" intact or disrupted BBB; P-glycoprotein substrate; rodent data in the cited literature suggested better brain uptake than humans (species discrepancy) | FT |
| Bafetinib | Yokota 2007 Blood 16954504 | mouse CNS leukaemia model | title: suppresses Ph+ leukaemia growth in the CNS and cyclosporine A augments activity (efflux link) | TITLE only |
| Masitinib | none | — | no CNS-exposure source found: `masitinib AND (brain OR CNS OR "blood-brain barrier" OR microglia OR cerebrospinal) AND (penetration OR crosses OR distribution OR pharmacokinetics)` -> 3 hits (38279266, 36057173, 42796561), all reviews by title (autophagy/dementia, MS therapies, Alzheimer small molecules); not opened | TITLE |
| Other SFK inhibitors with CNS programme | none added beyond the above | — | S39 (14 hits) returned bafetinib, bosutinib, SKI-606 and BBB-barrier papers only | TITLE |

Developing-brain effects of SFK inhibition (animals):
- Kuo 2005 J Neurosci, 16162939, 10.1523/JNEUROSCI.1656-05.2005, PMC6725670. Mouse, fetal cortex and cerebellum, GENETIC loss (no inhibitor). Loss of both Fyn and Src nearly abolished Dab1 tyrosine phosphorylation and gave a reeler-like phenotype (inverted cortical layering, impaired Purkinje plate), neurogenesis appearing normal; Src alone no clear effect, Fyn alone intermediate. Depth: ABS via summariser (not opened in full).
- Wang 2021 Mol Neurobiol, 34272687, 10.1007/s12035-021-02467-x, PMC8497457. Fetal cortex after maternal ethanol; Src-family activity (pY416) rose; dasatinib pretreatment blocked the rise; downstream cofilin/actin/Golgi changes in developing cortical neurons. Species not stated in the abstract text I saw. Depth: ABS via summariser.
- Pharmacological SFK inhibition given to neonatal or developing animals as a brain-development outcome study: not found after S38 (40 hits, first 20 scanned by title) and S42 (`(PP2 OR "Src family kinase inhibitor" OR dasatinib OR saracatinib) AND (neonatal OR "postnatal day" OR "pups" OR "developing brain" OR "fetal brain") AND (cortex OR hippocampus OR cerebellum) AND (mice OR rats)` -> 2 hits: 34272687 and 17391778 (TITLE not resolved; not opened)).
- Hypothesis-level reading: Reelin-Dab1 lamination depends on Fyn/Src genetically; whether a drug lowering SFK activity in a developing brain would phenocopy is untested in what I found. Do not treat as established.
- Caution: PMID 12514218 (Nishihara 2003, "SRC-1 null mice") is the steroid-receptor coactivator SRC-1, NOT the Src kinase; excluded.

---------------------------------------------------------------------------------------------------
## Q6. WWOX with ITCH, ACK1 or SFK-dependent turnover — what the earlier list does not cover

| Item | PMID / DOI / PMC | Depth | Relevance |
|---|---|---|---|
| Mahajan 2005 (ACK1 -> Tyr287 -> polyubiquitination and degradation of Wwox) | 16288044 | ABS | the only direct kinase-driven WWOX turnover paper found. Prostate LNCaP cells, nude mice. Y33F mutant still phosphorylated and polyubiquitinated; splice variant WwoxDelta5-8, not phosphorylated by Ack1, escaped degradation. So the degradation route is Tyr287/ACK1-dependent and does not require Tyr33 |
| Mahajan and Mahajan 2010 review | 20432460; PMC3953130 | ABS | restates Ack1 -> Wwox Tyr287 -> degradation |
| Xie 2015 Int J Oncol (ACK1 and WWOX in HCC) | 25738261 | ABS | human HCC tissue, 150 tumour/non-tumour pairs; ACK1 inversely associated with WWOX; ACK1 knockdown raised WWOX in HCC cells (immunoblot) |
| Chan 2009 JBC, ACK1 and Nedd4-2 | 19144635 | TITLE | "Down-regulation of active ACK1 is mediated by association with the E3 ubiquitin ligase Nedd4-2"; surfaced under WWOX search; not opened; no WWOX content verified |
| Salah 2013 Cell Death Dis (WWOX, DeltaNp63alpha, ITCH) | 23370280; PMC3564006 | ABS | WWOX via WW1 stabilises DeltaNp63alpha by antagonising ITCH; this is WWOX regulating ITCH, not ITCH degrading WWOX |
| Zfra and WWOX degradation | Chen 2024 Int J Mol Sci review 38542478; PMC10970703 | ABS | Zfra binds WWOX at N- and C-termini "which leads to accelerated WWOX degradation"; Zfra effects independent of ubiquitination (Chang group) |
| SUMOylation of WWOX (Pc2) | 26592150 (Choi 2015 FEBS Lett) | TITLE | Pc2-mediated SUMOylation said essential for WWOX suppression of DU145 tumorigenesis; mechanism on stability not read |
| RNF138-hnRNPA0 destabilises WWOX mRNA (nasopharyngeal carcinoma) | 42275215; 10.1016/j.celrep.2026.117547 | ABS | mRNA-level loss, 2026; not protein turnover |
| WWOX induction promotes Bcl-XL and Mcl-1 degradation by a lysosomal route | 41677633 (Su 2026 Cells) | TITLE | WWOX as driver of other proteins' lysosomal turnover (census already lists this PMID in its Q11 set) |
| ITCH-dependent turnover of WWOX protein | not found after S5 (24 hits), S40 (14 hits): `WWOX AND (ITCH OR ACK1 OR TNK2 OR ubiquitin OR ubiquitination) AND (degradation OR turnover OR stability)`; `WWOX AND (E3 ligase OR Nedd4 OR NEDD4L OR "ubiquitin ligase" OR Zfra OR lysosomal) AND (protein degradation OR "protein stability" OR "half-life")` | TITLE | note S5 also expands ITCH to "pruritus" MeSH and "ubiquitin" broadly, so the hit count overstates relevance |
| SFK-dependent turnover of WWOX protein | not found after S6, S18 (`WWOX AND (Src OR Lyn OR Fyn OR "Src kinase" OR "Src-family" OR PP2 OR dasatinib OR saracatinib)` -> 4 hits: 23666471 osteosarcoma review, 19075917 patents review, 32180796 cattle genetics, 15070730 held) | TITLE | none |

---------------------------------------------------------------------------------------------------
## Q7. Leads the question set does not name (max 5)

1. Steinberg 2026 Brain, 42397075 (ABS) + Bedrosian 2026 commentary 43036373 (FT). Patient-derived WOREE and SCAR12 iPSC organoids are milder than knockout and show residual function: check the supplement for which patient variants and whether any WWOX protein was assayed there; could settle whether a missense genotype class has a ready human neural model. Variant identity not retrievable here.
2. RDH5 as an SDR chaperone-client precedent: Jia 2025 39725039 and Dong 2026 41679585 (ABS). HSP90 loss or inhibition lowers an SDR enzyme through autophagy-lysosome, not proteasome; mutant RDH5 can move to proteasome. If a WWOX variant experiment uses an HSP90 or lysosome arm, this sets what to expect, and shows an HSP90-targeting approach could lower the SDR protein.
3. Gao 2025 Neurology 40875931 (ABS). Missense/missense genotypes were clinically milder than null/null in 50 individuals; 25 novel variants listed. It is a clinical class contrast that could rank which missense alleles deserve measurement first; supplementary variant table not read.
4. Obeid 2026 Mol Ther Adv 42422765 (ABS via summariser; PMC13343157 retrievable). Neuron-restricted replacement in the null mouse rescued survival and behaviour and was effective when begun in a postnatal window. It sets the benchmark and the timing window against which a missense-targeted strategy for a partial-function class would be compared; knockout, not missense.
5. Pc2 SUMOylation of WWOX, 26592150 (TITLE). A WWOX post-translational modification unrelated to Tyr33, reported essential for function in prostate cells; if SUMO status differs for a missense variant it would be a confounder in any stability assay. Unread.

---------------------------------------------------------------------------------------------------
## Search log (all 2026-12-01; PubMed MCP `search_articles` unless stated; hits = total_count)

| # | Query string | Hits |
|---|---|---|
| S1 | `WWOX AND (missense OR variant OR mutant) AND (stability OR "half-life" OR degradation OR "protein level")` | 62 (first 40 + retstart 40: 22 more) |
| S2 | `WWOX AND (knock-in OR CRISPR) AND (missense OR "point mutation" OR variant)` | 1 |
| S3 | `WWOX AND (HSP90 OR HSP70 OR chaperone OR "chaperone-mediated autophagy" OR proteasome)` | 16 |
| S4 | `WWOX AND (Tyr33 OR Y33 OR "tyrosine 33" OR Tyr287 OR "tyrosine phosphorylation") AND (brain OR neuron OR neurons)` | 7 |
| S5 | `WWOX AND (ITCH OR ACK1 OR TNK2 OR ubiquitin OR ubiquitination) AND (degradation OR turnover OR stability)` | 24 |
| S6 | `WWOX AND (Src OR "Src family" OR Lyn OR Fyn OR "tyrosine kinase inhibitor") AND (phosphorylation OR phospho)` | 1 |
| S7 | `WWOX AND (Q230P OR G137E OR G372R OR P47T OR P47R OR Gln230Pro OR Gly137Glu) AND (cell OR mouse OR model)` | 2 (G372R dropped from translation) |
| S8 | S1 retstart 40 | 22 returned |
| S9 | `WWOX AND (cycloheximide OR "protein synthesis inhibitor" OR "pulse-chase") AND (mutant OR variant OR missense OR mutation)` | 0 |
| S10 | `WWOX AND (transfection OR transfected OR overexpression) AND (missense OR "patient variant" OR "patient mutation" OR "pathogenic variant")` | 0 |
| S11 | `WWOX AND (SUMOylation OR SUMO OR Pc2 OR "post-translational modification" OR acetylation OR ubiquitination) AND (stability OR degradation)` | 29 |
| S12 | `WWOX AND (missense OR "p.Gln230Pro" OR WOREE OR DEE28 OR SCAR12)`, 2025/06/01 to 2026/12/01 | 8 |
| S13 | `WWOX AND (iPSC OR organoid OR "knockout mouse" OR "knock-in") AND (epilepsy OR encephalopathy)`, from 2024 | 8 |
| S14 | `WWOX MYC radial glia organoids patient-derived iPSC` | 0 |
| S15 | `WWOX AND (preprint OR bioRxiv) AND (organoid OR iPSC OR variant)` | 0 |
| S16 | `WWOX AND (Tyr33 OR pY33 OR "Y33" OR "tyrosine 33") AND (Src OR kinase OR phosphorylated)` | 23 |
| S17 | `WWOX OR WOX1 AND ("phosphorylated" OR "phosphorylation") AND (hippocampus OR cortex OR cerebellum OR "sciatic nerve" OR "spinal cord" OR "developing brain" OR neonatal)` | 7 |
| S18 | `WWOX AND (Src OR Lyn OR Fyn OR "Src kinase" OR "Src-family" OR PP2 OR dasatinib OR saracatinib)` | 4 |
| S19 | `(WOX1 OR WWOX) AND "tyrosine 33" AND (rat OR mouse OR mice) AND (neuron OR neuronal OR brain OR nerve)` | 3 |
| S20 | `(WOX1 OR WWOX) AND ("Tyr-33" OR "Tyr33-phosphorylated" OR "Tyr33 phosphorylation" OR "pY33" OR "pTyr33" OR "Y33 phosphorylation")` | 19 |
| S21 | `"short-chain dehydrogenase" AND (TGxxxGxG OR "glycine-rich" OR "cofactor-binding" OR "NAD-binding") AND (missense OR mutation) AND (expressed OR expression) AND (stability OR "protein level" OR "folded")` | 1 (28540421, yeast Env9, irrelevant) |
| S22 | `(HSD17B4 OR "D-bifunctional protein") AND (Gly16Ser OR G16S) AND (dehydrogenase)` | 3 |
| S23 | `(HSD17B3 OR 17beta-hydroxysteroid dehydrogenase) AND (mutation OR missense) AND ("protein expression" OR "protein level" OR "unstable" OR "stability") AND (cofactor OR NADPH OR "Rossmann")` | 2 |
| S24 | `(RDH12 OR RDH5) AND (missense OR mutation) AND ("protein level" OR "protein stability" OR "protein expression" OR "expressed")` | 22 |
| S25 | `D-bifunctional protein deficiency mutational spectrum structure-based genotype-phenotype Ferdinandusse` | 1 |
| S26 | `(dehydrogenase OR reductase) AND (Rossmann OR "dinucleotide-binding") AND ("glycine-rich" OR "GXXXGXG" OR "TGXXXGXG") AND (mutant OR substitution) AND ("circular dichroism" OR "thermal stability" OR "crystal structure" OR "protein stability")` | 0 |
| S27 | `("short-chain dehydrogenase/reductase" OR "SDR" OR "17beta-hydroxysteroid dehydrogenase" OR "11beta-hydroxysteroid dehydrogenase") AND (NADPH OR NAD OR cofactor) AND (stabilizes OR stabilizing OR "thermal stabilization" OR "thermostability") AND (cofactor binding)` | 17 (titles scanned; none tests cofactor stabilisation of an SDR fold) |
| S28 | `(17beta-hydroxysteroid dehydrogenase OR 3alpha/20beta-hydroxysteroid dehydrogenase OR 15-hydroxyprostaglandin dehydrogenase OR carbonyl reductase) AND (glycine OR Gly) AND (site-directed mutagenesis) AND (cofactor binding OR NAD OR NADP) AND (inactive OR "loss of activity")` | 5 |
| S29 | `HSD11B2 OR "11beta-hydroxysteroid dehydrogenase type 2" AND (mutation OR mutant) AND (cofactor OR NAD OR "Rossmann") AND (expressed OR expression OR "protein")` | 10 |
| S30 | `HSD17B10 OR "SDR5C1" OR "17beta-HSD10" AND (mutation OR mutant) AND ("NAD" OR "cofactor" OR "Rossmann") AND (stability OR "protein level" OR expressed)` | 2 |
| S31 | `Lee Belyaeva Kedishvili RDH12 T49M I51N degradation ubiquitin proteasome` | 2 |
| S32 | `("short-chain dehydrogenase" OR "hydroxysteroid dehydrogenase" OR "SDR enzyme") AND (apo OR holo) AND (NADPH OR NADH OR NAD) AND ("thermal shift" OR "differential scanning" OR "melting temperature" OR "thermal stability") AND (cofactor)` | 0 |
| S33 | `(Rossmann OR "short-chain dehydrogenase") AND (missense OR mutation) AND ("cofactor binding" OR "NAD binding" OR "dinucleotide binding") AND ("protein stability" OR "protein folding" OR "folded" OR "misfolding" OR "degradation") AND (patient OR disease)` | 0 |
| S34 | `(saracatinib OR AZD0530) AND (brain OR CNS OR "blood-brain barrier" OR cerebrospinal) AND (penetration OR penetrant OR exposure OR distribution)` | 15 |
| S35 | `dasatinib AND ("blood-brain barrier" OR "brain penetration" OR "central nervous system penetration" OR "P-glycoprotein") AND (mice OR rats OR cerebrospinal)` | 38 (20 returned) |
| S36 | `bosutinib AND (brain OR "blood-brain barrier" OR CNS) AND (penetration OR penetrates OR distribution OR "P-glycoprotein" OR "Abcb1" OR "Abcg2")` | 6 |
| S37 | `masitinib AND (brain OR CNS OR "blood-brain barrier" OR microglia OR cerebrospinal) AND (penetration OR crosses OR distribution OR pharmacokinetics)` | 3 |
| S38 | `(Src OR Fyn OR "Src family") AND (inhibitor OR knockout) AND (neuronal migration OR cortical development OR "developing brain" OR neonatal OR "postnatal brain") AND (Reelin OR Dab1 OR synaptogenesis OR "brain development")` | 40 (20 returned) |
| S39 | `(bafetinib OR INNO-406 OR "AZD0424" OR "KX2-391" OR tirbanibulin OR "Src inhibitor" ) AND (brain-penetrant OR "brain penetrant" OR "blood-brain barrier") AND (Fyn OR Src OR Lyn)` | 14 |
| S40 | `WWOX AND (E3 ligase OR Nedd4 OR NEDD4L OR "ubiquitin ligase" OR Zfra OR lysosomal) AND (protein degradation OR "protein stability" OR "half-life")` | 14 |
| S41 | `WOX1 sciatic nerve transection neurons Li Chang 2009 Tyr33` | 0 |
| S42 | `(PP2 OR "Src family kinase inhibitor" OR dasatinib OR saracatinib) AND (neonatal OR "postnatal day" OR "pups" OR "developing brain" OR "fetal brain") AND (cortex OR hippocampus OR cerebellum) AND (mice OR rats)` | 2 |
| S43 | `(wwox OR WWOX) AND (zebrafish OR Drosophila OR yeast OR "rescue") AND (missense OR "patient variant" OR "mutant allele")` | 0 |

Other calls: `get_article_metadata` (abstracts) for 29310447 and 11 others; `get_full_text_article` for
PMC13769701 (full), PMC9323965 (full), PMC4172445 (full), PMC6104168 (full, keyword-extracted only),
PMC11071800, PMC5788152, PMC1380208, PMC19272 (all four returned EMPTY bodies); `convert_article_ids`
for 5 + 4 PMIDs; E-utilities esummary (titles) x8 and efetch (abstracts) x1 via WebFetch;
bioRxiv API once (no WWOX/MYC/organoid entry); OUP Brain article page once (PDF-only, content refused).

Limits, plainly: several titles in Q5 and Q6 were never opened (marked TITLE); the 62-hit S1 list was
scanned by titles only, so a missense assay hidden in a non-WWOX-titled paper would be missed
(method-invisibility); position of cited SDR substitutions inside the TGxxxGxG motif is unverified;
Kuo 2005, Wang 2021 and Obeid 2026 summaries passed through a summariser and should be re-read from the
abstract before use.

DELEGATE COMPLETE — papers read at full text: 3 (PMC13769701, PMC9323965, PMC4172445), plus 1 full text read by keyword extraction only (PMC6104168).

_Edited 2026-12-07 (HE, release gate): one wording for a cell system in our own prose now reads "donor-derived"; meaning unchanged._
