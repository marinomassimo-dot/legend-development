# Discovery Ledger — cumulative discovery capital (WWOX → biomarkers / molecules / repurposing)

> **Public edition — de-identified, disease-level.** This is LEGEND's *compounding memory*: the cumulative discovery capital that makes each new batch of papers more productive than the last. It is the artifact that distinguishes the system from a bibliography — leads are never deleted, only re-statused, and every lead carries its causal statement, its reasoning chain, its counter-evidence and the experiment that would falsify it.
>
> All individual-linking material has been removed: no identified person, no report or sample identifier, no institution, no family-relationship data, no treatment schedule. Where the private edition reasoned about one child, the public edition reasons about **the reference genotype** — a disease-level genotype class of WWOX-DEE (a destabilizing SDR missense allele and a canonical splice-acceptor allele, carried independently as public worked examples). Cells are described as **donor-derived**. Links whose target is a private operational log (commit queue, inbox, capability-scout log) are rendered as plain text, not broken links.
>
> Much of the body remains in its original language: it is preserved verbatim rather than re-written, because a faithful record of how the reasoning actually developed is worth more here than a polished translation. **Not medical advice.**
>
> Research-layer working file. Append-only sui lead; status, mai cancellazione.
> Tag epistemici: DATO / INFERENZA / IPOTESI / ESPANSIONE. Promozione a canonico SOLO via COMMIT CANDIDATE.
> Cold history: the dated change-log lives in [`discovery_ledger_history.md`](discovery_ledger_history.md)
> — read on demand, never at startup, and never a source of a lead's current state.
> Status lead: open · maturing · promoted-to-CC · parked · refuted
> Created: 2026-06-28 · Reference WM: WM_v3.0_2026-07-14

## Index by pathway
- Mielina/glia · Metabolismo/sfingolipidi · Struttura prenatale/GSK3β · GABA · Neuroinfiammazione · Asse cerebellare · **Cross-pathway / network-state (attivo)**

---

## BIO — lead biomarcatore
*(from Riccardi 2026: no Tier 1/2 lead — the EEG is Tier 3 → see MECH-003 / clinical endpoint)*

### DL-BIO-001 — WWOX level + oxidoreductase activity in donor-derived fibroblasts, nominated by the predicted destabilization of the SDR missense allele (AlphaFold3/AlphaMissense)
- **Status**: open · **Tag**: IPOTESI · **What is measured**: WWOX protein (Western) + **SDR/oxidoreductase activity** of the residual missense allele · **Matrix**: donor-derived skin fibroblasts (or LCL) · **Closeness to WWOX**: maximum (it is WWOX itself) → **Tier 1/2** candidate
- **Fonte**: public variant records (ClinVar / Ensembl VEP) × AlphaFold3/AlphaMissense structural reasoning — *model to be run, not yet run*
- **ABC map**: A=WWOX-LoF of the reference genotype · B=destabilisation/loss of folding of the SDR domain predicted in silico for p.Q230P · C=measurable readout = WWOX quantity+enzymatic activity in fibroblasts
- **Causal statement**: `Q230P —predicted_destabilizes→ WWOX_SDR_fold`; (inferito) `SDR_destabilization —decreases→ WWOX_oxidoreductase_activity`; `fibroblast_WWOX_activity —proxies→ residual_functional_state` · **Belief**: medium (proline in an SDR domain is a classic destabiliser; but in-silico ≠ demonstrated)
- **Reasoning chain**: Q230 falls in the **SDR domain**, but is **NOT a catalytic residue** — the SDR active-site map of WWOX is a sequence-and-model assignment, not an experimental structure: S260 (substrate), the Y293/K297 dyad of the YxxxK motif, and GxxxGxG for the NADP(H) cofactor (review, PMID 25662954 / [PMC4374002](https://pmc.ncbi.nlm.nih.gov/articles/PMC4374002/)); a serine 12 residues upstream of the YNRSK motif (about position 281 by count; no residue number is given) and a «NAD(H) or NADP(H)» site GANSGIG 131-137 are reported from sequence analysis in PMID 21476439, and that serine is not the review's S260 [correction dated 2026-11-28: the earlier text attributed S281 and NAD to PMC4374002 and called the map a «structure»]. Q230 is therefore **structural**, not catalytic → Gln→Pro (proline = backbone rigidity, killer of sheets/helices) destabilises the *folding* of the Rossmann fold → **unstable/degraded protein**, not a catalytically dead-but-present enzyme. **Key confirmation**: the working model reports that analogous SDR-missense variants give *normal transcript but absent/unstable protein* (post-translational mechanism). → the primary readout is **protein quantity/stability** (Western, pulse-chase), SDR activity is secondary. **The in-silico output is not the biomarker**: it nominates the wet readout.
- **Evidenza**: supports=Q230 structurally plausible as a perturbation + human endpoint `mRNA normale/proteina non rilevata` (Johannsen); refutes/limits=AlphaFold models a static structure, not synthesis/stability/degradation; cause to be discriminated with metabolic labeling, solubility and pulse-chase.
- **Proposed experiment**: (1) in silico — AlphaFold3 WT vs Q230P + AlphaMissense + ΔΔG (FoldX/Rosetta) → predicted destabilisation threshold; (2) wet — WWOX Western and oxidoreductase assay on donor-derived fibroblasts vs control. Expected readout: ↓ protein and/or ↓ SDR activity. **Feasible** on donor-derived fibroblasts (skin biopsy is a standard diagnostic procedure).
- **Transfer rationale**: direct (it is WWOX) · **Novelty**: new as a patient-specific biomarker of *WWOX functional state* generated by a structural pipeline · **Disease relevance**: criterion 1+3 · **Interconnections**: [[discovery_ledger_current#DL-MECH-005 — Biallelic convergence on the SDR/oxidoreductase domain: the metabolic axis (P5) is mechanistically central for the reference genotype *in particular*|DL-MECH-005]] (same SDR domain), [[discovery_ledger_current#DL-BIO-002 — Transcript/protein of the acceptor-site allele, nominated by the exon 9 skipping prediction (SpliceAI/Pangolin)|DL-BIO-002]] (acceptor-site allele)

- 🟢 **STATUS UPDATE — 2026-09-21. Belief: medium → MEDIUM-HIGH on the mechanism class. The central prediction of this entry now has a DEMONSTRATED instance, on a missense substitution in the SDR domain of WWOX.** Source: `PMID 41124647` (Zhang X *et al.*, senior Hong B / Wang H, *Adv Sci* 2025;13(1):e07602, PMCID PMC12767083, **Chinese Academy of Sciences, Hefei — laboratory independent of Chang/NCKU**), read in full; receipt `FTR-20260921-41124647-01`; audit [`wwox_missense_cma_degradation_audit_20260921.md`](../analysis/wwox_missense_cma_degradation_audit_20260921.md). Quotations personally verified against the artefact.
  - ✅ **What this entry had predicted by structural reasoning is now observed:** for `p.P252A`, **the mRNA does not fall and the protein does** — the loss is **post-transcriptional**, exactly the form this entry had named (*"unstable/degraded protein, not a catalytically dead-but-present enzyme"*). The pathway is **lysosomal, NOT proteasomal, NOT macroautophagic**: *"the proteasome inhibitor, MG-132 treatment, **did not induce** the accumulation of WWOX … proteins"*, 3-MA negative, chloroquine and NH₄Cl positive.
  - 🟢 **And the pathway is BLOCKABLE, which adds a concrete arm to the experiment already written above:** chloroquine **40 µM, 24 h** and NH₄Cl **250 µM, 24 h** restore the protein level of the mutant. ⚠️ **But in a single system and on a transgene**: CAL-62 (thyroid carcinoma) **stably overexpressing** a Flag construct, read as band intensity on Western. **And no functional assay was performed under rescue** — neither clonogenicity, nor invasion, nor comet, nor γH2AX, nor NHEJ. **The pathway is blockable; whether blocking it restores anything is untested.**
  - 🔴 **Do not import «chaperone-mediated autophagy» as established.** The authors themselves write *"Since the KFERQ-like motif (LRSVQ at 187-191 amino acids) exists on WWOX, **we speculated** that lysosomal degradation … occurred through chaperone-mediated autophagy"* — and the abstract reports it as demonstrated. **The KFERQ motif was never mutated**, and `LAMP2A`/`LAMP2` — the receptor that *defines* CMA — appear **zero times** in the body (words in roman type, informative zeros), as does `bafilomycin`. **HSC70 binding is measured** (co-IP, mutant-positive / wild-type-negative), but nothing links it to *that* motif other than a docking. **Record: lysosome-dependent, proteasome-independent, macroautophagy-independent degradation, with HSC70 co-IP and a PREDICTED KFERQ-like motif.** This is the **second** occurrence in a single day of a source's hypothesis being re-voiced as its finding.
  - 🔴 **And there is a human brake that this entry must carry, because it goes in the direction opposite to enthusiasm.** The proband is a **35-year-old man, homozygous for two missense substitutions of the SDR domain**, whose mutants are **indistinguishable from the empty vector** on clonogenicity, viability, invasion, migration, xenograft, comet, γH2AX and an NHEJ reporter — and yet, verbatim: *"the cancer patient harboring germline homozygous P252A and P282A variants **did not suffer from WWOX-related nervous system disease**."* The authors' reading is the one to adopt: *"However, WWOX and WWOX mutants **may have some residual protein function to maintain the development of the neurological system**."* **«Dead in the oncological assays» ≠ «neurologically null».** Any inference linking the loss of function measured in a tumour assay to the expected neurological severity **must be stopped here**.
  - ⚠️ **Declared distance, and it must not be covered over:** the placement of the two residues in the SDR span was **the reader's arithmetic** with respect to the **body text** — but **not** with respect to the paper: Figure 1D, inspected on 2026-10-03, declares the **SDR domain 125–262** and places **P282A outside** it, so only P252A is a missense of the SDR domain — `SDR`, `ADH` and `short-chain` appear **zero times** in the body. The paper never names the domain. Moreover **only `P252A` is the degraded allele**; `P282A` loses function **without a stability defect** and is the cleanest case — ⚠️ **made precise 2026-10-04 (`CC-20261004W12-C-SDR-ABUNDANCE-01`, intake wave 12 Scientist C, figure surface read panel by panel, receipt `FTR-20261004-41124647-03`), with two corrections imposed by a blind locator audit the same day: «without a stability defect» holds for the DECAY RATE, which is what a cycloheximide chase measures** (Fig. 4B: `P282A` is `ns` against WT at all five time points, whereas `P252A` falls to about 0.3 of its own time zero with `*`, `**`, `***`, `**`, `*`; the comparator of the asterisks is declared neither in the panel nor in the legend). 🔴 **Correction 1 — steady-state abundance IS quantified by this paper, and not where one looked for it:** not in Fig. 2A, which carries no densitometry, but in the **vehicle arms of Fig. 4C–F**, where four graphs report the relative WWOX protein level for the three genotypes on a common scale (densitometry over GAPDH, n = 3, mean ± SEM) with unequal baselines: `P252A` at about **0.14–0.37×** WT and `P282A` at about **0.62–0.88×** WT in CAL-62. The paper **does not statistically test** those between-genotype differences (the `ns` comparisons of 4C–F are within genotype, vehicle against drug) and **does not measure them at all in BCPAP**. So abundance is not *unmeasured*: it is measured once, in a single line, buried in the vehicle arms of a figure on lysosomal inhibitors, and never compared between alleles. 🔵 In Fig. 4A the relative mRNA of the transgene is about **72 (WT), 78 (P252A), 109 (P282A)** in CAL-62, that is, `P282A` carries about **1.5× the WT transcript** — an excess that the authors **do not test** (the three `****` are all against the empty vector). And with that extra transcript its band in Fig. 2A **reverses direction between the two lines**: on the auditor's independent densitometry `P282A` is about **1.30× WT in CAL-62** (the densest band of the blot) and about **0.72× WT in BCPAP**, on a uniform GAPDH row (CV 3.8 % and 4.3 %) — with the strong bands **saturated to black**, so those ratios are floors and the ordering is safe while the figures are indicative. Consequently the functional nulls of Fig. 2B–F (clonogenicity, invasion, migration: both mutants `ns` against empty vector in the two lines, three brackets per graph legible only at high magnification) are comparisons between lines **matched neither for transcript nor for protein**: «the cleanest case» remains the better of the two, but the cleanliness is relative. 🔴 **The supplement that carries the POLE4 argument is a presence-only list:** Supplementary Table 6 (sheet `list`), read cell by cell and re-verified by the audit, has **261 rows** in which **all three control columns report `Lost Detection`** and the only numeric column is `CAL-62_WT_Anti-Flag`; **no replicate, no fold change, no p and no FDR for any single interaction**, and `WWOX` is not a row. `POLE4` is **rank 52 of 261** (1937463.375). ⚠️ **Correction 2, on the scope of that «no statistics»:** the second workbook of the package (Supplementary Table 7, sheets `GO` and `KEGG`) **does carry** `pvalue`, `p.adjust` and `qvalue` — but they are **downstream enrichment** statistics of the already selected list, which give neither replication nor significance to any single protein–WWOX interaction. 🔴 And `HSPA8` «absent from the list» must be read for what it is: **HSPA8 is HSC70**, which the article names fourteen times and for which Fig. 4I reports a co-IP with `WWOX P252A` — so the absence is a **tension internal to the paper** (the central chaperone of its own mechanism does not come out of its own pull-down), **not** proof that nobody looked for it; `LAMP2`, `POLE3`, `POLD2` and `TP53` are instead simply absent. 🔵 **A side datum, recorded where it is needed:** `DVL2` **is** in the list (rank 190 of 261, intensity 375599.84375) and the string `DVL2` appears **zero** times in the article text, so it is a list item **never examined by the authors** — it touches the WWOX–DVL axis without measuring it: a single IP, overexpressed WWOX-Flag, no replicate, no statistics, no localisation or signalling readout. 🔴 **And the question this entry asks — oxidoreductase activity — this paper does not answer at all:** `oxidoreductase` appears **once** (the expansion of the gene name in the Introduction), `SDR`, `enzyme`, `catalytic`, `dehydrogenase` and `short-chain` **zero**, and none of the seventeen declared methods is an enzymatic assay. ⚠️ A single boundary caveat: the paper is **not** silent on the catalytic territory — its Discussion reports an **in silico** structural analysis indicating an enlargement of the substrate-binding pockets in both mutants. It is not an assay and changes nothing about the loss of function, which remains **phenotypic** and not catalytic. No transfer to Q230P: `P252A` is not `Q230P` and an SDR missense is not an acceptor-site allele. For `P252A` **abundance and function are confounded and never separated**: the paper itself explains the loss of the co-IP with POLE4 as *"likely due to the **low abundance** of the unstable"* mutant, and then asserts causality with *"directly correlated"*.
  - 🔴 **Do not cite this paper for any WOREE / SCAR12 / seizure endpoint:** `seizure` appears **zero times** (word in roman type). Clinical genetics on **n = 1**; all the functional work is engineered overexpression in CAL-62, BCPAP and HEK293T plus xenografts in nude mouse; no knock-in, no patient-derived line. `blind` and `random`: **zero** (in roman type, informative); n = 3, mean ± SEM, repeated two-tailed t-tests without correction.
  - ✅ **What this entry gains, in one sentence:** the diagnostic question to put to the missense allele of the reference genotype sharpens from *«how much protein and how much activity?»* to **«is the protein present at normal abundance, or is it degraded despite a normal mRNA — and if so, by which pathway?»** These are **two different molecular diseases with different intervention points**, and it is now known that the second is real for an SDR missense substitution of WWOX. **The experiment above is to be extended with a lysosomal inhibitor arm and a pulse-chase**, not rewritten.
  - 🟢 **Append-only correction, 2026-09-27 (`BATCH_20260927_001`, `CC-20260922-HYP08-LYSOSOMAL-ARM-01`):** to the lysosomal-blockade arm **bafilomycin A1 must be added**, in parallel with chloroquine 40 µM/24 h and NH₄Cl 250 µM/24 h and not in their place. **A chloroquine/NH₄Cl negative does not close the lysosomal branch; only a Baf negative closes it.** Precedent: Schultz 2018 (`PMID 30202070`, receipt `FTR-20260922-30202070-01`, `partial_fulltext_read` — panels not seen) on endogenous protein in named patient primary fibroblasts (`GM08399`, `GM18453` and three compound heterozygotes, NIGMS/Coriell), where Baf was positive and chloroquine was not. **Scope of the transfer: reagent sensitivity only** — no NPC1 ER-phagy/ERAD biology is imported, and the exposure is one-directional (a chloroquine positive remains informative).
  - 🟢 **Correction 2026-11-25 (ADV-276 step 2, SCI reading of PMID 30202070 with one blind second reading, wording applied by IT; supersedes the phrases «documented false negative in the very cell type» and «a chloroquine/NH₄Cl negative does not close the lysosomal branch» above as findings of this paper).** Schultz 2018 (PMID 30202070), human primary NPC1 fibroblasts: in the I1061T/I1061T line alone, chloroquine at 10 µM for 24 h raised NPC1 about 1.3-fold, not significant (three independent experiments), while bafilomycin A1 at 100 nM in the same blot raised it about 3.2-fold (Supplementary Figure 1b). Bafilomycin was positive in all five patient lines (Figure 1a, 1d; Supplementary Figure 1d). Chloroquine at 40 µM and NH₄Cl were not tested, so the paper does not show that this arm as specified would give a false negative. Bafilomycin A1 stays in the arm; apply it for at least 20 h (Figure 1c: no significant rise at 8 h or 16 h). If «only a bafilomycin negative closes the branch» is kept as a design rule, it is the laboratory's inference from the stronger pharmacological block, not a result of this paper.
  - ⚠️ **Qualification of the enzymatic arm — 2026-10-04 (`BATCH_20261004_005`, `CC-20261004W11-A-SDRCLUSTER-01`, intake wave 11; source PMID 40336300, receipt `FTR-20261004-40336300-01`, [[paper_registry_current#CORPUS-STUB-182]]; **WWOX occurs zero times in that source** and nothing about WWOX is imported from it).** This lead proposes an **oxidoreductase activity assay** on donor-derived fibroblasts as the secondary readout beside protein quantity. An orthogonal 17-beta-HSD paper now bounds what such an assay can mean, on three measured points about that enzyme family (blind locator audit 2026-10-04, 7 triples, 7/7 SUPPORTED). **(i) Substrate acceptance turns on single residues:** human and primate HSD17B12 carry a bulky phenylalanine at position 234 that prevents C19-steroid entry into the active site while the mouse leucine does not, and the paper proves it **causally** by introducing L234F — in transfected HEK-293T cells and in a homozygous mouse line. So WWOX's membership of the SDR / 17-beta-HSD family **predicts no substrate**, and the regiochemistry the corpus carries for WWOX remains **predicted, not measured**. **(ii) A substrate negative in this family is condition-dependent:** two published studies concluding that mouse HSD17B7 cannot convert androstenedione to testosterone were overturned here, the authors attributing the earlier negatives — hedged, as *«may have influenced the observed outcomes»* — to lower substrate concentration and shorter incubation. ⚠️ That overturn is **species-restricted and cell-based**: it is the mouse enzyme, not the human one, in transfected HEK-293T cells. **(iii) The assay floor is not zero:** non-transfected and eGFP-control cells produced testosterone from androstenedione, which the authors read as *«some endogenous hydroxysteroid dehydrogenase activity»* — low against a greater-than-15-fold specific signal, but **not zero**, so an activity measured in a whole cell or a crude extract carries that floor unless a catalytically dead control subtracts it. Two boundaries on the transfer itself: the family's multifunctionality is **cited from prior literature**, not measured here, and the closing statement that *«human orthologs have lost this plasticity»* is explicitly **hypothesis-level**. The paper reports **no kinetic constant of any kind** (no Km, kcat, Kd or Vmax). **Consequence for the experiment written above:** the oxidoreductase arm is **not executable as written**. Before it is run it needs (a) a named substrate and cofactor with stated concentration and incubation, (b) a **catalytically dead WWOX control** (the YxxxK catalytic motif is the obvious target), and (c) a substrate titration rather than one condition. Until those exist, **protein quantity and stability remain the primary readout and the enzymatic arm stays a hypothesis-grade readout, not a biomarker**: per `LEGEND_CORE` §13 a direct enzymatic-activity readout of WWOX would be Tier 1 **if it measured WWOX**, and an assay that cannot separate WWOX activity from an endogenous floor does not yet measure the functional state of the gene and must never be described as validated.

### DL-BIO-002 — Transcript/protein of the acceptor-site allele, nominated by the exon 9 skipping prediction (SpliceAI/Pangolin)
- **Status**: in-silico done (wet open) · **Tag**: IPOTESI · **What is measured**: WWOX transcript of the acceptor-site allele (RT-PCR/RNA-seq on fibroblasts, possibly + NMD inhibitor) + resulting protein · **Matrix**: donor-derived fibroblasts/LCL · **Closeness**: maximum (WWOX) → **Tier 1/2**
- **Fonte**: the public variant record ("exon 9 deletion highly likely") × splicing predictors — **EXECUTED 2026-07-04** (Ensembl VEP GRCh38 + SpliceAI + MaxEntScan, chr16:79211606 A>G; vedi *inbox entry INBOX-005 (private quarantine log)*): **SpliceAI acceptor-loss DS_AL 0.96** (a −2 nt, high-confidence) + **cryptic acceptor-gain DS_AG 0.64** (a +8 nt); **MaxEntScan 7.28→-0.67 (Δ-7.95)**; consequence = splice_acceptor_variant. ClinVar = VUS.
- **ABC map**: A=WWOX-LoF · B=alterazione sito accettore introne 8 → skipping esone 9 predetto · C=readout = trascritto aberrante/NMD misurabile
- **Statement causale**: `c.1057-2A>G —disrupts→ exon9_acceptor`; (predetto) `→ exon9_skipping`; (predetto) `→ frameshift/PTC → NMD or truncated_protein` · **Belief**: **HIGH on the acceptor disruption** (SpliceAI DS_AL 0.96 + MaxEntScan Δ-7.95, 2 orthogonal methods); **medium on the outcome** = aberrant splicing towards frameshift/PTC (exon 9 skipping and/or cryptic site +8, DS_AG 0.64) → NMD/truncated. It remains in-silico; DATO = RT-PCR wet
- **Reasoning chain**: AlphaFold is **of no use** here (it is splicing, not missense) → the right lens is SpliceAI/Pangolin (see heuristic H-003). If exon 9 (itself also part of the SDR region) is skipped, the acceptor-site allele is likely a functional null (NMD) or truncated. The wet readout — allele-specific RT-PCR ± NMD blockade — *actually measures* what that allele produces, a datum not deducible in silico.
- **Evidenza**: supports=canonical ±2 acceptor site (high probability of disruption), gnomAD MAF 0, ClinVar · refutes=the outcome (skipping vs intron retention vs cryptic site) cannot be predicted with certainty, as the report itself says · neutral=no donor-derived RNA data
- **Proposed experiment**: SpliceAI/Pangolin score → then RT-PCR on RNA from donor-derived fibroblasts ± emetine/cycloheximide (NMD). Readout: exon 9 skipping band / reduction of the acceptor-site allele transcript. **Feasible for the reference genotype.**
- 🔵 **Append-only, 2026-09-27 (`BATCH_20260927_004`, `CC-20260922-SPLICE-ARM-01` OP 3).** The causal statement `→ frameshift/PTC → NMD or truncated_protein` has **both branches excluded** for the surviving outcome: `→ accettore criptico c.1063 → p.Gln353_Gln354del in-frame → nessun PTC → nessun NMD` **(PREDICTED, never measured)**. Derivation: ClinVar coordinates + reference bases; the private `DP_AG` is **no longer load-bearing**; residual falsifier: an RNA measurement of the allele. The experiment named by this entry **does not change, but its resolution does**: the aberrant product is **6 nt SHORTER**, 2.2% of a ~271 nt amplicon ⇒ **denaturing capillary electrophoresis/GeneScan with a 6 nt sizing standard, not agarose and not native PAGE**, Sanger on every band including the apparently normal one, plus a reaction anchored in intron 8 and 3' RACE (a retention species **does not have exon 9**, and its absence would be read as confirmation of the cryptic outcome if the anchor is not there).
- 🟢 **Append-only, 2026-10-04 (intake wave 7, `CC-20261004W7-B-SPLICE-MEASURED-01`).** **Measured alternative matrix:** [[paper_registry_current#PAPER 206]] (PMID 42248868) measured, in a clinical assay of **targeted RNA-seq on EDTA blood**, the outcome of a WWOX **intron 8 donor** allele (`c.1056+5G>C`): *, VUS → LP. ⚠️ **Integrator's amendment (blind audit, two independent reviewers):** the source **numbers neither exon nor intron** — WWOX appears in it twice, both within a single row of Table 2. Placing `c.1056+5` in **intron 8** is a derivation of this repository from the WWOX exon map (`analysis/splice_allele_rna_evidence_20260922.md`), labelled `INFERENZA`, not a quotation. It remains that this is the first **measured** WWOX splicing outcome in this corpus and that the WWOX junction is readable in blood: *«Genes in this cohort with TPM values greater than 0.5 TPM were able to be reliably studied»* — ⚠️ stated **for this cohort**, whereas the threshold the source gives as uninformative is **TPM < 0.1** and the authors declare that *«there is not a defined criteria for the minimum TPM needed for analysis»*; no WWOX TPM is printed. A junction-level reading resolves a 6 nt shift without electrophoresis (INFERENZA). **Limits:** different position (donor +5, not acceptor −2); no read fraction, no junction, no NMD; *«Functional validation studies were also not performed for the reclassified variants»* — ⚠️ stated by the source **for the reclassified variants**, not as a general absence of functional work. 🔴 It says nothing about the acceptor allele of the reference genotype. It does not replace RT-PCR ± NMD inhibitor on cells, but offers a less invasive first step towards it. `PREMISE: DATO + INFERENZA`.
- 🟢 **Append-only, 2026-10-04 (intake wave 8, `CC-20261004W8-A-MEASURED-01`, `BATCH_20261004_002`). A second WWOX RNA assay measured in blood.** [[paper_registry_current#PAPER 217]] (PMID 36926521) amplified the exon 4-6 region of WWOX from PAXgene blood RNA and, by amplicon sequencing, showed **exon 5 skipping** caused by a structural allele (inversion of exon 5): expected product 293 bp as a strong band, mutated product 186 bp weak, **without quantification**. It confirms that **a WWOX junction is readable by PCR on blood RNA** — the transferable point. ⚠️ **Integrator's amendment (blind audit), three measured limits.** (a) The source writes *«An PCR analysis of WWOX transcript»* and **never** «RT-PCR»: the term is ours. (b) 🔴 The short product is **also present in an unaffected first-degree relative** of the proband, not only in the proband (the source names the degree of kinship; here only the fact that this is an unaffected carrier is reported, because the parental side does not belong in a record on the reference genotype). It follows that the assay measures the **presence of an alternative junction**, not severity: it is a qualitative read-out and **not** a severity marker. (c) The allele is **structural**, not acceptor-site: no skipping fraction, no NMD, no declared frame, and **nothing transfers to the acceptor allele of the reference genotype**. `PREMISE: DATO` (the gel and the amplicon) + `PREMISE: INFERENZA` (readability as an endpoint).
- **Transfer rationale**: direct · **Novelty**: new · **Disease relevance**: criterion 1+3 · **Interconnections**: [[discovery_ledger_current#DL-BIO-001 — WWOX level + oxidoreductase activity in donor-derived fibroblasts, nominated by the predicted destabilization of the SDR missense allele (AlphaFold3/AlphaMissense)|DL-BIO-001]] (together = biallelic state), [[discovery_ledger_current#DL-MECH-005 — Biallelic convergence on the SDR/oxidoreductase domain: the metabolic axis (P5) is mechanistically central for the reference genotype *in particular*|DL-MECH-005]]

### DL-BIO-010 — Scotopic ERG (b-wave amplitude + implicit time) as a translatable functional endpoint — with a caveat that changes its interpretation

- **Status:** `open-lead` · **Tag:** ESPANSIONE — endpoint seed, not a WWOX biomarker
- **Fonte:** Saadane et al. 2021, PMID 34214506, Figura 8 (letta da immagine).
- **DATO:** 2 months of diabetes reduce the scotopic b-wave and lengthen the implicit time; deletion of `Capn1` prevents both (n = 10–14 eyes).
- **🔴 The detail the authors do not comment on:** the **a-wave — the component generated by the photoreceptors — is unchanged**. Only the post-photoreceptoral b-wave moves. The thesis of the work is a photoreceptor-driven pathology; its electrophysiology places the deficit downstream. An ERG endpoint **must specify which component**, or it measures something else.
- **Why it matters:** the ERG is non-invasive, standardised, already used in humans, and WWOX-related disorders have visual involvement. It is Tier 3 (distal clinical endpoint), **not** a gene-linked biomarker: it does not measure WWOX.
- **Belief:** medium on the observation; null on any validity in a WWOX context, never tested.
- **REVIVAL_TRIGGER:** ERG in a WWOX-deficient model with a-wave/b-wave separation; or ERG data in a human WWOX cohort.
- **Interconnections:** [[discovery_ledger_current#DL-MECH-061 — Ca²⁺→calpain as a regulator of WWOX ABUNDANCE in an excitable neuron (NOT as a degradation pathway)|DL-MECH-061]].

**Process reflection:** an endpoint that «works» must be read on the right component. Here the rescue is real and the declared target is wrong: adopting it without reading Figure 8 would have imported the error.

## MOL — lead molecola / terapia

### DL-MOL-001 — NMDAR antagonism as a rescue lever for WWOX-loss bursting
- **Status**: **maturing** (salito da open dopo assembly 2026-06-28: convergenza GRIN2A + piattaforma organoidi pronta) · **Tag**: IPOTESI · **Composto/target**: NMDAR (target) — candidato approvato: **memantina**; tool: MK-801/APV · **Pathway toccato**: network-state hyperexcitability (cross-pathway)
- **Fonte**: the *contrast* between Riccardi 2026 (PMID 42190144, abstract) and the Breton 2021 CLAIM already in the registry
- **ABC map**: A=WWOX-loss/hyper-excitable network of the reference genotype · B=spontaneous NMDAR-dependent bursting (Breton) · C=NMDAR antagonist
- **Statement causale**: `WWOX(loss) —produces→ bursting_neocorticale`; `bursting —depends_on→ NMDAR_activity`; (inferred) `NMDAR_antagonist —decreases→ bursting` · **Belief**: **medium-high** (raised in assembly: Breton model + GRIN2A human-genetics + organoid platform that makes the test feasible = 3 independent converging sources)
- **Reasoning chain**: Breton shows that the bursting from Wwox-loss *depends on NMDAR and gap junctions* (CLAIM in the registry, source papers 210) → if the dependence is causal, blocking NMDAR should reduce the bursting. Riccardi does not study WWOX at this level, but places **GRIN2A** (NMDAR subunit) among the genes that cause the same burst-suppression phenotype → human genetic corroboration of the NMDAR node (see MECH-002). Tag IPOTESI because never tested in a WWOX model nor in the reference genotype.
- **Evidenza**: supports=NMDAR dependence demonstrated (Breton) + GRIN2A in the BS cohort (Riccardi) · refutes=memantine in paediatric DEE has modest efficacy and a narrow window; chronic NMDAR block carries neurodevelopmental risks · neutral=any datum in a WWOX model is missing
- **Proposed experiment**: in WWOX-null neurons/organoids (Breton/Repudi model) measure whether memantine or MK-801 reduce the frequency/amplitude of spontaneous bursting (MEA) and the phase-amplitude coupling. Expected readout: dose-dependent ↓ bursting. Feasible for the reference genotype only as a rationale, not as an intervention.
- **Transfer rationale to WWOX**: high at the mechanistic level (same phenotype, same dependence), low at the clinical level until validated · **Novelty**: new as a *WWOX-specific therapeutic lead* (the NMDAR dependence is known; the repurposing inference is not) · **Disease relevance**: criterion 2+3 · **Interconnections**: [[discovery_ledger_current#DL-MECH-002 — GRIN2A in the BS cohort: human-genetics corroboration of the NMDAR node|DL-MECH-002]] (strengthens), [[discovery_ledger_current#DL-MOL-002 — Gap-junction (connexin) modulation as a co-lever for bursting|DL-MOL-002]] (co-mechanism)
- 🔵 **UPDATE 2026-10-29 (`BATCH_20261019_027`, `CC-20261029-INTEGRATOR-IT6-REGISTRIES-01`; IT6 P9 and P11; EXPLORATORY; the Status `maturing`, the Belief, the Causal statement and the proposed experiment are not edited).** The 'NMDAR dependence demonstrated' in Evidenza supports only that the bursting NEEDS NMDAR activity: d-APV (50 uM) is a competitive antagonist that eliminated the bursting (51 bursts, 5 slices, 3 animals; no test on that arm; a competitive block is surmountable by the glutamate transient of a burst), and the dependence is not shown to be a raised NMDAR function. Three readings fit it and are not ranked: NMDAR gain; permissive necessity in a network whose pyramidal neurons rest about 5.6 mV more depolarised and whose spontaneous inhibitory current amplitude is about half; an AMPAR-led drive. The inferred arrow `NMDAR_antagonist —decreases→ bursting` is expected from an AMPAR antagonist too (AMPAR depolarisation relieves the magnesium block), so a drug effect on bursting does not discriminate. The class comparison (memantine, a GluN2B negative allosteric modulator, perampanel, competitive and glycine-site agents) is in card `F04_nmdar_intervention_class`, which supersedes the discriminator that card F01 pre-registered (memantine against perampanel; F01 is kept as the record of 2026-10-27): the discriminating measurement is the isolated NMDAR current under voltage control (E1), not a drug arm. In this preparation a pore blocker is a poor first discriminator (incubation solution 1.3 mM Mg2+, recording bath not stated, a GluN2D-containing interneuron effect would raise bursting). Extracellular magnesium as the physiological gate is carried separately as `HYP-20261029-01`. No receptor-level measurement exists in any Wwox system. Sources: `drug_repurposing/nmdar_pharmacology_it6_p9_20261029/README.md`, `drug_repurposing/supplement_diet_it6_p11_20261029/README.md`; independently verified. Not medical advice; no dose.

### DL-MOL-002 — Gap-junction (connexin) modulation as a co-lever for bursting
- **Status**: open · **Tag**: ESPANSIONE · **Composto/target**: gap junction / connexine — candidati: carbenoxolone, chinina, mefloquina · **Pathway**: network-state
- **Fonte**: CLAIM Breton 2021 (gap-junction-dipendenza); Riccardi non lo tocca
- **ABC map**: A=WWOX-loss · B=bursting gap-junction-dipendente · C=gap-junction blocker
- **Statement causale**: `bursting —depends_on→ gap_junction`; (inferito) `gap_junction_blocker —decreases→ bursting` · **Belief**: basso
- **Reasoning chain**: same logic as MOL-001 on the second mechanism declared by Breton. Tag ESPANSIONE because the available gap-junction blockers are poorly specific and have poor paediatric CNS tolerability → a conceptual rather than clinical lever.
- **Evidenza**: supports=gap-junction dependence (Breton) · refutes=no safe/selective gap-junction blocker for chronic paediatric use · neutral=no direct WWOX datum
- **Proposed experiment**: stesso assay MEA su WWOX-null + carbenoxolone (controllo meccanicistico, non traslazionale). Readout: ↓ sincronia/bursting.
- **Novelty**: new as a WWOX lead · **Disease relevance**: criterion 2 · **Interconnections**: [[discovery_ledger_current#DL-MOL-001 — NMDAR antagonism as a rescue lever for WWOX-loss bursting|DL-MOL-001]]

### DL-MOL-003 — Wnt axis: direction RESOLVED (WWOX-loss → HYPER-activation) → lever = Wnt INHIBITION; ⚠️ lithium CONTRAINDICATED by the mechanism
- **Status**: open · **Tag**: IPOTESI · **Composto/target**: Wnt/β-catenin pathway — candidate (correct direction) = **Wnt inhibitor** (tankyrase-i e.g. XAV939; or restoration of WWOX function). ❌ **NOT lithium/GSK3β-i** (it would push in the wrong direction) · **Pathway**: Wnt / prenatal structure (P3/P4)
- **Fonte**: Repudi & Aqeilan 2021 (PMID 34268881, organoidi WOREE: difetto Wnt) **+ direzione fissata da** Bouteille 2009 (PMID 19465938, DOI 10.1038/onc.2009.120), Li 2012 (PMID 23030478, DOI 10.1111/j.1600-0463.2012.02947.x), Celebi 2020 (PMID 32368285, DOI 10.7150/jca.40840)
- **ABC map**: A=WWOX-loss of the reference genotype · B=**Wnt/β-catenin hyper-activation** (WWOX normally sequesters DVL2 in the cytoplasm → without WWOX, DVL/β-catenin enter the nucleus) · C=Wnt inhibitor
- **Statement causale**: `WWOX —sequesters→ DVL2_cytoplasm —inhibits→ Wnt/βcat`; therefore `WWOX(loss) —activates→ Wnt/βcat`; (inferred) `Wnt_inhibitor —may_correct→ iperattivazione` · **Belief**: medium (multi-source direction DATO **but in a cancer context**; to be confirmed in the developing neuron)
- **Reasoning chain**: valuable reversal — I had nominated lithium (GSK3β-i), but lithium **stabilises β-catenin → activates Wnt**, that is, it would worsen a hyper-activation. Three independent studies give the direction: WWOX inhibits Wnt via DVL2 sequestration; its loss hyper-activates. The direction gate (rule C) avoided a harmful candidate. **It remains IPOTESI** because of a ⚠️ context conflict: hyper-activation is demonstrated in cancer; in the developing neuron Wnt has timing-dependent roles and the organoid abstract says only "impairment" without a direction → to be verified (NS-012 done partial, organoid full text needed).
- **Evidenza**: supports=DVL2-sequestration mechanism + multi-source hyper-activation (Bouteille/Li/Celebi) · refutes=everything in an oncological, not neurodevelopmental, context; prenatal window; systemic Wnt inhibitors toxic (intestinal/bone turnover) · neutral=direction in the neuron not confirmed
- **Evidence boundary (2026-10-03, `CC-20261003W6-A-WNT-01`, intake wave 6 Scientist A):** (1) none of the three primaries that fix the direction (Bouteille 2009 PMID 19465938 = `FT-180`; Li 2012 PMID 23030478; Celebi 2020 PMID 32368285 = `CORPUS-STUB-132`) has been read at full text in LEGEND, so 'three independent studies' is an abstract-level statement; (2) two 2025 sources met in wave 6 restate the WWOX-Dvl link only by citing two of those same primaries (PMID 40377402 cites Bouteille; PMID 40524961 cites Celebi) and add no independent support and no neural measurement; (3) PMID 40524961 measures, in HEK293T, DVL2 moving to the nucleus while a canonical TCF/LEF reporter is **inhibited** (Fig. S6E; authors: nuclear DVL acting 'in a β-catenin independent manner'), so the step 'DVL2 in the nucleus → Wnt/β-catenin hyper-activation' in the ABC map is not automatic and must be measured, not inferred. No neural, organoid or patient datum on canonical Wnt activity in WWOX loss is cited by any of these sources. Status unchanged (IPOTESI); Belief should not be raised on the strength of the 2025 citations. 🔵 **Addition 2026-10-04 (`CC-20261004W12-C-WNT-DIRECTION-01`, intake wave 12 Scientist C, re-read of PMID 34268881 at receipt `FTR-20261004-34268881-07`, with the counts widened by an independent blind locator audit the same day): that datum now exists, and it is this paper's own deposited tables rather than a citation.** Read cell-wise from the two Expanded-View differential-expression tables, the Wnt-pathway genes present in the lists are **predominantly up**: on a broad pathway set the audit measured **24 up against 5 down**, and the β-catenin/TCF transcriptional targets are **all** on the up side — `SP5` log2FC 6.77 (padj 8.84e-5), `APCDD1` 1.45 (8.62e-4), `NKD1` 1.23 (4.56e-4), `TCF7L2` 1.04 (5.59e-4), `LEF1` 1.00 (1.22e-2), `AXIN2` 0.79 (1.26e-2), `TNFRSF19` 0.64 (1.94e-2) — alongside `CTNNB1` itself 0.56 (1.58e-2) and the ligands `WNT8B` 3.17, `RSPO1` 2.12, `WNT5A` 2.00, `RSPO3` 1.55, `WNT2B` 1.26 and `FZD1` 0.50; the downregulated entries are `DACT2` −2.72 (2.29e-15), `FZD2` −0.51, `WNT5B` −0.41, `CSNK1G3` and `DVL1`. ⚠️ **Five limits travel with it and none is removable from this source:** (1) transcript only — no TCF/LEF reporter and no nuclear-versus-cytosolic β-catenin ratio, so the pathway's **output** is measured and its activation **step** is not; (2) the lists are **raw-P** sets (`pvalue` < 0.01 with fold change > 1.2; the padj maxima are 0.0684 and **370 of the 2,267 rows sit above padj 0.05**, `RSPO1` and `FZD1` among them), so the direction rests on the targets whose padj is below about 1.3e-2, not on list membership; (3) **absence from a list is not absence of expression**, and the article's own text names `WNT1`, `WNT3` and `WNT3A` as upregulated although none of the three is in either deposited list — so the deposited tables are not the whole of what that paper reports; (4) bulk RNA-seq of **2 WT versus 4 KO** organoids with declared regionalisation and maturation defects, which does not separate a cell-intrinsic pathway change from a change in cellular composition; (5) a **constitutive null** in an engineered human line — it models no missense and no splice allele, and nothing here transfers to P47T, Q230P, G372R, A141T, P252A or to an acceptor allele. 🔵 **What the addition does NOT change:** the step `DVL2 nel nucleo → iper-attivazione Wnt/β-catenin` of the ABC map stays un-measured, the therapeutic inference (`Wnt_inhibitor —may_correct→`) stays `IPOTESI` with its prenatal-window and systemic-toxicity counter-evidence intact, and the direction remains unmeasured in any **patient-derived** neural system, since the two patient-derived organoid lines of that paper are not the ones in the RNA-seq comparison. **Not medical advice.** 🔴 **The HEK293T counter-datum, read panel by panel and then CORRECTED by a blind audit (2026-10-04, same candidate, receipt `FTR-20261004-40524961-02`): the dissociation that paper allows is weaker than it had been written, and depends on the chosen panel.** In Figure S6E the TCF/LEF response **with** conditioned medium is about 127 (FBS), 67 (LPDS), 55 (LPDS+vehicle), **13 (LPDS+AY9944)**, 18 (+Simvastatin), 21 (+U18666A), with the bars without conditioned medium between about **2.4 and 7.7**; the vehicle/AY9944 ratio is about **4.1** (not 4.6), readable to about ±0.7 units per bar. 🔴 **But AY9944 is not the condition with the most nuclear DVL2 in that paper:** in the only panel that ranks nuclear DVL2 across all six conditions (fractionation, Fig. 5E) the maximum is **U18666A** (about 1.11, `****`) and AY9944 stands at about 0.75 (`**`) — and U18666A carries the **highest** canonical response of the three inhibitors, not the lowest. The relation «more nuclear DVL2 → lower canonical response» holds **only** on the image panels 5G/5H, which omit U18666A and Atorvastatin, and **reverses** on the fractionation. What remains measured, and suffices for this entry, is that **three cholesterol-synthesis inhibitors increase nuclear DVL2 and together lower the TCF/LEF response**, that is, nuclear DVL2 and canonical activation **do not move in the same direction** in that system; panel S6E **draws no significance marker** and its legend (N = 3 biological replicates × 3 technical, mean ± SEM) **names no test**. ⚠️ And the nuclear route measured there is **sterol-sensitive and associated with the PDZ and FoxK2** — not *demonstrated* to depend on both: in the paper there is **no knockdown, siRNA, shRNA or mutant** of FoxK2 or of the PDZ, the necessity is inferred from co-IP plus **one** small-molecule inhibitor plus cited literature, the three residue sets of the structural figure are **disjoint and predicted** (docking), and the `****` of the rescue panel is computed on **cells** (N > 50 from 2 experiments), not on independent experiments. It is therefore a route **different** from WWOX silencing and the dissociation is **not transferred** to WWOX. In that paper WWOX appears **once in the body** (a Discussion sentence relaying a third-party result on a head-and-neck tumour) plus its bibliography entry, and **no measurement of WWOX exists**: an **earned null** for the gene.
- **Primary now read (2026-10-04, `CC-20261004W7-A-DVL-01`, intake wave 7 Scientist A):** Celebi 2020 (PMID 32368285), one of the three primaries named above, is read at full text (receipt `FTR-20261004-32368285-01`, dossier `research/fulltext_dossiers/PMID32368285.md`). It measures **no Wnt output at all** — no beta-catenin, no TCF/LEF reporter, no Wnt target gene — so it constrains the DVL localisation step only, and the ABC step B (`DVL nel nucleo → iper-attivazione Wnt/βcat`) remains inferred, not measured, in this source too. Three further limits of the source: the silencing was performed in HET-1A, a **non-cancer oesophageal squamous epithelial line**, never in a head-and-neck cancer line; the quantity is a cytoplasm/nucleus band-intensity ratio with no replicate count, dispersion or p value (Table 4 — ⚠️ integrator amendment, blind audit: that table holds **16** point ratios, four proteins × four conditions, and the silencing claim rests on the **8** values in its two siRNA columns), from a blot that is not shown (Figure 4 carries no siRNA lane and no nuclear-fraction purity marker); and in the 50 tumour/normal pairs the Wwox cytoplasm/nucleus ratio does not differ (2.8 vs 2.7, p = 0.822) while all three DVL mRNAs are significantly lower in tumour. Direction unchanged; `Belief` unchanged; what changes is that 'three independent studies' now means two unread cancer-cell primaries plus one read epithelial knockdown with no Wnt readout. The proposed experiment below is the one that would settle it.
- **Update 2026-11-17 (IT, at ADV's request after the retrieval probe; an update of this lead, not a new lead; no earlier line edited):** the evidence boundary above is read with a later held result, `research/drug_repurposing/gse156243/prediction_wnt_sign_20261025.md` (RESULT). Bulk-level direction in the knockout organoid libraries: **up**: four transcriptional Wnt readouts (AXIN2, LEF1, NKD1, APCDD1) 4 of 4 up, mean log2FC +1.12, and the wider seven (adding TCF7L2, WNT5A, CTNNB1) 7 of 7 up; 4 knockout against 2 wild-type libraries, one cell line, week 15; composition and maturation not separable. **Reproduced exactly on 2026-11-17** by running the held script with its fixed seed (`wnt_sign_permutation.py`, seed 20261025, 10,000 draws) on the held count matrix under `files/geo/GSE156243/`: 4 of 4, mean +1.117, p(up count) 0.0001, p(mean) 0.0058; seven 7 of 7, mean +1.153, p 0.0001 (the "22 canonical genes checked" figure is not printed by that script and was not re-derived). The cell-type-resolved direction remains **unmeasured**; the held result is a gene-set statistic over six libraries, not a test across libraries and not a rescue contrast. Status of this lead unchanged.
- **Proposed experiment**: in WOREE organoids (MECH-007) first measure the **nuclear β-catenin state** (is it hyper- or hypo-active?), then test a Wnt inhibitor (XAV939) vs CHIR99021 on the rescue of cortical layering. It determines the direction in the right context.
- **Transfer rationale**: medium · **Novelty**: new; the lithium→inhibitor reversal is the value · **Disease relevance**: criterion 1 (avoids a harmful intervention) +2 · **Interconnections**: [[discovery_ledger_current#DL-MECH-008 — The anti-Wnt function of WWOX is WW-scaffold (DVL2 sequestration), not enzymatic → potentially *spared* by the SDR variant of the reference genotype|DL-MECH-008]] (the Wnt function is WW-scaffold → relevance of the SDR variant of the reference genotype), [[discovery_ledger_current#DL-MECH-007 — WOREE organoid platform from patient iPSCs + rescue with ectopic WWOX (enables the ledger's experiments)|DL-MECH-007]], meta_prenatal_structure

### DL-MOL-004 — Upregulation of residual endogenous WWOX (dCas9-CRISPRa / small-molecule agonist) for the hypomorphic Q230P state
- **Status**: open · **Tag**: IPOTESI · **Composto/target**: WWOX locus/protein — tools: **dCas9-VPR/CRISPRa** on the WWOX promoter; small-molecule **WWOX-agonist** (toosendanin/TSN as a tool, not clinical) · **Pathway**: upstream of all (restores WWOX itself)
- **Fonte**: working model note (dCas9/CRISPRa for hypomorphic states) + Repudi/Aqeilan 2021 (rescue with ectopic WWOX = proof-of-concept) + Yang 2021 (PMID 34015398, DOI 10.1016/j.canlet.2021.05.010 — TSN "candidate agonist": abstract only, full text closed; the abstract does not report an increase in the WWOX level; hepatocellular carcinoma cells and in vivo models)
- **ABC map**: A=partial WWOX-LoF of the reference genotype · B=presence of a potentially *hypomorphic* Q230P allele (residual function if some protein survives) · C=raise the dose of functional WWOX (CRISPRa) or stabilise/activate its residue
- **Statement causale**: `ectopic/▲WWOX —rescues→ WOREE_phenotype` (DATO organoids); (inferred) `CRISPRa(WWOX) —may_raise→ residual_functional_WWOX` · **Belief**: medium (the rescue by WWOX is DATO; the in vivo CRISPRa feasibility in the CNS is the hypothetical part)
- **Reasoning chain**: unlike a null/null, Q230P **could** leave a fraction of functional protein (working model: "possible partial residual function") → a hypomorphic state is the ideal target for **raising the output** of the locus, a strategy different from gene replacement (useful if instead the protein is entirely absent). Which of the two depends again on BIO-001 (how much residual protein). ⚠️ TSN is an oncology research tool, not a paediatric drug: it serves only to prove that WWOX is "druggable" upwards.
- **Evidenza**: supports=ectopic rescue DATO (organoids) + TSN (abstract-level, full text closed; the abstract does not report an increase in the WWOX level; tumour cells) — not usable as support for up-modulation of the residual protein · refutes=CRISPRa delivery to the immature CNS unsolved; if Q230P→absent protein, there is nothing to upregulate (replacement is needed) · neutral=residual function of Q230P not quantified
- **Proposed experiment**: in donor-derived fibroblasts/iPSC, CRISPRa on the WWOX promoter → measure whether functional protein rises (links to BIO-001); in organoids, phenotypic rescue. Readout: ↑ stable WWOX protein + marker normalisation.
- **Transfer rationale**: high as a *strategy* (restores the cause, not a downstream effect) · **Novelty**: new as an explicit lead; links gene therapy (goal 7 pending) to the hypomorphic state of the reference genotype · **Disease relevance**: criterion 1 · **Interconnections**: [[discovery_ledger_current#DL-MECH-007 — WOREE organoid platform from patient iPSCs + rescue with ectopic WWOX (enables the ledger's experiments)|DL-MECH-007]], [[discovery_ledger_current#DL-BIO-001 — WWOX level + oxidoreductase activity in donor-derived fibroblasts, nominated by the predicted destabilization of the SDR missense allele (AlphaFold3/AlphaMissense)|DL-BIO-001]] (decides replacement vs upregulation), [[discovery_ledger_current#DL-MOL-005 — AAV9-hSynI-hWWOX-WPRE gene REPLACEMENT (ICV, neuron-specific): dose-dependent and durable rescue (P300) — genotype-agnostic → does NOT depend on the SDR alleles of the reference genotype|DL-MOL-005]] (alternative strategy: replacement vs upregulation)

### DL-MOL-005 — AAV9-hSynI-hWWOX-WPRE gene REPLACEMENT (ICV, neuron-specific): dose-dependent and durable rescue (P300) — genotype-agnostic → does NOT depend on the SDR alleles of the reference genotype
- **Status**: **maturing** · **Tag**: DATO (efficacy in the Wwox-null mouse model) + INFERENZA (translation to the reference genotype) · **Composto/target**: AAV9 with hWWOX cDNA under the neuronal **human Synapsin-I** promoter + **WPRE** element; via ICV · **Pathway**: upstream of all (restores full-length WWOX)
- **Fonte**: **Obeid, Aqeilan et al. 2026, Mol Ther Adv vol 34** — supplemental S1–S8 (attachment) + main; proof-of-concept predecessor Repudi & Aqeilan 2021, EMBO Mol Med (PMID 34747138, [DOI](https://doi.org/10.15252/emmm.202114599)). Already in the registry as [[paper_registry_current#PAPER 011]] + [[claim_registry_current#CLAIM 011]]
- **ABC map**: A=WWOX-LoF of the reference genotype · B=absence of functional WWOX protein in neurons · C=**exogenous delivery of full-length WWOX** (completely bypasses the two SDR variants of the reference genotype)
- **Statement causale**: `AAV9-SynI-hWWOX-WPRE —restores→ neuronal_WWOX_protein` (DATO, WB dose-dep. S3/S5); `neuronal_WWOX —rescues→ survival + seizures + myelination + gliosis + glucose + ataxia + fertility` (DATO S2/S4/S7/S8); `rescue —is→ dose-dependent (HD 2.63e11 > LD 1.23e11) & durable (fino a P300)` (DATO S4/S5) · **Belief**: **high** for efficacy in the murine null (organoids + in vivo + dose + duration + window = multi-level convergence); **medium** for the reference genotype (caveat below)
- **Reasoning chain**: the key discovery point for the reference genotype is that **gene replacement is genotype-agnostic** — it delivers a healthy copy of WWOX, so it **does not care** that the reference genotype carries Q230P + exon 9 skipping on the SDR domain. This **decouples** it from variant-specific readouts (unlike MOL-004/CRISPRa and any chaperone, which require residual protein to upregulate/stabilise → depend on BIO-001). It is the reason why replacement is robust *regardless* of the hypomorphic state. The neuron-specific (SynI) rescue of **non-cell-autonomous** (myelin, gliosis) and **systemic** (glucose) phenotypes shows that the neuronal compartment is the upstream driver (see MECH-010).
- **Evidenza**: **supports**=multi-domain rescue, dose-dep., durable at P300, replicated mWwox≈hWWOX, neuron-specific without hepatic expression (S6); independent 2021 proof-of-concept; convergence with ectopic organoid rescue (MECH-007) · **refutes/caveat**=(1) model = **complete null**, the reference genotype is a potentially hypomorphic biallelic LoF → different phenotype/window; (2) **neonatal P0–P5** murine treatment (≈ human perinatal): efficacy in a child **already symptomatic and older NOT demonstrated** (see MECH-011); (3) **dose-limiting DRG/peripheral ganglia toxicity** signal at high systemic dose (paediatric regulatory flag, PAPER 2026 review note); (4) expression also in PNS/spinal cord (S6) — biodistribution to be monitored · **neutral**=optimal route of administration for humans (ICV vs IT vs IV) not fixed
- **Proposed experiment**: (for the reference genotype) the missing translational datum is the efficacy of the treatment **post-onset in a more mature animal** and in a **hypomorphic** model (not null) — ask the Aqeilan group whether it exists; readout: SWD/ECoG rescue + myelin under delayed treatment. Platform ready: WOREE organoids from donor-derived iPSC (MECH-007) to test replacement on *its own* genetic background.
- 🔵 **Append-only correction, 2026-09-27 (`BATCH_20260927_001`, `CC-20260922-TX007-DOSE-CHALLENGE-01` §2):** in the **Evidenza** row, *«independent»* falls: the 2021 proof-of-concept is **earlier and from the same laboratory** (same senior author, the first author of 2021 is a co-author of 2026, same institution), and *«replicated mWwox≈hWWOX»* is an **intra-study control, not a replication**. **No independent laboratory has replicated any part of the WWOX gene replacement** (census 2026-09-22: 3 records, a single laboratory). 🔵 **The datum is not downgraded, the corroboration is:** the multi-domain rescue, the durability at P300 and the absence of hepatic expression remain **as measured** (`D-33`; operator's rule `D-35`: do not downgrade a measured rescue — 🔵 **citations repaired 2026-10-21 by `BATCH_20261019_010`**, superseding those two bare numbers *«(`D-33`; operator's rule `D-35`: do not downgrade a measured rescue)»* as references to rows of the `DEFAULTS THAT BIT US` table: neither id is a row of `dismissal_ledger_current.md`, both were **proposed and never minted** (its allocator addendum of 2026-10-21), and each is cited here as its candidate's formulation. `D-33` is `CC-20260922-TX007-DOSE-CHALLENGE-01`: *«a within-study control is not a replication, and a predecessor from the same laboratory is not independent corroboration»*. `D-35` is the operator directive of `CC-20260922-GTGT-CNS-QUALIFICATION-01` §4: experimental rescue **is measured** and durability **is measured within the published experiments**, so *«do NOT downgrade measured rescue because replication is absent»* — what is withdrawn is the word *«independent»*, not the datum). Since `PMID 34747138` administers a **single** dose, every dose-response claim rests on `PMID 42422765` alone, and within it on two figures.
- **Transfer rationale**: **the highest in the ledger at the strategy level** (restores the cause, not an effect) · **Novelty**: corroborates/matures existing CLAIM 011 + adds the quantitative design principles from the supplements (dose, WPRE, promoter, window) · **Disease relevance**: criterion 1 (maximum) · **Interconnections**: [[discovery_ledger_current#DL-MOL-004 — Upregulation of residual endogenous WWOX (dCas9-CRISPRa / small-molecule agonist) for the hypomorphic Q230P state|DL-MOL-004]] (replacement vs upregulation), [[discovery_ledger_current#DL-MECH-007 — WOREE organoid platform from patient iPSCs + rescue with ectopic WWOX (enables the ledger's experiments)|DL-MECH-007]] (organoid proof-of-concept), [[discovery_ledger_current#DL-MECH-009 — The WPRE element is a *dose-sparing expression booster* (3–16.7× per region), not an "element to be removed": design tension versus overexpression risk|DL-MECH-009]] (WPRE), [[discovery_ledger_current#DL-MECH-010 — *Neuronal* WWOX (SynI) is SUFFICIENT to rescue non-cell-autonomous (myelin, gliosis) and systemic (glucose) phenotypes → the neuronal compartment is the upstream driver; the oligodendrocytic promoter (MBP) is less effective|DL-MECH-010]] (neuron-specific driver), [[discovery_ledger_current#DL-MECH-011 — P1–P5 therapeutic window in the mouse: effective if early → the critical translational gap for the reference genotype is the efficacy of *post-onset / older-age* treatment|DL-MECH-011]] (window), [[discovery_ledger_current#DL-BIO-001 — WWOX level + oxidoreductase activity in donor-derived fibroblasts, nominated by the predicted destabilization of the SDR missense allele (AlphaFold3/AlphaMissense)|DL-BIO-001]] (target-engagement biomarker)
- 🔵 **UPDATE 2026-10-29 (`BATCH_20261019_027`, `CC-20261029-INTEGRATOR-IT6-REGISTRIES-01`; IT6 P7 and P5; EXPLORATORY; Status `maturing`, the Belief, the Causal statement and the proposed experiment are not edited).** The `rescues` arrow of the Causal statement is early-window prevention in the null mouse, not recovery of a manifested deficit (see the update on `DL-MECH-011`). Two further cautions. (1) The dose arms are not separated by a resolved difference in vector DNA or mRNA (7 of 8 comparisons), protein at P30 shows an untested trend, and the LOW dose already carries several-fold wild-type bulk protein in cortex and hippocampus while the cerebellum stays below wild type at both doses: bulk lysate protein does not track the survival step, and the carrier of the phenotype (region, cell type, time, a peripheral tissue) is unidentified. (2) The add-back is regionally uneven and supraphysiological in survivors. The missing datum named in the proposed experiment (treatment after onset or in an older animal, in a hypomorphic model) is unchanged, and no inducible neural Wwox model is known (a bounded search, not proof of absence). Sources: `drug_repurposing/rescue_window_it6_20261029.md`, `drug_repurposing/wwox_function_reference_it6_20261029.md` (row W12); independently verified.

## REPO — drug repurposing

### DL-REPO-001 — Na-channel blockers: a lever for BS channelopathies, NOT for WWOX (therapeutic differential)
- **Status**: maturing · **Tag**: INFERENZA · **Farmaco**: carbamazepina/fenitoina/oxcarbazepina (Na-channel blockers) · **Indicazione approvata**: epilessia · **Target/pathway**: Nav (KCNQ2-GoF, SCN2A)
- **Fonte**: Riccardi 2026 (PMID 42190144, abstract) — "early use of sodium channel blockers in selected cases"
- **ABC map**: A=burst-suppression DEE · B=Nav/K channelopathy (KCNQ2/SCN2A) · C=Na-channel blocker — **but for WWOX node B is different (NMDAR/gap-junction), so C does not transfer**
- **Causal statement**: `KCNQ2-GoF/SCN2A —causes→ BS`; `Na_channel_blocker —improves→ KCNQ2/SCN2A_BS`; (differential) `WWOX-BS —NOT_driven_by→ Nav` → different lever · **Belief**: medium-high (for the differential)
- **Reasoning chain**: the discovery value here is **negative and precious**: Riccardi shows that precision therapy in BS is gene-dependent and that Na-blockers serve the channelopathies. Crossed with Breton (WWOX-BS = NMDAR/gap-junction), this *excludes* Na-blockers as a mechanistic rationale for WWOX and *shines the spotlight* on NMDAR (MOL-001). It avoids a therapeutic dead end.
- **Proposed experiment**: none new — it is a rationale of exclusion. Documentary check: in the reported WWOX-BS cases, did the Na-blockers fail? (requires the Riccardi full text + the WOREE series).
- **Append-only, 2026-11-29 (HE, ADV-346; propagated 2026-12-06, IT, ADV-566)**: the exclusion is by contrast, not measurement. Held WWOX electrophysiology (Breton 2021, PMID 34634460) contains no sodium-channel current or sodium-blocker arm; the documentary check proposed above (Na-blocker response in reported WWOX cases) is not recorded as done. Read 'WWOX-BS NOT_driven_by Nav' as 'Nav involvement unmeasured'. Belief 'medio-alto' applies to the differential framing only.
- **Bridge to WWOX**: by difference, not by analogy · **Novelty**: corroborates/refines the existing network-state reading · **Disease relevance**: criterion 1 (avoids an ineffective therapy because of its mechanism) · **Interconnections**: [[discovery_ledger_current#DL-MOL-001 — NMDAR antagonism as a rescue lever for WWOX-loss bursting|DL-MOL-001]] (by contrast)

### DL-REPO-002 — Repurposed anti-neuroinflammatory drug as a lever for WWOX LoF (Aldaz axis): direction RESOLVED (WWOX-loss → inflammation ↑ → INHIBITION needed)
- **Status**: open · **Tag**: IPOTESI · **Drug**: *to be identified* (candidate proposed by C.M. Aldaz for testing in Wwox mice; repurposed by a clinician "Zhang"/Baylor for another disease, advanced trial — **not in the public record**) · **Inferred class**: suppressor of neuroinflammation/microgliosis (IL-1β/NLRP3, or MAPK/NF-κB, or microglia-targeting) · **Pathway**: neuroinflammation (goal 6 pending)
- **Fonte**: operator memory — WWOX Foundation grant ~25,000 USD, Aldaz (MD Anderson) + Baylor clinician. Published mechanistic anchor: [[discovery_ledger_current#DL-MECH-012 — WWOX is a *brake* on inflammatory signalling: its loss de-represses microgliosis/astrogliosis and the cytokine cascade (Aldaz axis, multi-tissue)|DL-MECH-012]] (Aldaz: WWOX-loss de-represses the inflammatory signal). *Drug name and trial NOT verified in the literature as of 2026-07-03.*
- **ABC map**: A=WWOX-LoF · B=**de-repression of inflammation** (microgliosis/astrogliosis, cytokine cascade) documented by Aldaz · C=approved drug that switches off that node
- **Causal statement**: `WWOX(loss) —de-represses→ neuroinflammation` (DATO Aldaz, multi-tissue); (inferred) `anti-inflammatory_drug —decreases→ neuroinflammation → può rallentare degenerazione` · **Belief**: low-medium (direction solid; specific drug unknown; effect on the WWOX phenotype not tested)
- **Reasoning chain**: the **direction is resolved** and passes the REPO gate — unlike the Wnt axis, here WWOX-loss *increases* inflammation in ≥3 Aldaz models (SCAR12 cerebellum, sepsis, lung), so the correct lever is to **suppress**, not stimulate → an approved anti-inflammatory is directionally sensible. What is missing is (a) the name of the Aldaz/Zhang drug, (b) proof that it acts on the WWOX phenotype. ⚠️ Strong caveat: the anti-inflammatory would act on a **downstream effect** (the inflammation), not on the cause (absent WWOX) → expected benefit *symptomatic/slowing*, not curative; complementary, not alternative, to gene therapy (MOL-005).
- **Evidenza**: supports=robust, multi-tissue WWOX neuroinflammation axis (Aldaz); unambiguous direction; an approved anti-inflammatory lowers the translational barrier (worth double for a child) · refutes=downstream target (does not correct WWOX); many anti-neuroinflammatory agents have failed in neurodegenerative diseases; specificity/paediatric CNS penetrance to be verified · neutral=no drug-X data on a WWOX model
- **Proposed experiment**: in **Wwox^P47T** mice (an already existing and characterised Aldaz model) measure whether drug-X reduces astro-microgliosis (GFAP/Iba1), slows Purkinje loss and improves motor coordination/ataxia. Expected readout: ↓ inflammatory markers + ↓ progression. **Platform ready** (it is the model of the 2023 paper).
- **Ponte verso WWOX**: direct on the inflammatory axis of the reference genotype *if* the protein is globally absent (see [[discovery_ledger_current#DL-MECH-008 — The anti-Wnt function of WWOX is WW-scaffold (DVL2 sequestration), not enzymatic → potentially *spared* by the SDR variant of the reference genotype|DL-MECH-008]]) · **Disease relevance**: criterion 2+3 (dysregulated axis + potential GFAP/cytokine monitoring) · **Novelty**: new WWOX-specific REPO lead · **Interconnections**: [[discovery_ledger_current#DL-MECH-012 — WWOX is a *brake* on inflammatory signalling: its loss de-represses microgliosis/astrogliosis and the cytokine cascade (Aldaz axis, multi-tissue)|DL-MECH-012]] (mechanistic anchor), [[discovery_ledger_current#DL-MOL-005 — AAV9-hSynI-hWWOX-WPRE gene REPLACEMENT (ICV, neuron-specific): dose-dependent and durable rescue (P300) — genotype-agnostic → does NOT depend on the SDR alleles of the reference genotype|DL-MOL-005]] (complementary to gene therapy), [[discovery_ledger_current#DL-MECH-008 — The anti-Wnt function of WWOX is WW-scaffold (DVL2 sequestration), not enzymatic → potentially *spared* by the SDR variant of the reference genotype|DL-MECH-008]]
- 🔵 **Append-only, 2026-09-26 (`BATCH_20260926_ALDAZ`) — the «B» of this map is narrower in the model that the entry proposes as a platform.** In the `Wwox^P47T/P47T` mouse (PMID 36828035) the gliosis quantified by immunohistochemistry is **hippocampal** (in the cerebellum the only inflammatory measure is the IL1β/TNFα mRNA, at a single undeclared age; Purkinje loss is measured at 80 and 250 days, with no statistical comparison between the two ages); astrogliosis grows with age, microglia worsen with age only in **morphology**, and whether their **abundance** progresses has not been tested. An experiment that measures Iba1 as a progression readout therefore measures an axis that the reference paper has not shown to be progressive. See [[claim_registry_current#CLAIM 006]]. **No other content of this entry is modified.**

- 🔵 **Append-only correction, 2026-09-26 (`B3`):** The sentences above that call the direction «solid», «unambiguous» or confirmed by three independent models are superseded. The results come from the same laboratory axis; in the lung the outcome changes with stimulus and compartment: `PMID 33058734` finds in vivo vascular damage and ex vivo endothelial cytokines, but not the increase of BALF cytokines under LPS/MRSA. The pharmacological lever remains a **research hypothesis**: drug, target and benefit in the WWOX model are not identified or demonstrated. The hippocampus/cerebellum constraint of the ALDAZ note above remains valid.
- 🔵 **UPDATE 2026-10-29 (`BATCH_20261019_027`, `CC-20261029-INTEGRATOR-IT6-REGISTRIES-01`; IT6 P10; EXPLORATORY; the heading 'direction RESOLVED' and the earlier bullets are not edited, and the heading is superseded in effect by this update (a reader of headings alone should not take the direction as resolved); read the CORRECTION of 2026-09-26 (`B3`) together with this update as the current state).** The direction of the glial change is NOT resolved across the Wwox models, and the lead stays an abstention (card `J01_glial_reactivity_modulation`; no WWOX assertion for any compound): the rat lde/lde cortex shows LOWER GFAP-positive and Iba1-positive cell density from PND 5 to 21 (by its authors' account opposite to the other models); the null mouse (P20) and the P47T knock-in show an excess; the human knockout organoid at week 15 shows no reactive-astrocyte or cytokine transcript programme (microglia absent; four against two libraries; transcript level); the P47T thresholded sheets do not list the canonical reactive or cytokine transcripts. Species, allele, region, assay and age window are confounded. Every glial read in the mouse is after the first seizures (spontaneous seizures reported from P9 in the neuron-restricted deletion), a neuron-restricted deletion already shifts astrocyte-activation-type transcripts at P17, no Wwox is detected in rat microglia and the astrocyte-specific deletion was never scored for gliosis, so no glial compartment can be assigned as cause. The compound precedents found (anakinra and tocilizumab in acute immune-triggered syndromes, minocycline, a caspase-1 inhibitor, STAT3 work in neonatal injury) are abstract level, uncontrolled or uninformative for long-term outcome and none is a WWOX-system datum; by the catalogue's own fields it holds no WWOX context for any of the 642 non-excluded intervention-target rows, and IL1R1 and CASP1 were added to the need because the two IL-1-axis agents with epilepsy exposure were unreachable from it. The discriminating experiment is a within-species time course of glial density before and after the first spike (P5 to P17, both readouts in cortex and hippocampus, animal as unit). Sources: `drug_repurposing/partial_benefit_it6_p10_20261029/README.md`, independently verified. Not medical advice; no dose.
- 🔵 **UPDATE 2026-11-28 (IT; EXPLORATORY; nothing above is edited).** In the update above, «lower GFAP-positive and Iba1-positive cell density from PND 5» is right for GFAP-positive cells only: Iba1-positive cells show no significant difference at PND 5 (about 50 against 43 per mm2, read by eye from Figure 5D of PMID 31340538, male lde/lde rats) and are fewer from PND 10.

## MECH — mechanistic clues (needles in the haystack)

### DL-MECH-001 — WWOX confirmed among the causes of EIDEE with burst-suppression (large cohort)
- **Status**: maturing · **Tag**: DATO (provisional, abstract-only) · **Fonte**: Riccardi 2026, PMID 42190144, DOI 10.1212/WNL.0000000000218013 — WWOX among the "novel associations" in 110 BS patients, MRI-negative
- **The clue**: in a large, systematic BS cohort, WWOX is a *rare* cause (novel association, not among the top genes) → WWOX-BS is at the severe, infrequent end of the BS spectrum.
- **ABC map** (n/a direct) · **Causal statement**: `WWOX(LoF) —causes→ EIDEE_burst_suppression` · **Belief**: medium (abstract-only; full text needed for details of the WWOX case or cases)
- **Reasoning chain**: the datum is stated directly (DATO) but the extraction is from the abstract → provisional. Corroborates Sapuppo (EEG>early imaging) and Breton (network-state). It is not in itself a new lead: it is the **context anchor** that gives weight to MOL-001/REPO-001.
- **Why it could matter**: serves as the anchor cohort to quantify how distinguishable WWOX-BS is from the channelopathies (→ MECH-003) · **Possible next step**: full text for WWOX-specific BS timing/morphology and drug response · **Interconnections**: [[discovery_ledger_current#DL-MECH-002 — GRIN2A in the BS cohort: human-genetics corroboration of the NMDAR node|DL-MECH-002]], [[discovery_ledger_current#DL-MECH-003 — WWOX-specific burst-suppression qEEG signature as a monitorable clinical endpoint (Tier 3)|DL-MECH-003]]

### DL-MECH-002 — GRIN2A in the BS cohort: human-genetics corroboration of the NMDAR node
- **Status**: maturing · **Tag**: INFERENZA · **Fonte**: Riccardi 2026 (GRIN2A among novel associations) + CLAIM Breton 2021
- **The clue**: GRIN2A (NMDAR subunit) causes the same burst-suppression phenotype. A *direct* alteration of NMDAR produces BS → NMDAR is a convergent node sufficient to generate BS.
- **ABC map**: A=BS-DEE · B=NMDAR (GRIN2A) · C=NMDAR pharmacology · **Statement causale**: `GRIN2A(var) —causes→ BS`; `WWOX-bursting —depends_on→ NMDAR` → `NMDAR` is a shared node · **Belief**: medium
- **Reasoning chain**: two independent routes converge on NMDAR — human genetics (GRIN2A→BS, Riccardi) and the WWOX model (NMDAR-dependent bursting, Breton). The convergence raises confidence that modulating NMDAR is relevant in the WWOX context too → **rises to INFERENZA** and strengthens MOL-001.
- **Why it matters**: it is the bridge that turns MOL-001 from an isolated IPOTESI into a hypothesis supported by convergence · **Possible next step**: comparison of morphology/drug response between BS-GRIN2A and BS-WWOX (full text) · **Interconnections**: [[discovery_ledger_current#DL-MOL-001 — NMDAR antagonism as a rescue lever for WWOX-loss bursting|DL-MOL-001]] (strengthens), [[discovery_ledger_current#DL-MECH-001 — WWOX confirmed among the causes of EIDEE with burst-suppression (large cohort)|DL-MECH-001]]
- **Consequence note (2026-10-27, `CC-20261027-SCIENTIST-C-W2-THERAPEUTIC-01`, EXPLORATORY, no status change):** the GRIN2A convergence corroborates the **node**, not the **sign** of the intervention: in the memantine cohort (Karnstedt 2026, PMID 41489401; other disease, retrospective, not blinded) the benefit is 14 of 19 with gain-of-function variants (of which 4 transient) against 3 of 15 with loss-of-function, indeterminate or non-pathogenic variants, so the sign depends on the lesion. The GRIN2A variant class is not declared in the cohort abstract (only the abstract is in the archive, `NO_RECEIPT`). Derived hypothesis: `HYP-20261027-01`.

### DL-MECH-003 — WWOX-specific burst-suppression qEEG signature as a monitorable clinical endpoint (Tier 3)
- **Status**: open · **Tag**: IPOTESI · **Fonte**: Riccardi 2026 — "BS timing and morphology anticipate the genotype"
- **L'indizio**: if BS (onset timing, burst vs suppression duration) is genotype-predictive, a **WWOX-specific BS signature** could exist. ⚠️ Hard LEGEND discipline: EEG/qEEG = **Tier 3**, does NOT enter the biomarker file → it goes in `clinical_monitoring_endpoints_current.md`. It is not a readout of the functional state of WWOX; it is a distal network endpoint.
- **Statement causale**: `WWOX-LoF —produces→ BS_pattern_X (timing/morfologia)` · **Belief**: low (WWOX-specific signature not extractable from the abstract)
- **Why it could matter**: a WWOX-specific EEG endpoint, if it existed, would be a monitorable and non-invasive *outcome measure* for any future network therapy in the reference genotype (e.g. the NMDAR lever of MOL-001) · **Possible next step**: Riccardi full text for the BS parameters of the WWOX cases; comparison with the EEG of the reference genotype · **Interconnections**: [[discovery_ledger_current#DL-MECH-001 — WWOX confirmed among the causes of EIDEE with burst-suppression (large cohort)|DL-MECH-001]]

### DL-MECH-004 — Convergence of the "synaptic release machinery" (STXBP1/SNAP25/SYT1) on BS
- **Status**: open · **Tag**: ESPANSIONE · **Fonte**: Riccardi 2026 (STXBP1 n=16; SNAP25/SYT1 candidates)
- **L'indizio**: a large slice of the BS genes is exocytosis machinery (SNARE/vesicles). Open question: does WWOX have a link with synaptic release/SNARE? If so, it would be a second mechanistic axis besides NMDAR.
- **Statement causale**: `exocytosis_machinery(LoF) —causes→ BS` · `WWOX —?→ exocytosis` (unknown) · **Belief**: low
- **Why it could matter**: potential new axis, but purely exploratory · **Possible next step**: next-search WWOX interactome vs SNARE/SYT1 · **Interconnections**: —

### DL-MECH-005 — Biallelic convergence on the SDR/oxidoreductase domain: the metabolic axis (P5) is mechanistically central for the reference genotype *in particular*
- **Status**: maturing · **Tag**: INFERENZA · **Fonte**: the public variant record (positional mapping of the two variants onto the WWOX domains)
- **L'indizio**: **both** alleles of the reference genotype hit the **SDR enzymatic domain**, not the WW domains (protein interaction): Q230P (exon 7) lies within the SDR region; the exon 9 skipping (acceptor-site allele) falls in the same catalytic portion. → the **oxidoreductase** activity of WWOX is the convergent target of the two variants.
- **ABC map**: A=genotype of the reference genotype · B=selective loss of SDR activity (vs WW domains potentially less affected) · C=metabolic/sphingolipid pathway (P5) · **Statement causale**: `Q230P + exon9-skip —both_hit→ WWOX_SDR_domain`; `SDR_loss —disrupts→ oxidoreductase/lipid_metabolism (P5)` · **Belief**: medium (position certain; differential functional impact enzyme-vs-scaffold to be confirmed). — Note 2026-07-04 (INBOX-005): the impact of exon 9 on the SDR is now anchored to splicing scores (SpliceAI 0.96 acceptor-loss); strengthens the convergence "two variants → SDR catalytic domain".
- **Reasoning chain**: WWOX has 2 WW domains (scaffold/PPI, N-term) + an SDR domain (catalytic, central). If the two variants of the reference genotype relatively spare the WW and converge on the SDR, then **for the reference genotype specifically** enzymatic/metabolic dysfunction could weigh more than loss of scaffolding → raises the priority of **meta_metabolism (P5)** and of the sphingolipid meta as a patient-relevant axis. This is exactly what AF3 (maps which domains remain intact) can help discriminate → MECH-006.
- **Why it matters**: it orients both the biomarkers (BIO-001/002 = enzymatic readout) and the search for molecules towards the metabolic/redox pathway · **Possible next step**: verify in the current files whether P5 is already flagged as the dominant axis; search whether Q230P or WWOX SDR variants in the literature have a distinct metabolic phenotype · **Interconnections**: [[discovery_ledger_current#DL-BIO-001 — WWOX level + oxidoreductase activity in donor-derived fibroblasts, nominated by the predicted destabilization of the SDR missense allele (AlphaFold3/AlphaMissense)|DL-BIO-001]], [[discovery_ledger_current#DL-BIO-002 — Transcript/protein of the acceptor-site allele, nominated by the exon 9 skipping prediction (SpliceAI/Pangolin)|DL-BIO-002]], [[discovery_ledger_current#DL-MECH-006 — Enzyme-vs-scaffold dissociation via AF3 complex modelling (WWOX–ATM, WWOX–p53/ERBB4): which WWOX functions remain?|DL-MECH-006]]

### DL-MECH-006 — Enzyme-vs-scaffold dissociation via AF3 complex modelling (WWOX–ATM, WWOX–p53/ERBB4): which WWOX functions remain?
- **Status**: open · **Tag**: IPOTESI · **Fonte**: AF3 structural reasoning × [[paper_registry_current#PAPER 030]] (WWOX–ATM interaction in the DDR) · *model to be run*
- **L'indizio**: the protein-protein interactions of WWOX (ATM in the DDR, p53, ERBB4) are mediated by the **WW** domains. If Q230P (in SDR) destabilises only locally without collapsing the WW, **scaffolding/PPI could be partially preserved** while the **enzyme is lost** → functional dissociation. AF3-multimer (WWOX-WT vs WWOX-Q230P + partners) can predict whether the WW interfaces hold.
- **ABC map**: A=WWOX-Q230P · B=state of the WW interfaces vs the SDR site · C=preserved functions (DDR-scaffold?) vs lost (redox) → points to different biomarkers · **Statement causale**: `Q230P(SDR) —may_spare→ WW_domain_PPI`; `→ DDR_scaffold partially_preserved?` · **Belief**: low (pure structural hypothesis, to be modelled)
- **Reasoning chain**: distinguishing "WWOX absent" from "WWOX present-but-enzymatically-dead" changes the strategy: in the second case a **chaperone/stabiliser** (bridge to AlphaProteo, ESPANSIONE) or a metabolic bypass would make sense; in the first not. AF3 gives the structural IPOTESI that BIO-001 (activity) and a DDR assay (γH2AX after damage, in fibroblasts) would then verify wet.
- **Why it matters**: it discriminates the intervention class (enzymatic vs metabolic vs scaffold rescue) and names a second biomarker (DDR competence in fibroblasts) · **Possible next step**: AF3 WWOX-ATM WT vs Q230P; then γH2AX/comet assay on donor-derived fibroblasts · **Interconnections**: [[discovery_ledger_current#DL-MECH-005 — Biallelic convergence on the SDR/oxidoreductase domain: the metabolic axis (P5) is mechanistically central for the reference genotype *in particular*|DL-MECH-005]], [[discovery_ledger_current#DL-BIO-001 — WWOX level + oxidoreductase activity in donor-derived fibroblasts, nominated by the predicted destabilization of the SDR missense allele (AlphaFold3/AlphaMissense)|DL-BIO-001]]

### DL-MECH-007 — WOREE organoid platform from patient iPSCs + rescue with ectopic WWOX (enables the ledger's experiments)
- **Status**: maturing · **Tag**: DATO · **Fonte**: Repudi & Aqeilan, EMBO Mol Med 2021, PMID 34268881, DOI 10.15252/emmm.202013610
- **L'indizio**: a WOREE brain organoid model **already** exists (from CRISPR hES and from patient iPSC) that reproduces defects of neural population, cortical differentiation, Wnt and DNA-damage-response; and **ectopic expression of WWOX rescues the phenotypes** (proof-of-concept that restoring WWOX works).
- **ABC map**: A=WWOX-loss · B=organoid platform as a testbed · C=any molecule/lever of the ledger testable here · **Statement causale**: `ectopic_WWOX —rescues→ WOREE_organoid_phenotypes` (gene-therapy proof-of-concept) · **Belief**: high (experimental DATO)
- **Reasoning chain**: this is not a therapeutic lead in itself, it is the **multiplier**: it makes the experiments proposed in MOL-001 (NMDAR/MEA), MOL-003 (Wnt/CHIR), and the enzyme-vs-scaffold reading *feasible and already instrumented* (the rescue with whole WWOX suggests that the **functional full-length protein** is needed → consistent with the SDR convergence of MECH-005). The ectopic rescue is also the rational anchor for the gene therapy track (meta 7 pending).
- **Why it matters**: it turns the hypotheses of the ledger from "paper" into "testable on an existing platform"; raises the priority of contacting the Aqeilan group · **Possible next step**: verify whether the model already has electrophysiology (MEA) for the NMDAR test; the WWOX ectopic rescue counts as a target for the gene-therapy track · **Interconnections**: [[discovery_ledger_current#DL-MOL-001 — NMDAR antagonism as a rescue lever for WWOX-loss bursting|DL-MOL-001]], [[discovery_ledger_current#DL-MOL-003 — Wnt axis: direction RESOLVED (WWOX-loss → HYPER-activation) → lever = Wnt INHIBITION; ⚠️ lithium CONTRAINDICATED by the mechanism|DL-MOL-003]], [[discovery_ledger_current#DL-MECH-005 — Biallelic convergence on the SDR/oxidoreductase domain: the metabolic axis (P5) is mechanistically central for the reference genotype *in particular*|DL-MECH-005]], [[discovery_ledger_current#DL-MECH-006 — Enzyme-vs-scaffold dissociation via AF3 complex modelling (WWOX–ATM, WWOX–p53/ERBB4): which WWOX functions remain?|DL-MECH-006]], [[discovery_ledger_current#DL-MOL-005 — AAV9-hSynI-hWWOX-WPRE gene REPLACEMENT (ICV, neuron-specific): dose-dependent and durable rescue (P300) — genotype-agnostic → does NOT depend on the SDR alleles of the reference genotype|DL-MOL-005]]
- **Belief update 2026-07-03 (assembly)**: the principle "restore WWOX → rescue" is now supported by **3 independent converging levels** — organoids (ectopic), neonatal in vivo (2021), dose-response + durable in vivo P300 (Obeid 2026 OMTA). Belief confirms **high**; the ectopic organoid rescue becomes the *patient-specific* testbed for the MOL-005 replacement on the genetic background of the reference genotype.
- 🔵 **UPDATE 2026-10-29 (`BATCH_20261019_027`, `CC-20261029-INTEGRATOR-IT6-REGISTRIES-01`; IT6 P7; EXPLORATORY; Status, Causal statement and earlier bullets are not edited).** 'Ectopic WWOX rescues the organoid phenotypes' covers three designs with different window states: the stem-cell safe-harbour knock-in (W-AAV, present before differentiation: PREVENTION by construction, partial and supraphysiological); the lentiviral arm of the 2021 paper (day 35 of culture, 'week 6' in a legend, first excitability recording at week 7: EARLY-WINDOW, while knockout DNA damage and astrocyte markers are already measured at week 6); and the neuron-directed AAV9 arm of the 2026 organoid paper (`paper_registry_current#PAPER 094`; week 10 on a hyperexcitability seen at week 7 in a different cohort, read at week 16, persistence unmeasured), the only add-back after a documented phenotype, which reduced hyperexcitability to a level similar to wild type and did not correct the radial-glia abnormalities of the knockout lines. Organoid age is culture age, not gestational age. The platform is the one place where a post-onset arm exists; its limits are one endpoint family, one time point and the missing same-organoid baseline. Sources: `drug_repurposing/rescue_window_it6_20261029.md` sections 2.3 and 2.4; receipts `FTR-20261029-34268881-01`, `FTR-20261029-42397075-01`.

### DL-MECH-008 — The anti-Wnt function of WWOX is WW-scaffold (DVL2 sequestration), not enzymatic → potentially *spared* by the SDR variant of the reference genotype
- ⚠️ **Abstract level (2026-11-28, SCI ADV-302; full text never opened, FT-180):** the domain dependence (WW and not SDR) is not shown by anything read in this repository and is not in the abstract of Bouteille 2009, which reports two-hybrid/co-IP association, inhibition of the pathway with forced WWOX and cytoplasmic sequestration of Dvl-2, without naming either the WW or the SDR as responsible. UNSETTLED until the article is read.
- **Status**: open · **Tag**: INFERENZA · **Fonte**: Bouteille 2009 (PMID 19465938) — the WWOX–DVL2 interaction and the Wnt inhibition are mediated by the **WW domains** (PPI/scaffold), not by SDR activity
- **L'indizio**: if Wnt control goes through the WW domains and the variant of the reference genotype (Q230P) falls in the **SDR** (catalytic) domain, then — *if the protein remained stable* — the anti-Wnt function could be **partially preserved** in the reference genotype. But Q230P → unstable/absent protein (analogical datum, working model) → the *whole* protein is lost, WW included. ⚠️ So the relevance of the Wnt axis for the reference genotype depends on the **amount of residual protein**, not only on the domain hit.
- **ABC map**: A=Q230P(SDR) · B=state of the WW domains vs overall protein stability · C=which functions (anti-Wnt scaffold vs redox enzyme) the reference genotype really loses · **Statement causale**: `WWOX_WW —sequester→ DVL2 (Wnt-off)`; `Q230P(SDR) —destabilizes→ whole_protein → loses_WW_too?` · **Belief**: medium (domain logic solid; outcome depends on stability, to be measured)
- **Reasoning chain**: links MECH-005/006 (enzyme-vs-scaffold) to the Wnt axis (MOL-003): the question "does the reference genotype also lose Wnt control?" reduces to "how much Q230P protein survives?" → again the **protein stability** readout (BIO-001) is the pivot that discriminates. If protein ~absent → also loses anti-Wnt → the Wnt axis is relevant for the reference genotype; if partial residual function → less.
- **Why it matters**: it makes the Wnt axis (MOL-003) *conditional* on a measurable datum in the reference genotype (residual protein), instead of assumed · **Possible next step**: the BIO-001 Western also answers this question · **Interconnections**: [[discovery_ledger_current#DL-MOL-003 — Wnt axis: direction RESOLVED (WWOX-loss → HYPER-activation) → lever = Wnt INHIBITION; ⚠️ lithium CONTRAINDICATED by the mechanism|DL-MOL-003]], [[discovery_ledger_current#DL-BIO-001 — WWOX level + oxidoreductase activity in donor-derived fibroblasts, nominated by the predicted destabilization of the SDR missense allele (AlphaFold3/AlphaMissense)|DL-BIO-001]], [[discovery_ledger_current#DL-MECH-006 — Enzyme-vs-scaffold dissociation via AF3 complex modelling (WWOX–ATM, WWOX–p53/ERBB4): which WWOX functions remain?|DL-MECH-006]]

### DL-MECH-009 — The WPRE element is a *dose-sparing expression booster* (3–16.7× per region), not an "element to be removed": design tension versus overexpression risk
- **Status**: maturing · **Tag**: DATO (Western blot S3) · **Fonte**: Obeid/Aqeilan 2026 OMTA, **Fig S3** (attached)
- **L'indizio**: **removing the WPRE reduces** WWOX expression; its presence **increases** it markedly and region-dependently — relative WB quantification: cortex **3.0×**, hippocampus **3.0×**, mid-brain **5.5×**, **cerebellum 16.7×** (S3E). At equal viral dose, +WPRE gives much more protein especially in the cerebellum (region critical for ataxia/SCAR12).
- **ABC map**: A=WWOX gene therapy · B=translation efficiency of the transgene · C=WPRE element in the AAV cassette · **Statement causale**: `WPRE —increases→ WWOX_protein_output (region-dependent, max cerebellum)`; (design) `+WPRE —enables→ dose-sparing (stesso rescue a dose virale minore)` · **Belief**: high (direct WB datum, multi-region)
- **Reasoning chain**: ⚠️ **contradiction to flag** — the Obeid 2026 review (Neurobiol Dis, [DOI](https://doi.org/10.1016/j.nbd.2026.107446), [[paper_registry_current#PAPER 029]]) summarises the design principle as *"WPRE removed to avoid overexpression"*, whereas the **primary datum S3 shows that WPRE serves to raise expression** and its removal knocks it down. It is not an error: they are the **two faces of the same trade-off** — WPRE maximises output (good for reaching the therapeutic threshold at a low dose = less capsid toxicity) but too high an output (especially in cerebellum 16.7×) risks overexpression → the final choice of the cassette balances the two. At the disease level this means that the **effective dose and the ±WPRE choice are coupled**, not independent.
- **Why it matters**: it is a design parameter **directly relevant** to any future WWOX gene therapy applicable to the reference genotype (minimum effective dose ↔ safety margin) · **Possible next step**: which configuration (dose × ±WPRE) entered the first-in-human? (→ NS-016) · **Interconnections**: [[discovery_ledger_current#DL-MOL-005 — AAV9-hSynI-hWWOX-WPRE gene REPLACEMENT (ICV, neuron-specific): dose-dependent and durable rescue (P300) — genotype-agnostic → does NOT depend on the SDR alleles of the reference genotype|DL-MOL-005]], [[discovery_ledger_current#DL-BIO-001 — WWOX level + oxidoreductase activity in donor-derived fibroblasts, nominated by the predicted destabilization of the SDR missense allele (AlphaFold3/AlphaMissense)|DL-BIO-001]] (protein WWOX = the readout that measures this)

### DL-MECH-010 — *Neuronal* WWOX (SynI) is SUFFICIENT to rescue non-cell-autonomous (myelin, gliosis) and systemic (glucose) phenotypes → the neuronal compartment is the upstream driver; the oligodendrocytic promoter (MBP) is less effective
- **Status**: maturing · **Tag**: DATO · **Fonte**: Obeid/Aqeilan 2026 OMTA **Fig S1/S2** (promoter comparison: Ef1a/CMV/MBP/SynI/CBA) + **S7** (gliosis/myelin dose-dep.) + **S8** (rescue MBP/GFAP); consistent with Repudi 2021 (OPC non-cell-autonomous)
- **L'indizio**: WWOX expression driven by the **neuronal SynI** promoter restores myelination (MBP↑), reduces astrogliosis (GFAP↓) and microgliosis (Iba1↓) and normalises the **glycaemia** — even though the protein is *absent* in oligodendrocytes (CC1) and liver (S6). The **MBP (oligodendrocytic)** promoter is less effective than SynI although hypomyelination is the glial phenotype.
- **ABC map**: A=WWOX-loss · B=**neuron** as the overarching causal node · C=neuron-directed levers suffice to correct glial/metabolic defects too · **Causal statement**: `neuronal_WWOX(loss) —causes→ OPC_maturation_defect + astrogliosis + hypoglycemia (non-cell-autonomous)`; therefore `restore_neuronal_WWOX —corrects→ questi fenotipi a valle` · **Belief**: high
- **Reasoning chain**: confirms and reinforces [[claim_registry_current#CLAIM 004]]/(non-cell-autonomous hypomyelination) and the reading that **part of P6/P4 is downstream of the neuron**, not an autonomous glial process. Relevant for the molecule strategy: correcting the **neuron** (or delivering WWOX to it) propagates to myelin/gliosis/metabolism → the neuron is the target with the highest network gain. The rescue of glycaemia by *brain-only* WWOX relaunches the **CNS-centric metabolic** axis (links to MECH-005, P5).
- **Why it matters**: supports the choice of **neuron-specific** targeting (SynI) as the optimal design and indicates the neuron as master node also for non-genetic levers · **Possible next step**: identify the WWOX-mediated **neuron→OPC signal** (the mediator is the true non-genetic druggable target) → NS-017 · **Interconnections**: [[discovery_ledger_current#DL-MOL-005 — AAV9-hSynI-hWWOX-WPRE gene REPLACEMENT (ICV, neuron-specific): dose-dependent and durable rescue (P300) — genotype-agnostic → does NOT depend on the SDR alleles of the reference genotype|DL-MOL-005]], [[discovery_ledger_current#DL-MECH-005 — Biallelic convergence on the SDR/oxidoreductase domain: the metabolic axis (P5) is mechanistically central for the reference genotype *in particular*|DL-MECH-005]] (glucose/metabolism), [[discovery_ledger_current#DL-MECH-007 — WOREE organoid platform from patient iPSCs + rescue with ectopic WWOX (enables the ledger's experiments)|DL-MECH-007]]

### DL-MECH-011 — P1–P5 therapeutic window in the mouse: effective if early → the critical translational gap for the reference genotype is the efficacy of *post-onset / older-age* treatment
- **Status**: maturing · **Tag**: DATO (murine window, S8) + IPOTESI (limit for the reference genotype) · **Fonte**: Obeid/Aqeilan 2026 OMTA **Fig S8** (injection P1/P2/P3/P5 → survival up to P300, weight, glucose, myelin, GFAP normalised)
- **L'indizio**: treatment at **P1, P2, P3 and P5** rescues survival and CNS phenotypes. The whole study (and the 2021 one) treats in the **neonatal** window; the Wwox-null mouse dies at 3–4 weeks, so there is no datum on treatment in a symptomatic/mature animal.
- **ABC map**: A=WWOX gene therapy · B=**timing** of the intervention relative to development/onset · C=window of maximum efficacy · **Statement causale**: `AAV-WWOX(P1–P5) —rescues→ phenotype (durevole P300)`; (ignoto) `AAV-WWOX(post-onset, older) —?→ rescue` · **Belief**: high on the early murine datum; **the limit for the reference genotype is an IPOTESI** (not tested, not shown negative)
- **Reasoning chain**: murine P1–P5 ≈ **human perinatal/late-gestational**. the real clinical window is **post-natal and already symptomatic** → it is exactly the condition **not covered** by the data. Part of the WOREE damage is **prenatal/pre-wired** ([[claim_registry_current#CLAIM 013]] prenatal structure) → a share may not be reversible downstream. But: (a) the 2021 paper explicitly discusses exploring different routes/ages; (b) even *partial/late* restoration is nonetheless expected to be beneficial (registry note, Gao 2025) on network/myelin/gliosis, which are **dynamic postnatal and potentially reversible** processes. The verdict for the reference genotype is **open**, not negative.
- 🔵 **Append-only correction, 2026-09-27 (`BATCH_20260927_001`, `CC-20260922-POSTDIAGNOSIS-WINDOW-01` §1):** the filter must be reformulated as *«efficacy demonstrated P0–P5; **upper limit unknown and not measurable in this model**, which dies at 3–4 weeks»* — and **must no longer be used to remove candidates** as long as an upper limit does not exist. The primary says so of itself, verbatim: *«the inability to assess later intervention likely reflects a combination of **model-specific biological constraints and technical limitations, rather than a definitive boundary for therapeutic responsiveness**»* (`fulltext_dossiers/PMID42422765_partial_locators.md`; PMID 42422765 has a complete receipt). **`P1–P5` is the set of ages tested, not a measured window** — `D-31`: the set of ages an experiment tested is not the window it measured. 🔵 **Citation repaired 2026-10-21 by `BATCH_20261019_010`**, superseding that bare *«— `D-31`:»* as a reference to a row of the `DEFAULTS THAT BIT US` table: `D-31` is **not** a row of `dismissal_ledger_current.md` — it was **proposed and never minted** (its allocator addendum of 2026-10-21) — and its formulation lives in `CC-20260922-POSTDIAGNOSIS-WINDOW-01` §1, *«the set of ages an experiment tested is not the window it measured»*, which is what this sentence states in Italian; the rule is therefore usable here without a row. Only §1 of that candidate is propagated here: the cohort ages, Semple 2013 and Sanai 2011 are **not** supported by a locator and remain outside this entry.
- **Why it matters**: it is **the pivotal question** that decides whether gene therapy is a real option for the reference genotype *today* or only a paradigm; it orients the conversation with the Aqeilan group and the reading of the first-in-human (what ages do they treat?) · **Possible next step**: NS-016 (age/criteria of the first-in-human) + NS-018 (does a delayed-treatment datum exist in any WWOX or related DEE model?) · **Interconnections**: [[discovery_ledger_current#DL-MOL-005 — AAV9-hSynI-hWWOX-WPRE gene REPLACEMENT (ICV, neuron-specific): dose-dependent and durable rescue (P300) — genotype-agnostic → does NOT depend on the SDR alleles of the reference genotype|DL-MOL-005]], [[claim_registry_current#CLAIM 013]] (prenatal damage = non-reversible share)
- 🔵 **Append-only correction, 2026-09-27 (wave-2 `development`, `CC-20260922-POSTDIAGNOSIS-WINDOW-01` §2) — the reasoning chain of this entry.** The sentence *«murine P1–P5 ≈ human perinatal/late-gestational»* carried neither method nor source. With a source it holds **as a direction, not as a number**: Semple 2013 (PMID 23583307, QUESTION_DRIVEN partial reading of 2026-09-27, manifest `deepdive_manifests/PMID23583307.json`) reports *«at pnd 1–3 corresponds to 23–32 weeks gestation in human infants, while pnd 7 is analogous to 32–36 weeks»* on a white-matter index (entry 3) — an interval already nine weeks wide — and shows that a single human age maps onto two rat ages a factor ~2.8 apart (P7.4 vs P20.4 on two enzymatic indices, entries 0–1), concluding *«equating ages based upon a single milestone or event may lead to misinterpretation»* (entry 2). The available indices are from rat or from unqualified «rodent», whereas this entry is a **mouse** result, and the two species do not even share the date of the neural tube (entry 4). **So: no equivalence number enters this entry.** What survives is a direction — every index found places rodent P1–P5 **at or before** human term birth, none after — and it remains true that *«P1–P5 is not a window»* (`D-31` — **proposed and never minted** as a row of `dismissal_ledger_current.md`, see its allocator addendum of 2026-10-21; formulation in `CC-20260922-POSTDIAGNOSIS-WINDOW-01` §1, *«the set of ages an experiment tested is not the window it measured»*; bare citation superseded 2026-10-21 by `BATCH_20261019_010`), so *«the window is closed»* does not follow.
- 🔵 **Append-only correction, 2026-09-27 (wave-2 `development`, `CC-20260922-POSTDIAGNOSIS-WINDOW-01` §3 and §4) — what is measured on the human side, now with locators.** (a) **The age at molecular diagnosis is not reported by either of the two larger cohorts.** Piard 2019 (PMID 30356099) gives the mean age of seizure **onset**, 1.6 months (day 1 – 7 months), and names the molecular diagnosis only once without an age (`PMID30356099.json` entries 10–11); Oliver 2023 (PMID 36779245) gives a median onset of **5 weeks** (1 day – 10 months) and no age of diagnosis (`PMID36779245.json` entry 27, surface `PMID36779245_Oliver2023_PMC_efetch_2026-09-27.xml`). Both statements of absence are **bounded**: a sweep of the served body, not of the supplementary tables, which are not on disk. **Holdings note (2026-12-19, `BATCH_20261219_001`, `CC-20261219-IT-NOTHELD-MISMATCH-01`):** the two supplementary files of that paper (a document and a spreadsheet) are on disk since 2026-09-29 (`files/supplement/PMID36779245/`), two days after this correction of 2026-09-27; the statement was true when written and the bounded reading above is unchanged here. (b) **Seizure onset is a presentation floor, not the onset of the disease:** in Oliver development was already abnormal from birth in 11 of 13 and the authors say so (*«With EIDEE, it is often difficult to ascertain whether early development is normal prior to seizure onset»*; entries 21–22). (c) **The postnatal human germinal compartment is measurably open in that window**, in human tissue: Sanai 2011 (PMID 21964341, QUESTION_DRIVEN partial reading of 2026-09-27, `deepdive_manifests/PMID21964341.json`) measures the decline of immature DCX⁺ neurons (25× in the first six months), the depletion between 6 and 18 months, the uninterrupted RMS at 1 day, 1 week, 1, 3 and 6 months, and an MMS present at 4–6 months and absent at 8–18 months — **not detected in the mouse at P4–P20** (entries 0–5). 🔴 **The limit that travels with this datum: no measurement of WWOX exists in that compartment, in any species and at any age.** The openness is of the tissue; the void is of the gene. No therapeutic inference follows, and the verdict of this entry remains **open**.
- 🔵 **UPDATE 2026-10-29 (`BATCH_20261019_027`, `CC-20261029-INTEGRATOR-IT6-REGISTRIES-01`; IT6 P7; EXPLORATORY; the Status `maturing`, the Causal statement and every earlier bullet are not edited).** The 'rescue' in the Causal statement is the authors' word for a measured change in a named endpoint, and the window state of every endpoint is now classified at the source: PREVENTED or EARLY-WINDOW for survival, growth, glucose and spike-wave discharges, and in part (partial, not normalised) for motor score and, at the high dose only, for gliosis (main cohorts P0-P1, timing arms P1-P5, animals never measured before injection; recording starts at about P14, a floor of observation and not an onset), RECOVERED for none in the mouse. The mouse timing arms are small and not uniformly successful (S8: a P3 arm, n = 3, at about 67 percent from about day 24; a P5 arm, n = 7, at 75 percent from about day 35 to day 300; no P0 arm and no P4 survival curve; treated arms compared with wild type, so 'ns' is not equivalence), which the main-text sentence that any time point between P0 and P5 fully rescues does not state. The only genetic add-back after a documented phenotype read in this corpus is organoid: neuron-directed AAV9-WWOX at week 10 on a hyperexcitability seen at week 7 (a different cohort), read at week 16, persistence unmeasured, radial-glia abnormalities of the knockout lines not corrected (`paper_registry_current#PAPER 094`). The gap named in the title of this lead therefore stands, sharper: there is no post-onset mouse arm, and the model's life span (death at about three weeks) is why. Nothing here bounds the window in either direction (`DIS-033`). Sources: `drug_repurposing/rescue_window_it6_20261029.md`, independently verified; receipts `FTR-20261029-42422765-01`, `FTR-20261029-42397075-01`.

### DL-MECH-012 — WWOX is a *brake* on inflammatory signalling: its loss de-represses microgliosis/astrogliosis and the cytokine cascade (Aldaz axis, multi-tissue)
- **Status**: maturing · **Tag**: DATO (convergent on ≥3 models) · **Fonte**: Aldaz lab — SCAR12 cerebellum (PMID 36828035, [DOI](https://doi.org/10.1016/j.pneurobio.2023.102425)); sepsis/neuroinflammation (PMID 39868255, [DOI](https://doi.org/10.1101/2025.01.17.633677)); VILI lung (PMID 38563965, [DOI](https://doi.org/10.1152/ajplung.00277.2023)) *(via PubMed)*
- **The clue**: across all tissues **loss of WWOX increases inflammation** — cerebellum: progressive astro-microgliosis + Purkinje loss (Wwox^P47T); sepsis: worse cerebral gliosis/apoptosis after LPS; pulmonary endothelium: ↑ IL-6/IL-8/IL-1β/MCP-1 with **↑ERK/JNK and ↓p38 MAPK**, through zyxin. WWOX normally *holds back* pro-inflammatory signalling (WW scaffold on MAPK/NF-κB partners).
- **ABC map**: A=WWOX-loss · B=**de-repression of MAPK(ERK/JNK)/NF-κB → cytokines → microglia/astrocytes** · C=druggable inflammatory node (→ DL-REPO-002) · **Causal statement**: `WWOX —restrains→ inflammatory_MAPK/NFκB_signaling`; therefore `WWOX(loss) —increases→ IL1β/IL6/IL8/MCP1 + gliosis` · **Belief**: medium-high (multi-tissue convergence, unambiguous direction)
- **Reasoning chain**: this is the **mechanistic anchor** that makes REPO-002 directionally valid and raises the priority of the **neuroinflammation meta (meta 6, pending)**. At the disease level: if the SDR-mutated protein is globally unstable/absent ([[discovery_ledger_current#DL-MECH-008 — The anti-Wnt function of WWOX is WW-scaffold (DVL2 sequestration), not enzymatic → potentially *spared* by the SDR variant of the reference genotype|DL-MECH-008]]), it loses this brake too → the inflammatory axis is relevant for the reference genotype. Note: the Aldaz model is **P47T (WW1-scaffold)**, a different domain from that of the reference genotype (SDR) → the anti-inflammatory brake could be in part a WW-scaffold function; to be verified whether it is WW- or SDR-dependent (links to MECH-006 enzyme-vs-scaffold).
- **Why it matters**: opens a second therapeutic axis (downstream, symptomatic/slowing) complementary to gene therapy; and names activity biomarkers (GFAP/Iba1/cytokines — ⚠️ distal Tier 3, NOT a WWOX biomarker) · **Possible next step**: NS-020/021; 🔵 pointer attached by `CC-20261019-SCIENTIST-A-LIPID-06` (source: PMID 41704776, a 2026 narrative review read in full, WWOX absent): a lipid-derived danger signal (very-long-chain ceramide converted to sphingosine 1-phosphate, then NF-kB or IMD signalling) is the review's proposed link between lipid dysmetabolism and glial inflammation, from one group's fly work, stated by the review as causally unproven. No S1P or sphingolipid measurement exists in any WWOX system; the direction of any WWOX lipid change is not given by it (the mouse CerS2 papers of the same lot show the opposite lesion, loss of very-long species, also with a glial response (astrocytic GFAP rise or an expanded microglial subset)). IPOTESI, not a claim; clarify whether the inflammatory brake is WW- or SDR-dependent · **Interconnections**: [[discovery_ledger_current#DL-REPO-002 — Repurposed anti-neuroinflammatory drug as a lever for WWOX LoF (Aldaz axis): direction RESOLVED (WWOX-loss → inflammation ↑ → INHIBITION needed)|DL-REPO-002]], [[discovery_ledger_current#DL-MECH-008 — The anti-Wnt function of WWOX is WW-scaffold (DVL2 sequestration), not enzymatic → potentially *spared* by the SDR variant of the reference genotype|DL-MECH-008]], [[discovery_ledger_current#DL-MECH-010 — *Neuronal* WWOX (SynI) is SUFFICIENT to rescue non-cell-autonomous (myelin, gliosis) and systemic (glucose) phenotypes → the neuronal compartment is the upstream driver; the oligodendrocytic promoter (MBP) is less effective|DL-MECH-010]] (gliosis downstream of the neuron)
- 🔵 **Append-only, 2026-09-26 (`BATCH_20260926_ALDAZ`) — the cerebellar leg of this entry is narrower than it is written.** In the `Wwox^P47T/P47T` mouse the gliosis quantified by immunohistochemistry (counts and area fractions Gfap⁺/Iba1⁺) is **hippocampal** (CA1, CA3, DG); in the cerebellum the paper measures Purkinje cell degeneration and a ≥ 2-fold increase of IL1β and TNFα mRNA (qRT-PCR, n = 6 per group, Fig. 9d–e, at a single undeclared age); for the Purkinje cells the two ages are measured but no comparison between ages is designed. Astrogliosis grows with age; for microglia the progression is shown **only in the morphology**, and the progression of the **abundance** has not been tested (no 80 vs 250 days comparison), which is not equivalent to an absence. Statistics on subfields/cells of n = 3 mice. See [[claim_registry_current#CLAIM 006]]. **No other content of this entry is modified.**

---
- 🔵 **Append-only correction, 2026-09-26 (`B3`):** The `DATO convergente su ≥3 modelli` and the «unambiguous» direction in the initial fields are withdrawn. `PMID 36828035` measures gliosis in the hippocampus (ALDAZ boundary above); `PMID 39868255` is a heterozygous preprint at 12 h that measures a score, not mortality; `PMID 28283473` finds a lung signal after intratracheal siRNA even without a stimulus; `PMID 38563965` finds the stretch response in endothelium. `PMID 33058734` gives a split result: vascular leak/damage in vivo and cytokines in isolated cells increase, BALF cytokines in vivo under LPS/MRSA do not. The operating rule is to **specify stimulus, tissue and compartment**, with moderate confidence in the observed direction. The adult human map `PAPER 106` does not detect capillaries by IHC, whereas `PMID 38563965` measures WWOX in experimental pulmonary endothelium: a method/compartment tension, not a refutation. The antibody chain of `PAPER 106` passes through `PAPER 105`/`CORPUS P324` and ends in `PAPER 101`: specificity control at the immunoblot level, with no equivalent IHC control. The original statements incompatible with these boundaries are superseded.
- 🔵 **UPDATE 2026-10-29 (`BATCH_20261019_027`, `CC-20261029-INTEGRATOR-IT6-REGISTRIES-01`; IT6 P10; EXPLORATORY; nothing above is edited).** 'In all tissues loss of WWOX increases inflammation' meets a counter-sign in the brain: the rat lde/lde cortex shows lower GFAP-positive and Iba1-positive cell density from PND 5, the human knockout organoid shows no reactive programme at week 15, and the neuron-restricted rescue that lowers GFAP in the null mouse also stops seizures and restores survival, so the fall does not say which route it used. See the update on `DL-REPO-002` for the full reading and the discriminating time course.
- 🔵 **UPDATE 2026-11-28 (IT; EXPLORATORY; nothing above is edited).** In the update above, «lower GFAP-positive and Iba1-positive cell density from PND 5» is right for GFAP-positive cells only: Iba1-positive cells show no significant difference at PND 5 (about 50 against 43 per mm2, read by eye from Figure 5D of PMID 31340538, male lde/lde rats) and are fewer from PND 10.

### DL-MECH-013 — WWOX as a regulator of sleep/network state: functional in Drosophila, human arm ONLY SUGGESTIVE ⚠️
- 🔴 **Qualification** (qualified 2026-10-03, CC-20261003-C-SLEEP-SUGGESTIVE-01, first-person reading FTR-20261003-39952983-02). **Three constraints, each anchored to the source: (a) the authors state in their own limitations that «the WWOX gene did not reach the conventional genome-wide significance level» and that «the number of subjects in each cohort was not sufficient for GWAS» — the lead p-values are 1.11e-7 and 2.05e-7 against the conventional threshold of 5e-8, and the Bonferroni values of Supplementary Table 1 (0.0197 and 0.0364) imply a correction over about 1.8e5 tests, not over the 6.42 million imputed SNVs, with the Manhattan line drawn at 1e-5; (b) NO human expression of WWOX is measured in the paper — the two variants are intronic, no eQTL is cited, and the Results sentence «The associations between WWOX expression and sleep parameters are presented in Table 2» describes a table of GENOTYPES; (c) the human effect moves with TIME IN BED and not with sleep physiology — self-reported duration and time in bed fall together in the minor homozygote group (-0.209 h and -0.149 h for rs16948804; -0.304 h and -0.260 h for rs4887991, all P <= 0.01) while habitual sleep efficiency (P = 0.14 and 0.20) and Epworth (P = 0.69 and 0.58) do not move at all, and the two quantities that move are two items of the same questionnaire, by 12-18 minutes. The Drosophila arm holds and remains the value of the lead, with two clarifications: the Wwox-f04545 allele is a STRONG HYPOMORPH (mRNA at about 8 per cent of control, Fig 2A), not the deletion that title and abstract declare; and the phenotype is a day-night REDISTRIBUTION — daytime sleep from about 500 to about 300 minutes (****), night-time from about 560 to about 650 (****), net about -110 minutes over 24 h — with daytime bout length down (**), night-time unchanged (n.s.) and free-running period and rhythmicity intact (about 23.5 h; 96.9 versus 96.7 per cent rhythmic). There is NO rescue arm, no second allele, no tissue-specific knockdown; a single control background and males only

- **Status**: open · **Tag**: INFERENZA · **Fonte**: Kim et al. 2025, *Scientific Reports*, PMID 39952983 / PMCID PMC11828923, "Genome-wide identification and functional validation of the WW domain containing oxidoreductase gene associated with sleep duration" (PubMed batch 2026-07-05)
- **L'indizio**: WWOX intronic variants (rs16948804/rs4887991) are associated with sleep duration in human cohorts; in Drosophila, loss of Wwox reduces and fragments daytime sleep and increases night-time sleep without abolishing the circadian rhythm. The paper links the phenotype to metabolism/ROS/tau.
- **ABC map**: A=WWOX-LoF · B=stability of sleep/rhythm network-state, metabolism/ROS/tau · C=distal endpoint of network state and possible pre/post-intervention readout · **Statement causale**: `WWOX(loss) —alters→ sleep_architecture/network_state`; `sleep_fragmentation —may_proxy→ network_instability` · **Belief**: medium (human GWAS + fly model; not paediatric WWOX-DEE)
- **Why it matters**: sleep is not a Tier 1/2 WWOX biomarker, but can be a distal network endpoint: useful to monitor window, seizures, fragmentation and response to interventions, especially if integrated with EEG/actigraphy. It is not therapeutic proof.
- **Minimal experiment**: actigraphy/EEG sleep architecture in WWOX-DEE or WWOX rescue model; expected readout = normalisation of duration/fragmentation if WWOX/network state improves.
- **Interconnections**: [[discovery_ledger_current#DL-MOL-001 — NMDAR antagonism as a rescue lever for WWOX-loss bursting|DL-MOL-001]], [[therapeutic_strategies_current#TX-006 — Window protection (time-sensitive variables already active)|TX-006]]

### DL-MECH-014 — RNF138→hnRNPA0→WWOX mRNA→JAK2/STAT3/PD-L1 axis: WWOX as a brake on immuno-oncological signalling
- **Status**: open · **Tag**: ESPANSIONE · **Fonte**: He et al. 2026, *Cell Reports*, PMID 42275215, "RNF138 promotes cisplatin resistance and PD-L1-mediated immune evasion via JAK2/STAT3 activation in nasopharyngeal carcinoma" (abstract PubMed; full text not OA in the run)
- **The lead**: the abstract reports that RNF138 promotes K48-linked ubiquitination of hnRNPA0, destabilizing WWOX mRNA; the loss of WWOX frees JAK2 autophosphorylation → JAK2/STAT3 active → PD-L1, chemoresistance and immune evasion.
- **ABC map**: A=WWOX loss/reduced mRNA · B=JAK2/STAT3 de-repression + PD-L1 · C=JAK/STAT or WWOX mRNA stability as a druggable node · **Causal statement**: `RNF138 —destabilizes→ WWOX_mRNA`; `WWOX(loss) —de-represses→ JAK2/STAT3`; `JAK2/STAT3 —increases→ PD-L1/immune_evasion` · **Belief**: low-medium (oncology, abstract-only, but explicit mechanistic direction)
- **Why it matters**: it does not suggest immunotherapy for the reference genotype; it does, however, name a "WWOX low → JAK/STAT high" axis that may cross neuroinflammation/glia. It becomes a next-search, not a therapy.
- **Safety/BLOCK 1**: JAK inhibitors CNS/pediatric = risk of immunosuppression/infections; any repurposing hypothesis stays **flagged** until a specific neuro-WWOX bridge exists.
- **Interconnections**: [[discovery_ledger_current#DL-MECH-012 — WWOX is a *brake* on inflammatory signalling: its loss de-represses microgliosis/astrogliosis and the cytokine cascade (Aldaz axis, multi-tissue)|DL-MECH-012]]
- **Dated note 2026-11-25 (ADV-265, `CC-20261125-ORCHESTRATOR-ADV265-WORDING-01`, `BATCH_20261125_002`; the source statements blind-checked 2026-11-25, the ADV-231 and ADV-249 pointers not):** the interaction primary (PMID 30154439) was read in part (above); in vivo arms all Wwox-overexpression xenografts; ADV-231 found no neural STAT3-target echo where measurable; the lead's own primary (PMID 42275215) is still unread (publisher 403, no receipt, ADV-249).
- **Update 2026-11-25 (second blind check, `CC-20261125-ORCHESTRATOR-BATCH1-HELDBACK-01`, BATCH_20261125_003; hypothesis level):** in Figures 3 and 4 of the interaction primary the experiments are in transfected 293T cells (Fig 3a, 4a, 4c, 4e) and, by endogenous co-IP, in MCF-10A, MCF-7 and T47D breast lines (Fig 3b, 4b; Fig 4f after Wwox siRNA in MCF-7); no neural cell type appears in the held text (Supplementary Fig 5 legends not held).

### DL-MECH-015 — WWOX/NME2/KAT1/SCD5/oleic-acid axis: ponte immunometabolico verso macrofagi M2
- **Status**: maturing · **Tag**: INFERENZA/ESPANSIONE · **Fonte**: Liu et al. 2024, *J Immunother Cancer*, PMID 39500530 / PMCID PMC11552608, "WWOX tuning of oleic acid signaling orchestrates immunosuppressive macrophage polarization and sensitizes hepatocellular carcinoma to immunotherapy" (🔴 **source note corrected by `CC-20261019-SCIENTIST-A-LIPID-02`:** no receipt and no PAPER record existed for this PMID before 2026-10-19 (CORPUS-STUB-015, not_processed); the first full-text reading is `FTR-20261019-39500530-01`, complete, 22 locators. What it measured: WWOX knockdown or overexpression in four human HCC lines, in conditioned medium, about 1.3-fold more oleic acid with knockdown and 0.6 to 0.8-fold with overexpression, by ELISA and one untargeted metabolomics run, n = 5 versus 5; no germline loss, no neural cell, no tissue or serum lipid measurement; the oleate dose used on macrophages is not stated; the PD-1 resistance arm is confounded with 2.6-fold faster shWWOX tumour growth; the macrophage-depletion arms are all under anti-PD-1; the SCD inhibitor is dual SCD1/5 and was tested in Huh7 models with no shWWOX arm. Human SCD5 has no mouse or rat orthologue in Ensembl (REST query 2026-10-19), so the SCD5 arm of the minimal experiment needs human cells, not a Wwox-null mouse.)
- **L'indizio**: WWOX deficiency increases SCD5 and oleic acid, promotes M2 macrophage polarisation; WWOX interacts with NME2 and modulates KAT1/NME2 acetylation; SCD5 blockade improves anti-PD-1 in the HCC model.
- **ABC map**: A=WWOX deficiency · B=NME2/KAT1/SCD5/OA → macrophage polarization · C=measurable/druggable lipid-immune axis · **Causal statement**: `WWOX(loss) —increases→ SCD5/OA`; `OA —promotes→ M2_macrophage_polarization` · **Belief**: medium for WWOX immunometabolism; low for transfer to the CNS/the reference genotype
- **Why it matters**: strengthens the idea that WWOX regulates immunometabolism and the macrophage/microglial phenotype. SCD5/OA is not yet a target for the reference genotype; it is a bridge to be verified in microglia/astroglia or neuro-WWOX models.
- **Minimal experiment**: in modello WWOX neuro/glia, misurare SCD5/OA e marker M2-like/microgliali; verificare se rescue WWOX normalizza asse lipidico.
- **Interconnections**: [[discovery_ledger_current#DL-MECH-012 — WWOX is a *brake* on inflammatory signalling: its loss de-represses microgliosis/astrogliosis and the cytokine cascade (Aldaz axis, multi-tissue)|DL-MECH-012]]

### DL-MECH-016 — WWOX induction degrada Bcl-XL/Mcl-1 via lisosoma: stress-response e proteostasi anti-apoptotica
- **Status**: open · **Tag**: INFERENZA · **Fonte**: Su et al. 2026, *Cells*, PMID 41677633 / PMCID PMC12897155, "WWOX Induction Promotes Bcl-XL and Mcl-1 Degradation Through a Lysosomal Pathway upon Stress Responses" (🔴 corrected 2026-10-03, `CC-20261003W3-B-AXIS-01`: the previous reading was `partial_fulltext_read` on a text extraction, receipt `FTR-20260920-41677633-01`; the JATS full text with panels and supplement was read on 2026-10-03, receipt `FTR-20261003-41677633-02`, dossier `research/fulltext_dossiers/PMID41677633.md`)
- **The lead**: WWOX induction under stress promotes lysosomal degradation of Bcl-XL and Mcl-1, anti-apoptotic proteins. The paper also mentions links with neurodegeneration, tau and developmental deficits.
- **ABC map**: A=WWOX stress-response · B=lysosomal turnover of Bcl-XL/Mcl-1 · C=proteostasis/apoptosis as readout or risk · **Causal statement**: `WWOX(induction) —promotes→ lysosomal_degradation(Bcl-XL/Mcl-1)` · **Belief**: medium for the cellular axis; low for pediatric neuronal transfer — and **the lysosomal route is pharmacological, not genetic**: no autophagic flux assay (LC3-II, p62, autophagosomes) exists in that paper, the authors themselves ask for the test with RNA interference, and neither Bcl-XL nor Mcl-1 co-immunoprecipitates with WWOX. Panel against text: the text names chloroquine as the lysosomal inhibitor that rescues Mcl-1, Figure S3B shows that NH₄Cl, in the same experiment, does **not** rescue (0.31 and 0.30 against 0.37 at the start; chloroquine 0.90 and 0.88)
- **Why it matters**: useful as a caution: increasing WWOX or manipulating stress/proteostasis may touch apoptosis. Potential experimental biomarker in cells, not an immediate therapeutic target.
- 🔴 **The direction that the lead did not record, attested by the Results text on 2026-10-03** — the approximate magnitudes that follow are read from the panels by the reader, without a persisted panel locator: the receipt declares `figures: captions_only` (integrator amendment, `BATCH_20261003_002`) (`CC-20261003W3-B-AXIS-01`): in that paper, under serum deprivation, **the cell that survives is the one without WWOX**. Viability ~35%→~21% at 72 h in `Wwox+/+` MEFs against a flat ~40% up to 96 h in `Wwox−/−` (Fig 4A); sub-G0/G1 ~21% against ~11% (Fig 4B); mitochondrial membrane potential at ~0.34 of control in `Wwox+/+` and ~0.79 in `Wwox−/−` (Fig 4C); ROS higher in `Wwox+/+` at 6–48 h and **equal to baseline** (Fig 8A). It is a constitutive murine null, not a human allele, and there is no heterozygote arm: the therapeutic caution that follows concerns the **restoration** of WWOX under stress, not its loss.
- ⚖️ **Concordant direction from an independent laboratory and in a neuronal system**: PMID 35984507 (Carvalho 2022) reports that inhibiting WWOX with Zfra1-31 restores mitochondrial homeostasis and the viability of neuronal cells exposed to high glucose — not read here, named as the independent control that this lead did not have.
- 🧪 **Falsifiable this way**: in a neuronal model with the reference genotype class, measure ΔΨm and ROS under stress with and without functional WWOX. If the loss of WWOX protects there too, restoring WWOX is a double-edged move under stress; if it does not protect, the direction is specific to the fibroblast/epithelium and does not transfer.
- **Safety/BLOCK 1**: any Bcl-XL/Mcl-1 modulator is high-risk in paediatrics/CNS; do not propose BH3 mimetics as repurposing for the reference genotype.
- **Interconnections**: [[therapeutic_strategies_current#TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)|TX-003]]

### DL-MOL-006 — Zfra peptide as a WWOX-related neurodegeneration-suppression axis
- **Status**: open · **Tag**: ESPANSIONE · **Fonte**: Chen et al. 2024, *Int J Mol Sci*, PMID 38542478 / PMCID PMC10970703, "Zfra Overrides WWOX in Suppressing the Progression of Neurodegeneration" (already integrated; full text re-read in the batch)
- **The lead**: Zfra is a 31 aa peptide reported as a modulator of neurodegeneration/cancer; it interacts with WWOX and accelerates WWOX degradation, but is proposed by the authors as able to suppress neurodegenerative progression.
- **ABC map**: A=WWOX/Zfra network · B=neurodegeneration/proteostasis/aggregate stress · C=peptide/modulator · **Causal statement**: `Zfra —binds/modulates→ WWOX_network`; `Zfra —may_suppress→ neurodegeneration_progression` · **Belief**: low-medium; literature of a specific strand, transfer to WOREE not demonstrated
- **Why it matters**: it enters as a lead to monitor, not as a therapeutic proposal. The effect "degrades WWOX" is potentially counterintuitive in WWOX-LoF, so it is necessary to understand whether the benefit is WWOX-independent or context-specific.
- **Safety/BLOCK 1**: experimental peptide, no useful pediatric/CNS profile; does not rise to Layer 9.
- **Interconnections**: [[therapeutic_strategies_current#TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)|TX-003]]

### DL-MECH-018 — Full-length WWOX interactome: DVL2/Wnt + endomembrane trafficking + Acetyl-CoA metabolism as an experimental hub
- **Status**: maturing · **Tag**: DATO (interactome/pathway in HEK293T) + INFERENZA (transfer to the reference genotype) · **Fonte**: Hussain et al. 2018, *Frontiers in Oncology*, PMID 30619736 / PMCID PMC6300487 / DOI 10.3389/fonc.2018.00591; local dossier `staging/dossier_30619736_WWOX_interactome.md`. This is probably the primary source behind [[claim_registry_current#CLAIM 026]] / `CORPUS P182`.
- **L'indizio**: TAP-MS with full-length WWOX SFB-tag identifies 216 high-confidence binding partners. Top interactors: **DVL2** (score 1.07), WBP2, DHRS13, HIRIP3, **SEC23IP**, **VOPP1**, AMOT, DVL1, VARS2, **SCAMP3**. Co-IP/GST-pulldown confirm direct binding of WWOX with SEC23IP, SCAMP3 and VOPP1; pathway enrichment: branched-chain amino-acid degradation, glycolysis/gluconeogenesis, pyruvate metabolism, fatty-acid degradation, converging on **Acetyl-CoA**.
- **ABC map**: A=WWOX-LoF/variants of the reference genotype · B=loss of full-length scaffold at DVL2/Wnt nodes + ER/Golgi/endosomal/lysosomal trafficking + Acetyl-CoA metabolism · C=experimental readouts and downstream targets: DVL2/β-catenin localization, SEC23IP/SCAMP3/VOPP1 trafficking, HIF1A/glycolysis, BCAA/fatty-acid/Acetyl-CoA metabolites.
- **Causal statement**: `WWOX_full_length —binds→ DVL2/DVL1 + SEC23IP/SCAMP3/VOPP1`; `WWOX_interactome —enriches→ trafficking/metabolic_Acetyl-CoA_pathways`; (inferred) `WWOX(loss) —disorganizes→ endomembrane-metabolism coupling` · **Belief**: high for DATO interactome in cells; medium for transfer to neuro-WWOX; medium-high as support for CLAIM 026.
- **Why it matters**: the reference genotype has two variants that converge on the SDR domain, but Q230P probably destabilizes the whole protein: if the residual protein is low, not only the SDR activity is lost, but also the WW/full-length scaffold that engages DVL2 and endomembrane trafficking. This paper therefore makes BIO-001 (WWOX protein quantity/stability) even more central: it decides whether the scaffold functions potentially spared by the mutated domain are in fact lost through global instability.
- **Minimal experiment**: on donor-derived-derived fibroblasts/LCL/iPSC: (1) Western WWOX ± proteasome/lysosome inhibitors; (2) DVL2 subcellular localization/β-catenin nuclear readout; (3) targeted panel of BCAA/fatty-acid/pyruvate/Acetyl-CoA proxy metabolites; (4) if iPSC-neurons are available, compare ER/Golgi/endosome trafficking (SEC23IP/SCAMP3/VOPP1) pre/post WWOX rescue.
- **Workshop**: DGIdb/GraphQL confirms that DVL2/WWOX are not easily druggable directly; the druggable downstream nodes remain HIF1A, GSK3B, JAK2/STAT3/IL6, but here the main value is **biomarker/readout selection**, not a ready drug.
- **Interconnections**: [[claim_registry_current#CLAIM 026]], [[discovery_ledger_current#DL-MECH-005 — Biallelic convergence on the SDR/oxidoreductase domain: the metabolic axis (P5) is mechanistically central for the reference genotype *in particular*|DL-MECH-005]], [[discovery_ledger_current#DL-MECH-008 — The anti-Wnt function of WWOX is WW-scaffold (DVL2 sequestration), not enzymatic → potentially *spared* by the SDR variant of the reference genotype|DL-MECH-008]], [[discovery_ledger_current#DL-MOL-003 — Wnt axis: direction RESOLVED (WWOX-loss → HYPER-activation) → lever = Wnt INHIBITION; ⚠️ lithium CONTRAINDICATED by the mechanism|DL-MOL-003]], [[biomarker_candidates_current#4. TISSUE ACCESSIBILITY MAP]]
- 🔵 **Append-only correction, 2026-09-26 (`B3`):** `PMID 30619736` supports WWOX–SEC23IP/SCAMP3 co-association through co-IP of overexpressed proteins and pull-down from lysate; it does not demonstrate direct purified binding. In that paper VOPP1 has no pull-down; the independent binding is treated in `PAPER 103`. The convergence of the metabolic pathways on Acetyl-CoA is KEGG topology, not an experimental measurement of a hub. The opening sentences that speak of direct binding or an experimental hub are superseded.

## Learned heuristics (compounding of the method)
| ID | Euristica | Nata da |
|----|-----------|---------|
| H-001 | In a multi-gene cohort, the discovery value for WWOX is often not "WWOX is there" but the **contrast** with the other genes: what works for them and *why not* for WWOX → isolates the WWOX-specific lever. | DL-REPO-001 |
| H-002 | A "neighbouring" gene in the cohort (here GRIN2A) can provide **human-genetics corroboration** for a mechanism seen only in an animal model (Breton) → raises an IPOTESI to INFERENZA without a new experiment. | DL-MECH-002 |
| H-003 | **In-silico tool by variant type**: missense → AlphaFold3/AlphaMissense/ΔΔG (structure/folding); splicing → SpliceAI/Pangolin/MMSplice (transcriptional outcome); PPI → AF3-multimer. The predictive output is always a **generating IPOTESI**, never DATO: it serves to *name* a wet readout (protein/activity/transcript in donor-derived fibroblasts), which is the real biomarker. | DL-BIO-001/002, DL-MECH-006 |
| H-004 | **Map the variants onto the protein domains** before choosing the tool: where they fall (catalytic vs scaffold) changes both the prevailing mechanism and the class of sensible therapy. The convergence of alleles on the same domain is itself a discovery (it raises the priority of that domain's pathway). | DL-MECH-005 |
| H-005 | **Resolving the direction CAN overturn a candidate, not only confirm it**: for MOL-003 I had named lithium (GSK3β-i); once the direction was fixed (WWOX-loss → Wnt hyperactive), lithium turns out to be *worsening* and the correct candidate is a Wnt *inhibitor*. The direction gate is not bureaucracy: it prevents a harmful intervention. Always fix the direction with ≥2 sources **before** naming a drug. | DL-MOL-003 |
| H-006 | **Map the residue's domain onto the known active site** (not only onto the domain): Q230 is in the SDR domain but is *not* catalytic (catalysis = S281/Y293/K297) → the effect is folding destabilization (unstable protein), not direct catalytic loss → this changes the biomarker readout (stability/abundance, not activity). | DL-BIO-001 |
| H-007 | **A downstream function is relevant to the patient only if they really lose it**: Wnt control is WW-scaffold; if the variant is SDR, that function is lost *only* if the protein is globally unstable → every downstream axis must be conditioned on the residual-protein data point, not assumed. | DL-MECH-008 |
| H-008 | **Gene replacement = genotype-agnostic → decouples the therapy from the variant**: delivering a healthy copy bypasses the mutation, so its efficacy **does not depend** on the donor-derived hypomorphic/residual state (unlike CRISPRa/chaperone/small-molecule, which require residual protein). Corollary: for replacement the bottleneck is not the variant but **timing** (window) and **biodistribution/dose**; for variant-dependent levers the bottleneck is BIO-001 (how much residual protein). Classifying every therapeutic lead on this axis clarifies *which data point is needed* for each. | DL-MOL-005, DL-MOL-004 |
| H-009 | **The supplemental is often the mine of design principles**: the decisive quantitative advances (dose-response, role of the WPRE, promoter comparison, P1–P5 window) were **only** in figures S1–S8, not in the abstract. And comparing the primary supplemental against the same group's review can uncover a **framing contradiction** ("WPRE removed to avoid overexpression" vs S3 "WPRE raises 3–16.7×") that is itself a nugget (the dose↔safety trade-off). | DL-MECH-009 |

## Next-search agenda (curriculum — ordered by expected gain)
| ID | Query/target | Perspective | Which lead it comes from | Priority | Status | Outcome |
|----|--------------|-------------|---------------------|----------|--------|-------|
| NS-001 | Full text Riccardi 2026 (find-fulltext / e-mail to author Milh-Villard, Marseille) → WWOX case details: variant, BS timing, outcome, drug response | electrophysiology/clinical | MECH-001/003, REPO-001 | **high** | open | — |
| NS-002 | `WWOX AND (NMDA OR NMDAR OR memantine) AND (hyperexcitability OR bursting OR rescue)` | farmacologica | MOL-001 | **alta** | **done** | 49 hit; pescato modello organoidi WOREE (PMID 34268881) → MECH-007, MOL-003 |
| NS-003 | Breton 2021 full text (it is the CLAIM papers 210) → exact conditions in which NMDAR/gap-junction block abolishes the bursting | electrophysiology | MOL-001/002 | high | open | not found by name via PubMed (it is "papers 210" via the Obeid review); retry with find-fulltext |
| NS-011 | Contact/evaluate the **Aqeilan** group (Haifa): can the WOREE organoid model host the NMDAR (MEA) and Wnt (CHIR) tests? does electrophysiology already exist? | experimental/collab | MECH-007, MOL-001/003 | **high** | open | — |
| NS-012 | `WWOX AND Wnt`/`beta-catenin` → direction of the Wnt defect | pharmacological | MOL-003 | **high** | **done** | RESOLVED in a cancer context: WWOX-loss → Wnt **hyper-active** (Bouteille 2009/Li 2012/Celebi 2020). Lithium reversed to contraindicated; candidate = Wnt inhibitor. Remains to be confirmed in the neuron → NS-013 |
| NS-013 | Full text of the WOREE organoids (PMID 34268881, EMBO Mol Med, **open access PMC**) → is the Wnt dysregulation hyper or hypo in the developing neuron? nuclear β-catenin status? | structural/experimental | MOL-003, MECH-008 | **high** | open | — |
| NS-014 | Recuperare score **AlphaMissense** puntuale per WWOX p.Q230P (Ensembl VEP / dbNSFP / AlphaMissense table) — output numerico, non stima | strutturale | BIO-001 | media | open | — |
| NS-015 | KG esterni (Open Targets/DRKG) + AdisInsight (se autorizzato): **inibitori Wnt/tankyrase** approvati o in trial con profilo pediatrico | farmacologica | MOL-003 | media | open | — |
| NS-004 | `GRIN2A AND WWOX` / expression of NMDAR subunits (GluN2A/2B) in WWOX-null models | genetics | MECH-002 | medium | open | — |
| NS-005 | `WWOX AND (SNARE OR synaptic vesicle OR SNAP25 OR syntaxin)` interattoma | genetica | MECH-004 | bassa | open | — |
| NS-006 | KG esterni (Open Targets/DRKG): farmaci approvati su GRIN2A/NMDAR con profilo pediatrico | farmacologica | MOL-001 | media | open | — |
| NS-007 | Run AF3 + AlphaMissense + ΔΔG (FoldX/Rosetta) on **WWOX-WT vs p.Q230P**; check whether Q230 is a catalytic/NAD-binding residue of the SDR domain | structural | BIO-001, MECH-005/006 | **high** | open | — |
| NS-008 | SpliceAI/Pangolin/MMSplice on **c.1057-2A>G** → exon 9 skipping score and predicted outcome (PTC/NMD vs cryptic site) | structural/genetic | BIO-002 | **high** | **done (in-silico)** | 2026-07-04: SpliceAI DS_AL 0.96 (acceptor-loss) / DS_AG 0.64 (cryptic +8) / MaxEntScan Δ-7.95 → null-like exon 9. Cryptic-site branch confirmed. Remainder: wet RT-PCR for quantitative outcome (skipping vs cryptic vs NMD) |
| NS-009 | Lit.: phenotype of WWOX variants in the **SDR/missense** domain (Johannsen 2018, Weisz-Hubshman 2019) vs null variants — is there a genotype(domain)-phenotype correlation? distinct metabolic axis? | clinical/genetic | MECH-005 | medium | open | — |
| NS-010 | AF3-multimer **WWOX–ATM** (WT vs Q230P) + DDR assay (γH2AX/comet) as a second biomarker in fibroblasts | structural/functional | MECH-006 | medium | open | — |
| NS-016 | **First-in-human WWOX gene therapy** (Aqeilan lab, Jun 2026, register FT-012): which construct (dose, ±WPRE, promoter, route), which enrollment **age/onset criteria**, which endpoint? (ClinicalTrials.gov / press / AdisInsight if authorized) | clinical/pharmacological | MOL-005, MECH-009/011 | **high** | **done (part.)** | Jun 2026: first patient = WOREE **infant** (seizures from ~6 wk), intracerebral AAV9-WWOX, **compassionate use** (Dr. Orenstein); **FDA application within ~2 months**. Confirms early window (consistent with MECH-011). Exact age/outcome + follow-up → still to be retrieved (no data on an older child) |
| NS-017 | The WWOX-dependent **neuron→OPC mediator** (non-cell-autonomous signal that matures oligodendrocytes): WWOX-dependent neuronal interactome/secretome → possible non-genetic druggable target for myelin | genetic/pharmacological | MECH-010 | medium | open | — |
| NS-018 | Does **any** WWOX gene therapy datum (or related DEE: CDKL5, STXBP1) exist with **delayed/post-onset** treatment in a mature animal? how much rescue is lost with timing? | clinical/experimental | MECH-011 | **high** | open | — |
| NS-019 | Full text main OMTA vol 34 (paywall/not yet on PubMed): primary **ECoG/SWD** data (quantitative electrophysiological rescue) + any dose-dependent behavioural/cognitive readout. — via find-fulltext / foundation route / corresponding-author request | electrophysiology/clinical | MOL-005, CLAIM 011 | medium | open | — |
| NS-020 | **Contact the corresponding group of the P47T work** (corresponding author, via public institutional channels) — it is the fastest route to the compound name and the status of the test in Wwox^P47T | collaborative | REPO-002 | **high** | open | — |
| NS-021 | Identify drug + "Zhang/Baylor trial": (a) ask the WWOX Foundation for the name of the Aldaz grant ~25k USD; (b) cross-check Baylor co-authors of the SCAR12 paper = **Noebels/Seo (Neurology)** — verify whether the remembered "Zhang" is from that group or a separate trialist; (c) ClinicalTrials.gov "Baylor Zhang" for neuro-inflammatory disease | clinical/pharmacological | REPO-002, MECH-012 | **high** | **done (part., negative)** | ClinicalTrials.gov: the only "Zhang"/Baylor = **oncological** (Jun Zhang, lenalidomide NSCLC, Ph1, NCT02018523; Xiang Zhang, sitravatinib TNBC, Ph2, NCT04123704). NO neuro-inflammatory repurposing trial. Weak note: lenalidomide (IMiD) has anti-TNF/anti-neuroinflammatory properties → possible thread but it is Ph1-oncological, unlikely to be that one. **Conclusion: drug NOT identifiable from public sources → direct Aldaz contact remains (NS-020)** |
| NS-022 | Clarify whether the **anti-inflammatory brake of WWOX** is WW-scaffold or SDR-dependent (relevant for the reference genotype, which has SDR variants, not WW1 like Aldaz's P47T) | structural/mechanistic | MECH-012, MECH-006 | medium | open | — |
| NS-023 | Costruire pannello biomarker sperimentale da interactome WWOX: WWOX protein/stability + DVL2/β-catenin localization + SEC23IP/SCAMP3/VOPP1 trafficking + metaboliti BCAA/fatty-acid/pyruvate/Acetyl-CoA proxy | biomarker/metabolica | MECH-018, BIO-001, MECH-005 | **alta** | open | — |
| NS-024 | Distinguish in donor-derived-derived samples "SDR-only loss" vs "whole-protein scaffold loss": Western WWOX, proteasome/lysosome rescue, DVL2 localization, SDR-linked activity/metabolites | structural/functional | MECH-018, MECH-008, TX-003 | **high** | open | — |

## Process reflections (what works, dead ends)
| Date | Hop/paper | What gave the best leads | Dead end (do not reopen) | To do differently |
|------|-----------|------------------------------|------------------------------|----------------------|
| 2026-06-28 | Riccardi 2026 (abstract-only) | The **contrast** with the existing registry (Breton), not the isolated paper. The KCNQ2-vs-WWOX difference generated the NMDAR lever. | Treating "WWOX is cited" as a discovery: it is only context. | Retrieve the full text *first* (NS-001): BS timing and WWOX-specific drug response are what is missing for MECH-003 and REPO-001 to mature. |
| 2026-06-28 | Genetic report of reference (no paper) | Starting from the **donor-derived genotype** + domain map generated *feasible* BIO leads (fibroblast assays) more translatable than the cues from cohorts. The convergence of the two alleles on the SDR domain is the nugget. | Expecting AlphaFold to give the biomarker: it gives only the IPOTESI; the biomarker is the wet readout that it names. | Actually run NS-007/008 (models) to mature BIO-001/002 from IPOTESI to INFERENZA; verify in the currents how much P5 is already a priority. |
| 2026-06-28 | Wnt+catalysis hop (PubMed, multi-source) | Resolving a **direction** produced more value than a new lead: it *overturned* the candidate lithium→inhibitor (H-005) and conditioned the Wnt axis on the residual-protein data point (MECH-008). The map of the **catalytic site** reclassified Q230 from "catalytic" to "structural" (H-006), changing the readout. | Assuming that "dysregulated pathway" implies the direction of the fix: almost never true. Transferring the cancer→neuron direction without verification (conflict flagged, NS-013). | Retrieve the organoid full text (NS-013, it is open access PMC) to confirm the Wnt direction in the right context *before* naming specific Wnt inhibitors. |
| 2026-07-03 | Obeid/Aqeilan 2026 OMTA gene therapy (supplemental S1–S8 + 2021 proof-of-concept full text) | The **supplementals** gave all the quantitative design principles (dose, WPRE 3–16.7×, promoters, P1–P5 window) — the abstract was not enough (H-009). The strongest nugget is not "the therapy works" (already at CLAIM 011) but **why it is robust for the reference genotype despite its variants**: replacement = genotype-agnostic (H-008). And the **review↔supplemental contradiction** on the WPRE = dose/safety trade-off. | Treating the paper as "only a confirmation of CLAIM 011": it would have lost the design principles and the gap-timing, which are the real decision value for the reference genotype. | Pursue NS-016/018 (age of the first-in-human + does post-onset rescue exist?) — it is **the** question that decides the real relevance for the reference genotype, more than any other datum of the paper. |

## Discarded leads (so they are not re-evaluated)
| Source | Idea | Why discarded |
|-------|--------|-----------------|
| Riccardi 2026 | DPM1/PIGO (glycosylation/GPI) as a WWOX axis | Link to WWOX too tenuous, no convergence in the current files; re-evaluate only if a lipid-glycosylation axis emerges |

---

## Change-log

Moved **verbatim** to [`discovery_ledger_history.md`](discovery_ledger_history.md) on
2026-10-20: it is a dated action log, read on demand and never a source of a lead's
current state. A new row is appended there; a new lead is appended here.

## Run 2026-07-05 — leads from the 50-study list (autopilot)

> Deep-dive of the only 2 papers truly NEW and WWOX-central in the list (the other 48 already tracked or noise/locus-GWAS). Read-only on the 4 currents; promotion only via CC.

### DL-MECH-017 — WW2 as an intramolecular chaperone that stabilizes WW1 (reinforces the stabilizer/proteostasis rationale)
- **Status**: open · **Tag**: DATO (structural mechanism) + IPOTESI (therapeutic extension)
- **Fonte**: Rotem-Bamberger et al. 2022, J Biol Chem (PMID 35716775, PMC9293652) — *nuovo, non era a registro*
- **Finding (DATO)**: with CD/NMR + urea denaturation, **WW1 is folded only in the WW1–WW2 tandem, not isolated** → the **WW2 domain acts as an intramolecular chaperone** that stabilizes WW1 and improves its affinity for the PPxY motifs of the partners. The first tryptophan stabilizes the domain, the second mediates the binding.
- **Statement causale**: `WW2 —stabilizes→ WW1_fold —enables→ PPxY_partner_binding`
- **Relevance to the reference genotype / interconnections**: conceptually reinforces the **proteostatic rescue/stabilizers** lever already tracked ([[therapeutic_strategies_current#TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)|TX-003]], *CC-2026-07-04-004 (private commit queue)*): WWOX *natively* uses intramolecular stabilization of the folding → a pharmacological chaperone/stabilizer on a destabilized variant (like Q230P in the SDR domain, or P47T in WW1) is mechanistically plausible. **NB**: here the domain is WW1/WW2 (interactome), Q230P is SDR (enzyme) → transfer is ESPANSIONE, not proof. **Belief**: medium.
- **Esperimento**: stability assay (Tm/urea) on WWOX-Q230P ± small stabilizers. ⚠️ *Updated after the repair of 2026-07-14:* the P47T read-across bench is **withdrawn** — P47T is a **comparator**, **not** a transfer route (normal protein, WW1/PPxY defect).
⚠️ *Append-only correction 2026-09-28 (`BATCH_20260928_007`, census decision-A1 `L2` site 5, `CC-20260928-A1-RESIDUE-01` §4; the text of the entry above is not modified):* where this entry says *(normal protein, WW1/PPxY defect)* read *(protein **present, not quantified**; **PPPY in vitro** binding defect)* — the canon ([[claim_registry_current#CLAIM 007]], [[discovery_ledger_current#⭐ DL-MECH-033 — The WWOX allelic series: **protein quantity does not predict severity. Residual function matters.**|DL-MECH-033]]) already says the narrowed version: abundance judged *«based on visual inspection»* in a single patient, without densitometry; binding measured **in vitro against a single PPPY peptide**.

⚠️ *Append-only correction 2026-12-21 (ADV-795, ADV-798, ADV-800; the text of the entry above is not modified):* where this entry says *with CD/NMR + urea denaturation* read *a two-condition tryptophan-fluorescence contrast, native buffer versus 6 M urea, one point per construct* (Methods, "Protein fluorescence"; Fig. 2A legend, as quoted in `ADV-794_result.md`). The paper reports no urea series, no midpoint, no *m*-value and no ΔG, and no replicate statement was found for it. "WW1 is folded only in the tandem" is the paper's own sentence and stands as a qualitative contrast with no magnitude; what the CD and NMR add to it was not re-read here. No wild-type tandem urea midpoint is published, so the *stability assay (Tm/urea)* on WWOX-Q230P has no published urea comparator and needs its own wild-type arm; it stands as a proposal. A thermal comparator does exist for the WW constructs in PMID 22634283 (DSC; figure depth, article body not held, values read off axes at about ±0.5 °C, nothing printed by the paper): isolated WW1 about 54 °C with a small peak, isolated WW2 about 61 °C, and the wild-type WW1–WW2 tandem as one dominant peak near 57–58 °C inside WW2's range, so it does not report on WW1 separately (`ADV-798_result.md`). *Provenance correction, 2026-12-22 (`BATCH_20261222_003`, from IT):* where this says the article body of PMID 22634283 is not held, that was true of the undated filename only. The body is held as `files/fulltext/PMID22634283_McDonald2012_PMC_20261221.html` and the efetch XML beside it (saved 2026-12-21 23:49Z). Nothing stated above was re-checked against it by this correction.

### DL-MOL-007 — Systematic failure of symptomatic ASMs in severe WOREE → priority to disease-modifying levers
- **Status**: open · **Tag**: DATO (reported drug-resistance profile) + INFERENZA (strategic implication)
- **Fonte**: Riva et al. 2022, Front Pediatr (PMID 35573960, PMC9100683) — *nuovo, non era a registro* — caso WOREE compound-het (p.Arg264* + delezione esone 6)
- **Finding (DATO)**: in severe WOREE, **ineffective**: valproate, vigabatrin, clonazepam, clobazam, levetiracetam, rufinamide, CBD, phenobarbital, nitrazepam, **3 cycles of ACTH**, **ketogenic diet**. Up to 50 seizures/day. + WWOX-KO → **↓ GABA synthesis** + loss of hippocampal GABAergic interneurons and Purkinje cells; hNPC → impaired cytoskeleton → disrupted neuronal migration.
- **Statement**: `WOREE_null —refractory_to→ symptomatic_ASM` ; `WWOX-LoF —reduces→ GABA_synthesis` (corroborates [[meta_gaba_paradox_current]])
- **Relevance to the reference genotype / implication (INFERENZA)**: the symptomatic therapeutic load has a low expected yield in the severe phenotype → **confirms the strategic priority of the mission** toward *disease-modifying / mechanism-targeted* levers (defect correction, window protection, proteostatic rescue) rather than yet another ASM. The GABA datum reinforces the GABA axis as a target. **Belief**: high on the ASM datum, medium on the implication.
- **Discipline note**: the WOREE neuroimaging pattern (delayed myelination, vermis hypoplasia, leukomalacia-like) is a **Tier 3 clinical endpoint** → [[clinical_monitoring_endpoints_current]], NOT a WWOX biomarker.
- 🔵 **Append-only correction, 2026-10-03 (`CC-20261003-A-VIGABATRIN-01`, reading `FTR-20261003-35573960-01`):** phenobarbital and nitrazepam are not reported as *ineffective* but as suspended for adverse events (*«determined adverse events such as extreme drowsiness or increased secretions»*). Vigabatrin, listed among the ineffective ones, remains among the current ASMs. Identity record now proposed: [[paper_registry_current#PAPER 133]].

### Change-log
- 2026-07-05 — Added DL-MECH-017 (WW2 chaperone, PMID 35716775) + DL-MOL-007 (ASM-resistance WOREE + GABA, PMID 35573960) from the autopilot run on the 50-study list. Both papers are new → proposed to PAPER via CC staging.

### DL-MECH-032 — WWOX is a GSK-3β-binding protein via a GID motif (golden needle from a "noise" paper on SARS-CoV-2)
- **Status**: open · **Tag**: DATO (WWOX∈GID-proteins) + INFERENZA (implication for the reference genotype) + ESPANSIONE (repurposing)
- **Fonte**: Yook et al. 2022, Mol Cells (PMID 36572560, PMC9794558) — paper on phosphorylation of the SARS-CoV-2 nucleocapsid, classified as "noise" at triage. *It demonstrates the rule "every study is gold".*
- **Finding (DATO, cited in the paper)**: the alpha-helix motif **GID (GSK-3 interacting domain, L/FxxxL/AxxRL)** is present in many endogenous proteins that bind GSK-3β — explicitly **Axins, FRATs, WWOX, GSKIP**. GSK-3β is druggable (GSK-3 inhibitors suppress viral replication → GSK-3β is rate-limiting).
- **Causal statement**: `WWOX —binds(via GID)→ GSK-3β` (structural-motif DATO); (INFERENZA) `WWOX-LoF —dysregulates→ GSK-3β_activity` → touches [[meta_prenatal_structure_current]] (GSK3β/Tau axis already in the WM)
- **Disease relevance / implication**: if WWOX is a partner/regulator of GSK-3β (Axin class), its loss in the reference genotype may **dysregulate GSK-3β** — an already druggable node (**lithium, GSK-3 inhibitors**) → candidate **repurposing/compensation lever** downstream of the loss of WWOX. To be verified: direction of the effect (does WWOX activate or inhibit GSK-3β?) and whether the GID lies in the WW or SDR domain of WWOX (relevant for Q230P/P47T). **Belief**: medium-high on the binding (consolidated literature datum cited), medium on the therapeutic implication.
- **Esperimento**: (in-silico) map the GID motif on WWOX (sequence/structure) and check its integrity in Q230P; (literature) retrieve the primary WWOX–GSK-3β works (e.g. Chang group) for the direction of the effect; (wet) GSK-3β activity in donor-derived fibroblasts ± inhibitor.
- **Interconnections**: [[meta_prenatal_structure_current]], [[discovery_ledger_current#DL-MOL-001 — NMDAR antagonism as a rescue lever for WWOX-loss bursting|DL-MOL-001]] (rescue levers), possible new TX (lithium/GSK-3i) to be evaluated in [[therapeutic_strategies_current]] with the gate of the skill `legend-safety-triage`.
- 🔵 **Append-only correction, 2026-11-25 (IT, from SCI's ADV-249 reading; receipt `FTR-20261125-36572560-01`, partial: figures from captions only, supplements not opened).** This 2022 paper only lists WWOX among GID-motif proteins; binding and direction rest on Wang 2012 (CLAIM 035). No repurposing inference follows from this paper. It contains **no WWOX experiment**: WWOX is cited from other work, and the paper's own result is that the SARS-CoV-2 nucleocapsid binds GSK-3β through such a motif without changing GSK-3 activity or Wnt output, so the motif alone says nothing about direction. The two questions this lead left open (direction, which domain) have an answer in the completely read primary on file (PAPER 056, CLAIM 035: binding through the SDR domain, with inhibition). Not re-read by IT. Record: `drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv249_unread_lead_primaries_sci_20261125/`.

---

## Run 2026-07-09 — batch storico 50 studi (2016–2018)

### DL-BIO-005 — Pannello funzionale WWOX–HIF1α/GLUT1/PKM2 + alanina
- **Status:** open · **Tag:** INFERENZA/IPOTESI · **Fonti:** Abu-Remaileh 2018 (PMID 29724996), Teslovich 2018 (PMID 29481666), Bunai 2018 (PMID 29164763).
- **Lead:** WWOX loss increases HIF1α and glycolytic targets in the liver; TMEM207 can make WWOX ineffective by sequestering its interaction with HIF1α; an intronic WWOX variant is associated with serum alanine but does not replicate significantly.
- **ABC map:** A=WWOX-LoF · B=HIF1α/glycolysis/partner-dependent functional state · C=HIF1α, GLUT1, PKM2, lactate/alanine as a combined readout.
- **Statement:** `WWOX(loss or functional sequestration) —increases→ HIF1α/GLUT1/glycolytic_state`; `alanine —may_report→ systemic_metabolic_state` · **Belief:** medio per HIF1α in modelli non-CNS; basso per alanina come marker WWOX.
- **Esperimento:** donor-derived fibroblasts/LCL/iPSC WT/Q230P/KO ± rescue; total WWOX/half-life + PLA/co-IP WWOX–HIF1α + HIF1α/GLUT1/PKM2/lactate/alanine. No validated biomarker.

### DL-BIO-006 — circRNA KIRKOS + exosomal WWOX mRNA as a liquid readout of the locus
- **Status:** open · **Tag:** IPOTESI · **Fonti:** O'Leary 2017 (PMID 29108237), Xu 2017 (PMID 29100284).
- **Lead:** KIRKOS-71/73 derive from WWOX exons and respond to stress in a cell-type-specific way; WWOX mRNA is technically detectable in oncological serum exosomes.
- **ABC map:** A=WWOX locus · B=back-splicing/EV export · C=ddPCR of KIRKOS junction + WWOX isoforms in EV/LCL/fibroblasts.
- **Guardrail:** it does not directly measure Q230P nor the exon 9 splice; peripheral/tumour signal and EV normalisation are open problems. **Belief:** low-medium as an assay, low as a CNS proxy.
- **Esperimento:** EV purity + spike-in; ddPCR KIRKOS/WWOX full-length/allele-specific; correlation with WWOX protein and function.

### DL-MECH-023 — WWOX steers adaptive-vs-terminal UPR under ER stress ⚠️ (qualified 2026-10-03, CC-20261003-C-APOPTOSIS-DIRECTION-01: Figures 5c-5e of Janczar 2017, which carry the IRE-1 thesis, bear no significance marker, and the absolute viability increase produced by KIRA6 is the same in the WWOX-positive and WWOX-null clone — about 0.19 versus about 0.18 — so the stated attenuation is a fold-change artefact; the paper also explicitly states that PERK activation does not change with WWOX status)
- **Status:** open · **Tag:** oncological DATO + INFERENZA for the reference genotype · **Fonte:** Janczar 2017 (PMID 28749468).
- **Lead:** bidirectional rescue/knockdown links WWOX to paclitaxel/tunicamycin-induced death with GRP78, IRE1, PERK/eIF2α, JNK/p38 and BCL-xL:BAX; no physical WWOX–GRP78/JNK interaction demonstrated.
- **Statement:** `WWOX_state —biases→ ER_stress_outcome(adaptive_vs_apoptotic)` · **Belief:** medium in the tumor, low-medium in the neuron.
- **Why it matters:** Q230P misfolding makes UPR/proteostasis a priority panel, but the goal in the CNS is to preserve survival, not to reproduce tumour apoptosis.
- **Esperimento:** time-course GRP78, XBP1 splicing, p-PERK/p-eIF2α/ATF4/CHOP, BCL-xL:BAX, caspasi/viability in isogenici WT/Q230P/KO ± rescue.
- 🔴 **TENSION NOTED — 2026-10-26 (`CC-20261026-SCIENTIST-A-LUCASCLARKE-01`, `BATCH_20261019_018`; fly result, NOT WWOX-DEE EVIDENCE).** Janczar 2017 states that PERK activation does not change with WWOX status (an ovarian cancer line under drug-induced ER stress). The published Lucas-Clarke 2026 article ([[paper_registry_current#PAPER 567]]) reports, in a *Drosophila* Abeta42 model with partial neuronal *Wwox* RNAi, an Atf4 immunofluorescence rise (P = 0.0022, n = 6 brains) that its authors read as specific upregulation of the PERK-Atf4 branch. PERK and eIF2α phosphorylation were not measured; Atf4 rose only with Abeta42 present (no rise in the LacZ background, Supp Fig 5E); Xbp1 splicing was unchanged. The two are not a contradiction in kind (different species, cell type and stressor; one measures PERK activation, the other an Atf4 reporter) but they point in opposite directions on whether *WWOX* loss engages the PERK arm: a **tension, not resolved**, and the experiment named above (p-PERK/p-eIF2α/ATF4) is the one that separates them. An **exploratory** transcript test in the one WWOX-knockout human organoid dataset on hand (GSE156243, four KO against two WT libraries, one laboratory, no amyloid) found the ATF4/ISR target set lower than chance (P = 0.0005, uncorrected for the nine sets tested; `research/drug_repurposing/gse156243/prediction_isr_ldh_chain_20261026.md`); that is not evidence against the fly result, because the organoid carries no Abeta42 and a transcriptome does not see ATF4 translation or eIF2α phosphorylation. Status and belief unchanged.
- 🔴 **Supplement disagrees with the text — 2026-11-25 (ADV-279; SCI reading of PMID 28749468, not re-derived by IT; NOT WWOX-DEE EVIDENCE).** The paper's own supplementary PERK panel (Supplementary Figure 6, labelled «p PERK») does not show induction by paclitaxel (image reading: stronger in untreated than in treated lanes), against the text's «increase of phosphorylation … in all cell lines»; the antibody number differs between legend and text and whether it is phospho-specific cannot be told from the files. Do not use this paper for a PERK-branch direction in either sense, including the Janczar side of the tension above. `DL-METH-114` and `DL-THER-115` unchanged.

### DL-MECH-024 — WWOX–BRCA1/WW1 regulates end-resection and DSB repair pathway choice
- **Status:** maturing · **Tag:** DATO oncologico + INFERENZA · **Fonti:** Schrock 2017 (PMID 27869163), Schrock 2017 review/experiments (PMID 27773744).
- **Lead:** WWOX loss aumenta HDR/SSA e RPA32/RAD51, riduce NHEJ/alt-NHEJ; WW1 mutante perde BRCA1 binding, SDR Y293F no.
- **Statement:** `WWOX-WW1 —binds→ BRCA1 —limits→ end_resection/HDR`; `WWOX(loss) —alters→ DSB_pathway_choice` · **Belief:** medium-high in the cellular system.
- **Transfer to the disease model:** Q230P is SDR, so do not assume direct loss of the WW1 interface; the global instability of the protein may however reduce the branch. Main use = stress/GT assay, not therapy.
- **Esperimento:** WWOX abundance + γH2AX/RPA32/RAD51 + DR-GFP/NHEJ reporter in WT/Q230P/KO, separating proliferating progenitors and neurons.
- 🔵 **Append-only correction, 2026-09-27 (wave-2 `provenance`, from `CC-20260913-27869163-01` §2 and `CC-20260913-35409089-01` §3; complete readings `FTR-20260913-27869163-01`, 67 locators STRICT PASS, and `FTR-20260913-35409089-01`, 61 locators STRICT PASS).** Four clarifications, no deletion. **(1)** In PMID 27869163 the end-resection is not measured: there is no resection assay, and the clause «regulates end-resection» rests on RPA32/Rad51 foci counts plus the authors' hypothesis — `PREMISE: INFERENZA`. The direct measurement exists elsewhere, in PMID 35409089, by SMART assay in the mouse: *«ssDNA lengths at 1 h were significantly longer in IR-treated KO than WT MEFs, with long resected ssDNAs (5–10 μm) constituting ~50% of measured fibers, while ssDNAs are still short in WT cells (1–2 μm)»* (Results 2.x, Figure 4A), with elevated pRPA32-S4/S8 foci at 0.5 h and increased chromatin loading. **(2)** The foci correlate is tighter in time than the entry lets on: RPA32 reverses at 3 h, Rad51 already differs at 0 h *before* irradiation, and the Brca1 pair at 1 h has non-overlapping SE bars **without** a significance marker while three other pairs of the same figure carry one. **(3)** The localization on `981PPLF984` does not hold on the mutants of the paper itself (residue 981 falls only in ΔM2, ΔM1 loses the binding anyway and remains unexplained, the detection antibody is declared weak on both negatives, and the control IgG lane is positive for Wwox in ΔC). **(4)** 🔴 **Species boundary, and it goes in the counter-intuitive direction.** PMID 35409089 shows that the human motif is not conserved in the rodent — *«The 981PPLF984 Brca1 sequence is conserved in primates but not in rodent species, though the mouse pChk2 phosphorylation site at aa S971 is conserved»* (Results 2.1, Figure 1A) — and that murine Wwox binds Brca1 **through the BRCT domain**: *«Instead, murine Wwox binds to Brca1 through its BRCT domain, where pAbraxas, pBrip1, and pCtIP, of the A, B, and C binding complexes, interact»* (Abstract). The two species use different binding surfaces for the same partner, so a murine repair phenotype is **less** transferable to human genotypic reasoning after this pair, not more. `PREMISE: DEFAULT_FROM_TEXTBOOK` on any assumption that a WWOX-DEE missense or splice allele behaves like the nulls and knockdowns used in both papers. **(5) Metadata:** the source «Schrock 2017 review/experiments (PMID 27773744)» is not in contradiction with «Schrock 2016» of FT-085 (ESummary: *Adv Biol Regul* 2017 Jan;63:167–176, epub 2016-09-26); its *character* (review or own data) remains open because it is **not read**, and it is not cited by 27869163. No claim moves: no CLAIM record names 27869163 or 35409089.

### DL-MECH-025 — Retraction-dependency cluster WWOX/HIF/Met in bone metastases
- **Status:** flagged · **Tag:** integrity DATO · **Fonti:** retraction PMID 28151481 / DOI 10.1038/s41419-022-04992-6; review PMID 28045433.
- **Negative lead:** the Maroni 2017 review reuses as its own Fig. 3B data from the retracted paper and rests its most original steps on at least three retracted sources of the same line/model.
- **Regola:** `review convergence —invalid_if→ dependent_primary_cluster_retracted`; no HGF/Met–Twist–decitabine/autophagy proposition from this cluster can corroborate the WM.
- **Impatto:** no current baseline claim depends directly on the retracted paper; CLAIM 025 remains anchored to independent sources. Cat-5 audit awaiting authorisation.
- 🔵 **Append-only label correction, 2026-11-25 (IT, from SCI's ADV-249 reading; receipt `FTR-20261125-28151481-01`, partial).** In the «Fonti» line above, PMID 28151481 is the **retracted article**, not the notice: the retraction notice is **PMID 35680840** (*Cell Death Dis* 13:542, 2022; DOI 10.1038/s41419-022-04992-6). The negative lead stands. The statement that review 28045433 reuses its Figure 3B was not re-checked.
- 🔵 **Append-only narrowing, 2026-11-25 (IT, ADV-253; SCI's reading of the review's Figure 3 and reference list, one reader, not re-read by IT; the retraction types and the two newest notices were checked in PubMed by IT).** Read the negative lead above as: review PMID 28045433 cites **five retracted articles of its own group** (25447306, 19357348, 26041563, 28151481, 15240510). Its Fig 3B cites the protocol of retracted PMID 28151481 and gives the same decitabine value for Wwox (0.2x); its blot images, Beclin-1 and p62 were **not found in that article**. «reuses as its own Fig. 3B data from the retracted paper» therefore holds for one value, not for the figure. Not usable as support for any of it. «Retracted in 2022» is right for 28151481 only: 25447306 was retracted in 2020 (notice 32746981, per SCI), and 19357348 (notice 42583763, 2026-08-12) and 15240510 (notice 42713750, 2026-09-09) in 2026.
- 🔵 **Append-only retraction fact, 2026-11-28 (IT, ADV-302; SCI's reading of the notice PMC7429703 and of the article's PMC record).** 26041563 (Bendinelli 2015, *Mol Cancer* 14:112) was retracted by a retraction note published 15 August 2020 (*Mol Cancer* 19:126, notice PMID 32799870) after an investigation by the Università degli Studi di Milano, which found manipulations of the vinculin loading-control bands in its Figs 2 and 3 (band reuse from other publications of the same groups in Fig 2; band rotation, "seems to have been performed", in Fig 3); the note calls the results unreliable; the authors do not agree to the retraction.

### Update DL-MOL-006 — Zfra dopo full text Lee 2017
- **Status:** resta open/flagged · **Belief:** basso-medio → basso per trasferimento terapeutico.
- **New datum:** Zfra4–10 improves memory/reduces aggregates in 3×Tg-AD with small numbers and inconsistent reporting; peptide not detected in the brain, cross-links/accelerates non-selective protein degradation and fails if started later.
- **Safety:** possible reduction of residual WWOX + unknown target/off-target. It does not rise to Layer 9; only a probe with proteomics/LC-MS and isogenic controls.

### Lead molecole parcheggiati
- **Evodiamina (PMID 28708106):** `parked`; increases WWOX protein in HCC models, but the effect is cytotoxic, only partially WWOX-dependent, without target engagement/BBB/PK/paediatric safety. It could increase misfolded Q230P. [cell-line identity, 2026-11-25: the cell models of PMID 28708106 are HepG2, which Cellosaurus 57.0 registers as misclassified (a hepatoblastoma, not a hepatocellular carcinoma line, CVCL_0027), and the mouse hepatoma line Hepa 1-6 (CVCL_0327, no problematic-line flag), plus Hepa 1-6 tumour-bearing mice; label only: no other human liver line is used, and the direction of the finding is unchanged.]
- **Digossina (PMID 29724996):** `not-a-il genotipo di riferimento-candidate`; HIF1α rescue in chronic hepatic oncology, therapeutic window/cardiotoxicity incompatible with extrapolation.
- **Paclitaxel/KIRA6/GSK2656157:** probe oncologici/UPR, non repurposing per WWOX-DEE.

### Change-log 2026-07-09
- Aggiunti DL-BIO-005/006 e DL-MECH-023/024/025; aggiornato Zfra; parcheggiate evodiamina/digossina/paclitaxel-axis.
- Dossier: `staging/batch50_branch_A_dossier.md`, `batch50_branch_B_dossier.md`, `batch50_branch_C_dossier.md`.

---

## Run 2026-07-09 — leads from the 50-study WWOX 2015–2016 batch (autopilot, "gold is in the details")

> Mostly oncological batch (cancer/apoptosis/fragile-site). Triage: 0 already deep-dived, 34 CORPUS_CATALOGUED, 5 NEW, 11 OUT_OF_SCOPE_LIKELY. 12 full texts read in full. **The highest yield came from the papers labelled "noise"** (Alzheimer, zebrafish, Drosophila, pancreatic pharmacogenomics). Read-only on the 4 currents; promotion only via CC.

### DL-MECH-019 — Q230 falls in the SDR domain that mediates binding to tau/GSK3β/TPC6AΔ: intact catalysis ≠ preserved function
- **Status**: open · **Tag**: DATO (binding map) + IPOTESI (extension to Q230P)
- **Fonte**: Chang JY & Chang NS 2015, Cell Death Discov (PMID 27551439, PMC4981022); Chang JY et al. 2015, Oncotarget (PMID 25650666, PMC4414138); Sze CI et al. 2015, Cell Death Dis (PMID 26355344, PMC4650446)
- **Finding (DATO)**: TPC6AΔ binds WWOX on the **C-terminal D3 tail / SDR domain (aa 120–414)**, **not** on the WW domains (aa 1–95) — mapped via FRET. Co-expression of WWOX **suppresses ~50%** of the aggregation of TPC6AΔ. **Tau and GSK3β** also bind WWOX via SDR (ERK/JNK1 via WW). The authors state explicitly: *"WWOX may act as a chaperone, which stabilizes proteins from misfolding and being degraded by the ubiquitin/proteasome system."*
- **Causal statement**: `WWOX_SDR —binds→ {TPC6AΔ, tau, GSK3β} —prevents→ aggregation`; (IPOTESI) `Q230P —destabilizes SDR→ loss of anti-aggregation scaffold function`
- **Disease relevance / implication**: **it overturns an implicit assumption of ours.** Until now the intact catalytic triad (Ser281/Tyr293/Lys297) in Q230P was read as "the active site works, it is enough to stabilize". These data show that the SDR also houses a **non-catalytic scaffold/anti-aggregation function**: a destabilization of the SDR fold can abolish the *binding* while leaving the *catalysis* intact. → the proteostatic rescue of Q230P aims at recovering **two** distinct functions, and the readout cannot be only the oxidoreductase activity. **Belief**: medium-high on the binding (DATO, but a single laboratory, ectopic over-expression); medium on the extension to Q230P.
- **Esperimento**: co-IP/FRET WWOX-WT vs WWOX-Q230P × TPC6AΔ and × tau → does the SDR binding survive the destabilization? If not, the binding assay becomes the primary functional readout of Q230P (more informative than the SDR activity).
- **Interconnections**: [[discovery_ledger_current#DL-BIO-001 — WWOX level + oxidoreductase activity in donor-derived fibroblasts, nominated by the predicted destabilization of the SDR missense allele (AlphaFold3/AlphaMissense)|DL-BIO-001]] (Q230P readout: add binding, not only activity), [[discovery_ledger_current#DL-MECH-017 — WW2 as an intramolecular chaperone that stabilizes WW1 (reinforces the stabilizer/proteostasis rationale)|DL-MECH-017]] (intramolecular chaperoning WW2→WW1), [[therapeutic_strategies_current#TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)|TX-003]], [[meta_prenatal_structure_current]] (GSK3β/tau axis)

> #### 🔧 UPGRADE 2026-07-26 — primary source acquired for the GSK3β arc; *tau* arc declared not contradicted
> *Original text above unchanged. This block refines it, does not replace it.*
>
> - **GSK3β arc → from secondary to `DATO` resolved at residue level.** Primary source read in full: **Wang et al. 2012, PMID 22193544 / PMC3354054** (`PAPER 056` proposed in `CC-20260726-003`; receipt `FTR-20260726-22193544-01`). The binding does **not** use generically «the SDR»: it requires the segment **388–407**, homologous to the docking motif of Axin-GID/FRAT1/GSKIP, with **L404 strictly necessary**. `L404A` abolishes the binding (GST pull-down *and* cellular co-IP), abolishes the kinase inhibition in vitro and in cells, abolishes the recovery of microtubule assembly and abolishes the benefit on differentiation; the neighbouring `L311A` does none of this. The truncations Δ286 and Δ389 do not bind. The reciprocal co-IP between **endogenous proteins in mouse brain extract** is the most physiological datum of the work.
> - **Consequence for the Q230P readout.** Q230 is **174 residues** from L404: a loss of binding in Q230P would report **global collapse of the SDR fold**, not a local interface lesion. It is therefore the readout that the question of [[claim_registry_current#CLAIM 030]] (*is the rescued protein functional?*) needs, and it is more defined than the oxidoreductase activity, whose physiological substrate remains unknown. **Control set available without new reagents:** `L404A` positive for loss, **G372R** natural negative (mild phenotype) that sits 16 residues upstream of the motif and therefore also serves as a proximity control, `Q230P` the question.
> - 🔴 **The *tau* arc: NOT contradicted.** Wang 2012 states in the text that WWOX does not bind Tau, but its Supplementary Figure A **contains no Tau blot** (panels labelled WWOX and GSK3β). The negative is **not evaluable** → `DIS-010` and **D-14**. The *tau* arc of this entry **stands**, with the note that *neither side is solid*: Chang/Sze assert it from yeast two-hybrid, Wang denies it without showing the data. Counterpart to be read: [[full_text_queue_current#FT-024]].
> - **Design constraint that follows.** The canonical degron **ERLIQ 402–406 contains L404**, that is a residue required by a demonstrated function. Missing-info #7 of the Q230P red-team (*«residue-level confirmation… cited but not verified»*) is **CLOSED: confirmed**. Any ligand that stabilizes WWOX by engaging ERLIQ risks **recovering abundance by abolishing function** → a new and independent instance of **D-04**.
> - **Tag**: GSK3β arc `DATO` (biochemistry, five orthogonal assays, a single point mutation) · transfer to Q230P `IPOTESI` (never tested) · tau arc `INDETERMINATO`.

### DL-MECH-020 — WWOX loss induces a Warburg-like phenotype via HIF1α: a WWOX-specific mechanistic rationale for the ketogenic diet
- **Status**: open · **Tag**: DATO (cancer/MEF model) + IPOTESI (transfer to the neuron of the reference genotype)
- **Fonte**: Abu-Remaileh M, Seewaldt VL, Aqeilan RI 2015, Mol Cell Oncol (PMID 27308416, PMC4904998) — commentary; primary data in Abu-Remaileh & Aqeilan 2014, Cell Death Differ (PMID 25012504, **to be acquired**)
- **Finding (DATO)**: Wwox-KO MEFs (cell-autonomous): ↑glucose uptake, ↑lactate, ↑NADPH, ↓NADH, **↓ATP, ↓O₂ consumption** → shift toward aerobic glycolysis with **suppression of mitochondrial respiration**. **HIF1α is increased in normoxia**. WWOX binds HIF1α via **WW1**, suppresses its transactivation and favors its degradation. The inhibition of HIF1α (genetic *and* pharmacological) **reverts** glucose uptake in vitro and in vivo. Murine Wwox-KO: postnatal lethality ~4 weeks with **hypoglycemia**.
- 🔴 **SUPERSEDED — see `DL-MECH-095` (this file), 2026-08-14.** The in-vivo endpoint is **acute blood glucose at 40 minutes after a single injection**, not glucose uptake; no flux, durability, survival or neurological endpoint was measured in vivo, and the genetic (shHIF1α) in-vivo arm is a **tumour xenograft**, not a `Wwox`-deficient animal. Digoxin is **target validation, not a candidate**. Corrected canonically in `BATCH_20260815_001` (`CC-20260814-25012504-01`); pointer added by `BATCH_20260927_001` (`CC-20260921-SUPERSEDED-TEXT-POINTERS-01`). *The sentence above is kept verbatim because the ledger is append-only and because what it once said is itself part of the record.*
- **Causal statement**: `WWOX_loss —derepresses→ HIF1α —induces→ {GLUT1↑, PDK↑} —inhibits→ PDH —blocks→ piruvato→TCA` ⇒ oxidative bioenergetic deficit
- **Disease relevance / implication**: **the most actionable and lowest-risk lead of the batch.** If the WWOX-deficient neuron has the same block at the entry of pyruvate into the TCA (PDK↑ ⊣ PDH), the **ketogenic diet bypasses exactly that bottleneck**: ketone bodies enter the TCA as acetyl-CoA **downstream of PDH**, without passing through glycolysis. KD is already standard-of-care in epileptic encephalopathies → here it would acquire a **WWOX-specific mechanistic rationale**, not only an empirical-antiepileptic one. Further convergence: **GLUT1** (inversely correlated with WWOX) — and GLUT1-deficiency is itself an encephalopathy treated with KD. **Belief**: medium-high on the mechanism in MEFs/cancer; medium on the transfer to the neuron (not tested in neural tissue). **It is not medical advice**: it is a rationale to bring to the treating team.
- **Esperimento**: (1) Seahorse OCR/ECAR on fibroblasts or LCL of the reference genotype vs control → is the glycolysis/OXPHOS ratio shifted? (2) plasma lactate/pyruvate and **brain lactate via MRS**; (3) HIF1α and GLUT1 in donor-derived fibroblasts.
- **Interconnections**: [[meta_metabolism_current]], [[discovery_ledger_current#DL-MECH-021 — Loss of wwox alters Ca²⁺ dynamics in vivo; rescue succeeds with the SDR/ADH domain alone|DL-MECH-021]] (Ca²⁺/energia), [[therapeutic_hypotheses_ledger_current#HYP-20260709-01 — Ketogenic diet with a WWOX-specific rationale (not merely an empirical antiseizure measure)|HYP-20260709-01]], [[clinical_monitoring_endpoints_current]]

- 🔴 **UPDATE — 2026-09-21: the arc was read at the source for the first time, and the step on which the ketogenic rationale rests is the weakest of all.** Read the two papers that this repository kept as bases of the metabolism and that **nobody had ever opened** — they were the **last two `UNREAD_PREMISE` of the repository**: `PMID 35328751` (primary) and `PMID 36271927` (review), Baryła *et al.*, **Medical University of Lodz, independent of Chang/NCKU and of Aqeilan/HUJI**. Receipts `FTR-20260921-35328751-01` and `-36271927-01`; audit [`wwox_metabolism_reviews_audit_20260921.md`](../analysis/wwox_metabolism_reviews_audit_20260921.md). Citations personally verified against the artifacts.
  - 🔴 **The PDK↑ ⊣ PDH bottleneck — exactly the one that the ketogenic diet would bypass — in human cells rests ON THE PDK TRANSCRIPT ONLY.** The oxidative arm **was measured and is null**: *"citrate synthase expression and activity were tested and **we did not observe WWOX influence on it**"*, and PDH activity remains unchanged in **all four** conditions. No Seahorse, no OCR, no ECAR (words in roman type, informative zeros). **The «away from OXPHOS» half of the Warburg frame, in humans, is not measured: it is inferred from an mRNA.**
  - ⚠️ **And the direction is not stable: the glucose uptake CHANGES SIGN with the condition.** *"silencing significantly **increased** glucose uptake in normoxia normoglycemia and **reduced** glucose uptake in hypoxia hyperglycemia"*. Lactate is the only coherent readout in the four conditions. The system is **a single immortalized line of human skin fibroblasts** (`1BR.3.N`), and **it is not a knockout**: polyclonal CRISPR with mRNA reduced ~3×.
  - 🔴 **And the review, which is by the same group seven months later, propagates a sentence that the Results of its own primary contradict.** Review: *"Additionally, it **increases the translocation of HIF1A to the nucleus**"*. Primary, Results § 2.6.1: *"We didn't observed WWOX influence on HIF1α protein in **nuclear fraction**"*, and the HIF1α protein **in the cytoplasm goes down** (~2×, p<0.01). [Wave 13 panel reading, 2026-10-04 (`CC-20261004W13-C-HIF1A-PANELS-01`): the cytoplasmic decrease is condition-specific — Results § 2.6.1 reports it in normoxia normoglycemia (2-fold, p < 0.01) and hypoxia normoglycemia (nearly 2-fold, p < 0.001) only; in Figure 6a, hand readings, the knockout bar is about equal to control in normoxia hyperglycemia and higher than control in hypoxia hyperglycemia (about 2.45 versus 2.1), and the text states "One repetition is shown". Figure 5b: pyruvate dehydrogenase activity shows no knockout-versus-control difference in any of the four conditions (the one bracket is a hyperglycemia effect within control), and one Results sentence calls this activity "pyruvate dehydrogenase kinase (PDK)", a mislabel. No PDK protein, no ROS, no ATP and no respiration measurement appears on any surface, supplement included (Figures S1-S6 are the overexpression arm).] **The blot was positioned to see the translocation and did not see it.** What holds is the **HRE transactivation reporter** — the robust positive of the paper; the protein level and the nuclear translocation do not. It is today's **fifth** occurrence of re-voicing, and the worst form: a laboratory that cites the Discussion of its own paper instead of its own Results.
  - 🔴 **The only directional statement of the review on brain metabolism goes IN THE OPPOSITE DIRECTION to the ketogenic rationale:** *"It has been shown that **increasing glycolysis may slow neurodegeneration**."* The review does not notice the tension because it is not writing about this disease — but this model is, and must carry it.
  - **Nothing neural and nothing developmental in the primary:** `brain`, `neuron`, `epilep*`, `seizure` = **zero** (in roman type, informative). The review touches the brain only via **transcriptome PCA** (expression, not flux) on hNPC/neurons, and declares it: *"**suggested** … **most likely**"*. Its explicit verdict is: *"**The role of WWOX in the control of glucose metabolism in the context of neurological diseases requires further research.**"*
  - **Neither of the two proposes a metabolic intervention:** `ketogenic`, `dichloroacetate`, `metformin` = **zero** in both (in roman type, informative). The only therapeutic aspiration targets **WWOX itself, in diabetes**.
  - ⚠️ **And they are not two voices that corroborate each other:** they are **a primary from one laboratory plus the review by the same laboratory on that primary**, resting on Aqeilan's mice and on an MCF7 line. **Corroboration weight: one.**
  - ✅ **What does NOT change:** the mechanism remains plausible and the experiment already written above — **Seahorse OCR/ECAR on donor-derived cells** — remains a useful general screen but NOT the right falsifier nor the only one (check 2026-10-27: it does not measure PDH; the discriminating endpoints are PDH-specific — PDH activity in a lysate that preserves phosphorylation, phospho-PDHA1 Ser293 [UniProt numbering P08559; Ser232 and Ser300 are other PDK sites], 13C tracing, pyruvate/lactate ratio, NADH/NAD+) — and **rises in priority**, because it is now known that *nobody has ever done it on WWOX in any human system*. **Belief on the transfer to the neuron: medium → LOW.** ⚠️ The bibliography of both papers was destroyed by the extractor (169 and 125 markers emptied, **zero resolvable parentheses**), so the tracing of the primaries is **only on what the prose names in words** — debt declared in `FT-111`.
- ⚠️ **Credibility caution**: the HIF1α/WWOX branch was also worked by the Bendinelli/Desiderio group (CORPUS P396, Eur J Cancer 2013), now on a watchlist for serial retractions → do not use that line as independent corroboration. See *research-group knowledge base (not published)*.

- 🔵 **QUALIFICATION — 2026-10-26 (`CC-20261026-SCIENTIST-A-LUCASCLARKE-01`, `BATCH_20261019_018`; fly result and exploratory transcript tests, NOT WWOX-DEE EVIDENCE).** The published Lucas-Clarke 2026 article ([[paper_registry_current#PAPER 567]]) tests **none** of PDK, PDH, pyruvate or TCA flux in the main text, figures and supplementary tables read (scope after the blind audit, `BATCH_20261019_019`; its metabolic schematic has no PDH node; no pyruvate row is in the supplementary tables, and the MetaboLights deposit was not retrieved). Its only HIF1α-side datum is a sima:GFP fluorescence null in one genotype pair, and its Discussion says Atf4 «rather than» sima is «primarily responsible» for the Ldh rise in that fly model. So it neither supports nor refutes the `HIF1α → PDK → ⊣PDH` arm of the causal statement above; it proposes a second, Atf4-driven route to a raised Ldh and lactate, in an amyloid-loaded fly where lactate rises only with *Wwox* reduction **plus** Abeta42 (-0.43 log2 without). **Exploratory transcript tests, one dataset (GSE156243, four KO against two WT libraries, one laboratory, nine gene sets in all, P values uncorrected for multiplicity; two sets clear 0.05/9, in opposite directions):** HIF1A glycolytic targets higher than chance (P = 0.0026) with PDK1 down; ATF4/ISR targets lower than chance (P = 0.0005); the LDH-to-PDH transcript ratio not shifted (KO minus WT = -0.138, inside the spread of the two WT libraries; `research/drug_repurposing/gse156243/prediction_pyruvate_fate_20261026.md`). None of these measures flux, PDH phosphorylation or lactate, and none is read as against the fly result. Belief unchanged. **PDH-activity wording narrowed 2026-10-26 (`BATCH_20261019_022`, `CC-20261026-SCIENTIST-A-P2B-01`, receipt `FTR-20260921-35328751-01` re-inspected by `FTR-20261026-35328751-05`):** where this record, above, says PDH activity is unchanged in all four conditions, the source (`PMID 35328751` Results 2.5 and Fig 5b) shows no significant knockout-versus-control difference with n unstated and wide error bars, one Results sentence mislabelling PDH as «PDK»; that is non-significance, not equivalence, and the PDK-to-PDH step is neither confirmed nor refuted (independent read: `research/locator_audits/2026-10-27_p2b_pdh_lactate_independent_read.md`). EXPLORATORY.

- 🔵 **UPDATE 2026-10-29 (`BATCH_20261019_026`, `CC-20261029-INTEGRATOR-IT5-BATCH2-01`; IT5 P7 systems comparison and P9 card I01; EXPLORATORY; COMPUTATIONAL_RESULT at transcript level, never flux, activity or rescue).** INFERENZA over DATO: PDK1 is not raised in either human neural WWOX-deficient transcript system held. It is lower in sign only in the knockout organoid (-0.39, four against two libraries) and in the shRNA-silenced progenitor deposit GSE126075 ([[paper_registry_current#PAPER 022]]; -0.67; ONE library per arm, n=1 per arm; WWOX itself not lower at tag level in that library), both inside the single-gene null (p about 0.30 and 0.49); the neuron stage is +0.44 inside a +-0.45 interval at n=1; HIF1A mRNA is flat in both (-0.27, -0.11). LDHA and a hand-picked HIF-type glycolysis subset (HK2, SLC2A1, SLC2A3, SLC16A3, LDHA) are higher in both; the broader 19-gene glycolysis panel is not distinguishable from chance in the progenitor library and the organoid mean is driven by five genes. The middle link of the Statement causale above therefore has no transcript support at PDK1 in either neural system: the finding is the absence of support, not a demonstrated decrease. PDK transcript direction depends on cell type: higher in Wwox-null mouse fibroblasts and, by qPCR, in a human knockout fibroblast line (isoform unnamed in the quoted sentence; the Methods list names PDK1); lower in sign only in the two neural systems; each contrast carries its own confound, and the 'PDK1 up' prediction is not to be carried into a neural argument. The one human PDH-activity measure stays non-significant with n unstated. Card I01 adds a competing explanation: a PDH restraint is documented after chemoconvulsant status epilepticus in two non-WWOX models, so a restraint found in a seizing WWOX-DEE brain would not by itself be WWOX-dependent. Closing condition (card I01): PDHA1 phosphorylation and PDH activity, read as a genotype-by-inhibitor interaction, in WWOX-deficient against matched control human neural cells; if no restraint is shown the dichloroacetate strand closes at the premise. Status stays `open`; the Statement causale above is not edited. Association is not modulation is not rescue. Not medical advice.

- 🔴 **MEASURED 2026-09-21 — the question of this entry has never been put to any WWOX allele, and it is now known how empty the field is.** Bounded census (audit [`wwox_splice_transcript_census_20260921.md`](../analysis/wwox_splice_transcript_census_20260921.md); reading `FTR-20260921-39101447-01`, which supersedes the legacy reconstruction `FTR-20260726-39101447-01`).
  - **Of 20 relevant records: three have MEASURED a transcript from a WWOX splicing allele, two have only ANNOTATED it** — six patients on two canonical alleles whose RNA nobody has ever looked at. **Only one of the three is reachable from here.** The three come from three groups independent of each other and **all three outside the Chang/NCKU laboratory.**
  - ✅ **The datum that this entry gains:** on **all four** measurements of the census **every reported product is an exon skipping** — none reports intron retention or a cryptic site. ⚠️ But in the only readable paper the tool is a **two-exon minigene with a shortened intron**, which is a poor tool to *detect* the other two possibilities: the absence of retention and of a cryptic site **is not exclusion**.
  - **The closest analog to the allele of the reference genotype was measured once and is not readable:** a canonical acceptor `c.517-2A>G` → exon 6 skipping (`PMID 30853297`). It is **a sentence of abstract on an unreachable paper**: *reported-as-measured but not read*, census and not evidence.
  - 🔴 **No WWOX splicing allele has ever been assayed with an NMD inhibitor** (`cycloheximide`, `emetine`, `actinomycin`, `nonsense-mediated` = zero, in roman type, informative). **So the degraded versus stable fraction is unknown for every allele** — and it is exactly the fork that this entry asks to resolve, already written in its experiment.
  - 🔴 **No aberrant:normal ratio exists anywhere, and no protein has ever been observed from a WWOX splicing allele.** The experiment already written below **does not change and rises in priority**: it is not a confirmation of what others have seen, **it is the first measurement of its kind on this gene**.
  - ✅ **Traceable lead, as a lead and not as a plan:** the Genoa group (`PMID 35573960`) **owns WOREE fibroblasts and runs RT-PCR on the WWOX transcripts**; and **ten patients on two canonical alleles** (`PMID 42721537`, five, `FT-110`; `PMID 26345274`, five, package `A8`) have never had the RNA examined.
  - **Consequence for [[therapeutic_strategies_current#TX-001 — Correcting a canonical splice-acceptor allele: RNA assay → ASO/editing choice|TX-001]]:** its efficacy endpoint **has no baseline denominator**, and **no ASO or splicing-correction arm exists in the whole WWOX literature** (`antisense`, `oligonucleotide` = zero). Recorded there.
- 🔵 **CORRECTION 2026-10-29 (`BATCH_20261019_026` addendum, `CC-20261029-INTEGRATOR-IT5-BATCH2-01`; dated addendum, nothing above is edited).** **D1, gene list:** the five-gene list (HK2, SLC2A1, SLC2A3, SLC16A3, LDHA) in the update of 2026-10-29 above is the organoid's driver set and must not be read as scored in both systems: the progenitor library was scored on the 10-gene HIF-type set (8 of 10 measurable; SLC16A3 is absent from its gene table), where LDHA and the set mean are higher, and that result is marked sensitivity-unstable at n=1. 'Higher in both' therefore applies to LDHA and to the sign of the HIF-type set, not to the five named genes in each system. **D4, caveats of the PDH-restraint sentence:** in both non-WWOX models seizure, status-epilepticus injury, neuron loss and drug exposure are not separable; the rat datum is protein and phospho-protein level at one week, not activity; the mouse source is abstract level.
- 🔵 **UPDATE 2026-10-29 (`BATCH_20261019_027`, `CC-20261029-INTEGRATOR-IT6-REGISTRIES-01`; IT6 P4; EXPLORATORY; COMPUTATIONAL_RESULT at transcript level; Status `open` and the Statement causale are not edited).** One more neural system without transcript support for the middle link: in mouse P17 brain with Wwox deletion (four contrasts, 2 to 4 animals per arm) Pdk1 has no consistent sign (-0.20, +0.32, +0.13, cortex -0.10) and the four-gene PDK family signs differ between contrasts (+0.39, +0.19, -0.30, +0.08), all inside their matched nulls; Hif1a is slightly higher in sign in the three hippocampal contrasts (+0.22 to +0.28; a per-gene row, not a call). The finding stays the absence of support at PDK1, not a demonstrated decrease; the glycolysis sets are not extended to the mouse (see the 2026-10-29 update on the LDH-lowering lead). Source: `drug_repurposing/mouse_wwox_p17_it6_p4_20261029/README.md` sections 4 and 5. Association is not modulation is not rescue. Not medical advice.
- 🔵 **CORRECTION 2026-10-30 (`BATCH_20261019_031`, `CC-20261030-INTEGRATOR-IT9-BATCH-01`; EXPLORATORY; dated addendum, nothing above is edited):** the statements that PDK is measured as mRNA only, or that no PDK activity is measured, are narrowed (IT9 P1 v2 full-text re-read of the primary paper and the verifier report `research/locator_audits/2026-10-30_it9_p1_verifier.md`, finding M1; no read receipt is recorded for that re-read; dated addendum, nothing above is edited). The Results text says that in normoxia with normoglycaemia 'the activities of pyruvate dehydrogenase kinase (PDK) and citrate synthase (CS) were not changed' and reports PDK transcript significantly higher in the knockdown line (p below 0.05) in the same condition; Figure 5 carries a pyruvate dehydrogenase activity panel and no PDK activity panel, so which enzyme the activity assay measured is ambiguous in the paper (the reading 'one sentence mislabels PDH as PDK' is a reading, not established). What stands: PDK activity is reported unchanged by the text in one condition (assay identity ambiguous); PDK transcript is higher in this non-neural human line, a third human system with PDK transcript up; no PDK protein, PDH phosphorylation, flux or pyruvate is measured; the line is a polyclonal CRISPR knockdown that the paper calls knockout.

### DL-BIO-003 — Region-specific qPCR assay exon 8–9 vs core (exons 4–6): direct measurement of the effect of the acceptor-site allele
- **Status**: open · **Tag**: DATO (assay existing and validated in another context) + IPOTESI (use on the reference genotype) · **What is measured**: exon8/9 transcript to core transcript ratio · **Matrix**: donor-derived fibroblasts/LCL · **Proximity to WWOX**: maximal → candidate **Tier 1/2**
- **Fonte**: Schirmer MA et al. 2016, J Natl Cancer Inst (PMID 26857392, PMC4859408) — the methodologically most solid paper of the batch (n=381, 89 LCL, EMSA+supershift+siRNA)
- **Finding (DATO)**: the authors quantify separately the **transcripts of the exon 8→exon 9 junction** and the **core transcripts (exons 4–6)**, with a ratio of ~67% and an intra-line correlation of r=0.68 (r=0.80 under gemcitabine). They also document alternative transcripts that **terminate inside intron 8** (long intron, 778.856 bp).
- **Disease relevance / implication**: **remarkable anatomical coincidence.** The acceptor-site allele of the reference genotype, `c.1057-2A>G`, is exactly the **loss of the exon 9 acceptor**, i.e. the intron 8/exon 9 boundary — the very junction this assay quantifies. There is therefore **already a published and validated assay** that measures what we need: what fraction of the WWOX transcript correctly includes exon 9. This gives (a) a **state biomarker of the acceptor-site allele**, (b) an **efficacy endpoint for a possible splice-correcting ASO** (TX-001): if the ASO works, the exon8-9/core ratio must rise. **Belief**: high on the existence of the assay; medium on direct transferability (they measure expression, not aberrant splicing — primers spanning the junction and an NMD control are needed, e.g. cycloheximide inhibition).
- **Esperimento**: RT-qPCR with primers on the ex8/ex9 junction + core ex4-6 primers on variant-carrying fibroblasts/LCL vs healthy controls, ± NMD inhibitor (cycloheximide/SMG1i) to unmask the degraded transcript of the acceptor-site allele. Add RNA-seq to characterise the actual splicing event (exon skipping vs intron retention vs the cryptic +8 site already predicted by SpliceAI).
- **Interconnections**: [[discovery_ledger_current#DL-BIO-002 — Transcript/protein of the acceptor-site allele, nominated by the exon 9 skipping prediction (SpliceAI/Pangolin)|DL-BIO-002]] (acceptor-site allele), [[therapeutic_strategies_current#TX-001 — Correcting a canonical splice-acceptor allele: RNA assay → ASO/editing choice|TX-001]] (splice-correcting ASO: **this is its endpoint**), [[biomarker_candidates_current]]
- 🔵 **Append-only correction, 2026-11-25 (IT, from SCI's ADV-249 reading; receipt `FTR-20261125-26857392-01`, partial: main text and three tables; figures from captions only, supplements not opened).** Read this entry as: **a junction-versus-core RT-qPCR used in lymphoblastoid lines; not validated for detecting exon 9 loss. Alternative 3′ ends in intron 8 are cited from databases.** The assay compares an exon 8→9 amplicon with an exon 4→6 amplicon in 88 lymphoblastoid lines (of 89 in the study; reverse transcription failed in one) (mean 67 % against a cloned-cDNA standard, r = 0.68); it was never tried on a splice-altering variant and does not separate exon skipping, intron retention, a cryptic site or alternative termination. The words «already published and validated» and «document» above overstate. The paper stays a template to redesign from. Open question: what the exon 8→9 amplicon loses with an acceptor-site allele (RT-PCR from exon 7 into the 3′ UTR, or long reads, carrier and control, with and without an NMD block). IT checked only two sentences of the held full text (the database citation and the count of 88 of 89 lines); the rest of SCI's reading was not re-read.

### DL-BIO-004 — pTyr33-WWOX as a readout of functional state, with a downstream aggregate battery
- **Status**: open · **Tag**: DATO (in tessuto umano post-mortem e KO murino) + IPOTESI (fluidi pediatrici)
- **Fonte**: Chang JY et al. 2015, Oncotarget (PMID 25650666, PMC4414138)
- **Finding (DATO)**: **aggregated pTyr33-WWOX is reduced by ~40%** in Alzheimer brains vs non-demented controls (n=42 controls / 96 AD); method = **filter retardation assay + non-reducing SDS-PAGE**. Downstream, a measurable sequential cascade: **pSer35-TPC6AΔ → TIAF1 → caspase-3 → APP → Aβ → pT181-tau**. In the **murine Wwox-KO at 3 weeks** (complete null, dies at <1 month) extracellular TPC6AΔ aggregates in cortex and **significantly increased pT181-tau** already appear (n=5).
- **Disease relevance / implication**: two distinct things. (1) **pTyr33-WWOX** is the candidate closest to a *direct* measure of the functional state of WWOX (Tyr33 is conserved in zebrafish too). (2) The aggregation cascade **is already switched on at 3 weeks in the developmental null**, not only in ageing → it is a **time-sensitive and paediatric** process, therefore inside the mission's window of action. The peptide sequences of the 5 custom antibodies are published in the paper (reusable). **Belief**: medium (single laboratory, TPC6AΔ biology almost exclusive to this group, not independently replicated); no evidence that these markers can be assayed in paediatric CSF/plasma.
- **Esperimento**: pTyr33-WWOX and aggregates on fibroblasts/LCL of the reference genotype; if positive, assess feasibility on residual CSF. First, though: an **independent replication** of the TPC6AΔ biology, which is missing today.
- **Interconnections**: [[discovery_ledger_current#DL-MECH-019 — Q230 falls in the SDR domain that mediates binding to tau/GSK3β/TPC6AΔ: intact catalysis ≠ preserved function|DL-MECH-019]], [[biomarker_candidates_current]], [[discovery_ledger_current#DL-BIO-001 — WWOX level + oxidoreductase activity in donor-derived fibroblasts, nominated by the predicted destabilization of the SDR missense allele (AlphaFold3/AlphaMissense)|DL-BIO-001]]

- 🔴 **STATUS UPDATE — 2026-09-21. Belief: medium → LOW. The tool stays; the disease reading that had been hung on it does not.** The sole source of this entry (`PMID 25650666`, PMC4414138) was **re-read adversarially** — receipt `FTR-20260921-25650666-02`, `adversarial_reanalysis` on the first reading `FTR-20260920-25650666-01`. The quotations below were **verified personally against the artefact**, not relayed from a delegate.
  - 🔴 **The post-mortem human arm is a NULL, and the abstract presents it as a temporal ordering.** Caption of Figure 3, verbatim: *"**No significant difference** was shown in TPC6A or TIAF1 aggregation for samples between younger nondemented controls (14 samples per group; total 3 groups; **42 to 76 years old**) and older AD patients (24 samples per group; total 4 groups; **71 to 90 years old**)."* The abstract renders it as *"aggregate formation of TPC6AΔ **occurs preceding** Aβ generation in the hippocampi of middle-aged postmortem normal humans"* — a **temporal statement drawn from a cross-sectional null**, on two **non-overlapping** age bands, in which no subject was measured twice.
  - 🔴 **The controls are not age-matched: they are ~21 years younger** (59 ± 17 vs 80 ± 8.8). **Diagnosis and age are perfectly confounded for every between-group comparison of this arm**, including the p-WWOX reduction on which this entry rests. No blinding (none of the words *blind* / *blinded* / *masked* appears — they are plain-text words, so the count is informative), no PMI, no sex, no Braak stage, no scoring rule, no correction for multiple comparisons.
  - **The ~40% p-WWOX reduction exists and was correctly reported here — but it inherits the confounding and cites itself.** Verbatim: *"**In agreement with our previous reports**, the levels of protein aggregates for Tyr33-phosphorylated WWOX (p-WWOX) were significantly reduced by ~40% in the AD samples, compared to nondemented controls."* Same cohort, same age jump, same non-blinded dot blots. **The contrast is as compatible with ageing as with diagnosis**, and its only corroboration is the same laboratory's earlier work.
  - 🔴 **The filter retardation assay is blind to the isoform**, so the abstract's attribution to the isoform is an inversion: *"**Both wild type TPC6A and TPC6AΔ are present in the aggregates**, as determined using the TPC6A (84–100) peptide antibody."* And the quantity that should discriminate does not discriminate: *"TPC6A aggregates were found in **both** control and AD groups **to a similar extent (~40% positive)**."* ⚠️ Beware of confusing the two «~40%»: one is the **fraction of positive samples, equal in the two groups** (a null); the other is the **p-WWOX reduction** (a contrast, confounded by age).
  - 🔴 **The «measurable sequential cascade» was never measured as a sequence.** There is no binding assay in the paper: the strings *immunoprecipit*, *co-IP*, *pull-down* appear **zero times** (method words in plain text, so the count is informative). And the paper contradicts itself on the load-bearing step — the Discussion summarises *"We determined that TGF-β1 causes dissociation of WWOX from TPC6AΔ, thus leading to the aggregation … and Aβ production"*, while the **same Discussion** writes *"Whether TGF-β1 regulates the binding of WWOX with TPC6AΔ **is unknown** and is being determined in this laboratory."*
  - **The WWOX→aggregation link is real but entirely ectopic, and the most relevant endogenous result has no figure.** The strong arm is *"When WWOX was knocked down by siRNA (WOX1si), ectopic TPC6AΔ and TIAF1 became aggregated by **greater than 80%** of cells (~100 cells counted)"* — in **COS7, monkey kidney fibroblasts**, at 24 h, manual scoring, no quantification of knockdown efficiency, **no rescue by WWOX re-expression**. The only endogenous loss-of-function statement is in the Discussion and reads *"(**data not shown**)"*.
  - **Existence of the isoform: predicted, not observed.** *"Results from 2 different web-based tools (NNSplice and NetGene) all **predicted** that the nt position 85 can be used as an alternative 5′ donor site"*; the protein is *"deduced"*. No RT-PCR spanning the junction, no sequencing of the junction, no mass spectrometry. **The antisera are validated by peptide competition alone** — *"Specificity of the antisera was tested using the synthetic peptides to block immunostaining"* — i.e. **without any genetic negative control**, although the laboratory uses a `TPC6Asi` siRNA **in this very paper**. For a polyclonal on a **neo-junction** it is exactly the control that is missing.
  - 🔴 **Node collapse, with a direct consequence for this entry: TPC6AΔ and TIAF1 are not two nodes that corroborate each other, they are ONE measurement.** Same laboratory, **same tissue bank** (*"Department of Pathology, University of Colorado Health Sciences Center (by Dr. CI Sze, before 2005). IRB approval was waived."*), **same filter retardation membranes**, same overexpression figure, same antibody practice — and *"Similar results were observed with TIAF1 aggregates."* **Corroboration weight of the pair: one, not two.**
  - ✅ **What remains, and it is the part that counts:** **pTyr33-WWOX as a readout of the functional state** remains the candidate closest to a direct measure, and the **peptide sequences of the five custom antibodies remain published and reusable** — this is touched by nothing above. What falls is the use of the human arm as disease evidence and the reading of the cascade as a demonstrated sequence. **The priority of the experiment already written below goes up**, because the independent replication of the TPC6AΔ biology is not merely «missing»: it is the only thing that could make this entry usable.
  - **Cheapest experiment that would overturn the verdict:** `TRAPPC6A` knockdown/knockout material in which the 17 kDa band and the plaque staining **disappear**. Verifiable without a bench: whether the TPC6AΔ neo-junction peptide appears in any public MS proteomics resource on human brain.
  - **Declared limit:** no figure image can be inspected in this environment. For `D-14`, the peptide-competition panel and any wild-type/knockout contrast for the isoform remain **unadjudicated**, not scored against the paper.

### DL-MECH-021 — Loss of wwox alters Ca²⁺ dynamics in vivo; rescue succeeds with the SDR/ADH domain alone
- **Status**: open · **Tag**: DATO (zebrafish) + IPOTESI (seizures of the reference genotype)
- **Fonte**: Tsuruwaka Y, Konishi M, Shimada E 2015, PeerJ (PMID 25649963, PMC4312067)
- **Finding (DATO)**: wwox knockdown in zebrafish (ATG-blocking morpholino, n=2460; siRNA, n=2590) → **pericardial oedema** (penetrance 56%/62%), death within 1 week, and **markedly altered intracellular Ca²⁺ dynamics** measured in vivo with the FRET reporter **Yellow Cameleon YC2.12** at 30 hpf. **The rescue (n=770) succeeds by co-injecting non-targetable mRNA of the ADH/SDR domain alone.** Zebrafish/human wwox homology 72%; Tyr33 conserved; SDR aa 121–330.
- **Statement causale**: `wwox_loss —dysregulates→ intracellular_Ca²⁺_dynamics`; `SDR_domain_alone —sufficient_to_rescue→ edema_phenotype`
- **Disease relevance / implication**: three needles in one. (1) **Ca²⁺ is the physical substrate of network excitability** → first *in vivo* datum linking WWOX loss to a dysregulation of calcium, i.e. a mechanistic bridge to seizures. The Discussion cites the ***lde* rat** (Wwox mutation → lethal dwarfism + **epilepsy and audiogenic seizures**, Suzuki 2009) — paper **to be acquired, not in the registry**. (2) The fact that **the SDR domain alone suffices for the rescue** is an argument in favour of recovering SDR function (where Q230P sits) being therapeutically relevant — cross-species, hence weak, but directionally coherent. (3) **Ready screening platform**: morphant + Ca²⁺ imaging + oedema + already validated rescue = one can test whether a chemical chaperone or a metabolic modulator normalises the phenotype. **Belief**: medium (Ca²⁺ described qualitatively, without amplitude/frequency/latency; morpholino = known off-target toxicity, but here mitigated by an independent siRNA + rescue).
- **Esperimento**: reproduce the morphant with quantitative Ca²⁺ imaging; screen stabilisers/chaperones for rescue; express **human wwox-Q230P** in the morphant → partial or absent rescue? It would be the first in vivo functional test of the allele of the reference genotype.
- **Interconnections**: [[meta_gaba_paradox_current]], [[meta_network_myelin_glia_current]], [[discovery_ledger_current#DL-MECH-020 — WWOX loss induces a Warburg-like phenotype via HIF1α: a WWOX-specific mechanistic rationale for the ketogenic diet|DL-MECH-020]], [[research_candidates_current#RC-013 — Experimental validation of Q230P instability|RC-013]]

- 🔴 **STATUS UPDATE — 2026-09-21. Belief: medium → LOW. Status: open → maturing (platform), with the sufficiency arc downgraded to an assertion of the authors.** The paper was **read in full for the first time** (receipt `FTR-20260921-25649963-01`, `partial_fulltext_read`, fingerprinted artefact). Until today this lead was **second-hand and without a receipt**. What changes, and nothing that follows is a refutation of the paper — it is a measure of how much it can carry:
  - **The rescue is ONE unquantified sentence, with no comparator.** All the evidence: *"However, [wwox] mRNA rescued the phenotype in MO and siRNA injected embryos."* No full-length arm, no WW-only arm, no point mutant, no dose series. Penetrance is reported for the knockdown (56% / 62%) and **not** for the rescue. **With a single arm sufficiency is not testable**, and the word *sufficient* does not appear in the paper.
  - **The rescue is confounded by the construct design.** Resistance to the reagent comes from the **truncation**, not from a re-synthesis with silent mutations: the fragment binds neither MO nor siRNA *because it is a fragment*. Resistance to the reagent and domain identity are therefore **inseparable**, and the most parsimonious reading is that the ADH was chosen for convenience, not to test sufficiency.
  - **`D-04` bites here.** The construct that rescues is a **de-occluded SDR**. In WWOX stability is bought with occlusion and occlusion is anti-function: a fragment may work **because** it has escaped the WW domains. It is an argument about the fragment, not about the role of the domain inside the whole protein. It should be added that the construct **also lacks the NLS** (aa 50–55), not only the WW domains.
  - **Specificity controls, enumerated.** ABSENT: second non-overlapping morpholino; **p53 morpholino** (the standard control for off-target apoptosis from MO — *p53* appears only in one homology sentence); protein verification of the knockdown (no western, no antibody); genetic mutant; any statistics on the oedema. PRESENTI: 5-mismatch control MO, and **an independent siRNA arm**, which is the real strength of the work. ⚠️ Mislabel in the text: *"The standard MO control … was used as a **positive** control"* — a standard control MO is a **negative** control.
  - **The Ca²⁺ is an adjective, not a number.** *"Patterns of Ca dynamics strikingly differed … with maximal Ca levels at the boundary between the edema and yolk"*; *"Relatively high rates"*. No ratio, no ΔR/R, no trace, no n, no p — from a ratiometric FRET sensor built to give numbers. Measured **only in siRNA embryos, only at 30 hpf, only AFTER the oedema has formed**, i.e. downstream of the failure of the cardiac pump. The authors concede it: *"inhibition of [wwox] could have pointed a **non-cell-autonomous** phenotype."*
  - 🔴 **The bridge to seizures withdraws.** The formulation *"first in vivo datum linking WWOX loss to a dysregulation of calcium, i.e. a mechanistic bridge to seizures"* is a **category transfer**: that calcium is peri-oedema, cardiac and intestinal, at 30 hpf, and **never cerebral**. The only CNS-adjacent observation in the whole paper is *"weak localized expression … in optic nerves"*. There is no TUNEL, no behaviour, no seizure assay, no neuronal measurement of any kind.
  - **Denominator correction:** `n=2460 / 2590 / 770` are **injected eggs**, not scored embryos — this lead was using them as outcome n. The morphometry n is separate and small: **30 embryos in three independent experiments**.
  - **Sixth abstract-vs-Results instance in this literature:** the abstract says the knockdown induces oedema *"with similarities to conditions observed in human breast cancer"*, while the Discussion closes with *"further studies are required to determine whether the present zebrafish edema was derived from carcinogenic processes."*
  - ✅ **What remains, and it is the part that counts:** **the platform**, exactly as this lead had already identified it at point (3). Morphant + oedema/morphometry readout + ratiometric Ca²⁺ imaging + a working rescue arm = a ready in vivo rig in which to inject a human allele of the reference genotype class. The experiment already written below **does not change and goes up in relative priority**, because it is the only way to make this system say something that today it does not say.
  - **Consequence for `TX-007` / `TX-003`:** **do not cite this work in an argument about packaging or construct scope.** Full-length WWOX already fits in an AAV; a weak fish datum with no comparator must not buy a truncation that discards domains of untested necessity — all the more so since the rescuing species **lacks the NLS**.
  - **Causal statement, rewritten:** `wwox_loss —altera (qualitativamente, peri-edema, non-cerebrale)→ Ca²⁺_dynamics` holds as a description; `SDR_domain_alone —sufficient_to_rescue→ edema_phenotype` **is downgraded to an untested assertion of the authors**.
  - 🔵 **Dated note 2026-12-06 (ADV-566 triage, IT; complete read `FTR-20261206-25649963-01`, 4 of 4 figure images inspected; no change of status or belief, which stays low).** Figure 2E, the morphometry panel (body length and eye size) that carries the rescue comparison, labels its groups WT, Control, Phenotype and Rescue and does not say which reagent (translation-blocking morpholino, siRNA or pooled) the Phenotype and Rescue embryos received; rescue is quantified by morphometry only, with no rescue edema rate. Figure 4 is one still image per condition with an unnumbered colour bar, so no Ca2+ rate can be read from it. What stays open: the start codon or tag of the rescue fragment (the Methods name the ADH-domain region three times and nothing says full-length RNA was used) and any protein-level check of knockdown or rescue.

### DL-MECH-022 — Genotype-phenotype positioning: the reference genotype lies between the pure null (WOREE) and the hypomorph (SCAR12)
- **Status**: open · **Tag**: DATO (published phenotypes) + IPOTESI (positioning of the reference genotype)
- **Fonte**: Elsaadany L et al. 2016, BMC Med Genet (PMID 27495153, PMC4975905) — homozygous W44X, consanguineous family, 2 sisters; Table 1 = genotype-phenotype comparison on 6 families
- **Finding (DATO)**: in the **pure biallelic null** (W44X = p.Trp44Stop, exon 2 nonsense, NMD predicted): seizure onset at **7 weeks** in both sisters; **phenobarbitone, clonazepam, phenytoin, levetiracetam all failed** in the first case (topiramate/clobazam → *partial* response in the sister); **poor myelination already at 9 weeks**, absent at 23 weeks, **progressive demyelination**; thinning of the corpus callosum; fronto-temporal atrophy; **no microcephaly** (OFC +0.37 SD); optic disc pallor with **normal ERG**; metabolic and mitochondrial work-up **entirely normal**. Table 1: the **missense/hypomorphs** (SCAR12) instead have seizure onset at **9–12 months**, cerebellar ataxia, and **better response to antiepileptics**.
- **Disease relevance / implication**: **the keystone inference of this batch.** the reference genotype is a compound heterozygote: a **null-like** acceptor-site allele + a **missense** allele that *produces protein*. Its configuration places it **between** the two extremes of Table 1. If Q230P retains or can recover residual function — i.e. if the misfolding-dominance hypothesis is true and there is room for rescue — then the **expected shift is towards the SCAR12 extreme**: later onset, less fulminant course, **better responsiveness to antiepileptics**. It is precisely the operational rationale of the mission: the partial counts, and residual function is the variable one can act on. **Belief**: medium-high on the direction (convergence between Table 1 and the function-dose logic); small N, W44X never functionally validated (NMD only predicted).
- **Operational corollaries**: (a) **myelination already degrades at 9 weeks in the null** → it is the time-sensitive variable par excellence, and protecting the myelin window is a priority *now*, independently of any lever on WWOX; (b) **concrete EEG endpoints** that emerged: loss of sleep elements, discontinuous background in sleep, spasm count/hour on 24h EEG, delayed VEP with normal ERG; (c) **therapeutic gap**: in none of the W44X cases are vigabatrin, ACTH, cannabidiol or ketogenic diet documented → the literature on the null has never tested the levers that interest us.

- 🔴 **UPDATE — 2026-09-21: the therapeutic gap of corollary (c) HAS BEEN FILLED, AND THE FOUR LEVERS ALL FAILED, IN THE SAME PATIENT.** Source: `PMID 35573960` (Riva A, Nobile G, … Zara F, Iacomino M 2022, *Front Pediatr* 10:847549, PMCID PMC9100683, Genova), **read in full**; receipt `FTR-20260921-35573960-01`; audit [`woree_phenotypic_approach_audit_20260921.md`](../analysis/woree_phenotypic_approach_audit_20260921.md). Verbatim, personally verified against the artefact:
  > *"Several anti-seizure medications (ASM) were ineffective (i.e., valproate, **vigabatrin**, clonazepam, clobazam, levetiracetam, rufinamide, and **CBD oil**) or determined adverse events such as extreme drowsiness or increased secretions (i.e., phenobarbital, nitrazepam). Moreover, **three cycles of ACTH had very poor results**. **The ketogenic diet did not significantly improve seizures and was suspended.**"*
  - **Patient (of the published case report `PMID 35573960`):** biallelic null — a stop
    `c.790C>T` (p.Arg264\*) and an 84 828 bp deletion that removes exon 6, each from a
    unaffected parent. **Two null alleles: no residual protein, no missense allele.**
  - **Onset on the FIRST DAY OF LIFE**, against a declared WOREE mean of 2–3 months: it is the extreme early tail. Asymmetric tonic seizures several times a day up to 50/day, which *"never responded to any pharmacological treatment"*.
  - ⚠️ **Internal tension not explained by the paper, flagged and not resolved:** vigabatrin is listed among the ineffective ones **and is kept on therapy** at 70 mg/kg/day.
  - ⚠️ **The case is NOT West syndrome**, which limits the comparison: `hypsarrhythmia`, `burst`, `spasms`, `West syndrome` appear **zero times** (plain-text words, informative zeros). It is therefore not comparable to the vigabatrin-responsive infantile spasms reported elsewhere.
  - ⚠️ **Naming note, not a negative:** the string `cannabidiol` appears zero times **because the paper writes «CBD oil»**.
  - **What changes and what does not.** `n = 1`, a null/null genotype, an atypically early onset: **it is not a refutation of the four levers in WWOX-DEE**, and it is wrong to read it that way. But corollary (c) said *«the literature on the null has never tested the levers that interest us»*: **it has now tested them, once, and none worked.** The correct formulation from now on is: *the four levers were tried in one biallelic-null WOREE patient with first-day onset and none improved the seizures; none has been tried in a genotype with residual protein.*
  - 🔴 **And a second finding that touches `CLAIM 039` and goes in the opposite direction to cerebellar sparing** — **in prose**, so `D-14` does not screen it: *"a small inferior vermis"* already at **7 days**; *"Mild signal alterations were also noted at the level of the pons and **dentate nuclei**"* at 2y4m; *"inferior cerebellar vermis hypoplasia"* in the Discussion; and at the literature level *"cerebellar vermis hypoplasia … **have been described in most cases**."* ⚠️ **It is not, however, the same statement** as the spared cerebellar histology of the `lde/lde` rat: **median vermian hypoplasia on MRI and spared cerebellar cortex on light microscopy can both be true.** `thalam*` = **zero** in this patient, which is to be recorded because `26345274` reports selective mediodorsal thalamic degeneration in one of its five.
  - 🔵 **Append-only amendment, 2026-09-27 (wave-2 `provenance`, from `CC-20260922-VERMIS-HYPOPLASIA-FREQUENCY-01`; first-hand reading `FTR-20260927-38161429-02`, manifest `deepdive_manifests/PMID38161429.json`, 4 locators, STRICT PASS with 1 declared gap).** 🔴 **The literature clause *«cerebellar vermis hypoplasia … have been described in most cases»* is withdrawn as a frequency statement.** «In most cases» is a statement about a **denominator**, and no denominator supports it. The only collation whose declared subject is the radiological spectrum of WOREE — Battaglia et al. 2023, *Front Pediatr* 11:1301166, `PMID 38161429` / `PMC10757851`, 101 patients collated — records cerebellar vermis hypoplasia in Table 1 as **`Hypoplasia of the cerebellar vermis 2:2`** (a study's own count, not a rate over the collation), places it explicitly among the less frequent and less specific findings — *«cerebellar vermis hypoplasia were observed in a lower percentage of cases, and therefore these findings seem to be less specific»* — and reports a cohort of **five patients from two unrelated families** (Tabarki et al., ref. 51) in which *«Of note, the cerebellum was not affected»*. Predominant, for that same review, are *«hypoplasia of the corpus callosum and brain atrophy»*, not the vermis. **Correct formulation from now on:** *cerebellar vermis hypoplasia **is described** in WOREE cases* — ⚠️ **frequency NOT established**, `PREMISE: FREQUENCY_UNESTABLISHED`. **What does NOT change:** the prose findings of the Riva primary (`PMID 35573960`) remain intact — *«a small inferior vermis»* at 7 days, the signal alterations of pons and dentate nuclei, the vermian hypoplasia in the Discussion — and the receipt `FTR-20260921-35573960-01` is untouched: what is withdrawn is the frequency gloss built on top of the reading, not the reading. The direction towards `CLAIM 039` **remains open**, and weaker than it was written: a finding that occurs is not a finding that prevails. `REVIVAL_TRIGGER`: a collation with a declared denominator and uniform radiological criteria. ⚠️ **Limit of the source, declared:** Battaglia 2023 carries no cohort of its own — every number in its Table 1 is inherited from the studies it collates — so it can show that no denominator makes the finding common, not that the finding is rare.
  - 🔴 **Methodological lesson with consequences for every allelic-class census:** the second allele — an intragenic deletion of a single exon — **escaped exome CNV calling** in an expert centre (*"CNVs analysis was also unremarkable"*) and was found only with Q-PCR and confirmed with array-CGH. **Allelic-class censuses built on patients diagnosed by NGS are lower bounds for intragenic CNVs.**
  - ✅ **Experimental capability to note:** this group **holds patient fibroblasts and runs RT-PCR on the WWOX transcripts there** — exactly the class of assay that [[discovery_ledger_current#DL-BIO-002 — Transcript/protein of the acceptor-site allele, nominated by the exon 9 skipping prediction (SpliceAI/Pangolin)|DL-BIO-002]] names as missing for the acceptor-site allele.
- 🟡 **ADDITION — 2026-10-03 (intake wave 5, Scientist B, `CC-20261003W5-B-ALBARADIE-01`; read at source, receipt `FTR-20261003-35792847-01`).** [[paper_registry_current#PAPER 171]] gives **one allele on both sides of the WOREE/SCAR12 line**: three P47T homozygotes (the SCAR12 allele of [[paper_registry_current#PAPER 042]]) labelled WOREE by the authors, with onset at 6 months, no microcephaly, no optic atrophy, seizures controlled in two of three, and one sib ambulant with action tremor and ataxic gait. In the same series the Q230P **homozygote** presents at the severe end (onset 21 days, suppression-burst, optic atrophy, band heterotopia). `PREMISE: DATO` for the descriptions; `INFERENZA` for the reading that the WOREE/SCAR12 boundary is a continuum within an allele class rather than two allele-defined syndromes (n = 3, two families, no functional data). It does not position the reference genotype: Q230P homozygous ≠ the compound heterozygote, and a severe homozygous course says nothing about Q230P in trans with a splice-acceptor allele.
- **Interconnections**: [[claim_registry_current#CLAIM 019]], [[meta_human_spectrum_current]], [[meta_network_myelin_glia_current]], [[discovery_ledger_current#DL-MOL-007 — Systematic failure of symptomatic ASMs in severe WOREE → priority to disease-modifying levers|DL-MOL-007]] (failure of symptomatic ASMs), [[therapeutic_hypotheses_ledger_current#HYP-20260709-01 — Ketogenic diet with a WWOX-specific rationale (not merely an empirical antiseizure measure)|HYP-20260709-01]]

### DL-MOL-008 — pTyr33-WWOX peptide: a "restoration" candidate already tested in vivo in a neurological model
- **Status**: open · **Tag**: ESPANSIONE (to be pursued at the primary source)
- **Fonte**: Sze CI et al. 2015, Cell Death Dis (PMID 26355344, PMC4650446) — commentary; **primary source to be acquired**: Lo CP et al. 2008, Eur J Neurosci (PMID 18371080)
- **Finding (cited, not original)**: *"A small **Tyr33-phosphorylated WWOX peptide**, which mitigates **MPP+-mediated Parkinson-like syndrome in rats**, may be of therapeutic use in the restoration of neural function under WWOX deficiency in vivo."*
- **Disease relevance / implication**: it is the only **explicit therapeutic pointer already tested in an animal with a neurological phenotype** to emerge from the whole batch. A peptide-mimetic that restores a WWOX-dependent signal would bypass the problem of the variant (there is no need to correct the allele: the downstream function is replaced). **Belief**: low-medium — the datum is on MPP+/Parkinson, not on WWOX-null; the commentary reports no dose, no route of administration, nor BBB penetration. Not to be presented as an option: it is a bibliographic trail to be closed. **No false hope.**
- **Experiment / next step**: retrieve the full text of Lo 2008 (PMID 18371080) → dose, route, BBB, duration of effect, controls. If the peptide is active by the peripheral route, it becomes a serious lead; otherwise it stays ESPANSIONE.
- **Interconnections**: [[full_text_queue_current]] (FT to be created), [[therapeutic_hypotheses_ledger_current#HYP-20260709-04 — pTyr33-WWOX peptide as a functional rescue downstream of the variant|HYP-20260709-04]]

- 🔴 **STATUS UPDATE — 2026-09-21. Status: open → `refuted as a restoration lead`. Tag: ESPANSIONE → ESPANSIONE (closed in the negative direction).** This entry had remained `open` with the instruction «retrieve the full text of Lo 2008 … if the peptide is active by the peripheral route, it becomes a serious lead», while [[therapeutic_hypotheses_ledger_current#HYP-20260709-04 — pTyr33-WWOX peptide as a functional rescue downstream of the variant|HYP-20260709-04]] — which depends on this entry — had already been brought to **`refuted`** on 2026-07-09b. **Propagation omission: the therapeutic ledger knew, the discovery ledger kept pointing to a lead to pursue.** Closed here.
  - **The sign is inverted, and the primary itself says so.** From the abstract of Lo CP, Hsu L-J, Li M-Y, Hsu S-Y, Chuang J-I, Tsai M-S, Lin S-R, Chang N-S, Chen S-T 2008, *Eur J Neurosci* 27(7):1634–46 (PMID 18371080, [DOI](https://doi.org/10.1111/j.1460-9568.2008.06139.x), retrieved via PubMed): *"activated WOX1 plays an **essential role in the MPP+-induced neuronal death**"*, and *"Dominant-negative WOX1, a potent inhibitor of Tyr33 phosphorylation, **abolished** this event"*. In the system in which the peptide was tested, **WWOX activation is the death signal**: the peptide protects by **blocking** a WWOX-dependent pathway, not by replacing it. In a genotype **lacking functional WWOX protein there is no pTyr33 signal to block**, and inhibiting an absent function restores nothing.
  - **The Sze 2015 citation is faithful; it is the commentary's interpretation that does not hold.** Verified verbatim in the artefact `files/fulltext/PMID26355344_PMC_MCPtext.txt`: *"A small Tyr33-phosphorylated WWOX peptide, which mitigates MPP+-mediated Parkinson-like syndrome in rats, may be of therapeutic use in the restoration of neural function under WWOX deficiency."* **`D-15` applies to the content, not to the transcription:** LEGEND had correctly reported what the commentary says; the commentary says something its primary does not support. *(Tool note: the artefact renders the sentence without the concluding* in vivo *present in the original quotation — it is the known deletion of italic tokens by the extractor, not a source discrepancy.)*
  - **Independence, never recorded before in this entry:** Lo 2008 **is a work of the Chang/NCKU laboratory** (Chang N-S eighth author, Hsu L-J second, affiliation National Cheng Kung University). Primary and commentary therefore belong to **the same group**: the commentary is not an external reading that corroborates the primary, it is the same laboratory re-presenting its own datum in a therapeutic frame stronger than the one the datum bears.
  - **Acquisition status:** full text **not obtainable in this environment** — no PMCID (verified with `convert_article_ids`: the record returns only the PMID), and the Wiley full text is paywalled. It goes into the human acquisition package, **not** into the automatic reading queue. The FT entry announced here as «FT to be created» was never created and **must not be created as a reading target**: it is an acquisition debt.
  - ✅ **What remains, and it differs from the original hypothesis:** the peptide could be worth something as a **generic neuroprotectant**, because it blocks a downstream neuronal death pathway. It is a distinct mechanism, never tested in WWOX-deficiency, and **does not inherit the "restoration" rationale**. Do not present it as an option: there is no dose, route, BBB penetration or duration, in either of the two sources.
  - **Honesty note, unchanged with respect to HYP-20260709-04:** this closure rests on the **abstract** of the primary, not on a full reading. The abstract is explicit and self-contained on the point of sign, but an abstract is not a reading. **If the full text showed otherwise, the entry must be reopened.**

---

## Failure mode registrati (run 2026-07-09)

- **FM-006 — The inferential sweep does not detect retractions.** `batch_inferential_sweep.py` ranked **Bendinelli 2015 (PMID 26041563), a paper RETRACTED with a retraction notice of 15 August 2020 (*Mol Cancer* 19:126, PMID 32799870) for manipulation of the vinculin bands used as loading control in Figs. 2 and 3 (not of all western blots; the authors do not agree)**, as `CANONICAL_CANDIDATE` at rank #12, tier P1_HIGH. The `paper_registry` had already correctly confined it (`CORPUS P303`, `Role: background corpus only`, `Claim links: none`) → **no canonical claim was contaminated**, but the upstream gate was blind. → resolved with `retraction_check.py` wired into the triage (see capability log).
- **FM-007 — `OUT_OF_SCOPE_LIKELY` is keyword-based on the title and produces severe false negatives.** The script marked as out-of-scope *"Bubbling cell death"*, *"TRAPPC6AΔ is an extracellular plaque-forming protein in the brain"* and *"UV/cold shock..."* because "WWOX" does not appear in the title — but they are all works of the Chang lab on **WWOX-dependent mechanisms in the brain**, and one of them produced **DL-BIO-004**. The rule "OUT_OF_SCOPE ≠ out-of-discovery" is not a formality: it is what saved three needles in this run.
- **FM-008 — One-record-per-line input with no blank lines collapses into a single record.** `study_dedup_triage.py` → `split_pubmed_clipboard_blocks()` splits on `\n\s*\n+`; a file with 50 studies on 50 contiguous lines produces **only 1 record** with 50 PMID, silently. The first triage of this run returned "1 CORPUS_CATALOGUED" and was recognised as a bug before proceeding. → guard added.

---

## Run 2026-07-09b — closure of the 3 gaps (FT-018/019/020) + a correction to a lead from this same run

> Acquired: Abu-Remaileh & Aqeilan 2014 (HIF1α primary data, via PMC web) and Tochigi 2019 (full text, PMC6678113). Suzuki 2009 and Lo 2008 remain paywalled (Wiley, HTTP 402) → PubMed abstracts used as the primary source, with the resulting caution.

### Update DL-MOL-008 — CORRECTION: the pTyr33-WWOX peptide is **not** a "restoration", it is an inhibitor
- **Status**: open → **`refuted` (in the "restoration" reading)** · **Tag**: the correction is `DATO` (abstract of the primary source)
- **What had been recorded**: Sze 2015 (commentary) stated that the pTyr33-WWOX peptide *"may be of therapeutic use in the **restoration** of neural function under WWOX deficiency in vivo"*. I had recorded it as the only explicit therapeutic pointer of the batch.
- **What the primary source says** (Lo CP et al. 2008, *Eur J Neurosci* 27:1634-46, PMID 18371080, [DOI](https://doi.org/10.1111/j.1460-9568.2008.06139.x), via PubMed): *"activated WOX1 plays an **essential role in the MPP+-induced neuronal death**"*. WOX1 phosphorylated at Tyr33 is **pro-apoptotic**: it is the mediator of neuronal death, not its antidote. The synthetic pTyr33 peptide (11 aa) **blocks** the death — therefore it acts as a **competitor/inhibitor** of the pro-apoptotic function of WOX1, consistent with the fact that dominant-negative WOX1 (which inhibits Tyr33 phosphorylation) abolishes the apoptosis.
- **Why it matters**: the reference genotype is **deficient** in WWOX. A compound that **inhibits** the WWOX-dependent function does not "restore" anything in a context of deficit. The "restoration" rationale **falls**. The peptide could retain an interest as a generic neuroprotectant (it blocks a downstream neuronal death pathway), but this is *another* mechanism, not tested in WWOX-deficiency, and not what the commentary let one understand.
- **Method lesson → [[discovery_ledger_current#^fm-010|FM-010]]**: a commentary that summarises a primary can overturn its sense. Never promote a therapeutic lead from a commentary without reading the primary. The gate worked: the lead was recorded as `ESPANSIONE`, `Belief: basso-medio`, "bibliographic trail, not an option". **No false hope was generated.**
- **Honesty note**: the full text of Lo 2008 is paywalled (Wiley 402). The correction rests on the **abstract**, which however is explicit and unambiguous. If the full text showed a different mechanism, it must be reopened.

### DL-MECH-026 — The *lde* rat is the animal proxy of the acceptor-site allele of the reference genotype: exon 9 lesion → absent protein + audiogenic epilepsy in 95%
- **Status**: open · **Tag**: DATO (rat) + INFERENZA (transfer to the reference genotype)
- **Fonte**: Suzuki H et al. 2009, *Genes Brain Behav* 8(7):650-60 (PMID 19500159, [DOI](https://doi.org/10.1111/j.1601-183X.2009.00502.x)) — **abstract PubMed, full-text paywalled**; corroborated by the full text of Tochigi Y et al. 2019, *Int J Mol Sci* 20(14):3596 (PMID 31340538, PMC6678113, [DOI](https://doi.org/10.3390/ijms20143596))
- **Finding (DATO)**: the *lde/lde* rat carries a **13 bp deletion in exon 9 of Wwox** (`c.1190_1202del`, frameshift `p.Leu371Thrfs*53`). Western blot: **mutant mRNA present, protein undetectable** in testis and hippocampus (only a very faint band at 46.2 kDa, unstable mutant). Phenotype: dwarfism, postnatal lethality, male hypogonadism, **vacuoles in hippocampus and amygdala**, and **audiogenic seizures in 95% of the animals** (wild running → tonic-clonic convulsions), with EEG showing interictal spikes, fast waves during wild running and spike bursts in the clonic phase. Wwox is expressed in the CNS.
- **Additional datum from Tochigi 2019 (DATO)**: the **`+/lde` heterozygote expresses about half the protein**, with a band of normal molecular weight.
- **Disease relevance / implication**: **it is the genotypically closest model to the acceptor-site allele of the reference genotype that exists.** the acceptor-site allele hits the exon 9 acceptor; *lde* is an intra-exonic deletion of the same exon. Different molecular events, **same exon and same protein outcome: no functional protein**. This (a) **independently corroborates** that the splice-null side of the reference genotype is null-like at the protein level — until now it was an in-silico prediction (SpliceAI/MaxEntScan); (b) provides a **living model with a WWOX-dependent epileptic phenotype** on which to test levers; (c) the **audiogenic** epilepsy and the hippocampus/amygdala vacuoles are a concrete network phenotype, not an abstraction.
- **Belief**: high on the datum (WB + genetic mapping), medium-high on the transfer (different species; the reference class is null/missense while the rat is biallelic null → the rat models the *splice-null side*, **not** the missense allele).
- **Esperimento**: express human `WWOX-Q230P` in the *lde/lde* background → partial or absent rescue? It would be the first in vivo functional test of the missense allele of the reference genotype, on the genetic background that models the splice-null side.
- **Interconnections**: [[discovery_ledger_current#DL-BIO-002 — Transcript/protein of the acceptor-site allele, nominated by the exon 9 skipping prediction (SpliceAI/Pangolin)|DL-BIO-002]], [[discovery_ledger_current#DL-BIO-003 — Region-specific qPCR assay exon 8–9 vs core (exons 4–6): direct measurement of the effect of the acceptor-site allele|DL-BIO-003]] (exon 9 assay), [[therapeutic_strategies_current#TX-001 — Correcting a canonical splice-acceptor allele: RNA assay → ASO/editing choice|TX-001]] (ASO), [[discovery_ledger_current#DL-MECH-021 — Loss of wwox alters Ca²⁺ dynamics in vivo; rescue succeeds with the SDR/ADH domain alone|DL-MECH-021]] (zebrafish Ca²⁺), [[meta_gaba_paradox_current]]
- ⚠️ **The *lde* is NOT informative on the ASO lever**: it is a deletion, not a splicing defect. It does confirm, however, that "rescuing exon 9" is the right target.

### DL-MECH-027 — In *lde*: hypomyelination with reduced mature oligodendrocytes (PND 15-21) and **unchanged neuron number but reduced neurite outgrowth (MAP2)**. The substrate is rescuable (hypothesis; no rescue tested; PND 5-21)
- **Status**: open · **Tag**: DATO (rat) + INFERENZA (nature of the defect) + IPOTESI (reversibility)
- **Fonte**: Tochigi Y et al. 2019, *Int J Mol Sci* (PMID 31340538, PMC6678113) — **full text read in full**
- **Finding (DATO)**, cerebral cortex, PND 5/10/15/21:
  - **Number of neurons, cortical thickness and distribution per layer: NO difference** compared with wild-type. Wwox is not needed for neuronal proliferation or migration.
  - **MAP2 significantly reduced at all ages** → **impaired neurite outgrowth**, with neurons present.
  - **MBP and CNPase severely reduced (PND 5-21)**; **mature oligodendrocytes (APC/CC1) reduced (PND 15-21)**, both in cortex and corpus callosum.
  - Astrocytes (GFAP) and microglia (Iba1) reduced. **Wwox is expressed in neurons, astrocytes and oligodendrocytes, but NOT in microglia** (first report in oligodendrocytes) → the microglial decrease is probably secondary.
  - Wwox **increases with age** in the forebrain from PND5 to PND21 (rat myelination runs from PND10 to a peak at PND20).
- **Disease relevance / implication**: two needles.
  1. **"There is still substrate to rescue."** The damage is not neuronal death but **maturation and connectivity**: neurons present, short neurites, scarce myelin. It is the kind of damage on which a window-protection lever **could** act: **hypothesis, not result** — in the rat no rescue, no reversibility and no intervention age is tested (observation only at PND 5-21; cf. `DL-MECH-071`). Converges with [[discovery_ledger_current#DL-MECH-022 — Genotype-phenotype positioning: the reference genotype lies between the pure null (WOREE) and the hypomorph (SCAR12)|DL-MECH-022]] (in the human W44X myelination is already lost at 9 weeks).
  2. ⚠️ **The most valuable experimental gap identifiable today.** The paper measures **mature** oligodendrocytes (APC/CC1) but does **NOT count the precursors** (no NG2, PDGFRα, Olig2). It therefore **does not distinguish** between *arrest of OPC maturation* (precursors present that do not differentiate) and *loss/aplasia of the precursors*. **The difference is therapeutically decisive**: in the first case there are pro-myelinating agents that act precisely by unblocking OPC differentiation (clemastine, benztropine, miconazole, T3, quetiapine); in the second case there is nothing to unblock. The internal clues (normal neurons, differentiation defect, hypomyelination attributed also to delayed axonal growth) **lean** towards maturation arrest, but **do not demonstrate it**.
- **Belief**: high on the DATA (histology + WB, standard markers); **medium-low** on the arrest-vs-loss inference, which remains open.
- **Experiment (the most valuable to do/look for)**: count OPCs (NG2/PDGFRα/Olig2) in the *lde/lde* cortex, + in vitro differentiation assay of *lde/lde* OPCs ± pro-myelinating agent. It closes the gap and opens (or closes) an entire therapeutic lever.
- **Limits**: rat, males only, N≈3+3 per stage, no data beyond PND21, effect sizes not reported in the text (only significance thresholds). **Declared contrast with Hussain 2019** (murine KO: gliosis/microglial activation in the hippocampus) vs here (reduction of GFAP/Iba1 in cortex) → **the sign of the glial/neuroinflammatory phenotype is region- and model-dependent**. Do not assume a single direction for the reference genotype.
- **Reagenti riusabili**: anti-Wwox Sigma **HPA050992** (epitope aa 32-110, 100% identical in the rat); APC clone CC-1; MBP clone 1; CNP clone 11-5B; NeuN A60.
- **Interconnections**: [[meta_network_myelin_glia_current]], [[discovery_ledger_current#DL-MECH-022 — Genotype-phenotype positioning: the reference genotype lies between the pure null (WOREE) and the hypomorph (SCAR12)|DL-MECH-022]], [[therapeutic_hypotheses_ledger_current#HYP-20260709-07 — Pro-myelinating agents for the myelin window, **conditional on an experiment that nobody has yet done**|HYP-20260709-07]]

### DL-MECH-028 — WWOX binds HIF1α via **WW1**, not via SDR: the metabolic axis may be partially preserved in Q230P
- **Status**: open · **Tag**: DATO (primary data) + IPOTESI (implication for Q230P)
- **Fonte**: Abu-Remaileh M & Aqeilan RI 2014, *Cell Death Differ* 21(11):1805-14 (PMID 25012504, PMC4211377, [DOI](https://doi.org/10.1038/cdd.2014.95)) — **full text read via PMC**
- **Finding (DATO)**: GST-pulldown → **only constructs containing the WW1 domain precipitate HIF1α**. The mutant **GST-WWOX-WFPA (W44F + P47A, in WW1)** **does not bind** HIF1α. Co-IP confirms the endogenous interaction (HEK293 + MG132). In normoxia HIF1α is **barely detectable in the WT but abundant in the Wwox-KO**; in hypoxia WWOX does not modify its levels.
- **Disease relevance / implication**: **Q230P is in the SDR domain, not in WW1.** If binding to HIF1α requires WW1 and Q230P leaves WW1 structurally intact, then **the anti-HIF1α function of the missense allele could be partially conserved** — provided that the protein exists and is not degraded (which is precisely the doubt of [[claim_registry_current#CLAIM 019]]). Corollary: the metabolic phenotype of the reference genotype could be **less severe** than a pure null, and the severity would depend mainly on the **amount** of residual Q230P protein, not on its catalytic identity. To be held alongside the fact — opposite in direction — that the **SDR** mediates binding to tau/GSK3β/TPC6AΔ ([[discovery_ledger_current#DL-MECH-019 — Q230 falls in the SDR domain that mediates binding to tau/GSK3β/TPC6AΔ: intact catalysis ≠ preserved function|DL-MECH-019]]): **Q230P hits the scaffold function, perhaps not the anti-HIF1α one**. Testable functional dissociation.
- **Curiosity worth a flag**: the mutant used to abolish binding is **W44F/P47A**. **W44** is the same residue as the nonsense **W44X** of the case report ([[discovery_ledger_current#DL-MECH-022 — Genotype-phenotype positioning: the reference genotype lies between the pure null (WOREE) and the hypomorph (SCAR12)|DL-MECH-022]]) and **P47** is the same as **P47T** — a variant that LEGEND had used as a read-across stability bench, a use later **withdrawn**: it remains a **comparator**, **not** a transfer route ([[paper_registry_current#PAPER 007]]). The paper therefore shows that **those two residues are functionally critical for binding to HIF1α** — independent evidence of their importance. `INFERENZA`
- **Belief**: high on the binding (pulldown + mutant + co-IP); medium on the implication for Q230P (never tested).
- **Esperimento**: co-IP WWOX-Q230P × HIF1α (does WW1 binding survive?) + HIF1α levels in donor-derived fibroblasts.

### DL-BIO-007 — Serum lactate, glycaemia and insulin as in vivo metabolic biomarkers of WWOX deficiency
- **Status**: open · **Tag**: DATO (mouse) + IPOTESI (translatability) · **What is measured**: serum lactate, blood glucose, insulin · **Matrix**: serum · **Tier**: 2-3 (distal, not WWOX-specific)
- **Fonte**: Abu-Remaileh & Aqeilan 2014 (PMID 25012504, PMC4211377)
- **Finding (DATO, in vivo)**: Wwox-KO mice → **lethal hypoglycaemia**, **all dead within 4 weeks**, **significantly increased serum lactate**, **reduced serum insulin** with normal pancreatic islets. In KO MEFs: glucose uptake ↑ (rescue with WWOX re-expression), lactate ↑, **ATP ↓**, **OCR ↓**, NADH ↓.
- **HIF1α target genes upregulated in the Wwox-KO (DATO, qRT-PCR)**: **GLUT1, PDK1, HK2, PKM2**, triosephosphate isomerase, aldolase, PFK-1.
- **Disease relevance / implication**: ⭐ **this turns HYP-01 (ketogenic diet) from a two-hop inference into a chain with one measured link.** Until now the axis was: `WWOX↓ → HIF1α↑` (DATO) → `HIF1α → PDK↑ → ⊣PDH` (known biology, **not measured**). Now **PDK1 is measured as directly upregulated in the Wwox-KO**, together with GLUT1 and HK2. The block at the entry of pyruvate into the Krebs cycle is no longer merely plausible: its key enzyme is overexpressed. The ketogenic diet bypasses exactly that point.
- The **elevated serum lactate in vivo** offers a cheap biomarker, already assayable in the clinic (caution: **non-specific**, Tier 3 — it is not a biomarker of WWOX state, it is a distal consequence; not to be placed in the biomarker Tier 1/2 file, on pain of `BLOCK_BATCH_COMMIT` for biomarker discipline).
- **Belief**: high on the murine data; **medium-low** on the transfer to the reference genotype (the mouse is a total null and dies of hypoglycaemia at 4 weeks; the reference genotype does not → its metabolic phenotype is, if present, much milder).
- **Esperimento**: plasma lactate/pyruvate and glycaemia of the reference genotype (probably already available in the medical record); Seahorse OCR/ECAR on fibroblasts; **brain lactate via MRS**.
- **Interconnections**: [[discovery_ledger_current#DL-MECH-020 — WWOX loss induces a Warburg-like phenotype via HIF1α: a WWOX-specific mechanistic rationale for the ketogenic diet|DL-MECH-020]], [[therapeutic_hypotheses_ledger_current#HYP-20260709-01 — Ketogenic diet with a WWOX-specific rationale (not merely an empirical antiseizure measure)|HYP-20260709-01]], [[clinical_monitoring_endpoints_current]] (Tier 3, **non** biomarker Tier 1/2)

### DL-MOL-009 — Digoxin reverses the Wwox-dependent metabolic phenotype in vivo. An approved drug — and for exactly that reason dangerous
- **Status**: open · **Tag**: DATO (mouse) + `SAFETY_SIGNAL`
- **Fonte**: Abu-Remaileh & Aqeilan 2014 (PMID 25012504, PMC4211377)
- **Finding (DATO)**: the HIF1α inhibitor used is **digoxin**, administered i.p. (dose reported by the paper: 100 mg/kg — a likely typo for µg/kg, **to be verified on the original PDF**: 100 mg/kg of digoxin would be a massively lethal dose). Effect: **rapid and specific increase of blood glucose in the KO mice**, with reduced expression of PDK1 and PHD3 in the KOs but not in the WTs.
- **Relevance to the reference genotype / implication**: it is **the only already-approved drug that, in a Wwox-deficient model in vivo, corrects a Wwox-dependent phenotype.** As a mechanistic proof of principle it is strong: it confirms that the HIF1α axis is *pharmacologically* attackable downstream of the loss of WWOX.
- 🔴 **BLOCK 1 — red flag, not promotable**: digoxin is a cardiac glycoside with a **very narrow therapeutic window**, dose-dependent cardiac and **neurological** toxicity, multiple interactions, and no rationale to correct the problem of the reference genotype (which is not hypoglycaemia). The correct endpoint in the mouse was blood glucose; for the reference genotype the endpoint would be neuronal bioenergetics — **it is not the same clinical target.** `legend-safety-triage` is needed before any consideration, and in any case **[[therapeutic_hypotheses_ledger_current#HYP-20260709-01 — Ketogenic diet with a WWOX-specific rationale (not merely an empirical antiseizure measure)|HYP-20260709-01]] (ketogenic diet) dominates**: same metabolic axis, incomparably better safety.
- **Correct use of this lead**: as **target validation (HIF1α/PDK1)**, not as a therapeutic candidate.
- **To be verified**: the actual dose (µg vs mg) on the original PDF.

---

## Failure mode registrati (run 2026-07-09b)

- **FM-009 — MeSH terms are not experimental content.** Tochigi 2019 is indexed with *"Mitochondrial Diseases"*, *"Signal Transduction"* and *"Amino Acid Transport Systems, Acidic"* (EAAT/GLT-1). **None of the three corresponds to an experiment in the paper**: they are automatic indexing. A sweep that fished "mitochondria" or "glutamate transporters" out of these MeSH terms would produce a **non-existent** lead. → MeSH terms serve to *find* papers, never to *say what they contain*. Direct corollary of the rule "grep is not a method of analysis".
- **FM-010 — A commentary can overturn the sense of the primary it summarises.** Sze 2015 presented the pTyr33-WWOX peptide as a tool of *"restoration of neural function under WWOX deficiency"*; the primary source (Lo 2008) shows that WOX1-pTyr33 is **pro-apoptotic** and that the peptide **inhibits** neuronal death — that is, it acts as an antagonist, not as a replacement. → **No therapeutic lead can be promoted from a commentary/review without reading the primary.** See the correction to [[discovery_ledger_current#DL-MOL-008 — pTyr33-WWOX peptide: a "restoration" candidate already tested in vivo in a neurological model|DL-MOL-008]]. The damage was nil only because the lead was already tagged `ESPANSIONE` and "a bibliographic trace, not an option": **epistemic discipline did exactly the job it exists for.** ^fm-010

---

## Run 2026-07-09c — The decisive paper had been in the corpus all along, marked Tier A / priority-HIGH, never read

> Chasing the gap "OPCs counted?" (HYP-07) I arrived at Obeid 2026 GT → Oliver 2023 Epilepsia → **Johannsen 2018**. The latter studies **exactly Gln230** with functional data on donor-derived fibroblasts. It was on the registry as `CORPUS P383`, `Tier A`, `disease-level relevance: HIGH`, `Status: screened — corpus placeholder`, **"no deep-dive performed"**.

### 🔴 DL-MECH-029 — Q230P: normal transcript, **protein not detected**; translational versus degradative cause unresolved
- **Status**: open · **Tag**: **DATO** on the endpoint (donor-derived fibroblasts) + **IPOTESI** on the cause
- **Fonte**: Johannsen J, Kortüm F, Rosenberger G, Bokelmann K, **Schirmer MA**, Denecke J, Santer R. 2018, *Neurogenetics* 19(3):151-156 (PMID 29808465, [DOI](https://doi.org/10.1007/s10048-018-0549-5)) — **abstract PubMed; full-text closed (Springer)**. A registro come `CORPUS P383`.
- **Finding (DATO)**: two **cousins**, daughters of two distinct consanguineous unions [factual correction 2026-10-04, `BATCH_20261004_006`, from `CC-20261004W12-A-Q230P-01`, from the text *«Patient 2 is a cousin of patient 1»* and Fig. 2, verified by a blind audit of the locators; it replaces *«two sisters»*, and the remaining part of the superseded wording named a country, a geographic detail that this edition does not reproduce], **homozygous for a missense at the evolutionarily conserved amino acid Gln230**, in the catalytic SDR domain. Functional analysis on **donor-derived fibroblasts**: **qRT-PCR → normal WWOX transcript levels; Western blot → absence of WWOX protein.** Interpretation of the authors: *"impaired translation or **premature degradation** of the WWOX protein"*. Phenotype: early refractory epilepsy, **progressive microcephaly**, profound delay, MRI abnormalities, bilateral optic atrophy in one of the two. The authors describe them as the first individuals at the **most severe** end of the spectrum despite carrying **a single missense**.
- **Statement causale**: `Q230P —compatible_with→ normal_steady_state_WWOX_mRNA`; `Q230P —associated_with→ WWOX_protein_not_detected`; `cause ∈ {impaired_translation, insolubility, premature_degradation}` non discriminata.
- 🎯 **Relevance to the reference genotype — on two opposite fronts, both important.**

  **(1) PARTIAL VALIDATION of the LEGEND model.** Johannsen confirms the endpoint `mRNA normale + proteina non rilevata`, not the `misfolding → degradazione` step. ThermoMPNN Q230P = **+1.514 kcal/mol** and ESM-2/AlphaFold remain in-silico evidence of a plausible perturbation, not of a mechanism. `DATO + IPOTESI`

  **(2) UNFAVOURABLE PROGNOSTIC UPDATE, to be reported without softening it.** [[discovery_ledger_current#DL-MECH-030 — Genotype and mortality in WWOX-DEE: the most direct prognostic data that exist for the reference genotype (and its limits)|DL-MECH-030]] (Oliver 2023) shows that patients with **≥1 missense variant** have significantly better survival than **null/null**. But that advantage rests on an explicitly declared assumption, **"presumed, not demonstrated"**: that the missense is **hypomorphic**, that is, leaves residual function. **For Q230P this assumption is false**: there is no protein. The reference genotype, formally `null/missense`, could be **functionally null/null**. `INFERENZA` (strong).

  **Factual counterweights, not consolatory** — the real clinical variability is wide and must be faced: in the Oliver cohort, **Patient 2 is Q230P homozygous and is the oldest patient of the entire study (23 years and 11 months, alive)**; Patient 5, also Q230P homozygous, **died at 8 years**; Patient 1 (**Q230P + deletion of exons 7-8: the combination closest to that of the reference genotype**) is **alive at 4 years and 7 months**. Moreover: "absence" at the Western blot is a limit of sensitivity, not an absolute zero; and protein stability can be **tissue-specific** (a fibroblast is not a neuron).

  **(3) CORRECTED THERAPEUTIC CONSEQUENCE (BATCH_20260714_001).** The endpoint names a discriminating experiment, not yet a rescue. On the missense allele of the reference genotype:
  - there is no **transcription** defect (the mRNA is there, in normal amount);
  - there is no **NMD** (it is a missense, not a PTC);
  - an **ASO** is not needed (it is not a splicing defect);
  - the bottleneck can be **translation, insolubility or degradation**.

  The target is to be chosen **after** a measurement of nascent synthesis, solubility and half-life. [[therapeutic_hypotheses_ledger_current#HYP-20260709-02 — Boosting WWOX expression alone has an uncertain sign: it must be paired with stabilization of Q230P|HYP-20260709-02]] and [[therapeutic_strategies_current#TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)|TX-003]] remain conditional.
- **Belief**: high on the endpoint datum; low-medium on each specific mechanism; no direct therapeutic implication before the discrimination.
- **Esperimento:** allele-specific Western/qRT-PCR + pulse-labelling of synthesis + soluble/insoluble fractionation + pulse-chase; then orthogonal proteasomal/lysosomal probes with viability and functional readouts. No single negative probe closes the branch.
- ⚠️ **Critical assumption still open**: that the Q230P protein, once re-stabilised, is **catalytically and functionally active**. Johannsen does not test it. If it were stable-but-inert, proteostatic rescue would not give function. From [[discovery_ledger_current#DL-MECH-019 — Q230 falls in the SDR domain that mediates binding to tau/GSK3β/TPC6AΔ: intact catalysis ≠ preserved function|DL-MECH-019]] we also know that the SDR also mediates binding to tau/GSK3β/TPC6AΔ, so the readout must include **binding**, not only catalysis.
- **Interconnections**: [[claim_registry_current#CLAIM 019]], [[research_candidates_current#RC-013 — Experimental validation of Q230P instability|RC-013]], [[therapeutic_strategies_current#TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)|TX-003]], [[discovery_ledger_current#DL-BIO-001 — WWOX level + oxidoreductase activity in donor-derived fibroblasts, nominated by the predicted destabilization of the SDR missense allele (AlphaFold3/AlphaMissense)|DL-BIO-001]], [[discovery_ledger_current#DL-MECH-019 — Q230 falls in the SDR domain that mediates binding to tau/GSK3β/TPC6AΔ: intact catalysis ≠ preserved function|DL-MECH-019]], [[discovery_ledger_current#DL-MECH-030 — Genotype and mortality in WWOX-DEE: the most direct prognostic data that exist for the reference genotype (and its limits)|DL-MECH-030]]
- 🔎 **Provenance note**: **Markus A. Schirmer** is a co-author of both this paper and the Sp1/JNCI work read today ([[discovery_ledger_current#DL-BIO-003 — Region-specific qPCR assay exon 8–9 vs core (exons 4–6): direct measurement of the effect of the acceptor-site allele|DL-BIO-003]], PMID 26857392). The same Göttingen group produced both the exon 9 inclusion assay and the functional datum on Q230P — that is, **both pieces needed to characterise the two alleles of the reference genotype**. Potentially very high-value contact.

### DL-MECH-030 — Genotype and mortality in WWOX-DEE: the most direct prognostic data that exist for the reference genotype (and its limits)
- **Status**: open · **Tag**: DATO (cohort statistic) + IPOTESI (the assumption "missense = hypomorph")
- **Fonte**: Oliver KL, Trivisano M, … Scheffer IE. 2023, *Epilepsia* 64(5):1351-1367 (PMID 36779245, PMC10952634, [DOI](https://doi.org/10.1111/epi.17542)) — **full text read in full**. Already on the registry ([[paper_registry_current#PAPER 018]]) but **the genotype-survival datum had never been promoted to a claim**.
- **Finding (DATO)**:
  - **Explicit coding rule (Methods §2.4)**: *"coded as either **null** (i.e., frameshift, nonsense, **donor/acceptor splice site**, deletion) or **missense**"*. → the acceptor-site allele of the reference genotype (`c.1057-2A>G`, acceptor loss) is **null** by the paper's definition; Q230P is **missense**. **The reference genotype = class `null/missense`**, without ambiguity.
  - Cohort of 13 patients + 62 from the literature = 75. Classes: null/null n=45 (60%), **null/missense n=15**, missense/missense n=15.
  - **Survival (Kaplan-Meier, log-rank, p = .0085)**: null/null → **<50% at 5 years, ~25% at 10 years**. Groups with **≥1 missense** → **>75% at 5 years, >60% at 10 years**.
  - ⚠️ **The significant comparison is `null/null` vs `(null/missense + missense/missense)` POOLED.** The authors explicitly write: *"no difference between individuals with one or two missense variants… **no evidence to support an 'intermediate' phenotype**"*. Therefore there is **no** demonstrated intermediate step: the correct anchor for the reference genotype is the aggregate "≥1 missense" curve, not an interpolation.
  - **No median survival, no hazard ratio, no numerical CI** are reported. Overall mortality ~35%; dominant cause: **respiratory complications**.
  - Age at seizure onset **does not differ between the classes (p=.65)** → the genotype predicts **mortality**, not onset.
  - Cohort phenotype: median onset 5 weeks; focal 85%, epileptic spasms 77%, tonic 69%; **all** with slow background; MRI: frontotemporal and hippocampal atrophy, **severe optic atrophy in 100%**, very thin corpus callosum, white matter signal abnormalities; myelination delayed already at **day 15-19** in 2 patients; dystonia in 8/13 (wave-6 note, `CC-20261003W6-B-MOVEMENT-01`: the four WWOX rows of PMID 42068099 Table 2 — IESS, excessive startle/hyperekplexia, corpus callosum abnormalities, white matter changes — all cite this cohort and are re-descriptions, not corroboration; the 15/18 dystonia row of PMID 40217411 Table 2 pools unnamed primaries and cannot be de-duplicated against this cohort, so it is not additive); acquired microcephaly 10/13; **drug resistance in 12/13**; **no tumour** in any patient.
- **Relevance to the reference genotype / implication**: it is the most directly prognostic datum that exists, and it formally places the reference genotype **on the better side of the only statistically supported split**. **But** — see [[discovery_ledger_current#🔴 DL-MECH-029 — Q230P: normal transcript, **protein not detected**; translational versus degradative cause unresolved|DL-MECH-029]] — that advantage rests on an assumption (missense = hypomorph) that **for the specific variant of the reference genotype is contradicted by a functional datum**. The two things must be held together, not chosen at convenience. Honestly: the class statistic is a **population average**, it does not certify Q230P.
- **Serious limits**: tiny N per class; absence of HR/CI/medians; ascertainment bias (literature skewed towards the severe); **survival confounded by supportive care** (85% with gastrostomy); drug responsiveness does not protect (the only non-drug-resistant patient died at 8 years).
- **Drug signals (use, NOT efficacy)**: vigabatrin 7/10 used for the spasms; **cannabidiol: 4/4 continued it**; **ketogenic diet: only 1/3 continued it** (2 stopped for poor tolerance/benefit). ⚠️ **No measure of efficacy, no toxicity reported.** These are patterns of continuation, not evidence. **Wave-6 note (2026-10-03, `CC-20261003W6-B-CBDRESPONSE-01`):** the only genotype-stratified cannabidiol *response* row held for WWOX is PMID 40126049 Table 2 — three WWOX patients on >99 % purified CBD, added to a median of three ASMs, open-label, retrospective: mean seizure reduction 41.7 % (SD 38.2), ≥50 % responders 2/3, CGI-I improved 2/3, all at last follow-up (≥ 3 months); no allele, age, syndrome or follow-up length is printed, and the authors warn that rows of two or three may reflect chance. Not linkable to this cohort's four continuers (no shared centre named; overlap undetermined, INFERENZA). Count once as an unlinked aggregate; do not pool with the 4/4 continuation; not a genotype-specific efficacy result. **The KD signal is an honest counterweight to [[therapeutic_hypotheses_ledger_current#HYP-20260709-01 — Ketogenic diet with a WWOX-specific rationale (not merely an empirical antiseizure measure)|HYP-20260709-01]]**: in real clinical practice the KD was abandoned in the majority of the cases in which it was attempted.
- **SDR variants close to Q230 (DATO)**: in the window ~200-260, **Q230P is the only missense**; the others (p.Arg264Ter, p.Gln244ProfsTer26) are null. There is no second nearby missense on which to cross-check. Fine note: **p.Pro47** gives SCAR12 (→Thr) or WWOX-DEE (→Arg) → **it is the specific substitution, not only the position, that determines the severity.**
- **Usable monitoring endpoints**: serial MRI (frontotemporal/hippocampal/optic atrophy, corpus callosum thickness, progression of myelination — **they progress in 7/7**); **optic atrophy** (100%, present at every age); EEG evolution; **respiratory status** (dominant driver of mortality → surveillance target for "gaining time").
- **Interconnections**: [[claim_registry_current#CLAIM 019]], [[meta_human_spectrum_current]], [[discovery_ledger_current#DL-MECH-022 — Genotype-phenotype positioning: the reference genotype lies between the pure null (WOREE) and the hypomorph (SCAR12)|DL-MECH-022]] (which this **corrects**: the positioning was not an IPOTESI of mine, it was a published DATO not promoted)

### DL-MECH-031 — WWOX hypomyelination is **secondary to the neuron**, not a cell-autonomous oligodendrocyte defect. And the gene therapy window is neonatal
- **Status**: open · **Tag**: robust INFERENZA (myelin) + DATO (murine window)
- **Fonte**: Obeid M, Akkawi R, Repudi S, … Aqeilan RI. 2026, *Mol Ther Adv* 34(3):201791 (PMID 42422765, PMC13343157, [DOI](https://doi.org/10.1016/j.omta.2026.201791)) — **full text read in full**. **It was not on the registry with this PMID** (the working model cites it as "Obeid 2026"; the canonical claim is [[claim_registry_current#CLAIM 011]], verified **accurate**).
- **Finding (DATO)**: systematic comparison of promoters in neonatal ICV AAV9 on Wwox-null mouse. **hSynI (neuronal)** → robust and durable rescue (survival from ~3 weeks to ~1 year, ≈WT p=0.78; glycaemia normalised; weight, behaviour, fertility; **myelin (MBP) near-complete dose-dependent rescue**; **SWD reduced p<0.0001**; GFAP/Iba1 gliosis reduced). **MBP (oligodendrocytic)** → weak expression, **zero phenotypic improvement**. EF1α → no rescue; CMV/CBA → transient rescue. No hepatic expression; no overt toxicity; WPRE removed **as a precaution** (not for observed damage).
- ⚠️ **Confounder declared by the authors**: the failure of the oligodendrocytic arm *"may reflect the limited oligodendrocyte tropism of AAV9 following neonatal ICV administration rather than a lack of relevance"*, and all the vectors were tested at the same dose. **Therefore the AAV arm does not prove the thesis.** The real proof is **genetic** and comes from Repudi 2021: deletion of Wwox in **neurons (Synapsin-Cre)** or progenitors (Nestin-Cre) recapitulates the whole phenotype **including the myelin defects**, whereas deletion in **oligodendrocytes (Olig2-Cre)** and astrocytes (GFAP-Cre) **produces no evident abnormalities**.
- **Relevance to the reference genotype / implication**:
  1. **Reorients [[therapeutic_hypotheses_ledger_current#HYP-20260709-07 — Pro-myelinating agents for the myelin window, **conditional on an experiment that nobody has yet done**|HYP-20260709-07]]**: a pro-myelinating agent that acts **on the oligodendrocyte** has a weak rationale, because the oligodendrocyte is not the primary defect — it does not receive the axonal/activity signal. The question "are the OPCs there or missing?" (which I had posed as the decisive experiment) **is less decisive than I thought**: even if all the OPCs were there, pushing them would not be enough.
  2. **But it opens a better lever**: myelination is **activity-dependent**. If myelin depends on axonal activity, then **reducing the seizure burden and stabilising the network could in itself improve myelination** — that is, the "window-protection" lever already in the portfolio acquires a mechanistic rationale for a *structural* benefit, not only a symptomatic one. `IPOTESI`
  3. **The GT window (hard datum)**: the rescue works at **any point between P0 and P5** in the mouse. **Beyond P5 it has never been tested** — not because it fails, but because *"Wwox-null mice rapidly deteriorate… precluding effective intervention at later stages"*. The authors explicitly state that the limit *"likely reflects model-specific biological constraints and technical limitations, rather than a definitive boundary for therapeutic responsiveness"* and that human patients *"may exhibit different developmental trajectories… potentially allowing for later intervention"*. **Honestly: there is no positive datum that treatment outside the window works; and it is a door left open as research, not a result.**
  4. **Transferability to the reference genotype**: it is **gene replacement** (adds wild-type hWWOX) → in principle **genotype-agnostic**. A null/missense patient should be treatable at least as much as the tested null/null. No dominant-negative risk (recessive disease). The vector already uses **human hWWOX**.
  5. 🏭 **Translational signal**: three co-authors are employees of **Mahzi Therapeutics** (South San Francisco); Aqeilan is a consultant; funding Mahzi + WWOX Foundation. The paper is written in an IND-enabling key ("clinically relevant range", "viable path toward clinical intervention **in infants**"). **No clinical trial is mentioned** — it is preclinical. ⚠️ The declared target ("infants") is a signal on the **age eligibility criteria**, potentially unfavourable to older patients. **Directly relevant to the mission "the window is closing".** → targeted follow-up on Mahzi / WWOX Foundation for pipeline status, IND, age criteria. `ESPANSIONE`
- **Methodological limit**: myelin is measured **only as MBP intensity in immunohistochemistry** — no g-ratio, no electron microscopy, no oligodendrocyte count. The "near-complete" rescue is of MBP signal, not of ultrastructural myelin.
- **Interconnections**: [[claim_registry_current#CLAIM 011]] (verified accurate but under-captures the design details), [[therapeutic_strategies_current]], [[meta_network_myelin_glia_current]], [[discovery_ledger_current#DL-MECH-027 — In *lde*: hypomyelination with reduced mature oligodendrocytes (PND 15-21) and **unchanged neuron number but reduced neurite outgrowth (MAP2)**. The substrate is rescuable (hypothesis; no rescue tested; PND 5-21)|DL-MECH-027]]
- **Precision note (2026-10-27, `CC-20261027-SCIENTIST-C-W2-THERAPEUTIC-01`, independent verification `locator_audits/2026-10-27_w2_therapeutic_independent_verification.md`):** (a) the «near-complete MBP rescue» of the neuronal AAV rests on representative micrographs (Fig 6F: WT / LD / HD columns, no scale bar, no untreated KO column); the **only quantification of MBP** is KO against WT (Fig 6E, no treated arm; manifest `PMID42422765` entries 6, 7, 43). (b) The printed labels of Fig 6E (48/30/50/70 percent) are the size of the **reduction**, not the residual fraction: about 50, 72, 49 and 30 percent of residual MBP (corpus callosum, cortex, striatum, anterior commissure); entry 43 was corrected. (c) Point 2 of the list («reducing the seizure burden improves myelination») is an **assumption** (IPOTESI) with a non-WWOX counter-precedent: Knowles 2022 (PMID 35501379, abstract only) reports that seizure activity increases oligodendrogenesis and myelination in an epileptic network, so suppressing it does not imply more myelin.

---

## Failure mode registrati (run 2026-07-09c)

- **FM-011 — `CORPUS_CATALOGUED` + `Tier A` + `disease-level relevance: HIGH` + `no deep-dive performed` is a combination that should sound an alarm.** `CORPUS P383` (Johannsen 2018) contained **the experimental functional datum on the exact variant of the reference genotype** and was marked with the highest relevance — and yet it remained a placeholder while LEGEND built the same conclusion in silico from scratch (CLAIM 019, three models, RC-013). It was not a triage error: the triage **had classified it correctly**. It was an error of **reading priority**. → **Proposed micro-upgrade**: a check that lists the `CORPUS` entries with `Tier: A` **and** `disease-level relevance: HIGH` **and** `no deep-dive performed`, and brings them to the top of the reading queue, *before* any new batch. The gold was not in the details of a new study: it was in a study that we had already catalogued and not opened.
- **FM-012 — An elegant inference does not replace the search for the proof.** LEGEND had correctly predicted the mechanism of Q230P with three converging in-silico models, and was rightly satisfied with it. But the **experimental proof had existed since 2018**. The right question was not *"how robust is my prediction?"* but *"has anyone already measured it?"* — which costs one PubMed query. → Before opening a `research_candidate` to validate a hypothesis experimentally, **search whether the datum already exists** in the literature.

---

## Run 2026-07-10 — The unread gold, opened. The WWOX allelic series closes, and shifts the question.

> I ran the `unread_gold.py` gate instead of opening the new batch. The 5 never-read Tier-A/priority-HIGH papers produced more than the batch. In parallel, from the new batch I extracted **Mallaret 2014** (P47T), which is the missing piece of the series.

### ⭐ DL-MECH-033 — The WWOX allelic series: **protein quantity does not predict severity. Residual function matters.**
- **Status**: open · **Tag**: DATO (four independent sources on patient fibroblasts/organoids) + INFERENZA (the rule)
- **Fonti**: Mallaret M et al. 2014, *Brain* 137:411-419 (PMID 24369382) · Johannsen J et al. 2018, *Neurogenetics* (PMID 29808465) · Steinberg DJ et al. 2021, *EMBO Mol Med* (PMID 34268881, PMC8350905, **full text read**) · Abdel-Salam G et al. 2014, *Orphanet J Rare Dis* (PMID 24456803, **full text read**) · Aldaz CM et al. 2014, *BBA* (PMID 24932569, **full text read**)

| Variant | Domain | **Measured protein** | **Function** | Phenotype |
|---|---|---|---|---|
| **P47T** | WW1 | **normal** (WB patient fibroblasts, 3 passages vs 4 controls) | **PPxY binding abolished** (pull-down); SDR *"presumably still functional"* | **mild SCAR12** (alive at 17-26 years) |
| **G372R** | SDR | *"barely any signal"* (IF patient organoids) | ? | **mild SCAR12**; forebrain organoids with **normal** cortical development and astrogenesis, no excess DNA damage |
| **Q230P** | SDR | **absent** (WB patient fibroblasts; normal transcript) | ? | **severe WOREE** |
| **p.Arg54\*** | — | zero (nonsenso) | zero | **letale a 16 mesi**, microcefalia progressiva, retinite pigmentosa precoce |
| *Wwox^gt/gt* (hypomorphic mouse) | — | low but **detectable** | partial | **viable**, shortened lifespan |
| *Wwox*-KO (mouse) | — | zero | zero | death at 3-4 weeks |

**Append-only correction to the row `Wwox^gt/gt` (BATCH_20260926_ALDAZ_R6):** «low but detectable» holds only for the testis among the tissues assayed; kidney, thymus, spleen and liver are below the detection threshold and the brain was not tested. «Partial function» is a structural inference on the Wwox–β-geo fusion, not a functional measurement. Viability carries a cumulative survival cost (Breslow p = 0.0188); no quantitative CNS rescue threshold follows from this comparison. See `PAPER 098`.


- **The two observations that break the simple model:**
  1. **P47T has protein at normal levels and completely abolished WW1 binding — and yet the phenotype is mild.** The authors attribute the mildness to the fact that *"the dehydrogenase/reductase domain of the mutant protein is presumably still functional"*. → **WW1/PPxY-binding function is not essential for a severe phenotype. The SDR is.**
  2. **G372R is in the SDR, has almost undetectable protein at IF — and yet the phenotype is mild** and its organoids are almost normal. Steinberg notes it explicitly in the Discussion: in healthy heterozygous parents WWOX expression varies widely, in affected homozygous patients very little, and they ask *"whether the disease severity is correlated with the **functional levels** of WWOX rather than the total expression levels."*
- **Consequence for the reference genotype — and for HYP-08 (important, and not the one I hoped for):**
  The dose-protein→severity relationship is **true in the mouse** (viable hypomorph vs lethal null) but **is not enough to explain the human series**. Q230P and G372R are **both in the SDR** and **both** give little detectable protein — but one gives severe WOREE and the other mild SCAR12. **The difference cannot be the amount alone.**
  → **The right question is not "how much Q230P protein can we rescue" but "is the rescued Q230P protein functional?"** It is exactly the assumption that I had already marked as untested in [[therapeutic_hypotheses_ledger_current#HYP-20260709-08 — SDR missense allele: distinguish synthesis defect, insolubility and turnover before proteostatic rescue|HYP-20260709-08]]. Now we know that **it is the assumption on which everything rests**, and that a natural control exists to test it.
- **💡 Zero-cost structural hypothesis, immediately testable (new):** LEGEND has already calculated that **Gln230 is buried in the core of the SDR** (relSASA 0.00, on an α-helix) and strongly destabilising (ThermoMPNN ΔΔG +1.51 kcal/mol; ESM-2 LLR -9.08, the worst substitution of the site). **If G372R turned out to be superficial and little destabilising**, the allelic series would be explained by **folding stability** — and HYP-08 would come out strengthened. If instead G372R were also buried and destabilising, then the amount of protein explains nothing and the difference is functional/qualitative (e.g. **Q230P might not be only unstable but proteotoxic/aggregating**). → **Run the same pipeline (AlphaFold + relSASA + ThermoMPNN + ESM-2) on G372R and P47T.** Cost: nil. Value: discriminates between the two scenarios that decide HYP-08. **This is the priority next in-silico step.**
- **Belief**: high on the individual DATI (all on patient cells); medium on the unifying inference (heterogeneous measures: WB on fibroblasts vs IF on organoids — **not quantitatively comparable**; it is a real limit, not a rhetorical one).
- **Interconnections**: [[claim_registry_current#CLAIM 019]], [[claim_registry_current#CLAIM 007]], [[claim_registry_current#CLAIM 008]] (the caution "P47T ≠ Q230P" was correct and is now **explained**: different domains, different mechanisms), [[discovery_ledger_current#DL-MECH-026 — The *lde* rat is the animal proxy of the acceptor-site allele of the reference genotype: exon 9 lesion → absent protein + audiogenic epilepsy in 95%|DL-MECH-026]], [[therapeutic_hypotheses_ledger_current#HYP-20260709-08 — SDR missense allele: distinguish synthesis defect, insolubility and turnover before proteostatic rescue|HYP-20260709-08]], [[research_candidates_current#RC-013 — Experimental validation of Q230P instability|RC-013]]
- 🔵 **Append-only, 2026-09-22 (Orchestrator) — the in-silico experiment that this entry calls *"the priority next in-silico step"* HAS BEEN CARRIED OUT.** The result is in [[discovery_ledger_current#⭐ DL-MECH-037 — Q230P is **the only one of the three variants to be a core-folding lesion**. ΔΔG did not say so; burial did.|DL-MECH-037]], 87 lines further down in this same file, and **neither of the two branches foreseen here wins cleanly**: G372 is superficial (relSASA 0.163, branch 1) **but** as destabilising as Q230P (ΔΔG +1.58 vs +1.51, branch 2). What discriminates is not the ΔΔG — it is the **burial**. The decisive control was not G372R but **P47T/P47R**: same residue, almost identical ΔΔG, opposite phenotypes. Pointer added because a reader landing here is informed that the experiment is pending, and the outcome was not reachable from this entry. **No content of this entry is modified.**
- 🔵 **Append-only, 2026-09-26 (`BATCH_20260926_MALLARET`) — the P47T row is stronger than its source.** In Mallaret 2014 (PMID 24369382) the abundance of the P47T protein is judged *"based on visual inspection"* in the fibroblasts of a single patient, without densitometry: it is **present and similar to controls by eye, not quantified** — not "at normal levels" as a measurement. The lost binding is **in vitro, towards a single PPPY peptide** (WBP1); the generalisation to PPxY motifs is the authors' caption. The conclusion of this entry does not depend on that word; see [[claim_registry_current#CLAIM 030]]. **No other content is modified.**
- 🔵 **Append-only correction, 2026-09-27 (wave-2 `development`, `CC-20260922-POSTNATAL-SVZ-01` §4 (c) [ref corrected 2026-09-28 from "§4c" · CC-20260928-SECTION-REFS-01]/§7a–b) — it holds for the row `G372R` here too:** the *«barely any signal»* is **unquantified** IF in the ventricular zone of organoids, `n = 2` affected against **heterozygous carrier comparators** (not wild type), in a work that declares strong variability among healthy heterozygotes; and the review sentence that would give G372R normal protein (PMID 33255508) **is not a measurement** and cites a primary that for G372R does not measure protein (*«No protein was measured in Family 2 at all»*, `fulltext_dossiers/PMID24369382.md` §2, complete reading `FTR-20260913-24369382-01`). Detail, locator and `REVIVAL_TRIGGER` in the twin correction of [[discovery_ledger_current#⭐ DL-MECH-037 — Q230P is **the only one of the three variants to be a core-folding lesion**. ΔΔG did not say so; burial did.|DL-MECH-037]]. **The row is not overturned; its boundary is written. No other content of this entry is modified.**

### 🎯 DL-MECH-034 — The Warburg phenotype is confirmed **in human neural tissue**: it closes the gap that weakened the ketogenic hypothesis
- **Status**: open · **Tag**: DATO (RNA-seq on human brain organoids)
- **Fonte**: Steinberg DJ et al. 2021, *EMBO Mol Med* (PMID 34268881, PMC8350905) — **full text read in full**; public RNA-seq on **GEO GSE156243**
- **Finding (DATO)**: RNA-seq of WWOX-KO brain organoids (week 15) → GSEA/GO show **inhibition of ATP synthesis coupled to electron transport and of oxidative phosphorylation**, with **enrichment of glycolysis/gluconeogenesis**.
- **Why it matters**: in [[discovery_ledger_current#DL-MECH-020 — WWOX loss induces a Warburg-like phenotype via HIF1α: a WWOX-specific mechanistic rationale for the ketogenic diet|DL-MECH-020]] and [[therapeutic_hypotheses_ledger_current#HYP-20260709-01 — Ketogenic diet with a WWOX-specific rationale (not merely an empirical antiseizure measure)|HYP-20260709-01]] I had written the caveat: *"the Warburg phenotype is documented in MEFs and in cancer, **never in the WWOX-deficient neuron**"*. **That caveat falls.** The OXPHOS↓/glycolysis↑ shift is now documented in **three-dimensional human neural tissue**, in an independent model and with a different technique (transcriptomics, not Seahorse). The WWOX-specific mechanistic rationale of the ketogenic diet comes out substantially strengthened.
- **Other altered axes (DATO)**: **chronically activated Wnt** (nuclear β-catenin ~1.7×; WNT1/2B/3/3A/5A/8B, LEF1, AXIN2 ↑) — partially recovered by W-AAV; **Shh ↑** (SHH, GLI1, PTCH1, HHIP); **autophagy ↓** (RB1CC1/FIP200, MDM2, RB1); **mTOR/EIF4EBP1 ↓**. Progressive cortical dyslamination (layers I-IV ↓, CUX1/RELN ↑).
- **Belief**: high on the transcriptomic datum; **medium** on the leap from transcriptome→metabolic flux (gene expression is not flux: Seahorse/fluxomics on the organoids would be needed). Note: low n (WT n=2, KO n=4).
- 🔵 **Append-only correction, 2026-09-27 (`BATCH_20260927_001`, `CC-20260826-MTOR-DIRECTION-01`):** in the row **Other altered axes** the tag `(DATO)` is to be read as **transcriptomic DATO — not locator-anchored, non-FDR, n = 2/4** for the entry `mTOR/EIF4EBP1 ↓` and for `autofagia ↓`. The recorded direction is **preserved**; only its evidential type changes. Verified: `deepdive_manifests/PMID34268881.json` carries 18 verbatim locators and **none** names mTOR, `EIF4EBP1` or autophagy, and the dossier does not name them — the only occurrence in the repository is this prose row. No protein, no p-S6, no p-4E-BP1, no LC3-II/p62, no autophagic flux, no rapamycin arm. mTOR inhibitors remain `DEPRIORITIZE` at every level: what changes is the *why* — from «it points in the wrong direction» to «it has never been measured». `REVIVAL_TRIGGER`: a **protein** measurement of mTORC1 (p-S6 S235/236 and S240/244, p-4E-BP1/total 4E-BP1 ratio, with a positive assay control) in a WWOX-deficient neuronal system that shows **hyperactivation**, or a measurement of autophagic **flux** (LC3-II/p62 ± bafilomycin A1) that fixes the **sign** of the WWOX→autophagy relationship. The proteostasis/CMA axis of the degradation of the WWOX protein **is not touched**: it shares the word `autophag` and nothing else.
- **Esperimento**: Seahorse OCR/ECAR on WWOX-KO organoids; and, for the reference genotype, on fibroblasts/LCL.
- ⚠️ **But see the contradiction in [[discovery_ledger_current#⚠️ DL-BIO-008 — Lactate contradiction: high in mouse serum, **"extremely low" in human brain MRS**|DL-BIO-008]]** before considering the rationale closed.
- **Interconnections**: [[meta_metabolism_current]], [[discovery_ledger_current#DL-MECH-020 — WWOX loss induces a Warburg-like phenotype via HIF1α: a WWOX-specific mechanistic rationale for the ketogenic diet|DL-MECH-020]], [[therapeutic_hypotheses_ledger_current#HYP-20260709-01 — Ketogenic diet with a WWOX-specific rationale (not merely an empirical antiseizure measure)|HYP-20260709-01]]

### ⚠️ DL-BIO-008 — Lactate contradiction: high in mouse serum, **"extremely low" in human brain MRS**
- **Status**: open · **Tag**: DATO (both) — **unresolved contradiction**
- **Fonti**: Abu-Remaileh & Aqeilan 2014 (PMID 25012504): Wwox-KO mice → **significantly increased serum lactate**, lethal hypoglycaemia. · Davids et al. 2019, *Hum Mutat* (PMID 30362252, PMC6296882, **full text read**): WWOX EIEE28 patient, **MR spectroscopy → globally reduced non-essential amino acids and extremely low brain lactate**. · Abdel-Salam 2014 (PMID 24456803): WOREE null/null patient → **entirely normal metabolic screening** (ammonium, lactate, amino acids, organic acids, VLCFA).
- **The problem**: the Warburg model predicts **high lactate** (glycolysis ↑ → more lactate). The mouse confirms it in serum. **The only available human brain spectroscopy datum says the opposite**, and the only complete human metabolic screening is normal.
- **Possible readings (none demonstrated)**: (a) **compartmental** difference (serum ≠ brain); (b) **species** difference (the KO mouse dies of hypoglycaemia, the human does not); (c) in a brain with depressed OXPHOS **and** glycolytic flux reduced by low neuronal demand, lactate can be low; (d) the MRS is a single case, with a phenotype confounded by a second variant (**HSPG2**, perlecan).
- **Operational consequences (important):**
  1. **Lactate is NOT a reliable biomarker of WWOX status** → downgrade [[discovery_ledger_current#DL-BIO-005 — Pannello funzionale WWOX–HIF1α/GLUT1/PKM2 + alanina|DL-BIO-005]] from candidate to **ambiguous signal**; do not place it in `biomarker_candidates` (it would be Tier 3 anyway, distal).
  2. **It does not directly weaken the rationale of the ketogenic diet** (which rests on the PDK1→PDH block and on depressed OXPHOS, not on lactate), **but it removes the easiest endpoint** to verify it. Seahorse/OCR on donor-derived cells remains a useful general screen, but it is **not** the correct endpoint nor the only one: the endpoints that discriminate are PDH-specific (PDH activity in a lysate that preserves phosphorylation, phospho-PDHA1 Ser293 [UniProt P08559 numbering], 13C tracing, pyruvate/lactate ratio; corrected 2026-10-27).
  3. It is a reminder: **the direction of human WWOX-deficient metabolism has not been measured.** It must be measured before building on it.
- 🔵 **NOTE — 2026-10-26 (`CC-20261026-SCIENTIST-A-LUCASCLARKE-01`, `BATCH_20261019_018`; fly result, NOT WWOX-DEE EVIDENCE).** In the published Lucas-Clarke 2026 *Drosophila* Abeta42 model ([[paper_registry_current#PAPER 567]]) lactate is **conditional**: it rises only with *Wwox* reduction plus amyloid (interaction F 23.606, padj 0.0174; knockdown effect +1.30 log2 with Abeta42 and -0.43 log2 in the LacZ background, nominal), on whole heads (not serum, not a brain-region spectroscopy readout). The paper therefore neither supports nor contradicts the human brain MRS datum «extremely low», and it adds a reading to the list above (stress-conditional lactate, a reading the fly is compatible with and does not test in any human tissue); the human sign stays unmeasured.
- **Interconnections**: [[discovery_ledger_current#DL-BIO-007 — Serum lactate, glycaemia and insulin as in vivo metabolic biomarkers of WWOX deficiency|DL-BIO-007]] (downgraded), [[discovery_ledger_current#🎯 DL-MECH-034 — The Warburg phenotype is confirmed **in human neural tissue**: it closes the gap that weakened the ketogenic hypothesis|DL-MECH-034]], [[therapeutic_hypotheses_ledger_current#HYP-20260709-01 — Ketogenic diet with a WWOX-specific rationale (not merely an empirical antiseizure measure)|HYP-20260709-01]], [[clinical_monitoring_endpoints_current]]

### DL-MECH-035 — Depolarizing GABA in WWOX-KO organoids: why standard antiseizure drugs underperform
- **Status**: open · **Tag**: DATO (organoids) + INFERENZA (clinical)
- **Fonte**: Steinberg DJ et al. 2021 (PMID 34268881, PMC8350905)
- **Finding (DATO)**: in WWOX-KO organoids, **GAD67 (GABAergic) markedly increased**, VGLUT1 (glutamatergic) unchanged; concordance at RNA (GAD1/GAD2 ↑); GABA receptors (GABRB3, GABRB2) ↓. Electrophysiology (LFP, week 7): power increased in the **slow oscillations 0.25-1 Hz**, reduced at 30-79.9 Hz; under challenge with **4-aminopyridine 100 µM** the KOs are significantly hyperexcitable, with increased cross-frequency δ:HFO coupling (signature of a pre-critical state). WOREE patient neurons: firing frequency **~4× that of the parents** (P<0.0001), **completely normalised** by the W-AAV rescue (P=0.77 vs parents). The lentiviral rescue recovers the power spectrum.
- **Interpretation of the authors (INFERENZA)**: in immature neurons GABA is **depolarising**; an excess of GABAergic signal in this context is **excitatory**, which would explain why classic GABAergic antiepileptics yield little in WOREE.
- **Relevance to the reference genotype**: it converges directly with [[meta_gaba_paradox_current]] (already "emerging / high-priority" in the system) and with the clinical **DATO** of drug resistance (12/13 in Oliver 2023; all AEDs failed in the W44X; only *partial* response to valproate+lamotrigine in Abdel-Salam). ⚠️ **Safety note consistent with what is already on the registry**: vigabatrin acts by increasing GABA — and in LEGEND it is already `conflicting evidence — non pro-vigabatrin` ([[claim_registry_current#CLAIM 001]]). This mechanistic datum **offers a rationale for why**. It is not medical advice: it is a mechanistic hypothesis to bring to the treating team.
- **Reusable endpoints**: LFP power in the 0.25-1 Hz band (AUC), cell-attached firing frequency, GAD67/VGLUT1 ratio.
- **Belief**: high on the datum in organoids; medium-low on clinical transfer (organoids = immature tissue by construction; depolarising GABA is expected in *any* genotype in that context → the KO-vs-WT comparison is however internal and holds).

### DL-MOL-010 — The bench to test HYP-08 already exists. Only one reagent is missing, and the reference genotype has it.
- **Status**: open · **Tag**: ESPANSIONE (azione), fondata su DATO (le linee esistono)
- **Fonte**: Steinberg DJ et al. 2021 (PMID 34268881) — Materials & Methods, Tables EV3-EV5
- **Finding (DATO)**: the **Aqeilan** laboratory owns and has characterised: **hESC WWOX-KO** lines (WiBR3, CRISPR); a **stable W-AAV rescue** line (WWOX cDNA in the AAVS1 safe-harbour); **lenti-WWOX** for mosaic rescue; **iPSCs from a WOREE patient** (WSM family, `c.517-2A>G`, splice, homozygous); and — decisive — **iPSCs from a SCAR12 patient with a missense in the SDR domain** (WPM family, **G372R**, homozygous). Complete readout platform: brain and forebrain organoids, electrophysiology (LFP + cell-attached), DNA damage foci (γH2AX/53BP1), astrogenesis, RNA-seq (GEO **GSE156243**), published antibody and primer panels.
- **Why it is the most actionable lead of the ledger**: HYP-08 asks one thing only — *if we stabilise the Q230P protein, does it recover function?* To answer it **a cell line with an SDR missense** and **a functional readout** are needed (not of abundance — see [[discovery_ledger_current#⭐ DL-MECH-033 — The WWOX allelic series: **protein quantity does not predict severity. Residual function matters.**|DL-MECH-033]]: abundance deceives). **The Aqeilan lab has both**, and already has a **perfect natural control**: G372R, an SDR missense with a *mild* phenotype. Comparing **Q230P vs G372R vs P47T vs null** in the same system, measuring function (not quantity), is **the experiment that decides the whole hypothesis**.
- **What is missing**: an iPSC line with **Q230P**. The reference genotype can provide it (PBMC → iPSC is routine; the lab has already done exactly this for two families).
- ⚠️ **Constraint emerging from the same paper (BLOCK 1, and it concerns GT too)**: the W-AAV rescue was **supra-physiological and in all cell populations**, and gave **only partial** recovery; the authors insist on *"the importance of optimizing population-targeted delivery and fine-tuning of expression levels"*. And loss of WWOX causes **proliferation of progenitors with DNA damage and loss of the apoptotic checkpoint**. → **Neither too little nor too much WWOX.** It holds for gene therapy and it holds for any boost strategy.
- **Interconnections**: [[therapeutic_hypotheses_ledger_current#HYP-20260709-08 — SDR missense allele: distinguish synthesis defect, insolubility and turnover before proteostatic rescue|HYP-20260709-08]], [[therapeutic_strategies_current#TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)|TX-003]], *research-group knowledge base (not published)*, [[research_candidates_current#RC-013 — Experimental validation of Q230P instability|RC-013]]

### DL-MECH-036 — Known and druggable WWOX degradation pathways (but probably not the right ones)
- **Status**: open · **Tag**: DATO (citato in review, primari da recuperare) + IPOTESI
- **Fonte**: Aldaz CM, Ferguson BW, Abba MC 2014, *BBA* 1846(1):188-200 (PMID 24932569, PMC4151823) — **full text letto**
- **Finding (DATO, cited)**: WWOX is degraded via **polyubiquitination and the proteasome**. **ACK1** phosphorylates WWOX on **Tyr287**, triggering its rapid degradation; WWOX is also a substrate of the E3 ligase **ITCH**. Furthermore: disruption of the SDR domain **alters subcellular localisation** (perinuclear/Golgi), and the catalytic residues S281A/Y293F/K297A are necessary **both** for enzymatic activity **and** for perinuclear localisation.
- **Relevance to the reference genotype / the caution that matters**: there are **known degradation pathways that can in principle be targeted** (ACK1, ITCH). But they are mechanisms of **regulated degradation** (phosphorylation → ubiquitination), **not** of quality control of a misfolded protein. The misfolding of Q230P would likely be handled by the **ERAD/chaperone quality control** system, which is something else. → **Do not assume that inhibiting ACK1/ITCH rescues Q230P.** The chemical chaperones (4-PBA, TUDCA), which act on folding, **do not appear in any of these papers**: they remain IPOTESI from external literature. `IPOTESI`
- **Corollary on Q230P (additional INFERENZA)**: if the SDR **also** governs localisation, Q230P could simultaneously compromise **stability, catalysis and localisation**. The functional readout must include **subcellular localisation**, not only activity and binding.
- ⚠️ **Conflict between laboratories to be recorded** (`conflicting evidence`): Aldaz places WWOX in a **perinuclear/Golgi** location and **denies** ever having observed apoptosis from transfection, attributing the pro-apoptotic role reported by the Chang lab to an **artefact of the adenoviral vectors**; the Chang lab places it in **mitochondria and nucleus** with stress-induced translocation. Localisation is precisely what the SDR determines → **the dispute directly touches Q230P** and must be kept open, not resolved by preference.

---
- 🔵 **Append-only correction, 2026-09-26 (`B3`):** The necessity of the SDR residues S281A/Y293F/K297A for perinuclear localisation is an unpublished observation of the authors of the review `PMID 24932569`; the consequence proposed for Q230P remains an inference conditional on that premise, not a primary datum.

## Failure mode registrati (run 2026-07-10)

- **FM-013 — "More protein" is not the goal; "more function" is. And supra-physiological rescue is a risk, not a success.** Steinberg rescues with supra-physiological expression in all cell populations, obtains a **partial** recovery, and explicitly warns of *"fine-tuning"*. WWOX-loss causes proliferation of damaged progenitors and loss of the apoptotic checkpoint; WWOX is a pro-apoptotic oncosuppressor in some contexts. → **Any lever (GT, chaperone, boost) must aim at physiological levels, not maximal.** Recorded as a permanent BLOCCO 1 constraint. ^fm-013
- **FM-014 — Abundance ≠ function, and abundance measures are not comparable with one another.** The allelic series ([[discovery_ledger_current#⭐ DL-MECH-033 — The WWOX allelic series: **protein quantity does not predict severity. Residual function matters.**|DL-MECH-033]]) puts together a Western blot on fibroblasts (P47T), a Western blot on fibroblasts (Q230P) and an immunofluorescence on organoids (G372R). **They are not commensurable.** A hypothesis built on comparing those numbers would be fragile. The rule: when building a genotype-phenotype series, verify that the measures are **the same measure**. ^fm-014
- **FM-015 — The caveat you write today can fall tomorrow, and you must notice.** I had written in HYP-01 that the Warburg phenotype *"has never been documented in the WWOX-deficient neuron"*. It was true with respect to what I had read — and it was **false in the literature**, where Steinberg 2021 showed it in human brain organoids. That paper was in the corpus, Tier A, never read. → A caveat is not a conclusion: it is **an open research task**. They must be re-read when the corpus grows. ^fm-015

---

## Run 2026-07-10b — The in-silico gate of HYP-08, executed. The favourable scenario holds, but the metric was wrong.

### ⭐ DL-MECH-037 — Q230P is **the only one of the three variants to be a core-folding lesion**. ΔΔG did not say so; burial did.
- **Status**: open · **Tag**: IPOTESI robusta (in-silico, su struttura predetta) — **non** DATO
- **Method**: AlphaFold structure `AF-Q9NZC7-F1` (already in the repo) + new `scripts/legend/residue_context.py` (Shrake-Rupley, P-SEA, pLDDT, contacts, distance from the triad; pure numpy) + ThermoMPNN saturation already present (`WWOX_ThermoMPNN_saturation.csv`, 414×20). Full output: `staging/insilico_20260710/`.
- **Quality control**: the script independently reproduces `relSASA(Gln230) = 0.000`, identical to the value already on the registry in [[claim_registry_current#CLAIM 019]] (obtained with another pipeline). The two calculation chains agree.

| Variante | Dominio | relSASA | Sepoltura | SSE | pLDDT | d(triade) | ΔΔG | Proteina | Fenotipo |
|---|---|---:|---|---|---:|---:|---:|---|---|
| **P47T** | WW1 | 0.286 | parz. esposto | β-strand | 82.3 | 51.4 Å | **+2.81** | **normale** | **lieve** |
| **P47R** | WW1 | 0.286 | parz. esposto | β-strand | 82.3 | 51.4 Å | +2.53 | n.d. | **severo** |
| **Q230P** | SDR | **0.000** | **sepolto (core)** | **α-elica** | 98.5 | 8.2 Å | +1.51 | **assente** | **severo** |
| **G372R** | SDR | 0.163 | parz. esposto | β-strand | 93.8 | 17.8 Å | +1.58 | quasi assente | **lieve** |

- **Finding 1 — The predicted ΔΔG predicts neither abundance nor severity (DATO on the numbers, INFERENZA on the rule).** Two independent controls, one of which is perfect:
  - **Same residue, almost identical ΔΔG, opposite phenotypes**: **P47T** (ΔΔG **+2.81**, the highest of the three) → **mild** SCAR12, with **protein at normal levels** on patient Western blot; **P47R** (ΔΔG +2.53) → **severe** WWOX-DEE. **The highest ΔΔG has the mildest phenotype.**
  - **Different residues, nearly identical ΔΔG, opposite phenotypes**: Q230P (+1.51) severo vs G372R (+1.58) lieve.
- **Finding 2 — ⚠️ Internal correction: the "recoverable window" heuristic (ΔΔG 0.8–3.5) is not validated.** `WWOX_pathogenic_missense_classified.csv` classifies **all three** variants as `stability (rescuable window)`, but their phenotypes diverge and P47T has normal protein. **The window does not discriminate.** The argument *"7/13 pathogenic ClinVar missenses fall in the recoverable window, hence misfolding dominance"*, cited in [[claim_registry_current#CLAIM 019]] in support of the proteostatic hypothesis, **must be downgraded**: on these data the window has no demonstrated predictive value. The support for misfolding-dominance seemed to rest on **Johannsen 2018** and on the structural context, **not** on that heuristic. 🔴 **Superseded by the 2026-07-14 repair — CAUSE NOT RESOLVED:** Johannsen explicitly states two alternatives, **impaired translation** *or* premature degradation, and does not discriminate them; insolubility is the third. The wet datum is `trascritto normale + proteina non rilevata`, not `misfolding → degradazione`.
- **Finding 3 — The structural context, instead, discriminates sharply (robust IPOTESI).**
  - **Q230 is the only completely buried residue** (relSASA 0.000, the minimum possible), on an **α-helix**, 22 heavy contacts within 5 Å, pLDDT 98.5 (maximum structure reliability). **Gln→Pro in a buried α-helix is the worst possible case**: proline does not donate the backbone H-bond (it breaks the i,i−4 pattern), imposes a rigid φ ≈ −60°, and in a dense core there is no room to reorganise. → collapse of the local folding plausible. 🔴 **Post-repair annotation 2026-07-14:** the `misfolding → degradazione` chain was an inference, not a datum. Johannsen's wet datum is `trascritto normale + proteina non rilevata`, and it is also compatible with **impaired translation** or with **insolubility**: the **cause remains unresolved**. The geometry (burial, helix, contacts) holds; the molecular outcome does not.
  - **G372 and P47 are both partially exposed, on β-strand, on the surface** → a surface substitution is tolerable for folding (the side chain projects into the solvent).
  - **P47 is 51 Å from the active site** (WW1 domain, autonomous module): its lesion is **functional** (PPxY binding abolished, Mallaret pull-down), **not structural** — and that is exactly why the P47T protein is present at normal levels. The series adds up.
- 🎯 **Corrected consequence for [[therapeutic_hypotheses_ledger_current#HYP-20260709-08 — SDR missense allele: distinguish synthesis defect, insolubility and turnover before proteostatic rescue|HYP-20260709-08]]:** burial + structured context + proline chemistry make Q230P a plausible core perturbation, not a demonstrated folding/degradation lesion. A chaperone has a rationale only conditional on synthesis, turnover and a recoverable functional state.
- 🔴 **The new doubt, now precise and falsifiable.** A **buried proline in an α-helix** imposes a backbone constraint that **a chaperone cannot remove**: a chaperone favours reaching a folded state, it does not change the chemistry of the backbone. Hence: **does there exist, for Q230P, a reachable folded *and* catalytically active state?**
  - *In favour*: Q230 is **8.2 Å** from the catalytic triad — it perturbs it by proximity, not by contact. A local distortion of the helix might not displace Ser281/Tyr293/Lys297.
  - *Against*: 22 heavy contacts within 5 Å indicate a dense core, with little tolerance for a distortion.
  - **Neither is decisive in silico. The wet work is needed.** This is the real limit of the analysis, not a formality.
- 🧪 **The discriminating experiment that this result generates (new, and it improves the plan of HYP-08).** Run the proteostatic rescue test **in parallel on Q230P and on G372R** — the Aqeilan lab owns **G372R** iPSC ([[discovery_ledger_current#DL-MOL-010 — The bench to test HYP-08 already exists. Only one reagent is missing, and the reference genotype has it.|DL-MOL-010]]). Prediction of the structural model:
  - **Q230P** (core folding lesion) → **responds** to 4-PBA/TUDCA: the protein re-emerges.
  - **G372R** (surface lesion) → **does not respond**, or responds little.
  If **G372R responded identically to Q230P**, the structural model proposed here would be **false** and the observed rescue would be an aspecific artefact of the chemical chaperones. **It is the negative control that makes the experiment interpretable** — and before today we did not have it.
- **Limits (not to be omitted)**: ThermoMPNN and AlphaFold are predictors, no experimental ΔΔG was measured; relSASA and SSE are computed on a **monomer**, and it is **assumed** that WWOX homodimerises via SDR (🔴 `PREMISE: UNVERIFIED` — clause inherited from the public-edition import `a2e0dd0`, without a source in the whole history of this edition; no published source found at the 2026-09-22 census. The only record of **homo**dimerisation in the local corpus concerns **WW1, not SDR**, is **negative** — *"predominantly adopt a monomeric conformation in solution"* — and is declared non-physiological by the authors themselves at 100–200 µM (`PMID 24308844`, locator 20–21); the only positive dimerisation record is a p-WWOX/p-p53 **hetero**dimer, `PMID 39894307`), and the interface is not modelled. `REVIVAL_TRIGGER`: any SEC-MALS, native-PAGE, crosslinking, analytical ultracentrifugation or deposited structure showing self-association of WWOX, **or** a deposited WWOX multimer; high pLDDT indicates confidence in the *structure*, not in the *stability prediction*; P-SEA is a simplified geometric annotation, not DSSP; the abundance of P47T (WB on fibroblasts) and G372R (IF on organoids) **are not commensurable measures** ([[discovery_ledger_current#^fm-014|FM-014]]).
- **Belief**: high on the structural numbers (excellent pLDDT, concordant double pipeline); **medium-high** on the interpretation "Q230P = folding lesion"; **medium-low** on the assumption that the re-stabilised protein is functional — which remains the central unknown.
- **Interconnections**: [[claim_registry_current#CLAIM 019]] (window heuristic → downgrade), [[discovery_ledger_current#DL-MECH-026 — The *lde* rat is the animal proxy of the acceptor-site allele of the reference genotype: exon 9 lesion → absent protein + audiogenic epilepsy in 95%|DL-MECH-026]], [[discovery_ledger_current#🔴 DL-MECH-029 — Q230P: normal transcript, **protein not detected**; translational versus degradative cause unresolved|DL-MECH-029]], [[discovery_ledger_current#DL-MOL-010 — The bench to test HYP-08 already exists. Only one reagent is missing, and the reference genotype has it.|DL-MOL-010]], [[research_candidates_current#RC-013 — Experimental validation of Q230P instability|RC-013]], [[therapeutic_strategies_current#TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)|TX-003]]
- 🔵 **Append-only, 2026-09-26 (`BATCH_20260926_MALLARET`) — the words on P47T in this entry are stronger than the source.** In Mallaret 2014 (PMID 24369382) the P47T protein is *present, of abundance similar to the controls on visual inspection (not quantified)*, in a single patient and without densitometry — not "at normal levels" or "at wild type level" as a measure; the binding is lost *in vitro* towards a single PPPY peptide (WBP1), and the generalisation to PPxY motifs is the authors' caption. See [[claim_registry_current#CLAIM 030]]. **No other content of this entry is modified.**
- 🔵 **Append-only correction, 2026-09-27 (wave-2 `development`, `CC-20260922-POSTNATAL-SVZ-01` §4 (c) [ref corrected 2026-09-28 from "§4c" · CC-20260928-SECTION-REFS-01]/§7a–b) — the `G372R` row of the table: the measured datum stays, with its whole boundary, and the review sentence does NOT replace it.** The cell *«barely any signal» (IF patient organoids)* must be read as: **unquantified immunofluorescence** in the ventricular zone of forebrain organoids derived from patient iPSC, **n = 2 affected against n = 2 heterozygous carrier comparators of the same family** — not wild type (comparators named in `PMID34268881.json` entry 19) — and the same work declares that WWOX expression **varies widely among healthy heterozygous carriers** of different families, which weakens that baseline from both sides. Verbatim and locator: *«while in the VZ of WPM F2 and WPM M3, WWOX was detected, barely any signal was observed in WPM D1 and S1»*, *«although there is a marked difference in WWOX expression in the healthy heterozygote parents from different families»* (PMID 34268881; `deepdive_manifests/PMID34268881.json` entries 18–20, read first-hand on 2026-09-27).
- 🔵 **Second half of the same correction: the sentence of Aldaz & Hussain 2020 that says «protein not altered» for G372R is not a measurement, and is annotated as such.** In the review (PMID 33255508, `deepdive_manifests/PMID33255508.json` entries 11–13) the paragraph opens by attributing the family to Mallaret 2014 (*«In the same study, a second consanguineous Israeli-Palestinian family with two affected children was described»*), calls the functional consequence of G372R *«unclear at this point»* two sentences earlier, and then writes *«Analysis from patient fibroblasts showed that both described missense mutations do not alter WWOX protein expression»* citing the same primary: **no method, no `n`, no control declared on the spot.** And the primary does not contain that measurement for G372R: in Mallaret 2014 the Western is on the fibroblasts of **only** patient II-3 of Family 1 (P47T), on three passages against four control lines (`PMID24369382.json` entries 7, 9, 11); **the open question §7b of this candidate — is there a Western on G372R fibroblasts in Mallaret 2014? — is closed NO** by the complete reading `FTR-20260913-24369382-01` (dossier `fulltext_dossiers/PMID24369382.md` §2: *«No protein was measured in Family 2 at all»*). ⚠️ **Corrected status: matrix-split and unresolved.** `PREMISE: la review estende a G372R una copertura fibroblastica documentata per il solo P47T` · `PREMISE: INFERENZA (self-report di un coautore del primario)` · `REVIVAL_TRIGGER: un Western o un'IF quantificata su materiale G372R con wild type come comparatore`. **The row must not be flipped to «normal protein» and the burial argument must not be simplified** — a *measured* IF in front of a *review* sentence would make it fall — and in any case its backbone is the `P47T`/`P47R` control, not `G372R`.

## Failure mode registrati (run 2026-07-10b)

- **FM-016 — An unvalidated internal heuristic had disguised itself as evidence.** The "recoverable window ΔΔG 0.8–3.5" had been used in CLAIM 019 to support misfolding-dominance ("7/13 ClinVar missenses fall inside it"). The first real test falsifies it: **all three** variants of the allelic series fall in the window, with opposite phenotypes, and the variant with the highest ΔΔG has **normal protein**. → A home-built heuristic must be **tested on cases with known outcome** before being cited as support. The support for the proteostatic hypothesis does not collapse — but it now rests on Johannsen (wet) and on the structural context, not on that threshold. ^fm-016
- **FM-017 — The network can drop in the middle of an installation: prefer dependencies that are not needed.** `freesasa` did not compile and `numpy<2` could not be downloaded (DNS down). Rewriting the script in **pure numpy** (Shrake-Rupley + P-SEA implemented directly, ~90 lines) cost less than debugging the environment, and leaves a tool **without network dependencies**, reusable offline. Recorded as a design preference for LEGEND's in-silico tools.

---

## Run 2026-07-10c — Gate closed: 5/5 papers read. The last two correct two things I had just written.

> `CORPUS P298` (Battaglia 2023, WOREE neuroimaging) and `CORPUS P356` (Shaukat 2018, West syndrome) — both Tier A / priority HIGH, never deep-dived. The second, retrieved as bronze-OA from Wiley/JLE and read in full from PDF, contains the most direct therapeutic data of the whole corpus.

### 🔴 DL-MECH-038 — Vigabatrin **worked** in two WWOX-null children. The depolarizing-GABA rationale does not predict clinical response.
- **Status**: open · **Tag**: DATO (clinico, n=2) — **contraddice un'inferenza registrata ieri**
- **Fonte**: Shaukat Q, Hertecant J, El-Hattab AW, Ali BR, Suleiman J. 2018, *Epileptic Disord* 20(5):401-12 (PMID 30361190) — **full text letto integralmente** (`complete_fulltext_read`; tabella 1 estratta da PDF in colonne, mappatura varianti verificata)
- **Finding (DATO)**: two unrelated children, both from consanguineous families, both with **biallelic null** (case 1: homozygous deletion exons 3-4; case 2: **homozygous splice acceptor c.606-1G>A**, intron 6) and **West syndrome** (spasms + hypsarrhythmia).
  - **Case 1**: oral prednisolone (UKISS protocol) → **partial response**. **Vigabatrin added → "the spasms resolved"** (the spasms resolved). Subsequently focal myoclonus and clonic seizures appeared → improved with **levetiracetam**. At 2 years: infrequent mixed seizures, EEG with slow background and infrequent multifocal activity.
  - **Case 2**: phenobarbital → seizures improved. **Vigabatrin → partial response.** At 11 months, despite 4 antiepileptics (vigabatrin, valproate, clobazam, phenobarbital), residual hemilateral spasms in clusters; ventilator-dependent from 4 months.
- ⚠️ **Why this matters, and why it must be said without softening it.** Yesterday I recorded [[discovery_ledger_current#DL-MECH-035 — Depolarizing GABA in WWOX-KO organoids: why standard antiseizure drugs underperform|DL-MECH-035]]: in WWOX-KO organoids the GABAergic signal is increased and, since in immature neurons GABA is depolarizing, a drug that raises GABA should help little or do harm. **Vigabatrin raises GABA (it inhibits GABA-transaminase). And in these two patients it resolved or reduced the spasms.**
  - The mechanistic rationale **is not falsified as a mechanism** (it remains an organoid datum), but **it is falsified as a predictor of the clinical response to spasms**. An in vitro immature tissue model does not predict the effect of a drug on a 7-month-old brain in vivo.
  - **No worsening and no VABAM (vigabatrin-associated MRI abnormalities) is reported in this paper.** The VABAM signal remains that of Choi 2025, already on the registry.
  - **Net effect on [[claim_registry_current#CLAIM 001]]**: the status `conflicting evidence — non pro-vigabatrin` **is confirmed as correct** — and is now conflicting in a more informed way: there is evidence of **efficacy on spasms** (Shaukat, n=2) and evidence of **MRI toxicity** (Choi, n=2). Neither closes the question. **This is not medical advice.**
- **Belief**: high on the datum (explicit clinical description); the limit is N=2, open, uncontrolled, without standardised EEG follow-up.
- **Method lesson → [[discovery_ledger_current#^fm-018|FM-018]]**: I had built an elegant rationale on an in vitro model and was about to use it to interpret the clinic. The clinical datum existed, in a paper already in the corpus, marked Tier A, never read.

### 🔴 DL-MECH-039 — It is a **DEE, not an EE**: controlling seizures does not rescue development. And this touches the very logic of "buying time".
- **Status**: open · **Tag**: DATO (clinical observation) + INFERENZA (of the authors, which I share) — **unfavourable strategic implication**
- **Fonte**: Shaukat 2018 (PMID 30361190), Discussion
- **Finding, in the authors' own words (DATO)**: *"The developmental outcome was unfavourable with profound impairment **despite improvement of epileptic activity**"*; and again: *"the cognitive and psychomotor impairment **preceded the onset of epileptic encephalopathy** and **did not improve with achievement of better control of epileptic activity**"*. They conclude that it is the WWOX mutation itself — not the epileptic activity — that causes both the cognitive deficit and the epileptic encephalopathy, according to the concept of **DEE** (developmental *and* epileptic encephalopathy) of Scheffer 2017, in opposition to the old concept of EE in which the seizures themselves worsen cognition.
- 🎯 **Implication for the mission, to be looked at squarely.** The "buying time" strategy implicitly contains the idea that **reducing the seizure burden protects development**. These data say that, in WWOX, **the developmental damage precedes the seizures and does not respond to their control**. Case 1 illustrates it: the spasms **resolved** with vigabatrin, and at two years the child was **profoundly delayed** all the same.
  - **What does NOT follow**: that controlling seizures is useless. Solid and independent reasons remain — quality of life, prevention of status epilepticus (a documented cause of death in Abdel-Salam), reduction of SUDEP risk, sleep, manageability for the family.
  - **What does follow, and must be corrected in our model**: the benefit expected from seizure control **must not be counted as protection of cognitive development**. And the hypothesis that stabilizing the network indirectly protects myelin ([[therapeutic_hypotheses_ledger_current#HYP-20260709-07 — Pro-myelinating agents for the myelin window, **conditional on an experiment that nobody has yet done**|HYP-20260709-07]], reoriented yesterday) **is weakened**: if seizure control does not improve the neurological outcome, the inference "fewer seizures → more myelin → better development" loses its final link.
  - **What is instead strengthened, by contrast**: the levers that act **on the cause** — gene therapy, proteostatic rescue of the Q230P allele — are the only ones that the DEE model predicts can modify the developmental outcome. Which is consistent with Obeid 2026, where **early neuronal** rescue (not seizure control) recovers behaviour, myelin and survival.
- **Belief**: medium-high. It is a clinical observation on a small case series, but it converges with Oliver 2023 (the only patient who was not drug-resistant died at 8 years: **drug responsiveness does not protect survival**) and with Obeid 2026 (causal rescue works; no antiseizure drug does).
- **Interconnections**: [[discovery_ledger_current#DL-MECH-030 — Genotype and mortality in WWOX-DEE: the most direct prognostic data that exist for the reference genotype (and its limits)|DL-MECH-030]] (Oliver), [[therapeutic_hypotheses_ledger_current#HYP-20260709-07 — Pro-myelinating agents for the myelin window, **conditional on an experiment that nobody has yet done**|HYP-20260709-07]] (to be weakened), [[therapeutic_hypotheses_ledger_current#HYP-20260709-08 — SDR missense allele: distinguish synthesis defect, insolubility and turnover before proteostatic rescue|HYP-20260709-08]] (strengthened by contrast), [[gold_is_in_the_details]] (the map of levers must be read in the light of this)

### 🟢 DL-MECH-040 — An **intermediate phenotype** exists, and is documented precisely in the genotypic class of the reference genotype (null + missense)
- **Status**: open · **Tag**: DATO (clinical, n=2 siblings) + INFERENZA (transfer to the reference genotype, with an important reservation)
- **Fonte**: Shaukat 2018 (PMID 30361190), Discussion + Table 1, which recompiles Mignot et al. 2015 (cases 3 and 4)
- **Finding (DATO)**: two siblings **compound heterozygous** for a **frameshift** (`c.45_48delGGAC`, p.Asp16Serfs*63) and a **missense** (`c.140C>G`, **p.Pro47Arg**). The authors: *"These children had profound developmental delay as well as severe epilepsy and epileptic encephalopathy, **however, they did not have spastic quadriplegia, microcephaly or abnormality on cranial MRI**. This could be considered an **intermediate phenotype** which supports genotype-phenotype correlation."* Indeed, in Table 1 they are listed as: microcephaly **absent**, early death **absent**, **MRI normal**.
- **Relevance to the reference genotype — and the reservation that limits it.** the reference genotype is of the **null + missense** class: the same genotype class. This is the **first positive clinical datum** that I see for that class: it shows that it is possible to have profound delay and severe epilepsy **without** microcephaly, **without** spastic quadriplegia and **with a normal MRI** — that is, without the progressive neurodegenerative picture of the biallelic nulls.
  ⚠️ **The reservation is serious and must not be hidden**: the missense of those siblings is **P47R**, in the **WW1** domain, a **surface** residue which ([[discovery_ledger_current#⭐ DL-MECH-037 — Q230P is **the only one of the three variants to be a core-folding lesion**. ΔΔG did not say so; burial did.|DL-MECH-037]]) **is not a folding lesion** — it plausibly leaves protein. The missense of the reference genotype is **Q230P**, in the core of the **SDR**, and Johannsen's wet datum says that it **abolishes the protein**. **At the protein level, the reference genotype could resemble a null/null more than these siblings.** The two readings — favourable genotype class, unfavourable protein mechanism — **coexist and do not cancel each other out**. It is exactly the tension already recorded in [[discovery_ledger_current#🎯 DL-MECH-034 — The Warburg phenotype is confirmed **in human neural tissue**: it closes the gap that weakened the ketogenic hypothesis|DL-MECH-034]].
- **It also consolidates**: 23/23 patients on record in this review have severe delay **and** epilepsy, **whatever** the genotype class; spastic quadriplegia is instead 14/23 — that is, **it is spasticity, not epilepsy, that discriminates the phenotypes**.
- **Belief**: high on the reported datum; medium-low on the transfer to the reference genotype, because of the reservation above.

### DL-MECH-041 — Polymicrogyria: WWOX also touches **neuronal migration** (and a recent review denies it)
- **Status**: open · **Tag**: DATO (n=2, two independent studies) — **contradicts a secondary source**
- **Fonte**: Shaukat 2018 (case 2: **bilateral parietal/posterior polymicrogyria**, MRI at 2 months) + Ben-Salem 2015 (right frontoparietal polymicrogyria), via Table 1
- **Finding**: the authors conclude that *"WWOX may play a role in neuronal migration"* and that more cases are needed to confirm it as a gene for malformation of cortical development.
- ⚠️ **Conflict with [[discovery_ledger_current#DL-MECH-042 — The WOREE neuroimaging picture: what is constant, what progresses, what we cannot measure|DL-MECH-042]]** (Battaglia 2023, neuroimaging mini-review), which asserts the absence of polymicrogyria in WOREE, reporting only a "simplified gyral pattern". **The secondary review omits two primary cases.** → A further instance of [[discovery_ledger_current#^fm-010|FM-010]]: reviews do not replace primary sources.
- **Disease relevance**: if WWOX takes part in neuronal migration, part of the damage is **prenatal and structural**, and therefore out of reach of any postnatal lever. It is a real limit to the therapeutic window, consistent with the fetal MRI at 21 weeks that already shows vermis hypoplasia.

### DL-MECH-042 — The WOREE neuroimaging picture: what is constant, what progresses, what we cannot measure
- **Status**: open · **Tag**: DATO (secondary compilation) + serious methodological limits
- **Fonte**: Battaglia et al. 2023, *Front Pediatr* (PMID 38161429, PMC10757851) — **full text read in its entirety**. **Narrative mini-review**, not systematic: 101 cases from 9 studies, but the cohorts **overlap** (Banne n=56 recompiles already published cases) → **no pooled prevalence can be calculated**; only within-study percentages are honest.
- **Most constant finding (DATO)**: **hypoplastic/thin corpus callosum — present in all 9 studies.** Then: cerebral atrophy (7/9), symmetrical T2 hyperintensities of the white matter, optic atrophy, delayed myelination, hippocampal atrophy.
- **Early onset (DATO)**: anomalies already at **15-19 days of life** (thin corpus callosum + delayed myelination + frontotemporal atrophy). **Fetal MRI at 21 weeks**: mild **hypoplasia of the cerebellar vermis**, with **cortical gyration and lamination normal for age**. → the first detectable sign is cerebellar.
- **Progression (DATO)**: documented on serial imaging in Tabarki (5/5) and Oliver (7/13) — "neurodegeneration pattern", from mild to severe atrophy.
- ⚠️ **Correction to a prior of mine**: I had written that optic atrophy is "100% at all ages" (from Oliver). True **only in the Oliver cohort**, where it was looked for systematically; in the other 7 studies it **is not tabulated** → **under-ascertained, not universal**. Not to be generalized.
- ⚠️ **Correction to another prior of mine — and it matters.** I had written (from Elsaadany) "**progressive demyelination**". This review — which does not cite Elsaadany — systematically uses the language of **delayed myelination / hypomyelination**, and documents the progression of **atrophy**, not a myelin-specific demyelination. **The distinction is therapeutically decisive**: delayed myelination is in principle recoverable; progressive demyelination much less so. **The question remains open**, and the literature leans towards "hypomyelination + atrophic neurodegeneration", not towards "demyelination". Do not use "progressive demyelination" any more as if it were established.
- 💎 **the reference genotype, explicitly named by the literature**: the review writes that *"the **p.Gln230Pro** pathogenic variant affects the S[D]R domain and has been described both in homozygosity and in compound heterozygosity in **eight cases overall**. Nevertheless, **how missense variants affecting the SDR domain impair WWOX catalytic activity has not been demonstrated yet**."* → Q230P is a **recognized recurrent hotspot** (8 cases), and **the mechanism by which SDR missense variants abolish function is not demonstrated**. It is literally the research space of [[therapeutic_hypotheses_ledger_current#HYP-20260709-08 — SDR missense allele: distinguish synthesis defect, insolubility and turnover before proteostatic rescue|HYP-20260709-08]], declared open by a 2023 review.
- **MRS (relevant to the lactate contradiction)**: only mention = Johannsen's patient 1, **normal spectroscopy**. No lactate value reported. Added to the **normal** lactates of Shaukat's two patients and to Abdel-Salam's normal metabolic screening, the human picture is: **peripheral metabolism and MRS essentially normal**, against a mouse that dies of hypoglycemia with high serum lactate.
- **Gap that the review leaves uncovered (DATO, verified absence)**: **no quantitative metric** — no volumetry, no mid-sagittal area of the corpus callosum, no DTI/FA, no myelination index, no structured MRS, no ophthalmological monitoring protocol (neither OCT, nor ERG, nor VEP). → **If an imaging endpoint is needed for the reference genotype, we have to design it ourselves.** Candidates: mid-sagittal area of the CC (the most constant and earliest finding), frontotemporal volumetry, T2 lesion load, all on the **same scanner and same sequence at fixed intervals**.

### DL-BIO-009 — Human metabolism in WWOX deficiency is, as far as measured, **normal**. The mouse model does not transfer.
- **Status**: open · **Tag**: DATO (two primary sources, 3 patients, with normal blood and urine screening; one secondary normal MRS; one primary MRS in the opposite direction — count corrected 2026-10-27, `research/locator_audits/2026-10-27_hypcurrent_independent_verification.md`; the previous wording «convergence of 4 human sources» was not supported) — **partially closes [[discovery_ledger_current#DL-BIO-006 — circRNA KIRKOS + exosomal WWOX mRNA as a liquid readout of the locus|DL-BIO-006]]**
- **Fonti**: Shaukat 2018 (both patients: **lactate, ammonium, acylcarnitines, uric acid, homocysteine, plasma amino acids, urinary organic acids, transferrin isoforms — all normal**) · Abdel-Salam 2014 (one genotyped child, II:4: metabolic screening on blood and urine normal; the paper reports no muscle biopsy and no mitochondrial study — «muscle biopsy included» was NOT_IN_SOURCE, corrected 2026-10-27) · Battaglia 2023 (MRS normal in Johannsen's patient 1: secondary report of a narrative review, primary not read, not independent) · Davids 2019 (MRS: cerebral lactate "extremely low", non-essential amino acids reduced — **the only outlier, in a patient with a second confounding variant in HSPG2**).
- **Against**: Wwox-KO mouse → **lethal hypoglycaemia, increased serum lactate, death at 3-4 weeks** (Abu-Remaileh 2014); human WWOX-KO brain organoids → **reduced OXPHOS, increased glycolysis** at transcriptomic level (Steinberg 2021).
- **Honest synthesis**: the metabolic phenotype is **robust in the mouse and in the cellular model, but does not manifest as a measurable biochemical abnormality in human patients.** The two things are not necessarily in contradiction — a *neuronal* bioenergetic defect can exist without altering systemic metabolism or peripheral lactate — but **it means that today we have no usable metabolic biomarker in the reference genotype**, neither peripheral nor imaging.
- **Operational consequences**:
  1. [[discovery_ledger_current#DL-BIO-005 — Pannello funzionale WWOX–HIF1α/GLUT1/PKM2 + alanina|DL-BIO-005]] (lactate) remains **downgraded**; the downgrading is now supported by two primary sources (3 patients, normal blood and urine screenings), not by one; the MRS picture is one secondary normal case and one primary case in the opposite direction.
  2. **[[therapeutic_hypotheses_ledger_current#HYP-20260709-01 — Ketogenic diet with a WWOX-specific rationale (not merely an empirical antiseizure measure)|HYP-20260709-01]] (ketogenic diet) must be recalibrated**: its rationale rests on the neuronal bioenergetic deficit documented in organoids and MEF, **not** on any metabolic abnormality measurable in the patient. **Seahorse on donor-derived cells is a general screen of bioenergetics, not a measure of PDH, and it is not the only test:** the discriminating endpoints are PDH-specific (PDH activity in a lysate that preserves phosphorylation, phospho-PDHA1 Ser293 — numbering of the UniProt P08559 precursor; Ser232 and Ser300 are other PDK sites —, tracing with 13C, pyruvate/lactate ratio, NADH/NAD+). A normal Seahorse in non-neural cells is non-significance and not equivalence: it lowers the rationale, it does not bring it down.
  3. Do not look for confirmation in the blood: **it has already been looked for in three patients from two primary sources, and the reported results are normal.**
- 🔵 **Append-only correction, 2026-11-25 (IT, SCI's ADV-255 table (`research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv255_lactate_table_sci_20261125/RESULT_ADV255_LACTATE_TABLE_SCI_20261125.md`) and ADV-259 (`research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv259_chong_route_sci_20261125/RESULT_ADV259_CHONG_ROUTE_SCI_20261125.md`); one reader, relayed at ADV's request; IT did not re-read the reports):** the source count above is understated. Lactate is named normal in blood (or an unspecified sample) in five publications (PMIDs 24456803, 27495153, 30361190, 30746283, 35792847), up to 14 subjects, no value or range printed (possible family overlap among the Saudi reports not excluded, so 14 is an upper bound); spectroscopy is mixed (see the correction under HYP-20260709-01). `DL-BIO-005` stays downgraded. The Chong 2023 raised value is a registry statement with no stored quote and no held passage (ADV-259); do not use it until the page is seen.
- 🔵 **Append-only correction, 2026-12-21 (`BATCH_20261221_001`, `CC-20261220-ADV-HYP20260709-BIOENERGETIC-BASIS-01`; found by the Orchestrator under ADV-762, written by ADV after consult PCR-2012, each statement checked against the held texts by an independent reader on 2026-12-21 and narrowed where that reader found it narrower; dated addendum, nothing above is edited):** operational consequence 2 above says the rationale of `HYP-20260709-01` «rests on the neuronal bioenergetic deficit documented in organoids and MEF». **No held source documents a neuronal bioenergetic deficit.** **Organoids:** neither held organoid paper measures a bioenergetic quantity (ATP, oxygen consumption, acidification, lactate, phosphocreatine, creatine kinase, NAD(H)) in a WWOX-deficient human organoid. What they hold is (a) a transcript-level enrichment call in whole week-15 cerebral organoids (Steinberg 2021: oxidative-phosphorylation and electron-transport sets lower, glycolysis higher; 2 wild-type against 4 knockout samples; whole organoid, not neurons; the figure behind that sentence is not held), which is expression and not a measured deficit, and (b) one resting membrane potential in oligocortical spheroids (Repudi 2021, *Brain*, Fig 7B: n = 3 against n = 4, the legend not saying whether cells or organoids; internal solution not stated), which the source itself reads as delayed development and never in terms of energy. **MEF:** the measured deficit (lower ATP, oxygen consumption and NADH; Abu-Remaileh 2014) is real, and it sits in mouse embryonic fibroblasts; that paper measures no neural cell and no brain tissue, so it cannot be called neuronal. No held measurement bears on energy state, or on recovery between bouts of activity, in a WWOX-loss neural preparation (portfolio row `RP-077`, closed as an absence on 2026-12-20 after the figures and supplements of three papers were read; two video files remain unopened). **The recalibration of `HYP-20260709-01` stands; its stated basis does not:** the hypothesis is held without a documented neuronal bioenergetic observation behind it. This withdraws a basis, not the hypothesis. It does not say that a neuronal bioenergetic deficit is absent (unmeasured is not absent), and it does not revive any metabolic abnormality in patients, which three patients across two primary sources still report as normal. Limits of the check of 2026-12-21: figure images, and the supplements of the Steinberg and Abu-Remaileh papers, were not read. `DL-BIO-005` stays downgraded. Not medical advice.

---

## Failure mode registrati (run 2026-07-10c)

- **FM-018 — An in vitro mechanistic rationale is not a clinical prediction, and must not be used as one.** Yesterday, from the organoids (depolarizing GABA), I had inferred that GABAergic drugs should perform poorly in WWOX-DEE. Today, from a paper in the corpus and never read, I discover that **vigabatrin resolved the spasms** in a WWOX-null child. The mechanism remains valid as a mechanism; **the clinical prediction was mine, not the data's.** → When an in vitro model suggests a therapeutic consequence, **first look whether the clinical datum exists**, which is often already published. ^fm-018
- **FM-019 — A secondary review can omit primary findings.** Battaglia 2023 denies polymicrogyria in WOREE; Shaukat 2018 and Ben-Salem 2015 document it in two patients. Second instance of [[discovery_ledger_current#^fm-010|FM-010]] in the same work cycle.
- **FM-020 — "Progressive demyelination" was mine, not the literature's.** I had written it from a single case report (Elsaadany). The broader literature speaks of **delayed myelination** and of **progressive atrophy**, which are not the same thing and have opposite therapeutic implications. → Do not promote the language of a case report to a description of the disease.

---

## Process note 2026-07-10d — Audit of Codex's findings on the CC queue

### FM-021 — I re-derived facts that were already canonical, because I had not loaded the 4 current files
- **How it emerged**: cross-audit of Codex's remarks. While checking the paper registry I found that **PAPER 011** (Obeid 2026 GT) **already** contains the "design details" that I believed I had been the first to extract from the full text: *optimal neuronal SynI promoter vs MBP/CMV; WPRE increases WWOX 3–16.7×/region; durable expression up to P300; therapeutic window P1–P5; neuron-specific, liver negative*. And the note of **PAPER 004/005** (Repudi 2021) already contains: *"neuronal-only restoration → **non-cell-autonomous** myelination; gliosis downstream of the neuronal dysfunction"*.
- **That is**: [[discovery_ledger_current#DL-MECH-031 — WWOX hypomyelination is **secondary to the neuron**, not a cell-autonomous oligodendrocyte defect. And the gene therapy window is neonatal|DL-MECH-031]] ("hypomyelination is secondary to the neuron") and a good part of what I wrote about Obeid **were already in the registry**, some since 2026-07-03/05. I did not contradict them — I **rediscovered** them, spending a complete deep-dive.
- **Why it happened**: I opened the session in light mode (state manifest + gate + ledger) **without loading the 4 scientific current files**. The `unread_gold.py` gate protects against not reading the high-relevance `CORPUS` placeholders; it **does not protect against ignoring the content of the registry that we already hold**.
- **Proposed micro-upgrade** (not yet implemented): extend the triage with a **"registry brief"** — for every incoming PMID, if it is already in the registry as `PAPER`, print its `Note` and its `Claim links`, **before** deciding on the deep-dive. Cost: one targeted read. Benefit: it avoids re-deriving what we already know, and turns the deep-dive into a *targeted upgrade* instead of a re-analysis.
- **Honest distinction**: the deep-dive was **not** useless — it added the **confounder declared by the authors** on the AAV-oligodendrocyte arm (AAV9 tropism), the methodological limit on myelin (MBP-IHC only, no g-ratio/EM) and the BLOCCO 1 constraint on supra-physiological rescue. But the *main finding* was already ours.

### FM-022 — Three structural errors in my CCs, detected by Codex and confirmed
1. **Obsolete WM target.** My CCs declare `target_wm_version: WM_v1.8` / `WM_v1.9`. **The current Working Model is `WM_v2.0_2026-07-10`** (updated by `URGENT_20260710_001`, which also closed the URGENT cat-5: `pending_urgent_requests: []`). All my targets must be **rebased on v2.0**.
2. **PAPER ID collision on Steinberg 2021.** `CC-2026-07-05-006` proposes **PAPER 039**; my `CC-2026-07-10-001` proposes **PAPER 049** for the same PMID 34268881. If both were propagated, **the same study would enter twice with two different IDs**. My error: I assigned a new ID without checking the reservations in the queue.
3. **Obeid 2026 is not a new PAPER.** My `CC-2026-07-09-004` proposes creating it as **PAPER 048**. **It is already PAPER 011.** It must be treated as an **upgrade** (enrichment of notes + possible claim_update), not as a new entry.
- **Common cause**: I assigned PAPER IDs locally, looking only at the `max` of the registry (032) and at the reservations I *knew about*, instead of deriving them from a central assignment over the whole queue. → **The assignment of PAPER IDs must be done in a single pre-commit reconciliation step, not inside the individual CCs.** It is exactly what Codex proposes, and it is correct.

---

## Methodological note 2026-07-10e — Why the null/missense classification is a **noisy proxy**, and what it implies for the reference genotype

> Raised by the operator. It is correct, and checking it against the files shows it to be **stronger** than I had formulated it. It must be written *inside* the claim, not only here.

### DL-MECH-043 — `null` vs `missense` classifies the **variant syntax**, not the **residual function of the protein**
- **Status**: open · **Tag**: methodological INFERENZA (grounded in DATO)
- **The fact (DATO, verified)**: Oliver 2023 codes *"each **pathogenic/likely pathogenic** variant… as either **null** (frameshift, nonsense, donor/acceptor splice site, deletion) or **missense**"*. The class is inferred **from the type of lesion in the DNA**, never from the effect measured on the protein.
- **Why it is a noisy proxy, with our own evidence:**
  1. **A "missense" can be functionally null.** Johannsen 2018: **Q230P** → normal transcript, **absent protein** ([[discovery_ledger_current#🎯 DL-MECH-034 — The Warburg phenotype is confirmed **in human neural tissue**: it closes the gap that weakened the ketogenic hypothesis|DL-MECH-034]]). Syntactically missense; functionally amorphic.
  2. **A "missense" can retain the protein and lose only one function.** Mallaret 2014: **P47T** → protein at **normal** levels, PPxY binding **abolished**, **mild** phenotype.
  3. **The same residue, two substitutions, two clinical classes.** **P47T** → SCAR12 lieve; **P47R** → WWOX-DEE severo. Identica posizione, identica etichetta "missense".
  4. **A "null" can be leaky.** Partial aberrant splicing, read-through, alternative isoforms: the note by Davids 2019 documents the **compensatory overexpression of a short isoform** lacking the SDR domain — abundance without function.
  → Inside the "missense" label **at least three distinct mechanisms** coexist (normal protein/lost function · absent protein · reduced protein/partial function). The label does not distinguish them.
- **Statistical consequence (INFERENZA, and not a technicality)**: the misclassification here is plausibly **non-differential** with respect to the outcome → its expected effect is to **dilute** the true difference between the classes toward the null. That is: the `p = .0085` of Oliver could be an **underestimate** of the real separation between *"residual function present"* and *"absent"*. **The true biological variable is residual function; null/missense is only its shadow.** This cuts in both directions and favours no prognosis.
- **Corollary that strengthens the programme**: if the variable that matters is residual function, then **measuring it** (Western + pulse-chase + functional assay on donor-derived cells, [[therapeutic_hypotheses_ledger_current#HYP-20260709-08 — SDR missense allele: distinguish synthesis defect, insolubility and turnover before proteostatic rescue|HYP-20260709-08]]) is worth more than any refinement of the genetic classification.
- 🔵 **Append-only, 2026-09-26 (`BATCH_20260926_MALLARET`) — the words on P47T in this entry are stronger than the source.** In Mallaret 2014 (PMID 24369382) the P47T protein is *present, of abundance similar to controls on visual inspection (not quantified)*, in a single patient and without densitometry — not "at normal levels" or "at wild type level" as a measurement; binding is lost *in vitro* toward a single PPPY peptide (WBP1), and the generalisation to PPxY motifs is the authors' caption. See [[claim_registry_current#CLAIM 030]]. **No other content of this entry is modified.**

### DL-MECH-044 — The case of the reference genotype is **doubly off-scale** with respect to the classification
- **Status**: open · **Tag**: DATO (classification status) + INFERENZA
- **(a) One allele is a VUS.** The manifest records, for the acceptor-site allele `c.1057-2A>G`: **`ClinVar = VUS`**. The support for pathogenicity is **in-silico** (VEP GRCh38 + **SpliceAI DS_AL 0.96** acceptor-loss + DS_AG 0.64 cryptic site +8 + **MaxEntScan Δ −7.95**) and the public variant record judges *"exon 9 elimination highly probable"*. **No RNA data on donor-derived cells has ever been produced.**
  ⚠️ **Direct implication, and it must be said**: Oliver enrols **only pathogenic/likely pathogenic variants**. With a VUS allele, **the reference genotype would not have been enrollable in that cohort.** The survival curve for the `≥1 missense` class **does not describe a population of which we know with certainty that the reference genotype is a member.** It is not a bureaucratic detail: it is the external validity of the prognostic datum.
- **(b) The other allele is "missense" by syntax and null-like by function.** The SDR missense: protein not detected (Johannsen; cause unresolved). At the reference protein level it could resemble a **null/null** while being formally `null/missense`.
- **The two uncertainties point in opposite directions** and **do not compensate each other**: (a) casts doubt on whether the reference genotype belongs to the favourable class *and even* on whether the biallelic diagnosis is established with formal certainty; (b) suggests that, even if it belongs there, the class advantage does not apply to it. **Neither of the two authorises optimism or pessimism.** They authorise one thing only: **measuring.**
- 🎯 **Operational consequence of high value — the exon 9 assay has a second reason, independent and more immediate.**
  Until now [[discovery_ledger_current#DL-BIO-003 — Region-specific qPCR assay exon 8–9 vs core (exons 4–6): direct measurement of the effect of the acceptor-site allele|DL-BIO-003]] and [[therapeutic_hypotheses_ledger_current#HYP-20260709-06 — Exon 9 inclusion assay as an enabling biomarker and as the ASO endpoint|HYP-20260709-06]] justified the RT-qPCR on the exon 8→9 junction as the **efficacy endpoint for a future ASO**. But that same experiment, done today on donor-derived cells, **would test whether the acceptor-site allele really alters splicing** — that is, it would supply the functional evidence (ACMG criterion **PS3**) that can **reclassify the VUS** from uncertain to pathogenic.
  One experiment, two results: (1) confirms (or refutes) the molecular basis of the diagnosis; (2) sets the baseline for measuring an ASO. **It is the cheapest test with the highest yield in the programme, and it does not depend on any therapeutic hypothesis.**
- **Belief**: high on the facts (VUS status, Oliver's enrolment criterion, Johannsen's datum); the inference on non-enrollability is mechanical, not speculative.
- **Interconnections**: [[claim_registry_current#CLAIM 019]], [[discovery_ledger_current#DL-BIO-002 — Transcript/protein of the acceptor-site allele, nominated by the exon 9 skipping prediction (SpliceAI/Pangolin)|DL-BIO-002]], [[discovery_ledger_current#DL-BIO-003 — Region-specific qPCR assay exon 8–9 vs core (exons 4–6): direct measurement of the effect of the acceptor-site allele|DL-BIO-003]], [[therapeutic_hypotheses_ledger_current#HYP-20260709-06 — Exon 9 inclusion assay as an enabling biomarker and as the ASO endpoint|HYP-20260709-06]], [[therapeutic_hypotheses_ledger_current#HYP-20260709-08 — SDR missense allele: distinguish synthesis defect, insolubility and turnover before proteostatic rescue|HYP-20260709-08]]

### FM-023 — I had written the reservation in the wrong place
The reservation on CLAIM 031 ("the advantage of the ≥1 missense class may not apply to the reference genotype") was a **note in the ledger**. But a canonical claim is read **on its own**, outside the context of the ledger. If it enters without the reservation **inside** the claim, the registry implicitly asserts a more favourable prognosis than the data support — about a real little girl. → **Reservations that qualify a claim go in the claim.** The ledger is not a disclaimer.

---

## Run 2026-07-10f — "Knowing in order to manage". Applying the criterion, two levers change shape.

> The operator recalibrates the essence of LEGEND: not to classify severity (the clinic already sees it), but to **look for solutions** — for all WWOX-LoF *and* for the reference genotype. Applied as a filter to what we know, it immediately produces two structural corrections and a new lead.

### 🔴 DL-MECH-045 — Exon 9 is **the last exon**: the acceptor-site allele of the reference genotype is not a "silent null", but probably produces an **unstable truncated protein**
- **Status**: open · **Tag**: strong INFERENZA (splicing/NMD rules applied to verified data) — **not** DATO
- **Verified facts**:
  1. **WWOX has nine exons** (Shaukat 2018, PMID 30361190: *"contains nine exons"*). Therefore **exon 9 is the last**.
  2. The acceptor-site allele `c.1057-2A>G` destroys the **invariant AG dinucleotide** of the acceptor of intron 8 → exon 9. `c.1057` corresponds to **codon 353**: exon 9 encodes the last ~62 amino acids (C-terminal of the SDR domain).
  3. In-silico prediction already on the registry: **SpliceAI DS_AL 0.96** (acceptor loss) + **DS_AG 0.64** (cryptic site at +8); **MaxEntScan Δ −7.95**.
- **The inference (and why it matters)**: NMD surveillance degrades transcripts with a premature stop codon **only if the PTC lies upstream of the last exon-exon junction** (the ~50-55 nt rule). All the plausible outcomes of this variant — use of the +8 cryptic site (frameshift), retention of intron 8, skipping of the last exon — place the PTC **downstream of the last junction**. → **NMD-escape**: the mRNA of the acceptor-site allele is plausibly **stable**, and is **translated** into a truncated protein lacking the C-terminal portion of the SDR.
- **Experimental corroboration, and it comes from the *lde* rat**: a **13 bp deletion in exon 9** (`c.1190_1202del`, `p.Leu371Thrfs*`) — that is, the **same region, same type of consequence** — produces **mRNA present** but protein **almost undetectable**: on Western only a very faint 46.2 kDa band remains, interpreted as an **unstable mutant that escaped degradation** ([[discovery_ledger_current#DL-MECH-027 — In *lde*: hypomyelination with reduced mature oligodendrocytes (PND 15-21) and **unchanged neuron number but reduced neurite outgrowth (MAP2)**. The substrate is rescuable (hypothesis; no rescue tested; PND 5-21)|DL-MECH-027]], Tochigi 2019). **Not "nothing": very little, and unstable.**
- 🎯 **Consequences, all actionable:**
  1. **The assumption "acceptor-site allele = silent null" must be corrected.** More probable: *stable transcript → truncated protein → degraded*. The functional phenotype is null; **the mechanism is not.**
  2. **The exon 8→9 RT-qPCR assay must be redesigned.** If the mRNA escapes NMD, the aberrant transcript **is there**, and a simple drop in the es8-9/core ratio **will not be observed**. An assay is needed that discriminates the **sequence of the junction** (RT-PCR + Sanger, or targeted RNA-seq), not only the abundance. **This saves the experiment from producing a false negative.** → correct [[discovery_ledger_current#DL-BIO-003 — Region-specific qPCR assay exon 8–9 vs core (exons 4–6): direct measurement of the effect of the acceptor-site allele|DL-BIO-003]] and [[therapeutic_hypotheses_ledger_current#HYP-20260709-06 — Exon 9 inclusion assay as an enabling biomarker and as the ASO endpoint|HYP-20260709-06]].
  3. **A Western on donor-derived cells could show two distinct defects**: truncated protein (from the acceptor-site allele) + absent protein (from the missense allele). Both must be sought, with antibodies that recognise **N-terminal** epitopes (to see the truncation) and **C-terminal** ones (to distinguish it from the full-length).
  4. ⚠️ **Open safety question**: is a truncated protein, even in traces, **inert** or does it have effects (dominant-negative? aggregating?)? In the homozygous *lde* the phenotype is severe, consistent with loss of function — but the *lde* does not test the toxicity of the truncation.
- **Belief**: high on the premises (9 exons; position of the variant; NMD rule; *lde* datum); **medium** on the precise outcome of the splicing, which **nobody has measured in the reference genotype**.

### 🔴 DL-MOL-011 — An ASO **cannot restore a destroyed canonical acceptor site**. `TX-001` must be reclassified; the correct lever is editing.
- **Status**: open · **Tag**: strong INFERENZA (SSO biology) — **corrects a Layer 9 priority**
- 🔵 **Pointer, 2026-11-25 (IT, ADV-257):** the headline («cannot restore») is not supported in the strong form; see the dated correction under `DL-MOL-013` (SLC26A4 c.919-2A>G, an ASO that raises residual use of an AG-destroyed acceptor). The original text below is kept.
- **The problem**: `TX-001` in [[therapeutic_strategies_current#TX-001 — Correcting a canonical splice-acceptor allele: RNA assay → ASO/editing choice|TX-001]] is marked *"splice-modulating ASO on c.1057-2A>G — ⭐ Priority"*. But splice-switching oligonucleotides act by **masking elements** of the mRNA: cryptic sites, exonic silencers/enhancers, pseudo-exons. **They do not create splice sites.** The variant of the reference genotype hits the **invariant AG dinucleotide** of the acceptor: the spliceosome **has nothing left to recognise** at that position. No ASO can rebuild it.
  - An ASO could at most **mask the +8 cryptic site**, forcing the spliceosome to look elsewhere — but the result would not be the wild-type transcript, rather another aberrant product (skipping or a further cryptic one). **It is not correction.**
  - The known exceptions do not apply: **modified U1 snRNAs** correct **donor** (5′) sites, not acceptors; **RNA editing via ADAR** converts A→I (read as G) — **the wrong direction**, here G→A is needed.
- ✅ **The correct lever exists, and it is concrete.** The variant is `A>G` at position −2. On the **antisense strand** this corresponds to `T→C`. A **cytosine base editor (CBE)** performing **C→T on the antisense** restores the `A` on the sense and **rebuilds the AG acceptor**. Alternatively, **prime editing** allows any point substitution. → **The correction of the acceptor-site allele is a problem of *DNA editing*, not of ASO.**
- 🎯 **Strategic implication (and it must be said to the operator without beating around the bush)**: lever 1 of the portfolio (correction of splicing via ASO on the acceptor-site allele) **rests on a mechanism that cannot work**. It must be **demoted**, and replaced by:
  - **TX-001-bis — base editing (CBE) / prime editing on `c.1057-2A>G`**: `IPOTESI`. Very far from the clinic (CNS delivery, off-target, bystander editing), but **mechanistically valid**, whereas the ASO is not.
  - The ASO **remains relevant** for other uses in WWOX (e.g. inhibition of a repressor), **not** for correcting this variant.
- **What does NOT change**: the exon 9 assay remains valuable — no longer as an "endpoint for the ASO", but (a) to **reclassify the VUS** (ACMG PS3) and (b) as a baseline for **any** correction strategy, editing included.
- **Belief**: high on the principle (it is standard SSO biology); **to be submitted to external verification** before formally demoting TX-001 — it is an important correction and it must be wrong as little as possible. → `legend-aso-designer` must confirm or refute.
- 🔵 **Append-only, 2026-09-27 (`BATCH_20260927_004`, `CC-20260922-SPLICE-ARM-01` + `CC-20260922-EXON7-NATURAL-EXPERIMENT-01` + `CC-20260922-NMD-PREMISE-WITHDRAWAL-01` item 3) — the predicted mechanism is withdrawn; the NMD-escape verdict is confirmed, by a different route from the one by which it was reached.** The frameshift from the `+8` cryptic site is **excluded by the reference sequence**: `c.1063` is the only start position whose upstream dinucleotide can be `AG`, and `c.1061 = A` is established by two independent ClinVar records on the protein-consequence column (`c.1060C>T` → `p.Gln354Ter`; `c.1062G>A` → `p.Gln354=`) ⇒ codon 354 = `CAG`. The predicted outcome is therefore an **in-frame deletion of two codons, `p.Gln353_Gln354del`** (412 aa), **without PTC and without any NMD question**. Label that must travel with the result: **`PREDICTED at transcript level — PROTEIN CONSEQUENCE UNKNOWN AND STRUCTURALLY CONTESTED`**. ⚠️ `DS_AG 0.64` is moderate and **nobody has ever measured the RNA of this allele**; retention of intron 8 (~779 kb) remains a competing outcome that would give the opposite answer. 🔴 **Three regimes in a single gene, and they do not transfer into one another** — see `D-26` (cited as the proposed `D-30` in four analysis files): internal frameshift (exon 6), internal in-frame (exon 7, 186 nt, `mod 3 = 0`, removing 62 residues from within the ADH/SDR domain, *«ADH (110−414 a.a.)»* verbatim from `PMC3354054`, and whose published homozygotes have typical severe WOREE), last exon (exon 9, where skipping is not even a defined outcome). 🔴 **Structure measured directly on the local AlphaFold model, and the correction is symmetric:** pLDDT **353 = 85.81, 354 = 87.25** — the values 60.47/76.38 belong to **350/351**, a misattribution of three residues — and the helical CA(i, i+4) contacts run from **350** to **361**, so 353/354 sit **near the N-terminal edge of the helix, not in the middle**. ⚠️ **The higher pLDDT does not make the deletion benign: it makes the confidence argument unavailable in both directions.** **Nobody can decide the protein outcome without the wet experiment.**
- **Interconnections**: [[therapeutic_strategies_current#TX-001 — Correcting a canonical splice-acceptor allele: RNA assay → ASO/editing choice|TX-001]], [[discovery_ledger_current#DL-BIO-003 — Region-specific qPCR assay exon 8–9 vs core (exons 4–6): direct measurement of the effect of the acceptor-site allele|DL-BIO-003]], [[discovery_ledger_current#🔴 DL-MECH-045 — Exon 9 is **the last exon**: the acceptor-site allele of the reference genotype is not a "silent null", but probably produces an **unstable truncated protein**|DL-MECH-045]], [[therapeutic_hypotheses_ledger_current#HYP-20260709-06 — Exon 9 inclusion assay as an enabling biomarker and as the ASO endpoint|HYP-20260709-06]]

### 🟢 DL-MOL-012 — **Q230P is a recurrent hotspot (8 cases)**: a solution "for the reference genotype" is a solution for a sub-population
- **Status**: open · **Tag**: DATO (count in the literature) + strategic INFERENZA
- **Fonte**: Battaglia et al. 2023 (PMID 38161429): *"the **p.Gln230Pro** pathogenic variant affects the SDR domain and has been described both in homozygosity and in compound heterozygosity in **eight cases overall**. Nevertheless, **how missense variants affecting the SDR domain impair WWOX catalytic activity has not been demonstrated yet**."* Confirmed by Oliver 2023: Q230P is **the most recurrently reported missense** (families from Iran, Afghanistan, France, Morocco), present in homozygosity (patients 2 and 5) and in compound heterozygosity (patient 1).
- 🎯 **Why it recalibrates the portfolio**: I had classified [[therapeutic_hypotheses_ledger_current#HYP-20260709-08 — SDR missense allele: distinguish synthesis defect, insolubility and turnover before proteostatic rescue|HYP-20260709-08]] (proteostatic rescue of Q230P) as a lever **"specific to the reference genotype"**, implicitly n-of-1. **That is wrong.** Q230P is a **recurrent and recognised** variant, with at least 8 known cases in 4+ countries, and nobody has demonstrated its mechanism. A chaperone that stabilises Q230P would serve an **identifiable sub-population**, not a single individual.
- **Practical consequences**: (a) a lab or a funder has an incentive that an n-of-1 does not offer; (b) a **recruitable cohort** already exists for a functional endpoint; (c) the key experiment — *is the re-stabilised Q230P protein functional?* — is **an open question declared by the literature**, not a curiosity of ours.
- **The right way to present it**: not *"help us with a single case"*, but *"the mechanism of the most recurrent SDR missense in WWOX has never been demonstrated; we have a hypothesis, a negative control (G372R) and the cell to test it."*
- **Interconnections**: [[therapeutic_hypotheses_ledger_current#HYP-20260709-08 — SDR missense allele: distinguish synthesis defect, insolubility and turnover before proteostatic rescue|HYP-20260709-08]], [[discovery_ledger_current#DL-MOL-010 — The bench to test HYP-08 already exists. Only one reagent is missing, and the reference genotype has it.|DL-MOL-010]] (Aqeilan bench), [[claim_registry_current#CLAIM 019]]

### FM-024 — The missing filter: "does this knowledge change a decision?"
Re-reading the ledger with the operator's criterion, many items are **state knowledge** (which pathway is dysregulated, how severe it is, which finding is most frequent) and few are **levers** (what we can do, and what unlocks it). State knowledge is useful **only if it constrains a lever**. → **New mandatory field** for every item of the discovery ledger and for every proposed claim:
`actionability:` **which lever it touches** · **which experiment/decision it unlocks** · **who benefits** (`tutti i WWOX-LoF` / `sotto-popolazione` / `solo il genotipo di riferimento`) · or `none — background`.
An item with `actionability: none` is not an error: it is **declared background**, and does not compete for the front row of a batch.
**First application**: `CLAIM 031` (genotype↔mortality) has `actionability: none` — it describes severity, which the clinic already shows. **Demoted from Batch A to Batch B.**

---

## Run 2026-07-10g — ASO verification. The thesis holds. And to verify it I found the therapeutic threshold.

### 🥇 DL-MECH-046 — **WWOX haploinsufficiency is not deleterious.** The target is not 100%: it is much less.
- **Status**: open · **Tag**: **DATO** (mouse, rat, and every published human family) · **actionability**: redefines the success threshold of **every** lever of the portfolio · **benefits**: all WWOX-LoF
- **Sources and verbatim quotations**:
  - **Aldaz 2014** (PMID 24932569, full text): *"loss of one Wwox allele (i.e. **haploinsufficiency**) appears **not to be deleterious** or carcinogenic in the longer-lived heterozygous mice"*; *"The lifespan of the Wwox heterozygotes was **indistinguishable from WT mice**"*; *"loss of a single Wwox allele… **did not have any observable phenotypic effect** in the mammary gland"*.
  - **Tochigi 2019** (PMID 31340538, full text): the **`+/lde`** rats show *"a single band of normal molecular weight, but its intensity was **almost half** that observed in +/+ rats"*; immunohistochemistry is **intense** in cortex and corpus callosum as in `+/+`, and **absent** in `lde/lde`. → **half the protein, normal brain.**
  - **Every published human family**: the carrier parents (Shaukat, Elsaadany, Abdel-Salam, Mallaret, Johannsen — all consanguineous) are **healthy heterozygotes**.
  - **Hypomorphic mouse `Wwox^gt/gt`** (low protein **but detectable**): **viable**, shortened lifespan. Null mouse: death at 3-4 weeks.
- 🎯 **Why it is the most important fact of the programme, and none of us had brought it into focus as a *threshold*:**
  - **About 50% of the WWOX protein is enough for a normal phenotype.** And since the **hypomorph** (well below 50%) is **viable** while the null dies, **the threshold between lethal and viable lies somewhere below 50%** — we do not know where, but we know that it **is not at 100%**.
  - **Correcting a single allele is enough, in principle.** If editing repaired the acceptor-site allele, the reference genotype would become genetically equivalent to a **healthy carrier**. If proteostatic rescue recovered enough functional Q230P protein, likewise.
  - **High efficiency is not needed.** This is the corollary that changes feasibility. Base editing, prime editing and gene therapy all have **modest** efficiencies in vivo, and do not transduce every cell. If haploinsufficiency is tolerated, **a partial therapeutic mosaicism may be enough**. The bar for every lever of the portfolio is lowered.
  - **The mission's "partial counts" now has a quantitative foundation**, not a rhetorical one. A 20-30% rescue is not a consolation prize: it could be **above the threshold**.
- ⚠️ **The limits, which must not be left unsaid**: (a) the threshold is known for **survival and morphology**, not for **cognition and epilepsy** — nobody has measured how much WWOX is needed for *neurodevelopment*; (b) haploinsufficiency is tolerated **from birth**, whereas a rescue in the reference genotype would arrive **after** part of the developmental damage has occurred (and let us remember: it is a **DEE**, [[discovery_ledger_current#🔴 DL-MECH-039 — It is a **DEE, not an EE**: controlling seizures does not rescue development. And this touches the very logic of "buying time".|DL-MECH-039]]); (c) in heterozygous mice an **increase in tumorigenicity under carcinogens** is documented — irrelevant for a strategy that *increases* WWOX, but not to be forgotten.
- **The experiment that would fix the threshold**: a WWOX dose-response curve (hypomorphic allelic series, or GT at scaled doses) against **neurological** endpoints — ECoG/SWD, myelin, behaviour. Obeid 2026 already has the dose-response (LD/HD): **re-reading it to extract the minimum effective threshold** is zero-cost, high-yield work.
- **Interconnections**: [[therapeutic_hypotheses_ledger_current#HYP-20260709-08 — SDR missense allele: distinguish synthesis defect, insolubility and turnover before proteostatic rescue|HYP-20260709-08]] (the rescue need not be complete), [[therapeutic_strategies_current#TX-007 — AAV9-WWOX gene therapy (gene addition) — the north-star, now FIRST-IN-HUMAN ⭐|TX-007]] (GT: there is no need to transduce everything), [[discovery_ledger_current#🔴 DL-MOL-011 — An ASO **cannot restore a destroyed canonical acceptor site**. `TX-001` must be reclassified; the correct lever is editing.|DL-MOL-011]] (editing: modest efficiency acceptable), [[gold_is_in_the_details]]
- 🔵 **Append-only correction, 2026-09-26 (`B3`):** The limit on tumours in heterozygous mice does not concern only carcinogens. `PMID 17360458`, Table 1, also reports spontaneous tumours in untreated animals at 9–18 months: 10/58 versus 2/60, p=0.03. Genetic background, age and model prevent turning this datum into a general clinical threshold. The initial phrase «under carcinogens» is incomplete.
- 🔵 **Append-only correction, 2026-09-26 (`R6`):** `PAPER 098` measures survival of the homozygous hypomorph at a cost, not a WWOX level in the brain nor a residual function. `PAPER 107` uses conditional heterozygotes and does not prove long-term germline survival. The original phrase «the target is much less than 100%» remains a dose hypothesis, not a neurological result nor a percentage of cells to correct. The revival requires a neurological dose-response curve with measured protein quantity and timing.

### DL-MOL-013 — VERDICT on the ASO thesis: **it holds**, with an RNA route I had not considered

- **Update:** [[discovery_ledger_current#🔴 DL-MOL-011 — An ASO **cannot restore a destroyed canonical acceptor site**. `TX-001` must be reclassified; the correct lever is editing.|DL-MOL-011]]
- **Status**: `stress-tested` · **Tag**: INFERENZA forte (meccanicistica) — **non** DATO
- **Thesis**: an SSO cannot correct `c.1057-2A>G`, because the variant destroys the **invariant AG** of the exon 9 acceptor. SSOs **mask elements** (cryptic sites, ESE/ISE/ESS/ISS, pseudo-exons); they **do not create splice sites**. There is nothing to unmask that would give back the wild-type transcript.
- **Checks carried out, one by one:**
  | Via | Verdetto | Motivo |
  |---|---|---|
  | **SSO masking the +8 cryptic site** | ❌ | It would shift splicing towards *another* aberrant product (skipping or a further cryptic one). **It does not restore the wild-type.** |
  | **Therapeutic in-frame skipping** (DMD logic) | ❌ | Exon 9 is **the last**: it contains the stop and the last ~62 aa of the SDR. Skipping it loses the C-terminal **and** the stop codon. The *lde* rat proves that losing the C-term destabilises the protein. |
  | **Modified U1 / U7 snRNA (ExSpeU1)** | ❌ | They correct **donor (5′)** sites. The acceptor is recognised by U2AF/U2 snRNP, not by U1. Not applicable. |
  | **RNA editing via ADAR** | ❌ | ADAR does **A→I** (read as G). Here **G→A** is needed. Wrong direction; no RNA editor does G→A. |
  | **Trans-splicing (SMaRT/RTM)** | 🟡 **theoretically applicable** | Replaces the entire 3′ portion of the pre-mRNA downstream of a trans-splicing site → **it would replace the defective exon 9**. Historically low efficiencies; no mature CNS application. **It is RNA-therapeutics, not ASO.** I had not considered this route. |
  | **Base editing (CBE) on the antisense strand** | ✅ **mechanistically valid** | The variant is `A>G` at −2; on the antisense it is `T→C`. A CBE that does **C→T on the antisense** restores the `A` and **rebuilds the AG**. To be verified: available PAM, **bystander editing** of nearby Cs, CNS delivery (split-AAV). |
  | **Prime editing** | ✅ **valid, more flexible** | Any point substitution, without bystanders. Large cargo; immature CNS delivery. |
- 🎯 **Conclusion**: the thesis **holds**. **`TX-001` (splice-modulating ASO) must be demoted**: it rests on a mechanism that cannot work. Replaced by **`TX-001-bis` — correction of the acceptor-site allele via base/prime editing (or, as an outsider, trans-splicing)**, tag `IPOTESI`, far from the clinic but **mechanistically possible**, whereas the ASO is not.
- ✅ **And it now has an argument that it did not have before**: by [[discovery_ledger_current#🥇 DL-MECH-046 — **WWOX haploinsufficiency is not deleterious.** The target is not 100%: it is much less.|DL-MECH-046]], **there is no need to correct all the cells** — haploinsufficiency is tolerated. The modest efficiency of base editing, which would be fatal for a disease that requires 100%, here could **be enough**.
- ⚠️ **Honesty on the strength of the verification**: the verdict rests on **mechanistic reasoning** and on standard SSO biology. **I did not perform a systematic search for counterexamples**: two PubMed queries were misinterpreted by the parser and returned zero results. **Before formally demoting TX-001 in Layer 9, this conclusion must be submitted to an external reviewer or to a dedicated literature search.** Until then it remains `stress-tested`, not `refuted`.
- **No sequence was designed. This is not clinical design nor medical opinion.**
- 🔵 **Append-only correction, 2026-11-25 (IT, ADV-257; pre-registered search, one included hit read in full by IT; `drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/it_adv257_20261125/RESULT_ADV257_IT_20261125.md`): the strong form of this verdict is rejected by one report, SLC26A4 c.919-2A>G (identified in the ADV-257 result, DOI 10.1016/j.omtn.2022.03.015): an AG-destroyed acceptor in which a MOE-phosphorothioate antisense oligonucleotide raised exon 8 inclusion in two patients' blood cells from 31% to 67% and from 21.5% to 61.5%. It acts by occluding an hnRNP A1/A2 intronic silencer, not by rebuilding the AG, and the mutated site already gave 19 to 33% full-length transcript untreated, so the route raises residual use; one gene, one allele, one group, endogenous cells n = 2 patients, humanised-mouse rescue in liver only. The narrower statement stands: no report found in which an RNA-level reagent restores correct splicing at an acceptor with no residual use. For c.1057-2A>G, whether any residual correctly spliced product exists is unmeasured (`analysis/splice_allele_rna_evidence_20260922.md` section 3.3), so applicability is conditional. Hypothesis level; no design; `TX-001` classification not changed by this line.**

---

### DL-MECH-047 — P252A shows HSC70-associated lysosomal degradation; **CMA and transfer to Q230P not demonstrated**

- **Fonte:** Zhang X et al., *Adv Sci* 2025 — PMID 41124647 / PMC12767083 / DOI 10.1002/advs.202507602. Full text letto (Intro, Risultati 2.1-2.5, Discussione; non letti Metodi e supplementari).
- **Tag:** `DATO` (turnover/sonde/HSC70 su P252A) → `IPOTESI PONTE` (route specifica e Q230P)
- **Provenance:** paper on the registry as **Tier C, "screened — corpus placeholder", triage only**, labelled P6/DDR. Retrieved because the gate on Q230P required the degradation *route*, not other keywords. See *capability-scout entry 2026-07-12 (private operational log)*.

**The datum.** Patient with homozygous germline variants **P252A** and **P282A** (mixed thyroid cancer; **no neurological disease**). 🟠 **Correction 2026-10-03 (intake wave 3, receipt `FTR-20261003-41124647-02`):** only **P252A** falls in the SDR domain. Figure 1D of the paper — not inspectable in the reading of 2026-09-21, now yes — draws the **SDR domain between residues 125 and 262** on a protein of 414 residues, and places **P282A outside** that boundary. In addition, Supplementary Table 4 reports gnomAD allele frequencies of **0.0063 for P252A** and **0.0733 for P282A**: under Hardy-Weinberg the expected homozygotes are ~4 × 10⁻⁵ and ~5 × 10⁻³ of the population, so — **INFERENZA**, which assumes Hardy-Weinberg equilibrium in the relevant population and that a null homozygote would be ascertained clinically (integrator amendment, `BATCH_20261003_002`) — **neither allele is plausibly a functional null in an organism**. «Complete loss of tumour-suppressor activity» is a statement about an engineered overexpression assay, not about the allele in vivo.

| Sonda | Esito su WWOX-P252A |
|---|---|
| mRNA | **normale** (non ridotto) |
| Proteina + CHX chase | fortemente ridotta, **turnover accelerato** |
| **MG-132** (proteasoma) | ❌ **nessun accumulo** |
| **Clorochina / NH₄Cl** (lisosoma) | ✅ **proteina ripristinata** |
| **3-MA** (macroautofagia) | ❌ nessun effetto |
| **Co-IP HSC70** | ✅ binds **only the mutant** (not WT, not P282A) |
| **Co-loc. LAMP1** | ✅ presente |
| Polyubiquitination | ↑, predominantly **K63** (by analogy only: K63 aids HSC70 recognition of HIF1α via STUB1; not a general CMA signal) |
| Motivo KFERQ-like | **LRSVQ, aa 187-191** |

**Mechanism (the authors' model, not entirely demonstrated):** the missense reduces rigidity, exposes a KFERQ-like motif and leads to HSC70/CMA. The data demonstrate HSC70-associated lysosomal turnover for P252A; without dependence on LAMP2A or epistasis of the motif they do not definitively distinguish CMA from other HSC70/endolysosomal routes.
Explicit contrast with **NPC1-I1061T**, which misfolds in the **ER** and is degraded by **proteasome + ER-autophagy**: **WWOX does not follow that route.**

**Why it concerns the reference genotype (BRIDGE IPOTESI).** Q230P and P252A share a domain and a low-protein endpoint, but differ in variant, system and measures. The P252A route makes it rational to test HSC70/lysosome on Q230P; it does not assign high probability, CMA, degron or trigger.

**Operational consequence.** Pair lysosomal and proteasomal probes, nascent synthesis, solubility and half-life. HSC70/LAMP1 are associative readouts; the route requires viability controls, LAMP2A and mutants of the degron candidates.

**Uncomfortable corollary (DATO).** **P282A**: same SDR domain, **stable protein, no HSC70** — and **function completely lost**. → **Stability and function are separable in the SDR of WWOX.** "Stable but inert" is a **demonstrated phenotype**, no longer a fear. The functional readout is mandatory.

🔴 **SUPERSEDED IN PART — see the Correction 2026-10-03 of this entry, above (the paragraph «The datum»).** *(Pointer added by `BATCH_20261222_004`, `CC-20261222-IT-P282A-QUEUE-REPAIRS-01`; ADV-816 and ADV-820, 2026-12-22.)* The corollary above is kept verbatim, and its `DATO` tag does not cover two of its clauses, which that dated correction contradicts: (a) **«same SDR domain»** — the correction records, from Figure 1D in the reading of receipt `FTR-20261003-41124647-02`, that only P252A falls in the SDR domain and that P282A lies outside it; (b) **«function completely lost»** — the correction records that this is a statement about an engineered overexpression assay and not about the allele in an organism, and that a patient homozygous for both variants has no neurological disease; with a gnomAD allele frequency of 0.0733 for P282A (Supplementary Table 4) a functional null in an organism is not plausible (`INFERENZA`, Hardy-Weinberg, as stated there). What the corollary supports as `DATO` is narrower: in the overexpression assay P282A gave a stable protein that did not bind HSC70, while the function readout of that assay was lost. «Stability and function are separable» holds at that level, and is not shown for the SDR domain as such. **This pointer does not settle the SDR boundary.** The check of 2026-12-22 (ADV-816) did not re-verify it; the held text of Zhang 2025 contains no «SDR» string, and the held figure files are numbered differently from the «Figure 1D» cited here. The phrase «stable but inert» is also used in other entries of this file, in `therapeutic_hypotheses_ledger_current.md` (the heading «The uncomfortable news») and in `working_model_current.md`; this pointer does not edit them, and a reader who relies on that phrase should read it with this pointer.

**Secondary finding.** New WWOX partner: **POLE4** (subunit of DNA pol ε, nucleotide excision repair); the mutants lose binding. Extends the DDR axis.

**Limits.** Thyroid cancer lines + HEK293T **in overexpression**; not neurons, not patient cells; CMA is tissue-specific. **Q230P not tested.** The P252A/P282A homozygous carriers **have no neurological phenotype** → hypomorphs: **the mechanism transfers, the severity does not.**

---

### DL-MECH-048 — **SUPERSEDED:** possible ACK1/ITCH/HSC70 convergence, not a cascade assigned to Q230P

- **Tag:** `DATO` (the single links) → `IPOTESI` (the cascade applied to Q230P)
- **Sources — three papers, all in the corpus, all never read until 2026-07-12:**
  - **Zhang 2025** — PMID 41124647, `Tier C`, *cancro tiroideo* ([[discovery_ledger_current#DL-MECH-047 — P252A shows HSC70-associated lysosomal degradation; **CMA and transfer to Q230P not demonstrated**|DL-MECH-047]])
  - **Abu-Odeh 2014** — PMID 24550385, *J Biol Chem*, `corpus placeholder`
  - **Mahajan 2005** — PMID 16288044, *Cancer Res*, `corpus placeholder`

**What we had concluded (and why it was reasonable).** The ledger already recorded ACK1 and ITCH, and filed them thus: *"they are **regulated** degradation mechanisms (phosphorylation → ubiquitination), **not** ERAD/chaperone quality control, which is another thing. → Do not assume that inhibiting ACK1/ITCH rescues Q230P."*
The reasoning was correct. **The premise was false**: it assumed that that route ended at the **proteasome**.

**What the three papers really say when put together.**

| Anello | Fonte | Dato |
|---|---|---|
| **ACK1** (TNK2) phosphorylates WWOX on **Tyr287** → polyubiquitination → degradation. Phosphorylation **is necessary**: the non-phosphorylatable variant is **not** degraded. Y33 **activates**, Y287 **degrades**. | Mahajan 2005 | `DATO` |
| **ITCH** is the E3 ligase that attaches **K63 polyUb** to WWOX → nuclear localisation | Abu-Odeh 2014 *JBC* (PMID 24550385) | `DATO` |
| The residue is **Lys274**; DNA damage triggers it → nuclear accumulation → **ATM → DNA repair** | Abu-Odeh 2014 *PNAS* (PMID 25331887, = [[paper_registry_current#PAPER 030]]) | `DATO` |
| In the SDR mutant P252A, the **predominant K63 polyUb**, the selective binding to HSC70 and the lysosomal localisation are experimental observations; the paper interprets the whole as CMA. That K63 **causally potentiates** HSC70 recognition is not demonstrated in the WWOX model (distinct mechanistic precedent: HIF1α via STUB1). | Zhang 2025 | `DATO` for the observations; `INFERENZA` for the K63→HSC70 link |

→ **K63-ubiquitination is not a specific proteasomal signal and can participate in lysosomal/autophagic routes.** In the P252A model, K63, HSC70 binding and lysosomal localisation converge on a CMA reading; they do not, however, demonstrate that K63 is sufficient nor that the same causal chain holds for Q230P. The rigid barrier between "regulated degradation" and "quality control" was therefore unjustified, but reopening the cascade means **testing it**, not considering it demonstrated.

**⚠️ But the conclusion is NOT "let us inhibit ITCH". It is finer, and better.**
Zhang shows that **HSC70 binds ONLY the mutant**, not the WT — yet **the WT too is K63-ubiquitinated** by ITCH. Therefore:
- the **K63 tag is not enough**; its role as an **amplifier of recognition** remains an inference to be verified;
- the fold/degron had been assumed to be the discriminator; for Q230P neither degradation, nor degron, nor route are demonstrated.

**Active verdict:** conformation and cascade are both branches to be tested. `LRSVQ` is not canonical without phosphorylation; `ERLIQ` is the canonical candidate and neither has been validated in Q230P.

**🔴 And hitting ITCH would be actively harmful.** The K63-Ub of ITCH on **Lys274** is a **physiological function**: it drives the **nuclear accumulation** of WWOX and the **interaction with ATM** → DNA repair (Abu-Odeh 2014 **PNAS**, PMID 25331887 = [[paper_registry_current#PAPER 030]]; NOT the JBC paper). Inhibiting ITCH **would strip WWOX of its DNA repair function** — in a little girl. Moreover ITCH is promiscuous (*Itch−/−* mice develop **autoimmunity**). **BLOCK 1: red as a therapeutic target.**

**✅ But ACK1 and ITCH remain excellent EXPERIMENTAL PROBES — and this is the operational value.**
Sui fibroblasti donor-derived, accanto al braccio lisosomiale ([[discovery_ledger_current#DL-MECH-047 — P252A shows HSC70-associated lysosomal degradation; **CMA and transfer to Q230P not demonstrated**|DL-MECH-047]]):
- **ACK1 inhibitor** (e.g. AIM-100) → does the Q230P protein re-emerge? *(note: Hsp90β binds ACK1, and geldanamycin inhibits its activity — Mahajan 2005)*
- **ITCH knockdown** → does degradation slow down?
- **Y287F mutant of Q230P** → the cleanest control: if removing the phosphorylation site rescues the protein, the cascade is confirmed.
A response would suggest involvement of the cascade; a negative would not demonstrate purely conformational degradation. Synthesis/turnover and orthogonal controls are necessary.

**Structural coincidence not to be overrated, but to be noted.** The catalytic triad of the SDR is **Ser281 / Tyr293 / Lys297**. The ACK1 phosphorylation site is **Tyr287** — **inside** that region. And **Q230 is 8.2 Å from the triad** ([[claim_registry_current#CLAIM 019]]). A core destabilised around the triad **could** increase the accessibility of Y287 to ACK1 → more phosphorylation → more degradation. **`IPOTESI`, not datum**: it is a long inferential chain, each link is a separate assumption, and none has been tested on Q230P.

**Limits.** All three papers are on **wild-type WWOX or oncological mutants in tumour lines**, in overexpression. **Q230P has never been tested in any of them.** The cascade applied to Q230P is **IPOTESI**. CMA is tissue-specific; no data in neurons.

---

### DL-MECH-049 — In WWOX **stability and function may be in STRUCTURAL TENSION**: WW2 stabilizes WW1 (earlier work) and in the ligand-free MD partly covers its groove (Fig 9, simulation not experimentally verified); the measured affinity for eight PPXY peptides is higher with WW2 present. Hypothetical design constraint for a Q230P stabilizer.

- **Fonte:** Schuchardt, Mikles, Bhat, McDonald, **Sudol**, **Farooq** — *J Mol Recognit* 2015 — PMID 25703206 / PMC4376589 / DOI 10.1002/jmr.2419. **Full text letto integralmente** (Intro, Metodi, Risultati/Discussione, Conclusioni).
- **Tag:** `DATO` (ITC/CD) + `INFERENZA` (lid mechanism, from homology+MD)
- **Provenance:** `corpus placeholder` never read, retrieved from the `--mechanism` audit of 2026-07-12.

**⚠️ The scope limit first, because it overturns the expectation.** The paper studies the **WW1 (residues 16-50), WW2 (57-91) and tandem (16-91) constructs of human WWOX**, in vitro (ITC at 25 °C, pH 7.0) and in silico (homology + MD). **Q230 is in the SDR domain (~137-350), which is not even in the constructs.** It had been indicated as a possible *"rationale for the conformational stabiliser of the SDR"*: **that reading does not hold** ([[dismissal_ledger_current#DIS-005 — «PMID 25703206 (allostery) gives the rationale for the SDR stabilizer» → ❌ **DOES NOT HOLD (but yields something else)**|DIS-005]]).

**But the finding is more useful than the rationale sought.**

**`DATO` (ITC a 25 °C, pH 7,0, n≥3; CD a quattro scansioni; peptidi PPXY da 12 residui, Kd da 42 a 763 µM; stechiometria fissata a 1):**
- **WW1 binds all PPXY ligands; WW2 none.** WW2 is an **orphan domain**.
- WW1 **in the tandem module** binds **more strongly** than alone (Kd WW1/Kd tandem from 1.78 to 5.13; the authors write «2-3 times»), with a **smaller entropic penalty** (TΔS less negative in 8 of 8, still negative in 6) and a worse enthalpy in 8 of 8 (ΔΔH from +1.27 to +10.5 kcal/mol).
- Review PMID 25662954 (same laboratory; Table 1; ITC, 25 °C, pH 7, at least three measurements) gives, for eight 12-residue PPPY peptides, a WW1-WW2 gain over WW1 alone of 1.8- to 5.1-fold (p73 1.8; ErbB4 2.4; TMG2 2.4; WBP1 2.6; WBP2 3.2; PTCH1 3.5; PTPN14 3.6; SMAD7 5.1); the folds are ratios of the Table 1 values (the review prints no per-ligand fold); the review's text says «two- to threefold», which four ligands exceed (WBP2 3.2, PTCH1 3.5, PTPN14 3.6, SMAD7 5.1) and p73 (1.8) falls below. The rows for p73, PTCH1, PTPN14, SMAD7 and TMG2 are stated there as unpublished.

*From the authors' previous work, not measured here:* according to the authors' previous work (ref 13), WW1 alone is partially unstructured; this article does not measure folding or stability experimentally (the CD is on free peptides).

→ **Proof of existence (scaled down):** The stabilisation of WW1 by WW2 is a result of previous work (ref 13, 31); here it is not measured experimentally (the authors present it as confirmed by the MD, which however does not compute the stability of WW1). The MD shows a WW2-WW1 association only in the ligand-free run (Fig 8-9), not in the ligand-bound one. The value of about 1 Å is the backbone RMSD of the cores of the single WW domains (WW1 22-43, WW2 63-84) relative to the initial structure, similar in both runs: it indicates rigidity of each domain, not a stabilisation of WW1 by WW2. It is not demonstrated here and does not prove that an external ligand can stabilise WWOX. (Confirms and mechanises [[discovery_ledger_current#DL-MECH-017 — WW2 as an intramolecular chaperone that stabilizes WW1 (reinforces the stabilizer/proteostasis rationale)|DL-MECH-017]].)

**🔴 `INFERENZA` (FBP21/2JXW homology + MD; 4 μs in the Methods (2-4 μs in the Fig 8 legend), but «2-μs» in the text and «2μs» in the Fig 9 legend) — the constraint that matters:**
WW2 docks with its **convex** face on the **concave** face of WW1 (contacts: W44 of WW1 tight between Q65/V73 of WW2; T67 of WW2 between W31/Y33 of WW1; H-bond W44 Nε1–Q65 Oε1). And — **the point**:

> *"the juxtaposition of WW2 on the concave face of WW1 **partially blocks the binding groove**… WW2 acts as a **lid** that must be displaced"*
> *"In the absence of ligand, the equilibrium between the open and the closed state predominantly lies in favor of the latter"* (modello proposto, Fig 10)

**The interaction that STABILISES WW1 is the same one that BLOCKS its function.** According to the authors, WWOX would resolve the conflict with an **allosteric switch**: the dissociation of WW2 from WW1 would be entropically favourable and would offset the cost (*binding-coupled dissociation*); the model (Fig 10) is proposed: the entropy of dissociation and the open/closed populations are neither measured nor computed (the authors support it with the MD, Fig 7-9, and with the less unfavourable ITC TΔS).

**→ DESIGN CONSTRAINT (operational `IPOTESI`, high priority):**
> **A molecule that stiffens a WWOX fold to prevent its degradation risks, with the same gesture, CLOSING it into a non-functional state.**

This gives a **structural reason, specific to WWOX**, for the *"stable but inert"* scenario that P282A has demonstrated empirically [SUPERSEDED IN PART, 2026-12-22, ADV-825, applied by IT from SCI-C: «demonstrated» is read as shown in an overexpression assay; see DL-MECH-047, correction 2026-10-03 and its 2026-12-22 pointer] ([[discovery_ledger_current#DL-MECH-047 — P252A shows HSC70-associated lysosomal degradation; **CMA and transfer to Q230P not demonstrated**|DL-MECH-047]]). It remains a possibility, not a fact: WW2 stabilises WW1 (previous work, ref 13, 31), and in the ligand-free MD of this article it rests on WW1 covering part of its groove (Fig 9; simulation, not verified experimentally); at the measured level the affinity for eight 12-residue PPXY peptides is greater with WW2 present (Kd WW1/Kd tandem: 1.78 to 5.13; ΔΔG from -0.36 to -0.98 kcal/mol). That the same holds for a Q230P stabiliser is not shown. → default `D-04` in [[dismissal_ledger_current]].

**Operational consequences:**
1. The stabiliser for Q230P must be **allosteric and reversible**, **not a vice**: it must raise the free energy of folding **without occluding the functional surface**.
2. **The abundance readout is insufficient by construction.** The **functional** readout is needed (SDR activity, binding to partners, suppression of HIF1α, localisation) — and now we know *why*, not only *that*.
3. **Pre-registered failure mode**: if a candidate makes **inert** Q230P protein re-emerge, it is not an unexpected failure — it is **the prediction**.

**Minor finding (low value for the reference genotype, noted for completeness).** The W44↔Q65/V73 interface is a small, defined PPI, in principle druggable. **But WW1/PPxY function does not determine severity** (P47T abolishes PPxY binding and gives a **mild** phenotype; the SDR does) → **it is not our target.**

**Limits (declared by the authors and by me).** The model is **homology + MD**, not an experimental structure; the authors admit that the model *"neither supports nor contradicts"* the association of the domains. The starting **unbound conformation was assumed identical to the bound one**, which orients the "burst phase". Data only for AMBER99SB-ILDN; reproducibility on GROMOS, CHARMM and OPLS is asserted without data. **No data on the SDR. No data on Q230P.**

**🎯 The hole that this paper makes visible:** in our corpus there is **no structural biophysics of the SDR domain of WWOX**. The internal in-silico runs on **AlphaFold** ([[claim_registry_current#CLAIM 019]]). **To design an allosteric stabiliser of the SDR a structure of the SDR is needed** — experimental or at least a dynamic characterisation. **It is the next research target.**
- 🔵 **Append-only, 2026-09-26 (`BATCH_20260926_MALLARET`) — the words on P47T in this entry are stronger than the source.** In Mallaret 2014 (PMID 24369382) the P47T protein is *present, of abundance similar to controls on visual inspection (not quantified)*, in a single patient and without densitometry — not "at normal levels" or "at wild type level" as a measurement; binding is lost *in vitro* toward a single PPPY peptide (WBP1), and the generalisation to PPxY motifs is the authors' caption. See [[claim_registry_current#CLAIM 030]]. **No other content of this entry is modified.**

---

### DL-MECH-050 — The KFERQ-like motif of WWOX is **CRYPTIC**, and **Q230 packs directly against it (3.9 Å)**. Proximity prioritizes the dynamic test, but does not predict its outcome.

- **Tag:** `INFERENZA` (in-silico, modello statico WT) — **NON `DATO` strutturale**
- **Fonte:** own analysis on **AlphaFold AF-Q9NZC7** (pLDDT ~98 in the region), Shrake-Rupley + geometry. Reproducible: `scripts/legend/kferq_geometry.py`.
- **Trigger:** re-audit rule ([[dismissal_ledger_current#DIS-006 — «Whether a folded *and* active state for Q230P is reachable is **not resolvable in silico**» → 🔄 **REOPENED — by the re-audit rule**|DIS-006]]) applied after [[discovery_ledger_current#DL-MECH-047 — P252A shows HSC70-associated lysosomal degradation; **CMA and transfer to Q230P not demonstrated**|DL-MECH-047]].

**The structural finding.** The KFERQ-like motif `LRSVQ` (aa 187-191) is **cryptic**: its **two hydrophobic anchors are completely buried** — **L187 relSASA 0.000, V190 relSASA 0.000** — while R188/Q191 face the solvent. This is the exact signature of a motif **accessible only when the fold loosens**. Consistent with Zhang: HSC70 binds **only** the mutant, not the WT.

**The number that matters:**

| Variante | relSASA | **d → ancore KFERQ** |
|---|---|---|
| **Q230P** *(the reference genotype)* | 0.000 | **3.9 Å** — van der Waals contact |
| **L239R** | 0.000 | **3,5 Å** |
| P252A *(the variant on which Zhang DEMONSTRATES the mechanism)* | 0.452 | **20.6 Å** |
| P282A | 0.040 | 15,4 Å |
| G372R | 0.165 | 22,5 Å |
| P47T | 0.292 | 56,0 Å |

**→ Testable `IPOTESI`:** Q230P may locally perturb the packing of `LRSVQ`. P252A — a variant with HSC70 binding and lysosomal turnover — is **20.6 Å** away, whereas Q230 contacts the anchors in the WT. The geometry prioritizes the test but does not predict exposure, degron or route.
Clinical consistency (**not to be over-interpreted**): homozygous P252A/P282A carriers **have no neurological disease**; Q230P causes **severe WOREE**.

**🎯 Prediction generated, on a variant not yet read.** **L239** (relSASA 0.000, **3.5 Å** from the anchors) is in the same core. **`L239R`** — buried Leu → charged Arg — should be **devastating** for that packing. → **Falsifiable prediction: L239R too is a strong CMA substrate.** The paper is in the registry as unread (*capability-scout entry 2026-07-12 (private operational log)*, PMID **41153369**). **Reading it is now a test of our hypothesis, not just backlog reading.**

### ⚠️ Two holes in the Zhang paper that must be stated

1. **Zhang does NOT show that it is that motif that binds HSC70.** They show (co-IP) that the **mutant** binds HSC70 and the WT does not — this is `DATO`. But **they never mutated the motif** to prove that it is responsible. The assignment to `LRSVQ` is **their INFERENZA, not their DATO**.
2. **`LRSVQ` is not a canonical KFERQ**: it lacks the acidic residue (Dice rule: Q/N + tetrapeptide with 1-2 basic, 1-2 hydrophobic, **1 acidic**). Indeed Zhang calls it *"KFERQ-**like**"*. Scanning WWOX, **the only canonical motif is elsewhere**: `ERLIQ` @402-406 (mean relSASA 0.276, more exposed).
   *(My `IPOTESI`, not verified: **S189 is inside the motif**. A **phosphorylation of S189** would add the missing negative charge and make `LRSVQ` **canonical** — a known mechanism of CMA motif generation. **I have not verified that S189 is a real phosphosite**: to be checked in PhosphoSitePlus.)*

**→ Experiment necessary but not sufficient:** mutate `LRSVQ` **and** `ERLIQ` separately in the Q230P context. Epistasis assigns the degron, not by itself the helical trigger or CMA; for CMA, LAMP2A dependence is needed.

### 🔴 Limits — this is NOT structural data

- **STATIC model of the WILD-TYPE.** AlphaFold predicts the **wild-type** fold: **it says nothing about what the mutation does.** That Q230P *exposes* the motif is **INFERENZA**, not demonstration.
- pLDDT ~98 and the SDR fold is one of the best-characterized families → the WT model is probably reliable on the **geometry**. But **high pLDDT ≠ reliability on dynamics**.
- **The real question is dynamic, not thermodynamic** — and it is now well posed: *does Q230P increase the SASA/RMSF of residues 187-191?* → **MD, WT vs Q230P.** See [[dismissal_ledger_current#DIS-006 — «Whether a folded *and* active state for Q230P is reachable is **not resolvable in silico**» → 🔄 **REOPENED — by the re-audit rule**|DIS-006]].
- No experimental data: **no structure of the SDR domain of WWOX exists** (see below).

### 🕳️ The structural void, now measured
**PDB queried: the only experimental structure of WWOX in existence is `1WMV` — the WW2 domain, 54 residues, NMR, 2005.**
**No structure of WW1. None of the tandem module** (which is why Farooq/Sudol had to model by homology from FBP21). **None, in over twenty years, of the SDR domain** — the one that contains Q230P, that **determines severity**, and that is **our therapeutic target**.
→ It explains **why nobody has ever designed a pharmacological chaperone for WWOX**: structural design is not done on a domain nobody has solved.
→ **Solving the WWOX SDR** (crystallography/cryo-EM) is a concrete, fundable, high-leverage request — and a natural hook for a structural biology group.

---

### DL-MECH-051 — ⚠️ **SUPERSEDED:** the two-pathway model and catalytic C299R do not pass the structural audit

- **Tag:** `INFERENZA` (in-silico on AlphaFold, allelic series n=11) — **corrective to [[discovery_ledger_current#DL-MECH-050 — The KFERQ-like motif of WWOX is **CRYPTIC**, and **Q230 packs directly against it (3.9 Å)**. Proximity prioritizes the dynamic test, but does not predict its outcome.|DL-MECH-050]]**
- **Trigger:** falsification test of my own hypothesis, run on **all** WWOX missense variants with known phenotype.

### Falsification first
[[discovery_ledger_current#DL-MECH-050 — The KFERQ-like motif of WWOX is **CRYPTIC**, and **Q230 packs directly against it (3.9 Å)**. Proximity prioritizes the dynamic test, but does not predict its outcome.|DL-MECH-050]] suggested: *"the severe ones are the buried ones near the KFERQ."* **False.**
**`C299R`: relSASA 0.004 (buried), but 13.8 Å from the KFERQ — and severe.** → **Proximity to the KFERQ is NOT necessary for severity.**
The earlier C299R–K297 distance of **3.4 Å** measured backbone atoms between neighbouring residues, not the functional groups: SG(C299)–NZ(K297) = **10.706 Å**. C299 contacts H233 at 3.435 Å and is not an independent off-lid control. The classification «catalytic lesion» is withdrawn.

### The corrected model: **two independent routes to severity**

| Variante | relSASA | d→KFERQ | d→triade | Fenotipo | **Via** |
|---|---|---|---|---|---|
| **Q230P** *(the reference genotype)* | 0.000 | **3.9 Å** | 6.8 Å | SEVERE (WOREE) | ? synthesis/solubility/degradation |
| **L239R** | 0.000 | **3,5 Å** | 13,1 Å | SEVERO (West) | 🔴 **degradazione** *(predetta)* |
| **C299R** | 0.004 | 13,8 Å | backbone 3,4 Å; sidechain 10,706 Å | SEVERO | ? non assegnata |
| M352I | 0.237 | 23,2 Å | 11,9 Å | SEVERO | ? superficiale |
| R310P | 0.382 | 16,7 Å | 16,8 Å | SEVERO | ? superficiale |
| T12M | 0.593 | 51,8 Å | 39,4 Å | SEVERO | WW1 — altra via |
| P47T | 0.292 | 56,0 Å | 48,2 Å | **LIEVE** | superficie WW1 |
| G372R | 0.165 | 22,5 Å | 14,9 Å | **LIEVE** | superficie SDR |
| P252A | 0.452 | 20,6 Å | 23,1 Å | **nessuna neuro** | superficie |

**→ Narrowed, and more defensible IPOTESI:**
> **Proximity to KFERQ does not predict *how severe* a variant is. It predicts *HOW* it is destroyed.**
> Among the variants whose mechanism is **degradation** (normal transcript, absent protein), those **buried and in contact with the cryptic motif** should degrade more efficiently.

**Active verdict:** it does not hold as a route model. Johannsen does not assign degradation and static proximity to the motif does not predict dynamic exposure.

### 🎯 Predizione affilata, e falsificabile
> **Prediction withdrawn:** C299R is not a clean killer control; Q230P and L239R have no route assigned by the model.

The verified datum is Q230P → protein not detected; C299R neither confirms nor refutes a route by itself. No direct therapeutic consequence follows from this comparison.

### 🧩 A puzzle I must flag, not explain
**`P282A` sits 1.3 Å from the catalytic triad**, **completely abolishes** the tumour-suppressor function (Zhang, in vitro and in vivo), the **protein is stable** — and **the homozygous carrier has no neurological disease at all**. 🔴 **[2026-12-22, ADV-825, applied by IT from SCI-C: CORRECTED IN PART.** «1.3 Å» is the covalent bond with the adjacent S281, withdrawn in D-12 and DIS-007 of the dismissal ledger: the distance is 4.9 Å. «completely abolishes» holds in overexpression only (DL-MECH-047, correction 2026-10-03). P282A is common (gnomAD allele frequency 0.0733, Supplementary Table 4), so healthy homozygotes are expected on frequency alone. The «n=1» and «open puzzle» of this entry stand.]
→ If confirmed, it would suggest that **the neuronal function of WWOX is not its SDR catalysis**. It would be relevant for the reference genotype (the rescue target would not be the enzymatic activity but the **presence/interactions** of the protein). **But it is n=1**, and Zhang's assays are on tumour lines, not neurons. **Flagged as an open puzzle, not as an inference.**

### Limits
- Serie **piccola (n=11)** e fenotipi da fonti eterogenee (case report, coorti, ClinVar).
- **Burial and KFERQ-proximity are confounded** for Q230/L239: they sit in the **same pocket**. I cannot separate *"generic core lesion"* from *"specific exposure of the CMA motif"* with geometry alone.
  **→ The experiment that separates them remains the same: mutate the motif (L187A/V190A) in the Q230P context.** If degradation persists, it is not the KFERQ.
- All on a **static wild-type model** (AlphaFold). No dynamics, no experimental data.

---

### DL-MECH-052 — **WEAKENED:** helix packing/degron hypothesis, not a Q230P mechanistic chain

- **Tag:** unifying `IPOTESI` (post-hoc on n=4) — **NOT `DATO`.** The value lies in the predictions, not in the explanation.
- **Method:** AlphaFold AF-Q9NZC7 + Shrake-Rupley + H-bond i,i+4 mapping. Reproducible: `scripts/legend/kferq_geometry.py`.

### How I got there (and what I falsified along the way)
[[discovery_ledger_current#DL-MECH-050 — The KFERQ-like motif of WWOX is **CRYPTIC**, and **Q230 packs directly against it (3.9 Å)**. Proximity prioritizes the dynamic test, but does not predict its outcome.|DL-MECH-050]] proposed: *"Q230 touches the motif at 3.9 Å → uncovers it."* **Tested: the STERIC version is false.** Removing the Q230 side chain, the anchors become exposed only by **Δ +0.034** (L187) and **+0.000** (V190). **Q230 is only the 5th occluder.** In front of it: D223, Y238, L409, L234.
**But the occluders have the periodicity of a helix** (223, 225, 230, 234, 238, 239, 242).

### The structural finding
- **Structured segment 227-249**, with DSSP α 227-229, π 230-234 and α 235-249 in the AlphaFold model; it is not an experimentally resolved continuous α-helix.
- **That helix IS the lid of the cryptic KFERQ motif.** Removing the side chains of the whole helix: **L187 0.000 → 0.128** and **V190 0.000 → 0.060** (total Δ **+0.188**). Q230 alone accounts for **18%** of it.
- **Q230P puts a proline mid-helix** (position 5 after the N-cap: beyond the first turn → mid-helix). **Pro does not donate the backbone H-bond → canonical helix-breaker.**

### 🎯 The unification — and the negative control is in the Zhang paper itself

| Variante | Rapporto con l'elica 226-251 | Dato sperimentale |
|---|---|---|
| **Q230P** *(the reference genotype)* | 🟢 **on the helix** — Pro mid-helix | **protein ABSENT** (Johannsen, `DATO`) |
| **L239R** | 🟢 **on the helix** — buried Leu → Arg | severe (West, homoz.) — *protein not measured* |
| **P252A** | outside the regular helical part; possible cap role not demonstrated | binds HSC70, lysosomal turnover (Zhang, `DATO`); CMA not discriminated |
| **P282A** | ⚪ **FUORI** (4,1 Å) | **NON lega HSC70, proteina STABILE** (Zhang, `DATO`) |

**Historical interpretation now weakened:** P252A/P282A show different biological outcomes in the Zhang system, but do not validate breakage of the 227-249 segment. P252 lies outside the regular helical part in the DSSP and may have only a hypothetical cap role.

**Chain to be tested, not complete:**
`Q230P` → perturbation of the 227-249 segment? → exposure of which degron? → HSC70/endolysosome? → protein not detected. Every intermediate arc is open; Johannsen closes only the endpoint.

### 🔴 Over-fitting risk — to be kept in front, not at the back
**The model is built AFTER seeing the data.** It is **post-hoc**, not predictive. n=4. I computed the helix boundaries myself on an **AlphaFold model**, not on an experimental structure (which **does not exist**). The P252 (1.3 Å) vs P282 (4.1 Å) distinction is **subtle**. The "remove the side chains" proxy **underestimates** the effect of a true helix breakage (the backbone does not move) — which works in favour, but it remains a proxy.
**A story that explains everything and predicts nothing is a tale, not a model.** Therefore:

### 🧪 The falsifiable predictions (this is where the model is put at stake)
1. **C299R is not a clean off-lid control** and cannot decide the model by itself.
2. **`L239R` → protein absent** (same helix).
3. Test `LRSVQ` and `ERLIQ` separately in the Q230P context, with rescue/non-rescue interpreted only on the degron axis.
4. Dimostrare prima sintesi e turnover Q230P; poi distinguere CMA (LAMP2A-dipendente) da vie alternative.

### 💡 Conseguenza terapeutica (nuova, `IPOTESI`)
A molecular glue that re-buries a degron is a possibility **conditional** on validation of route, degron and functional folded state. It is not yet a design-ready target.
⚠️ **Constraint `D-04` to be verified before any design:** the lid helix is **6.8 Å from the catalytic triad** (S281/Y293/K297). A ligand there **risks occluding the active site** → *stable but inert*. **To be checked, not assumed.**

### Limits
**Static**, **wild-type**, **AlphaFold** model (no experimental structure of the SDR exists). No dynamics: **MD (WT vs Q230P, SASA/RMSF at 187-191) remains the correct in-silico test**, and cannot be run in-session (μs on GPU are needed; a short run would give a **self-confident false negative** — see `D-05`).

---

### DL-MECH-053 — A correct exon-level call may hide a different allelic WWOX architecture

- **Status:** `promoted-to-CC` · **Tag:** DATO (PMID 37974179) + INFERENZA multi-paper (con PMID 35573960)
- **Fonte:** Dong et al. 2023, PMID 37974179 / PMCID PMC10652538; main text, figure e due supplementari letti integralmente. Dossier: `staging/deepdive_PMID37974179_Dong2023.md`.
- **Causal/methodological statement:** `risoluzione exon-level WES/qPCR —non determina necessariamente→ fase + breakpoint + architettura allelica WWOX`.
- **DATO:** WES/ExomeDepth and qPCR showed biallelic loss of exon 6; WGS 30x + gap-PCR/Sanger revealed an acceptor-site allele `del ex6-8` and a missense allele with two discontinuous deletions (`intron 5` + `exon 6`). The biallelic WWOX diagnosis was not false, but the representation was incomplete.
- **Convergence:** PMID 35573960 (*CC-2026-07-15-004 (private commit queue)*) documents the complementary failure mode: ES-CNV uninformative for an exonic deletion, resolved with RT-PCR/qPCR/array-CGH. Together, the two studies support that exon-level “negative” and “positive” can both require orthogonal confirmation.
- **ABC map:** A=`WWOX-LoF/alleli complessi` · B=`fase, breakpoint e prodotto molecolare non risolti dall'exome-CNV` · C=`WGS + gap-PCR/Sanger + RNA/proteina isoform-resolved`.
- **Catena di ragionamento:** exon-level DNA -> WGS/breakpoint -> parental phase -> RNA/protein -> choice of assay or allele-specific intervention. The paper closes the first three steps, does not measure the last two.
- **Supports:** segregazione familiare, tre breakpoint Sanger e gel originale supplementare.
- **Refutes/limits:** n=1; no RNA, protein or function; the sizes of the two paternal deletions are swapped in one narrative sentence; residual function of `del ex6-8` only predicted.
- **Belief:** high on the diagnostic failure mode of the case; medium on the generalised inference, supported by two independent case reports.
- **Proposed experiment/procedure:** for a complex WWOX CNV/SV, do not stop at WES/qPCR: resolve phase/breakpoint and then measure RNA junctions, NMD/isoforms and protein with N-/C-terminal epitopes. Expected readout: distinction between alleles that overlap genomically but differ functionally.
- **Applicability to the disease model:** no direct information on the worked-example alleles; application as a guardrail of pre-therapeutic characterisation. It is not a WWOX biomarker and does not go up into the biomarker file.
- **Interconnections:** [[claim_registry_current#CLAIM 019]] · [[claim_registry_current#CLAIM 033]] · [[paper_registry_current#CORPUS-STUB-096]] · *CC-2026-07-15-004 (private commit queue)* · [[discovery_ledger_current#🔴 DL-MECH-045 — Exon 9 is **the last exon**: the acceptor-site allele of the reference genotype is not a "silent null", but probably produces an **unstable truncated protein**|DL-MECH-045]].

**Next-search agenda:** `READ_NEXT` PMID 37781246. In parallel, search only when needed for experimental design for WWOX studies with WGS + RNA/protein on the same CNV; the expected gain is to separate DNA architecture from functional consequence, not to accumulate further descriptive case reports.

**Process reflection:** the supplementary table added phenotypic context, but the decisive needle was in the comparison between methods and in the parental phase. For structural-genetics papers, coverage must always include breakpoint, allelic scheme and original segregation data; the mere label “homozygous deletion” is a potentially dangerous compression.
- 🔴 **Append-only rectification, 2026-10-03 (`CC-20261003-A-DONG-01`, first-hand reading `FTR-20261003-37974179-01`):** the DATO line above describes *«an acceptor-site allele `del ex6-8` and a missense allele with two discontinuous deletions»*. **Neither of the two alleles is acceptor-site or missense: both are deletions** — one allele carries 177 kb exons 6–8 (in frame, predicted); the other carries two deletions, 13.26 kb entirely in intron 5 and 53.9 kb removing exon 6 alone (out of frame, predicted), verified against the Ensembl GRCh38 exon coordinates. The labels *«acceptor-site»* and *«missense»* are the imprint of the reference genotype on the description of another genotype. The methodological lesson of the entry (exon-level WES corrected on exon 6 dosage and blind to the heterozygous loss of exons 7–8 and to phase) remains valid. Identity record now proposed: [[paper_registry_current#PAPER 134]].

---

### DL-MECH-054 — High WWOX expression alone does not identify a beneficial functional state

- **Status:** `promoted-to-CC` · **Tag:** DATO contestuale + INFERENZA metodologica; non meccanismo Q230P
- **Fonte:** Kałuzińska-Kołat et al. 2023, PMID 37781246 / PMCID PMC10540236; main text, cinque figure principali, cinque figure supplementari e sette workbook supplementari letti integralmente. Dossier: `staging/deepdive_PMID37781246_Kosla2023.md`.
- **Statement:** `abbondanza/espressione WWOX —non determina necessariamente→ localizzazione + partner occupancy + output funzionale nel medesimo contesto`.
- **DATO:** stable WWOX-OE produces different transcriptional signatures in four GBM lines; DBTRG-05MG is an outlier relative to U87MG/T98G/U251MG. Small TCGA subgroups selected on WWOX/POLE4/HSF2BP show outcomes of opposite sign between the “UTU” and DBTRG profiles.
- 🔵 **Added 2026-11-25 (ADV-279; SCI reading of figures and tables, not re-derived by IT; PMID 37781246).** HSF2BP and POLE4 are «drivers» at the paper's own 0.7 threshold (Table_4) in two of four lines (U87MG, DBTRG-05MG), with the opposite sign in DBTRG-05MG from the other three; the «all cell lines» of the Figure 4 legend does not hold (at |gene significance| 0.65: HSF2BP 2 of 4, POLE4 3 of 4). The note «five main figures read integrally» was written when the receipts had the figures at caption level only; the images were opened in ADV-279.
- **Cell-line label, 2026-11-25:** U-87MG as distributed by ATCC is registered by Cellosaurus (`CVCL_0022`) as misidentified: not the original line, most probably still a glioblastoma. Label only; no direction changes.
- **NOT DATO:** no protein/localization/PTM/interaction measurement shows that WWOX is truly “inaccessible” to partners. POLE4/HSF2BP are not demonstrated direct partners; no WWOX→prognosis causality.
- **Selection/confounding risk:** bootstrap of `n=3` biological, DEA threshold relaxed during the workflow, different cutpoints between OS/DFS, groups `n=8–13`, no external validation or multivariate Cox; MGMT, mesenchymal subtype, NF1/MUC16/EGFR and predicted TMZ-IC50 differ between groups.
- **Belief:** high on the guardrail `abundance ≠ functional state`; low on the specific explanation of sequestered partners and on the prognostic value of the signature.
- **ABC map:** A=`rescue/aumento WWOX` · B=`stato molecolare e contesto possono dissociare quantita' e funzione` · C=`dose WT + solubilita' + localizzazione + PTM + partner occupancy + output funzionale`.
- **the reference genotype:** value only as a quality control of the Q230P rescue; no transfer of POLE4/HSF2BP, no therapy and no biomarker.
- **Interconnections:** *CC-2026-07-22-002 (private commit queue)* · *capability-scout entry 2026-07-15 — `PROTEIN_STATE_IDENTITY_GATE`: a rescue is a vector, not a Western (private operational log)*.

**Next-search agenda:** `READ_NEXT` PMID 37519886. For this axis, read Bonin/VOPP1 only if needed to distinguish sequestration, degradation and partner occupancy; the GBM paper closes none of the three.

**Process reflection:** the supplements turned an apparently strong title into an exploratory signal: without the tables the groups of 8–13 patients, the endpoint-specific cutpoints and the confounders were not visible. For data-derived prognostic signatures, numerosity, thresholds and covariates are part of the result, not accessory details.

---

### DL-MECH-055 — LINC01137/miR-186/WWOX is a predicted circuit, not a demonstrated causal axis

- **Status:** `promoted-to-CC` · **Tag:** expression DATO + computational IPOTESI; no Q230P mechanism
- **Fonte:** Kołat et al. 2023, PMID 37519886 / PMCID PMC10373930; main text, sette figure principali, dieci figure e tre tabelle supplementari letti integralmente. Dossier: `staging/deepdive_PMID37519886_Kolat2023.md`.
- **Statement:** `co-espressione WWOX/LINC01137/MIR186 + archi predetti —non dimostra→ feedback ceRNA/triplex causale`.
- **DATO:** WWOX-OE is associated with higher LINC01137, UPF1 and ZC3H12A and relatively lower MIR186 in three BLCA lines; qPCR corroborates the expression associations.
- **NON DATO:** no miRNA reporter, AGO-RIP, LINC01137–miR-186 binding, perturbation/rescue, UPF1 ChIP or triplex assay. TargetScan, RNAhybrid, GTRD and ncFANs produce hypotheses, they do not close the arcs.
- **Structural risk:** the three lines are treated as biological replicates; 10-fold CV on 18 profiles, feature selection and data-derived validation, multiple cutpoints and absence of multivariate Cox. The headline prognostic signals do not replicate consistently between GSE31684 and TCGA-BLCA.
- **Belief:** high that the paper supports a contextual WWOX-OE/RNA association; low on the causal circuit and on prognostic/translational value.
- **ABC map:** A=`aumento WWOX in linee BLCA` · B=`cambiamenti RNA contestuali` · C=`perturbazioni a coppie + rescue + assay fisici + repliche within-line`.
- **the reference genotype:** nessun trasferimento diretto. LINC01137/miR-186 non salgono a biomarker o target; UPF1 resta un ponte teorico verso NMD, ma qui non e' collegato a `c.1057-2A>G` o Q230P.
- **Interconnections:** [[paper_registry_current#CORPUS-STUB-095]] · *CC-2026-07-22-003 (private commit queue)*.

**Next-search agenda:** `READ_NEXT` PMID 37324196. Treat the study on prostate polymorphisms as an oncological genetic association and verify multiple correction, covariates, subgroup sizes and absence of function before any WWOX interpretation.

**Process reflection:** a final figure with arrows can compress arcs of different nature — new data, literature interaction, prediction and pure assumption. The reading must reconstruct the provenance of each arc and prevent the graphics from turning a candidate network into causality.

---

### DL-MECH-056 — A nominal SNP association is not yet WWOX function nor clinical prediction

- **Status:** `promoted-to-CC` · **Tag:** OBSERVATIONAL ASSOCIATION + validation guardrail
- **Fonte:** Lin et al. 2023, PMID 37324196 / PMCID PMC10266044; main text and four supplementary tables read in full. Dossier: `staging/deepdive_PMID37324196_Lin2023.md`.
- **Statement:** `SNP WWOX associato a BCR in una coorte —non determina→ effetto funzionale WWOX o predictor clinico validato`.
- **DATO:** rs12918952 GA associates with binary BCR with AOR `2,053` (`1,088–3,872`; `p=0,026`) in the single Taiwanese surgical cohort; four other SNPs are null for BCR.
- **LIMITS:** many comparisons without multiplicity correction, no follow-up/time-to-event, incomplete genetic QC, overloaded clinical model and no validation. The rs3764340 metastasis association rests on `3 vs 3` events.
- **NON DATO:** no WWOX measurement in the tumour or SNP→expression/protein/function evidence in this cohort; no predictive increment over the clinical covariates.
- **Belief:** medium-low on the specific rs12918952 association; high on the principle that the “predictor” label requires validation and incremental performance.
- **the reference genotype:** no direct transferability; common oncology SNPs do not model the rare variants of the reference genotype class. *(2026-12-07, `BATCH_20261207_001`: translated and reworded under the public edition's privacy rule; source and strength unchanged. 2026-12-07, `BATCH_20261207_002`: the qualifier on the number of alleles was removed from this transferability sentence so that no linkage-type word stands in this record; the cited paper (open full text read) reports carriage of at least one allele and says nothing about rare variants or allele number, so the sentence is the ledger's own judgement; source and strength unchanged.)*
- **Interconnections:** [[paper_registry_current#CORPUS-STUB-057]] · *CC-2026-07-22-004 (private commit queue)*.

**Next-search agenda:** `READ_NEXT` PMID 36530994, after audit-only linking of the corrigendum PMID 37095367 and skipping of the already read records 37248434, 36979157, 36828035 and 36572673.

**Process reflection:** for association studies, the verb “predicts” must be reserved for models with timing, discrimination/calibration and validation. A nominal AOR in a single dataset describes association, not clinical utility.

---

### DL-MECH-057 — Predizione terapeutica richiede interazione trattamento×genotipo

- **Status:** `promoted-to-CC` · **Tag:** ASSOCIAZIONE POST-HOC + meccanismo incompleto
- **Fonte:** Chu et al. 2022 [corrected 2026-11-25 (IT, from SCI's ADV-276b batch 1; IT checked the held XML: Chu is first author and Chen third; the dossier file name keeps the old label)], PMID 36530994 / PMCID PMC9756969; main text, eight figures, five figures and ten supplementary tables read in full. Dossier: `staging/deepdive_PMID36530994_Chen2022.md`.
- **Statement:** `outcome migliore nei trattati GG —non dimostra→ efficacia differenziale di ADI-PEG20 per genotipo` without a control comparison and interaction test.
- **DATO:** in the ADI-PEG20 monotherapy cohort, `GG n=9` associates with OS with adjusted HR `0,420` (`0,180–0,980`; `p=0,045`). The signal is null in the ADI-PEG20+mFOLFOX cohort (`GG n=5`) and in the pooled one (`GG n=14`).
- **BIOLOGICAL DATO:** GG is associated with lower WWOX/ASS1 T/N in resected tissues; shWWOX under CoCl2 increases HIF1A, reduces ASS1 and attenuates Alamar Blue under ADI-PEG20.
- **NON DATO:** no SNP→WWOX causality, no HIF1A epistasis or ASS1 rescue, no evidence of death/autophagy, no combined TACE/TKI/immunotherapy treatment tested.
- **Belief:** low on the rs13338697 clinical predictor; medium on the contextual role of WWOX in the HIF1A/ASS1 response under CoCl2; high on the methodological gate.
- **the reference genotype:** no therapeutic transferability; the oncological strategy of reducing WWOX/ASS1 is opposite to WWOX-LoF rescue.
- **Interconnections:** [[paper_registry_current#CORPUS-STUB-049]] · *CC-2026-07-22-005 (private commit queue)*.

**Next-search agenda:** `READ_NEXT` PMID 35883580, after skipping the records already read 36498839, 36364214 and 35984507. Treat the pY33/pS14 review as a map of sources, not as new evidence.

**Process reflection:** a treated cohort can show different prognosis between genotypes without showing that the drug causes the difference. The discriminating requirement is the interaction between treatment and marker in an appropriate comparison, ideally pre-specified and replicated.

---

### DL-MECH-058 — pY33→pS14 is a state model, not a demonstrated molecular switch

- **Status:** `promoted-to-CC` · **Tag:** REVIEW/BACKGROUND + declassificazione causale
- **Fonte:** Liu et al. 2022, PMID 35883580 / PMCID PMC9323965; testo, otto figure, legenda PDF e tre video letti integralmente. Dossier: `staging/deepdive_PMID35883580_Liu2022.md`. [IT 2026-11-25, ADV-280: the receipts record the figures (FTR-20261019-35883580-01 captions only; FTR-20261125-35883580-01 read) and the supplementary material not read; none records reading the three videos, so «tre video letti integralmente» has no receipt behind it.]
- **Statement:** `pattern pY33/pS14 fra contesti —non dimostra→ conversione temporale diretta o switch causale universale`.
- **Evidenza:** the review aggregates earlier studies, with pY33 associated with stress/apoptosis and pS14 with tumour/AD lesions. It presents no kinetics in the same system, no identity of kinase/phosphatase, no validated phospho-null/mimetic mutants and no rescue.
- **Lineage:** 30/86 references include N.S. Chang; [corrected 2026-11-25, ADV-280: only Figures 5 and 6 are declared adaptations of earlier data (refs [44] and [54]); Figures 1 to 3, 7 and 8 are schematics and Figure 4 a STRING output run for the review; the origin of the three videos is not stated.] Internal consistency is not independent replication.
- **Video:** three qualitative 4T1 spheroids support differences with antibodies under ceritinib, but they are different fields without quantification/replicates and S3 already has PI at baseline.
- **NON DATO:** no PTM in WOREE/Q230P, no clinical efficacy of Zfra/WWOX7-21/HAson8/Z cells, no validation of the transition in patient neurons.
- **Belief:** low on the transition as a universal mechanism; medium on pY33/pS14 as contextual readouts to be validated; null on therapeutic transfer to the reference genotype.
- **Interconnections:** [[paper_registry_current#CORPUS-STUB-009]] · *CC-2026-07-22-006 (private commit queue)*.

**Next-search agenda:** `READ_NEXT` PMID 35715422, EIMFS cohort of 36 children; verify which genes are really diagnostic, how many WWOX cases are present and whether the paper adds phenotype/management or only a genetic panel.

**Process reflection:** a graphical review can turn longitudinally separate associations into a “transition” arrow. Every switch requires proof in the same system, temporal order, perturbation of the two states and rescue; otherwise it remains a taxonomy of states.

---

### DL-MECH-059 — A dual diagnosis prevents WWOX-specific attributions

- **Status:** `promoted-to-CC` · **Tag:** DATO CLINICO CONFUSO + attribution guardrail
- **Fonte:** Yang et al. 2022, PMID 35715422 / PMCID PMC9205988; testo, cinque tabelle e Figura 1 letti integralmente. Dossier: `staging/deepdive_PMID35715422_Yang2022.md`. 🟢 **Receipted primary (2026-10-03, intake wave 5, Scientist B):** `FTR-20261003-35715422-01`, manifest `deepdive_manifests/PMID35715422.json`, dossier `research/fulltext_dossiers/PMID35715422.md`; every DATO line below re-verified at source (three variants and their classes, Menkes features, Table 3 inconsistency, Table 4/5 percentages); registry landing [[paper_registry_current#PAPER 173]] (provisional).
- **Statement:** `fenotipo/risposta in portatore WWOX+ATP7A —non determina→ effetto WWOX-specifico` without disambiguation of the second diagnosis.
- **DATO:** the only WWOX case has p.M1? LP + p.H78Y VUS and a pathogenic ATP7A frameshift, with low ceruloplasmin and a Menkes phenotype; abnormal MRI, severe delay and ineffective final control.
- **INTEGRITY:** Table 3 classifies the control as ineffective but lists oxcarbazepine as “effective”; dose, time and magnitude of the response are not reported.
- **PROGNOSI:** abnormal MRI does not increase ineffectiveness (`47,1%` vs `47,4%`); burst-suppression has lower ineffectiveness (`14,3%` vs `36,8%`) despite higher mortality. No test or adjustment supports a predictor.
- **Belief:** alto sul confondimento duale e sulle incongruenze numeriche; basso su qualunque attribuzione WWOX-specifica o marker prognostico.
- **the reference genotype:** no information on either of its two variants; no drug or biomarker promoted. The value is a guardrail against transfers from multi-diagnosis cases.
- **PREMESSA: DATO:** pathogenic ATP7A and Menkes biochemical-clinical signs coexist in the same patient.
- **REVIVAL_TRIGGER:** WWOX case without a second diagnosis, functionally validated variant, longitudinal phenotype and response with pre/post measurement and independent replication.
- **Interconnections:** *CC-2026-07-22-007 (private commit queue)* · [[claim_registry_current#CLAIM 031]].

**Next-search agenda:** `READ_NEXT` PMID 37583270, multicentre Indian IESS cohort of 124 children; verify the real number of WWOX cases, the definition of outcomes, therapies and the separation between syndromic description and genotype.

**Process reflection:** a gene present in a table is not automatically the isolated cause of the phenotype. In cases with two plausible diagnoses, every gene→phenotype→drug arc must be marked as not identifiable until functional data or independent cases separate the contributions.

---

### DL-MECH-060 — The composition of genetic positives is neither diagnostic yield nor prevalence

- **Status:** `promoted-to-CC` · **Tag:** SELECTED COHORT + denominator guardrail
- **Fonte:** Nagarajan et al. 2023, PMID 37583270 / PMCID PMC10690684; text, four tables, three figures and supplements S1–S2 read in full. Dossier: `staging/deepdive_PMID37583270_Nagarajan2023.md`.
- **Statement:** `frequenza di un gene fra casi geneticamente confermati e reclutati —non determina→ prevalenza o yield nel totale IESS` without a denominator of those tested/negative.
- **DATO:** 124 selected positives include 104 monogenic nuclear disorders and four null-like WWOX; the total IESS assessed, the negatives and the yield per test are not available.
- **WWOX:** spasm onset at 2–4 months, microcephaly and hypotonia in 4/4. Three are classified seizure-free at 6–12 months, one has DRE and failed KD at 30 months; no uniform protocol or standardised development.
- **INTEGRITY:** `97/124` is 78,2%, not 72,5%; the ambulation/school percentages use the total 124 instead of the applicable denominators; p.Trp398Ter is labelled missense.
- **Belief:** high on the descriptive phenotype and on the guardrail; low on population frequencies, therapeutic comparison or WWOX-specific prognosis.
- **the reference genotype:** no Q230P/N-M data, biomarker or therapy. Consistent but not quantitatively with `seizure control ≠ developmental rescue`.
- **PREMESSA: DATO:** the sampling starts from the genetically confirmed and does not keep the denominator of all IESS.
- **REVIVAL_TRIGGER:** consecutive prospective registry with all IESS, uniform tests, negatives, denominators per platform and genotype-specific follow-up.
- **Interconnections:** *CC-2026-07-22-008 (private commit queue)* · [[claim_registry_current#CLAIM 031]].

**Next-search agenda:** `READ_NEXT` PMID 41378749, folate/neural tube defects study in Bangladesh; squeeze out the methodological/translational value without confusing a generic prenatal context with WWOX.

**Process reflection:** before interpreting a genetic percentage the real denominator must be named: all patients, all those tested, only positives or only the publishable. Without this distinction, a “landscape” can involuntarily become a false yield.

---

### DL-MECH-061 — Ca²⁺→calpain as a regulator of WWOX ABUNDANCE in an excitable neuron (NOT as a degradation pathway)

- **Status:** `open-lead` · **Tag:** mechanistic INFERENZA + turnover-route guardrail
- **Fonte:** Saadane et al. 2021, PMID 34214506 / PMCID PMC8579242; text, Figures 1–10 and Tables 1–2 read in full. Receipt `FTR-20260726-34214506-01`. Dossier: `staging/commit_candidate_20260726_001.md`.
- **Statement:** `attività calpainica ↑ —associata a→ WWOX (proteina e mRNA) ↑` in diabetic mouse photoreceptors. The arrow is **measured as an association**, not as proteolysis.
- **DATO:** untargeted label-free proteomics, log2 LFQ `N −3.55 → D −1.75 → DT −2.94` (p 0.002 / 0.01); `Wwox` mRNA ↑1.9× in the outer retina; in 661W high glucose raises `Wwox` and the calpain inhibitor abolishes the rise.
- **🔴 CORRECTION TO THE SOURCE:** the authors write *«Wwox was identified as a substrate for calpain»* and draw the edge as a **solid line = confirmed pathway** in Figure 10. **It is not demonstrated:** no cleavage assay, no fragment; calpain goes up **and WWOX goes up** (a proteolytic substrate would go down); the mRNA also goes up, which proteolysis does not produce. Alternative pathway already present in their discussion: calpain→IκBα→NF-κB→**transcription** of `Wwox`. See [[dismissal_ledger_current#DIS-008 — «La calpaina è una via di degradazione/turnover per WWOX» → ⏸️ **NON STABILITA (rigettata come affermazione, non come possibilità)**]].
- **Why it matters for the model:** excitotoxicity and the Ca²⁺ load from seizures activate calpain. If calpain modulates WWOX abundance, in a hypomorphic allele the **convulsive load could feed back on the residual WWOX** — a feed-forward loop. `IPOTESI`, not demonstrated in any WWOX system.
- **Belief:** high on the calpain↔WWOX abundance association in this system; **null** on proteolysis; low on any transfer to the paediatric CNS.
- **Field density (measured 2026-07-26):** `WWOX AND calpain` = **2** records in all of PubMed; `WWOX AND photoreceptor` = 2; `WWOX AND retina` = 4. Practically virgin intersection.
- **PREMESSA: DATO:** calpain is a Ca²⁺-dependent protease activated by Ca²⁺ load. **PREMESSA: DEFAULT_FROM_TEXTBOOK (RESPINTA):** «a protease that regulates a protein cleaves it».
- **REVIVAL_TRIGGER (for the proteolytic arc):** WWOX cleavage fragment upon calpain activation; in vitro digestion of recombinant WWOX; mapped cleavage site; protein fall at constant mRNA.
- **Interconnections:** *CC-20260726-001 (staging)* · [[claim_registry_current#CLAIM 028]] · [[claim_registry_current#CLAIM 009]] · [[dismissal_ledger_current#DIS-008 — «La calpaina è una via di degradazione/turnover per WWOX» → ⏸️ **NON STABILITA (rigettata come affermazione, non come possibilità)**]].

**Next-search agenda:** `READ_NEXT` the only two other entries of the WWOX×calpain intersection; then refs. 38 and 39 of this source (WWOX activated in photoreceptors degenerating from light damage and in `rd` mice; *Drosophila* WWOX orthologue on aerobic metabolism and oxidative stress) — both WWOX-directed and never resolved to a PMID in this session: **explicit reading debt**.

**Process reflection:** the absence of domain expertise in the publishing group does not invalidate the observation — it strengthens it when the data are untargeted — but it **predicts the interpretive error**. A laboratory with 140 papers on diabetic retinopathy and 1 on WWOX produces a reliable proteomic hit and a textbook mechanistic label. The two things must be weighed separately.

---

### DL-MECH-062 — Neuroligin-3 in the same calpain-sensitive proteomic set

- **Status:** `open-lead` · **Tag:** IPOTESI — ago incidentale
- **Fonte:** Saadane et al. 2021, PMID 34214506, Table 2 (read from a rasterized image, not from the text layer).
- **DATO:** `Nlgn3` appears among the 15 proteins altered by diabetes and normalised by the calpain inhibitor (log2 `−1.18 → −0.43 → −1.10`, p 0.02 / 0.02).
- **Why it matters:** NLGN3 is a synaptic adhesion molecule linked to E/I balance, autism and epilepsy — central axes of the disease model. No WWOX–NLGN3 link is stated or implied here.
- **Belief:** low. It is a co-occurrence in a table, not an arc.
- **REVIVAL_TRIGGER:** any evidence of WWOX–NLGN3 co-regulation, or of NLGN3 in a WWOX-deficient model.
- **Interconnections:** [[discovery_ledger_current#DL-MECH-061 — Ca²⁺→calpain as a regulator of WWOX ABUNDANCE in an excitable neuron (NOT as a degradation pathway)|DL-MECH-061]].

**Process reflection:** the needle was in a supplementary-like table that no search by the keyword «WWOX» would have returned. It is the literal use case of *the gold is in the details*.

---

## Run 2026-07-26 — full-text certification PMID 35716775

### STATUS UPDATE — DL-MECH-017 — WW2 is not merely a chaperone: it is a second conditional binding module

- **Status:** `open` → `maturing` · **Tag:** structural/biophysical DATO + assay-design INFERENZA
- **Certified source:** Rotem-Bamberger et al. 2022, PMID 35716775 / PMCID PMC9293652 / DOI 10.1016/j.jbc.2022.102145; main text, Figure 1–8, Tables 1–4 and supplement S1–S6 read in full. Dossier: `staging/deepdive_PMID35716775_RotemBamberger2022.md`; complete receipt `FTR-20260726-35716775-02`.
- **Correction/refinement:** the old statement `WW2 —stabilizes→ WW1_fold` remains supported but was incomplete. The full chain is `WW2 —pre-orders→ WW1` and, for tandem ligands with compatible geometry, `PPxY1—binds→WW1 → local concentration ↑ → PPxY2—binds weakly→WW2 → affinity ↑`.
- **Quantification:** PY3 on WW1 `K_D 78 ± 10,9 μM`; on WW1–WW2 `30 ± 2,3 μM`. Engineered PY3PY3 on WW1–WW2 `3,1 ± 0,3 μM`, but on isolated WW1 `50 ± 16 μM`: the ~10× increase requires WW2 and is not simple avidity.
- **Guardrail:** the clearest direct WW2 effect uses tandem peptides with an engineered short linker. The natural PY1PY2 binds the tandem at `14 ± 2,6 μM` but shows an apparent WW2 affinity of about `1000 μM`, therefore predominantly WW1. `due motivi presenti —non implica automaticamente→ occupazione WW2`.
- **Belief:** high on WW2→WW1 stabilisation and topology-dependent cooperativity in the fragment; medium on the atomistic parallel pose; low on transfer to full-length WWOX/Q230P.
- **Interconnections:** [[claim_registry_current#CLAIM 024]] (corroborates and refines) · [[claim_registry_current#CLAIM 028]] (supports partner/context dependence) · [[therapeutic_strategies_current#TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)|TX-003]] (assay principle only, not proof for SDR).

### DL-BIO-011 — Multivalent PPxY panel as a proximal endpoint of WWOX functional rescue

- **Status:** `open` · **Tag:** IPOTESI sperimentale · **Tier:** 1/2 research assay, non biomarcatore clinico validato
- **Source:** PMID 35716775, Tables 2–4 and Figures 4–7; dossier and receipt as above.
- **What is measured:** topology-dependent binding function of full-length WWOX · **Assay:** partner occupancy/co-IP or biophysical binding, with single-PPxY, natural dual-PPxY and engineered dual-PPxY positive control · **Matrix:** isogenic cells/recombinant protein; not blood/CSF
- **Closeness to WWOX:** direct: it measures a physical function of the WW1–WW2 tandem, but must be adapted from the fragment protein to the full-length.
- **ABC map:** A=`WWOX WT/Q230P/corretto` · B=`solubilità + localizzazione + geometria WW1–WW2` · C=`occupancy e output su partner PPxY a diversa topologia`.
- **Reasoning chain:** the paper shows that abundance and a single peptide do not exhaust function; a valid Q230P rescue must recover soluble protein **and** a coherent binding/partner-routing hierarchy. Tag IPOTESI because Q230P and full-length are not tested.
- **Evidence:** supports=`NMR+ITC+SEC–MALS convergenti nel frammento` · refutes=`nessuno sul pannello full-length` · neutral/unknown=`effetto del dominio SDR e delle PTM`.
- **What would validate it:** WT/null/Q230P/isogenic-corrected full-length nello stesso sistema; almeno due readout ortogonali (occupancy + localizzazione/output); criteri pre-specificati.
- **Applicability to the disease model:** high as a quality control of a future rescue, nil as a current clinical test.
- **Interconnections:** [[research_candidates_current#RC-013 — Experimental validation of Q230P instability|RC-013]] · [[therapeutic_strategies_current#TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)|TX-003]] · DL-MECH-017.
- 🔵 **Append-only addendum, 2026-12-22 (`BATCH_20261222_002`, `CC-20261222-IT-DLBIO011-SECMALS-01`, ADV-810; the Evidence line above is not edited).** The `SEC–MALS` named under *supports* is one readout on the WW1–WW2 tandem only, and its content is this. Main text of PMID 35716775: the SEC–MALS WW1WW2 "elution peak had a calculated molecular weight of ca. 10 kDa (Fig. S4), ruling out the possibility that it behaves as a dimer (as occurs, e.g., in the SAV1 protein (29))". Supplement, Fig. S4 legend: "SEC-MALS shows that WWOX (i.e., tandem WW1-WW2) is monomeric with a molecular weight of ∼10 kDa as expected." The construct is residues 16–91 (Fig. S1 legend). Methods: one sentence, an analytical Superdex 200 10/300 GL column pre-equilibrated in "protein buffer", method deferred to ref. 49; the paper defines protein buffer elsewhere as 20 mM Tris pH 7.8, 150 mM NaCl. Fig. S4 as drawn (read by eye from the supplement PDF, nothing printed): one elution peak near 17.8 mL with the molar-mass trace near 10,000 g/mol across it. **Limits that govern it.** (1) *The mass is not diagnostic on its own:* about 10 kDa is what a monomer of this construct weighs, so the reading rests on the authors' interpretation and on there being no higher-mass species in the trace, not on a number that excludes a dimer by itself. (2) *SEC–MALS conditions only:* Tris pH 7.8, 150 mM NaCl, injected concentration not stated, on a column that dilutes the sample. It does not transfer to the calorimetry of PMID 22634283, a different group's, reported (ADV-805, body of 22634283 not held by this seat) at 400–500 µM in 50 mM sodium phosphate pH 7.0. (3) *The two overlaid curves in Fig. S4 are unlabelled and are not a replicate.* Also absent: a monomer fraction, an expected monomer mass stated by the authors, and any SDR or full-length WWOX. Source held: `files/fulltext/b_ww1_ppxy_20261119/supp_20261222/mmc1.pdf` (sha256 `19a09c9f…`, re-fetched 2026-12-22T02:20Z, not a surviving July copy); receipt `FTR-20260726-35716775-02` is read, not edited. The `REVIVAL_TRIGGER` on SDR homodimerisation (any SEC-MALS showing self-association of WWOX) is not fired by this: the tandem readout shows no self-association and is a different construct. *Provenance correction, 2026-12-22 (`BATCH_20261222_003`, from IT):* "body of 22634283 not held by this seat" was true of the undated filename only; the body is held as `files/fulltext/PMID22634283_McDonald2012_PMC_20261221.html` and the efetch XML (saved 2026-12-21 23:49Z). The 400–500 µM, 50 mM sodium phosphate pH 7.0 conditions remain an attribution to ADV-805: they were not re-read against the held body by this correction.

### DL-MECH-063 — Partner topology is part of the functional state of WWOX

- **Status:** `open` · **Tag:** INFERENZA meccanicistica
- **Source:** PMID 35716775, Figure 5–8 and Tables 2–4.
- **Statement:** `numero di PPxY da solo —non determina→ affinità/occupazione WW2`; sequence, flanking charge, distance and linker are needed.
- **DATO:** natural PY1PY2, PY1PY2S, PY1PY3 and PY3PY3 show different WW2 affinity and CSP; shortening/replacing the linker changes WW2 engagement even with the same terminal motifs.
- **Why it matters:** the residual function of a WWOX variant can be partner-selective; a single “WWOX activity” score risks hiding differential conservation/loss of the interactome.
- **Belief:** high in the peptide system; medium-low in the full-length cellular proteome.
- **Possible next step:** catalogue the WWOX partners with single/tandem PPxY motifs and test a minimal panel in full-length cells; avoid predictions from motif count without structure/linker.
- **Interconnections:** DL-BIO-011 · [[claim_registry_current#CLAIM 024]] · [[claim_registry_current#CLAIM 028]].

**Next-search agenda:** priority to PMID 24308844 (WWOX–ErbB4, earlier primary source) only if the ledger does not contain a complete receipt; question: do the affinity ranking and geometry observed with peptides survive in longer constructs/cells? In parallel, resolve the bibliographic identity of `CORPUS P204` without creating a duplicate PAPER.

**Process reflection:** the distinction between natural peptide and engineered linker changed the weight of the message: the “10×” is real but not generalizable to every tandem partner. Supplement S3 also showed that part of the CD comes from the peptide; supplements and constructs are part of the result, not decoration.

### Change-log 2026-07-26

- `DL-MECH-017`: certified full-text source, refined mechanism, status `maturing`.
- Creati `DL-BIO-011` e `DL-MECH-063`.
- Queued `CC-20260726-002`; no direct update to the four scientific current files.

### STATUS UPDATE — self-assessment of the PMID 35716775 run

- **Diagnosi durevole:** [[2026-07-26_PMID35716775]] — copertura, contenuto, gruppo,
  inferences, landing, frictions, skills used/rejected and verified micro-upgrades.
- **Separate verdict:** paper `PASS`; workspace `BLOCK_BATCH_COMMIT` until the concurrent
  receipt of PMID 22193544 lands and the commit-candidate collision is
  resolved. The local green does not mask the global block.

---

## Run 2026-07-26 — deep dive PMID 22193544 (Wang 2012, WWOX ⊣ GSK3β)

Single source: **PMID 22193544 / PMC3354054 / DOI 10.1038/cdd.2011.188**, read in full
(receipt `FTR-20260726-22193544-01`, figures and supplements inspected as images).
Candidato: `CC-20260726-003`. Manifest: `deepdive_manifests/PMID22193544.json`.

### DL-MECH-064 — WWOX is a direct inhibitor of GSK3β via an Axin-like motif 388–407/L404, **S9-independent**, with Tau as effector
- **Status**: open · **Tag**: `DATO` (biochemistry, five orthogonal assays) + `IPOTESI` (transfer to the human neuron and to the reference genotype)
- **Fonte**: Wang HY, Juo LI, Lin YT, Hsiao M, Lin JT, Tsai CH, Tzeng YH, Chuang YC, Chang NS, Yang CN, Lu PJ 2012, *Cell Death Differ* 19(6):1049-1059 — **PMID 22193544**, PMC3354054
- **Finding (DATO)**: WWOX binds GSK3β with the **ADH/SDR** domain, on the segment **388–407** homologous to the docking motif of Axin1-GID/Axin2/FRAT1/GSKIP (26–40% similarity), with **L404 necessary**. In vitro the inhibition of Tau phosphorylation is almost total (⌀1.00 → **0.07**; `L404A` **0.96**); in cells pTau **S396 → 0.18** and **S404 → 0.28**, whereas **S422** (MKK4 site) is intact. WWOX restores to Tau the capacity to promote microtubule assembly (⌀0.15 → ⌀0.30 of turbidity; `L404A` null). Reciprocal co-IP between **endogenous proteins in mouse brain**. The peptide **WWOXtide³⁸⁸⁻⁴⁰⁷** reproduces the inhibition, but only at **millimolar concentration** (1 mM → 0.07). **Epistasis**: Tau knockdown abolishes the benefit *both* of WWOX overexpression *and* of GSK3β knockdown, and WWOX + siRNA-GSK3β is **not additive** → a single linear pathway, Tau effector.
- 🔑 **The detail that is worth more than the title**: all this happens with **total GSK3β, phospho-GSK3β **S9**, β-catenin and phospho-β-catenin unchanged** for 4 days. The inhibition **does not go through** the canonical S9 switch: it is occupation of the substrate docking site.
- **Dated 2026-12-19 (`BATCH_20261219_006`, ADV-727, `CC-20261219-IT-S9-CLAIM035-CORRECTION-01`)**: the heading's «S9-independent», the 🔑 bullet above and the measurement caveat in the implication bullet are withdrawn as worded: the source reports phospho-S9 «remained normal» only along the retinoic-acid time course; no experiment manipulates WWOX and reads S9 (images of its Figures 1, 5 and 6 read, Figures 2 to 4 by a blind reader), and the phrase «S9-independent» occurs nowhere in it. Read `CLAIM 035` as rewritten.
- **Causal statement**: `WWOX —(L404, blocco del sito di docking)⊣ GSK3β —(S396/S404)⊣ Tau —→ assemblaggio microtubuli —→ neurite outgrowth`
- **Disease relevance / implication**: two operational consequences, **none therapeutic**. (1) **Measurement caveat, immediately actionable**: a GSK3β hyperactivity due to WWOX loss would be **invisible to a pGSK3β-S9 western**, which is the standard assay → any WWOX-DEE study that uses it as an activity readout will produce a **false negative**. This also tags a premise of [[claim_registry_current#CLAIM 016]]: *«the abundance of GSK3β reports the activity of GSK3β»* → 🔴 `PREMISE: DEFAULT_FROM_TEXTBOOK`, dissociated here. (2) It gives [[claim_registry_current#CLAIM 030]] the **functional readout** it lacked, with controls already existing (see UPGRADE in `DL-MECH-019`).
- **Limits not to be lost**: single SH-SY5Y line (neuroblastoma, aneuploid); everything in overexpression; endogenous WWOX:GSK3β stoichiometry **never measured**; differentiation endpoint counted by hand and not blinded; **magnitude not reproducible between figures of the same work** (RA at d4: ⌀72% in Fig 1a vs ⌀46% in Fig 1e; WWOX+RA at d1: ⌀13→23% in Fig 5g vs ⌀18→44% in Fig 6b); kinase assay conditions **not unambiguously reconstructible** (0.3 vs 0.2 µg of GST-WWOX, 25 µg/ml vs 0.5 µg of Tau, 30 °C/20 min vs 20 °C/10 min among Methods, Results and legend); the structural model Fig 3f–h is a **GOR IV prediction grafted onto 1O9U**, not structural data — the functional result on L404 is however independent of it. **No WWOX-DEE allele tested.**
- **Belief**: high on the biochemical mechanism (five assays, one mutation that breaks everything, endogenous co-IP in brain); medium-low on transfer to the WWOX-deficient human neuron (never tested).
- **Esperimento**: GSK3β pull-down + kinase inhibition on **WT vs Q230P vs G372R vs L404A**.
- **Interconnections**: `DL-MECH-019` · `DL-MECH-065` · `DL-MECH-066` · `DL-BIO-012` · [[claim_registry_current#CLAIM 016]] · [[claim_registry_current#CLAIM 030]] · [[claim_registry_current#CLAIM 028]] · [[therapeutic_strategies_current#TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)|TX-003]] · `DIS-009`

### DL-MECH-065 — The ERLIQ degron and GSK3β function may be **the same conformational event**
- **Status**: open · **Tag**: 🔴 `IPOTESI` — poggia su **due** premesse in-silico, entrambe `PREMISE: INFERENZA`
- **Fonte**: composition between the interface mapping of **PMID 22193544** (L404 in hydrophobic contact with V267/L270 and I296 of GSK3β) and the internal measurement of the Q230P red-team (**L404 buried, RSA 0.02**, on AlphaFold monomer)
- **Finding**: if L404 is **buried in the monomer** *and* an **interface residue** for GSK3β, then the 388–407 helix must **detach from the SDR core** to engage the kinase. But 402–406 is the **canonical degron ERLIQ**. It follows that the event exposing the degron and the event enabling binding to GSK3β might **coincide**.
- **Causal statement (hypothetical)**: `esposizione elica 388-407 —abilita→ {legame GSK3β, riconoscimento del degrone}` ⇒ turnover and function **coupled**, not independent
- **Disease relevance / implication**: if true, it rewrites the target of [[therapeutic_strategies_current#TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)|TX-003]]: **that region cannot be stabilized without switching off the function** — not through design bad luck, but by construction. It would be the strongest form of **D-04** met so far, and would explain *why* the two candidate degron zones both border a function not to be touched. It would also be a mechanism by which WWOX abundance and its activity on GSK3β move together.
- 🔴 **Honesty about the premises**: (a) RSA 0.02 is computed on a **predicted structure**, not an experimental one; (b) Wang's interface model is **GOR IV grafted onto 1O9U with side-chain substitution**, and the method is self-cited by the same group (ref. 18, Tang 2011, coauthor Chuang YC) → **reduced independence**. Neither is structural data. **Do not treat as established.**
- **Belief**: low-medium. Mechanistically elegant, structural evidence absent.
- **Esperimento**: HDX-MS or rigidifying mutagenesis on the SDR core with a double readout — half-life **and** GSK3β binding. If rigidifying increases the half-life *and* abolishes binding, the coupling is demonstrated and TX-003 must be redesigned.
- **Interconnections**: `DL-MECH-064` · `DL-MECH-019` · [[therapeutic_strategies_current#TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)|TX-003]]

### DL-MECH-066 — The neuron-specific **GSK3β2 isoform** may resolve the historical GSK3β↔neurite contradiction (and changes the reading of lithium)
- **Status**: open · **Tag**: `IPOTESI` (derived from a reference list, primary source **not yet read**)
- **Fonte**: ref. 27 of PMID 22193544 → **Castaño Z, Gordon-Weeks PR, Kypta RM**, *The neuron-specific isoform of glycogen synthase kinase-3β is required for axon growth*, J Neurochem — **PMID 20067585**. **Unknown to the model before today.** Queued as [[full_text_queue_current#FT-022]].
- **Finding**: Wang 2012 **admits and does not resolve** a contradiction: its Discussion cites several works (refs 25, 26, 27) in which **activation** of GSK3β *favours* neurite growth, whereas its model says the opposite. The candidate resolution that the paper does not consider is **isoform identity**: a neuron-specific GSK3β isoform exists, and ref. 27 declares it *required* for axonal growth. Wang uses **generic GSK3β** constructs (WT, S9A, kinase-dead, R96A) and does not distinguish the isoforms in any experiment.
- **Disease relevance / implication**: if the WWOX-relevant arc goes through one isoform and axonal growth through the other, then **a global inhibitor such as lithium hits both** — that is, it could switch off Tau hyperphosphorylation *and at the same time* axonal growth, in a developing brain. It would be a risk on [[therapeutic_strategies_current#TX-005 — Repurposing: lithium / GSK3β (and other nodes)|TX-005]] **not present today in the score**. It is also the `REVIVAL_TRIGGER` (c) of `DIS-009`: selectivity would be possible again, but through isoform identity, not substrate selectivity.
- 🔴 **How it was found, and why it is a process defect**: by reading the **reference list**, which in the first pass **had not even been listed**. The multi-hop debt had been *declared* and not *discharged*; declaring it does not pay it. See the diagnosis in `session_evaluations/2026-07-26_PMID22193544.md`.
- **Belief**: low on the mechanism (primary source not read, inference from title and citation context); **high on the fact that it is an open and unasked question**.
- **Esperimento**: first read PMID 20067585; then repeat Wang's key points distinguishing the isoforms.
- **Interconnections**: `DL-MECH-064` · `DIS-009` · [[therapeutic_strategies_current#TX-005 — Repurposing: lithium / GSK3β (and other nodes)|TX-005]] · [[full_text_queue_current#FT-022]]

> #### 🔧 UPDATE 2026-07-26 (same day) — hypothesis **substantiated**, and the direction is more interesting than expected
> **Acquisition**: PMID 20067585 is **paywalled** — cascade exhausted and documented (PMC not
> deposited · Unpaywall `closed` · OpenAlex no repository · Semantic Scholar `CLOSED` ·
> Wiley HTTP 403). Quattro fonti indipendenti concordano. Ricevuta
> `FTR-20260726-20067585-01`, profondità **`abstract_only`**, copertura `unavailable` — non
> *skipped*: **not lawfully obtainable**. ⚠️ What follows is **abstract-level**.
>
> **`DATO` (abstract) — GSK-3 is three enzymes**: GSK-3α, GSK-3β1 and the
> **neuron-specific isoform GSK-3β2** (13 aa insert in the catalytic domain, splicing between exon 8
> and 9). The direction is **opposite** to Wang's: *silencing* β2 **inhibits** RA-induced
> neurite growth **in SH-SY5Y** and axonal growth in rat cortical neurons; the
> rescue succeeds **only** with β2, not with α or β1; ectopic expression of β2 **increases**
> the effect of RA and induces neurites **even without RA**.
>
> 🔴 **Direct conflict with `DL-MECH-064` D14 — same cell line, same stimulus.** Wang
> 2012 reports that GSK3β knockdown **increases** neurite growth (Fig 5c/d); Castaño,
> with **isoform-specific** silencing, reports the opposite for β2. The resolution is the identity
> of the isoform: Wang uses a **generic** siRNA (Abnova H00002932-R02) and generic constructs, which
> hit **both**. ⇒ Wang's differentiation readout is the **net of two opposite
> opposite**. **What is NOT touched**: the biochemistry (388–407/L404 binding, in vitro inhibition,
> microtubule assembly), independent of the isoform. **What is weakened**: the interpretive
> step *«WWOX promotes differentiation by inhibiting GSK3β»*, now true only for β1.
>
> **Open-access corroboration** of the detail absent from the abstract (receipt
> `FTR-20260726-21776376-01`, `queried_not_full_read` on PMC3139124 — **not** a complete read):
> β2 phosphorylates tau **more slowly**, on residues partly different and partly overlapping, and
> **binds tau more weakly**; it has **lower in vitro activity**; is enriched in neurons,
> **neurites and growth cones**, with **maximal levels in the developing brain**. 🔑 **`Ser396`
> is phosphorylated by BOTH variants**; `Ser199` is a target of β1 and not of β2. Primary source
> of the point: **Saeki 2011, PMID 21212533** → [[full_text_queue_current#FT-026]], **not read**.
>
> **Consequence for S396/S404, the sites that matter in Wang**: **they are not isoform-exclusive**. An
> inhibitor that spared β2 would reduce S396 only **in part**. Whether the bulk is nonetheless
> β1-dependent (β2 slower, less active, binds tau more weakly) is **`INFERENZA`**.
>
> ##### 🔴 CORRECTION 2026-07-26, after the full reading of FT-026 — wrong attribution, mine
> The block above attributed to **Saeki 2011** the datum of the *«residui in parte diversi»* and the pair
> `Ser396`/`Ser199`. **Saeki 2011 non lo dice.** Letta integralmente (ricevuta
> `FTR-20260726-21212533-01`, `complete_fulltext_read`), quel lavoro misura **un solo sito, Ser396**,
> and never addresses site selectivity. The claim about *different sites* goes back to **Mukai F,
> Ishiguro K, Sano Y, Fujita SC 2002, J Neurochem 81:1073-1083 — PMID 12065620**, which is ref. 75
> of the review PMC3139124 and ref. 4 of Saeki: **never read**, now queued as
> [[full_text_queue_current#FT-027]].
>
> **How the error arose, why it matters more than the error**: I read a review (secondary source)
> by targeted extraction, and attributed the content to the first work that the review cited next
> to it. The review cited *«[75, 76]»* for the sentence on kinetics and sites, and *«[76]»* — Saeki — only
> for the weaker interaction. Verifying the secondary source against the primary is **exactly** what
> brought out the discrepancy: the discipline worked, with one cycle of delay.
>
> ⚠️ **And a hole remains that nobody has filled: `Ser404` was not tested by Saeki.** It is the second
> key site of Wang 2012. On `Ser396` we know that both isoforms phosphorylate it (with β1
> much more efficient); on `Ser404` **there is no per-isoform datum**. To be asked of FT-027.
>
> **Tag revised**: existence and opposite role of β2 → `DATO` (abstract) · comparative biology of the
> isoforms → `DATO` (OA review, secondary source) · which isoform dominates S396/S404 in a neuron
> WWOX-deficient neuron → **`IPOTESI`, never measured by anyone**.

### DL-MECH-067 — 🔑 WWOX binds **the Axin site**, and is therefore the class of inhibitor that the literature recommends for **sparing** the neuronal isoform
- **Status**: open · **Tag**: `INFERENZA` from the convergence of two sources that do not speak to each other · **the most therapeutically interesting lead to emerge so far on the GSK3β axis**
- **Fonte**: convergence between **PMID 22193544** (Wang 2012, read in full — WWOX binds the Axin/FRAT/GSKIP docking pocket: α-helix G262-L273 + loop N285-H299, homologous to Axin-GID) and **PMID 20067585** (Castaño 2010, `abstract_only`)
- **Finding**: Castaño reports that **Axin associates more readily with β1 than with β2**, and concludes — verbatim — that *«GSK-3 inhibitors that target the Axin-binding site in GSK-3 will preserve the beneficial effects of GSK-3β2 on axon growth»*. **WWOX binds exactly that site.**
- **Causal statement (inferential)**: `ligando del sito Axin —inibisce preferenzialmente→ β1 (pro-fosforilazione tau, anti-crescita) —risparmiando→ β2 (pro-crescita assonale, arricchita nei coni di crescita, massima nel cervello in sviluppo)`
- **Why it matters**: **neither paper makes this connection.** Wang cites Castaño (ref. 27) only to *admit* a contradiction about direction, not to resolve it via isoform; Castaño does not know WWOX. It follows that **WWOX is an endogenous, natural inhibitor of the recommended class** — isoform-*biased* by structural construction, not by substrate selectivity. And a more coherent model of the pathology follows: **loss of WWOX selectively de-represses β1** → more tau phosphorylation *and* more growth inhibition, while β2 remains intact. Cleaner than the generic *«GSK3β goes up»*.
- 🔴 **Load-bearing premise to be verified**: that binding to the Axin site confers **preference for β1**. 🔴 `PREMISE: INFERENZA` — it derives from Castaño's abstract-level statement on the affinity of Axin, **not from a measurement on WWOX**. Wang never tested the isoforms. **It is the decisive experiment, and it has never been done.**
- **Effect on the therapeutic candidates — the two separate in opposite directions**: (a) 🔴 **lithium and global ATP-competitive inhibitors** ([[therapeutic_strategies_current#TX-005 — Repurposing: lithium / GSK3β (and other nodes)|TX-005]]): nothing suggests that they discriminate between the isoforms, and Castaño's conclusion implies that they **do not** → suppressing β2 **in a developing brain** removes a pro-growth kinase enriched in growth cones and at its maximum precisely in that window. **Developmental-window risk currently absent from the SAFETY score of TX-005.** (b) 🟢 **direct approaches to the Axin/GID site**, including the WWOX-mimetic logic: **potentially better** profile, for an entirely different reason from the one rejected in `DIS-009`.
- **Belief**: medium on the inference (two solid sources but one at abstract level, and the bridge is mine); **high that it is a decisive question and one not yet asked**.
- **Esperimento**: pull-down and kinase assay of WWOX (and of WWOXtide³⁸⁸⁻⁴⁰⁷) against **β1 vs β2** in parallel, with a pTau S396/S404 readout. If WWOX inhibits β1 ≫ β2, the WWOX-mimetic logic acquires a safety rationale that lithium lacks. If it inhibits them equally, it falls — and with it the advantage.
- **Interconnections**: `DL-MECH-064` · `DL-MECH-066` · `DIS-009` · [[therapeutic_strategies_current#TX-005 — Repurposing: lithium / GSK3β (and other nodes)|TX-005]] · [[full_text_queue_current#FT-022]] · [[full_text_queue_current#FT-026]]

### DL-MECH-068 — 🔑 **tau is a DISFAVOURED substrate for β2**, and the discriminator is the C-terminal tail: an ATP-competitive inhibitor **cannot** separate the isoforms, an Axin-site ligand can
- **Status**: open · **Tag**: `DATO` (primary biochemistry, full text read) + `INFERENZA` (consequence for lithium) + `IPOTESI` (WWOX isoform preference, never measured)
- **Fonte**: **Saeki K, Machida M, Kinoshita Y, Takasawa R, Tanuma S 2011**, *Biol Pharm Bull* 34(1):146-149 — **PMID 21212533**, DOI 10.1248/bpb.34.146. Full text J-STAGE, read in full (receipt `FTR-20260726-21212533-01`, figures inspected as images). Lab with no prior investment in GSK-3 (Tanuma S: 259 papers, **1** on GSK, **0** on WWOX).
- **Finding (`DATO`)**: β2 phosphorylates tau on **Ser396** far less than β1 — in co-expressing HEK293T cells (Fig 1) and with recombinant protein in vitro (Fig 3: β1 active already at **1 µg/mL**, β2 needs **10 µg/mL** → ~3–10×). 🔑 **But it is not a general deficit of activity**: the phosphorylation of **APP-Thr668 is equivalent** between the two isoforms in cells (Fig 2), and the kinase activity on the **pGS-2 peptide is equivalent and quantified** (Tab. 1: β1 **234.5±7.8** vs β2 **246.5±2.4** nmol/min/mg — β2 marginally *higher*). ⇒ **«tau is a disfavoured substrate for β2»**, not «β2 is a weak kinase».
- **Mechanism (`DATO`)**: the **C-terminal tail (CT, 40 aa)** has an **identical sequence** in the two isoforms (Fig 4), but is **indispensable for β2 and nearly dispensable for β1**: `β2ΔCT` **loses almost all** activity on tau, `β1ΔCT` reduces it only slightly (Fig 5 — verified as an image: the αGSK-3β bands show that ΔCT **is expressed**, so it is not a loss of expression). Authors' interpretation: β1 can engage tau via CT **and** adjacent regions, β2 **only** via CT, whose higher-order structure is altered by the insert. ⚠️ **The CT is invisible in all crystallographic structures of GSK-3β** (refs 13–24) because of flexibility → **no structure of β2 exists**, and the mechanism remains a structural hypothesis of the authors, declared as such.
- 🔑 **The position datum, verified on a third and citable source**: **UniProt P49841** — canonical isoform **420 aa**; **isoform 2 = `K303 → KDSSGTGHFTSGVR`**, that is an insert of **13 residues after Lys303** (`VSP_004790`). The Axin/GID docking pocket that **WWOX binds** is, per Wang 2012, the α-helix **G262-L273** + loop **N285-H299**. ⇒ **the insert falls 4 residues downstream of H299**: immediately adjacent to the docking surface. Whereas the **ATP site** (catalytic domain, ~85 and ~134-200) is **identical** between the isoforms and far from 303.
- **Causal statement**: `inserto 13aa dopo K303 —altera→ {struttura CT, superficie adiacente al loop di docking N285-H299} —riduce→ ingaggio di tau da parte di β2` ; and `sito ATP identico —implica→ inibitore ATP-competitivo NON discrimina β1/β2`
- **Disease relevance / implication — here the two candidates separate cleanly**:
  🔴 **(a) Lithium and ATP-competitive inhibitors** ([[therapeutic_strategies_current#TX-005 — Repurposing: lithium / GSK3β (and other nodes)|TX-005]]): since the two isoforms differ **only** by 13 residues after K303 and the ATP site is identical, an ATP-competitive inhibitor **cannot** separate them. It would therefore also hit **β2**, which Castaño reports as *necessary* for axonal growth, enriched in **growth cones** and **maximal in the developing brain**. **Developmental-window risk, currently absent from the SAFETY score of TX-005** — and now substantiated by sequence identity, not by conjecture.
  🟢 **(b) Ligands of the Axin/GID site, including the WWOX-mimetic logic**: they act on a surface **adjacent to the insert**, so they have a structural basis to discriminate. Strengthens `DL-MECH-067`.
  🧩 **(c) Coherence regained**: β2 promotes axonal growth **despite being a poor tau kinase** ⇒ its role in growth runs through **other substrates** (CRMP-2, MAP1B — not tested here). The ideal profile thus becomes explicit: **inhibit β1, spare β2.**
- 🔴 **Load-bearing premises not to be lost sight of**: (i) that binding to the Axin site confers preference for **β1** remains `PREMISE: INFERENZA` — it derives from the differential affinity of **Axin** (Castaño, `abstract_only`), **never measured on WWOX**; (ii) Saeki uses **HEK293T**, not neurons; (iii) **Ser404 has not been tested** by anyone per isoform.
#### 🔴 ADDENDUM 2026-08-10 — page adjudication closes the locator debt and corrects three points of this entry

The reading of 2026-07-26 was complete but **without locators**: the debt was declared in the
manifest and not filled. Filling it required the long road, because the **text layer of this
PDF is `SUSPECT`** — `×` becomes `U+0002`, `±` becomes `U+0003`, and **`µ` is simply
lost**, so that *«10 μl of 2× buffer»* extracts as *«10 ml of 2\x02»*: a wrong volume
by a factor of a thousand, in a sentence that still reads as correct English. There is no surface
XML/HTML for this article. The 14 locators are therefore anchored to the **printed page**, each
inside a crop that regenerates at its own digest from the source PDF
([`page_adjudications/PMID21212533/adjudications.json`](page_adjudications/PMID21212533/adjudications.json),
11 crops, `regenerate_adjudications.py verify` PASS). Opening the figures changed three things.

1. 🔴 **The factor «~3–10×» above is not a measurement, and it is wrong by default.** The two
   titrations of Figure 3 are **not paired**: β1 runs 0–0.1–0.3–1–3 µg/mL, β2 runs
   0–0.3–1–3–10. **There is no common maximum concentration** and β1 was never tested at
   10. The lower αGSK-3β panel shows enzyme **only in the highest lanes** of each
   series: it is a presence control, not an equivalent-input one. No densitometry, figure
   *«representative of three independent experiments»*. What the panel supports is
   **β1-at-1 against β2-at-10**, that is **of the order of 10× and plausibly more**; what it cannot
   sustain is a measured ratio. *Replace «~3–10×» with «≥10× by inspection, not
   quantificato».*
2. 🔴 **The position of the insert: the authors' figure and UniProt do not agree by one
   residue.** Figure 4 marks the insert **between V303 and K304**, and gives CT = **380–420** in β1 and
   **393–433** in β2, con didascalia *«The sequence of CT is identical between GSK-3β1 and
   GSK-3β2»*. This entry cites `UniProt P49841` / `VSP_004790` as **`K303`**. Nothing load-bearing
   moves — on both numberings the insert falls **4–5 residues downstream of H299**, adjacent
   to the Axin/GID docking surface (`G262-L273` + `N285-H299`) that WWOX binds, and far from the
   identical ATP site — but the number **must not be cited as if the two sources coincided**.
3. 🟢 **Figure 5 says more than this entry said, in the right direction.** In the
   β1 panel the `αptau(Ser396)` band of `ΔCT` is **comparable to WT** while its `αGSK-3β` band is
   **visibly weaker** than WT: full phosphorylation with **less enzyme**. In the β2 panel
   `ΔCT` drops **to the mock level** with a strong `αGSK-3β` band. So the loss in β2 is not a
   loss of expression *and* the holding in β1 is not an expression advantage. 🔴 **Boundary:**
   the two panels are **separate blots** — the figure compares WT against ΔCT *within* one isoform
   and does not authorise any β1-against-β2 comparison of magnitude.
4. ⚠️ **Figure 1 is not normalised, and it is worth knowing.** The `αtau` control **is not equal across
   the lanes**: in the β1 lane the upper (retarded) band dominates and the lower one is
   depleted — the mobility shift expected from strongly phosphorylated tau — while mock and β2
   both show the bands. No densitometry. The direction of the asymmetry runs **against**
   the paper's conclusion, not in its favour: β1 reaches more phospho-tau on less unshifted
   substrate. The conclusion holds; a number taken from that panel does not.
5. ⚠️ **The APP control is «equivalent by total signal», not per unit of enzyme**: in the
   lower panel of Figure 2 β2 is expressed at least as much as β1.

None of these moves the `statement causale` or the ATP-site argument. Three move a
number that was presented as a measurement, and one strengthens the mechanism. Locator:
`deepdive_manifests/PMID21212533.json`, voci 5–11.

- **Belief**: **high** on the biochemical datum (internal specificity controls APP and pGS-2, dual system cells + recombinant, figures coherent with the text); **high** on the argument of the ATP site (sequence identity); **medium-low** on the isoform preference of WWOX (not measured).
- **Esperimento**: unchanged and decisive — **WWOX and WWOXtide³⁸⁸⁻⁴⁰⁷ against β1 vs β2 in parallel**, with a pTau S396 **and S404** readout. Add `β2ΔCT` as a control: if WWOX inhibits β1 ≫ β2 and the effect on β2 does not change on removing the CT, the discrimination lies in the docking pocket and not in the tail.
- **Interconnections**: `DL-MECH-064` · `DL-MECH-066` · `DL-MECH-067` · `DL-BIO-013` · `DIS-009` · [[therapeutic_strategies_current#TX-005 — Repurposing: lithium / GSK3β (and other nodes)|TX-005]] · [[claim_registry_current#CLAIM 016]] · [[full_text_queue_current#FT-027]] · [[full_text_queue_current#FT-028]]

### DL-BIO-013 — The **β1:β2** splicing ratio of GSK3B as a candidate genetic modifier of severity
- **Status**: open · **Tag**: `IPOTESI` / `ESPANSIONE` · **What is measured**: GSK3B β1:β2 transcript ratio · **Matrix**: RNA (blood, fibroblasts, organoids) · **Tier**: 3 — distal, not WWOX-specific
- **Fonte**: **PMID 20067585** (`abstract_only`): *«a genetic polymorphism that increases the GSK-3β1/GSK-3β2 ratio interacts with tau haplotypes to modify disease risk in Parkinson's and Alzheimer's»*
- **Finding / implication**: there exists a **common human genetic variability** that shifts the ratio between the pro-tau-phosphorylation isoform and the pro-growth one, with a demonstrated effect on disease risk **in interaction with tau**. If the WWOX→β1→tau axis is real, that ratio is a candidate **severity modifier** in a disorder that already shows wide phenotypic variability at a similar genotype ([[claim_registry_current#CLAIM 017]], [[claim_registry_current#CLAIM 030]]).
- 🔴 **Limits not to be masked**: the datum concerns adult neurodegenerative diseases, not a developmental encephalopathy; it is abstract-level; there is no evidence of a WWOX × GSK3B interaction in humans. **It is not a biomarker, it is a question.**
- **Esperimento**: measure the β1:β2 ratio (isoform-specific qPCR) in the WWOX-deficient models already available, before any clinical hypothesis.
- **Interconnections**: `DL-MECH-067` · `DL-MECH-066` · [[claim_registry_current#CLAIM 017]] · [[claim_registry_current#CLAIM 030]]

### DL-BIO-012 — GSK3β pull-down as a **readout of SDR fold integrity** for missense alleles
- **Status**: open · **Tag**: `DATO` (the assay exists and works) + `IPOTESI` (that it discriminates disease alleles) · **What is measured**: WWOX–GSK3β binding and inhibition of Tau phosphorylation · **Matrix**: recombinant protein, then cell lysate · **Tier**: 1 — gene-linked, functional, direct
- **Fonte**: **PMID 22193544** (assay and controls); question from [[claim_registry_current#CLAIM 030]]
- **Finding**: two cheap and already validated assays — GST pull-down and kinase inhibition on Tau — with an **internal control mutation** (`L404A`) that abolishes both. They turn the question *«is the rescued protein functional?»* into a binary and readable measurement.
- **Disease relevance / implication**: answers [[claim_registry_current#CLAIM 030]] better than oxidoreductase activity, whose **physiological substrate is unknown** — one cannot measure well an activity whose substrate one does not know. And since **Q230 is 174 residues from L404**, the outcome reports **global integrity of the fold**, which is exactly what is needed to decide whether a stabiliser has produced *functional* protein or merely *present* protein. To be used **in parallel** with abundance, never in its place.
- **Honest limit**: no disease allele has been tested in this assay by anyone. That it discriminates Q230P from G372R is **a prediction, not a result**.
- **Esperimento**: WT vs Q230P vs G372R vs L404A, in parallelo a western per l'abbondanza.
- **Interconnections**: `DL-MECH-064` · `DL-MECH-019` · [[claim_registry_current#CLAIM 030]] · [[therapeutic_strategies_current#TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)|TX-003]] · [[discovery_ledger_current#DL-BIO-001 — WWOX level + oxidoreductase activity in donor-derived fibroblasts, nominated by the predicted destabilization of the SDR missense allele (AlphaFold3/AlphaMissense)|DL-BIO-001]]

---

### STATUS UPDATE — DL-MECH-055 (2026-08-05)

`DL-MECH-055` was **independently verified against the document**, not inherited. In the public edition no receipt existed for PMID 37519886 (`fulltext_receipts.py status --pmid 37519886` → `[]`, exit 1) and the cited dossier (`staging/deepdive_PMID37519886_Kolat2023.md`) was not present, because `staging/` is excluded by the privacy hard-guard: **the reading had taken place, the proof had not travelled**. The protocol forbids inferring a complete receipt from a promoted lead, so the paper was re-read in full on 2026-08-05 — text, seven main figures and ten supplementary figures **inspected as images**, three supplementary tables, 80 references enumerated. Receipt `FTR-20260805-37519886-01`; dossier rebuilt at the same path.

**Outcome: conclusions confirmed, no correction.** The structural-risk paragraph of `DL-MECH-055` holds in every part. The re-reading adds, however, quantification and provenance that the lead did not contain, and that change *how far* the paper can be cited:

- the unit of replication is written **on the face of Figure 1** — *«each variant (WK, WA, WC, KA, KC, KK) had 3 biological replicates (one per specific cell line)»*;
- **miR-186 was never a DEG** in their own CAGE-seq: it does not appear among the 31 differential ncRNAs (Figure 2A) and enters only as a node predicted from a database (Figure 3A, Suppl. Fig. S1, without the border that the legend reserves for DEGs);
- the **best-ranked feature was HIPK1-AS1** (AvgRank 1.0, `***`), discarded because it *goes down* with WWOX-OE; `LINC01137` (AvgRank 2.6) was chosen because the direction matches the hypothesis under test → new gate `RANK_OVERRIDE_SELECTION_GATE`;
- the correlation that supports the sponge is `r = −0.234` (5% of variance) with a dense band of samples at MIR186 = 0; `miR-6515` gave `r = −0.081, p = 0.102` and was dropped;
- 🔴 **the arc that fails independent validation is exactly the sponge**: in GSE31684 the LINC01137↔MIR186 correlation disappears, while WWOX↔LINC01137 and WWOX↔MIR186 hold (Suppl. Fig. S8). The authors concede it in a subordinate clause; abstract and conclusion do not;
- the survival numbers, legible only in the risk tables: **WWOX is not prognostic in TCGA-BLCA on any endpoint** (`p = 0.163 / 0.392 / 0.943`), `MIR186` is not in either of the two cohorts, and the headline result — `HR 0.190` for WWOX↑&LINC01137↑ — is **25 patients against 7**, with 58 discarded out of 93, not replicated in TCGA (`0.933 / 0.760 / 0.789`). The most consistent prognostic signals in the whole table are `RAB34` and `HES1`, which do not belong to the axis of the title → new gate `CUTPOINT_ENDPOINT_DRIFT_GATE`;
- three genes (`ACTB`, `S100A9`, `RPS19`) were **removed from the final set** because they introduced «excessive deviation» (Suppl. Fig. S7), and the three-way intersection for double-strand break repair is **empty** (Suppl. Fig. S6) although DSBR is one of the five processes that structure the analysis.

**Process lesson, independent of the paper:** a lead promoted in one edition is not a reading in another. The ledger carried the conclusion; the receipt ledger — the only authority on reading — was empty. The discipline worked: it forced the document to be reopened, and on reopening eleven figure-level facts emerged that the lead did not contain.

---

### DL-MECH-069 — 🔑 NMD efficiency may be **WWOX-dependent**, and this touches both the acceptor-site allele and the experiment designed to characterize it

- **Status:** open · **Tag:** `DATO` (WWOX·UPF1 interaction, measured elsewhere) + `DATO` (WWOX-OE → UPF1 up, measured twice here) + `IPOTESI` (that an NMD flux change follows) + 🔴 `PREMISE: DEFAULT_FROM_TEXTBOOK` on the silent presupposition
- **Fonte:** Kołat et al. 2023, PMID 37519886 / PMCID PMC10373930; full reading 2026-08-05, receipt `FTR-20260805-37519886-01`, dossier `staging/deepdive_PMID37519886_Kolat2023.md`. The protein arc comes from Hussain et al. 2018, PMID 30619736 (TAP-MS, → `FT-038`).
- **Statement causale:** `WWOX —lega (WW1 ↔ ¹⁰⁰⁵PPGY¹⁰⁰⁸ di UPF1)→ UPF1` ; `WWOX-OE —aumenta→ trascritto UPF1` ; (hypothesis) `stato WWOX —modula→ efficienza NMD` ; (consequence) `efficienza NMD —determina→ destino del trascritto PTC dell'allele c.1057-2A>G`
- **DATO:** UPF1 is among the top interactors of WWOX and engages the **WW1** domain through a canonical PPxY motif — the same recognition chemistry that the model already uses for the partners of WWOX. In this paper, WWOX-OE associates with **higher UPF1** in both CAGE-seq and qPCR (`p < 0,05` in both), in the same cells in which the interaction would be expected to occur.
- **NON DATO:** no measurement of NMD flux, no PTC reporter, no UPF1 knockdown, no neuronal context. The direction of causality is not tested in either sense.
- 🔴 **The premise that nobody writes:** *«NMD efficiency is a constant of the assay»*. It is exactly the kind of textbook default that the `DEFAULTS THAT BIT US` table exists to intercept. If WWOX modulates UPF1, **it is not a constant: it is a variable that covaries with the genotype being studied.**
- **Consequence 1 — on the allele.** `DL-BIO-002` predicts for `c.1057-2A>G` skipping of exon 9 → frameshift → PTC → NMD *or* truncated protein. It is a question of NMD efficiency. A WWOX-deficient cell with less UPF1 would degrade that transcript **less**, producing **more truncated protein**, not more null — which is precisely the bifurcation already opened by `DL-MECH-045` (exon 9 is the last exon; the allele is not a silent null).
- 🔴 **Consequence 2 — on the assay, and this is where it bites.** `DL-BIO-002` proposes RT-PCR on donor-derived fibroblasts **± NMD inhibitor (emetine/cycloheximide)**. If WWOX state modulates basal NMD, the ±inhibitor contrast compares **two cells with different basal decay rates**, and the effect of the inhibitor ends up confounded with genotype. The remedy must be **designed in**, not discovered afterwards: an **NMD reporter** (β-globin PTC or dual-luciferase PTC/no-PTC) or a canonical endogenous NMD substrate (`GAS5`, `SRSF2`, uORF targets of ATF4) measured **in the same cells**, so that NMD capacity is measured rather than assumed equal.
- **Belief:** high on the plausibility of the interaction (biochemistry measured by an independent laboratory); **low** on direction and magnitude of the effect on NMD flux (a transcriptional association in overexpressing tumour lines proves nothing about flux); **high** that the missing control should be added anyway — it costs one plate and closes a silent confounder.
- **ABC map:** A=`allele PTC del genotipo di riferimento` · B=`efficienza NMD assunta costante fra genotipi` · C=`reporter NMD in parallelo, nelle stesse cellule`
- **Falsifying experiment:** PTC/no-PTC reporter in donor-derived fibroblasts WWOX-WT vs WWOX-deficient (and in the isogenic pair), ± UPF1 knockdown as a positive control. If the ratio does not move with WWOX state, the confounder is closed and `DL-BIO-002` proceeds unchanged.
- **Declared transferability (weak on three axes):** genotype — WT overexpression versus biallelic hypomorph/null, opposite direction; model — immortalised tumour line versus donor-derived fibroblast/organoid; stage — adult tumour versus prenatal window. For this reason the lead is written as a **control to install**, not as a mechanism to believe.
- **Interconnections:** [[discovery_ledger_current#DL-BIO-002 — Transcript/protein of the acceptor-site allele, nominated by the exon 9 skipping prediction (SpliceAI/Pangolin)|DL-BIO-002]] · `DL-MECH-045` · `DL-MECH-055` · [[full_text_queue_current#FT-038]] · [[paper_registry_current#CORPUS-STUB-095]] · *CC-20260805-001*

- 🔵 **Append-only correction, 2026-09-26 (`B3`):** In `PMID 30619736`, UPF1 is a TAP-MS prey (rank 23/216; score 0.243) with a predicted PPGY motif; there is no co-IP or pull-down of UPF1 and WW1 engagement is not measured. The initial WWOX–WW1–UPF1 arc must be treated as a **hypothesis**, without proof of change in NMD flux. No other NMD/EJC factor passes the filter of the dataset described in the dossier.

#### DL-MECH-069b — The WWOX 3′UTR is a regulated element, and therefore a **design choice** in any therapeutic cassette

- **Status:** open · **Tag:** `DATO` (the site exists, predicted with coordinates) + `IPOTESI` (the design consequences)
- **DATO/prediction:** **8mer** site for miR-186-5p at position **637–644 of the 3′UTR** of `WWOX` (`ENST00000566780`; position 2007–2014 of the mRNA), context++ score −0.19 (TargetScan, Figure 7). Table 1 of the same paper lists **ten other** miRNAs that target the 3′UTR of WWOX in different tumour contexts (miR-134-5p, miR-214-3p, miR-153-3p, miR-24-3p, miR-187-5p, miR-670-5p, miR-625-3p, besides the miR-29 family that acts on the promoter via DNMT3).
- 🔑 **Design implication:** any gene-therapy or mRNA construct for WWOX makes a choice about the 3′UTR, and the choice is not neutral. With the native 3′UTR the transgene inherits the 8mer site and the rest of the list, so the yield becomes a function of the miRNA programme of the receiving cell — which in the brain is specific to cell type and developmental window. With a minimal or heterologous 3′UTR it escapes that regulation, and together with any endogenous tuning it provides. **It must be declared explicitly in every delivery hypothesis, not inherited by default from the cDNA clone.** It bears directly on the entry «intravesical lentiviral WWOX hydrogel» of the [[therapeutic_hypotheses_ledger_current]] and on any AAV concept for the CNS.
- 🔴 **Why an antagomiR is NOT a candidate for this genotype:** removing the repression by miR-186-5p can raise the output only of an allele that produces an mRNA with a 3′UTR — that is the **missense** allele, whose problem is that the protein is unstable, not that the mRNA is scarce. More transcript of a destabilised protein is more degradation substrate, not more function (`PROTEIN_STATE_IDENTITY_GATE`). The null allele gains nothing. The lead is kept because the same logic would hold for a hypomorphic allele that produces stable but scarce protein — another genotype class.
- **As a biomarker:** at most `Tier 3`, and as a source of variance. If WWOX protein abundance is used as the readout of a rescue, the miRNA programme of the assayed cell is a between-sample variance not measured today. **It measures a regulator of WWOX, not WWOX.**
- **Interconnections:** `DL-MECH-054` · `DL-MECH-069` · [[therapeutic_hypotheses_ledger_current]] · [[full_text_queue_current#FT-037]]

**Next-search agenda:** `READ_NEXT` PMID 36499501 (`FT-037`) — exosomal miR-186-5p and NK dysfunction in BLCA: it is the reference closest to the axis and **was missing from every LEGEND file**. Then PMID 30619736 (`FT-038`), the TAP-MS interactome that provides the WWOX·UPF1 arc on which `DL-MECH-069` rests: it is cited as a premise and has never been read. Do not queue the other tumour contexts of LINC01137: without a perturbation experiment they add cohorts, not mechanism.

**Process reflection:** the value of this reading lies almost entirely in the **images** — eleven of the recorded facts do not exist in the XML, which carries only the captions. The main figures came from `pmc.ncbi.nlm.nih.gov/articles/instance/<PMCID>/bin/`, the supplement from `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC<ID>/supplementaryFiles`, which returned in a single zip the 23 MB DOCX **and** all the figures, after the PMC `bin/` route for the supplement had answered with a JavaScript interstitial and the Frontiers API with a 500. That route must be promoted to **first** option for supplements in `find-fulltext`, not to last.

---

### DL-MECH-070 — The WWOX–lipid/trafficking–myelin bridge is a plausible synthesis, not a demonstrated causal chain

- **Status:** open · **Tag:** `DATO` (expression from cited public and primary datasets) +
  `INFERENZA` (integrative bridge) · **Fonte:** Aldaz & Hussain 2020, PMID 33255508 /
  PMCID PMC7727818 / DOI 10.3390/ijms21238922; full text, nove figure e due tabelle
  supplements read on 2026-08-06 (`FTR-20260806-33255508-01`). Dossier:
  `research/fulltext_dossiers/PMID33255508.md`.
- **What it really shows:** the BrainRNAseq reanalysis places Wwox higher in OPCs than
  in mature oligodendrocytes; the cited primary papers separately link WWOX to metabolism
  lipid and endosome/lysosome trafficking proteins. No experiment of the paper perturbs
  these nodes in neurons or oligodendrocytes and no mediation of myelination is
  measured.
- **Epistemic statement:** `WWOX -> {lipid homeostasis, endomembrane trafficking}` is
  supported by external primaries; `{lipid homeostasis, trafficking} -> myelin biogenesis` is
  general biology; therefore `WWOX -> myelination via those routes` remains `INFERENZA`.
- **Confronto col grafo:** non crea un claim. `CLAIM 003/004` e `DL-MECH-010/031` possiedono
  stronger primary evidence for a non-cell-autonomous, neuron-driven myelin defect;
  `CLAIM 026/DL-MECH-018` carries the cellular interactome, but not the neural transfer.
  Expression in OPCs does not demonstrate cell autonomy and does not contradict the genetics
  condizionale successiva.
- **Q230P:** the review counts eight cases in six families but declares the mechanism of the
  most missense variants. Recurrence authorises neither catalytic loss nor
  misfolding unknown; the record remains subordinate to the primary functional data already present in the graph.
- **Esperimento discriminante:** in an isogenic neural WWOX-loss/rescue model, measure
  in parallel SEC23IP/SCAMP3/VOPP1 trafficking, lipidomics of the oligodendroglial line and
  maturation/myelin; a normalisation of myelin without normalisation of the first two
  falsifies the proposed mediation.
- **Explicit debt:** read PMID 24871327 (`FT-039`) and PMID 31340538 (`FT-040`) before
  use the bridge as a premise; PMID 30290271 and 30619736 remain `FT-008` and, respectively,
  `FT-038`. **Belief:** high that the bridge is a well-motivated question; low that the pathway
  a mediator has already been identified.
- **Interconnections:** `CLAIM 003` · `CLAIM 004` · `CLAIM 005` · `CLAIM 026` ·
  `DL-MECH-010` · `DL-MECH-012` · `DL-MECH-018` · `DL-MECH-031` · `FT-039` · `FT-040`.

---

### DL-MECH-071 — The *lde* rat separates neuronal number from neurite/myelin maturation, but does not demonstrate prenatality, glial autonomy or reversibility

- **Status:** open · **Tag:** `DATO` (fenotipo PND5–21) + `INFERENZA` (dissociazione
  abundance/maturation) + `CORREZIONE` (limits of the previous state) · **Fonte:** Tochigi
  et al. 2019, PMID 31340538 / PMCID PMC6678113 / DOI 10.3390/ijms20143596; testo, sei
  figures and 56 references read in full on 2026-08-06, receipt
  `FTR-20260806-31340538-01`; dossier `research/fulltext_dossiers/PMID31340538.md`.
- **DATO:** between PND5 and PND21 the `lde/lde` shows no differences detected in NeuN count,
  NeuN-WB o spessore corticale, ma mostra MAP2/processi neuritici ridotti, MBP/CNP ridotti e
  fewer mature APC/CC1 oligodendrocytes at PND15–21. Cortical GFAP/Iba1 are reduced, not
  attivati.
- **Correction of perimeter:** “intact neurons” in `DL-MECH-027` means only
  **preserved measured NeuN abundance and thickness**; neurites, connectivity and physiology are not
  intact. “The substrate is salvageable” remains `IPOTESI`: no rescue or reversibility is
  tested. The paper does not count OPC (`NG2/PDGFRA/Olig2`) and therefore does not demonstrate arrest of
  maturation. It does not separate an autonomous oligodendrocytic effect from systemic disease or
  segnalazione assone–glia.
- **Temporal correction:** all new experiments are PND5–21. This study supports
  **early postnatal** cortical/myelin maturation, it is not by itself a prenatal datum nor
  a migration/cortical layering proof. `CLAIM 014/015` depend for prenatality
  from the other studies of the convergence.
- **Glial tension:** the authors declare the contrast with PMID 30290271: reduction
  GFAP/Iba1 in the rat cortex versus astro/microglial activation in the hippocampus of the
  KO mouse. The glial direction is region/model/stage-dependent until a
  comparative design resolves it; do not use either sign as universal.
- **Genotype:** the exon 9 deletion `c.1190_1202del/p.Leu371Thrfs*53` makes the rat a
  useful comparator for the exon-9/null side of the reference genotype, not a model of
  correctable splicing and not a model of Q230P. The mutant band is observed; instability
  and absence of function are interpretations not measured here.
- **Quality:** males only, at least `n=3+3` per age/experiment, many t-tests without correction
  for multiplicity, no blinding/randomisation/power declared, reduced litter size for
  survival. Large and convergent effects between IHC/WB support the phenotype; precision and
  cell-line causality remain limited.
- **Esperimento discriminante:** confronto isogenico/condizionale con conta OPC, lineage
  tracing, g-ratio/EM and conduction function, plus neuronal versus oligodendroglial rescue.
  The outcome separates systemic delay, axon–glia signal and autonomous glial defect.
- **Debt:** `FT-041` (PMID 17803050, original rat phenotype) and `FT-042` (PMID
  19500159, causal mapping/epilepsy) before using seizure penetrance or causality
  genetics as data read. **Interconnections:** `DL-MECH-026` · `DL-MECH-027` ·
  `DL-MECH-031` · `CLAIM 014` · `CLAIM 015` · `CLAIM 032` · `FT-041` · `FT-042`.
### DL-MECH-072 — The murine KO defines pan-hippocampal PV vulnerability and regional NPY, with glial reactivity, but does not measure GABA, E/I, interneuron death or inflammation→seizure causality
- **Status:** open · **Tag epistemico:** `DATO` + `INFERENZA`. Le etichette
  `CORREZIONE`, `TENSION` and `UNRESOLVED` below are diagnostic functions of the ledger, not
  additional epistemic levels and must not migrate as canonical states.
- **Fonte:** Hussain et al. 2019, *Neurobiology of Disease* — PMID **30290271**,
  PMCID **PMC7104842**, DOI `10.1016/j.nbd.2018.09.026`; full text, sei figure,
  Table 1, both supplements and 90 references read in full; receipt
  `FTR-20260806-30290271-01`.
- **DATO — PV:** in the systemic KO at two weeks the stereological PV+ counts are lower
  in DG (`p<.005`), CA1 (`p<.05`) and whole hippocampus (−44%, `p<.005`); CA3 does not reach
  significance. `n=7/gruppo`.
- **DATO — NPY:** 30% reduction only in DG (`p<.05`); CA1, CA3 and whole hippocampus
  are not significant. `n=6/gruppo`. The authors' textual synthesis is broader than the
  pannelli quantitativi.
- **CORRECTION — marker ≠ cell loss:** PV+/NPY+ are counts of cells positive for the
  marker. Without a pan-GABA lineage, fate mapping, apoptosis or birthdating they do not distinguish
  death from marker downregulation, change of fate or maturational delay.
- **DATO — glia:** area fraction IBA1 e GFAP aumentata in CA1/CA3/ippocampo intero, DG
  marginal; the IBA1 morphology is compatible with reactivity. Area fraction is not the number of
  cells and does not separate hypertrophy from hyperplasia. Only `Il6`, not `Tnf-a`, is significant
  (`n=4/gruppo`). [CORRECTED 2026-10-30, `BATCH_20261019_031`, `CC-20261030-INTEGRATOR-IT9-BATCH-01`: `Il6` and `Tnf-a` transcripts are both more than 1.5-fold up by qPCR (p below 0.05, n=4 per group) in the paper's Results 3.3, re-read in full text by the IT9 P1 verifier (`research/locator_audits/2026-10-30_it9_p1_verifier.md`, finding H1); the sentence above is the earlier registry reading and is superseded; no read receipt is recorded for that re-read.]
- **TENSION:** PMID 31340538 measures in the *lde* rat a cortical reduction of GFAP/Iba1,
  opposite sign to this murine hippocampus. Region, species, age, model and disease stage
  remain competing explanations; “WWOX loss causes gliosis” is not a universal direction.
- **CORRECTION — GABA/E-I:** the Western shows less GAD65/67 (`n=5/gruppo`), not GABA,
  synthesis flux, release, chloride gradient, synaptic currents or E/I ratio. The
  deficit inibitorio funzionale va attribuito al diverso studio elettrofisiologico, non
  retroproiettato qui.
- **DATO — RNA-seq:** neurosfere ippocampali neonatali coltivate, KO `n=2` versus WT `n=3`;
  283 DEGs (184 up, 99 down), with individual transcripts in both directions: `Kcna2`, `Grm3`,
  `Grin2b`, `Arx`, `Atp1a2`, `Grin2c` and `Wwox` down; `Gabbr2`, `Gabra2`, `Calb2` and `Htr3a`
  up. With this `n`, the dataset establishes neither the authors' “epilepsy” programme nor
  a coherent “mixed” counter-programme. The IPA categories are annotation/enrichment, not
  causal validation; the complete qPCR validation in the neurospheres is `data not shown`. In
  in vivo only `Grin2c`, `Grm3` and `Kcna2` are shown as concordant (`n=4/gruppo`).
- **UNRESOLVED — causality:** no EEG, seizures, behaviour, rescue or conditional KO.
  The authors themselves declare unresolved whether inflammation is cause or consequence.
  `PREMISE IMPORTATA`: epileptogenesis and death at about three weeks are attributed in the
  paper a Ludes-Meyers 2009 (PMID 19936220) e Mallaret 2014, non rimisurate qui. Finché
  `FT-043` is not read, previous seizures/terminal disease remain plausible confounders,
  not a verified basis for a canonical rejection.
- **Transfer:** T2 for vulnerability conserved from biallelic loss of WWOX; low for
  Q230P functional residue, splice-acceptor allele and pharmacological strategy. The paper does not
  tests drugs and does not authorise a clinical rule “strong GABAergic load = caution”.
- **Esperimento discriminante:** KO neuronale/interneurone-condizionale e time course prima e
  after onset, with pan-GABA + PV/NPY lineage, apoptosis, measured GABA, patch clamp/EEG and
  glial quantification by number/morphology; timed rescue of Wwox to separate
  primary defect from consequence of seizures/disease.
- **Impact on the graph:** `PAPER 006`/`LIT-006` vanno normalizzati con PMID/PMCID/DOI e uniti
  append-only to the duplicate `CORPUS-STUB-085`; `CLAIM 005` and the GABA meta must preserve
  pan-hippocampal PV versus DG-specific NPY and be stripped of the pharmacological inference
  not supported. Isolated corrections in
  `staging/commit_candidate_20260806_30290271.md`, awaiting `BATCH_COMMIT`.
- **Multi-hop:** all 90 enumerated references; 20 WWOX-/model-/disease-direct. PMID
  **19936220**, primary for the generation of the model, has no receipt and is now `FT-043`.
  PMID **19500159** remains `FT-042`. PMID **17470496** is only pre-gene SCAR lineage, already
  documented elsewhere and not load-bearing for the endpoints of this study.
- **RESOLVED 2026-08-06 (partial):** `FT-043` was read in full
  (`FTR-20260806-19936220-01`). The imported premise splits in two: **early death**
  is measured first-hand in PMID 19936220; **epileptogenesis is not measured there in any
  form**. See `DL-MECH-073`. Causality remains `UNRESOLVED`, but the systemic confounder
  is now quantified rather than plausible: see `DL-MECH-074`.
- 🔵 **NOTE 2026-10-30 (`BATCH_20261019_031`, `CC-20261030-INTEGRATOR-IT9-BATCH-01`; EXPLORATORY; NOT WWOX EVIDENCE; non-canonical note; Status, ranking and reopening condition unchanged; no claim promoted and no support added)** IT9 P4b-b and P4c-d (`drug_repurposing/qualification_it9_p4b_b_20261030`, `qualification_it9_p4c_d_20261030`) qualified seed-engine proposals on the cytokine (Q5) and GABAergic (Q4) seeds. DROP: fosfestrol (the active species is not ER-beta-selective), implitapide (P4HB is the PDI subunit of the MTP complex, a complex-member credit), curcumin, dimethyl fumarate (the chain joins two different E3 ligases through shared complex members), ceralasertib (ATR hypofunction causes a microcephaly syndrome). KEEP-AS-PROPOSAL as mechanism experiments only: belnacasan (gated, low priority: the edge is protein cleavage and the seed a transcript), apabetalone (conditional: class evidence in microglia, not shown for the compound; the human organoid has no microglia). INCONCLUSIVE: JTE-151 (no ChEMBL activity rows; RORC not detected in human brain cell types), infigratinib, gamcemetinib (leaning DROP). No outcome shows a compound inactive in a WWOX system.

### DL-MECH-073 — The "epileptogenesis" chain of the murine KO does not end in a mouse: it passes through PMID 19936220 and lands in the *lde* rat
- **Status:** open · **Tag epistemico:** `DATO` (absence of measurement, verified) +
  attribution `CORREZIONE`. `CORREZIONE` is a diagnostic function of the ledger, not a
  canonical state.
- **Fonte:** Ludes-Meyers et al. 2009, *PLoS ONE* 4:e7775 — PMID **19936220**,
  PMCID **PMC2777388**, DOI `10.1371/journal.pone.0007775`; full text JATS, sei figure
  inspected as images, three tables and 28 references read in full; receipt
  `FTR-20260806-19936220-01`, manifest with 23 verified verbatim locators.
- 🔴 **DATO — absence of measurement:** PMID 19936220 contains no EEG, seizure observation,
  test comportamentale, istologia cerebrale o esame neurologico. L'**unica** misura cerebrale
  of the whole paper is the brain weight in Table 2. The words *seizure* and *epilepsy*
  appear in the body only once each, within a single Discussion sentence that
  cites a **rat** (reference 26 = PMID 19500159). The strings `EEG`, `hippocamp`, `GABA`,
  `convuls` and `behav` do not appear at all. Verified with a mechanical audit **after** the
  reading, not in place of it.
- **DATO — the other half holds:** early mortality is first-hand and quantified: 43%
  (15/35) dead at 72 h, 77% by day 17, none beyond weaning; Figure 3B
  shows a growth **arrest** (plateau at ~4 g from day 10 to 17), not a
  rallentamento.
- 🔴 **CORRECTION — undeclared double jump:** the allele of the *lde* rat is a deletion
  of 13 bp in exon 9 → C-terminal frameshift (371–424aa), **not a null**, and the seizures
  cited are **audiogenic**. Transferring them to a null murine KO crosses species *and* class
  allelic without either of the two transitions ever having been written.
- 🔴 **CORRECTION — different Cre driver:** PMID 19936220 usa **EIIA-Cre** (Jackson 003724),
  PMID 30290271 uses **BK5-Cre**. They share the floxed allele, not the knockout. PMID 19936220
  is the primary for the **allele**, only partially for the **model**.
- 🔴 **PREMISE: DEFAULT_FROM_TEXTBOOK — ablation in the brain never shown.** The Western
  (Fig. 2C, tissue identity visible only in the raster) covers **kidney, lung and spleen**;
  the IHC (Fig. 6) covers only the kidney. No brain lysate, at any point in the paper.
  "A zygotic Cre deletes everywhere" is an expectation, not a measurement — and it is exactly the kind of
  a premise too obvious to be written that this system forces one to name.
- **Impact on the graph:** five surfaces repeat the same sentence and must be **split**, not
  deleted: `CLAIM 005` (evidence boundary), changelog `WM_v4.0`, dossier PMID 30290271,
  session evaluation 2026-08-06, and `DL-MECH-072` above. Early death → confirmed first-
  hand; epileptogenesis → not in this paper.
- **Debt:** `FT-042` (PMID 19500159) and `FT-041` (PMID 17803050) move from "primaries of the
  rat model" to **effective terminal of a premise now attributed to a murine paper**.
  No new debt opened: 22 of the 28 references are already in the structured state and the
  two that matter were already queued.
- **Esperimento discriminante:** none is needed for this correction — it is a question of
  attribuzione, risolvibile solo leggendo `FT-042`/`FT-041`. **Interconnessioni:**
  `DL-MECH-072` · `DL-MECH-074` · `CLAIM 005` · `FT-041` · `FT-042` · `FT-043`.

### DL-MECH-074 — The systemic Wwox null at 2–3 weeks is a metabolically decompensated animal: the confounder is not plausible, it is measured
- **Status:** open · **Tag epistemico:** `DATO` (the measurements) + `INFERENZA` (the scope as
  confondente).
- **Fonte:** PMID **19936220**, Table 2, Table 3 e Figure 4/6; receipt
  `FTR-20260806-19936220-01`.
- **DATO — systemic metabolic crisis at P18:** glucosio 143.5 vs 250.6 mg/dL (`p=0.000131`);
  bicarbonato totale 14.50±3.5 vs 21.67 mEq/L (`p=0.006227`); BUN 37.25 vs 17.67 mg/dL
  (`p=0.01086`); calcium 10.18 vs 11.13 mg/dL (`p=0.000385`); WBC 4.2 vs 9.45 ×10³/µL
  (`n=2/gruppo`, not tested); 3% nucleated erythrocytes in 1 KO of 2. Plus splenic atrophy
  (0.21% vs 0.53% of body weight, `p=0.0015`) with hypocellularity of the red pulp and
  thinned thymic cortex.
- **INFERENZA — why it matters beyond this paper:** hypoglycaemia and metabolic acidosis alter
  by themselves the expression of interneuron markers, glial reactivity and seizure threshold.
  Any hippocampal phenotype measured in a **systemic** null at 2–3 weeks is measured
  in an animal that is simultaneously hypoglycaemic, acidotic, uraemic and anaemic. This does not
  refutes those phenotypes: it makes it **impossible by design** to separate cell-autonomous
  neuronal loss of Wwox from secondary metabolic damage. It is exactly the gap that
  the conditional allele generated in this paper was built to close.
- 🔴 **CORRECTION — brain weight read backwards:** Table 2 gives absolute 0.390 → 0.356 g
  (−8.7%) and relative 5.0% → **8.5%** of body weight (`p=0.0003`). The significance is on the
  **relative** and is driven by the collapsed denominator. It is **brain sparing** in cachexia, not
  brain growth. Importing "increased brain weight in KO mice" without the ratio inverts
  the biology.
- **DATO — the authors' hypothesis, and what became of it:** the paper proposes tubular acidosis
  renal as cause of death (`we hypothesize`, `we speculate`), supported by the expression
  of Wwox in the distal convoluted tubules (Fig. 6). Field density measured 2026-08-06: the query
  `WWOX AND ("metabolic acidosis" OR "renal tubular acidosis")` restituisce **esattamente un
  record — this paper**. `WWOX AND hematopoiesis` → 3 (one is this); `WWOX AND "bone
  mineralization"` → 1 (questo). `WWOX AND osteosarcoma` → 28. In seventeen years none,
  authors included, has tested the mechanism that the paper proposes for the lethality.
- **TENSION — osteosarcoma, explicit and unresolved conflict:** 9 KO per necroscopia completa,
  raggi X, istopatologia multiorgano e microCT → **zero** lesioni neoplastiche. Aqeilan 2007
  (PMID 17360458) riporta 4/13 (31%) con lesioni periostali compatibili con osteosarcoma.
  Second conflict: higher osteoclastic activity in Aqeilan **without quantification**,
  no difference here **with** quantification. The authors close with *"The reason(s) for
  the discrepancies between studies remain to be determined."* → `conflicting evidence`, non
  resolved biology.
- **Esperimento discriminante:** delezione condizionale ristretta al sistema nervoso con
  the `Wwox^flox` allele already validated here, with blood chemistry measured in parallel, for
  separate cell-autonomous neuronal Wwox from systemic acidosis/hypoglycaemia. The reagent exists
  since 2009 and, given the densities above, is largely unused in this direction.
- **Interconnections:** `DL-MECH-072` · `DL-MECH-073` · `CLAIM 005` · `FT-043`.

### DL-MECH-075 — The chain does not end in absence of proof: it ends in contrary proof. The terminal source declares that Wwox-null mice do NOT have epilepsy
- **Status:** open · **Tag epistemico:** `DATO` (as an account of the literature given by the
  terminal) + `CORREZIONE` of attribution.
- **Fonte:** Suzuki et al. 2009, *Genes Brain Behav* 8:650–660 — PMID **19500159**, DOI
  `10.1111/j.1601-183X.2009.00502.x`, no PMCID; eleven pages, eight figures, two tables and
  referenze lette integralmente; receipt `FTR-20260806-19500159-01`, manifest con 30 locator
  verified. Full text obtained by the operator through an institutional route after the refusal of eight
  tier automatici.
- 🔴 **DATO — the terminal states the opposite of the premise, four times:** *"Although
  neither epileptic seizures nor abnormal behavior has been reported in Wwox KO (knockout)
  mice"* (Introduzione); *"neither abnormal behavior nor impaired motor skill was observed in
  the Wwox KO mice … lde/lde rats show ataxic gait and spontaneous epileptic seizures"*
  (Discussion); *"the reason for no detection of spontaneous epilepsy in the KO mice is
  unknown … the KO mice may die before they experience epileptic seizure"* (Discussion); and
  **Table 2**, where the *Epilepsy* row is filled **only** for `lde/lde` and is empty for
  entrambi i modelli murini.
- **Complete chain, now closed:** PMID 30290271 *"this model develops epileptogenesis"* →
  cites PMID 19936220, which **does not measure it** → cites PMID 19500159, which **denies it for the mouse**.
  Two citation jumps turned an explicit negative about a **rat** into
  a positive assertion about a **mouse**.
- **DATO — the rat phenotype is instead solid:** 19/20 (95%) with at least one seizure
  audiogenic on three trials; 30/50 (60%) spontaneous seizures in the backcross progeny; 0/14 in
  normal controls; latency that shortens 56±24 → 36±4 → 25±3 s (kindling-like
  progression); interictal spikes ~10 Hz in **all** unstimulated mutants, occipital >
  frontal, absent in normals (`n=5`); extracellular vacuoles in the hippocampus of 9/9 affected
  and in the amygdala of 6, versus 0/10 normal.
- 🔴 **Restriction visible only in the figure:** the legend of Fig. 6 specifies *"21- to
  33-day-old lde/lde **females**"*. The 95% headline is a **female-only** cohort. Neither the
  Results né l'abstract lo dicono.
- 🔴 **Legend of Fig. 1 wrong:** the title assigns normal to (a, b) and affected to
  (c, d); the image shows a and c clean, b and d vacuolated. Whoever reads the legend without
  looking at the image inverts which hippocampus is diseased. It is exactly the class of defect for
  which the coverage value `captions_only` exists.
- **CORRECTION — allelic class, specified:** I had recorded from PMID 19936220 that the allele
  of the rat is "a C-terminal frameshift, **not a null**". Faithful to the description of
  Ludes-Meyers, but incomplete. Here it is measured: **normal** mRNA (Fig. 4), protein **absent**
  — neither 47 nor 42 kDa in `lde/lde` testis and hippocampus (Fig. 5) — with the control that makes
  the conclusion admissible: *"The Wwox epitope bound by the anti-Wwox antibody used in this
  study did not contain the region altered by the lde mutation"*. Verbatim from the authors: *"the
  13-bp deletion in exon 9 of the Wwox gene is a **functional null mutation**"*.
  **Correct formulation:** strutturalmente frameshift C-terminale, funzionalmente null a
  protein level in the two tissues assayed. The two halves travel together.
- 🔴 **PREMISE: DEFAULT_FROM_TEXTBOOK in the terminal itself:** *"may lead to the aberrant
  conformation of them, **as degenerated by ubiquitin proteasome system**"*. No assay of
  turnover, no inhibitor, no determination of pathway in the whole paper. It is the same
  default "misfolded → proteasome" that the case of 2026-07-12 has already falsified for another
  WWOX allele, where turnover went through a lysosomal HSC70-associated pathway and did not
  respond to MG-132. **`REVIVAL_TRIGGER`:** a cycloheximide chase plus inhibitors
  proteasomal versus lysosomal/CMA on the lde protein settles the question.
- **DATO — survival difference:** Table 2 gives 2–3 weeks for the murine KO against
  **3–12 weeks** for `lde/lde`. It is the material basis of the authors' explanation — the
  mice could die before being able to convulse — **testable and never tested in
  seventeen years**.
- **Field density:** `Wwox AND audiogenic` → **2 records**; `Wwox AND "lethal dwarfism"` →
  **2**. In both cases the pair is this paper and `FT-041`, from the same laboratory,
  **never independently replicated**. Note in favour: the laboratory is not a WWOX group (43
  records, 2 on Wwox) and the epileptic phenotype was observed **before** the gene was known,
  so it cannot be a WWOX-motivated group finding a WWOX-shaped result.
- **Esperimento discriminante:** longitudinal EEG in Wwox-null mice **before** death,
  with audiogenic stimulation, to distinguish "the mouse does not convulse" from "the mouse dies
  before convulsing". The conditional reagent of PMID 19936220 moreover makes it possible to
  prolong survival by deleting only in the nervous system.
- **Interconnections:** `DL-MECH-072` · `DL-MECH-073` · `DL-MECH-076` · `CLAIM 005` ·
  `FT-041` · `FT-042` · `FT-043`.
- 🔵 **Append-only correction, 2026-09-27 (Scientist, wave-2 `m002`, Mirror of `BATCH_20260927_002`, follow-up 2):** the title *«The terminal declares that Wwox-null mice do NOT have epilepsy»* remains true **as an account of what PMID 19500159 writes**, but not as the state of the murine literature: that terminal is a survey of murine papers none of which recorded seizures. Mallaret 2014 (PMID 24369382, [[paper_registry_current#PAPER 042]], `FTR-20260913-24369382-01`) reports first-hand, in the constitutive null of the same Aldaz line, spontaneous seizures at ∼2 weeks and audiogenic seizures (*«three of eight»* at 16 days; the four survivors at 20 days according to the Results, three according to the Fig. 4 legend), against 0/8 wild type; behavioural, not scored, without EEG. The **survival difference** above (*«2–3 weeks for the murine KO»*, from Table 2 of the terminal) is superseded: Mallaret writes *«a short lifespan of only 3 to 4 weeks maximum»* and his mice convulse **within** that lifespan, so *«the mice might die before being able to convulse … never tested»* no longer holds. **The discriminating experiment** is superseded in its audiogenic half — audiogenic stimulation of the mouse has been done and the mouse convulses; only the **electrographic** half remains open (no EEG of a murine audiogenic seizure) and the **kindling-like progression**, documented only in the rat. **Unchanged:** the rat phenotype, the allelic class `lde`, the proteasomal default, and the prohibition on asserting **epileptogenesis** as a measured process ([[claim_registry_current#CLAIM 005]]). Canonical: [[claim_registry_current#CLAIM 037]] (WM_v6.0); linked rejection: `DIS-011` (re-audit 2026-09-27).

### DL-MECH-076 — "Clearly excluded": the exclusion of a systemic metabolic cause in the rat rests on an unread source whose abstract partly contradicts it
- **Status:** open · **Tag epistemico:** contested `INFERENZA`. **Not resolvable without
  `FT-041`.**
- **Fonti:** PMID **19500159** (read, `FTR-20260806-19500159-01`) and PMID **17803050**
  (`FT-041`, **NOT read** — on 2026-08-06 the operator provided **only the abstract**).
- **The context:** on 2026-08-06 `DL-MECH-074` established, from PMID 19936220, that the null
  systemic **murine** at P18 is metabolically decompensated — hypoglycaemia, acidosis, uraemia,
  hypocalcaemia, leucopenia, anaemia — a measured confounder for any brain phenotype
  in quella finestra.
- **The rat claim:** PMID 19500159 seems to dissociate the axis: *"By contrast,
  28-day-old lde/lde rats had normal levels of these constituents"* e, in modo decisivo,
  *"**Normal levels of serum constituents clearly excluded the possibility** that these
  abnormal excitabilities are resulted from a systemic metabolic disorder"*. Se reggesse, i
  two rodents would form a clean natural dissociation: **seizures without metabolic crisis**
  (rat) versus **metabolic crisis without seizures** (mouse).
- 🔴 **The tension:** the whole statement is cited to `FT-041`, unread. Its abstract
  reports that the mutant rats *"had significantly increased concentrations of plasma **urea
  nitrogen, creatinine, and inorganic phosphate**"*. They are not normal serum constituents: it is
  a **signature of renal impairment** — the same one measured in the null mouse (BUN 37.25 vs
  17.67 mg/dL) and the same one that Ludes-Meyers 2009 explicitly noted as *consistent among the
  due specie*.
- **Necessary precision:** the two statements are not strictly contradictory —
  the 2009 list is proteins/glucose/cholesterol/electrolytes/calcium, while the abnormalities of the
  2007 are BUN/creatinine/phosphate. **But "clearly excluded" does a job that its own
  source does not authorise.** A rat with elevated urea and creatinine has a systemic derangement;
  whether it suffices to drive hyperexcitability is an open question, not excluded.
- **Convergence that strengthens the renal signal:** renal signature in the mouse (`DL-MECH-074`,
  measured), in the rat (abstract of `FT-041`), and noted as conserved by Ludes-Meyers. The
  query `WWOX AND ("metabolic acidosis" OR "renal tubular acidosis")` restituisce **un solo
  record** and nobody has ever tested the hypothesis. The kidney keeps appearing and nobody
  guarda.
- **An abstract is not a reading.** This entry records the tension, does not resolve it, and does not
  cancel the debt of `FT-041`.
- **Discriminating experiment / action:** obtain `FT-041` and read its table of
  blood chemistry. It is the single action with the highest value/cost ratio available today.
- **Interconnections:** `DL-MECH-073` · `DL-MECH-074` · `DL-MECH-075` · `FT-041` · `FT-042`.
- **RESOLVED 2026-08-06:** `FT-041` read in full (`FTR-20260806-17803050-01`). Verdict
  divided: the **specific contrast** with the mouse is confirmed (glucose, calcium, electrolytes
  normal in the rat), but **"clearly excluded" is oversized** — BUN ~3.2–3.5× and
  creatinine significantly increased. See `DL-MECH-077`. And a second claim of
  `FT-042` is **refuted by its own source**: see `DL-MECH-078`.

### DL-MECH-077 — The rat is uraemic without being hypoglycaemic: the confounder is not excluded, it is displaced — and the authors offer an explanation that nobody has ever tested
- **Status:** open · **Tag epistemico:** `DATO` (le misure) + `IPOTESI` (le due spiegazioni
  competing).
- **Fonte:** Suzuki, Takenaka, Suzuki 2007, *Comparative Medicine* 57(4):360–369 — PMID
  **17803050**, **no DOI, no PMCID**; ten pages, six figures, three tables and 35
  referenze lette integralmente; receipt `FTR-20260806-17803050-01`, manifest con 32 locator
  verified. Full text obtained by the operator after the refusal of every aggregator.
- **DATO — Table 2, `n=4` normal and `5` mutants per sex:** BUN 12.6 → **40.3** mg/ml (♀,
  `P<0.05`) and 10.1 → **35.6** (♂, `P<0.01`); creatinine 0.48 → **0.64** (♀, `P<0.01`) and 0.45 →
  **0.58** (♂, `P<0.01`); inorganic phosphate significant only in females. **Glucose,
  calcium, Na⁺, K⁺, Cl⁻ and triglycerides: all not significant.**
- **VERDICT on the tension of `DL-MECH-076`, split:** the **specific contrast** that
  `FT-042` trace with the mouse is **confirmed** — the rat has no hypoglycaemia, hypocalcaemia nor
  electrolyte imbalance, which are instead the profile of the murine null. But the sentence
  *"**Normal levels of serum constituents** clearly excluded the possibility that these
  abnormal excitabilities are resulted from a systemic metabolic disorder"* is **false as a
  general claim**: tripled BUN and elevated creatinine are not normal levels. The rat
  is **uraemic without being hypoglycaemic**. The systemic confounder is not excluded: it is of a nature
  different from that of the mouse.
- 🔴 **COMPETING IPOTESI NEVER TESTED — the discovery that this reading brings:** the authors
  scrivono *"Alternatively, the increases in plasma BUN and CRE may be related to the
  **increased production** of these compounds"* e *"the production of urea-nitrogen and
  creatinine may be increased due to **hypercatabolism and muscle disruption**"*, with
  named precedent: the **SER** strain has elevated BUN together with growth retardation and motor
  seizures. **This competes directly with the renal tubular acidosis hypothesis that PMID
  19936220 built for the mouse on the same marker** — and that paper never
  considerata. Un animale con convulsioni tonico-cloniche ripetute, gravemente cachettico e
  ataxic has an obvious non-renal route to high urea and creatinine.
- **DATO — the three negatives that complicate the renal reading:** *"we could not find any
  pathologic alteration in their kidneys"*; *"urostick tests and blood examinations did not
  identify any manifestations of proteinuria and anemia"*; and the authors' caution *"if
  renal excretive function is reduced in the mutant rats, the degree of dysfunction may not be
  severe"*. To be compared with the mouse, where PMID 19936220 instead found anaemia (3% NRBC in 1 of 2).
- **Field density 2026-08-06:** `WWOX AND ("blood urea nitrogen" OR creatinine)` → **1**
  records. `WWOX AND (hypercatabolism OR "muscle disruption")` → **0**. The elevated BUN is now
  documented first-hand in **three** places — null mouse, this rat, and the cross
  citation between the two — with **three different implicit explanations and zero follow-up**.
- **Esperimento discriminante:** the authors name it and explain why they did not do it —
  renal clearance test, impracticable because dwarfism and lethality make it difficult to
  collect urine. In the mouse, creatine kinase and muscle mass would be needed in parallel to
  separare le due vie.
- **Interconnections:** `DL-MECH-074` · `DL-MECH-076` · `DL-MECH-078` · `FT-041` · `FT-042`.

### DL-MECH-078 — An abstract that overstates its own body, and the citation that leaned on it: *lde* dwarfism is NOT explained by GH
- **Status:** open · **Tag epistemico:** `CORREZIONE` of attribution on a negative `DATO`.
- **Fonti:** PMID **17803050** (read) and PMID **19500159** (read, `FTR-20260806-19500159-01`).
- 🔴 **The chain, third instance in one day:** PMID 19500159 writes *"The cause of severe
  dwarfism with retarded bone growth in lde/lde rats may be related, at least in part, to
  **lower levels of pituitary growth hormone** (Suzuki et al. 2007)"*. Ma PMID 17803050 —
  the cited source — says the opposite in the body: *"although the plasma GH level was slightly
  lower in mutant than in normal rats, **the difference was not significant**"*, and concludes
  *"suggesting that the severe type of dwarfism observed in lde/lde rats **cannot be explained
  solely by low levels of plasma GH**"*. GH-positive cells are present and GH has weight
  normal molecular.
- 🔴 **Where the error comes from — and this is the point:** the **abstract** of PMID 17803050 writes *"as
  well as decreased concentrations of plasma growth hormone"*, **without qualification**,
  while the body declares it not significant. **The abstract overstates its own body**,
  and the 2009 paper cited the abstract's version. Verified mechanically: that
  sentence resolves on the *abstract* surface and not on the *body* of the artefact.
- **Why it matters for the method, not only for the fact:** on 2026-08-06 the operator supplied
  exactly that abstract and the session refused to treat it as a reading. Had it
  accepted it, **"reduced GH" would have entered the model as a datum, and it is not.** It is the
  cleanest possible demonstration of the rule *an abstract is not a reading*, and the third
  instance in one day of `IMPORTED_PREMISE_ATTRIBUTION_GATE` — the first in which the
  overstatement originates **inside the abstract of the source** rather than in the citing paper.
- **DATO — what remains unexplained:** *lde* dwarfism has no known cause. It is not GH, it is not
  GH receptor (the authors argue that a non-elevated plasma GH rules out the model
  Laron), and the doubled relative brain growth is declared GH-independent. Density of
  campo: `WWOX AND "growth hormone"` → **0** record.
- **DATO collateral — ataxia:** 95% of mutants, 0% of normals, and **non-cerebellar**
  (*"we did not detect any marked pathologic changes in the cerebella"*). It is the most
  penetrant phenotype of the whole *lde* model, more than seizures (34%), and the downstream literature does not
  porta affatto.
- **Interconnections:** `DL-MECH-075` · `DL-MECH-076` · `DL-MECH-077` · `FT-041` · `FT-042`.

### DL-METH-079 — A **title** that states the opposite of its own paper, and travels further than any other surface
- **Status:** open · **Tag epistemico:** `CORREZIONE` of attribution at the level of the **title**, not of the claim.
- **Fonte:** PMID **38182577** (Akkawi 2024, *Cell Death Dis*; read in full, `FTR-20260810-38182577-01`, strict manifest PASS 22 locators).
- 🔴 **The fact:** the published title is *"WWOX **promotes** osteosarcoma development via **upregulation** of Myc"*. Read literally it asserts that WWOX promotes the tumour and raises MYC. The paper demonstrates the opposite on **three** concordant surfaces: the body (*"depletion of WWOX results in Myc upregulation as an early event"*), the legend of its own Figure 6 (*"WWOX expression is inversely correlated with c-Myc in OS"*) and the **abstract**, which is correct and coherent. The intended reading is *"WWOX **[loss]** promotes…"*. The erratum PMID 38355659 corrects an author name and **does not touch the title**.
- 🔴 **Why it is a finding of method and not of biology:** the title is the artefact that travels farthest. It sits in PubMed, in the `NOT_EVIDENCE` TSV of the corpus, in citation lists, and **it was in the triage table handed over by the supplier session on 2026-08-10** as "WWOX promotes osteosarcoma via Myc". A model built by reading titles records **WWOX as an oncogene in bone** — that is, the inverse of its function. It is the concrete demonstration of **rule 4** (`grep`/keyword forbidden as an analysis method) and of why the abstract corpus is `NOT_EVIDENCE`: here not even the abstract is wrong, only the title is, and no amount of metadata triage could have noticed.
- **DATO — the direction, which is the right one:** WWOX↓ → MYC↑, measured in four independent ways in the paper (RNA-seq DKO vs SKO; qPCR; ChIP-Seq of MYC on promoters; and inverse WWOX/MYC correlation in human osteosarcoma TCGA TARGET GTEx, P<0.001). **Same direction** as PMID 29724996 in the liver, read the same day. **No cross-tissue conflict: WWOX suppresses MYC in both tissues.**
- 🔵 **Append-only rectification, 2026-09-28 (task `a1-residue-repairs`) — the cross-tissue generalisation must be carried with its condition, which is missing here.** The sentence above is **lacking its limit**: in the liver work (PMID 29724996) the concordance is **carcinogen-dependent**. Without DEN, **MYC carries no mark of significance and only JUN and FOS move** — locator on `main`: `fulltext_dossiers/PMID29724996.md:136` (*«And MYC, there, is not marked: **without carcinogen only JUN and FOS move**»*) and `deepdive_manifests/PMID29724996.json` `entries[31]` (snippet *«MYC ~1.05 -> ~1.78 with NO mark»*). 🔴 **Corrected formulation: the cross-tissue concordance holds for the DIRECTION and not for the CONDITION.** *«No cross-tissue conflict»* remains true of the direction; it is not demonstrated in carcinogen-free liver. The datum of this entry (osteosarcoma, four independent measurements) **does not change**; what changes is the perimeter of the transfer sentence. Provenance: the qualification was in a single record of the decision-A1 set (`git show 06ee25a2e80ee61c8c7fd888bfbb51b6fc09f1d9:disease-models/wwox/research/comparison_notes/2026-09-12_PMID29724996_comparison_REPAIRED.md` § R7) and **its successor V4 does not name it**, so it did not travel with the reading: it is exactly the class of residue that the census § 8 describes — a finding whose target was not a recovered artefact. **No other content of this entry is modified.**
- ⚠️ **Limit to carry with the datum:** the "restoration" of WWOX in Fig 6G is a **9× overexpression** that brings MYC to 0.4, that is *below* the SKO baseline; and the DKO/SKO protein gap is **1.4×** against **4.7×** of mRNA, not reconciled by the paper. The physiological level of WWOX was not tested.
- **REVIVAL_TRIGGER for the error class:** every time a session orders or cites a paper of the corpus **starting from the title**, that title must be considered unverified until the body is opened. A title is not an abstract and is not a reading.
- **Interconnections:** `DL-MECH-078` · `IMPORTED_PREMISE_ATTRIBUTION_GATE` · rule 4 in [[gold_is_in_the_details]].

### DL-THER-080 — Simvastatin→MCM7 in *Wwox/Trp53*-null osteosarcoma: a repurposing seed, with its limits attached
- **Status:** open · **Tag epistemico:** `IPOTESI` / repurposing seed. **Not** a therapeutic candidate.
- **Fonte:** PMID **38182577**, Figura 7 (ispezionata a 1975 px).
- **DATO in vivo:** simvastatin 60 mg/kg by gavage, 10 days, on tumours from injection of yBM DKO in NOD/SCID: size from ~0.42 to ~0.21 cm³ (`****`), weight from ~0.71 to ~0.55 g (`***`), MCM7 on IHC from ~0.43 to ~0.30 (`**`).
- ⚠️ **Three limits that the text does not carry, and that the panel does:**
  1. the stated selectivity is contradicted by the figure itself — the text writes *"did not affect control BM cells"*, but in Fig 7C the viability of control marrow falls from ~1.05 to ~0.73 at 40 µM: **reduced effect, not absent**;
  2. the treatment lowers **both MCM7 and c-Myc** (Fig 7B), so the experiment does not separate the two targets;
  3. the greater sensitivity of DKO compared with SKO (Fig 7E) is asserted **without any statistical test in the panel** and on two biological replicates per group.
- 🔴 **Why it does NOT enter BLOCK-1 today:** the target is MCM7 in bone; this paper contains no CNS rationale, no measurement of barrier penetration, no link to a WWOX-DEE genotype. Promoting it would require that the WWOX→MYC direction be established *in the brain* and that neuronal MYC be a target with a proximal readout — neither condition is met. 🔴 **Caution attached by `CC-20261019-SCIENTIST-A-LIPID-05` (source: PMID 42454491, a 2026 narrative review, read in full, WWOX absent):** statins are named there as sterol-biosynthesis-inhibiting medications, and the review states that after the blood-brain barrier forms the developing brain depends almost entirely on its own sterol synthesis and that cholesterol is needed for myelin growth. Any CNS-directed or paediatric reading of this seed therefore carries a developing-brain sterol question that the source (an osteosarcoma bone paper) never raises; it belongs in the BLOCK-1 screen if the seed is ever promoted. IPOTESI; the review's own epidemiological association rests on its authors' separate database study and is not evidence about statins in any WWOX setting. Not medical advice.
- **Interconnections:** `DL-METH-079` · PMID **29724996** (WWOX–proliferation axis, `c-Myc` suppressed in liver).

### DL-METH-081 — **Title surfaces get inverted, the science does not**: second consecutive occurrence, and now it is a class
- **Status:** open · **Epistemic tag:** `CORREZIONE` of attribution at the **surface** level, never of data.
- **Fonti:** PMID **38182577** (`DL-METH-079`) and PMID **38499540** (read, `FTR-20260810-38499540-01`), same laboratory, consecutive.
- 🔴 **The pattern:** in both papers the **body**, the section titles of the Results and — where it exists — the **graphical abstract** are correct and in agreement. What inverts is the surface that serves as the title:
  - `38182577`: the **article title** says *«WWOX promotes osteosarcoma development via upregulation of Myc»* while the paper shows that it is the **loss** of WWOX that raises MYC;
  - `38499540`: **three figure captions out of six**. Fig 2 says *«redirects the DSB repair to NHEJ»* and the panel shows 53BP1 (NHEJ) **falling** from ~0.123 to ~0.027 (`***`) and RAD51 (HDR) **rising** from ~0.008 to ~0.052 (`***`). Fig 4 and Fig 5 say *«Loss of WWOX…»* on **overexpression** experiments, with the panels labelled `EV` vs `WWOX OE` — and the caption of Fig 4 contradicts itself **eleven words later**, writing *«with EV (left) or WWOX OE (right)»*.
- 🔴 **Why it is a finding about the system and not about two papers:** an automatic curator that ingests **titles and captions before the body** — that is, the normal behaviour of an extractor — would record on these two works **the exact opposite of what they show**. It is the most concrete demonstration available of why the source-lock towards DisMech is needed, and of why **rule 4** forbids grep and keywords as an analysis method. No amount of metadata triage could have noticed it: here not even the abstracts are wrong.
- **DATO of 38499540, correct direction:** WWOX present → NHEJ; WWOX lost → NHEJ compromised and more HDR. Measured in vivo (Fig 2A/B) and in vitro (Fig 5E: 53BP1 rises in the OE, `****`).
- ⚠️ **Three limits that the text does not declare:** the SeeSaw reporter **does not see-saw** — HDR sits at 0.03–0.83% of events, so the null on HDR rests on a floor measurement and only NHEJ moves; the survival control arm (Fig 1B) carries **only two censoring marks** and no printed *n*; and the body states that DNA damage does not vary while Fig 5C prints `**` **twice** precisely in the line where the effects are largest.
- **REVIVAL_TRIGGER:** if a third paper from the same group shows the same inversion, it is no longer a class of editorial error but a production problem to report to the Foundation, which funds the laboratory.
- **Interconnections:** `DL-METH-079` · rule 4 in [[gold_is_in_the_details]] · export/source-lock spec.

### DL-METH-082 — **A pair is a contradiction only if the panel that falsifies it is the one the sentence cites**
- **Status:** open · **Epistemic tag:** `CORREZIONE` of method, applied retroactively to three manifests already validated.
- **Origine:** rule proposed by A and verified by the orchestrator in the XML; audit run on 2026-08-10 on all **14 pairs** `text_contradicted_by_panel` existing in the manifests of this session (`PMID29724996` 6, `PMID38182577` 4, `PMID38499540` 4).
- 🔴 **The rule:** a text↔panel pair asserts that *the paper contradicts itself*. That assertion holds only if the panel that falsifies is **the one the sentence itself cites**. If the reader chose another panel, the asymmetry reverses: it is not the sentence refuted by its own evidence, it is **other evidence that qualifies it** — a weaker relation, and one to be declared as such. Operationally: the target's snippet is **extended until it contains the author's citation**, so that the sentence→panel link becomes an assertion of the source and not of the reader; every panel entry carries a `cited_panel_check` that says whether the panel read is the one cited.
- **Audit outcome — 12 of 14 pass, 2 downgraded.** The two that do not pass are both in `38182577`, and it is the second time in two days that the supplement and then the audit correct my pairs on the same paper:
  - the sentence *«significant reduction in Myc levels upon WWOX restoration»* cites **Fig 6D**, I had used **Fig 6G**;
  - the sentence *«low expression of Myc and its targets in SKO yBM»* cites **Fig 6A, B**, I had used **Fig 6C**.
  Neither of the two was **re-pointed**: re-pointing would have made the pairs look sound and erased the misalignment, which is itself the finding. They were downgraded to `panel_qualifies_text` with pointer `qualifies`, a field coined in advance of the spec exactly like `panel_text_relation`.
- 🔴 **New finding that emerged from the audit — the citation of `38182577` points to a panel that does not contain the experiment.** The sentence reports the effect of **WWOX re-expression** on Myc and cites Fig 6D. Fig 6D, by **its own caption** (*«D mRNA levels of Myc target genes in DKO and SKO yBM cells»*) and by **its own pixels** (five graphs, only two categories on the x axis, `SKO-yBM` and `DKO-yBM`, no `EV`/`OE` lane), **contains no overexpression arm** — and its c-Myc goes in the direction **opposite** to the sentence, `~4,7×` **rising** in the double knockout (`****`). The only panel with a WWOX OE lane is **6G**, which the sentence does not cite. Third defective surface in the same article after the inverted title (`DL-METH-079`): **title, and now internal pointer**. The body, again, remains correct.
- ⚠️ **My error, declared:** on the sentence *«low expression of Myc… in SKO yBM»* my snippet stopped **before the author's comparator** — *«as compared to those in DKO cells»*. With the comparator removed, a **relative** sentence looks absolute, and the pair that rested on it was a construction of mine, not an error of the paper. It is the same form as the Iatan calibration flagged by the operator: **a citation that loses the qualifier becomes a different assertion.** The snippet now extends to the citation.
- **Sixth pair of `29724996`, kept but labelled weak:** *«it continued rising in Wwox ΔHep mice»* **cites no figure**; the citation `(Fig. 7a, b )` belongs to the previous sentence. The inheritance is declared on both members instead of remaining invisible. Weak and declared, not discarded.
- **REVIVAL_TRIGGER:** if the validator adopts `panel_qualifies_text`, the two downgraded pairs are to be re-read to establish whether the misalignment is a citation error of the author (`6D`: shown) or a choice of the reader (`6C`: yes).
- **Interconnections:** `DL-METH-079` · `DL-METH-081` · `PATTERN_ALREADY_SOLVED_GATE` — the invariant `surface: figure`/`article_text` and this `cited_panel_check` are the same discipline applied at two levels, and in both cases the second level was discovered **after** applying the first.

### DL-MECH-083 — **The K63 chain on WWOX-K274 stabilizes it: the default that had bitten us, measured in reverse on the gene itself**
- **Status:** open · **Epistemic tag:** `DATO` on the mechanism in tumour cells and MEF; `INFERENZA` for any transfer to a WWOX-DEE genotype.
- **Fonte:** PMID **25331887** (Abu-Odeh 2014, *PNAS*; read, `FTR-20260810-25331887-01`, manifest strict PASS 29 locators).
- 🔴 **The fact:** WWOX carries **K63-linked** polyubiquitination on lysine **K274**, mediated by the E3 ligase **ITCH**, and that chain **does not degrade it — it preserves it and moves it**. The `K274R` mutant has a **shorter half-life** than wild type and does not accumulate in the nucleus. Ubiquitination here is the signal of *entry into the nucleus* and of *stabilisation*, not of destruction.
- 🔴 **Why it is a finding for the system and not only for the paper:** the `DEFAULTS THAT BIT US` table of the dismissal ledger opens with *polyUb → proteasome*, the default that on 2026-07-12 had produced a false negative. Here the same default is measured in reverse **on the protein we are dealing with**, not on an analogous substrate. **Re-audit rule:** every rejection that rests on «it is ubiquitinated, therefore it is degraded» must be reviewed against this datum — and in particular any reasoning about turnover, stabilisation or rescue of a WWOX allele must start from the fact that at least one of its chains does the opposite.
- ⚠️ **Limits attached to the datum, all from the panel and not from the text:** in Fig 6A the **input** of `K274R` is much weaker than wild type, so the pull-down compares an abundant bait with a scarce one and «lacked ubiquitination» cannot be separated from «there was less of it» — and the paper itself declares `K274R` less stable, which **worsens** the confounding instead of explaining it. The K63-versus-K48 discrimination lives in **Fig S6C**, and the supplementary is **unrecoverable** (`FT-053`). The identification of K274 and of ITCH **is not a result of this paper**: it is imported from ref. 3 (Abu-Odeh 2014 *JBC*), not read and queued — `IMPORTED_PREMISE_ATTRIBUTION_GATE`.
- **PREMISE_TAG:** `PREMISE: DATO` for the direction (shorter half-life without the lysine); `PREMISE: INFERENZA` for the role of K274 as the main acceptor, which is measured with a declared input confound.
- **REVIVAL_TRIGGER:** if the supplementary or ref. 3 become readable, re-verify S6C and the ITCH→K274 mapping and promote or downgrade accordingly.
- **Interconnections:** `DEFAULTS THAT BIT US` in [[dismissal_ledger_current]] · `DL-METH-084` · [[epistemic_discipline]].

#### 🔴 CALIBRATION 2026-08-10 — this entry was written as if it were new, and the model already knew more than it did
Having opened ref. 3 (`PMID 24550385`, `FT-054`), three things emerged that rewrite the entry above. Recorded here instead of rewriting it, because the difference between what I had concluded and what the model already contained is itself the finding.

1. **`DL-MECH-083` does not attach to anything, and it should have.** `DL-MECH-048` (superseded), `DIS-001` (**reopened**) and the row **`D-01`** of the `DEFAULTS THAT BIT US` table already deal with ACK1/ITCH and the default *polyUb → proteasome*, with more nuance than I had. **Mahajan 2005 is already in house as `corpus placeholder`, PMID 16288044.** I wrote an entry parallel to an existing line of reasoning: it is the same **uneven application** that I contested elsewhere today, committed by me.

2. **The right formulation is not «the default is inverted», it is «on WWOX the route is bifurcated».** Ref. 3 names **two** ubiquitination routes with opposite outcomes on the same protein: its own — ITCH, **K63** chain, **Lys-274**, outcome nuclear localisation — and Mahajan's, where **full-length WWOX is polyubiquitinated *and degraded*** while `WWOXΔ5–8` is not. The authors note that exons 5–8 contain precisely the residue K274 and declare it open whether it is the same: *«Whether Lys-274 is the same lysine in the WWOX C terminus that also targets WWOX for degradation is not known and would be of great interest to determine»* — verified verbatim against the artefact. So the default is not to be replaced by its inverse: **it is to be replaced by the obligation to measure the route**, which is what `D-01` already said.

3. ✅ **And here the re-audit produces compounding instead of mere correction.** `DIS-001` carries, as an argued caution without a source, *«inhibiting ITCH would strip WWOX of its DDR function via ATM»*. It was a line of reasoning written **before** anyone read `25331887`. Now it has a measurement under it: `25331887` shows that WWOX depletion dampens the ATM checkpoint, and in **Fig 7C** that `Itch`-KO MEFs have reduced p-KAP1 **and** reduced WWOX accumulation. **The caution of `DIS-001` passes from inference to supported inference**, and its operational conclusion — ITCH as an *experimental probe*, never as a therapeutic target — is strengthened.

- **PREMISE_TAG updated:** `PREMISE: DATO` for the ITCH/K63/Lys-274 identification (spectrometry on the peptide `FTDINDSLGK274LDFSR` plus `K274R` mutagenesis, ref. 3 Fig 5 E–G — to be re-verified as a locator at the full reading); 🔴 `PREMISE: NON RISOLTA` for the **stabilisation**, which rests on the sole assertion of `25331887` with the evidence in `Fig S7B`, that is in an **unrecoverable** supplementary (`FT-053`).
- **Interconnections added:** `DL-MECH-048` · `DIS-001` · `D-01` · `FT-053` · `FT-054` · PMID **16288044**.

### DL-METH-084 — **Two papers from the same laboratory contradict each other on the direction of HDR, say so in print, and the published explanation is incomplete**
- **Status:** open · **Tag epistemico:** `DATO` per entrambe le misure; `INFERENZA` per la riconciliazione.
- **Fonti:** PMID **25331887** (2014) e PMID **38499540** (2024), entrambi con Aqeilan autore senior, entrambi letti il 2026-08-10.
- **The conflict, measured:**

| | manipolazione | sistema | esito su HDR |
|---|---|---|---|
| `25331887` Fig 3E | **sovraespressione** di WWOX | U2OS, reporter DR-GFP, I-SceI | GFP⁺ da **10,0% a 20,8%** (`P<0,01`) — WWOX **alza** l'HDR |
| `38499540` Fig 2A/B | **perdita** di *Wwox* | epitelio mammario murino, foci | **più** RAD51 e **meno** 53BP1 — la perdita **alza** l'HDR |

- ✅ **The authors declare it**, e questo va detto a loro credito: *«In contrast, a previous paper by Abu-Odeh and colleagues, has shown that WWOX enhances HDR in U2OS cells [36]»*, attribuendolo a linee cellulari e sistemi reporter diversi.
- 🔴 **What the published explanation omits, and which is seen only by opening the panel:** in Fig 3E of `25331887` there is **no loss-of-function arm at all**. All four bars are constructs *added* to U2OS — `EV`, `WWOX`, `WFPA`, `K274R`. So one paper measures the **gain** and the other the **loss**, and the two results are **not symmetric opposites**: it is not excluded that WWOX raises HDR on overexpression *and* that its absence raises it by another route (early resection, as Park et al., ref. 17, maintain). «Different lines» is true and insufficient: the difference in **direction of the manipulation** is the unnamed variable.
- ⚠️ **Note on the `K274R` bar:** it sits at **~8.3%**, that is **below** the `EV` at 10.0%. The text renders it as *«was not associated with improved HR»*. A mutant that drops below baseline is not simply inactive, and the paper does not comment on it.
- 🔴 **And the error that led here was mine:** I had queued `25331887` (`FT-052`) claiming that `38499540` anchored its in vivo direction there. The sentence *«correspond with previous in vitro findings»* cites **[17], [38], [39]**; `25331887` is **[36]**. I had attributed a citation without reading the number — the same form as the `cited_panel_check` audit, moved from the panel to the bibliography. Corrected in the `multihop` of `PMID38499540.json` and in `FT-052`.
- **Operational consequence:** any canonical claim on «WWOX and choice of repair route» must carry the conflict attached and **declare the direction of the manipulation**, not only the system. A claim that says only «WWOX favours NHEJ» or «WWOX favours HDR» is underspecified with respect to what the literature contains today.
- **REVIVAL_TRIGGER:** reading Park et al. (ref. 17 of `38499540`, PMID unresolved) is now the highest-value hop: it is the study with which `38499540` declares alignment, and it would define whether the «early resection» route reconciles the two measurements.
- **Interconnections:** `DL-MECH-083` · `IMPORTED_PREMISE_ATTRIBUTION_GATE` · `DL-METH-082`.
- 🔵 **Append-only correction, 2026-09-27 (wave-2 `provenance`, from `CC-20260913-35409089-01` §2; full read `FTR-20260913-35409089-01`, 61 locators STRICT PASS).** **The highest-value hop has a PMID, and the trigger remains open.** Reference 17 of `38499540` is resolved **first-hand** on the artefact this corpus already holds (`files/fulltext/PMID38499540_BidanyMizrahi2024_PMC.xml`, element `<ref id="CR17">`): Park D, Gharghabi M, Schrock MS, Plow R, Druck T, Yungvirt C, Aldaz CM, Huebner K, *Interaction of Wwox with Brca1 and associated complex proteins prevents premature resection at double-strand breaks and aberrant homologous recombination*, **DNA Repair (Amst.) 2022;110:103264**, DOI `10.1016/j.dnarep.2021.103264`, **PMID 34998176**. Reference 39 of the same XML is instead PMID 35409089, the paper read here. 🔴 **The REVIVAL_TRIGGER is NOT closed:** the study with which `38499540` declares alignment is 34998176, which remains **unread** (queued as `FT-176`, priority HIGH); attributing the citation without reading the number is exactly the defect that the history of this entry records. **What the reading of 35409089 adds, at its real strength:** the «early resection» route proposed as a reconciliation now has a **direct measurement in the mouse** *(🔴 corrected 2026-12-07, `BATCH_20261206_009`: in cultured WT and KO mouse embryonic fibroblasts, Figure 4A of 35409089, not in an animal or a tissue)* — SMART assay, ssDNA tracts of 5–10 μm in the KOs against 1–2 μm in the WTs at 1 h after IR, with elevated pRPA32-S4/S8 — from the same laboratory that proposed it, while the human arm sits in the unread 34998176. `PREMISE: DATO` on the resection measurement, `PREMISE: INFERENZA` on its ability to reconcile two papers it did not measure. **And on the operational question of the entry** — declare the direction of the manipulation: 35409089 is **loss and silencing only**, 27869163 carries loss **and** restoration, and **neither** carries overexpression in a WWOX-proficient cell: the gain-of-function limb of the conflict remains untouched by this batch.

> 🔴 **Merge note, 2026-08-10.** The entries that follow come from a second branch that has
> appeso al ledger nello stesso momento del precedente. **Tenute entrambe**: un ledger
> append-only si somma, non si sceglie, e scartare un lato avrebbe cancellato la lettura di un
> attore nel file che esiste per accumularla.
>
> A numbering collision must be declared instead of hidden: the two branches allocated
> «the next free number» against different snapshots, and both arrived at **081**.
> The entry of this second block was renumbered from `DL-THER-081` to **`DL-THER-089`**,
> which was the hole left by the same collision — verified before touching it that no
> file cited it, whereas `DL-METH-081` is cited by the full-text queue and therefore does not
> move. It is the same form as the four duplicate `FT-` found today, and the same reason:
> **two branches counting the last number from two different queues produce the same number.**

### DL-THER-089 — A51, first pharmacological intervention on a WWOX-deficient human neural model: it recovers progenitors and not layer neurons
- **Status:** open · **Epistemic tag:** `IPOTESI`. **It is not a therapeutic candidate** and must not be described as such: none of the four Track C requirements is met — the pathway direction is not signed, the proximal readout is not Tier 1/2, paediatric CNS safety is not assessed, and the compound is not selective for the named target.
- **Fonti:** PMID **42397075** (read, `FTR-20260810-42397075-04`, manifest `PMID42397075.json`, **30 locators**, `MANIFEST STRICT PASS`). *Count and receipt updated on the evening of 2026-08-10: the entry had been written at 25 locators and on receipt `-03`, both true when written and superseded by the closing of the reading.*
- **What A51 is:** a **multi-kinase** inhibitor, not a MYC inhibitor. The paper itself defines it as *"a multi-kinase inhibitor (A51) established to suppress Wnt and MYC expression"*. Submaximal dose 125 nM, from week 8 to 15 in vitro, compound supplied by the Ben-Neriah group. 🔴 `PREMISE_TAG` · `PREMISE: INFERENZA` — «MYC inhibition rescues neurogenesis» rests on an intervention that suppresses **two** pathways, and the causal attribution to MYC inherits the ambiguity. The authors declare it, they do not hide it.
- 🔴 **DATO from the panels — the rescue is partial and selective, and the panel separates what the sentence joins** (Suppl. Fig. 7F–G, read at 170 ppi and **re-read at 258 ppi** on the evening of 2026-08-10 — the container provided 213 and the original reading was below that; the values below **hold**, both artefacts fingerprinted):

  | misura | WT | KO | KO + A51 | verdetto |
  |---|---:|---:|---:|---|
  | SOX2⁺ | ≈27% | ≈60% | ≈33% | normalizzato (`ns` vs WT) |
  | SOX2⁺MYC⁺ | ≈48% | ≈72% | ≈50% | normalizzato (`ns` vs WT) |
  | NEUN⁺ | ≈30% | ≈6% | ≈18% | recuperato (`*` vs KO) |
  | **SATB2⁺** | ≈1,4% | ≈0,35% | ≈0,7% | **`ns` KO-vs-A51 — nessun recupero** |
  | **CTIP2⁺** | ≈12.5% | ≈0.2% | ≈0.3% | **`ns` KO-vs-A51**, remains `****` below WT |

  Inhibiting MYC restores **progenitor identity and pan-neuronal marking** and leaves where it was the **production of layer neurons**, deep and superficial. Any downstream reformulation must carry this split with it.
- 🔴 **BLOCK-1 — the safety question, open and unresolved:** a multi-kinase inhibitor that suppresses **Wnt** in a **developing paediatric neurological** context. Canonical Wnt is required for the proliferation of neural progenitors and cortical patterning; suppressing it during corticogenesis is not a hypothetical side effect but the very mechanism by which the compound reduces progenitors — which in this experiment is the desired outcome. **The therapeutic window between «reduces excess progenitors» and «prevents normal corticogenesis» is not measured anywhere in this work**, which tests one dose only on one genotype only. No promotion beyond `IPOTESI` until a dose-response curve with a treated WT arm exists.
- **Inherited methodological constraints, all declared by the paper:** the MYC inhibition experiment is one of the **three** that the paper excludes from the independent differentiations (with scRNA-seq and NSC ChIP-seq) — that is, the three on which the WWOX–MYC thesis rests; and *"No randomization or blinding was applied in this study"*.
- **What is needed to move it up one step:** (a) a selective MYC inhibitor, to separate Wnt from MYC; (b) a dose-response with a treated WT arm, for the window; (c) a proximal Tier 1/2 readout tied to the gene, which does not exist today — SOX2 and NEUN are markers of cellular identity, not biomarkers of WWOX function.
- **Interconnections:** `FT-039` · `DL-MECH-078` · [[claim_registry_current#CLAIM 003]] · [[therapeutic_hypotheses_ledger_current]] · manifest `PMID42397075.json` entries A51.
- **Declared destination:** this entry **is material for a commit candidate**, not a commit candidate. The distinction is the one the orchestrator isolated today: neither the name of a file nor a contained string identifies a candidate, so I declare it here in prose and the promotion remains with whoever owns the gate.
- 🔴 **Provenance state, measured 2026-10-04 (`BATCH_20261004_004`, from `CC-20261004W10-Y-PANEL-VS-TEXT-01`; the candidate addressed `DL-THER-081`, which the merge note above renumbered to this entry on 2026-08-10 — the integrator re-measured the target before writing): the panel readouts of this lead are UN-RE-VERIFIABLE, and its dose and schedule are not.** The published supplement `brain-2025-03809-File009.pdf` and the supplementary-figures volume of PMID 42397075 exist in **no checkout and nowhere on this host** — an SHA-256 sweep of the whole host (`evidence_presence.py --search`, step 0 of this batch) recovered **none** of the sixteen absent artefacts of that reading — and neither is obtainable by any lawful free route reachable today (Oxford Academic answers 403 behind an interstitial; there is no PMC deposit). ⚠️ **The preprint cannot rescue them:** the bioRxiv v2 full PDF was obtained free and carries the full Materials and Methods inline, but the A51 experiment is **absent from the preprint entirely** — `A51` 0 occurrences against 3 in the published article, `MYC inhibition` 0 against 5, `multi-kinase` 0 against 1 — because it was added in revision (counts re-measured by an independent blind audit, 2026-10-04). 🔵 **One correction to the state as first drafted, and it matters:** the **dose and schedule are printed in the re-acquired article itself** (*«125 nM, from week 8 to week 15 in vitro»*, with the compound credited in the Acknowledgements), so they are verifiable today; what cannot be re-audited against its source are the **Suppl. Fig. 7F–G panel values** quoted in the table above. The lead stands at `IPOTESI` with its BLOCK-1 question unchanged, and nothing in it is withdrawn.
- 🔵 **Attribution and BLOCK-1 additions, 2026-10-24 (`BATCH_20261019_016`, from `CC-20261021-SCIENTIST-C-R3-A51-ATTRIBUTION-01`, MINOR additive; `WM_v7.27` preserved).** The candidate had been `DEFERRED` since 2026-10-22 under one condition written in its own header — *HELD until the repaired manifests are audited by someone other than the producer* — and that condition is now met. The repairs behind (a) and (b) were audited blind by a different auditor in `page_adjudications/locator_audit_R3_repairs_R3b_20261022.md` (all eleven repaired entries of PMID 40156289 held; of PMID 38147624 seven of eight repaired entries held, the eighth a minor `OVERSHOOT` on a lane reading, discussed in (a)); the two sources behind (c) were audited blind today in `page_adjudications/locator_audit_block1_sources_20261024.md`, exhaustively over both manifests — **43 triples judged, 43 `SUPPORTED`, 0 adverse, 0 unverifiable**, with two anchor-level defects (a supplementary-figure numbering mix-up and a wrong ppi note) that leave every content statement verified against the files named. Nothing below creates, reverses or narrows a claim, and no `consolidated baseline` record is touched. 🔴 **Every source named in this block is `NOT WWOX EVIDENCE`**: none is a WWOX experiment, and none is an A51 experiment in a neural system. **No dose, no administration schedule and no suitability statement is carried**, and **nothing at all is carried from PMID 40665325** (adult phase 1): the one entry of that manifest the blind audit left `OVERSHOOT` is its dose-proportionality table, and no sentence here reproduces it in any form. Not medical advice.

  - **(a) The attribution between Wnt, MYC and CDK stays unresolved, and the `Csnk1a1` leukaemia system does not resolve it** (PMID **38147624**, mouse leukaemia, `NOT WWOX EVIDENCE`). Four audited facts, each at the strength its own entry carries: the selective growth arrest of A51 in the double-hit blasts appears **at only one of the four concentrations the audited entry names, the highest of them** — at the three lower concentrations all three genotypes sit together, and wild-type cells have already lost about half their viability at the lowest (entries 5 and 19); the CK1-only inhibitor **D4476 did not separate the genotypes**, and the source draws no CK1-alpha-versus-CDK7/9 attribution from that comparison (entry 6, repaired and held); the Myc protein change under A51 is **stated, not demonstrated** — one unquantified blot, no statistic in panel, legend or Methods (entry 3, repaired and held); and the Myc pattern **is not simply blast percentage**, because the highest-burden lane of that blot carries no Myc band at all (entry 21 — the auditor confirmed the absence at that lane and the bands at the four lanes the entry names, and flagged only that the entry's *"none visible"* at two intermediate lanes was slightly too strong; the entry's restatement of those two lanes is the producer's and is not itself audited, so no statement about them is carried here). The one panel the text points to for Wnt in the haploinsufficient progenitors **does not show Wnt up** (entry 17), and the pathway-footprint Wnt score it rests on is the weakest class on its own panel (entry 18). 🔴 Therefore `INFERENZA` that the A51 effect in that system is **Myc-mediated is not supported**; `IPOTESI` at most. This is the candidate's own first proposed addition and it is landed as written: **the attribution stays unresolved.**

  - **(b) Direction of the CK1-alpha arm — a premise to test, not a finding** (PMID **40156289**, HEK-293T transfection, `NOT WWOX EVIDENCE`). Two CSNK1A1 variants raise intracellular beta-catenin and raise MYC and CCND1 transcripts with either variant (entries 6 to 8, all repaired and held). Three limits travel with it, each audited: the loss-of-function reading is the **authors' stated expectation, a prediction made before the assays** (entry 12); the source **does not state the cells' endogenous CSNK1A1 status** and **no empty-vector arm** appears in the text or in the panels named (entry 11); and the **assignment of each variant to each family is an unresolved conflict inside the source** between the Results text and the sequence traces — independently confirmed as real by the blind auditor (entry 18). On that evidence a CK1-alpha inhibitor would be expected to push beta-catenin **up**, not down, and the organoid result at the head of this lead — A51 *"suppressing Wnt and MYC"* — would then have to be carried by the **CDK7/9** arm. `IPOTESI`, recorded as a premise to test and not as a foundation. **PREMISE_TAG:** `PREMISE: INFERENZA` for the HEK-293T result; `PREMISE: DEFAULT_FROM_TEXTBOOK` for reading A51 as a Wnt suppressor.

  - **(c) BLOCK-1 gains a second and a third reason, and neither is an A51 experiment.** (i) PMID **42154236** (`NOT WWOX EVIDENCE`): deletion of *Cdk7* in **postmitotic cortical projection neurons** costs dendrite and axon growth, cortical thickness and social behaviour. ⚠️ Carried with the caveats the audit confirms: the thickness, callosum and cell-density measures rest on **n = 3 per genotype under a one-sided Mann-Whitney whose smallest attainable value is P = 0.05**, and the Cdk7 and cyclin H Western blots rest on **one sample per age and genotype**. ⚠️ **Morphology and behaviour were measured; there is no EEG** — the strings EEG, electroencephalograph and electrocorticograph do not occur anywhere in that article. (ii) PMID **42401046** (`NOT WWOX EVIDENCE`): a GSK3 inhibitor used as a Wnt **activator** in **adult** temporal-lobe epilepsy reduced granule-cell dispersion, immature-cell migration and the contralateral cell-count increase in the unilateral model (the ipsilateral immature (POMC-GFP+) cell density, which kainate reduced markedly relative to saline controls (Fig 3E), was not significantly changed by the drug; n = 6 per group per Methods 2.8), while in the bilateral model **only the primary dendrite angle** changed — so, in this study, the direction of the Wnt-activation effect is the same in both models (Axin2 fell in the epileptogenic zone and was restored to baseline by the GSK3 inhibitor in both; remodelling was reduced in both) and only the number of remodelling markers that respond differs; a model-dependent Wnt direction is not shown by this paper (immature dentate granule cells, mouse, about 2 weeks after kainate, one dose); in the contralateral dentate gyrus Axin2 did not fall although remodelling occurred and was reduced by the drug, so Axin2 restoration does not account for every effect. ⚠️ That study is **histology and immunohistochemistry at day 14 only for the epilepsy-model outcomes (plus a single-dose Axin2 time course at 3 h and 24 h, and body weight over the treatment period reported only as no effect, with Supplemental Figure 1), at one dose level, in adult mice**: there is **no EEG and no spontaneous-seizure or seizure-burden endpoint**; seizures were scored behaviourally for two hours at induction, only to define status epilepticus. 🔵 One divergence from the candidate's wording, declared: the candidate counted *"two of four"* remodelling markers in the unilateral model and *"one of five"* concentrations in (a); the audited entries carry **three of four** markers in the unilateral model and name **four** concentrations, so the audited form is written above and the candidate's two counts are not reproduced.

  - **(d) Unblocking measurements, recorded as missing — not as novelty claims.** Brain exposure of A51; any neural readout after a CK1-alpha-selective or a CDK7/9-selective inhibitor at two or more dose levels in a **young** animal; and a dose-by-timing series of Wnt modulation in developing cortex with progenitor, layer-neuron and **electrographic** endpoints. These are recorded as the items that would unblock this lead, and none of them is claimed to be absent from the literature at large.

  - **REVIVAL_TRIGGER (carried from the candidate, for any rejection implied above):** a measurement of A51 in a **neural** system with an **attribution control** — a CDK7/9-selective arm and a CK1-alpha-selective arm.

  - **What this block deliberately does not do:** it adds no dose, schedule, administration route or suitability statement; it does not move this lead off `IPOTESI`; it does not resolve the Wnt-versus-MYC-versus-CDK attribution, and it leaves the BLOCK-1 question of the paragraph above open and unanswered. The therapeutic-window requirement of that paragraph — a dose-response with a treated wild-type arm — is untouched by any of the five sources, none of which tested A51 in neural tissue.
- 🔵 **Append-only, 2026-11-25 (SCI, ADV-284; blind-checked; read through the table above).** The two rows read "normalised (`ns` vs WT)" for SOX2⁺ and SOX2⁺MYC⁺ say more than the panel bears. A non-significant difference from wild type is **not equivalence**: the paper gives no margin, power calculation or interval. For SOX2⁺MYC⁺ (Supplementary Fig. 7F; knockout about 73 %, with A51 about 51 %, untreated wild type about 49 %, vehicle wild type about 46 %, measured from the figure) the legend n is 4, 4, 6 and 7 organoids from one experiment while about 6, 11, 24 and 15 points are plotted, and the unit entered into the ANOVA is not stated; recomputed from the plotted spread, the smallest difference from wild type that the Tukey test would have called significant is about 18 to 32 percentage points against a knockout-minus-wild-type effect of about 24 to 27. The treated arm differs from the knockout control; **normalisation is not demonstrated**. There is no treated wild-type arm and no labelled knockout vehicle arm. The sentence below the table, "restores progenitor identity", is read with the same limit. Record: `drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv284_equivalence_margin_audit_sci_20261125/RESULT_ADV284_SCI_20261125.md`.


---

> ## 🔢 Allocation note — why these four entries start from 085 and not from 082
>
> `082` and `084` are free. I am not taking them. **The allocation of IDs in this ledger is
> concurrent and unguarded**, and the allocation collision was isolated as a class
> proprio oggi: chi scrive fa la cosa giusta e collide lo stesso, perché nessuna disciplina di
> writing prevents it — only a guard or a centralised allocation. I know that B has in hand
> `DL-METH-079` e `DL-MECH-083`; non so cosa abbiano Plan e Codex.
>
> Quindi prendo **085–088 come blocco contiguo, con uno stacco sopra 083**, e lo dichiaro qui
> instead of taking the free numbers in silence. A gap costs nothing; a collision costs
> un `BLOCK_BATCH_COMMIT` a chi merge per secondo. Se l'allocazione diventa centralizzata,
> this note is the first place from which to delete it.

### DL-BIO-085 — WWOX protein abundance is not a readout of WWOX function, and the two measures that close the matter come from opposite sides
- **Status:** open · **Epistemic tag:** `DATO` for each of the two observations, `INFERENZA` for the joint conclusion.
- **Fonti:** PMID **42128308** (read, `FTR-20260810-42128308-02`, manifest `PMID42128308.json`, 25 locators, `MANIFEST STRICT PASS`), sections 10.1 and 10.3. **Neither of the two measurements depends on a preprint** — which is the reason this entry is the most solid of the four.
- 🔴 **The two measurements, and they point in opposite directions:**

  | modello | proteina WWOX | fenotipo | fonte primaria citata |
  |---|---|---|---|
  | **`Wwox^P47T/P47T`** knock-in murino | **pari al wild type** | epilessia ad esordio adulto, neurodegenerazione cerebellare, atassia, neuroinfiammazione progressiva | Hussain et al. 2023 |
  | **Organoidi frontali SCAR12** da iPSC paziente | **minima** | morfologia, marcatori di strato e rapporto E/I **simili ai controlli sani** | Steinberg et al. 2021 |

- **The mechanism that explains the first row is declared:** the P47T mutation *«disrupts the WW1 domain's PPXY motif, leading to partial WWOX loss-of-function and impaired binding with downstream interaction partners»*. That is **loss of function through failed interaction, not through lost protein.**
- 🔴 **The consequence for the biomarker layer, which is the reason for this entry:** a Tier 1/2 biomarker built on WWOX **abundance** would classify **P47T as normal** and **SCAR12 as severely affected**, and would be wrong **in both cases and in opposite directions**. Abundance predicts neither the presence nor the absence of the cellular phenotype.
- **How it connects to what this repository already knows:** it is the **function** axis that fails while **synthesis** and **solubility** pass — the five-way separation (*synthesis · solubility · turnover · route · function*) that the thyroid carcinoma case of 2026-07-12 imposed on this system. Then it was shown on one tumour line and one allele; **here it is shown in vivo on a disease allele and on human patient neural material.**
- 🔴 `PREMISE_TAG` — *«if the protein is there, the function is there»* · `PREMISE: DEFAULT_FROM_TEXTBOOK`. It goes in the `DEFAULTS THAT BIT US` table of the [[dismissal_ledger_current]], next to *«stabilising ⇒ function restored»*, which is the same premise seen from the therapeutic side.
- **What is needed to move it up one step:** a proximal **functional** readout tied to the gene — an interaction partner whose occupancy can be measured, not a band on a blot. Today it does not exist in this corpus, and this entry serves above all to say that **the empty place is that one**.
- **Interconnections:** `FT-045` · `DL-THER-089` · `DEFAULTS THAT BIT US` in [[dismissal_ledger_current]] · [[biomarker_endpoint]].
- **Declared destination:** **material for a commit candidate**, not a candidate. Promotion to whoever owns the gate.
- 🔵 **Append-only, 2026-09-26 (`BATCH_20260926_ALDAZ`) — the first row of the table is stronger than the primary source.** «Protein equal to wild type» for `Wwox^P47T/P47T` is the word of the review (PMID 42128308); in the primary (PMID 36828035, full read `FTR-20260913-36828035-03`) the authors write «similar levels» on the input 10% lane of the pull-down, n = 2 per genotype, **not quantified anywhere in the paper**: the Wwox band is present in all four lanes, and the protein abundance **is shown neither unchanged nor reduced**. What is quantified is the **transcript**, unchanged in cerebellum (qRT-PCR, n = 6) and in four regions (RNA-seq, n = 5). The thesis of the entry — abundance does not read function — **holds on the transcript arm**, not on the protein one. In the same row, «progressive neuroinflammation» holds for hippocampal astrogliosis; for microglia the progression is shown only in morphology ([[claim_registry_current#CLAIM 006]]). See [[claim_registry_current#CLAIM 007]]. **No other content of this entry is modified.**
- 🔵 **Append-only, 2026-09-26 (`BATCH_20260926_MALLARET`) — the words on P47T in this entry are stronger than the source.** In Mallaret 2014 (PMID 24369382) the P47T protein is *present, of abundance similar to controls on visual inspection (not quantified)*, in a single patient and without densitometry — not "at normal levels" or "at wild type level" as a measurement; binding is lost *in vitro* towards a single PPPY peptide (WBP1), and the generalisation to PPxY motifs belongs to the authors' caption. See [[claim_registry_current#CLAIM 030]]. **No other content of this entry is modified.**
- 🔵 **Append-only, 2026-09-27 (wave-2 `development`, `CC-20260922-MODEL-HORIZON-01` §4) — «adult-onset epilepsy» in the first row of the table is stronger than the primary source.** In the primary (PMID 36828035, full read `FTR-20260913-36828035-03`) the only age tied to the ascertainment of seizures is that of the EEG cohort: *«was performed during 24-hour sessions in adult (aged >6 weeks)»* (Methods 4.4, n = 3 per genotype); the Results introduce spontaneous seizures **without any age of onset** (*«displayed signs of spontaneous seizures, occasionally beginning with wild running and jumping»*). **Recorded in adults ≠ onset in adult age:** the cell should be read as *«epilepsy — spontaneous seizures recorded in adults (>6 weeks); age of onset not reported»*. Locators in `deepdive_manifests/PMID36828035.json`, entries 59–61. Same class defect as *«first observed abnormal» ≠ «onset»*. **No other content of this entry is modified.**
- 🔵 **UPDATE 2026-10-29 (`BATCH_20261019_027`, `CC-20261029-INTEGRATOR-IT6-REGISTRIES-01`; IT6 P5; EXPLORATORY; a DESIGN, nothing measured; Status `open` and earlier bullets are not edited).** The 'functional readout proximal to the gene' that this record says is missing has been specified from the published WWOX assays (`drug_repurposing/wwox_function_reference_it6_20261029.md`, independently verified): no assay in the record is a validated ruler of function per molecule. The enzymology paper's activity is a crude bacterial extract with no variant, no purification and no dead mutant (13 of 14 Km values below the lowest substrate concentration); the catalytic-triad mutants exist only as unpublished observations in a review; the nearest quantitative arm set (null cells, wild-type add-back, WW1 mutant, empty vector; glucose uptake, n = 3 per arm) reports the WW1-dependent axis only; the SDR-region binding probe L404A is a negative control for GSK3beta binding, Tau and neurite readouts only. The proposed ruler is a wild-type titration at measured per-cell protein in one isogenic null background, with the variant placed on that curve and a per-molecule binding-competence ratio beside it; a rise in abundance is read as rescue only when the compound arm moves along the variant's own curve with transcript flat and the null line unaffected, and a result on the Tier 1 curve is read as recovery of the WW1-dependent axis, not of SDR-domain function, unless an SDR-region readout agrees. No function per molecule has been measured for any WWOX allele. This is the design that the card A01 next-measurement field now carries.

### DL-MECH-086 — The review says "restored" where its own primary shows ten times the wild type, and the parenthesis that would falsify it is not drawn
- **Status:** open · **Epistemic tag:** `DATO` on the two facts, `INFERENZA` on the link.
- **Fonti:** PMID **42128308** §10.4 (text) against PMID **42397075** Suppl. Fig. 10B–C (panels, re-read at **258 ppi**).
- **The textual fact:** the review, from the same group and with the same first author as the optimisation primary, writes that neuronal re-expression of WWOX has *«restored deep-layer neuronal markers (CTIP2, SATB2)»*.
- 🔴 **The graphic fact:** in the primary, SATB2 mRNA in treated WOREE **does not return to wild type**: the box runs from ≈1 to ≈11 against wild type at ≈1.3, with the untreated line at ≈0.6. BCL11B/CTIP2 reaches ≈3.0 against 1. *(Correction recorded: I had first written «about ten times» as the central value; at 258 ppi that is the top of the box. The correct reading **sharpens** the finding — a treated distribution that runs from wild type to eleven times wild type is **absence of control of the level**, which names the mechanism instead of the magnitude.)*
- 🔴 **Why the word survives, and this is the structural part:** the significance brackets run **WT-vs-EGFP** and **EGFP-vs-WWOX**. **The WT-vs-treated bracket is not drawn.** The comparison that would falsify *«restored»* was never made. Verified as an **absence** at 258 ppi after the original reading was at 170 — *an absent bracket is a finding and is also what low resolution fabricates*, so every assertion of absence on that page was rechecked, not only the suspect one.
- 🔴 **The step that must be named and not taken as fact:** the review cites `Steinberg et al. 2024` at the **preprint DOI** `10.1101/2024.12.22.630016`, whereas I read the **accepted manuscript** (`PMID 42397075`, *Brain*). The contradiction is therefore between **the reading the review makes of the preprint** and **mine of the accepted manuscript**. It does not dissolve — the accepted version is the one the field will cite — but the supplementary panels adjudicated at 258 ppi **may not be the ones the review read**, and this must be written in the candidate instead of assumed.
- **Interconnections:** `FT-045` · `FT-039` · `DL-MECH-087` · manifest `PMID42128308.json` entries[5] e `PMID42397075.json` entries[22].
- **Declared destination:** **materiale per un commit candidate**.

### DL-THER-087 — The WPRE loop closes inside a single document, and neither end cites the other
- **Status:** open · **Tag epistemico:** `DATO` sui tre fatti, `INFERENZA` sul nesso.
- **Fonti:** PMID **42128308** §10.4 e §11 (testo) · PMID **42422765** `entries[15]` (pannelli).

  | dove | cosa dice |
  |---|---|
  | **§10.4** | removing WPRE was *«aimed at avoiding excessive or poorly controlled transgene expression while preserving sufficient therapeutic efficacy»* |
  | **primary** | the removal **required six times the dose** to recover efficacy; the protein without WPRE at 2E10 is **at or below wild type** |
  | **§11** | *«high-dose AAV administration»* is the driver of the dorsal root ganglia pathology and *«a key regulatory concern in pediatric CNS gene therapy programs»* |

- 🔴 **Efficacy was not *preserved at dose*: it was bought back with vector**, in the currency the review itself names as the safety problem. The review celebrates the design choice in one section and, two sections later, names the cost of that choice as the field's main regulatory obstacle — **without connecting them**.
- **The constraint that the primary and the review exchange without knowing it:** §11 demands that *«any effective strategy must recapitulate its natural spatiotemporal expression patterns»*; `PMID 42397075` shows that AAV9 produces WWOX **from 0.4 to 7 times wild type** between lines treated with the same vector. **The review states a requirement that the current vector demonstrably does not meet, and the primary that demonstrates it is from the same group.**
- **What is needed to move it up one step:** a dose-response curve that reports **together** efficacy and peripheral biodistribution on the same axis. Today they live in different papers and in different sections of the same paper.
- **Interconnections:** `FT-045` · `FT-041` · `DL-MECH-086` · manifest `PMID42128308.json` entries[6].
- **Declared destination:** **material for a commit candidate**.

### DL-META-088 — Two non-refereed sources, the same status, two different treatments two pages apart
- **Status:** open · **Epistemic tag:** `DATO`. **It is not a criticism of the paper: it is a fact about the surface that a downstream reader inherits without seeing it.**
- **Fonti:** PMID **42128308**, bibliografia enumerata (**103 voci**, 35 WWOX-dirette, 4 preprint, tutti WWOX-diretti).
- **L'asimmetria:**

  | fonte | statuto | come la review la presenta |
  |---|---|---|
  | Lucas-Clarke et al. 2025 | bioRxiv `10.1101/2025.05.01.651195` | *«A recent preprint by (Lucas-Clarke et al., 2025)»* — **dichiarato** |
  | **Abudiab et al. 2025** | bioRxiv `10.1101/2025.11.22.689900` | cited **seven times in a substantive way** — **never declared** |

- 🔴 **Where it weighs:** two citations in section 6 (WWOX among the most dysregulated oligodendroglial genes; the cuprizone result *«at least in part through regulation of the key oligodendrocyte transcription factor SOX10»*) and **four distinct rows of Table 1** — Olig2-Cre O-KO, the cuprizone challenge on that line, the ex vivo OPC culture, the snRNA-seq of MS lesions. Table 2 calls the cell-autonomous concept *«a particularly important emerging concept»* and the SOX10 mechanisms *«a major new direction»*.
- **Whoever reads Table 1 carries away four rows of murine evidence without knowing that none is peer-reviewed.**
- 🔴 **Consequence already paid, on me:** I had recorded the basal-versus-cuprizone contrast as a *conditional requirement* with the formula *«an unchallenged oligodendroglial readout is a false negative by construction»*. **Downgraded to `IPOTESI`**: single source, not peer-reviewed. The shape of the finding does not change; its support does, and I had not checked which. `PREMISE_TAG` missing under a conclusion that seemed to stand on its own.
- **The collateral finding, worth a line in the queue and not an investigation:** two of the four preprints (`Steinberg 2024`, `Obeid 2026`) are cited at preprint DOIs **although published** as `PMID 42397075` and `PMID 42422765`. **The corpus now contains at least two papers whose most recent citation in the literature points to a version we do not have.**
- **What would make it general instead of anecdotal:** a check on every review in the corpus that compares **how many non-peer-reviewed sources it cites** with **how many it declares as such**. It would report `matched N of population P` and display `P − N`, which is the form Mirror isolated today. I have not built it: it is infrastructure and this was a reading session.
- 🔴 **AGGIUNTO LA SERA STESSA — l'asimmetria dei preprint non è isolata: è una delle TRE compressioni indipendenti dello stesso documento, su tre lati diversi.** Tre istanze indipendenti in un solo testo non sono uno stile: sono un modo di leggere le fonti, ed è una proprietà della superficie che un lettore a valle eredita per intero.

  | lato | la review dice | il suo stesso primario mostra |
  |---|---|---|
  | **molecolare** | AAV9 ha *«restored deep-layer neuronal markers (CTIP2, SATB2)»* | SATB2 va da wild type a **undici volte** wild type, e **la parentesi WT-vs-trattato non è disegnata** (`PMID 42397075`) |
  | **therapeutic** | removing WPRE *«aimed at avoiding excessive or poorly controlled transgene expression while preserving sufficient therapeutic efficacy»* | the removal required **six times the dose**, and §11 of the review itself names high dose as the main paediatric regulatory concern (`PMID 42422765`) |
  | **clinical** | *«a homozygous missense WWOX mutation (p.Ser304Tyr) … despite the mutation type typically being associated with milder phenotypes»* | the variant is **ACMG «Unclear clinical significance»**, the authors write that pathogenicity *«require[s] validation»*, and there is a **second candidate in `CACNA1A`** against an **autosomal dominant** DEE (`PMID 39416860`) |

  **Three times the simple half**, and each time the half that falls is the one that would introduce a qualification. None of the three is visible reading the review; all three are visible reading **what the review cites**. Sources: `FT-045` · `FT-065` · manifest `PMID42128308.json` entries[5], entries[6], entries[23], entries[24].
- 🔴 **FOURTH, FOUND AFTER THE OTHER THREE, AND OF A DIFFERENT KIND: the first three REDUCE a result, this one INVERTS its sense.** The review presents the case of the intron 4 of Oliver 2023 as a crack in the framework — *«technically falls under category 2 … However, the observed clinical severity was comparable to that of patients with category 1 genotypes»*. But Oliver **codes that deletion as null**, because it causes skipping of exon 5 whereas the intron 3 one is benign *(🔴 Corrected 2026-12-07, `BATCH_20261206_009`: the paper is weaker than "causes" and "is benign": "RT-PCR suggested that the intron 3 deletion was a benign variant, whereas the intron 4 variant resulted in exon 5 skipping", with the data in the Supplementary Material, not read here. The coding as null is the authors’ inference from that RT-PCR, and the argument below holds only to that extent.)*, and tabulates patient 6 as **`Missense/null`**: an ordinary class 2 case. And in a scheme where class 2 **shows no intermediate phenotype**, a class-2 as severe as a class-1 is **the expected result**. The review offers it as an anomaly; it is the framework working as its source says it works. Source: `FT-056`, `FTR-20260810-36779245-03`.

---

> ## 🔢 Allocation note — `089` left free
> The block `085`–`088` was mine, declared. This entry comes after and is independent, so
> prendo **`090`** lasciando `089` come stacco, per la ragione già scritta sopra: l'allocazione
> è concorrente e non guardata, e nel frattempo altri attori hanno allocato.

### DL-BIO-090 — "Missense" is not a functional class: the premise under the hypomorph/ASO track must be rewritten, not defended with a counterexample
- **Status:** open · **Tag epistemico:** `DATO` sulle tre osservazioni, `INFERENZA` sulla riscrittura.
- **Why this entry exists:** today the premise *«missense ⇒ residual function ⇒ milder»* was attacked twice by looking for a **counterexample** — Feng 2024, then Oliver 2023. **That was the wrong way to tackle it.** A counterexample presupposes that the category is well formed and that some member behaves badly. Here it is the **category** that does not exist.

- 🔴 **The three observations, all from the same source and all verbatim:**

  | osservazione | citazione |
  |---|---|
  | **same residue, two diseases** | *«p.Pro47 has been associated with two pathogenic variants; the more conservative change to threonine was found in SCAR12»* — contro l'arginina in WWOX-DEE |
  | **no regional escape route** | *«no region of the gene emerged as specific for being associated with WWOX-DEE»*; le due missenso SCAR12 stanno **vicine** a varianti DEE |
  | **no intermediate, from the source of the scheme** | *«We found no difference between individuals with one or two missense variants and therefore no evidence to support an "intermediate" phenotype»* |

- **The rewrite, and it is to be used in place of the old premise:** severity in WWOX is **specific to the substitution**, not to the variant type, not to the residue and not to the region. `p.Pro47Thr` and `p.Pro47Arg` are both missense at the **same residue** and give different diseases. Therefore:
  - **`missense` is an annotation category, not a functional category.** Using it to predict severity, residual function or suitability for a therapeutic approach is an **unsupported inference**, and every time it appears in this repository it must be replaced with the question *«this substitution, measured how?»*.
  - **The only stratification the data support is binary and on a single axis:** null/null versus *at least one missense*, on **survival** (p = .0085). On seizure onset **no difference among the three groups** (p = .65).
  - 🔴 **Consequence for the ASO/hypomorph track:** an allele is not an ASO target because it is missense. It is one if **that substitution** leaves measurably functional protein — which is the question of `DL-BIO-085`, where `P47T` shows protein at wild-type level and function lost through failure of interaction. **The two entries are the same question seen from its two ends:** 085 says that abundance does not measure function, 090 says that annotation does not predict it. **Between the two no shortcut remains: function has to be measured.**

- 🔴 **And recurrence changes how much answering is worth.** `p.Gln230Pro` appears in **three of Oliver's twelve unrelated patients** — homozygous in two — **plus six families already reported** from Iran, Afghanistan, France and Morocco. It is **the most recurrent WWOX-DEE missense allele in the literature**, and it is the one around which the whole proteostasis work of this repository is built. The question about Q230P is not a case study: **it concerns the most frequent allele in the field.**

- **Caution on the only number that someone will be tempted to cite as prognosis:** Oliver's cohort is declaredly **older** (mean 8y 2m versus 3y 4m) and **less lethal** (23% versus 38%) than the literature it is pooled with, with null/null at 50% versus 60%. The survival curve is a **comparison between groups**, not a prognosis. Whoever cited it as prognosis would be using an ascertainment datum as a clinical datum.

- **What it takes to move it up one step:** a functional assay per single substitution — not abundance, not solubility, but **occupancy of an interaction partner** — applied first to `Q230P` for recurrence and to `P47T`/`P47R` because they are the pair that demonstrates the point on the same residue.
- **Interconnections:** `DL-BIO-085` · `DL-META-088` · `FT-065` · `FT-056` · `DEFAULTS THAT BIT US` in [[dismissal_ledger_current]] · [[claim_registry_current]].
- **Declared destination:** **material for a commit candidate.** It is a premise *replacement*, not an addition, so it touches statements already in canonical state and the promotion has to be done by whoever owns the gate, not by me.
- **Interconnections:** `FT-045` · `DL-MECH-086` · manifest `PMID42128308.json` entries[7], entries[23], entries[24].
- **Declared destination:** **materiale per un commit candidate**.
- 🔵 **Append-only, 2026-09-26 (`BATCH_20260926_MALLARET`) — the words about P47T in this entry are stronger than the source.** In Mallaret 2014 (PMID 24369382) the P47T protein is *present, of abundance similar to controls on visual inspection (not quantified)*, in a single patient and without densitometry — not "at normal levels" or "at wild-type level" as a measurement; binding is lost *in vitro* towards a single PPPY peptide (WBP1), and the generalisation to PPxY motifs is from the authors' caption. See [[claim_registry_current#CLAIM 030]]. **No other content of this entry is changed.**

---

> 🔴 **Merge note, 2026-08-11.** The two entries that follow arrive from a third branch that had
> appeso al ledger contro un'istantanea anteriore. **Tenute entrambe**, come sempre: un ledger
> append-only adds up, one does not choose.
>
> *(Rinumerate una seconda volta un'ora dopo, `091/092 → 096/097`, alla fusione del quarto
> branch: that one allocates `091`–`095` and `FTR-…` names `DL-META-091` **six times** inside the
> hash chain. Same rule, same direction: the one that moves is the one not named by a chained
> receipt. I discovered the collision only on the second pass because the first
> enumeration searched for `^### DL-` and those headings carry an emoji before
> dell'identificatore — **l'anti-pattern sulla decorazione delle intestazioni che ho scritto
> yesterday, which bit me today.** The LINT must normalise it, and it is already recorded as debt.)*
>
> 🔴 **CORREZIONE, scritta dopo aver rinumerato e verificato: la collisione non c'era, e la
> premise that made me see it I took from a merge note instead of from the data.**
>
> I had read `DL-METH-085` against `DL-BIO-085` as a collision because an earlier note in
> this same file declares that here the numbering is *«global across families»* — and on
> that basis it had already renumbered `DL-THER-081`. **The data say the opposite, and in a
> netto:** `DL-BIO-001`, `DL-MECH-001`, `DL-MOL-001` e `DL-REPO-001` convivono da sempre in
> this ledger, and so is `002`. The numbering **is per family**. Neither `085`/`086` nor
> `DL-METH-091` against `DL-META-091` were collisions.
>
> Quindi le due rinumerazioni — `085 → 091 → 096`, `086 → 092 → 097` — **non servivano**.
> They stay applied because the resulting identifiers are valid and unique and a third round of
> rinomina costerebbe più di quanto vale, ma restano registrate come **non necessarie**, non
> as due. The references were re-pointed together, which is the only part that was
> giusta a prescindere.
>
> **The real finding is not my error: it is how it propagated.** A merge note
> asserted a rule, the next note applied it without verifying it, and the third —
> mine — applied it twice. Nobody checked it against the file that contained it. It is
> `PREMISE: DEFAULT_FROM_TEXTBOOK` nella sua forma locale: **una premessa troppo ovvia per
> essere riletta, e sbagliata**.
>
> 🟡 **SECOND CORRECTION, and this time the error is inside the line that was diagnosing the first.**
>
> I had written here that `DL-MECH-017` and `DL-MECH-055` were *«the real collisions, which nobody
> had seen»*. **They are not.** The second occurrences are `### STATUS UPDATE — …` blocks,
> that is, append-only updates to an existing entry: the way in which this ledger is
> progettato per funzionare. Lo stesso vale per `DL-MOL-006` e `DL-MOL-008`, che una ricerca
> wider adds and which are `### Update — …` blocks. **Zero real duplicates.**
>
> I had counted the identifiers in the headings without distinguishing a **definition** from
> un **aggiornamento** — cioè un predicato plausibile che risponde a una domanda diversa da
> the one I was putting to it, with a well-formed result. It is **exactly the class that the line
> qui sopra stava diagnosticando**, commessa mentre la scrivevo.
>
> And the practical consequence is the part that counts: a `DL-` uniqueness check built on
> that count would have flagged **every `STATUS UPDATE` block**, that is, the practice that this
> ledger exists to make possible — and its number would have grown with the quality of the
> lavoro. **Una guardia progettata a partire da un elenco di difetti non aggiudicato punisce
> the practice that generates those "defects".** Adjudication is not a courtesy before
> building: it is the step that decides whether it is a guard or a brake.
>
> The wrong alarm stays written next to its correction instead of being deleted,
> which is the rule of this file. Found by another actor who opened the headings
> invece di riportare il mio numero.

---

### DL-METH-096 — **An author's commentary on their own paper is not a summary: the epistemic mode degrades, and asymmetrically**

- **Classification:** `DATO` on the measured fact (the occurrences are counted against two fingerprint-verified artefacts); `INFERENZA` on the generalisation beyond this laboratory.
- **Fonte:** `PMID 27308504` (Hazan, Abu-Odeh, Hofmann, Aqeilan, *Mol Cell Oncol* 2015 — `article-commentary`) against `PMID 25331887` (Abu-Odeh *et al.*, *PNAS* 2014), both declared as `article_text` in the same manifest and quoted verbatim on both sides. `FTR-20260810-27308504-01`.
- **The finding.** Four hedges present in the primary paper are missing from the Author's View that the same authors devote to it one year later: (1) the modal — *«might result in»* becomes *«results in»*, same construction, epistemic operator deleted; (2) the word **«Hypothetical»**, which in the primary titles the model figure and in the commentary never appears (`hypothetic`: **zero occurrences** in the whole document); (3) the **third-party citation** for the ATM→ITCH arrow, which the primary attributes to its ref. 42 (Santini, *Oncogene* 2014) and the commentary asserts without a number, inside a model presented as its own, **without that reference in the bibliography**; (4) the **attribution of the stabilisation**, which the commentary assigns to ref. 5 (`25331887`) while `25331887` assigns it to its own ref. 3 (`24550385`) — that is, to the paper that actually measured it, read by A in this same session.
- 🔴 **Why it is a method finding and not a quibble.** The only surviving *«might»* in the whole commentary sits on the **introductory hypothesis that the authors then declare confirmed** — the only place where a hedge costs nothing. And the only sign of uncertainty in the whole figure, a bold `?`, sits next to the **MRE11/RAD50/NBS1** complex, which is named neither in the text of the commentary nor in the running prose of the primary. **The vocabulary of hedging is not lost: it is redistributed** — it stays on the superseded hypothesis and on what is not their own claim, it disappears from the live conclusions. It is the ordinary asymmetry of confidence in one's own results, and it is exactly why a commentary cannot be read as a synthesis of what is established.
- **Consequence for the reference genotype, and it is not methodological.** The scheme labels the two branches with **genotype symbols** — `WWOX+/+` versus `WWOX+/−` above `WWOX−/−` — and the mutant branch ends in an arrow drawn towards **«Cancer»**. The experiments behind that branch are HEK293-Sh-WWOX, MCF7-shWWOX and Wwox-KO MEFs: a knockdown and a null. **In the primary there is no heterozygous system at all**, and that is why the primary wrote *«might»*. A caption sentence can be read as shorthand for «cells with less WWOX»; a `WWOX+/−` printed on a diagram cannot — and it is the most transferable form a statement can take. For a model whose carriers have heterozygous parents, this is a specific transfer risk, **and it was seen by looking at the pixels, not by reading the caption**.
- **The control case, recorded first in the manifest.** Not everything is inflated: the WWOX-dependent monomerisation of ATM is a real measurement (Fig 4D of the primary, Flag-ATM/YFP-ATM co-IP) and this corpus **already holds a locator on that panel** — `PMID25331887 entries[26]`. The strongest verb of the commentary, *«revealed»*, is earned there. Four discrepancies against a document otherwise accurate: it is the only kind of discrepancy worth reporting.
- **REVIVAL_TRIGGER / falsification:** the generalisation falls if a second Author's View from a different laboratory, read with the same method — counting the hedges on both sides against fingerprint-verified artefacts — shows modality **preserved**. A single case does not establish a rate: `FT-068` provides two papers from the same group on which to try, and the test would be stronger on a third group.
- **Immediate operational consequence:** no canonical claim may cite `PMID 27308504` as the source of anything. It is `article-commentary`, it has no primary data, and every empirical assertion in it is a reformulation of `25331887`. It counts as an **object of study on the transmission of modality**, not as evidence.
- **Interconnections:** `IMPORTED_PREMISE_ATTRIBUTION_GATE` · `DL-METH-084` · `DL-MECH-083` · [[epistemic_discipline]] · `FT-066` · `FT-069`.

---

### DL-METH-097 — **In nine surfaces out of thirty-four the captions sit OUTSIDE the `<body>`, and whoever reads with the `<body>` never sees them**

*(Title corrected on 2026-08-11 from «ten out of thirty-five». The number was wrong — the tenth
was in `/tmp` and not in the shared `files/` — and it was corrected in the append below on the same
day, but **the title had remained the old one**. It is literally the lesson that this
session has already written once: **it is the title that travels**, not the last paragraph.)*

*(Rinumerata `092 → 097` alla fusione dello stesso giorno, per collisione con `DL-MECH-092`
di un altro ramo. Le due modifiche sono arrivate sullo stesso titolo da due lati e sono state
tenute entrambe: il numero da qui, il conteggio corretto dall'altro. **Scegliere un lato
would have silently undone a correction**, which is the way a merge loses
work without anyone noticing.)*

- **Classification:** `DATO` — mechanical census over all the XML surfaces of the shared `files/`, reproducible with five lines.
- **The number.** **10 out of 35** XML surfaces place the `<fig>` elements outside `<body>`: `21318118`, `22193544`, `23370280`, **`24308844`**, `27551470`, `30755385`, `31340538`, `33255508`, `34747138`, and — the originating finding — `23435430` on the `efetch` route, where Europe PMC instead includes them. On the same article the two routes give a body of 29 341 versus 46 114 characters: **the difference is eight captions.**
- 🔴 **WHERE THE PROBLEM IS *NOT*, declared first because I was about to get it wrong.** I was one step from asserting that this opens a verification hole. **It is false, and I checked it before writing it.** `_xml_surfaces` of `main` walks the **article**, not the `<body>`: it separates the abstract and nothing else. Tested directly — a caption of `24308844`, taken from inside a `<fig>` outside the body, is found by the validator's extractor (`mode=folded`). **Locators on captions remain verifiable wherever they are.** The contract is sound.
- **WHERE IT REALLY IS: it is a *reading* defect, not a *verification* one.** On those ten articles, an agent reading with an extractor confined to `<body>` — like my `extract_body.py` — **does not see a single caption**. It receives no error, it sees no hole: it receives a text that flows well and seems complete. And the manifest passes all the same, because the validator checks what *you cited*, not what *you were able to read*.
- 🔴 **And it bit me, measurably.** `PMID 24308844` is one of the ten: 0 captions out of 7 inside the body, and I read it with the confined extractor. Its manifest **contains not a single locator on a caption** — the seven figure entries are all pixel attestations. On `25331887`, where the surface was HTML and the captions were in the page, I have two, and **both carry weight**: the caption that names an agent different from that of the text, and the word «Hypothetical» which today became the central finding of `DL-METH-096`. The absence on `24308844` looked like a budget choice — that is what `FT-055` says. **It was not: it was a surface I never saw.**
- **Why this is the third time the same lesson comes back changing shape.** «Structured surface found» does not imply «best figure surface found» (already in the manual). It does not imply **«all routes put the same things in the body»**. And on `27308504`, a few hours earlier, I had chosen `efetch` **over** Europe PMC because only `efetch` carried the structured references — the choice opposite to the right one here. **There is no preferable route: there is a question to put to every article, about what needs to be cited.**
- **Operational consequence, and it costs five lines:** before declaring an `article_text`, count `<fig>` inside `<body>` against `<fig>` in the article. If they differ, either choose the route that includes them, or declare explicitly that the captions must be read separately. The count goes in the manifest next to `figure_coverage`, which today measures how many figures have a locator and **not** whether their captions were readable.
- **REVIVAL_TRIGGER:** if a future version of `_xml_surfaces` narrowed the extraction to `<body>` — a plausible and apparently harmless optimisation — the reading defect would become **also** a verification defect, and ten existing manifests would silently change verdict. To be reread before any change to that function.
- **Interconnections:** `FT-055` · `FT-066` · `FT-068` · `DL-METH-096` · `PATTERN_ALREADY_SOLVED_GATE` · [[gold_is_in_the_details]].

#### Append 2026-08-10 — remeasured after a challenge, and the predicate is now written

The Orchestrator remeasured this class and reported **14 out of 62, of which 8 pure**, against my
10 out of 35. I **re-ran instead of accepting**, with a script that demands an absolute root and
prints it — their first measurement of this same class was wrong because the shell had
inherited the cwd of a worktree, and mine had been written without declaring the predicate.
[`caption_census.py`](../../../framework/scripts/caption_census.py), predicato esplicito:
`inbody = |{fig : fig ∈ descendants(body)}|` contro `tot = |{fig : fig ∈ descendants(article)}|`.

**Measurement stable across two runs, root `<REPO_ROOT>`:**

| | |
|---|---|
| parsable XML surfaces | **34** (35 files, 1 not parsable) |
| tutte le didascalie dentro `<body>` | 22 |
| **all outside — the pure class** | **7** |
| alcune fuori | 2 |
| nessuna figura | 3 |

**On what matters we are identical.** La classe pura dell'Orchestrator elenca esattamente i miei
sette nomi: `21318118` · `22193544` · **`23370280`** · `24308844` · `27551470` · `31340538` ·
`33255508`. Nessuna divergenza dove il difetto morde.

🔴 **And their pointer is the most useful contribution of the message:** `PMID23370280_Salah2013_PMC.xml`,
**6 figures out of 6 outside the body**, is the paper to which the state attributes the ITCH stabilisation and
che nessuno ha letto. Chi lo aprirà con un estrattore delimitato non vedrà una sola didascalia —
sullo stesso filone dove stanotte una didascalia («Hypothetical») è diventata il reperto centrale.

**Where the two measurements diverged — RESOLVED, and the cause is one character.** *(Updated a few hours
later: the Orchestrator published the predicate, and publishing it was enough to close the question.
The paragraph that follows is kept as it was written, because the reasoning that led to the
richiesta è il reperto; la risoluzione viene dopo.)*

La loro riga «parziali» contiene `27308504`,
`32581702`, `34268881`, `36779245`, `39416860`, which the predicate above gives as **entirely inside the
body** (1/1, 4/4, 11/11, 4/4, 1/1). I tried to reconstruct their definition and
falsificata una: su `34268881` i `<graphic>` sono **12** contro 11 `<fig>`, quindi contare le
grafiche spiegherebbe quel caso — **ma non `36779245`, dove `<graphic>` e `<fig>` sono entrambi 4.**
I do not know which predicate produces 14, and **I do not assume it**: let whoever measured publish the predicate,
come io ho dovuto pubblicare il mio. *Due conteggi che non nominano la propria definizione non
sono in disaccordo — non sono ancora confrontabili.*

🔴 **And the predicate, once published, contained the answer: `re.findall(r"<fig\b|<figure\b", …)`.**
**`<fig\b` matches `<fig-count>`** — after `fig` comes a hyphen, which is a word boundary,
so `\b` is satisfied. `<fig-count>` is a JATS metadata counter: it lives in `<article-meta>`,
cioè **sempre fuori dal corpo, sempre esattamente uno**. Riprodotto qui in modo indipendente prima
of accepting it: on all five contested files `fig-count` is **1 in `<article-meta>` and 0 in
`<body>`**, e quel predicato applicato all'intero `files/` classifica come «parziali» esattamente
**7** file. La classe «alcune fuori» dell'altra misura va a **zero**, e questa classificazione
holds intact. **Canonical number: 9 out of 34, of which 7 pure.**

**Two things worth keeping separate, because they teach the opposite of each other.**
La ricostruzione che avevo tentato — contare i `<graphic>` — **era falsa**, e l'avevo falsificata
myself on `36779245` instead of stopping at the case that added up. Not having assumed a plausible
resolution is what left room for the true one. And the true cause is **the same class of
`CC-` dentro `OCC-`**: una forma sintatticamente valida che punta alla cosa sbagliata, invisibile
a qualunque controllo che verifichi soltanto che il conteggio sia ben formato. **Un conteggio
plausibile non è un conteggio verificato**, e la differenza non si vede mai dal risultato — solo
dal predicato.

**On the population, the disagreement is instead one of category and it closes here.** They count 62 =
35 XML + 27 HTML. **This question cannot be put to an HTML:** a page has exactly one
`<body>` and everything is inside it by construction, so «figures outside the body» is neither true nor
false — it is undefined. The 27 HTML surfaces must be counted separately and with another question (*is the
caption reachable?*), never added to the denominator of this one. Adding them lowers the
percentage of a risk class by diluting it with cases that cannot belong to it.

**Correction to my original number, and it is not a rounding.** I had written «10 out of 35».
It is **9 out of 34**: the tenth was `23435430`, which is in `/tmp` and **not in the shared `files/`**, and
the denominator included a file that could not be parsed. I counted together a corpus artefact and
a working artefact — exactly the boundary that [[CLAUDE]] requires one not to cross, got wrong
by me in the very line that was teaching that boundary.

- **Additional operational consequence:** `PMID42395553_PMC.xml` is not of this class and is worse —
  9 586 byte, **nessun `<body>` e nessuna `<fig>`**: metadati soltanto, come `18487609`. È una
  classe distinta, *«superficie assente travestita da superficie»*, e va censita da sé.

---

> 🔴 **Merge note, 2026-08-11 (fourth branch).** The block that follows allocates `091`–`095`, and
> l'autore lo aveva dichiarato. `DL-META-091` è nominata **sei volte** dentro la catena hash
> of the receipts, so it stays where it is.
>
> The two entries of the previous block moved from `DL-METH-091/092` to `096/097` — but see the
> correction just above: `DL-METH-` and `DL-META-` are **different families** and did not collide.
> The move was not needed. It is recorded rather than deleted because the way in which a
> false premise propagated through three merge notes is worth more than the premise.

---

### 🔴 DL-META-091 — Johannsen 2018 was never read, and the model rests on it 21 times

> **Allocation:** 091–093 sono miei (sessione A, 2026-08-10 sera). 084 e 089 restano i buchi
> dichiarati in precedenza; 083 è di B.

- **Status:** open · **Tag epistemico:** `DATO` sul censimento, `INFERENZA` su cosa comporta.
- **How it emerged — and the point is *how*, not *what*.** I did not look for it. I was recording the
  receipt of `PMID 32581702` and had written `references: not_read`. **The ledger writer
  refused**: a `complete_fulltext_read` cannot leave a section unread. Enumerating the
  `<ref-list>` è costato due minuti — 50 referenze, 22 WWOX-dirette — e incrociarle contro ogni
  receipt of all six branches produced nine papers invisible to the reading plan (`FT-057`).
  Uno di quei nove è **Johannsen 2018, `PMID 29808465`**.

- 🔴 **The census, measured and not estimated:**

  | dove | quante volte |
  |---|---|
  | `discovery_ledger_current.md` | **21** occorrenze |
  | `claim_registry_current.md` · `paper_registry_current.md` · `disease_model.md` | presente |
  | `dismissal_ledger_current.md` · `therapeutic_hypotheses_ledger_current.md` | presente |
  | `analysis/proteostasis_rationale.md` | presente |
  | **ricevute full-text, su `main` · `lettore` · `lettore-b` · `mirror` · `evidence-index` · `codex`** | **0** |

- 🔴 **What exactly rests on it.** The datum the model imports from Johannsen is
  *«Q230P → trascritto normale, proteina assente»*. **È la base dell'intera traccia di
  proteostasis**: it is what makes Q230P a functional amorph instead of a hypomorphic missense, and it
  is the reason why the reference genotype is read as «closer to null/null than to
  quei fratelli» (`DL-MECH-037`, e la riserva a riga 819 di questo ledger). Se quel dato fosse
  qualificato — un solo paziente, una sola condizione, un anticorpo, un'unica frazione — nulla
  of what follows from it would change *sign*, but everything would change *strength*.

- **`PREMISE_TAG`:** 🔴 `PREMISE: DEFAULT_FROM_TEXTBOOK` — non perché il dato sia dubbio, ma
  because **nobody in this system has seen the figure that shows it.** It is the pure case of
  `UNREAD_PREMISE`: a premise that has crossed the whole canonical state without ever passing
  through the gate that exists for premises.
- **`REVIVAL_TRIGGER` / closing condition:** leggere `PMID 29808465` per intero, con
  inspection of the figure showing transcript and protein, and verify **(a)** that the datum is
  su Q230P e non su un'altra variante SDR, **(b)** con quale n e in quale materiale, **(c)** se
  il trascritto normale sia stato misurato o inferito.
- **Interconnections:** `FT-057` · `FT-002` · `DL-MECH-037` · `DL-BIO-090` · `DL-BIO-085` ·
  [[dismissal_ledger_current#🩸 DEFAULTS THAT BIT US|DEFAULTS THAT BIT US]] · `analysis/proteostasis_rationale.md`.
- **Declared destination:** **priorità di lettura**, non commit candidate. Non c'è nulla da
  promote until the paper is read; there is reading to do.

#### 🔴 APPEND-ONLY CORRECTION, same evening, after trying to read it — **the alarmist half of this entry was wrong**

Ho tentato la lettura un'ora dopo aver scritto quanto sopra. Due risultati, e il secondo
ribalta il primo.

**(a) It is not readable, and not just since today.** `PMID 29808465` — *Neurogenetics* 19(3):151-156,
Springer. `pmcid: null` · `inPMC: N` · `isOpenAccess: N` · Unpaywall `is_oa: false`,
`oa_status: closed`, `has_repository_copy: false`, `oa_locations: []` · no local artefact.
🔴 **Deliberate wording: I could not retrieve it by these routes, not «it is
irretrievable».** So the 47 citations are nobody's oversight: **the paper was never
available to those who cited it.** The datum entered from the abstract, which is where it is.

**(b) 🔴 And the canonical state treated it better than this entry implied.**
I verified instead of assuming, and the model **already carries** every qualification that counts:

| ciò che temevo | ciò che lo stato dice davvero |
|---|---|
| that «protein absent» was read as degradation | `disease_model.md`: **MAJOR inversion `WM v2.1 → v3.0`** that *withdraws* the equation `mRNA normale + proteina assente = degradazione post-traduzionale`, citing Johannsen's two alternatives |
| that the mechanism was taken as resolved | **`DL-MECH-029`**, whose very title is *«Q230P: normal transcript, **protein not detected**; translational versus degradative cause unresolved»*, and which carries *«cause ∈ {impaired_translation, insolubility, premature_degradation} not discriminated»* |
| that «absent» was read as zero | *«"absence" on the Western blot is a sensitivity limit, not an absolute zero»* |
| that the fibroblast was read as a neuron | *«protein stability may be tissue-specific (a fibroblast is not a neuron)»* |
| that function after restabilisation was assumed | *«⚠️ Critical assumption still open … Johannsen does not test it»* |

**This is the system working**, and it must be said with the same force with which I sounded
the alarm. A premise imported from an abstract was qualified better than many imported
from complete reads.

**(c) The defect that REMAINS is not the content: it is the evidence class, and it lives on a rejection.**
`dismissal_ledger_current.md` `DIS-003` — *«Boosting WWOX expression» → ✅ REJECTION THAT
HOLDS* — dichiara come premessa portante: *«Johannsen 2018 — normal transcript, protein absent
in fibroblasts homozygous for Gln230. ✅ `PREMISE: DATO` (direct measurement, exact variant)»*.
🔴 **`direct measurement` of a measurement that nobody here has ever seen.** The content is right;
l'etichetta afferma un atto — aver consultato la fonte primaria — che non è avvenuto. E lo fa
sotto un **rifiuto**, che è la classe asimmetrica: un falso positivo viene testato e muore, un
falso negativo è silenzioso, permanente e auto-rinforzante.

**(d) Two discrepancies that only the abstract makes visible**, entrambi piccoli e entrambi del tipo che
un'etichetta `DATO` nasconde:
- l'abstract dice *«Functional WWOX analysis was performed in fibroblasts of **one patient**»* —
  su **due** sorelle. Lo stato scrive «in fibroblasts homozygous for Gln230» **senza l'n**;
- the abstract offers **two** alternatives — *«impaired translation **or** premature degradation»* —
  whereas the ledger writes **three**, adding `insolubility`. It is a defensible addition (an
  insoluble one disappears from the soluble fraction of a western) but **it is not what the author says**,
  e siede in uno `Statement causale` accanto alla citazione.

🔴 **And the therapeutic consequence that the «impaired translation» branch brings with it, which I do not
find stated anywhere:** if the protein is **never synthesised**, there is
nothing to stabilise. A proteostatic strategy addresses only one of the two authorial branches.
`DIS-003` rejects boosting expression *because* the bottleneck is downstream — but if the
collo di bottiglia fosse la traduzione, «a valle della trascrizione» e «stabilizzabile» non
are the same thing. **The rejection could be right for one reason and wrong for
the other**, and the only way to know is the figure that nobody has seen.

- **`REVIVAL_TRIGGER` aggiornato:** ottenere il PDF per via istituzionale e guardare **il
  western**: how many lanes, which loading control, which exposure, whether the signal is
  absent or below threshold, and whether the qRT-PCR is on a single amplicon. Whoever has Springer access should
  get it — it is the single retrieval with the highest yield in this queue.
- **Reclassification proposed, not applied** (tocca un rifiuto in stato canonico, quindi
  spetta a chi possiede il gate): `DIS-003` da `PREMISE: DATO (direct measurement)` a
  **`PREMISE: DATO — abstract-only, primary source never retrieved`**, con il rifiuto che
  *remains valid* and its label stopping asserting an act that did not happen.

- 🔴 **`REVIVAL_TRIGGER` proposed for `DIS-003`, which today declares none on the mechanism:**
  > *«Un western che discrimini traduzione da degradazione su fibroblasti Q230P — pulse-labeling
  > of nascent synthesis, or proteasome/lysosome inhibition with recovery of the signal —
  > reopens `DIS-003`. If the bottleneck is synthesis, "boosting expression" is not
  > rifiutato dalla stessa ragione con cui è rifiutato oggi.»*

  The current rejection rests on *«the bottleneck is downstream»*: true, but **it covers two
  mechanisms with opposite therapeutic consequences.** It can be right for one and wrong for
  the other, and as long as the trigger does not name it the distinction has no way to wake it.
  The current `REVIVAL_TRIGGER` of `DIS-003` concerns only the compound-heterozygous case, that is, the
  *generalisability* of the datum, not the **mechanism** that the datum leaves open.

- **Attribution note, corrected twice in ten minutes and worth recording.** I had
  written that the disjunction was on `DL-MECH-034`: wrong, that one is the Warburg in the
  organoidi. L'Orchestratore ha corretto in `CLAIM 019`: **sbagliato anche quello.** È
  **`DL-MECH-029`**, il cui titolo *enuncia* la disgiunzione. Due attori hanno sbagliato lo
  same pointer in different directions, and only the third check — `awk` on the heading that
  precedes the line — gave the answer. *Citing an identifier from memory is the same class
  di errore del locator non verificato, applicata alla nostra stessa scrittura.*

---

### 🔴 DL-MECH-092 — `p.R264Ter` is not a null until someone measures: it truncates **after** the MTS and **before** the catalytic site

- **Status:** open · **Tag epistemico:** `DATO` sulla posizione (pannello 1G di `PMID 32581702`),
  `INFERENZA` on the two biologies that follow from it.
- **The fact.** Il pannello 1G colloca `p.R264Ter` in rosso al confine C-terminale del blocco
  **MTS**, immediately before the `Loop` and the `Catalytic Site`, on a protein of 414 residues.
  Il paper dichiara la disgiunzione e non la risolve: *«resulting in a loss of normal Wwox
  function either through protein truncation (and disruption of the active C-terminal
  short-chain dehydrogenase/reductase SDR domain), or nonsense-mediated mRNA decay»*. No
  western, no transcript quantification, no patient material.
- 🔴 **Why the two branches are not interchangeable.** If the transcript is degraded by NMD, the
  prodotto è **assenza**. Se sfugge all'NMD, il prodotto conserva **WW1, l'NLS, WW2, il sito
  NADP and the entire mitochondrial targeting sequence**, and loses only catalysis and what is
  downstream of it: that is, a **catalytically dead Wwox that still reaches the mitochondria and still
  presents both WW domains to PPXY partners**. These are two different diseases — and two problems
  terapeutici opposti: *un'assenza non si può stabilizzare; un interattore morto-ma-presente
  potrebbe non doverlo essere.*
- **`PREMISE_TAG`:** 🔴 `PREMISE: DEFAULT_FROM_TEXTBOOK` — «variante nonsenso ⇒ null». È la
  same unmeasured premise on which rests the null/missense classification of Oliver 2023
  (`PMID 36779245`), dove una delezione intronica viene codificata `null` per convenzione.
  Added to `DL-BIO-090` — «missense» is not a functional class — what remains is that **neither of the
  due classi del sistema a tre classi è definita da una misura.**
- **`REVIVAL_TRIGGER`:** qualunque dato proteico su un allele nonsenso WWOX — western su
  patient material, or a model expressing the truncate — decides the branch.
- **Interconnections:** `FT-002` · `FT-057` · `DL-BIO-090` · `DL-META-091` · manifest
  `PMID32581702.json` entries[6], entries[7].
- **Declared destination:** **materiale per un commit candidate**, come qualificazione di
  premessa e non come nuova affermazione.

---

### DL-META-093 — Three ways in which a paper's summary is not its data, all three in the same article

- **Status:** open · **Epistemic tag:** `DATO` — all three verified against the panels.
- **Why a single entry for three findings:** because they are the same thing seen from three sides, and
  perché tutti e tre sarebbero passati inosservati leggendo solo il testo corrente.

  | # | il testo dice | il pannello mostra |
  |---|---|---|
  | 1 | *«altered distribution of BrdU-positive cells»*, without numbers | **8 zones out of 10** significant, with zone 2 going from ~810 to ~70 cells/mm² — **an order of magnitude**, the largest effect in the paper |
  | 2 | the abstract attributes the transcriptomic finding to the **progenitors** | in the progenitor panel the labelled genes are **grey or green below threshold**; they are red only in the **neuron** panel |
  | 3 | the Discussion says *«significantly reduced expression»* | the significance axis **cannot be reconstructed**: threshold at ~0.83 on an axis that declares itself `-Log10 p`, that is p≈0.15, and points above 1.0 that a NOISeq probability cannot take |

- 🔴 **The inversion of emphasis is the general finding.** The effect the text puts in the front
  line (Satb2, ~one third, two asterisks) is **much smaller** than the one it dispatches in six
  words (BrdU, 8/10, ~11×). It is not dishonesty: it is that the text tells the story the author
  is arguing, and the panel contains what the experiment produced. **Whoever reads
  only the text inherits the author's emphasis in place of the author's data.**
- **Operational corollary, and it goes beyond this paper:** the panel coverage rule does not
  serve to «find more». It serves because **the running text is a selection made by someone
  altro con un obiettivo diverso dal nostro.**
- **Interconnections:** `FT-002` · `DL-BIO-085` · manifest `PMID32581702.json` entries[2], [3],
  [10], [11], [20] · l'istruzione permanente dell'Orchestratore del 2026-08-10 sulla copertura.
- **Declared destination:** **materiale per un commit candidate** e argomento a favore della
  regola di copertura, misurato invece che asserito.

---

### 🔴 DL-MECH-094 — The organoid "Warburg" signature is confounded with the differentiation defect that the paper itself declares in the figure title

> **Allocation:** 094 è mio (sessione A, 2026-08-10 sera). Vedi `DL-META-091` per l'allocazione
> 091–093.

- **Status:** open · **Tag epistemico:** `DATO` sulle due citazioni, `INFERENZA` sul confondimento.
- **What it qualifies:** `DL-MECH-034`, which carries the OXPHOS↓/glycolysis↑ signature of `PMID 34268881`
  as the closure of the caveat *«the Warburg phenotype is documented in MEFs and in cancer, never in the
  WWOX-deficient neuron»*, and with it the WWOX-specific rationale of the ketogenic diet.

- ✅ **First, what I do NOT contest, because the state already says it and says it well.** `DL-MECH-034`
  dichiara esplicitamente **`Belief: medio sul salto trascrittoma→flusso metabolico
  («l'espressione genica non è il flusso: servirebbe Seahorse/fluxomica»)`**, dichiara l'n basso
  (WT n=2, KO n=4), nomina la tecnica come trascrittomica e rimanda a `DL-BIO-008`, la
  contraddizione sul lattato. **Il salto trascrittoma→flusso era già sotto controllo.** Arrivavo
  to flag it and I found it written better than I was writing it.

- 🔴 **What I instead do not find anywhere: the alternative explanation is in the title of the
  figure the datum comes from.** The section that produces the metabolic signature is titled —
  verbatim — *«Cerebral organoid RNA sequencing revealed **major differentiation defects**»*, e
  l'arricchimento glicolitico compare dentro un elenco di vie **dello sviluppo**:

  > *«marked enrichment was seen in pathways related to regionalization, neuron fate commitment
  > and specification, axis specification (ventral–dorsal and anterior–posterior), and
  > **glycolysis and gluconeogenesis**»*

  mentre l'altro braccio della firma è:

  > *«inhibition of processes related to ATP synthesis‐coupled electron transport and
  > **oxidative phosphorylation**»*

- **The inference, and why it is not nitpicking.** Neural progenitors are **glycolytic**; the
  maturazione neuronale comporta uno **switch verso la fosforilazione ossidativa**. È biologia
  of basic development. A tissue that the paper itself describes as **immature and with
  defective differentiation** will for *that* reason produce a transcriptome with OXPHOS↓ and
  glycolysis↑. **The metabolic signature is therefore the expected phenotype of immaturity, and is not
  separabile — con questi dati — da un ruolo metabolico di WWOX.**

- **`PREMISE_TAG`:** 🔴 `PREMISE: DEFAULT_FROM_TEXTBOOK` sulla premessa non scritta *«un
  trascrittoma OXPHOS↓/glicolisi↑ in questo tessuto riflette un assetto metabolico
  WWOX-dependent»*. The competing explanation is not exotic: it is the main thesis of the paper.

- 🔴 **Consequence for the discriminating experiment, which is the operational part.** `DL-MECH-034`
  rightly proposes **Seahorse OCR/ECAR on the WWOX-KO organoids**. But a Seahorse on organoids
  KO contro WT alla stessa settimana di coltura **riprodurrebbe lo stesso confondimento**: se i
  KO sono developmentally più giovani, misurerei l'immaturità e la chiamerei metabolismo.
  L'esperimento deve essere **appaiato per stadio di differenziamento**, non per età di coltura —
  per esempio normalizzando su marcatori di maturazione, o confrontando popolazioni cellulari
  ordinate anziché organoidi interi. Senza quel controllo, un risultato positivo non
  discriminerebbe le due ipotesi.

- **What would falsify it (in favour of `DL-MECH-034`):** an OXPHOS↓/glycolysis↑ signature that
  persista **dopo** appaiamento per stadio; oppure la stessa firma in un sistema WWOX-carente
  *without* a differentiation defect — which is precisely what the MEFs and the oncological models
  of `DL-MECH-020` offer, and which makes that corpus more probative than the current entry lets one
  intendere, non meno.

- 🔴 **Provenance note, and it is not secondary.** `DL-MECH-034` dichiara *«full text letto
  in full»*. **The receipt ledger does not support it:** the only receipt for
  `PMID 34268881` is `FTR-20260726-34268881-01`, `partial_fulltext_read`, with a `source_locator`
  that points to the **paper registry**, **no fingerprint** and all slots at `unknown_legacy` —
  one of the twenty-three reconstructions of 26 July. The structured surface (`PMC8350905`, CC BY)
  **existed and had not been retrieved**; l'ho recuperata in questa sessione. Le due citazioni
  qui sopra sono le prime di questo paper verificate contro un artefatto impronta-to.

- **Interconnections:** `DL-MECH-034` · `DL-MECH-020` · `DL-BIO-008` · `DL-BIO-085` · `FT-059` ·
  [[therapeutic_hypotheses_ledger_current#HYP-20260709-01 — Ketogenic diet with a WWOX-specific rationale (not merely an empirical antiseizure measure)|HYP-20260709-01]] · [[meta_metabolism_current]].
- **Declared destination:** **materiale per un commit candidate**, come qualificazione di
  `DL-MECH-034` e come **correzione dell'esperimento discriminante**. Non tocca il verso della
  conclusione: tocca ciò che serve per stabilirlo.

---

### 🔴 DL-THER-095 — ITCH **raises** WWOX abundance, and no canonical file says so: `DIS-003` has a downstream handle it never named

- **Status:** open · **Tag epistemico:** `DATO` sulle misure di Abu-Odeh 2014, `INFERENZA` sulla
  convergenza terapeutica.
- **Fonte:** `PMID 24550385` — Abu-Odeh et al. 2014, *J Biol Chem* 289(13):8865-8880. Letto il
  2026-08-10, receipt `FTR-20260810-24550385-01` (`partial_fulltext_read`: full text,
  pannelli non ispezionati), manifest `PMID24550385.json`, 13 locator, `MANIFEST STRICT PASS`.
  **First reading of this paper in this corpus from its primary source.**

- ✅ **What the state already knew** — and it must be said first, because it is the third time tonight. The
  linkage e il sito ci sono: `DEFAULTS THAT BIT US` porta `D-01` *«polyubiquitination →
  proteasome»* as a falsified default, and `DIS-001` was reopened exactly on this
  biologia, con la nota corretta che **inibire ITCH sarebbe sbagliato** (si toglierebbe a WWOX
  the DDR function via ATM; ITCH is promiscuous, `Itch⁻/⁻` mice are autoimmune).

- 🔴 **What is not there: the sign.** *(Title corrected in an append — see the note at the end of the entry:
  la prima stesura diceva «in nessuno dei 18 punti in cui ITCH compare» e «tutte le menzioni»,
  and neither of the two measurements was what it declared itself to be.)* The three measurements, from the source
  primaria:

  | esperimento | risultato, verbatim |
  |---|---|
  | CHX chase, sovraespressione | *«Expression of ITCH in the presence of CHX **extended the half-life** of WWOX as compared with CHX alone»* |
  | MEF `Itch⁻/⁻`, livelli | *«We found that WWOX levels were **decreased** in Itch[⁻/⁻] mouse embryonic fibroblasts»* |
  | MEF `Itch⁻/⁻`, emivita | *«WWOX **half-life is shorter** in the absence of ITCH»*, p < 0.001 |
  | inquadramento degli autori | *«ITCH ubiquitinates WWOX **independent of degradation**»* · *«coexpression of WWOX and ITCH **stabilizes** WWOX levels»* |

  Guadagno **e** perdita di funzione, per livello **e** per emivita, in cellule non trasfettate
  for half of the measurements. It is not an overexpression artefact.

- 🔴 **The consequence, and it is the reason why this entry is `DL-THER` and not `DL-MECH`.**
  `DIS-003` — *«Boosting WWOX expression» → REJECTION THAT HOLDS* — rifiuta di alzare
  transcription/translation **because the bottleneck is downstream**. But «downstream» is not a
  luogo vuoto: **l'ubiquitinazione K63 mediata da ITCH è una maniglia a valle sull'abbondanza di
  WWOX**, that is, precisely the branch that that rejection leaves open and does not name.

- **`PREMISE_TAG`:** `PREMISE: DATO` sulle tre misure (fonte primaria, letta, citazioni
  verified against a fingerprinted artefact) · `PREMISE: INFERENZA` on the transfer to the genotype
  di riferimento, che **non è dimostrato**: Abu-Odeh lavora su WWOX wild-type in HEK293 e MEF,
  non su Q230P, e non testa se un allele destabilizzato risponda alla stessa via.

- 🔴 **The convergence, which is the operational part.** Whether ITCH is a lever for the genotype
  riferimento dipende dalla disgiunzione che `DL-META-091` non ha potuto risolvere:

  > **degradazione prematura → una leva stabilizzante è on-target · traduzione impedita → non
  > is nothing to stabilise.**

  Quindi **il western che discrimina traduzione da degradazione su fibroblasti Q230P decide
  even if ITCH is a lever.** It is the same retrieval already indicated as the most profitable in the
  queue — the Johannsen PDF, `PMID 29808465`, closed access. **Two open premises, a single
  measurement.** An experiment that resolves two ledger entries is worth more than two that resolve one
  each, and it is the reason why this convergence has to be written and not left implicit.

- **What is NOT proposed.** Non inibire ITCH — `DIS-001` ha già ragione su questo. E non si
  propone *nulla* come candidato terapeutico: la direzione plausibile sarebbe **aumentare** o
  mimare l'ubiquitinazione K63 su WWOX, che oggi non ha un agente, non ha un readout proximale
  e non ha dati CNS/pediatrici. Resta ipotesi nei ledger, come impone `mission.md`.
- **`REVIVAL_TRIGGER` / closing condition:** ① il western che discrimina i due rami su
  Q230P; ② a measurement of WWOX-Q230P abundance as a function of ITCH activity, which is
  l'esperimento che trasferisce — o no — Abu-Odeh al genotipo di riferimento.
- **Interconnections:** `DL-MECH-083` (premessa chiusa) · `DL-META-091` · `DIS-001` · `DIS-003` ·
  `D-01` in [[dismissal_ledger_current#🩸 DEFAULTS THAT BIT US|DEFAULTS THAT BIT US]] · `FT-060` · `FT-057`.
- **Declared destination:** **materiale per un commit candidate.** Tocca un rifiuto canonico
  (`DIS-003`) by adding to it a branch it does not name, so the promotion belongs to whoever owns the
  gate.

#### 🔴 ADDENDUM 2026-08-11 — the corollary on NON-SELECTIVITY is `NON ANCORATO`, and I declare it myself before someone else finds it

From `PMID 23370280`, read on 11 August, the corollary had emerged:

> **alzare l'attività di ITCH per stabilizzare WWOX aumenterebbe insieme la degradazione
> ITCH-mediated, of its other targets — ΔNp63α and p73. A lever on ITCH is not selective for
> WWOX.**

Poggia sul **frame di competizione WW1** — WWOX che compete con altre proteine WW per bersagli
common PY — which `23370280` cites as already established and whose **primary source is `PMID 16061658`**
(Aqeilan 2005, WWOX e YAP competono per ErbB-4).

🔴 **That source cannot today carry a verifiable citation.** Screening dell'11 agosto,
receipt `FTR-20260811-16061658-01`, `retrieved_not_read`: nessun deposito PMC, nessuna copia in
repository, e il text layer del PDF locale è **`SUSPECT`** — `µ` diventa `A` sedici volte,
**`p73β` diventa `p73h` sette volte**, `×` è un byte di controllo. Superficie **rifiutata**, non
riparata.

**The exact classification is `NON ANCORATO`, and it is neither `rifiutato` nor `confermato`:**

| stato | significato |
|---|---|
| confirmed | a verified locator exists that supports it |
| **not anchored** | **la proposizione resta plausibile e non esiste oggi un locator che possa sostenerla** |
| rifiutato | esiste evidenza contraria |

Il corollario **non è sbagliato**: `23370280` lo enuncia in proprio (*«WWOX can compete with
other WW domain-containing proteins, like YAP and ITCH, for binding common target proteins, such
as ErbB4 and p73»*, verificato contro artefatto impronta-to) e quella citazione **è** ancorata.
What is not anchored is the **source of the frame**, that is, the original demonstration that the
competizione avviene davvero al WW1. Chi userà il corollario deve sapere che poggia su una
citazione secondaria.

- **What would anchor it:** ① aggiudicazione di pagina su `16061658` secondo la 5e — decisione
  dell'operatore, oggi **fuori mandato e non revocata**, e quindi non presa; oppure ②
  `PMID 12514174` (Chang 2003, JNK1/WOX1), which the 11 August preflight finds to be **hybrid open
  access with a PDF at the publisher** — but it is a JBC PDF from 2003, a contemporary of the one just rejected, and
  va **schermato prima** di essere considerato una lettura.
- 🔴 **What would NOT anchor it, and this must be said because it was the candidate indicated:** `PMID 18487609`
  (Aqeilan 2008, postnatal survival and bone metabolism). Its local PMC HTML is a
  **clean and readable** surface — 67 363 characters, `×` 10 · `α` 3 · `β` 5, zero control
  C0 — ma il paper **non contiene il frame**: `WW1` 0 · `ITCH` 0 · `competition` 0 · `ErbB` 2.
  **It closes the multi-hop gate of `FT-062`; not yet this inference.** The two things have been
  confuse una volta e non devono esserlo di nuovo.

Avevo scritto: *«ITCH compare **18 volte** e **ogni** menzione lo tratta come qualcosa da
inibire»*. Entrambe le metà sono difettose e in modi diversi.

- **The 18 were lines, not occurrences**, and on four files chosen by me. Measured on the whole of
  `disease-models/wwox/`: **175 occorrenze in 24 file** — che però includono i seed del corpus,
  the logs and the manifest that I have just written myself, that is, things that are not statements of the state.
  L'Orchestratore ne ha misurate 46 in 101 file. **Tre numeri, tre strumenti, nessuno
  reproducible** — the same shape as this morning's «6.5× versus 4.7×».
- **«Every mention» was a generalisation that I had not verified**, e non potevo: non le
  read them all. The state carries at least one explicit caution, in the paper registry:
  *«meccanismi di degradazione **regolata**, non controllo-qualità di proteina misfolded: **non
  assumere** che inibire ACK1/ITCH salvi Q230P»*, e `DIS-001` dice la stessa cosa meglio.

🔴 **But the proposition that counts survives, and it is now tested instead of counted.** I searched
the state for a sentence giving the **direction** — ITCH *increasing* the abundance or half-life
of WWOX — and **every single hit is text written by me tonight** (`FT-060` and this entry).
L'unico altro riscontro parla della stabilizzazione di WW1 da parte di un'altra interazione, non
of ITCH.

**And the two propositions are not the same:** *«do not assume that inhibiting helps»* is **agnostic**;
*«inhibiting plausibly harms, because ITCH lengthens the half-life of WWOX»* has a **sign**. The
caution already present could not say the second, because the sign was not known here.

**The lesson is not "verify more before raising the alarm" — it is that the alarm and the finding must be
separated in the text, because it is the title that travels.** A count in the title invites one to
check the count; the substantive proposition sits underneath and survives. Third time
stasera che arrivo con un titolo troppo forte su un nucleo che regge — Johannsen, Steinberg,
questa. Le tre correzioni restano accanto ai rispettivi reperti invece di essere cancellate.

---

> **Merge note, 2026-08-11 (fifth block).** La voce che segue arriva da un altro ramo e
> allocates `DL-METH-093`. **It does not collide** with `DL-META-093` above: the numbering of this
> ledger è **per famiglia** — `DL-BIO-001`, `DL-MECH-001`, `DL-MOL-001` e `DL-REPO-001`
> have coexisted from the start — and `METH` and `META` are different families. No renumbering.
>
> It is worth remembering because three earlier merge notes in this file had asserted the
> contrario, e su quella premessa falsa erano state fatte rinumerazioni non necessarie.

---

### DL-METH-093 — **The three-link chain: the claim is firmest where provenance is thinnest, and it crosses different laboratories**

- **Classification:** `DATO` on the three quotations, verified character by character against three fingerprint-verified artefacts; `INFERENZA` on the generalisation to literatures other than this one.
- **Fonti:** `PMID 23435430` (Santini, *Oncogene* 2014, `FTR-20260811-23435430-01`) · `PMID 25331887` (Abu-Odeh, *PNAS* 2014) · `PMID 27308504` (Hazan, *Mol Cell Oncol* 2015).
- **The finding, in three lines.** *Santini*: Ser161 is a **`putative`** target site, and the mechanism is *«pull down experiments **allow to speculate** that S161 phosphorylation destabilizes the inhibitory intramolecular interaction»*. *Abu-Odeh*, citing it: *«After DNA damage, ATM positively **regulates** the ligase activity of ITCH **(42)**»* — neutral verb, hedge dropped, **citation kept**. *Hazan*, the Author's View: *«Activated ATM **phosphorylates** and positively regulates the ligase activity of ITCH»* — **the specific molecular verb appears for the first time, inside a model figure, and the citation disappears.**
- 🔴 **Why it is more than `DL-METH-091`.** That one was a phenomenon *inside one laboratory*: the same authors reformulating their own paper. This one **crosses three laboratories** and shows that the degradation of modality is a property of the **citation path**, not of the psychology of a group. And it has a measurable shape: **the statement is firmest exactly where the provenance is thinnest.** The most specific verb coexists with the total absence of a reference.
- **What Santini actually measures, because the verb «phosphorylates» claims more.** No phospho-S161 antibody, no in vitro kinase assay with recombinant ATM, no mass spectrometry. The evidence is a **pan-phosphoserine** blot on immunoprecipitated ITCH that an ATM inhibitor reduces — Fig 4A, which **contains no ATM-negative lane at all** — plus an S→A mutant that stops responding to ATM. It is a strong genetic argument that S161 is *necessary*; it is not a *measured* phosphorylation on that residue.
- **Three qualifications that the downstream model does not import**, all in print in the source: (1) the activation is **a pulse that then reverses**; (2) **it does not reach all substrates** — p73 does not change, and **WWOX is not among those tested**, so the transfer assumes that WWOX behaves like c-FLIP-L and not like p73; (3) **the chain type is never determined** — no linkage-specific antibody in eight figures, and every measured outcome is **degradative**, whereas on WWOX the claim is K63 and stabilisation. It is not a contradiction, because the substrates differ: **it is the reason why the arrow cannot be imported with its outcome attached.**
- **Operational consequence:** no canonical claim on «ATM activates ITCH» may carry the verb *phosphorylates* without declaring `PREMISE: INFERENZA_DA_MUTAGENESI`. And the ATM→ITCH→WWOX node remains **`PREMISE: NON RISOLTA` on the chain type**, not on the direction.
- **REVIVAL_TRIGGER:** a phospho-S161 antibody, a mass spectrometry that localises the site, or an in vitro assay with recombinant ATM would close the first link. For the third, an experiment measuring the chain built by ITCH on WWOX in the presence and absence of ATM.
- **Falsification of the generalisation:** a third chain, in a different literature, where the verb is maintained or is hedged along the hops.
- **Interconnections:** `DL-METH-091` · `IMPORTED_PREMISE_ATTRIBUTION_GATE` · `DEFAULTS THAT BIT US` `D-01` · `FT-060` · `FT-061` · [[epistemic_discipline]] · [[gold_is_in_the_details]].

#### And a source-parity note that stands on its own

Santini's laboratory has **zero papers on WWOX** — measured, not presumed: `Santini S[au] AND WWOX` → **0**. The paper is on Ataxia Telangiectasia, ITCH and liver damage. One gets there **only** from entry 42 of the bibliography of `25331887`: it appears in no WWOX query and in no citing bibliography that this corpus holds. And yet its single result is **the load-bearing arrow of a WWOX model drawn two papers further downstream**. A premise under a WWOX scheme, supplied by a group that has never studied the gene.

And there is a bridge this corpus did not have: A-T **is** a cerebellar neurodegeneration, and the authors close by hypothesising that ATM deficiency deregulates **Gli-1** — an ITCH substrate, a Hedgehog effector, downregulated during cerebellar differentiation. The WWOX-related disorder includes **SCAR12**, a spinocerebellar ataxia. ITCH sits between the WWOX-DDR axis we are reading and a cerebellar axis we have not opened. `ESPANSIONE`: nobody measures WWOX, Gli-1 and cerebellum together here.

---

> **Merge note, 2026-08-11 (sixth block).** The three entries that follow arrive from another
> branch and allocate `DL-MECH-096`, `DL-META-097`, `DL-META-098`. **None collides**: the
> numbering is per family, and `MECH`, `META` and `METH` are distinct families — `DL-METH-096`
> and `DL-METH-097` stay where they are. Verified: every `09x` identifier is unique within its
> own family.
>
> 🔴 **But three families whose names differ by one or two letters are a reading
> reading**, not a defect: `METH`, `MECH`, `META`. Recorded because it is precisely the
> condition in which a true collision would pass for a typo, and vice versa — as already
> successo oggi in senso opposto.

---

### 🔴 DL-MECH-096 — `RUNX2` downstream of `WWOX` does not have *one* sign: it has one per preparation, and it is a constraint for Track C

**Fonte:** `PMID 18487609` (Aqeilan 2008, *J Biol Chem* 283:21629-39), complete reading
`FTR-20260811-18487609-01`, `32/32` pannelli. **Classificazione: `DATO` per le due misure,
`INFERENZA` for the reconciliation, `VINCOLO OPERATIVO` for the consequence.**

**`DATO`.** Stesso knockout `Wwox`, stesso paper, due preparazioni:

| preparation | `Runx2` in the KO | panel |
|---|---|---|
| osso in vivo, femore, g7 | **1,50** (+50%) | Fig 5A |
| osso in vivo, calvaria, g7 | **1,385** (+39%) | Fig 5A |
| osteoblasti calvariali **isolati**, g12 | **0,295** (−70%) | Fig 6C |

In the same panel 5A every other gene — `Alp` 0.40 · `Bsp` 0.595 · `ColI` 0.40 · `H4` 0.715 ·
`Oc` 0.60 — **goes down**. `Runx2` is the only one that goes up, and it goes up in both bones.

**`INFERENZA` (reconciliation, not contradiction).** The tissue measurement includes the
**recruitment**: more osteoprogenitors enter the lineage to compensate for the loss from
resorption, and `Runx2` is the marker of that recruitment. The isolated culture removes
the systemic input and exposes the intrinsic deficit. The two measurements do not refute each other: **they measure
cose diverse con lo stesso nome.**

**🔴 `VINCOLO OPERATIVO` for Track C, written as a constraint and not as an observation:**

> **A node whose sign changes between tissue and isolated cell cannot carry a hypothesis of
> repositioning.**

Track C requires a **signed pathway direction** before a node opens. Here the
sign is not unknown — it is **double**, and an agent chosen to push `RUNX2` in the
«right» direction would push it in the wrong direction in one of the two preparations. The question that
such a node must pass is not *«which direction does it go?»* but **_«on which preparation is the
endpoint measured, and does that readout have the same sign as the therapeutic target?»_**

**Same form as `DL-MECH-094`**, where the metabolic signature of the organoids was confounded with the
differentiation defect: a tissue readout and a cell-autonomous one that carry the same
nome e danno risposte opposte. **Due volte in due giorni, su due assi diversi, dallo stesso
mechanism of confusion.** The third must be looked for.

**`REVIVAL_TRIGGER` / what would untie the knot:** the **osteoblast-specific** `Wwox` deletion,
which the paper itself names as the only decisive experiment (*«only an osteoblast-specific in
vivo deletion of WWOX can establish a direct role for WWOX in bone formation»*). Finché non
exists, every measurement here sits inside a total-body knockout that dies at three weeks with
deperimento d'organo, ipoglicemia, ipoproteinemia e ipocalcemia.

---

### 🔴 DL-META-097 — The heterozygote is silent at the organism level and halved at the tissue level, **in the same paper**: "unaffected carrier" is a statement about the instrument

**Fonte:** `PMID 18487609`, Fig 3B (µCT, g15) and Fig 4B, against the first paragraph of the Results.
**Classification: `DATO` for the measurements, `INFERENZA` for the reading, `ESPANSIONE` declared for
any transfer to humans.**

**`DATO`, two sentences of the same article ~2000 words apart:**

> *«Wwox heterozygous (HET) pups were indistinguishable from wild-type (WT) animals at all stages
> of development and postnatal life»* — Results, primo paragrafo

| Fig 3B, g15 | WT | **HT** | scarto |
|---|---|---|---|
| Trab. No (1/mm) | 3,62 ±0,10 | 2,92 ±0,25 | **−19%** |
| Conn. Dens (1/mm³) | 128 ±10 | 64 ±8 | **−50%** |
| Bone Surface (mm²) | 6,30 ±0,28 | 2,88 ±0,30 | **−54%** |
| Tiss. Dens (mg/ccm) | 722 ±8 | 703 ±10 | −2.6% |

None of the error bars of the first three overlap. Fig 4B **repeats it independently**:
the HT is intermediate between WT and KO for bone volume and for both formation surfaces at g12.

**The paper states it** (*«reduced trabecular member connectivity and bone surface area in both
the HET and KO»`*): this is a control that came back **negative**, and it is recorded as such. I was
gone looking for a hidden data point in the panels with the text silent, and the text is not silent.

**`INFERENZA`, and that is the point:** *«indistinguishable from wild-type»* and *«half of the connectivity
trabecular»* are **both true of the same animal**. Which of the two is reported
the animal does not decide it: **which instrument is picked up** decides it. A heterozygote phenotype
not measurable can coexist with a description of full normality without anyone lying.

**🔴 `ESPANSIONE`, declared as such and not promotable:** nothing of this transfers to
human carriers of `WWOX` variants — the relevant tissue there is not bone, and the species, age and
allele are all different. What does transfer is **the shape of the error**: in a disease
whose carriers are described as unaffected, *«unaffected»* is a conclusion that inherits
the resolution limit of the examination that was done. It is a question to put to the literature,
not an answer to give it.

---

### 🔴 DL-META-098 — A null without a named test that supports an entire phenotype, and the legend that inverts the genotypes

**Fonte:** `PMID 18487609`, Fig 3D and Fig 4B. **Two distinct defects, same family: what the
reader receives is not what the panel shows.**

**① The false negative — `PREMISE: DEFAULT_FROM_TEXTBOOK`**

Fig 3D, `Wwox` mRNA / GAPDH under RANKL-induced differentiation:

    RAW264.7    1.00  ->  0.77     (−23%, error bars inside the stroke of the bar)
    marrow      2.23  ->  1.67     (−25%)

**Two independent systems, same direction.** The text: *«Differentiation to osteoclasts
(induced by RANKL) did not result in significant changes in WWOX expression»*. **No test
statistical, no `n`, no threshold** appear in the legend, in the Methods or on the panel.

The load-bearing premise is *«a 25% in a qPCR is noise»*, and **it is not written anywhere
because it seemed too obvious to write** — the exact form that the discipline on premises
exists to catch. The paper itself records that the decisive experiment was impossible:
*«it was not possible to isolate viable progenitors from bone marrow or spleen from the
Wwox-/- mice»*. On that null rests the conclusion *«osteoclast activity is not impaired in
vivo with WWOX deficiency»*, and that is how **the entire resorption phenotype gets attributed
all'ipocalcemia sistemica** anziché a un ruolo dell'osteoclasta.

**`REVIVAL_TRIGGER`:** any measurement of WWOX (protein or activity) along osteoclastogenesis
RANKL-dependent **with a declared test**, or an osteoclast-specific `Wwox` deletion.

**② The legend with three bars and two labels**

Fig 4B: six graphs, three bars per age group. The legend has **three boxes and two labels** —
light grey `WT HT`, black `KO`, and a third dark grey box **with no text at all**. Taken
taken literally, the knockout is the black bar: at g12 it would have bone volume 4.3 of 5.25 mm³, that is
**almost normal**, and the dark grey bar would remain unexplained.

The true assignment — light = WT, black = HT, **dark = KO** — is forced by three independent
directional statements of the text, and is recoverable **only** by crossing them:

| check | g7 | outcome |
|---|---|---|
| mineral density reduced in the KO | 485 · 480 · **295** | only the dark grey is reduced |
| cortical porosity **not** higher at g7 | 9.6 · 11.1 · **8.6** | only the dark grey is lower, as the text requires |
| reduced formation surfaces (subperiosteal, g12) | 1.50 · 0.97 · **0.45** | same |

**Same class as the unmarked asterisk of 2026-08-06.** A reader who trusts the legend
does not get an imprecise number: they get **the inverted phenotype**. And the only defence is what the
rule 5c prescribes anyway — look at the panel at the original resolution and read it against
the text, never through it.
### 🔴 DL-MECH-095 — Abu-Remaileh 2014 holds on the WWOX–HIF1α axis, but digoxin had been told more strongly than its panels support

- **Status:** open · **Epistemic tag:** `DATO` for panels/text; `CORREZIONE` for the earlier propagation.
- **Fonte:** Abu-Remaileh & Aqeilan 2014, PMID 25012504 / PMC4211377 — full read with figures and supplements, receipt `FTR-20260814-25012504-01`.
- **What remains strong:** Wwox-null MEF → glucose/lactate↑, OCR/ATP/NADH↓, normoxic HIF1α↑ and glycolytic targets including PDK1↑; full-length WWOX and shHIF1α correct the uptake; WFPA W44F/P47A neither binds nor corrects. The WW1/HIF1α axis remains a good functional readout.
- **Correction 1 — endpoint:** `DL-MECH-020` says that pharmacological inhibition reverts glucose uptake *in vivo*. The mouse instead measures **acute blood glucose**, 40 minutes after a single injection; no uptake, flux, duration, survival or neurological endpoint in vivo.
- **Correction 2 — transcripts:** `DL-MOL-009` attributes to digoxin the reduction of **PDK1 and PHD3**. Supplementary Figure S5 measures **GLUT1 and PHD3**, not PDK1. Moreover `n=2` per condition and no inferential statistics are shown.
- **Correction 3 — dose:** the check required on the PDF is closed: HTML and PDF both print **`100 mg/kg`**. It is pharmacologically implausible, but there is no documentary basis to rewrite it as µg/kg; it remains `REPORTED_DOSE_AMBIGUITY`, not “verified typo”.
- **Correction 4 — specificity:** Figure 5C shows the KO going from ~10 to ~115 mg/dl after digoxin, but also shows the WT visibly falling from ~105 to ~75 mg/dl; no statistical comparison is drawn for the latter. “Specific” describes the declared significance of the KO rise, it does not demonstrate absence of a WT effect.
- **Two further limits from the panels:** Figure 2F gives succinate `P<0.09`, therefore not significant; Supplementary Figure S5 swaps B/C between panel title and legend/text (panel B says WT, panel C KO; legend and text say the opposite).
- **Impact:** digoxin remains **target validation**, not a candidate. The test transferable to the reference genotype is cellular: HIF1α/HRE, OCR–ECAR, phospho-PDH and Q230P rescue at controlled protein amount.
- **Interconnections:** `DL-MECH-020` · `DL-MECH-028` · `DL-BIO-007` · `DL-MOL-009` · `HYP-20260709-01` · dossier `PMID25012504.md`.
- **Declared destination:** material for a candidate commit; no canonical change outside `BATCH_COMMIT`.

---

### 🔴 DL-MECH-098 — Steinberg 2021 supports the organoid model, and demonstrates neither depolarizing GABA nor a metabolic programme separate from maturation

- **Status:** open · **Epistemic tag:** `DATO` for the measurements; `CORREZIONE` for the strength of the propagated inferences.
- **Fonte:** Steinberg et al. 2021, PMID 34268881 / PMC8350905 — main text in full, 11 figures/69 panels, five Excel tables, Expanded View and peer-review file read; receipt `FTR-20260814-34268881-03` remains `partial_fulltext_read` because Appendix Figures S1–S6 are not in the official package available.
- **What remains strong:** isogenic and patient-derived WWOX-KO organoids recapitulate hyperexcitability, alterations of differentiation/astrogenesis/DDR/Wnt and stratification; reintroduction of WWOX corrects several endpoints. It is a disease-relevant platform and a proof-of-concept of modifiability of the phenotype.
- **Correction 1 — GABA:** no panel measures `E_GABA`, intracellular chloride, NKCC1/KCC2, response to GABA or GABAergic pharmacology. The paper measures GABAergic markers + receptor components + hyperexcitability and links these data to the literature on depolarizing GABA. Therefore `GABA depolarizzante` is `IPOTESI`, not `DATO` of this study.
- **Correction 2 — RNA-seq:** from 4 WT + 4 KO two WT are excluded, leaving **2 WT vs 4 KO**. The EV1/EV2 lists use fold-change and **raw P <0.01**, not an FDR filter; numerous genes included have `padj >0,05`.
- **Correction 3 — metabolism:** OXPHOS↓/glycolysis↑ derives from bulk RNA-seq in the same sample with strong defects of regionalization, axis and maturation. It does not measure flux and does not separate metabolic effect from composition/stage. `DL-MECH-094` remains the correct formulation; promotion requires stage-matched/sorted OCR/ECAR or isotope tracing.
- **Correction 4 — rescue:** ubiquitous promoter, expression in all populations, supraphysiological level and partial rescue, declared by the authors and contested by the reviewers. It demonstrates reversibility in the model, not physiological dose, targeting, window or safety.
- **Correction 5 — statistical provenance:** no randomization or blinding; empirical sample size; 11 outliers removed with ROUT Q=1% in Figure 1F; only two patient-derived families. The BrdU experiment on the provenance of astrocytes is defined as inconclusive in the peer review.
- **Correction 6 — artefact:** five gene symbols in the tables are corrupted by Excel auto-conversion (`SEPT7`, `SEPT5`, `MARCH7`, `MARCH2`, `MARCH8` → dates). Entrez ID/description allow recovery, but the file must not be treated as lossless.
- **Discriminating experiments:** gramicidin perforated patch + NKCC1/KCC2 and GABA response for the GABA branch; fluxomics on matched stage/cell type for the metabolic branch; titrated, cell-type-specific rescue for the GT translation.
- **Interconnections:** `PAPER 039` · `DL-MECH-034` · `DL-MECH-094` · `meta_gaba_paradox_current.md` · dossier `PMID34268881.md`.
- **Declared destination:** candidate commit to correct PAPER 039 and the canonical wordings only via `BATCH_COMMIT`; no direct change to the four scientific current files.

---

### 🔴 DL-MECH-103 — Abu-Odeh 2016 supports the DDR competence of WWOX, but the ATM–ITCH–K63–ATR chain is not all demonstrated in the same paper

- **Status:** open · **Epistemic tag:** `DATO` for the cellular phenotypes; `CORREZIONE` for the strength of the causal chain.
- **Fonte:** Abu-Odeh et al. 2016, PMID 26675548 / PMC4826209 — text, 6 main figures, Supplementary Figures S1–S6 and Table S1 read in full; receipt `FTR-20260814-26675548-01`.
- **What holds:** APH/HU/UVC increase WWOX; loss/depletion of WWOX attenuates p-CHK1 and the G2/M checkpoint and increases chromosomal breaks after APH; wild-type rescue reduces the breaks, while K274R/WFPA do not reproduce the rescue.
- **Causal boundary 1 — ITCH/K63:** this paper shows ubiquitination of GST-WWOX after damage and loss of the signal with K274R/WFPA. It does not manipulate ITCH and does not directly measure K63 linkage; those two arcs come from earlier cited works.
- **Causal boundary 2 — ATM:** the pull-down contains p-ATM after IR/UVC/HU, but does not show a GST-only control. The ATM dependence uses KU-55933 for 48 hours and reduces ATM/p-ATM, ITCH, WWOX and downstream signals together; it is compatible with dependence, not with linear genetic epistasis.
- **Strongest endpoint:** after `0.2 μM` APH, about `2.8 ± 1` breaks/cell in WT versus `5.7 ± 1.7` in KO (`P<0.05`), with WWOX rescue. Many other panels do not declare the number of biological replicates.
- **Artefact discrepancy:** Table S1 prints `0.2 mM` APH; Results, Methods, Figure 3 and Supplementary Figure S6 print `0.2 μM`. The table cannot be used to rewrite the converging dose of the other surfaces.
- **Provenance:** NLM lists Oncotarget in MEDLINE from volume 1 (2010) to volume 8 issue 30 (2017), then again from volume 13 (2022). The 2016 paper falls in the first indexed interval; the later history of the journal does not replace the check of the data.
- **Trasferibilità:** low toward the reference genotype and the CNS; moderate as a blueprint of an endogenous assay `p-CHK1 + fork/chromosome stability` and as a safety constraint on ITCH-inhibition hypotheses.
- **Discriminating experiments:** ATM loss/rescue or acute degradation; ITCH KO + ligase-dead rescue; K63-specific ubiquitin assays; endogenous K274 editing; fork assay and break mapping in cells of the reference genotype.
- **Interconnections:** `FT-060` · `DIS-001` · `CORPUS-STUB-081` · dossier `PMID26675548.md` · `CC-20260814-26675548-01`.
- **Declared destination:** material for a candidate commit; no change to the four scientific current files outside `BATCH_COMMIT`.

---

### 🔴 DL-MECH-104 — Salah 2013 stabilizes **ΔNp63α**, not WWOX: the inherited ITCH attribution had inverted the object

- **Status:** open · **Epistemic tag:** `DATO` for interaction/ubiquitination/half-life/localization; `CORREZIONE` for the propagated attribution; `INFERENZA` for the constraint on rescue assays.
- **Fonte:** Salah et al. 2013, PMID 23370280 / PMC3564006 — XML and PDF read in full; 6 figures/23 panels inspected; 66 references enumerated; no table or supplement distributed; receipt `FTR-20260814-23370280-01`.
- **Measured direction:** `WWOX lega ΔNp63α → riduce l’interazione ITCH–ΔNp63α → riduce ubiquitinazione/degradazione proteasomale di ΔNp63α → aumenta l’emivita di ΔNp63α`. Figure 3 does not show ITCH stabilizing WWOX.
- **Provenance correction:** bullet 3 of `CC-20260810-41984841-01` attributes to PMID 23370280 *«direct ITCH/proteasomal stabilization»*. The formulation is too elliptical and, in the WWOX context, inverts the object. `CC-20260814-23370280-01` supersedes it append-only. The ITCH/K63-stabilization of **WWOX** remains attributed to PMID 24550385, not to this paper.
- **Hidden gold:** WWOX increases the abundance of ΔNp63α but reduces its transcriptional activity through cytoplasmic redistribution. Therefore protein abundance and functional recovery can diverge; a stabilization assay must also measure localization, partner occupancy and output.
- **Boundaries:** transformed tumour cells and all p53-deficient; overexpression prevails; Y33R is an engineered control, not a disease variant; no neuron, reference genotype or in vivo experiment.
- **Figure 6:** doxycycline alone increases cell death by about 2.6 times and potentiates cisplatin in the control. Cisplatin and doxycycline are not WWOX-DEE leads derivable from this study.
- **REVIVAL_TRIGGER for transfer to the genotype:** demonstrate at matched protein amount that WWOX-Q230P preserves interaction/competition, correct localization and functional output; the increase in abundance alone is not enough.
- **Interconnections:** `FT-062` · `DL-THER-095` · `DIS-001` · `CC-20260810-41984841-01` · dossier `PMID23370280.md` · `CC-20260814-23370280-01`.
- **Declared destination:** correction at the next `BATCH_COMMIT`; no direct change to the four scientific current files.
### 🔴 DL-MECH-099 — A conditional allele is not a conditional phenotype: EIIA-Cre recreates the systemic crisis of the null

- **Status:** open · **Epistemic tag:** `DATO` for allele, deletion and bone; `INFERENZA` for the “malignant appearing” cells.
- **Fonte:** PMID 23254685, read in full on 2026-08-11, receipt `FTR-20260811-23254685-01`; dossier [[PMID23254685]].
- The non-recombined `Wwox^fl/fl` shows no evident phenotype in about two years, while EIIA-Cre abolishes WWOX and recreates reduced growth, hypoglycaemia, death within three weeks and osteopenia. The word *conditional* describes the reagent; this experiment uses a global germline deletion.
- Figure 4–5: bone loss is robust; neoplasia is not. The very rare atypical cells have no marker, incidence denominator or course. The comparison with PMID 19936220 remains `CONFLICTING EVIDENCE`.
- **Interconnections:** [[claim_registry_current#CLAIM 036]] · [[PMID19936220]].
- **Destination:** commit candidate `CC-20260811-WWOX-MOUSE-SERIES-01`; promozione canonica riservata all'operatore.

### 🔴 DL-MECH-100 — The steroid phenotype of the null has at least four compatible causes, and the paper does not separate them

- **Status:** open · **Epistemic tag:** `DATO` for gonads, testosterone, Fsh/Lh and transcripts; `INFERENZA` for cell-autonomy/“essential for steroidogenesis”.
- **Fonte:** PMID 18974271, read in full on 2026-08-11, receipt `FTR-20260811-18974271-01`; dossier [[PMID18974271]].
- In the juvenile null there coexist gonadal hypoplasia, undetectable testosterone, reduction of pituitary Fsh/Lh, developmental delay and terminal metabolic crisis. Each can contribute to the gonadal signature; the global design does not discriminate them.
- MLTC-1 adds a dependence on the first WW domain for some `Hsd` transcripts, but does not identify the partner, does not measure steroid flux and does not replicate all the genes altered in vivo.
- **REVIVAL_TRIGGER:** cell-type-specific gonadal knockout or gonadal rescue with controlled pituitary hormones and metabolic state.
- **Interconnections:** [[claim_registry_current#CLAIM 036]] · [[PMID19936220]].
- **Destination:** commit candidate `CC-20260811-WWOX-MOUSE-SERIES-01`.

### 🔴 DL-MECH-101 — Physiologically silent heterozygote and NMBA susceptibility are not opposite statements

- **Status:** open · **Epistemic tag:** `DATO` for susceptibility; `INFERENZA` for strict haploinsufficiency.
- **Fonte:** PMID 17575124, read in full on 2026-08-11, receipt `FTR-20260811-17575124-01`; dossier [[PMID17575124]].
- After NMBA, forestomach tumours: 25/26 HET versus 10/34 WT; invasive SCC: 7/26 versus 0/34. It is a strong genotype–carcinogen interaction, not a spontaneous phenotype of the carrier.
- Immunohistochemistry shows residual Wwox that falls with progression, but does not demonstrate that the second allele is genetically intact. “Haploinsufficiency” is therefore a compatible reading, not the only mechanism.
- **REVIVAL_TRIGGER:** genotype/copy number and methylation of the second allele in the lesions, with a parallel untreated cohort.
- **Interconnections:** [[claim_registry_current#CLAIM 032]].
- **Destination:** commit candidate `CC-20260811-WWOX-MOUSE-SERIES-01`.

### 🔴 DL-MECH-102 — The 4/13 that grounds the Wwox-null osteosarcoma is morphological and remains in conflict with the multimodal 0/9

- **Status:** open · **Epistemic tag:** `DATO` for four focal lesions out of thirteen; `INFERENZA` for the diagnosis of osteosarcoma; `CONFLICTING EVIDENCE` against PMID 19936220.
- **Fonte:** PMID 17360458, read in full on 2026-08-11, receipt `FTR-20260811-17360458-01`; dossier [[PMID17360458]].
- The periosteal lesions of the nulls are morphologically compatible with osteosarcoma/chondroid osteosarcoma, but markers, clonality, blind adjudication and course are missing. The later 0/9 with necropsy, X-ray, histology and microCT is not a less direct negative; it is a real conflict.
- In HET adults, spontaneous tumours 10/58 versus 2/60 WT and, after ENU, 37/46 versus 20/42. The datum supports context-dependent susceptibility; Wwox positivity in the tumours does not by itself prove haploinsufficiency.
- 🔴 The ENU text calls both groups `WT` twice; Table 1 makes the correct direction reconstructible (HET 59% vs WT 31% for lymphoma). Author error recorded, not normalised.
- **REVIVAL_TRIGGER:** preregistered cohort with blinded pathology, tumour markers and identical window/allele/background in the two models.
- **Interconnections:** [[claim_registry_current#CLAIM 032]] · [[claim_registry_current#CLAIM 036]] · [[PMID19936220]].
- **Destination:** commit candidate `CC-20260811-WWOX-MOUSE-SERIES-01`.
### DL-METH-094 — **Authorship is not a sufficient condition of erosion: the evidence is internal to a single paper. On the model figure it remains a hypothesis replicated twice**

> 🔴 **Title corrected on 2026-08-11**, from *«It is not the authors who lose the attenuation: it is the model figure»*. That title stated two things that the data do not support: that authorship **has no** predictive value — whereas the reading shows only that it **is not enough** — and that the model figure is **what predicts** the phenomenon, whereas two figures from **a single laboratory** make a hypothesis replicated twice, not an established cause. It is the lesson of `DL-METH-092` applied to itself: **it is the title that travels**, and this one was stronger than the body.

- **Classification:** `DATO` on the comparison, verified on both sides against a single fingerprint-verified artefact; `INFERENZA` on the generalization beyond this laboratory.
- **Fonte:** `PMID 31075076` — Abdeen & Aqeilan, *Cell Cycle* 2019;18(11):1177–1186, review of their own primary study. `FTR-20260811-31075076-01`, `file:files/fulltext/PMID31075076_Abdeen2019_PMC.html @ 556336ea…`
- 🔴 **IT FALSIFIES THE UNIVERSAL FORM OF `DL-METH-091`, AND THAT IS WHY THIS READING WAS WORTH DOING.** I had concluded that *«an author's commentary on their own paper is not a summary: the modality degrades»*. This is a **review by the same laboratory on its own primary study**, and the running text **correctly and repeatedly attenuates**: *«Our recent study **suggests** new mechanisms»* · *«The first mechanism **we propose**»* · *«it is **possible to speculate**»* · *«is **still to be investigated**»*. **Authorship is therefore not a *sufficient* condition of erosion.** 🔴 Correction of 2026-08-11: I had written *«authorship does not predict erosion»*, which is stronger than what a counterexample can demonstrate. **A counterexample brings down the universal, not the predictive value**, and `DL-METH-091` stands in its conditional form.
- 🔴 **WHERE THE MODALS GET COMPRESSED — and the comparison is INTERNAL.** The paragraph that introduces Figure 1 hedges **three times in two sentences**. The caption immediately below states the same three mechanisms **in the indicative**: *«WWOX modulates ER expression and function, which in turn positively or negatively affects p53»*, without any modal. And the drawing carries neither dashes nor a question mark. Same authors, same year, same journal, **same paragraph**: it controls for what an explanation based on who writes or where would need. **The compression is not between documents: it is between the running text and the diagram within a single document.**
  🔴 **But it is not true that the figure does not qualify itself at all** — correction of 2026-08-11. The caption **opens** with *«WWOX regulates p53 function, **model** of action and scenarios»*: **the word «model» is printed.** The true and narrower statement is that the caption labels the whole as a model **while stating every single mechanism in the indicative**, and that the three specific attenuations of the adjacent text do not survive in it. The previous version said «no qualification», and it was false against the pixel and against the prose.
  🔴 **The node count is also corrected:** there are **five**, not six — WWOX, Genomic instability, ER pathway, EMT, p53. And the topology: `ER→p53` two opposite lines; `Genomic instability↔p53` two reciprocal inhibitions; **`p53–EMT` a single inhibitory line, not two reciprocal ones.** The original locator described non-existent pixels.
- **The second half replicates `PMID 27308504`, and the formulation must be narrowed.** The only point where *this* figure marks is `ER→p53`, drawn with **two simultaneous opposite lines** — and it is the point where **the text itself explicitly retains directional uncertainty** (*«positively or negatively»*). On `27308504` the only attenuation was a `?` on the MRN complex, which the text of that paper does not claim. 🔴 **The previous version said «where the authors have no interest»: it is unmeasured psychological attribution, and it is withdrawn.** Two papers from **a single laboratory**: **a hypothesis replicated twice**, not an established rule on model figures in general.
- **Operational consequence, and it replaces that of `DL-METH-091`:** not «distrust author commentaries», which is false, but **mandatory `PREMISE_TAG` on every statement drawn from a model figure**, regardless of article type, journal and author. And where the running text next to the figure carries an attenuation that the caption does not carry, **the running text prevails**.
- **REVIVAL_TRIGGER / falsification:** a model figure, in a paper that attenuates in the text, that carries attenuation also in the drawing — dashing, `?`, or «proposed» in the graphics — on a claim that is **the authors' own**. Two contrary instances would suffice to overturn the rule.
- **Interconnections:** `DL-METH-091` (**forma forte falsificata, non cancellata**) · `DL-METH-093` · `IMPORTED_PREMISE_ATTRIBUTION_GATE` · [[epistemic_discipline]] · `FT-070`.
- 🔵 **Append-only rectification, 2026-09-27 (wave-2 `provenance`, from `CC-20260913-27869163-01` §3; full read `FTR-20260913-27869163-01`, 67 locators STRICT PASS).** **Two things, and the second is a single instance.** **(1)** The open question of the entry — whether Schrock establishes the dominance of NHEJ, and under what conditions — is resolved: **the paper is now read**, and the one-sentence summary that the corpus possessed is **correct in direction, underspecified in scope**. Wwox expression increases NHEJ and alt-NHEJ and reduces HDR and SSA, measured on four reporters integrated in four different host lines, each with its own baseline, and **there is no experiment in which two pathways compete for the same break**: «dominance» is not what was measured. **(2)** Toward the `REVIVAL_TRIGGER` — a model figure that carries the attenuation **also in the drawing**, on a claim of the authors' own — Figure 7c of 27869163 is exactly that case: the legend declares it *«A model of putative role of Wwox in DSB repair pathway choice»* and **in the drawing** a `?` is printed next to the inhibitory line Wwox→MRN, that is, exactly on the step on which the model turns. 🔴 **It is one instance and cannot count as two:** the second candidate would be Figure 6 of PMID 35409089, **from the same laboratory**, and the correction proper to this entry forbids treating two figures from a single laboratory as a rule. Both figures remain recorded; **the trigger remains open.**

#### Two findings that travel with this entry

**A heterozygous phenotype, recorded as SECONDARY EVIDENCE** — 🔴 corrected on 2026-08-11 on two points. *«aged germline Wwox-heterozygous mice in mammary susceptible C3H genetic background develop mammary tumors with ~50% penetrance»*: this review **does not measure it, it reports it**, citing its own ref. 40 — Abdeen SK, Salah Z, Maly B, *et al.*, *Wwox inactivation enhances mammary tumorigenesis*, **Oncogene 2011;30(36):3900–3906**, not read. I had written «it exists and is measured», crediting a measurement to a document that does not contain it. And I had written **«the first heterozygous phenotype that this corpus anchors»**: a statement about the whole corpus made **without having verified it**, withdrawn instead of defended — it would require an audit. **What remains valid is the contrast** with `27308504`: there a scheme printed `WWOX+/−` while in the primary that it reformulated **no heterozygous system existed**; here a heterozygous system at least **exists in the cited literature**. And the boundary conditions weigh as much as the number: **mammary** tumours, a strain **chosen for mammary susceptibility**, **aged** animals. An oncological phenotype in a sensitized background **is not** a statement about carriers of a neurodevelopmental genotype.

**A POSSIBLE third direction, not read, on an already open conflict** — 🔴 corrected: not «a third voice» already established. Here it is **reported**, in one sentence, that Schrock MS, Batar B, Lee J, *et al.*, *Wwox-Brca1 interaction: role in DNA repair pathway choice*, **Oncogene 2017;36(16):2215–2227** (`PMID 27869163`, `PMC5398941`) shows the BRCA1–WWOX complex to support **NHEJ**. `DL-METH-084` already carries the HDR/NHEJ conflict between `25331887` and `38499540`. **What this corpus possesses is the summary that a review makes of that paper, one sentence long**: whether Schrock establishes the dominance of NHEJ, and under what conditions, is unknown until it is read. To call it an established third direction would be **exactly the imported-premise defect** that this reading documents. Queued in `FT-070`.

---

### DL-BIO-095 — **The first quantitative human WWOX phenotype outside cancer and outside neurodevelopment — and it is dominant, small, and non-coding**

- **Classification:** `DATO` on the association and on the numbers; `DATO` on the function in vitro with the limit declared by the authors; `ESPANSIONE` on any transfer to the reference genotype.
- **Fonte:** `PMID 18674750` — Lee JC, …, Pajukanta P, *Am J Hum Genet* 2008;83(2):180–192. `FTR-20260811-18674750-01`, `file:files/fulltext/PMID18674750_Lee2008_PMC.html @ 7c12f31f…`. **Partial** read: full body, 2 tables, **3 figures out of 3** inspected, **supplementary not retrieved**. **Holdings note (2026-12-19, `BATCH_20261219_001`, `CC-20261219-IT-NOTHELD-MISMATCH-01`):** the supplement document and its text are on disk since 2026-09-09 (`files/fulltext/PMID18674750_Lee2008_supplement.*`); the statement was true when written (receipt 2026-08-11) and was not updated here; a later complete read of the paper is recorded in DL-MECH-107 (receipt `FTR-20260909-18674750-01`).
- **The finding.** `rs2548861`, **intron 8** of `WWOX`, associated with low HDL-C with region-wide significance (`p = 6,9 × 10⁻⁷`) in **9 798 subjects** — dyslipidaemic families, case-control, and two *unselected* Finnish cohorts, one of which **prospective over 21 years**. Luciferase reporter and EMSA in HepG2 show that the region works as a **cis-regulatory element with allele-specific effect**.
- 🔴 **Why it touches this model, and with what caution.** The effect is **DOMINANT**: *«one copy of the T allele … increases the probability for low HDL-C by approximately 17%»*. This corpus has long discussed what a WWOX heterozygote does — on `27308504` a scheme printed `WWOX+/−` on evidence that **contained no heterozygous system**. Here the heterozygous effect **is the measurement**. **But it is small and the authors declare it**: *«not a major HDL-C determinant but rather … a modifier variant»*, **1.5%** of the variance. A dominant regulatory allele of small effect **is not** a biallelic loss of function: the only honest transfer is at the level of the **question** — *does WWOX dosage matter outside the nervous system, in humans, at population scale?* — and the answer here is **yes**.
- 🔴 **A new mechanism class for this corpus: the non-coding.** Exon resequencing finds **a single** non-synonymous variant (Ala179Val) and it is **not associated** (`p = 0,63`). Intron 8 also carries a **second functional enhancer**, demonstrated *in vivo* in transgenic mice by third parties, and three homozygous deletions in gastric adenocarcinoma lines. **Two functional elements and two independent association signals in a single intron**: the regulatory architecture of `WWOX` is a subject in itself, and here every mechanism read so far is at protein level. `FT-071`.
- **The negative, put by the authors themselves:** `rs2548861` is **not** significant in the GWAS meta-analysis on lipids with an additive model. Their explanation — different ascertainment, dominant against additive, diabetes and obesity as confounders — is reasoned and plausible, and **the fact travels with the result**. And the top GWAS hit of the region, `rs2667590`, sits **in the same intron 8 without any LD** (`r² < 0,02`): two independent variants in one intron support **the locus**, not the variant.
- **Two findings from the panels, which no sentence of the text contains.** *Figure 2*, the longitudinal claim: **x axis not to scale** — 1980, 1983, 1986, 2001 equally spaced, so 15 years occupy the width of 3, and **three of the four points lie in the first six years**; and **no error bar** on eight points, while Table 2 reports them all as mean ± SEM. The two traces are **parallel**: the result is **persistence, not progression**. *(🔴 Corrected 2026-12-07, `BATCH_20261206_009`: "parallel" is false; the second read `FTR-20260909-18674750-01` had already measured it and the ledger was not updated. The GG−TX separations are **0.186, 0.107, 0.147, 0.123**, reproducing the effect sizes of Table 2 (−0.18, −0.10, −0.15, −0.12, SEM 0.06 each): GG falls by about 0.07 over 21 years while TX stays flat, so the traces **converge**. The conclusion survives: the separation is largest at the first time point and never grows, so persistence, not progression. The panel is read at original resolution in `CC-20260909-18674750-01` section 3.1.)* *Figure 1*: the peak is **isolated** — the next highest point in 12.4 Mb sits at ~3.1, and between 3.1 and 5.85 there is nothing, although the text declares LD with the immediately surrounding SNP tags.
- **REVIVAL_TRIGGER / what would strengthen it:** supplementary S4 (competitive EMSA, the only quantitative support of the allele-preferential binding); the reading of ref. 42 (second enhancer in intron 8); and an allele-specific WWOX expression datum in human liver.
- **Operational consequence:** no canonical claim may use this work to state anything about the neurological phenotype. It holds for the question *«does WWOX have measurable tissue-specific functions in humans?»* and as the **first human anchor of a heterozygous effect**, with its limits attached.
- **Interconnections:** `FT-057` (the murine KO, of which this paper reports second-hand the unexplained metabolic death) · `FT-071` · `DL-METH-094` · [[gold_is_in_the_details]].

#### Source parity, measured again

`Pajukanta P[au] AND WWOX` → **2** out of **174**. It is a human lipid genetics group, **not a WWOX laboratory**: the gene is simply what sits under their linkage peak. It arrives here from **outside its own literature**, and unlike the oncology route this one is not even adjacent.

---

### DL-METH-098 — **Not only the mode: also the AMPLITUDE. A figure title generalizes to "in osteosarcoma" what the paper itself declares not evident in humans**

- **Classification:** `DATO` on the three quotations and on the panel inspection, verified against fingerprint-verified artefacts.
- **Fonte:** `PMID 20530675` — Kurek 2010, *Oncogene*. `FTR-20260814-20530675-01`, `file:files/fulltext/PMID20530675_Kurek2010_PMC.html @ 8fadfda1…`. **Partial** read: full body, 2 figures out of 5 inspected, **supplementary not retrieved**. **Holdings note (2026-12-19, `BATCH_20261219_001`, `CC-20261219-IT-NOTHELD-MISMATCH-01`):** the first supplementary document and its text are on disk since 2026-09-09 (`files/fulltext/PMID20530675_Kurek2010_supplement1.*`); the statement was true when written (receipt 2026-08-14) and was not updated here; a later complete read of the paper, with Supplemental Table 8, is recorded in DL-MECH-106 (receipt `FTR-20260909-20530675-01`).
- **The finding.** Figure 5 is titled *«Inverse association of WWOX and RUNX2 expression **in osteosarcoma**»*. Two paragraphs later, in the Results: *«Although WWOX and RUNX2 results suggested an inverse association in human OSs, **this was not evident when paired comparisons were performed on the 56 available cases**»*. And the numbers go **in the opposite direction**: **78% (7/9)** of the WWOX-strong biopsies were **RUNX2 positive**, and 55% (6/11) of the WWOX-reduced were RUNX2 negative — co-occurrence in the same direction, not inverse.
- 🔴 **And it is a DIFFERENT class from `DL-METH-094`.** There what exceeded the evidence was the **modality**: attenuations present in the text and absent from the figure. **Here the modality is intact** — the authors attenuate correctly, in the Results, in print. What travels beyond the evidence is **the BREADTH of a title**: a claim about the disease, on a figure that contains cell lines. **The remedy is different**: this one is not caught by looking for the missing modals.
- **The triad on the panel, read from the pixels.** Body: *«murine cell lines MC3T3 and K7M2 express Wwox and have reduced Runx2 expression»*. Caption 5A: *«HOS, Saos2 and KHOS (WWOX-reduced) cells have higher levels of RUNX2 compared to MC3T3 and K7M2 (Wwox-positive) cells»*. **Panel: MC3T3 and K7M2 carry clear RUNX2 bands**, comparable with HOS — which the same caption places on the RUNX2-high side. The only truly empty lane is **MCF7**, which is a mammary line. `cited_panel_check` satisfied.
- **And a lane that the paper never names:** ten lanes in the blot, the caption accounts for five of them and the Results paragraph for nine. **`ROS` appears nowhere**, and carries the darkest RUNX2 band of the row.
- **What the contradiction is NOT:** it does not overturn the thesis. The WWOX-low human lines do carry high RUNX2, and MCF7 against MDA-MB231 does go in the inverse direction. **The specific contrast on which the caption builds the claim fails** — and the authors themselves record that two other lines, MG-63 and U2OS, do not follow the correlation.
- **Operational consequence:** alongside the `PREMISE_TAG` on model figures a check of **breadth** must be placed: when a figure title names the disease and the panel contains only cell lines or models, the difference must be declared. And `DL-METH-094` must be read as *compression of modality*, not as the general rule that I believed.
- **REVIVAL_TRIGGER:** the **Supplemental Table 8**, where the paired comparison fails, was not retrieved. Retrieving it makes quantifiable what today is only the authors' sentence.
- **Interconnections:** `DL-METH-094` (**sorella, non identica**) · `DL-METH-091` · `FT-072` · [[epistemic_discipline]].

#### The clinical side holds, and it is the strongest thing in the paper

WWOX absent or reduced in **58%** of 83 samples from 51 patients against 12 controls of normal bone and cartilage, with exact binomial intervals and Fisher's exact test. And the **longitudinal observation within the same patients**: *«chemotherapy restored WWOX levels and the metastases had reduced levels»* — two opposite movements of the same marker in the same people, a far stronger argument than a prevalence. Figure 1C shows it in the pixels: dense brown chromogen in the initial biopsy, practically absent in the metastasis.

---

### DL-THER-105 — **WWOX rescue is not monotonic across all endpoints: it normalizes two cortical layer markers out of three and EXCEEDS wild type on the third**

- **Classification:** `DATO` on the panel and on the statistical premise, both anchored on fingerprint-verified artefacts · `INFERENZA` on the selectivity per marker · `IPOTESI` on the non-monotonicity of the dose.
- **Fonte:** `PMID 34268881` — Steinberg et al. 2021, *EMBO Mol Med*. `FTR-20260909-34268881-04`, `file:files/fulltext/PMID34268881_assets/EMMM-13-e13610-g008.jpg` (Figure 4H) and `file:files/fulltext/PMID34268881_Steinberg2021_PMC.xml @ de340289…`. Locators `entries[12..14]` and `entries[17]`.
- **The finding, read from the pixels at 400 dpi.** Figure 4H quantifies three cortical layer markers in WT, WWOX-KO and AAVS1 rescue (`W-AAV`, constitutive UBP promoter). For **CTIP2/nuclei** the WT-vs-W-AAV bar **is drawn and is significant (`**`), with the rescue ABOVE the wild type**. For **TBR1** and for the third panel (**SATB2**) no WT-vs-W-AAV bar is drawn: since the caption declares *«one‐way ANOVA with Tukey's multiple comparisons test»*, that is **all pairs by construction**, the absence means **tested and not significant**. The rescue therefore **normalizes two markers and overshoots one**.
- **What the text says, and it is correct but incomplete.** *«…recovered and layering improved in W‐AAV COs **compared with WWOX‐KO COs**, RNA levels did only partially»*. The comparison is explicitly against the KO. Where the comparison against the WT **is** drawn, it goes in the opposite direction.
- 🔴 **The first draft of this finding was an OVERSHOOT, corrected by the blind audit before arriving here.** It said that for TBR1 and SATB2 the comparison with the WT was *«not tested»*. The test is all-pairwise and the CTIP2 panel demonstrates that the authors draw the bar when it is significant. **`Non tracciato` is not `non eseguito`, and it is not `non significativo`, and the three things must be kept distinct**: here it is the second. The premise that holds up the inference is now anchored as `entries[17]` instead of remaining background reasoning.
- **Why it matters for the therapeutic portfolio.** `CLAIM 032` fixes the **lower** threshold («haploinsufficiency is not deleterious: correcting one allele is enough»). This finding is the first measurement in this corpus that touches the **opposite side**: a supraphysiological and ubiquitous expression does not bring every endpoint back to the set point, on at least one patterning marker it exceeds it. The two compose into a **window**, not into a floor.
- **What it is NOT.** It is not a toxicity finding: no endpoint here measures damage, and an overshoot of a marker is not a phenotype. It does not touch electrophysiology — the firing **is** normalized (`P = 0.7681`, parents vs rescued patient organoids), and the audit was explicit that nothing in this series concerns firing or Ca²⁺.
- **`PREMISE: DEFAULT_FROM_TEXTBOOK`** on the never-written assumption that *more restored WWOX is monotonically better*. It is a research target, not a foundation.
- **REVIVAL_TRIGGER:** a **titrated** rescue series, with the wild-type comparator drawn **at every dose** and at least one cortical patterning endpoint. It would falsify the non-monotonicity, or measure it.
- **Interconnections:** [[claim_registry_current#CLAIM 002]] (candidate `CC-20260909-34268881-01`) · [[claim_registry_current#CLAIM 032]] (lower threshold — this one is the upper) · [[claim_registry_current#CLAIM 011]] (threshold against dose-response continuum, same form of error) · `PMID 42422765` Fig S8 (comparison never drawn). [2026-12-19, `BATCH_20261219_007`, ADV-729: «threshold against dose-response continuum» is superseded: two long-term arms cannot tell a threshold from a steep gradient; CLAIM 011 is now in observation.]

#### Two adjacent negatives, anchored because nobody had anchored them

`Appendix Table S1` **is** distributed even if the Appendix Figs S1–S6 are not, and carries the exact P-values of four of the six missing figures. Two are worth it on their own: the **organoid size is a clean null** at all four timepoints (wk6 `0,3675` · wk10 `0,5619` · wk15 `0,9949` · wk18 `0,8952`), therefore the model **does not reproduce the microcephaly** of some of the patients — and this is a test **performed and reported**, not an absent bar; and the dorsal-ventral identity is unchanged but **not uniformly**, with the ventral set at `0,064` against `1` for dorsal and combined, where the running text reports only «no statistically significant differences».

---

### DL-BIOM-014 — **The set of glycolytic genes reported for WWOX loss is not fixed: it changes between two contexts of the same tissue, and the lead gene is the one that falls**

- **Classification:** `DATO` on the panels, anchored on fingerprint-verified artefacts · `INFERENZA` on the context dependence · `IPOTESI` on the implication for a transcriptional biomarker.
- **Fonte:** `PMID 29724996` — Abu-Remaileh et al. 2018, *Cell Death Dis* 9:511. Receipt `FTR-20260909-29724996-01` (`complete_fulltext_read`). Locators `entries[30]`, `entries[33]`, `entries[28]`. `file:files/figures/PMID29724996/SuppFig4_p7-7.png @ 458fad12…` and `file:files/fulltext/PMID29724996_AbuRemaileh2018_supplement.txt @ 3882f4aa…`.
- **The finding.** In the DEN model the lead target is **PKM2**: highest ChIP enrichment (Fig 4f), the only one with IHC protein confirmation (Fig 4e). Under a **high-fat diet at 11 months** (`Supplement S4C`) **PKM2 is not elevated** — it sits below the control, not marked, direction inverted — while **PDK1, LDHA1, ENO1** are marked. In the **DEN-free** cohort (`S3A`) the marked ones are different again: **PKM2 and PDK1**, with LDHA1/HK2/GLUT1 null.
- **The boundary that nobody had anchored.** `Supplement Table 2` closes the ChIP battery at **five promoters** — PKM, GAPDH, HK2, Glut1, Aldoa — plus two negative-region controls. **PDK1 and LDHA1 are never tested in ChIP.** The promoter occupancy, that is the mechanistic part of the claim, **does not cover** the two targets that in this repository carry the strongest cross-paper bridges.
- **Why it counts as a biomarker lead.** `CLAIM 025` proposes the WWOX/HIF1A ratio as a marker of systemic state. This finding does not refute it: it **constrains** it. A transcriptional marker built on a single glycolytic transcript — and PKM2 is the obvious choice, being the lead gene — **would fail in the lipid context**, which is precisely the metabolic context closest to the WWOX–HDL/lipid axis already present in the model (`PAPER 062`, `PMID 24871327`). A multi-gene panel with direction declared per context is the defensible form; a single gene is not.
- **What it is NOT.** It is not a flux measurement: the paper measures mRNA, protein by IHC and occupancy, never respiration or glycolytic flux. It is not a neural datum: no endpoint of the paper is neurological.
- **`PREMISE: DEFAULT_FROM_TEXTBOOK`** on the never-written assumption that *«the targets of HIF1α» are a stable set* that moves as a block. It is a research target, not a foundation — and here it is already falsified within a single tissue and a single species.
- **REVIVAL_TRIGGER:** a measurement of HIF1α occupancy on *Pdk1* and *Ldha* promoters in WWOX-deficient tissue, or a glycolytic panel measured in the same animals in two metabolic contexts with the comparator drawn in both. It would close boundary 2.1 or extend it.
- **Interconnections:** [[claim_registry_current#CLAIM 025]] (candidate `CC-20260909-29724996-01`) · [[claim_registry_current#CLAIM 009]] · [[paper_registry_current#PAPER 061]] (`PMID 30755385`, muscle knockout — it is from there that the PDK1 bridge arrives) · [[paper_registry_current#PAPER 062]] (`PMID 24871327`, lipid axis).

#### An adjacent negative doing positive work, and a programme with the opposite course

`Supplement S4A` — never cited by the running text — shows that under HFD the weight curves of control and knockout are **overlapping across all 19 sampled points**. The tumour excess under the lipid diet (11/12 against 4/18) is **therefore not** a confounder from differential obesity: it is a clean null that strengthens the positive result that accompanies it.

🔵 **Append-only rectification, 2026-09-28 (task `a1-residue-repairs`, from the reading census decision-A1 `vps_recovery_20260925/a1_reading_census_20260928.md` § 3 C1) — the two folds of the sentence below are wrong, and the manifest next to it refutes them.** The following sentence reads the **bar height** on the «Fold Change» axis as if it were a ratio over its own time-matched control, whereas the axis is normalized to the **1-month** control. Measured on the vector geometry of the supplement PDF and recorded in `deepdive_manifests/PMID29724996.json` `entries[37]`: at **1 month** the knockout sits at ~24.2 against a time-matched control of ~0.87, that is **~28× over the control** (limits 27.8–29.6); at **3 months** the elevation over the control is **~7.4×**, **not ~24×**. This is exactly the correction verified on the VPS checkout on 2026-09-13 (*«`discovery_ledger_current.md` is **non-canonical** — and the 3-month value there is now verified correct»*) and **never carried over to `main`**: the census classifies it `CONTRADICTS`, `main` against itself. ⚠️ **No canonical registry carries a CTGF value**, so the reasoning that this entry supports — two transcriptional programs with opposite time course — **does not change in substance**: it rests on the significance markers and on the timepoints, not on the magnitude of the ratio. What is rectified is the number, in the most-read non-canonical surface. **No other content of this entry is modified, and the original text is left standing below so that the rectification is legible without git.**

`Supplement S2B` carries **CTGF**, canonical **YAP/Hippo** target, elevated ~24× at 1 month (`***`) and at 3 months (`*`), and **back at control** at 6 and 10 months. The glycolytic program instead separates **only** at 6 and 10 months. Two transcriptional programs with **opposite time course** in the same model: the Hippo branch moves early and switches off, the glycolytic one switches on late. This is an argument against the causal ordering proposed by the authors — which treats glycolytic deregulation as the driver of proliferation — because proliferation (Ki67 `***` already at 1 month, Fig 3e) and CTGF precede the glycolytic signal by months. `IPOTESI`, anchored to `entries[37]` and `entries[24]`.

### DL-MECH-106 — **In SAOS-2 WWOX mRNA sits at ~45% of normal while WWOX protein is barely detectable: an mRNA-preserved / protein-lost signature the paper never connects to its own discussion of degradation**

- **Classification:** `DATO` on the two panels, both read from fingerprinted pixels · `INFERENZA` on the mRNA/protein discordance being real rather than assay noise · `IPOTESI` on a turnover route.
- **Source:** `PMID 20530675` — Kurek et al. 2010, *Cancer Research* 70(13):5577–86 (**not** *Oncogene*; see DL-REPO note below). Receipt `FTR-20260909-20530675-01` (`complete_fulltext_read`). Locator `entries[25]`. `file:files/figures/PMID20530675/nihms263536f2.jpg @ 29e83e08…`.
- **The finding.** Figure 2A labels every bar with its value: hBM 1.00, MG-63 0.10, KHOS 0.09, SAOS2 **0.45**, HOSC-1 0.08, U2OS 0.70, MCF-7 0.74, MDAMB231 0.15. Figure 2C is an eight-lane WWOX immunoblot in which **SAOS-2 carries a barely detectable band**, indistinguishable from KHOS — a line with **five times less** WWOX mRNA. The authors describe the four human OS lines collectively as *"barely detected"* at protein level and never remark that one of them retains nearly half of normal transcript.
- **Why it is a lead and not noise, and what it does NOT identify.** `mRNA preserved + protein lost` locates the loss **post-transcriptionally** and says nothing further. 🔴 **The cause remains unresolved and this paper excludes none of the alternatives:** accelerated **turnover**, **impaired translation**, **insolubility** (protein made but partitioning out of the extracted fraction), or a technical floor of epitope accessibility and antibody sensitivity — the blot is semi-quantitative with no loading-normalised densitometry. Collapsing it to degradation is the over-transfer already corrected once here: the P252A finding (normal mRNA, accelerated turnover, **no** rescue with MG-132, rescue with lysosomal probes, HSC70 co-IP) that `gold_is_in_the_details.md` carries as its worked example. The Discussion of this very paper says *"Alteration of WWOX in cancer has also been shown to be associated with LOH, HD and enhanced protein degradation"* — citing its reference 5 — and **never applies it to its own panel**, where the candidate is sitting.
- **An adjacent absence that sharpens it.** **U2OS — the only human OS line with high WWOX mRNA (0.70) — has no lane on the protein blot at all.** So the one line that could have discriminated "high mRNA → high protein" from "high mRNA → low protein" is the one line not measured. The same paper separately records that U2OS is one of the two lines where the WWOX/RUNX2 inverse relationship fails.
- **What it is NOT.** Not a demonstrated degradation route: there is no chase, no inhibitor, no half-life, no route determination anywhere in the paper. Not loading-normalised: panel C shows GAPDH but no densitometry, so "barely detectable" is semi-quantitative by inspection. Not a WWOX-DEE observation: this is a somatic osteosarcoma line and **nothing here transfers a phenotype** to the reference genotype. `ESPANSIONE` / T3.
- 🔴 **`PREMISE: DEFAULT_FROM_TEXTBOOK`** on the unwritten assumption that **low protein implies low transcription** — the assumption that let four lines be grouped as one phenotype. It is a research target, not a foundation, and it is already contradicted inside this single panel. The mirror guard also applies: the P252A → Q230P over-transfer was itself corrected on audit, so this lead must not be carried toward any WWOX-DEE allele.
- **`REVIVAL_TRIGGER`:** a cycloheximide chase in SAOS-2 with proteasomal versus lysosomal/CMA inhibitors, **together with** a soluble/insoluble fractionation and a polysome or metabolic-labelling readout — the three are what separate turnover from translation from insolubility, and any one alone would leave the other two standing. A loading-normalised WWOX protein quantification paired with its transcript is the cheap first step. Until then only the **location** of the defect is supported, never its route.
- **Interconnections:** [[framework/master/gold_is_in_the_details]] (the P252A worked example) · [[claim_registry_current#CLAIM 019]] (Q230P — named here only to mark the boundary this lead must **not** cross) · `PMID 16223882` (Fabbri 2005, the Ad-WWOX source, unread and assigned to `scientist-c` in a later wave of `AQEILAN-FT-C-001`).
- 🔴 **CORROBORATED IN A SECOND CONTEXT — 2026-09-09** (`scientist-c`, `PMID 21115974`, receipt `FTR-20260909-21115974-01`, locator `entries[11]`, `file:files/figures/PMID21115974/zh89991065650002.jpg @ bdd7b371…`). The same **preserved mRNA / lost protein** decoupling appears in **six HTLV-I-positive and ATL T-cell lines**, that is, in a different tissue and in a different disease. Figure 2E (mRNA, % of Jurkat): C8166 ~75, MT-2 ~44, SLB-1 ~60, Hut102 ~38, TL-Om1 ~75, ED40515(−) ~9. Figure 2F (protein, **percentiles printed on the panel**): 22.4 · 28.9 · 21.1 · 11.8 · 51.3 · 3.95. **The protein is lower than the mRNA in all six.** The paper says so in a single line — *«repression of WWOX expression was stronger at the protein level»* — and never returns to it. ⚠️ **Limit carried with the datum, not detached from it:** the two panels use **different normalisers** (β-actin for 2E, Hsp90 for 2F), they are single runs, and **neither carries significance marks**. It is a **direction consistent across six lines**, not a tested decoupling. 🔴 **And the proposed mechanism remains not shown here too:** the authors attribute the protein loss to ubiquitination and proteasomal degradation *«through both Tax-dependent and -independent mechanisms (data not shown and see Figure 6D)»* — but Figure 6D **has no Tax-free lane at all** (Tax covers all nine) **and no ubiquitin readout**. Both halves — the *Tax-independent* one and the *ubiquitination* one — rest on what is not shown. **What this second occurrence changes:** the signature is not a property of SAOS-2 or of osteosarcoma. It remains, however, **post-transcriptional localisation and nothing more**: neither context separates turnover, translation and insolubility, and the `REVIVAL_TRIGGER` above applies unchanged to both. `ESPANSIONE` / T3 in both contexts — **nothing transfers to the reference genotype**.

#### DL-METH-107 — a scope failure that modality screens cannot catch, plus the supplement rule it demonstrates

`PMID 20530675`'s Figure 5 is titled *"Inverse association of WWOX and RUNX2 expression in osteosarcoma"* while **Supplemental Table 8 shows no inverse association in any stratum of the 56 paired human cases**, and the biopsy stratum trends the **opposite** way (WWOX-strong tumours RUNX2-positive 7/9 = 78% versus 5/11 = 45% in WWOX-low; odds ratio **4.20 in the same direction**, Fisher p = 0.197; resections OR 1.10, metastases OR 1.20, pooled OR 1.46, p = 0.59). The authors hedge **correctly and in print** in the Results and again in the supplement legend. **The modality is intact; what travels beyond the evidence is the SCOPE of a title** — so a screen that looks for missing or weakened modals finds nothing here. `DL-METH-094` covers modality compression; **scope generalisation in a figure title is its sibling and needs its own check**, because the remedy differs.

The same reading demonstrates a second, cheaper rule. **Four of this paper's findings live only in the supplement and none is visible from the main text**: the reversal above; the penetrance contradiction (Figure S1's legend reports **19/22 = 86%** of knockout mice with tumours against the body's *"100%"* and Supplemental Table 1's 15+7=22, with the footnote *"only one femur was analyzed by microCT in 3 mice"* showing two animals were scored **bilateral on a single imaged femur**); the clone- and control-dependence of the rescue (Figure S4: parental HOS ~102 colonies, **empty vector ~60**, clone 11 ~8, **clone 8 ~48** — the vector alone removes ~41% and the two clones of one construct differ ~6-fold, while the main figure shows only clone 11); and the antibody gap in Figure S6, whose legend names a **rabbit polyclonal** anti-Runx2 that neither Methods section describes and for which the only Runx2 secondary described is **anti-mouse**. `IPOTESI` for the general rule, `DATO` for these four instances: **where a supplement is lawfully retrievable, the paired data that qualify a headline are disproportionately likely to be in it.**

### DL-THER-106 — **A responder subset to antiepileptic therapy exists in the published WOREE cohort, is visible only in the supplement, and the review's running text states the opposite as a flat negative**

- **Classification:** `DATO` on the tabulated per-patient response rows, read from the deposited supplement · `INFERENZA` on the responder subset being real rather than reporting noise · `IPOTESI`, and nothing stronger, on any regimen pattern.
- **Source:** `PMID 33916893` — Banne et al. 2021, *Cells* 10(4):824, DOI 10.3390/cells10040824. Receipt `FTR-20260909-33916893-01` (`complete_fulltext_read`). Locators `entries[12]` (the body's negative), `entries[20]`, `entries[21]`, `entries[22]` (the responder rows). `file:files/supplement/PMID33916893/TableS1_extracted.txt @ 4cefb752…`.
- **The finding.** Section 8 opens its therapeutic discussion with a flat negative — *"However, they are not effective, with most individuals becoming refractory to treatment"* — and cites Table S1 for it. Table S1's per-patient `AEDs-Responsed?` column **supports the word "most"** and simultaneously records responders the running text never mentions: **VPA + steroids — "yes"** (Emirati, homozygous exon-5 deletion); **PB + VGB + ACTH — "Yes"** (Romanian, `c.918del` E306fs, West syndrome); **PB + TPM — "Yes"** (Chinese, `c.229_230+2delGAGT`); one Italian patient **seizure-free since 2 y 3 m**; one Japanese patient **initially drug-resistant who then responded to lamotrigine plus sodium valproate**; and, in SCAR12, **two of the four P47T siblings on phenobarbital-containing regimens**. The review's own text carries none of this.
- **Why it is a lead and not noise.** These are six independent primary reports, each recording an explicit positive response in a disease the same paper describes as pharmacoresistant. A blanket "not effective" is the kind of negative this repository treats as the dangerous direction: *a false positive gets tested and dies; a false negative is silent, permanent and self-reinforcing.* If "WOREE does not respond to AEDs" propagates as background knowledge, nobody re-examines the responders, and the subset that did respond is exactly the population a mechanistic question would start from.
- 🔴 **What it is NOT, and the alternative explanation stated with the finding rather than after it.** **Hypsarrhythmia and West syndrome are frequent across this cohort, and ACTH and corticosteroids are standard of care for infantile spasms *generally*.** A responder subset concentrated on hormonal regimens is therefore at least as well explained by ordinary West-syndrome pharmacology as by anything WWOX-specific, and this table cannot separate the two. Further: `Yes` is **nowhere defined** in the supplement — it is not seizure freedom, a percentage reduction, or any stated endpoint; the rows come from **more than 21 heterogeneous primary reports** with no common protocol; there is **no control arm, no dosing, no duration and no follow-up standardisation**; responders may simply be milder phenotypes rather than drug responses; and publication bias runs toward reporting a success. **Not a treatment proposal, not a comparative-effectiveness signal, and not medical advice.**
- **It does not reopen a closed adjudication.** `therapeutic_overclaim_closure.md` row **A1** already fixes vigabatrin as *"symptomatic, does not modify WWOX; the most solid 'buy-time' base"*. This lead is consistent with that and adds nothing disease-modifying: symptomatic response is the only thing on the table here.
- 🔴 **`PREMISE: DEFAULT_FROM_TEXTBOOK`** on the unwritten assumption that **a syndrome described as "refractory" has no responders worth enumerating**. That assumption is what let a per-patient column with six positives be summarised as a flat negative by its own authors. It is a research target, not a foundation.
- **`REVIVAL_TRIGGER`:** any of — (1) the primary reports behind the six responder rows read at full text, with the actual endpoint behind each "Yes" recovered, which is the cheap first step and is purely acquisition work; (2) a WWOX-DEE cohort in which hormonal-therapy response is reported **stratified by the presence of infantile spasms**, which is the single comparison that would separate West-syndrome pharmacology from a WWOX-specific effect; (3) any prospective or registry series reporting seizure outcome by regimen in genetically confirmed WWOX-DEE. Until at least (1) and (2), only the **existence** of the subset is supported, never a regimen preference.
- **Interconnections:** [[claim_registry_current#CLAIM 001]] (vigabatrin/VABAM — `Status: conflicting evidence`; this lead touches the same drug class and changes nothing about that conflict) · [[paper_registry_current#PAPER 040]] · `PMID 29808465` (Johannsen — the Q230P cousins, recorded here as **refractory to multiple AEDs and to the ketogenic diet**, i.e. the reference allele sits on the non-responder side of this very table) · [[framework/master/gold_is_in_the_details]] (rule 5: the paired data that qualify a headline are disproportionately likely to be in the supplement — this is a second instance, after `DL-METH-107`).

### DL-MECH-107 — **WWOX has a regulatory architecture in intron 8, and after 68 deep dives this corpus has opened it exactly once**

- **Classification:** `DATO` on each of the four elements below as reported · `INFERENZA` that intron 8 is a regulatory region in its own right · `ESPANSIONE` on any transfer to the reference genotype.
- **Source:** `PMID 18674750` — Lee et al. 2008, *Am J Hum Genet* 83(2):180–192. Receipt `FTR-20260909-18674750-01` (`complete_fulltext_read`, 0 gaps). Locators: the tag-SNP design entry, the rs2738577/rs2550606 tagging entry, the intron-8 second-enhancer entry, and the Figure S2 panel attestation `file:files/figures/PMID18674750/S2_native.png @ 88f94f07…`.
- 🔴 **Measured, not asserted:** `grep -rlisE 'cis-regulatory|enhancer|intron 8'` over the 68 files in `deepdive_manifests/` returns **1**, and it is this paper's own manifest. Nine manifests mention HDL, lipid or cholesterol at all. **Every mechanism this corpus has read is protein-level.** Field density agrees: `WWOX AND cis-regulatory` returns **3** records on PubMed against **693** for `WWOX[tiab]` (2026-09-09).
- **What sits in that one intron — four independent things.** (1) `rs2548861`, inside a 211 bp computationally predicted cis-regulatory element within a 235 bp phastCons conserved element, with a demonstrated allele-specific effect on reporter activity in HepG2 (p = 0.0004 and 5.3 × 10⁻⁶ against the nonrisk haplotype) and allele-preferential nuclear-factor binding. (2) A **second** functional enhancer in the same intron, demonstrated *in vivo* in transgenic mice by a third party (ref 42 → `PMID 17086198`, `FT-071`). (3) `rs2667590`, the top regional hit of a lipid GWAS, in the same intron with **no LD** to `rs2548861` (r² < 0.02) (ref 12 → `PMID 18193043`, `FT-081`). (4) **Three distinct regions of homozygous deletion** in the same intron in AGS gastric adenocarcinoma lines (ref 43 → `PMID 10861292`, `FT-080`).
- **Why it is a lead.** A disease model built entirely on protein-level lesions has no object for "what regulates WWOX expression, and what happens when that regulation is perturbed rather than the protein". Two functional elements plus two independent association signals in one intron is enough to make that a subject rather than a curiosity.
- 🔴 **What it is NOT.** `rs2548861` is a **tag** capturing `rs2738577` (r² = 0.93) and `rs2550606` (r² = 0.96), neither separately genotyped, so the causal variant is unresolved and the functional work was done on this SNP **by choice of tag, not by genetic resolution**. The entire functional arm is **HepG2**, a hepatocyte line, and speaks to nothing neural. The reporter constructs *reduce* activity relative to empty vector, so the element is repressive **in this assay**, and whether the risk allele corresponds to more or less WWOX protein in vivo is **not established** — any claim that it lowers WWOX is `IPOTESI`. And the one arm that would test orientation-independence was run and never reported (see the dossier, §2.4).
- **`PREMISE: DEFAULT_FROM_TEXTBOOK`** on the unwritten assumption that **a tumour-suppressor gene's disease biology is a protein-level story**. That assumption is what makes a regulatory intron invisible for 68 readings. It is a research target, not a foundation.
- **`REVIVAL_TRIGGER`:** any of — (1) `PMID 17086198` read at full text, recovering what the transgenic enhancer assay actually showed and in which tissues; (2) any study reporting WWOX expression stratified by intron-8 genotype in **human brain or neural tissue**, which is the only thing that would make this axis touch the reference genotype; (3) any WWOX-DEE or SCAR12 cohort in which a non-coding intron-8 variant is reported.
- **Three further intron-8 association signals, read 2026-10-02 (`CC-20261002-B-INTRON8-01`) — none fires a trigger above.** Marmoset, PMID 37501399: one 17-SNP haplotype in the last intron of the marmoset WWOX model transcript, suggestive pedigree association with handling-evoked seizures (λ 0.825, no genome-wide signal). Human infants, PMID 28763065: rs10514437 (chr16 78,492,860 on GRCh37, 26,211 bp into intron 8; the 78.459 Mb figure first recorded here is the GRCh38 coordinate and must carry its build, since unlabelled it reads as intron 7 against this ledger's GRCh37 exon map) 🔵 Blind locator audit, 2026-10-04 (`BATCH_20261004_007`): 🔴 the article and its supplement print **no numeric position for this SNP and declare no build for it** — the only placement in the source is graphical, on a regional-association panel, pixel-measured at about 78.49 Mb — so BOTH coordinates in this entry are EXTERNAL DERIVATIONS labelled `INFERENZA`, not source values. The same audit found moderate-LD proxies in the window reaching about -log10 p 3.11, so this SNP is not the isolated single point earlier recorded here. with white-matter volume, P 1.56e-8 against a study threshold of 1.25e-8, unreplicated, minor allele with more white matter. Human infants, PMID 41378749: rs28688166 (chr16 79.010 Mb) with spina bifida, nominal, imputed, not technically replicated. 🔴 **Not convergence:** intron 8 is most of the gene, so landing there is the base rate (`PREMISE: INFERENZA`); the two human SNPs are ~551 kb apart on unrelated traits; none reports expression BY GENOTYPE, and none reports function (narrowed 2026-10-04, `CC-20261004W13-A-INTRON8-01`: the earlier *«none reports expression»* was false of PMID 28763065, whose Supplementary Appendices 2-3 — acquired in that wave and absent until then — are WWOX developmental expression plot books by brain region and by exon, postnatal above prenatal in 16 of 16 panels BY DIRECTION — 15 BrainSpan regions plus one BrainCloud prefrontal panel, the hippocampus being the only panel whose difference is not significant (P 0.1055, q 0.151) rather than the only one pointing the other way, re-measured from the vector points by blind audit on 2026-10-04; they are stratified by AGE, never by genotype, so trigger (2) still does not fire) 🔵 Blind locator audit, 2026-10-04 (`BATCH_20261004_007`): the exon-level appendix is **amygdaloid complex only**, and of the two exonic segments recorded here one lies in intron 5, not intron 8, so the segment-level reading must name which segment it means.. Trigger (2) needs expression by genotype in human brain and trigger (3) a WWOX-DEE or SCAR12 cohort — neither is supplied.
- **Interconnections:** `FT-071` (updated 2026-09-09) · `FT-079`–`FT-082` · [[framework/master/gold_is_in_the_details]] rule 3 — a lipid-genetics paper carrying a mechanism class the entire syndrome literature has not supplied is the parity principle in its cleanest form: **the gene arrives here from outside its own literature entirely** (Pajukanta P: 2 WWOX papers out of 174).

### DL-METH-108 — **An Elsevier PDF text layer substitutes `¼` for `=` and the digit `3` for `×`, and only its control characters stand between it and a surface that would verify quotes nobody wrote**

- **Classification:** `DATO` on the measured substitution map · `DATO` on the guard behaviour, both branches executed.
- **Source:** `PMID 18674750`, `files/fulltext/PMID18674750_Lee2008.pdf @ b245190b…` against `files/fulltext/PMID18674750_Lee2008_PMC.html @ 3555e9e9…`. Receipt `FTR-20260909-18674750-01`.
- **The map, decoded quantitatively rather than guessed.** The PDF layer holds **74 `U+0002`** and **5 `U+0003`**; the clean HTML of the same article holds **exactly 74 `−`** and **exactly 5 `°`**. The one-to-one count match is what identifies the substitution instead of inferring it from context. On top of the controls sit **printable** substitutions: **`¼` for `=` (65 occurrences)**, **digit `3` for `×` (12 in `× 10` constructions)**, `b` for `β`, `0` for `′`. So the page's `p = 6.9 × 10⁻⁷` extracts as `p ¼ 6.9 3 10[U+0002]7`, and `MES = β × P (1 − P)` as `MES ¼ b 3 P (1 [U+0002] P)`.
- 🔴 **The measured gap, both branches run against `deepdive_manifest.py`'s own screen.** As extracted the surface is **REFUSED** — the C0 check fires. With the controls stripped, exactly as a well-meaning "repair" would, the surface is **ACCEPTED**, while 65 `¼`-for-`=` and 12 digit-3-for-`×` remain. The suspicion-by-absence check cannot save it either: the text contains 5 `<` and 9 `>` from `p < 0.05`, so `operators == 0` is false. **The only thing standing between this document and a surface that verifies quotes reading `p ¼ 6.9 3 10⁻⁷` is the presence of the control characters — which is precisely what the protocol warns a repair removes.**
- **Why the existing guard does not catch the printable half.** `PRINTABLE_SUBSTITUTIONS` carries three patterns — `q` for `±`, `D2` for `χ²`, `t` for `×`. Note the third: **the same glyph, `×`, is substituted as `t` by one extractor and as the digit `3` by this one.** A substitution table is a property of the *producer*, not of the corpus, so the pattern list grows one publisher at a time and its gaps are invisible until a document from a new producer arrives.
- **`REVIVAL_TRIGGER`:** any corpus PDF from a different producer whose statistical operators vanish while its control characters do not — that is the signature that a third substitution table exists and is unmodelled.
- **Interconnections:** [[framework/protocols/fulltext_read_receipt]] (*a text layer is not its page*) · [[framework/master/gold_is_in_the_details]] rules 5c–5e · the capability micro-upgrade this wave shipped, which adds the Elsevier signature to the printable screen.


### DL-METH-109 — **The clinical data are there, the driver is never measured, and the only viral transcript measured sits in a supplementary figure that the text never cites**

- **Classification:** `DATO` on the absence of citation and on the absence of any measurement of Tax in the patients (both verified mechanically) · `INFERENZA`, **conditional on a declared assumption**, on the missing WWOX/HBZ tracking · a finding of **method**, not of biology.
- **Source:** `PMID 21115974` — Fu J, Qu Z, … **Xiao G** (corresponding), *Blood* 2011;117(5):1652–1661. Receipt `FTR-20260909-21115974-01` (`complete_fulltext_read`, 35 locator). Locator `entries[16]`/`entries[17]`/`entries[18]`. `file:files/figures/PMID21115974/supplement_page3_200dpi.png @ d5ec90a9…`.
- **The fact.** The paper concludes that the repression of WWOX is *«an HTLV-I pathophysiologic event»* relying on **Figure 2G**, nine primary ATL patients. 🔴 **Tax is never measured in the patient material** — verified by reading *Clinical samples* in the Methods and every occurrence of `ATL patients` / `primary ATL` / `PBMC` in the body. The **only** viral transcript measured in those same nine patients is **HBZ**, in **Supplementary Figure S3** — and the main text **never cites it**: `supplemental Figure 1` and `supplemental Figure 2` appear, `supplemental Figure 3` does not, and the string **`HBZ` appears nowhere** in the body or in the abstract.
- **The numbers, read from the pixels** (S3 normalised to ATL #1 = 100): healthy controls ~3 · ~0 · ~0; ATL patients #1 ~101, #2 ~13, #3 ~2, #4 ~3, #5 ~2.5, #6 ~23, #7 ~4, #8 ~1, #9 ~3.5. Against Fig 2G (WWOX, % of control #1): #1 ~35, #2 ~76, #3 ~41, #4 ~20.5, #5 ~31, #6 ~27, #7 ~26, #8 ~39.5, #9 ~100.
- ⚠️ **The assumption is declared because a blind audit demanded that it be.** *Nothing* in the two captions, in the two panels or in the Methods states that `ATL #1–#9` indicates **the same patients in the same order** in 2G and in S3. **Under that assumption** WWOX does not follow HBZ: the patient with the lowest WWOX (#4, ~20.5) has HBZ ~3, while the one with by far the highest HBZ (#1, ~101) has WWOX only moderately reduced (~35). **Without that assumption**, the **absence of any measurement of Tax in the patients** still stands, unconditioned.
- **Why it is a finding of method and not of biology.** No pass over title, abstract, captions or main text could have found it: **it exists only in the supplement, and only in the pixels**. It is rule 4 of [[gold_is_in_the_details]] taken from the opposite side compared with `DL-METH-079` — there the surface that travels *said what was false*, here the surface that travels **is silent about a datum that the paper collected, deposited and did not discuss**.
- **What it is NOT.** It is not an accusation of concealment: HBZ in 2011 had only just entered the ATL model and the figure could be the residue of a revision. It is not a refutation of the Tax→noncanonical NF-κB→WWOX mechanism, which in the **cell lines** is supported by experiments that are shown. **It is a limit on the clinical link alone of the chain** — the only one that carries the paper from the lines to human beings.
- **`PREMISE: DATO`** on the non-citation (verified mechanically on the extracted body) · 🔴 **`PREMISE: DEFAULT_FROM_TEXTBOOK`** on the implicit assumption that *in primary ATL the driver is Tax* — in overt ATL the expression of Tax is frequently silenced while HBZ persists, and the paper does not address the question. It is a research target, not a foundation.
- **`REVIVAL_TRIGGER`:** a **paired measurement of Tax and HBZ** in primary ATL material together with WWOX reopens the question in both directions — it would confirm the model if WWOX followed Tax, or shift it to HBZ if it did not. In its absence, the phrase *«pathophysiologic event»* remains supported by a correlation without its driver.
- **Interconnections:** `DL-METH-079` (a surface that travels and says the opposite of its own paper) · `DL-MECH-106` (same source, mRNA/protein signature) · [[claim_registry_current#CLAIM 023]] (corroborated on the title, **not** narrowed on the mechanism by this reading) · [[gold_is_in_the_details]] rule 5 (*the supplement is where a title is contradicted*).


### DL-METH-110 — **An open-access archive can distribute figures at 532 px and at the same time deposit their 4× streams in its own rendering PDF: "native" resolution is a property of the route, not of the article**

- **Classification:** `DATO` on the measurement of the two resolutions and on the identity of the route · a finding of **method**, disease-agnostic.
- **Source:** `PMID 41562193`, receipt `FTR-20260909-41562193-01`. `files/fulltext/PMID41562193_Druck2026_EuropePMC_render.pdf @ 9424664260a70125…` against the `supplementaryFiles` archive of the same Europe PMC request.
- **The fact, measured.** The Europe PMC `supplementaryFiles` archive for `PMC12820907` delivers the three main figures as JPEG images of **532×378**, **496×662** and **532×335**. The **same** content is embedded in the `pdf=render` PDF as image streams of **992×1323**, **2085×1313** and **2084×1479** — about **4× linear** for two of the three. `Document.extract_image()` on xref returns the **embedded stream**, not a rasterisation of the page: these are the figure bytes of the deposit, not a reconstruction.
- 🔴 **Why it matters, and it is not a convenience detail.** At 532 px a 96-substitution panel is not legible and a stacked bar cannot be segmented. The three load-bearing statements of this reading — SBS40c absent from **every** Wwox sample (11 bar columns inside the Fhit bracket alone, **zero** inside the Wwox one), the sample with the highest mutational load being a **wild-type**, and the 29.4% of the signal in signatures that the legend itself declares artefactual — **all three exist only in the pixels**, and none would have been measurable at the resolution that the archive distributes. Rule 5c says *figures inspected at the original resolution*; this case shows that **«original» has to be looked for, because the most obvious route of the same archive serves a degraded one**.
- **The route, reproducible.** `supplementaryFiles` → display JPEG; `?pdf=render` → `extract_image` on every xref → native streams. Both versions must be fingerprinted and kept: the archive one is what the repository *distributes*, the xref one is what the reading was done on, and the dossier must be able to say which.
- **The twin case, for which the xref route does not exist.** Supplementary Figure 1 of the same article is **vector and contains no raster at all**: there the pixels must be *produced*, not extracted, and the correct form is the recipe of rule 5e — digest of the source PDF, page, dpi, renderer, digest of the output (`page_renders` in the manifest). The two situations resemble each other and must be kept distinct: **extracting** an existing stream and **rendering** a vector are different evidentiary acts.
- **`PREMISE: DATO`** on the resolution measurements, both verified on the files · **`PREMISE: INFERENZA`** on the fact that the embedded stream is the authors' version rather than an intermediate version of the typesetter — not verifiable from outside, and declared because the reading rests on it.
- **`REVIVAL_TRIGGER`:** an article in which the streams of the render PDF turn out to be **at a lower resolution** than the archive files, or visibly recompressed with respect to them, would show that the hierarchy is not general and that the route must be chosen per article and not per repository.
- **Interconnections:** [[framework/master/gold_is_in_the_details]] rule 5c (*figures at the original resolution*) and 5e (*publish the derivation, not the derivative*) · [[framework/protocols/fulltext_read_receipt]] (*a caption is not its figure*) · `DL-METH-108` (degraded textual surface) — same defect on the axis of images instead of text: **the convenient surface is not the evidentiary surface**, in both cases.


### DL-MECH-111 — **A Tier C minireview defines ubiquitination as a route to the proteasome, cites ACK1, and thereby hands `DIS-001` the primary provenance it lacked — while itself remaining an instance of the false premise that had closed it**

- **Classification:** `DATO` on what the review states and on where it states it · `INFERENZA` on the transferable structure (existence of a **regulated** degradation route for WWOX) · **secondary source**: no claim gains or loses evidentiary support from this reading.
- **Source:** `PMID 24510053` — Gardenswartz A, **Aqeilan RI**, *Exp Biol Med* 2014;239(3):253–263. Receipt `FTR-20260909-24510053-01` (`complete_fulltext_read`, `first_read`, 9 locators **all page adjudication**). Locator `entries[4]` (proteasomal definition), `entries[5]` (ACK1), `entries[6]` (E3 negative). Crop `p02_ubiquitination_proteasome_definition.png @ b16b9ccbc01d…`, `p02_ack1_polyubiquitination.png @ ab623a24f57c…`, `p02_no_e3_ligase_known.png @ f8ea1d9dc520…`.
- **The fact.** The review defines ubiquitination as the cascade that marks proteins *«and thus designated for degradation via the proteasomal system»* — a **flat universal**, with **no linkage determination at all** in the whole paper, cited to ref. 30, which is a review on **bone formation** with no WWOX data. It is verbatim **`D-01`** of the table `DEFAULTS THAT BIT US` (*polyubiquitination → proteasome*), whose recorded cost is *«Discarded a testable ACK1/ITCH cascade for days»*.
- **And in the same section** it names **Ack1**, an intracellular tyrosine kinase that induces the polyubiquitination and degradation of WWOX in prostate carcinoma cells, with the authors' own modal — *«suggesting»* — on the causal step, citing **ref. 31 = PMID 16288044** (Mahajan, *Cancer Res* 2005): **the primary source of the cascade on which the active and reopened rejection `DIS-001` rests** («Inhibiting ACK1/ITCH will not rescue Q230P»), whose declared load-bearing premise is *«that this route ends in the proteasome»*.
- 🔴 **The convergence, and its direction.** The review **supplies** `DIS-001` with the provenance it lacked; **is** a fresh instance of the false premise that had closed it; **resolves nothing** about linkage, because it never determines a chain type. **Proposed disposition: `DIS-001` strengthened in provenance, verdict unchanged — it remains reopened.** The reading that could move it is PMID 16288044, and `fulltext_receipts.py status` on that PMID returns **an empty list**: it has never been opened.
- **A dated negative, not to be circulated without its date.** *«So far no ubiquitin E3 ligase was associated with WWOX under normal or disease states.»* It is a **2014 snapshot already superseded** — the ACK1/ITCH thread of this same corpus names **ITCH**, an E3 ligase, in the WWOX P252A context. `REVIVAL_TRIGGER` **satisfied on arrival**: and it is exactly for this reason that the date must travel attached to the sentence. A negative of this form, carried forward without a date, is the silent, self-reinforcing false negative that `epistemic_discipline` §2 exists to prevent.
- **Field density, measured 2026-09-09.** `WWOX AND Ack1` returns **4 records** in all of PubMed; `WWOX AND (E3 ligase)` 18; `WWOX AND ubiquitination` 24; `WWOX AND cancer` 524. The degradation route that this review names is among the **sparsest** literatures that touch the gene — and it is the one on which a live rejection hangs.
- **What it is NOT.** It is not an accusation against the review: in 2014 the proteasomal definition was textbook, and it is precisely for this reason that `D-01` exists. It is not a confirmation that ACK1 causes the loss of WWOX in human disease: the human arm is a **correlation** between increased p-Ack1 and reduced WWOX in prostate, and the authors write *«suggesting»*. It is not transferable to the clinic of the reference genotype: screening on the **body** (38,845 characters, list of the 103 references separated beforehand) → **zero** occurrences of `epilepsy`, `seizure`, `brain`, `CNS`, `WOREE`, `encephalopathy`, `ataxia`, `recessive`, `syndrome`, `Q230`, `SCAR12`.
- **`PREMISE: DEFAULT_FROM_TEXTBOOK`** on *polyUb → proteasome*, here asserted as a **definition**: not a foundation, a research target. · **`PREMISE: INFERENZA`** on the fact that the group accurately reports its own murine phenotypes (refs 13, 14), not verified here.
- **`REVIVAL_TRIGGER`:** a linkage determination (K48 vs K63) on WWOX in any system withdraws the ambiguity and makes `DIS-001` decidable; the reading of **PMID 16288044** is the step that this reading recommends and deliberately does not take.
- **Interconnections:** [[dismissal_ledger_current]] `DIS-001` (provenance) and `D-01` (instance in the wild) · `DL-METH-108` (degraded textual surface) — here the same defect imposed **nine page adjudications**, first application of rule 5e in this deployment · [[gold_is_in_the_details]] rule 1: a **Tier C, «background corpus only», clinical relevance LOW, «no deep-dive performed»** placeholder contained the primary provenance of an active rejection. The tier ordered the reading; it never authorised skipping it.


### DL-METH-112 — **A caption announces the histology of the experiment's tumours and shows two panels that are **both** control arms: the experimental arm occupies zero pixels, and the absence is visible only by opening the image**

- **Classification:** `DATO` on what the panel contains and does not contain, measured on the pixels at 900 dpi · `INFERENZA` on the transferable structure of the defect.
- **Source:** `PMID 18460020` — Nakayama S, Semba S, Maeda N, Aqeilan RI, Huebner K, Yokozaki H, *Cancer Sci* 2008;99(7):1370–1376. Receipt `FTR-20260909-18460020-01` (`complete_fulltext_read`, `first_read`, 34 locators, 15/15 panels read as pixels). Locator `entries[26]` (visual attestation, `panel_qualifies_text` → `entries[17]`), artefact `fig2Bb_histology.png @ f42ebf51c18c14e1`.
- **The fact.** The caption of Figure 2 reads *«(b) Histological examination of the s.c. tumors (hematoxylin & eosin (HE). staining).»* The panel contains **exactly two** H&E images, labelled in focus **`Control`** and **`Ad-GFP`**. **There is no Ad-WWOX panel.** Both images shown are control arms: what a reader takes for a treated-versus-untreated histological comparison **compares two untreated tumours with each other**.
- 🔴 **Why it is not an accusation but a structure.** The absence is the **honest** consequence of panel (c): in the Ad-WWOX arm **no** measurable tumour formed in 7 weeks in 5 mice, so there was nothing to section. The defect is not the datum — it is that **neither the caption nor the running text says so**, and that the only way to notice is to open the image and count the panels.
- **The transferable form, and this is the capital one.** *When an experimental arm produces **zero** events, the panel that should show it does not contain a negative result: it contains nothing.* An absent negative and a negative not shown are indistinguishable in the caption and distinguishable only in the pixels. **The check to run is arithmetic and costs seconds: count the panels declared by the caption and the panels present in the image, and ask which arm is missing.**
- **Third occurrence in four waves for this actor**, and the three do not resemble each other by chance: a republished figure that had lost its own control on normal bone; a figure title contradicted by its own supplementary table; and here an experimental arm at zero pixels inside the bracket to which it is attributed. **The denominator of a figure is not declared by any schema** (cf. open item no. 1 of [[fulltext_read_receipt]], `panel_coverage` without a denominator base): until it is, the counting of panels remains a human act and must be written in the dossier.
- **`PREMISE: DATO`** on the content of the panel, read at 900 dpi from the fingerprinted PDF · **`PREMISE: INFERENZA`** on the fact that the absence follows from the null result of panel (c) and not from an editorial choice — consistent with the data but not declared by the authors.
- **`REVIVAL_TRIGGER`:** a caption that explicitly declares *«arm X produced no sectionable tumours»* would show that the defect is avoidable at zero cost and should be requested, not merely detected.
- **Interconnections:** [[fulltext_read_receipt]] (*a caption is not its figure*; open item 1, panel denominator) · [[gold_is_in_the_details]] rule 5c (*figures inspected at the original resolution, never read through a textual conversion*) · `DL-METH-108` and `DL-METH-110` (the convenient surface is not the evidentiary surface) · [[epistemic_discipline]] §2 (*the asymmetry of negatives*): here the negative was not discarded, it was **made invisible by its own success**.


### DL-MECH-113 — **WWOX → Smad4 at the protein level withstands hostile densitometry; the "post-transcriptional" mechanism attached to it rests entirely on a "data not shown"**

- **Classification:** `DATO` on the increase of Smad4 protein, corroborated by independent measurement · `IPOTESI` on the post-transcriptional mechanism · `ESPANSIONE` / T3 toward the reference genotype.
- **Source:** `PMID 18460020`, as above. Locator `entries[15]` (mRNA not shown), `entries[19]` (conclusion of the Discussion), `entries[33]` (densitometry on the authentic embedded stream `xref23_83x146.jpeg @ 92e85fa0676f2087`).
- **The measurement, made to attack the claim and which confirms it.** Per-lane densitometry on the **deposited 83×146 JPEG stream** — not on a re-render — with background at the 90th percentile per strip: β-actin No-transfection 1.00 / Mock 1.35 / pWWOX 1.37; Smad4 1.00 / 0.96 / **2.63**. Mock and pWWOX are **well matched for loading**, and Smad4 pWWOX-over-Mock is **2.73× raw and 2.69× after normalisation**. 🔴 **The hypothesis that the loading control inflated the result was mine, it was measured, and it is false.** Recorded with the same prominence as what held.
- **What the same measurement shows and the paper does not say.** **Smad2/3 — the implicit specificity control — is not invariant**: 1.42× in Mock and 1.23× in pWWOX after the same normalisation. The authors report **no** densitometry and **no** number of replicates for this blot.
- 🔴 **Where the chain breaks.** *«No alteration was found at the messenger RNA (mRNA) levels of Smad4 expression (data not shown).»* It is the **only** basis of the step to *«Wwox-mediated post-transcriptional regulation of Smad4 levels»*, repeated in the abstract and in the Discussion. The paper's main mechanism rests **entirely on a negative that is never shown**.
- **`PREMISE: DEFAULT_FROM_TEXTBOOK`** — that unchanged mRNA with increased protein implies **post-transcriptional** control. It does not imply it: it does not exclude a regulation of the **initiation of translation**, which is transcript-level regulation of another kind. A default of this form is a **research target, not a foundation**.
- **The candidate route that the paper itself indicates and does not prove.** Smad4 is degraded via polyubiquitination by **Smurf1/Smurf2**, **WW-domain** E3 ligases; the authors note that the Smurfs do not bind Smad4 directly but via **PPXY** motifs in Smad2/Smad7. WWOX is a WW-domain protein that binds PPXY. **Competing hypothesis never tested here: WWOX stabilises Smad4 by competing with Smurf for the same PPXY motifs.** `IPOTESI`, not measured in this paper in any form.
- In vitro, a 12-residue SMAD7 PPPY peptide (LESPPPPYSRYP; not full-length SMAD7) binds WW1 with Kd 272 ± 29 µM and the WW1-WW2 tandem with 53 ± 8 µM (ITC, 25 °C, pH 7, mean ± 1 SD, at least three measurements; PMID 25662954, Table 1; the row is stated as unpublished in the 2015 review). Competition with Smurf and the effect on Smad4 remain unmeasured.
- **Field density, measured 2026-09-09.** `WWOX AND SMAD4` **18** records; `WWOX AND Smad*` **28**; `WWOX AND pancrea*` **14**; 🔴 **`WWOX AND PanIN` = 1, and it is this paper**: the idea that the loss of WWOX is an **early** event that follows the grade of the precursor lesion has not been independently reproduced in eighteen years. It is not counter-evidence; it is the reason why one cannot lean on it.
- **`REVIVAL_TRIGGER`:** (a) any published measurement of Smad4 mRNA under restoration of WWOX decides the post-transcriptional step; (b) a WWOX/Smurf competition experiment on PPXY motifs would promote the hypothesis above from `IPOTESI` to a testable route; (c) a second independent record on WWOX and PanIN would remove the isolation of the precursor node.
- **Interconnections:** [[claim_registry_current#CLAIM 007]] and [[claim_registry_current#CLAIM 024]] (WW/PPXY function — **no link created**, the system here is a pancreatic carcinoma) · `CC-20260909-18460020-01` §3 (the deliberate **non-link** toward `CLAIM 002`/`004`) · `DL-MECH-111` (polyUb → proteasome as a default that has already bitten this corpus: **the same default appears here on the Smurf/Smad4 axis**) · [[gold_is_in_the_details]] rule 3 (*the disease context is never a reason to downgrade*).

### DL-METH-114 — Which WWOX-loss endpoints are rescue READOUTS, and which are descriptions of the defect

- **Status**: open · **Tag**: INFERENZA (the ranking) over DATO (each effect size) · **Fonte**: intake wave 2 2026-10-03, Scientist C — PMID 34268881, PMID 25649963, PMID 31543760, PMID 39952983, PMID 26302329, PMID 28749468, all read first-hand with figure panels inspected.
- **Causal statement**: of the endpoints published for WWOX loss in a tractable model, only three carry a *drawn rescue arm* on a *quantified* measurement: single-neuron firing rate in patient-derived cerebral organoids (0.41 to 1.65 to 0.46 Hz, rescued-vs-parental P = 0.7681, PMID 34268881 Fig 5C); LFP oscillatory power at 0.25-1 Hz (about 0.030 to 0.066 to 0.025, PMID 34268881 Figs 2C and 2G); and zebrafish eye diameter at 48 hpf (about 265 to 205 to 270 micrometres, PMID 25649963 Fig 2E, rescued by the SDR/ADH domain alone, as already recorded in DL-MECH-021). Two further endpoints are large and human but unusable as published: 3-D network formation of hNPC in a thick ECM scaffold (PMID 31543760 Figs 5-6) is near-binary and unquantified, un-n'd, untested and un-rescued, with the knockdown depth stated nowhere; and Drosophila daytime sleep (PMID 39952983 Fig 2C, about 500 to 300 minutes, ****) has no rescue arm.
- **The delivery contrast is the transferable part**: in PMID 34268881 a constitutive AAVS1 WWOX knock-in expressed from pluripotency gives a partial, marker-selective rescue that OVERSHOOTS wild type on cortical-layer markers, while a lentivirus delivered to ALREADY-PATTERNED week-5 organoids, producing sparse mosaic WWOX, normalises the network readout completely. The electrophysiological phenotype is therefore not locked in once cortical patterning has begun, and it does not need every cell corrected.
- **Rejected candidate readouts, recorded so the rejection is not re-done** (LEGEND_CORE §13: a biomarker must measure the functional state of the target gene; none of these is Tier 1 or Tier 2, and none can be sampled in a living patient's neurons): intracellular Ca2+ by yellow-cameleon FRET (PMID 25649963 Fig 4 — one representative colour-coded image per condition, no axis, n, statistic or rescue arm, imaged after the oedema forms); resazurin reduction called 'mitochondrial redox potential' (PMID 31543760 Fig 2 — not normalised to cell number); secreted pro-MMP2/9 (PMID 31543760 Fig 4); cleaved caspase-3 area (PMID 26302329 Fig 5G, PMID 34268881 Fig EV2H); GRP78, phospho-IRE-1 and the PERK band shift (PMID 28749468 Figs 4a, 5a, 5b — never quantified, and the paper states PERK activation is unchanged by WWOX status); gamma-H2AX and 53BP1 foci (PMID 34268881 Fig 3F — clean and dose-sensitive at 0.78 to 1.5 to 0.58, but a generic DNA-damage marker needing fixed sectioned tissue); self-reported sleep duration (PMID 39952983 — 12 to 18 minutes at suggestive significance, co-moving with time in bed while sleep efficiency and the Epworth score are flat); and WWOX mRNA as a chemotherapy-response predictor (PMID 28749468 Figs 6-7 — a tumour chemosensitivity association, not a measure of WWOX functional state in a germline WWOX disorder).
- **Counter-evidence and limits**: every ranked readout comes from a NULL - a CRISPR exon-1 frameshift, a homozygous splice-acceptor allele, or a morpholino/siRNA knockdown - so none models a missense allele of the reference genotype class. PMID 34268881's own SCAR12 arm (homozygous G372R) shows weaker organoid phenotypes than its WOREE arm, so transfer to a milder missense class is untested in the direction that matters. No P-value for any main or Expanded-View figure of PMID 34268881 is distributed anywhere: the effect sizes above are read from asterisk-banded panels.
- **Falsifier**: a titrated WWOX restoration series in patient-derived organoids, with a wild-type comparator drawn at every dose, reporting firing rate and 0.25-1 Hz power together. If the two readouts do not move together across the series, 'the electrophysiological phenotype' is not one endpoint and this ranking collapses into two.
- **Not medical advice.** No clinical inference about vector, route, dose, window or safety follows from any of this.

### DL-THER-115 — Three organisms, one direction: WWOX restoration RAISES apoptotic sensitivity under stress

- **Status**: open · **Tag**: DATO per single system, INFERENZA as cross-species direction, IPOTESI for the neuron of the reference genotype · **Fonte**: intake wave 2 2026-10-03, Scientist C — PMID 34268881 (Fig EV2G/H), PMID 26302329 (Figs 1D, 1F, S1 Fig F), PMID 28749468 (Figs 1a, 2a, 4c), all read first-hand with the panels inspected.
- **Causal statement**: in three independent systems the loss of WWOX LOWERS the stress-induced apoptotic response and the restoration of WWOX RAISES it again. WWOX-null human brain organoids: cleaved caspase-3 per SOX2+ cell in the ventricular zone from about 24 per cent (WT) to about 9 per cent (KO, **) and back to about 16 per cent with AAVS1 restoration (* versus KO, n.s. versus WT). Drosophila under ectopic Egr/TNFalpha: the reduction of WWOX PROTECTS - eye area from 25 to 31.5-34.5 per ten thousand pixels with two independent RNAi lines (****), and a SINGLE heterozygous loss-of-function allele already shifts the endpoint (* and ****) - while the increase of WWOX worsens the phenotype (cDNA construct, *). Human ovarian carcinoma line PEO1, WWOX-null by homozygous deletion of exons 4-8: restoration roughly halves survival under paclitaxel (0.32-0.38 to 0.17-0.19, **) and under tunicamycin (0.63 to 0.31, ***); removal roughly doubles it.
- **Why it matters**: a gene-replacement strategy returns protein to neurons already under stress - PMID 34268881 directly measures a DNA-damage load in the ventricular zone, gamma-H2AX from 0.78 to 1.5 foci per nucleus. These three systems say that the restored state is the state most competent for apoptosis. In the organoid the same direction reads as checkpoint correction; in the fly and in the tumour line it reads as death. It is a question of DOSE and CONTEXT for the therapeutic layer, not an argument against replacement.
- **What limits the alarm**: in the organoid the restored value (about 16 per cent) is NOT significantly different from the wild type, so in that system the restoration normalises and does not exceed; and in the fly the ectopic expression of WWOX ALONE produces no phenotype at all - the effect appears only in the presence of a stressor.
- **Counter-evidence and source defects**: the only quantification supporting the caspase-3 result in Drosophila, Fig 5G, is labelled in the OPPOSITE sense to its own text, its own caption and the panel labels above it (detail in research/fulltext_dossiers/PMID26302329.md); the eye-area series is not touched by it and is the one that carries the direction here. In the ovarian paper Figures 5c-5e, which carry the central thesis on IRE-1, bear no significance marker and the absolute viability increment produced by KIRA6 is identical in the two genotypes (about 0.19 versus about 0.18), so the declared attenuation is a fold-change artefact on the lower baseline. The complete Drosophila null is VIABLE in adult age. PEO1 is a tumour line and the stressor is a chemotherapeutic: none of these systems contains a neuron.
- **Experiment that discriminates it**: titrated restoration of WWOX in patient-derived human neurons under a declared stressor, with apoptosis as the declared endpoint and a wild-type comparator at every dose. If apoptotic sensitivity grows monotonically with the dose of WWOX beyond the wild-type level, the direction becomes a dose constraint; if it saturates at the wild-type level, it does not.
- **Integrity note**: dependency_integrity.py screen returns FLAGGED_RETRACTION for PMID 26302329 on two citation-only dependencies. One is Fabbri 2005 (10.1073/pnas.0505485102, PMID 16223882), under expression of concern since 2017, which is a load-bearing citation for the general premise that the restoration of WWOX suppresses tumour growth in vivo. It supplies nothing to PMID 26302329; it is recorded here so that any future record leaning on that premise knows which source it comes from.
- **Not medical advice.**

### DL-METH-116 — Six text-versus-panel disagreements in Steinberg 2021, and what they change for those who cite it

- **Status**: open · **Tag**: DATO (each panel) + METODO · **Fonte**: intake wave 2 2026-10-03, Scientist C — PMID 34268881, twelve distributed figure images inspected, Appendix and Expanded View tables opened. None of these six points was in the corpus; none contradicts DL-MECH-098 or DL-THER-105.
- **1. 4-AP is not inert in wild type.** The text says that the KO line shows increased activity 'which was otherwise absent in WT traces (Fig EV1J)'. Panel EV1J draws a significance marker on BOTH genotypes: WT from about 0.022 to about 0.067 (*), KO from about 0.072 to about 0.100 (*). The convulsant raises wild-type power about three-fold against about 1.4-fold in the KO. CONSEQUENCE: a 4-AP challenge does not separate the genotypes in this model; BASAL power at 0.25-1 Hz does.
- **2. The high-frequency reduction is not significant.** Results and Discussion assert 'a decrease in the 30- to 79.9-Hz high-frequency range' and build a paragraph on it; the EV1H panel is marked n.s. (WT about 0.0098, KO about 0.0035, 14 slices per arm).
- **3. The nomenclature of the cortical layers is inverted in the Results.** The text calls TBR1/BCL11B/SATB2/POU3F2 'layers I-IV' and CUX1/RELN 'superficial layers V-VI'. The caption of Fig 4F of the same paper orders the same six markers 'from deepest to the most superficial', that is, TBR1 deep and CUX1/RELN superficial, which is the standard assignment. Anyone who takes away from this paper 'deep layers up, superficial down' takes it away backwards.
- **4. The SCAR12 null is softer than the text.** The Results report no significant astrocytic difference (Fig EV5A/B) and comparable cortical markers (Fig EV4C). Fig EV5B marks GFAP and ALDH1A1 as significant in one affected sibling; Fig EV4C marks SATB2 as significant in both and RELN in one; and Appendix Table S1, for the forebrain comparison that it covers, gives GFAP P = 0.0311, S100B P = 0.0237, AQP4 P = 0.0077, ALDH1A1 P = 0.0061. The separation between SCAR12 and WOREE in this platform is one of degree.
- **5. Appendix Table S1 does not cover the main figures.** The Methods declare that the exact P-values are in Appendix Table S1; the distributed table lists exact P-values ONLY for Appendix Figs S2A, S3C, S4E and S5D/F/H/I. No P-value of a main or Expanded View figure is distributed anywhere: every effect size cited from Figs 1-6 and EV1-EV5 is read off a graph with bands of asterisks.
- **6. The GABAergic rescue is protein-only.** Fig 1F reports GAD67 per nucleus from about 1.0 (KO) to about 0.1 in the W-AAV line (****); Fig 1D leaves the GAD1 transcript at about 7.5 times wild type in the SAME line (KO about 8.5 times). The text records both as 'followed the same trend'.
- **An absence, as an observation**: the WWOX symbol does not appear in EITHER of the two Expanded View differential-expression tables (1,246 up, 1,021 down, both opened and checked for membership of the symbol). A frameshift in exon 1 with a premature stop codon would be expected to show nonsense-mediated decay. The knockout is evidenced by immunoblot, not by the transcriptome published alongside it. It is an observation on the deposited tables, not an accusation against the knockout.
- **What this lead does NOT do**: it neither retracts nor downgrades any result of the paper, does not touch DL-MECH-098, DL-THER-105 or PAPER 039, and does not claim that the gamma result is wrong - only that it is not quantified.
- **Falsifier**: the distribution, by the authors or by the publisher, of a table of exact P-values for the main and Expanded View figures, or of a corrected version of EV1J. Until it exists, every effect size taken from this paper must be cited as read from a panel.
- **Not medical advice.**
### DL-METH-117 — A CSF-route dose carried without its scalar is not a dose, and no published scalar yet converts an adult or primate dose to an infant one

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-03 · `BATCH_20261003_004`, from `CC-20261003W5-C-DOSE-SCALAR-01` (intake wave 5, Scientist C); the candidate's op named `discovery_ledger_current.md` with a provisional `DIS-xxx` id, and the integrator assigned the next free discovery-ledger number.
- **Causal statement:** The CSF-route AAV9 literature expresses dose in three mutually non-convertible ways — fixed total vector genomes per subject, vector genomes per gram of brain mass, and vector genomes scaled by CSF volume — and comparisons across sources silently assume they are the same quantity. They are not: a primate and a human dose can invert their rank order depending on which scalar is used. The one published cross-species table of brain and CSF volumes available to this wave is internally sound but carries a single, undated, adult human row, so it cannot convert any of these into an infant dose.
- **Reasoning chain:**
  1. Two primate studies and every human trial indexed in this wave dose by fixed total vector genomes per subject; one human report doses **per gram of brain mass** — ⚠️ integrator amendment (blind audit): that report also prints an absolute total parenthetically, so per-gram is the primary expression rather than the only one; one preclinical programme scales by CSF volume.
  2. The cross-species table's mouse and macaque CSF volumes (0.04 cm³ and 15 cm³, read **cell-wise** from the JATS table structure) independently reproduce that programme's stated 371-fold scaling factor to about one percent (15 / 0.04 ≈ 375), so the table is usable between species.
  3. The same table has one human row, with adult values (1400 cm³ brain, 140 cm³ CSF) and no age qualifier; the review's prose says paediatric CSF dynamics change rapidly with age and defers the detail to a supplement outside the body, which this reading did not retrieve.
  4. The approved human intrathecal product is a fixed total dose across ages two to under eighteen, while the same review names age among the three largest drivers of variability in CSF circulation.
  5. Primate dorsal-root-ganglion toxicity is tabulated at per-animal totals **below** the human per-patient total, yet is far larger per unit CSF volume — the rank order inverts with the scalar.
- ⚠️ **Integrator amendment (blind audit), `BATCH_20261003_004`:** the review's "fixed dosing is inadequate" statement is about **intraventricular** therapies specifically, is hedged (*«dosing considerations may need to include…»*), and its fixed-dosing observation is drawn from non-paediatric trials (18–65 years). The lead's claim is therefore about what a carried number means, not about what the review prescribes.
- **Counter-evidence / what would refute this lead:** if delivered dose at target turned out to be governed by something fixed totals capture adequately — for instance if the transduced compartment saturates well below any dose in clinical use — the choice of scalar would not affect exposure where it matters. No source in this wave measures delivered dose at target in any species, so the possibility is open.
- **Falsifying experiment:** measure delivered vector at a defined CNS target across a range of subject sizes at a fixed total dose. Flat target exposure across sizes defends fixed dosing and refutes the lead; inverse scaling with CSF volume confirms it. Isotope-labelled capsid PET, which one source names as feasible, is the non-terminal route to that measurement.
- **Operational consequence (proposed, not a gate):** a dose carried into this repository from a delivery source must carry its scalar in the same field, and a comparison between two doses on different scalars must state the conversion used or decline to compare.
- **Transfer limit to WWOX:** none of the six sources mentions WWOX; all are earned nulls for the gene. This lead constrains how a dose could be set for a hypothetical CSF-route WWOX programme and asserts nothing about what that dose should be. Not medical advice.
- 🟢 **Wave-7 arm (2026-10-04, `CC-20261004W7-C2-DOSE-ROUTE-01`, intake wave 7 Scientist C2, MERGED into this record rather than opened as a second scalar lead).** Two further scalars are now attested, and one of them is a **fourth** kind. (a) **Per kilogram, from a per-animal total:** [[paper_registry_current#PAPER 214]] (PMID 42511902) doses *«1 × 10¹⁰ vg … per pup»* and converts it itself — *«For a P2 pup (~2.0 g body weight), this corresponds to approximately 5.0 × 10¹² vg/kg»* (arithmetic re-derived by the integrator: 1 × 10¹⁰ ÷ 0.002 kg = 5.0 × 10¹² vg/kg, exact). (b) **By CSF volume, with a stated factor:** [[paper_registry_current#PAPER 216]] (PMID 42137291) scales 0.04 mL to 10 mL, a factor of **250** (re-derived: 10 / 0.04 = 250, exact), and uses it to call 8.0 × 10¹¹ vg in mouse equivalent to 2.0 × 10¹⁴ vg in a juvenile macaque. 🔴 **And the same package shows why a per-animal total is not a dose:** it doses macaques per animal while its animals span 1–2 kg (GLP) and 2–4 kg (non-GLP), so one printed per-animal total is about a **two-fold** different per-kilogram dose inside a single paper (`INFERENZA`, the integrator's arithmetic over the printed weight ranges). Its planned human fixed starting doses (5.0 × 10¹⁴ and 1.0 × 10¹⁵ vg) **exceed** its highest macaque per-animal total (3.05 × 10¹⁴ vg), and a per-animal-total comparison and a CSF-volume comparison give different margins; the printed margin calculation is in neither the body nor Table S3 (read in wave 9: Table S3 prints mouse total, dose per CSF mL and NHP equivalent only; recomputed 8.00E+11 / 0.04 = 2.00E+13 vg/mL, x 10 mL = 2.00E+14, exact; no human row). **Operational consequence, extending the one below:** carry dose with its scalar **and** the animal weight or CSF volume in the same field. Neither source mentions WWOX; both are earned nulls for the gene, and no vector-genome number transfers between genes, promoters, capsids or species.
- 🟢 **Append-only, 2026-10-04 (intake wave 12, `CC-20261004W12-B-GAO-NUMBERS-01`, `BATCH_20261004_006`): the per-kilogram arithmetic of PMID 42511902 holds exactly, and its volume scalar is ambiguous in its own Methods.** 1 × 10¹⁰ vg per about 2 g pup is 5.0 × 10¹² vg/kg as the authors print; but Methods 2.1 calls 2 µL the *«injection volume»* while Methods 2.2 states that the **entire** about 22 µL mixture was aspirated and administered (about 11 mL/kg), so the two subsections do not describe the same injection, a per-volume scalar for this paper is 2 µL (stock aliquot, itself nominal and *«according to viral titer»*) or 22 µL (injected) depending on which sentence is carried, and the stock titre is not printed. 🔴 A blind locator audit of the same bytes (2026-10-04) adds that the article has **no table and no supplement at all** — zero `table-wrap` elements, the word *«Table»* zero times in the body, and the archive that looks like a supplement holds only the figure renders — so **every** number it carries exists as a bar in a figure, with no deposited source data by which any of them could be reconciled. Transfer limit: neonatal mouse, intravenous, reporter cassette; not a CSF route, not WWOX.
- **Dated note 2026-11-25 (ADV-265, `CC-20261125-ORCHESTRATOR-ADV265-WORDING-01`, `BATCH_20261125_002`; each statement blind-checked 2026-11-25):** the CSF-volume scalar is confirmed in the Thomsen supplement, Table S3: mouse CSF volume 0.04 mL, non-human primate 10 mL (factor 250); 8.00E+11 vg in mouse is 2.00E+13 vg/mL and the paired non-human primate equivalent is 2.00E+14 vg; footnote c states that the 2.00E+14 row was not included in the primate toxicology design, and the top primate dose 3.05E+14 is a maximum feasible dose set by primate CSF volume with no mouse counterpart. Engelhard Table 4 gives 15 cm3 for the macaque (factor 375 on the same mouse volume, as step 2 says) and its macaque row is **internally inconsistent**: (200 + 8) / 90 = 2.3 against 6.8 printed, while the mouse, rat and human rows reproduce; step 2's "internally sound" is therefore too wide: sound for the CSF volumes, defective in one ratio cell.
- **Links:** [[paper_registry_current#PAPER 181]] · [[paper_registry_current#PAPER 180]] · [[paper_registry_current#PAPER 177]] · [[paper_registry_current#PAPER 182]] · `research/intake_wave_20261003w5_C.md` §2.3 · [[paper_registry_current#PAPER 214]] · [[paper_registry_current#PAPER 216]] · `research/intake_wave_20261004w7_C2.md`
### DL-METH-118 — A primate dorsal-root-ganglion finding without a concurrent-control incidence is not an attribution

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-03 · `BATCH_20261003_004`, from `CC-20261003W5-C-DRG-ATTRIBUTION-01` (intake wave 5, Scientist C). **It does not supersede `RL-C-20261003w4a` and does not close its question:** it is additive on one dimension that record does not address — whether the lesion's increment over concurrent control has been measured at all.
- **Causal statement:** Minimal-to-mild dorsal-root-ganglion lesions occur in vehicle-dosed cynomolgus macaques at a rate high enough to account for a substantial part of what is reported as AAV9-related DRG toxicity. Where a concurrent-control incidence is reported, it has been of the same order as the treated incidence in the studies cited in this chain, but **not** in a further one (PMID 35229008, supplement Tables S2 and S5: vehicle 1/4 against 3/4 to 4/4) — ⚠️ and that comparison is not of like with like, because that study counts as test-article related only diffuse infiltrates of grade 2 or worse, a threshold its own vehicle case (grade 1) falls below; where it is not reported — the common case — the attribution to the vector is not established by the paper making it.
- **Reasoning chain:**
  1. In one NHP study that reports both arms, subclinical minimal-to-mild DRG lesions appeared in 40 % of animals overall and in **two of four saline-dosed controls**, which the authors themselves read as unrelated to test article — while that study's own Figure 5A caption, read alone, says treated animals showed no significant histological abnormality.
  2. In a second, independent NHP study the only quantified histopathology shows meningeal mononuclear infiltrate in two of three vehicle animals, while the running text classes that lesion among test-article-related findings.
  3. That same study reports DRG lesions in prose keyed to a representative photomicrograph, with no incidence and no control comparison **for that tissue** — ⚠️ integrator amendment (blind audit): the article does give a qualitative severity range (*«mostly minimal to slight … with high individual variabilities»*) and does tabulate incidence and severity, but **for brain only**; incidence and severity are summarised (Fig 6C) for brain only; the absence of tabulated incidence applies to every non-brain site the text lists as affected, DRG among them. Its methods confirm DRG at four spinal levels were sectioned and stained, so the unreported data were generated.
  4. The lesion is explicitly stated by one of these studies to occur independently of pre-existing anti-capsid antibody titre, so it is not the pre-existing-immunity component.
  5. The human record does not scale monotonically with dose: signals at 1.2 × 10^14 vg intrathecally, and none detected by MRI and nerve conduction at 5 × 10^14 – 1 × 10^15 vg. ⚠️ Integrator amendment (blind audit): that negative belongs to the **four-subject CLN7 trial** (plus one separate single-patient programme assessed clinically and electrophysiologically), not to the highest-dose programmes in general; and in the single-patient intracisternal report no formal nerve-conduction study was performed at all, though reflexes and symptoms were assessed — so "not measured" means no electrophysiology, not no assessment.
- **Counter-evidence:** primate DRG findings carry real regulatory weight — they produced a hold on enrolment in a human paediatric intrathecal programme that was then terminated early — and human DRG toxicity has appeared with imaging and electrophysiological correlates in at least one adult. Background lesions in controls do not mean the vector adds nothing; they mean the increment has not been measured in most reports, and control arms of n = 3 and n = 4 cannot exclude a modest increment.
- 🟢 **Append-only, 2026-10-04 (intake wave 8, `CC-20261004W8-C-EXPRESSION-NULL-01`, `BATCH_20261004_002`): the convergence below now has a DRG-side primate source, and this lead's own falsifying experiment is partly answered.** The convergence was carried on a **hepatic** promoterless negative. [[paper_registry_current#PAPER 232]] (PMID 35229008) supplies the same proposition **for the dorsal root ganglion, in cynomolgus monkeys, with vector-DNA parity**: an AAV9 *«Null»* genome *«which lacked a functional promoter and does not produce mRNA or protein»* reached DRG, cord and brain *«at similar or greater levels»* than the expressing vector and produced *«no evidence of DRG toxicity»*, while the lesion appeared at **all three purification routes** (74.1 %, 86.3 %, 95.5 % full capsids) — so this lead's cassette-varied arm (*full vector / weak or cell-restricted promoter / promoterless*) is answered for the promoterless limb, and **empty-capsid fraction is excluded as a determinant**. ⚠️ Three limits travel with it: the Null arm shows *«a higher incidence of increased cellularity (two of four animals) in the DRG (LS only)»* against one of four vehicle animals, so it is not wholly clean; **expression was never measured in DRG neurons**, so what the design separates is «transcription, protein or the specific cDNA», and the authors' own wording is *«supports a hypothesis that»*; and n = 4 per group at four weeks with one Null construct and one dose. 🔴 This **does not** resolve this lead's main gap, which is a **concurrent-control incidence by arm** — that study reports a vehicle group and, in its supplement (Tables S2 and S5, read as rendered pages in intake wave 12 and re-measured by a blind locator audit on 2026-10-04), the graded per-arm and per-animal incidence this lead asks for: DRG neuronal degeneration in 1 of 4 vehicle animals (one animal, lumbosacral, grade 1) against 3 to 4 of 4 in each expressing arm, with maxima to grade 3, and 0 of 4 in the Null arm. Nothing below is restated or edited.
- **A convergence worth recording, and its limit:** the lesion requires a transcriptionally productive cassette (neither empty capsids nor a promoterless genome reproduced it), yet in the same study the magnitude of transgene expression did not predict which tissue was injured — which is in tension with the review position that attributes the toxicity to supraphysiological expression under strong ubiquitous promoters. Both are carried; neither is adjudicated here.
- **Falsifying experiment:** an NHP study powered to report DRG incidence and severity **by arm**, with a concurrent vehicle group, at two or more dose levels, with the cassette varied (full vector / weak or cell-restricted promoter / promoterless) and functional electrophysiology at baseline and terminal. The lead predicts a control incidence of the same order as the low-dose treated incidence; a clean treated-only lesion with a dose gradient refutes it.
- **Operational consequence (proposed, not a gate):** a DRG-safety statement entering this repository from a primate source must record the concurrent-control incidence, or record that the source does not report one. The second is a legitimate and common answer.
- **Transfer limit to WWOX:** none of the sources mentions WWOX. A WWOX restoration cassette is a promoter-driven protein transgene and therefore sits on the toxic side of the capsid-versus-expression line above; the knockdown cargo whose safety conclusion is most reassuring in this group is a U6-driven small RNA and does not stand proxy for it. Not medical advice.
- 🔴 **The convergence above is TWO findings with two different sources, and one of them was carried on the wrong primary (2026-10-03, `BATCH_20261003_005`, from `CC-20261003W6-C-DRG-ATTRIBUTION-01` §3a).** The sentence this lead inherited from [[paper_registry_current#PAPER 179]] (PMID 41257285) — *«Hepatic and DRG toxicities were only detected after administration of full AAV9 viral particles, but not empty capsids or Promoterless test articles»* — cites that paper's **reference 10**, which is PMID 37515322 ([[paper_registry_current#PAPER 183]]), now read first-hand. **The hepatic half is sourced there**: four animals dosed intrathecally with empty capsid and four with a promoterless genome, no transaminase rise and no microscopic liver change, against transaminase rises and single-cell hepatocyte necrosis in the full-vector arms. **The DRG half is NOT**: the string «DRG» occurs exactly once in PMID 37515322, in a biodistribution abbreviation list, and that paper reports no dorsal-root-ganglion histopathology for any arm. The DRG half therefore keeps the attribution wave 4 already gave it — **PMID 36700120** — and must not be attributed to reference 10. 🔴 `DO_NOT_CITE` PMID 37515322 for a dorsal-root-ganglion finding of any kind.
- ⚠️ **Integrator amendment, `BATCH_20261003_005`, from the blind audit:** the empty-capsid / promoterless quote from PMID 37515322 says the full vector is *necessary* for the transaminase elevations and that transduction and/or expression *«may be involved»* — the source hedges the expression limb, and this record carries the hedge. Separately, the sentence that the injured hepatocytes *«were not necessarily the cells expressing the transgene at the highest expression concentrations»* supports only the **negative** half of «vector load rather than peak expression»; the positive half rests on that paper's adjacent capsid and in-situ-hybridisation vector-genome sentences, not on this quote.
- 🟢 **Append-only, 2026-10-04 (intake wave 12, `CC-20261004W12-B-DL118-BUSS-CONTROL-01`, `BATCH_20261004_006`): the Buss supplement answers the concurrent-control question, and the answer is an increment.** Per arm and per animal (supplement Tables S2 and S5, read on rendered pages by the reading and re-measured independently by a blind locator audit at 400 dpi, which reconciled every DRG cell of the summary table against the per-animal grid): vehicle DRG neuronal degeneration **1/4**, maximum grade 1, one animal, lumbosacral; the four expressing arms **4/4, 4/4, 3/4, 4/4**, maxima 2, 3, 2 and 3; **Null 0/4**. No dose gradient in **incidence** between 3.1 × 10¹³ and 1.1 × 10¹⁴ GC (3/4 → 4/4 at n = 4); the gradient is in **anatomical extent and severity** — at the lower dose the lesion is lumbosacral only, at the higher dose cervical 3/4 and thoracic 3/4 appear (against 1/12 and 0/12 pooled across the three arms at the lower dose) and the maximum grade rises from 2 to 3. 🔴 **Two qualifications the audit measured and this lead must carry:** (a) that study counts only diffuse infiltrates of **grade ≥ 2** as test-article related, and the vehicle animal's finding is grade 1, so *«1/4 vehicle»* is a count of observations, not of test-article-related lesions, and must not be set against the treated arms as though it were the same quantity; (b) the Null arm is **not** wholly clean — increased cellularity 2/4 (one at grade 2) and sciatic-nerve degeneration 2/4 — so *«no DRG lesions in Null»* holds for neuronal degeneration and for nothing wider. The lead's prediction of a control rate *«of the same order as the low-dose treated incidence»* is **not met in this study**; with n = 4 per arm, one vehicle case, four weeks, one route and one cassette, that is one counter-instance, not a refutation. Transfer limit: cynomolgus, cisterna magna, secreted lysosomal enzyme cargo; not WWOX.
- **Links:** [[paper_registry_current#PAPER 178]] · [[paper_registry_current#PAPER 180]] · [[paper_registry_current#PAPER 179]] · [[paper_registry_current#PAPER 182]] · [[paper_registry_current#PAPER 183]] · [[paper_registry_current#PAPER 187]] · `RL-C-20261003w4a` · `RL-C-20261003w6` · `DIS-031` · `DL-THER-116` · `DL-METH-120`
### DL-METH-119 — A carried quantity is not verified until it has been read in the form the publisher rendered it

- **Tag:** INFERENZA (method)
- **Status:** open
- **Created:** 2026-10-03 · `BATCH_20261003_004`, from `CC-20261003W5-C-CARRIED-NUMBER-INTEGRITY-01` (intake wave 5, Scientist C)
- **Causal statement:** A number taken from a paper's running text or from a figure caption is an unverified transcription of that number until it has been checked against the structure that actually carries it — the rendered panel for a figure value, the cell boundaries for a table value. In six readings of AAV9 delivery-safety literature this check changed or invalidated five published quantities and caught one defect introduced by the reader's own extraction.
- **Reasoning chain:**
  1. Two papers printed a quantity in two mutually exclusive forms (a dose as both 6 × 10^13 and 5 × 10^13 vg; an infusion volume as both 4 mL and 3 mL), each time with the figure panel or the other section disagreeing with the text.
  2. One paper printed a dose with a physically impossible negative exponent, identically in abstract and body, so no amount of cross-reading within the text would have caught it; only arithmetic on the paper's own paired values recovered the intent.
  3. One figure caption gave scale bars in millimetres where the panel printed micrometres — a publisher typo, confirmed at the panel, and a locator drawn from that caption would have carried a unit wrong by three orders of magnitude.
  4. One review paragraph printed four percentages in a comparison that names one route twice and gives a sham-control rate above the treated rate; at least one label must be wrong and which cannot be recovered, so **none of the four is usable**.
  5. The reader's own first pass at a numeric table, read from flattened JATS text where adjacent cells concatenate without a delimiter (`Rat2.2200.1519.5`), produced a wrong table and a false criticism of a **correct** source; cell-wise re-extraction gave `Rat | 2.2 | 20 | 0.15 | 1 | 9.5` and withdrew the criticism. The defect was in the extraction, not in the paper.
- **Counter-evidence / what would refute this lead:** a sample of carried numbers in which panel-level and cell-wise verification changes nothing. Nothing in waves 4 or 5 suggests that body of literature exists, but neither wave sampled randomly — both read papers selected for a safety question, and typographic care may differ by venue.
- **Falsifying experiment:** take a random sample of 20 quantities already carried in the WWOX paper registry whose sources are held locally, re-verify each against its panel or table cell, and count discrepancies. The lead predicts a non-trivial rate; a rate of zero refutes it.
- **Operational consequence (proposed, not a gate):** when a quantity is to be carried into a registry record, a claim or a candidate, read it in the structure that carries it — render the panel, or extract the table by cell — and quote the command that produced the figure. Where a source prints a quantity in two forms, carry neither silently: carry both with the discrepancy named.
- **What this does NOT propose:** no gate, no LINT rule, no ratchet — two non-random samples would fire on honest work; no correction to any existing registry record, because none of the five defective quantities had ever been carried into this repository; and no claim that these sources are unreliable overall, three of the defects being typesetting and one the reader's own.
- **Dated note 2026-11-25 (ADV-265, `CC-20261125-ORCHESTRATOR-ADV265-WORDING-01`, `BATCH_20261125_002`; each statement blind-checked 2026-11-25):** a **sixth** defective quantity, found cell-wise: Engelhard Table 4, macaque surface-to-volume ratio printed 6.8, derived 2.3 from the row's own cells; the Rat row (2.2 / 20 / 0.15 / 1 / 9.5) is correct, as chain step 5 says. Which cell is wrong the table does not say.
- **Links:** [[paper_registry_current#PAPER 177]] · [[paper_registry_current#PAPER 180]] · [[paper_registry_current#PAPER 182]] · [[paper_registry_current#PAPER 181]] · `DL-METH-116` · `research/intake_wave_20261003w5_C.md` §9
- **Not medical advice.**

### DL-THER-116 — Two endpoints, two dials: a CSF-route AAV programme may be able to treat the ganglion infiltrate and the ganglion neuron loss as separately controllable

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-03 · `BATCH_20261003_005`, from `CC-20261003W6-C-DRG-ATTRIBUTION-01` (intake wave 6, Scientist C). Provisional id `DL-THER-117` renumbered to the next free `DL-THER-` by this batch. **It does not supersede `DL-METH-118`, `DIS-031` or `RL-C-20261003w4a`:** those ask whether the lesion's increment over concurrent control has been measured and whether the mechanism is immune; this one asks whether the two ganglion endpoints move with different dials.
- **Causal statement:** In the one primate dataset where the immunosuppressive regimen is constant across two dose levels (PMID 36951961, [[paper_registry_current#PAPER 187]]), the lumbar-DRG mononuclear infiltrate is present in **every** dosed animal at **both** dose levels while neuronal degeneration is 100 % at 1.68 × 10^14 vg/animal and 0 % at 8.40 × 10^13 — so, in that dataset, **dose moves the neuron loss and does not move the infiltrate**.
- ⚠️ **Integrator amendment, `BATCH_20261003_005`, from the blind audit:** the quote that carries the infiltrate half is dose-qualified in the source (*«in all AAV9/AP4M1-dosed animals»* at **≥ 8.4 × 10^13 vg**), which covers both dose levels of this study and no lower one; and the functional correlate (*«dose-dependent damage to sensory but not motor neurons»*, sural nerve conduction velocity and amplitude down, peroneal spared) sits in the Discussion's own summary clause, not in the histopathology sentence.
- **Counter-evidence:** PMID 40301740 ([[paper_registry_current#PAPER 188]]) reports neither endpoint at a dose between the two — but what it reports is **H&E on day 91 showing no inflammatory cell infiltration and no neuronal necrosis**, two named lesion types at one timepoint on one stain, not «no sensory-ganglion pathology at all» (narrowed by the blind audit, `BATCH_20261003_005`), and its own Figure 7 legend says both *«no significant pathological changes observed post-treatment»* (panel A) and *«Representative pictures showing minor detectable sign of toxicity»* — the two halves of the internal disagreement, both now quoted. PMID 41078870 ([[paper_registry_current#PAPER 185]]) reports neuronal degeneration and necrosis with mononuclear infiltrate in **one sacral DRG of one animal of the AAV5 group** under weekly corticosteroid — and the blind audit records (`BATCH_20261003_005`) that that group's HA staining is described by its own authors as **less and fainter** than AAV1's and AAV9's, so «despite uniformly high transgene positivity» is not carried by the source and is removed. Both counter-studies have small n and thin reporting. The separation rests on four dosed animals in one study.
- **Falsifying experiment:** a primate study under one constant regimen in which neuronal-degeneration incidence does **not** change with dose while infiltrate does; or a matched immunosuppressed-versus-not comparison at a single dose in which infiltrate incidence is unchanged. [2026-10-04, wave 9: PMID 41404412 supplies three such comparisons and in none was infiltrate incidence unchanged (animals with infiltrate 2/3 to 1/3, 3/3 to 2/3, 3/3 to 2/3), while neuron loss fell further; they vary regimen, not dose, so the dose dial is untested and the lead is neither confirmed nor refuted.]
- **Transfer limit:** cynomolgus macaque; cargoes GBA1, FXN, AP4M1, SMN1, ASPA and EGFP, **none of them WWOX**; promoters from a weak synthetic (UsP) to a CMV-enhancer/CBA; doses 1 × 10^13 – 1.68 × 10^14 vg per animal by lumbar intrathecal or intracisterna-magna routes. **No WWOX construct exists, so no dose in these units transfers to one.** Not medical advice.
- **Dated note 2026-11-25 (ADV-265, `CC-20261125-ORCHESTRATOR-ADV265-WORDING-01`, `BATCH_20261125_002`; each statement blind-checked 2026-11-25):** the AAV5 intracisterna-magna animals of PMID 41078870 are in Study 2 (Table 1), whose steroid dose halves from day 31; that study is not a constant-regimen dataset, and the entry's own causal statement about constant regimen concerns PMID 36951961 only.
- **Update 2026-11-25 (second blind check, `CC-20261125-ORCHESTRATOR-BATCH1-HELDBACK-01`, BATCH_20261125_003; hypothesis level):** Hudry's Table S1 prints an intrathecal range of 4.8E+12 to 9.2E+13 vg per animal; no intrathecal arm in its Table S2 is below 1.0E+13 (Studies A to D print 1.0 to 6.0 E+13; Study D group 4 prints no dose) and the article text gives about 1 to 6E+13, so the Table S1 bounds match no listed arm. The verifier also saw that Table S1 gives 110 intrathecal animals against 105 dosed animals in the same table (internally inconsistent; not checked further).
- **Links:** [[paper_registry_current#PAPER 183]] · [[paper_registry_current#PAPER 184]] · [[paper_registry_current#PAPER 185]] · [[paper_registry_current#PAPER 186]] · [[paper_registry_current#PAPER 187]] · [[paper_registry_current#PAPER 188]] · `RL-C-20261003w6` · `DL-METH-118` · `DL-METH-120` · `DIS-031`

### DL-METH-120 — A nonclinical tolerability statement is not readable without its Methods: read the immunosuppression regimen before carrying the safety sentence

- **Tag:** DATO
- **Status:** open
- **Created:** 2026-10-03 · `BATCH_20261003_005`, from `CC-20261003W6-C-IMMUNOSUPPRESSION-LIMIT-01` (intake wave 6, Scientist C). Provisional id `DL-METH-118` renumbered here because that id was taken by `BATCH_20261003_004` for a different proposition; the two are additive and neither supersedes the other.
- **The worked example.** PMID 41078870 ([[paper_registry_current#PAPER 185]]) states in its abstract, its results and its discussion that intracisterna-magna delivery *«was well tolerated with no significant toxicity»*. **Every animal in both of its studies was under weekly systemic methylprednisolone**, and that fact appears in exactly one sentence of Methods («ICM AAV administration and CSF collection») and is restated nowhere — verified by a case-insensitive sweep of the whole artefact for immunosuppress*, methylprednisolone, Depo-medrol and steroid, which returns that one sentence. A reader taking the abstract, or taking the discussion, acquires a tolerability claim stripped of its single most important condition.
- **The rule, four checks, mechanical.** Before carrying any «well tolerated / no significant toxicity» sentence out of a nonclinical AAV paper, locate and record (i) the immunosuppression regimen and its duration, (ii) whether animals were pre-screened for neutralising antibodies, (iii) the group size and the number of dose levels, and (iv) whether the pathology was graded per animal or summarised in prose. Record each as **present or absent** — an absent one is a finding, as PMID 40301740's silence on immunosuppression is, and as PMID 42422766's explicit *«we did not pre-screen for neutralizing antibodies or utilize immunosuppression in the reported results»* is on the other side.
- **Why it compounds:** this repository will read many more nonclinical packages. The four checks are cheap, and in this wave of six papers they changed the reading of two of them.
- **Transfer limit:** a reading rule, not a biological claim; none of the sources mentions WWOX.
- 🟢 **Append-only, 2026-10-04 (intake wave 12, `CC-20261004W12-B-DL120-PRESCREEN-01`, `BATCH_20261004_006`): check (ii) is a three-valued field, and check (i) can fail on a unit.** (a) *Absent*: PMID 42422766 states it in its own Discussion — it did not pre-screen for neutralising antibodies and used no immunosuppression *«in the reported results»*, a hedge the authors immediately qualify by conceding that pre-existing antibody *«may have contributed»*, so the sentence cannot be used to argue the DRG signal is immunosuppression-independent; its animals are *«purpose-bred, naive»* in the experimental sense, which is not a serology statement. 🔴 A blind locator audit corrected one thing the reading had drafted: that study's **per-animal** grading is **not** supplement-only — its heatmap figure states that each box is the highest severity in an **individual animal**, and a second figure names animals, while the supplementary table is a group-by-sex incidence count with no animal identifiers (and renders blank in the supplementary PDF, surviving only in the deposited workbook). (b) *Present and two-sided*: PMID 41078870 screened each vector animal negative for its own capsid, yet two of three AAV5 recipients crossed the threshold on the pre-dose day (disclosed in its text), and **one** control animal was enrolled sero-positive — to **two** serotypes, not two animals, as the per-animal supplementary table settles; its weekly methylprednisolone is one fixed regimen with no unsuppressed comparator and no steroid dose arm, and whether the vehicle animals received it is **not stated** by the paper (the regimen paragraph scopes to no group: `PREMISE: INFERENZA`). Its study-1 steroid dose prints a per-weight figure beside a per-body preparation (*«20 mg/kg (40 mg/mL, 1 mL/body)»*), which the supplement's 2.0–2.3 kg body weights **reconcile** — one mixed-unit convention, not a tenfold discrepancy — while the vector dose is VG/brain in the body and VG/body in the supplement for the same number. The DRG-affected animal is **not identified** anywhere, so no link to the pre-dose crossings can be drawn. (c) *Measured, not a filter*: PMID 37515322 measured pre-dose anti-AAV9 titres (vehicle animals from below the assay floor of 20 up to 10,240 in one study, and 40, 160, 2,560 and 640 in another) and enrolled the animals regardless; **no screening, exclusion or enrolment criterion appears anywhere** in that article or its supplement, and *«<20»* is the assay's minimum required dilution, not a zero titre. Record check (ii) as one of these three, and check (i) with its unit. Transfer limit: a reading rule; none of the sources mentions WWOX.
- 🟢 **Append-only, 2026-10-04 (intake wave 13, `CC-20261004W13-B-MA-IMMUNITY-01`): the silence on immunosuppression in PMID 40301740 survives a term search over every prose surface (JATS text, both supplementary workbooks, the sequence PDF), but the paper is not silent on immunity.** Check (ii) is present (a pre-treatment AAV9 neutralising-antibody screen of "<= 1:50", no assay detail) and a per-animal antibody workbook exists (4 control, 8 treated: all treated anti-AAV9 positive at day 14, 7 of 8 anti-SMN positive at day 28); check (iv) is absent (representative images only, no control H&E field, no scale bar, no score), so Figure 7 does not resolve the legend-versus-text disagreement. Not searched: Figure 1-6 pixels and the publisher PDF. Transfer limit: SMN1 construct, one NHP dose, no WWOX datum. 🔵 Blind locator audit, 2026-10-04 (`BATCH_20261004_007`): the pre-dose neutralising-antibody eligibility clause is **not a described screen**: no assay, no unit, no cut-off method and no per-animal pre-dose value exists on any of the seven surfaces, and the supplementary antibody table begins at day 14. Anti-transgene titres **rise** across that table (one animal from 1:1600 at day 28 to 1:102400 at days 56 and 90) against the body's *«stable»*, and only 6 of 12 animals carry day-56/90 entries at all. The histology figure's legend contradicts itself — *«no significant pathological changes»* and *«minor detectable sign of toxicity»* in one caption — and the panel, having no control field, no scale bar, no magnification and no grading, cannot adjudicate either way.
- **Dated note 2026-11-25 (ADV-265, `CC-20261125-ORCHESTRATOR-ADV265-WORDING-01`, `BATCH_20261125_002`; each statement blind-checked 2026-11-25):** Supersedes, for the clause «up to 10,240 in one study» of the check on measured pre-dose titres (the original stays above), with the supplement's own range: Hudry vehicle pre-dose titres reach 10,240 (Study A, Table S3), about 275,000 (Study B, Table S4, printed log10 5.44, 10^5.44 = 275,000) and 20,480 (a vehicle-group animal at day -15, Table S5; the group labels of that table disagree between its headings and its footnote); for Okai, Study 1 also has a seropositive buffer control (Table S2, animal 38 signal ratio 2.6 and 1.3, judged positive for both capsids) so the paper's sentence «negativities for all AAVs» is contradicted by its own Table S2; the weekly methylprednisolone dose is 40 mg per body to day 24 and **20 mg per body from day 31 to day 87** in Study 2 (Methods; Study 1 prints «20 mg/kg» with «40 mg/mL, 1 mL/body», which is 40 mg per body only for a 2 kg animal; the animals weigh 2 to 3 kg per Table 1, so the two statements differ by up to 1.5-fold).
- **Links:** [[paper_registry_current#PAPER 185]] · [[paper_registry_current#PAPER 184]] · [[paper_registry_current#PAPER 188]] · `DIS-031` · `DL-THER-116` · `RL-C-20261003w6`


### DL-REPO-003 — A curated database says valproate LOWERS WWOX expression in Homo sapiens (cell or tissue type not given; per the deposited sheet), and the paper that carries the row states the opposite: the direction is a reading debt, not a lead

- **Tag:** DATO (what the deposited table says) + INFERENZA (what it would mean)
- **Status:** open
- **Created:** 2026-10-04 · intake wave 8, from `CC-20261004W8-A-VPA-DIRECTION-01`, propagated by `BATCH_20261004_002`. The id is the ledger's own next in this family (`DL-REPO-001`, `DL-REPO-002` landed; measured with `registry_records.py catalog`).
- **The finding.** [[paper_registry_current#PAPER 222]] (PMID 41254692) proposes raising WWOX as a therapeutic direction and names vorinostat, valproic acid, sunitinib, Jinfukang and arsenic trioxide as compounds *«potentially increasing»* WWOX expression. Its own deposited CTD export, Table S7, records **every one of those five WWOX rows as `Decreases expression`** in *Homo sapiens* — and every THBS2 row as `Increases expression`, again the opposite of the text's intent. 🔴 **Two independent auditors verified this cell-wise on the deposited table and found exactly five WWOX rows, with no `Increases expression` row for WWOX anywhere in the sheet.** The valproic-acid row cites five reference PMIDs: 23179753, 24935251, 26272509, 27188386, 28001369.
- **🔴 This is recorded as a DEBT, not as evidence about valproate, and the distinction is the whole point of the record.** Valproate is an anti-seizure medicine used in WWOX-DEE patients, and `CC-20261003W3-A-VIGABATRIN-01` already records one L239R child whose spasms stopped on valproate plus clobazam. **If** the curated direction were right **and** transferred, a drug that lowers WWOX expression would matter in a disease of WWOX loss. **None of that is established here.** The direction is a **database annotation**, not a measurement in this paper; four of the five primaries are now read (see the wave-9 entry below); the fifth is **unread**; cell type, dose and readout (transcript or protein) are not given in the deposited sheet (nor in the paper's main text); the species is Homo sapiens in every row of the sheet; CTD rows are extracted from cancer and toxicology experiments; and nothing connects an expression change in a cultured cell to a patient carrying two loss-of-function alleles, where the question is **residual function of a specific allele**, not transcription of a wild-type gene. The paper's own protein-level WWOX association does **not** survive multiple-testing correction (FDR-corrected P = 0.160).
- **Counter-evidence / what would refute this:** reading the five primaries and finding the direction is cell-type- or dose-specific, or absent; or a measurement showing valproate does not change WWOX transcript or protein in a human neural cell.
- **Falsifying experiment:** WWOX transcript and protein in human neural cells (or donor-derived fibroblasts) with and without valproate at clinically plausible concentrations, with a positive control for HDAC inhibition.
- **Four of five primaries read (wave 9, Scientist B; receipt events FTR-20261004-23179753-01, -24935251-01, -26272509-01, -27188386-01; all `partial_fulltext_read`, **partial full text**).** WWOX is mentioned zero times in the text of all four; it appears only as probe-set rows in supplementary tables from one hESC-to-neural platform (H9 cells, immature neural-lineage systems, 14 days at most, valproate 0.6 to 2 mM). Wherever a sign is recoverable the direction is UP with valproate (ratios 1.33 to 2.13, adjusted p 0.007 to 0.042; the sign for the neural-induction system fixed by PAX6/OTX2 sentinels), never down. The one 'down' row (0.59) is an untreated developmental change. The four share data (the neural-induction and embryoid-body values recur across papers), so they are not four replications. ⚠️ **Surface debt (2026-10-04, `CC-20261004-MIRROR-34`, propagated by `BATCH_20261004_004`):** the ratios and adjusted p-values above live in the **supplementary tables**, and those files are **absent from this checkout** — `evidence_presence.py` reports 1/5 present for PMID 23179753 and 1/4 for PMID 27188386, with only the main JATS articles on disk, and a digest search returned `recoverable: 0`. The manifests fingerprint the absent files, so the range is re-measurable once they are re-acquired; until then it is **declared, not re-attestable here** [🔴 **DISCHARGED for PMID 27188386 on 2026-10-04 by `CC-20261004W13-C-VPA-SURFACE-01`:** the three absent files were found as exact SHA-256 matches in a peer worktree and restored to their declared paths; `evidence_presence.py` now reports 5/5 present and matching for this PMID, and no acquisition route is owed. Supplementary Table 3 was then re-measured cell-wise, mapping every cell equal to one of the five WWOX probe set ids to its compound block: seven hits, all positive — VPA 219077_s_at +2.13 (p = 5.4e-16) in UKK and VPA 223868_s_at +1.68 (p = 8.5e-5) in UKN1, plus Entinostat (four rows, +1.51 to +1.74) and SAHA (+1.53); no WWOX probe set carries a negative fold change in any compound block, and none appears in a mercurial block. Supplementary Table 7 prints no fold change and no p-value, so it carries no sign. PMID 23179753 remains artefact-short.] 🔵 Blind locator audit, 2026-10-04 (`BATCH_20261004_007`): re-measured cell-wise with independent parsers: the two systems do **not** raise the same probe set — each raises one the other's valproate block does not contain — and a third probe up in the second system's block carries **no symbol at all** in the workbook, so it cannot be attributed to this gene from the source. The *«FDR-adjusted»* label comes from the sheet title and the Methods, not from the column header. The concentration-series sheet carries symbols for its **highest concentration only** — the one the paper itself calls cytotoxic — and no row for this gene at any lower concentration. **No surface of either paper reports valproate LOWERING a probe set of this gene**, and the two papers disagree about the second system at their different concentrations. The four artefacts this entry recorded as absent were recovered by SHA-256 from a peer worktree on 2026-10-04 and are digest-matching., and this candidate's reading was one of the three that landed without a blind locator audit. **The curated 'Decreases expression' row is therefore contradicted by every primary that could be read; the fifth, PMID 28001369, is still unread and is the only source left that could carry a decrease.** Still: no clinical reading of any kind, no entry in the therapeutic tracker; an up-direction in immature hESC-derived cells at 0.6 to 2 mM says nothing about mature neurons, patient cells, a WWOX allele or a clinical exposure, and where both alleles are loss-of-function there is no residual transcript to raise.
- **Next action (remaining):** obtain PMID 28001369 (paywalled) and record direction, cell type, dose and readout; ask whether the curated row rests on it. A WWOX transcript and protein measurement in human neural cells with and without valproate and a positive control for HDAC inhibition remains the only test that would settle direction in a relevant cell.
- **Independence statement — 2026-11-25 (ADV-273; written after one blind check; hypothesis level, not medical advice).** Outside the neural-lineage hESC systems of one group and its collaborators (the four primaries share data), one report read at figure level shows WWOX protein UP with sodium valproate: PMID 23464470, in a line the paper calls ovarian carcinoma (HO8910). **Cellosaurus registers HO-8910 (CVCL_6868, read 2026-11-25) as a problematic line, a HeLa derivative**; the paper reports no authentication and says nothing about WWOX status. 1 to 4 mmol/L over 48 h, one blot image, no replicate number; the pixel fold depends on the method (about 1.5 to 4.5 times control at 2 to 4 mmol/L, nearly flat at 1 mmol/L); xenograft WWOX protein and mRNA UP with valproate alone (printed 0.46 against 0.15 and 0.305 against 0.193; n per measurement not stated). It is a different laboratory and not a neural system; it is **not** an ovarian replication. Six further reports all use 5-aza-2'-deoxycytidine and trichostatin A: prostate (PMID 16818616) and gastric (PMID 20737170) report an increase (abstracts); PMID 25720522 (abstract) reports WWOX transcript up in SNU-719 (EBV-positive) with four other genes and gives no per-line result for its three EBV-negative lines, two of which (SGC-7901, BGC-823) are registered HeLa derivatives (corrected the same day by a second reader); lung xenografts (PMID 17019711, abstract) report restored Wwox; pancreatic PMID 18460020 (legend; figure not held) reports restored Wwox protein; hepatocellular lines with very low WWOX mRNA (PMID 15266310, full text) report **no increase** (data not shown; the treated lines are not named, and the low expressors listed include Chang, a registered HeLa derivative, and SK-Hep-1, registered as misclassified). They test reactivation by a two-drug design and are not counted as replications of modulation. In the one table with all six inhibitors (Rempel workbook: H9 hESC differentiating to neuroectoderm, 6 days, one concentration each), at the authors' own cut-off (fold change above 1.5 and adjusted p below 0.05) only valproate (1 of 5 WWOX probe sets, 1.68) and entinostat (2 of 5, 1.51) move WWOX, upward; trichostatin A, belinostat, panobinostat and vorinostat move none. The fifth primary (PMID 28001369) stays unread; the test that would settle direction in a relevant cell is unchanged.
- **Deposited neural expression tables — 2026-11-25 (ADV-275; GEO, not papers; transcript only; written after one blind check).** WWOX mRNA is higher with valproate in human neural cultures in four deposits: GSE129241 induced neurons added day 1 (4 against 4, 1.28; 1.21 under median-of-ratios, below the 1.25 threshold), GSE232218 brain organoids at 400 uM (4 against 4 pooled-well samples, 1.41), GSE241903 spinal-cord organoids (3 against 3, 1.9), GSE187006 forebrain organoids of two lines (3 against 3 single organoids each, 1.50 and 1.62). What a replicate is differs between deposits, is mostly weakly defined, and independent batches are not stated. GSE166297 agrees at its higher dose (1.63; one experiment, technical replicates); its lower-dose arm (1.17) fails the sentinel. Of 57 contrasts in 32 deposits, 28 fail the positive-control sentinel and give no reading; of the 29 that pass, 12 are up, 9 not distinguished, 4 descriptive, 4 near background; none is called lower (descriptive and near-background rows cannot be called lower by construction). Not-distinguished examples: GSE305320 spinal-cord organoids 0.88; GSE185453 (adult mouse hippocampus and striatum, CI-994, not valproate, no-shock arms) 0.95 and 0.88. The pre-registered prediction, written on series (more than half of the sentinel-passing series would not distinguish WWOX), failed: 3 of 14 series have every contrast not distinguished; the registered text does not say how to call a series with several contrasts, and one lenient rule would give 8 of 15. WWOX protein was not measured and proteomic repositories were not searched. No neural deposit contrast read supports the curated «Decreases expression» annotation. A system-specific transcript positive control exists; generality is neither established nor refuted.
- **Why the record exists at all:** so that nobody later finds the inverted sentence in the paper and carries it the wrong way round. The paper asserts one direction and its own data assert the other; a reader meeting only the sentence would not know that.
- **Transfer limit:** no WWOX allele, no neural tissue, no patient. **Not medical advice.**
- **Links:** [[paper_registry_current#PAPER 222]] · `CC-20261004W8-A-VPA-DIRECTION-01` · `research/intake_wave_20261004w8_A.md`

### DL-MECH-114 — A muscle-restricted AAV9 given into CSF reached the dorsal root ganglion as genomes only: no transgene RNA, no reported DRG lesion in mouse; the macaque DRG-specific grading is not printed in the paper or its supplement

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-04 · `BATCH_20261004_001`, from `CC-20261004W7-C2-DRG-GENOME-01` (intake wave 7, Scientist C2). The candidate's op named the discovery ledger with a provisional `DL-MECH-xxx` id; the integrator assigned the next free number.
- **Causal statement:** In one sponsor package for a CSF-route AAV9 carrying the muscle-derived MHCK7 promoter ([[paper_registry_current#PAPER 216]], PMID 42137291), DRG tissue held vector genomes — 6.408 vg per diploid genome in mouse at 12 weeks, high dose — with **no transgene mRNA or protein there**, and the mouse DRG was reported as healthy cells with normal histopathology at the high dose; in macaques (n = 3 per dose group plus n = 3 vehicle, up to 3.05 × 10¹⁴ vg per animal) there was no INS1201-related histopathology in a **general** statement, and no transgene RNA in DRG or spinal cord. This is **compatible with, and does not demonstrate**, the proposal that DRG harm needs a transcriptionally productive cassette rather than capsid or genome load alone.
- **Reasoning chain:**
  1. The construct uses the muscle-derived MHCK7 promoter; the authors state DRG showed vector genomes and an absence of mRNA.
  2. Mouse DRG histology: *«healthy cells and normal histopathology»* — one image, one high-dose animal (Figure 8E legend).
  3. Macaque: no INS1201-related histopathology across organs, but the **DRG-specific grading is not printed in the body**; mRNA not detected in DRG or spinal cord.
  4. No immunosuppression regimen is described, and anti-AAV9 antibodies were present in all treated macaques by day 28.
- **What it adds, and what it leaves untouched:** it **adds** to `CC-20261003W5-C-DRG-ATTRIBUTION-01` a second design in which the DRG received vector genomes and no transgene RNA — here by **promoter restriction** rather than by promoter scrambling; it **leaves untouched** `DIS-031` and `DL-METH-120`, because the mononuclear-infiltrate-at-every-dose pattern is not tested here until the supplement is read, and no immunosuppressed arm exists.
- **Counter-evidence / what would refute this lead:** a DRG-specific macaque grading showing mononuclear infiltrate or neuronal degeneration at the tested doses would remove the observation — but wave 9 read the supplement and no such grading is printed (Table S5 is clinical pathology, Figure S7 is vector-genome biodistribution and shedding), and the body's blanket no-significant-effects sentence names no neural tissue, so the observation can be neither removed nor supported from this paper; a mechanism by which the lesion arises from capsid-genome presence alone would make promoter restriction irrelevant.
- **Falsifying experiment:** the same capsid and dose with a neuronal promoter against a muscle promoter, DRG graded blind, with concurrent vehicle controls.
- **Reading debt retired 2026-10-04 (`CC-20261004W9-A-THOMSEN-DRG-01`):** Table S5 and Figure S7 of PMID 42137291 were read and do not carry DRG grading; the full histopathology report is not part of the publication. Earlier declaration: (`partial_fulltext_read`, **partial full text**, receipt `FTR-20261004-42137291-01`).
- ⚠️ **Integrator amendment (blind audit):** the authors offer the efficacy plateau at 4.0 × 10¹¹ vg as something that *«could be due to»* dosing at p27–35, after myofibre degeneration and regeneration have begun — hedged in the source (*«could be»*, *«might not be expected»*, *«perhaps»*), and recorded here as a suggestion rather than an attribution.
- **Transfer limit to WWOX:** a muscle target, wild-type juvenile animals, and a promoter that **cannot** drive neuronal expression. It says nothing about the DRG safety of a neuronal WWOX cassette, whose DRG exposure and expression are the question. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Links:** [[paper_registry_current#PAPER 216]] · `research/intake_wave_20261004w7_C2.md`
- **Not medical advice.**

### DL-METH-121 — A dorsal-root-ganglion imaging endpoint exists only for storage enlargement; whether it could register vector-associated DRG degeneration is untested

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-04 · `BATCH_20261004_001`, from `CC-20261004W7-C2-DRG-IMAGING-01` (intake wave 7, Scientist C2); provisional `DL-METH-xxx` id assigned by the integrator.
- **Causal statement:** A 7 T mouse protocol measuring L4 DRG cross-sectional area from an axial maximum-intensity projection ([[paper_registry_current#PAPER 215]], PMID 41134821) detected a roughly **25 %** enlargement in a Fabry mouse (0.35 vs 0.28 mm² at 24 weeks, i.e. 1.25×, re-derived) and its normalisation after AAV9-GLA. It was **not tested against any lesion that shrinks or destroys DRG neurons**, which is the direction of AAV-associated DRG toxicity, and its repeatability band is of about the same size as the disease effect at group level.
- **Reasoning chain:**
  1. The measure is an axial MIP area, a **surrogate for volume**; slice thickness 0.292 mm.
  2. Repeatability in five wild-type mice (10 L4 DRGs): ICC 0.9, limits of agreement −0.060 to 0.066 mm² on a Table 2 grand mean of **0.257 mm²** (0.258 test, 0.255 retest — cell-checked), against a group-level disease effect of 0.07 mm². Per-DRG test-retest relative differences run from **−15.4 % to +19.4 %** (Table 2, cell-wise).
  3. Groups are 3 (untreated Fabry), 5 (AAV-null), 5 (AAV-GLA) and 5 wild type; group sizes **disagree between Results and Methods** (fifteen against thirteen Fabry mice).
  4. The AAV-null Fabry group showed no separate DRG signal from untreated Fabry, but there is **no wild-type AAV-treated group**, so the design could not show a vector effect on a healthy DRG.
- ⚠️ **Integrator amendments (blind audit), both of which make the lead more exact:** the source itself notes that its Bland–Altman plot shows *«a trend of increasing variability with larger CSA values, suggesting that the method is slightly less precise for very large DRGs»*; and the DRG-versus-spinal-cord contrast failure is confined by the authors to **their own T2-weighted acquisition** — they state that published T2 values for the two tissues *«are distinct»* and call the reason for their own failure *«not immediately apparent»*. It is therefore a limitation of this acquisition, **not** an intrinsic property of the two tissues.
- **What it adds, and what it leaves untouched:** it **adds** a candidate **non-terminal** DRG endpoint to the restoration spec's off-target-organ-risk row and to the DRG-attribution records, which so far rest on terminal histology and serum NfL; it **leaves untouched** the DRG-attribution and immunosuppression records of waves 4 to 6. **It also corrects the wave-7 selection note:** *«response to AAV treatment conflates benefit and injury in one number»* is not what this paper does — it conflates nothing, because it measures only the storage-lesion direction.
- **Counter-evidence / what would refute this lead:** the same protocol detecting a histologically confirmed vector-induced DRG lesion in a toxicity model; or a larger-group repeatability analysis with a narrower band.
- **Falsifying experiment:** image DRG in an animal model with known graded AAV DRG degeneration, with histology as truth, and compute detection sensitivity.
- **Operational consequence (proposed, not a gate):** a DRG imaging readout must not be cited as a **safety** endpoint for a vector until it has detected a vector lesion.
- **Transfer limit to WWOX:** mouse, a storage lesion, 7 T. It says nothing about human MRI, about the reference genotype, or about a WWOX-restoration vector. WWOX occurs zero times in the source — an earned null for the gene.
- **Links:** [[paper_registry_current#PAPER 215]] · `research/intake_wave_20261004w7_C2.md`
- **Not medical advice.**

---

## Run 2026-10-04 — intake wave 11: one orthogonal WWOX binding measurement, and the assay specification the question needs

### DL-MECH-115 — The SDR region of WWOX carries a measured protein-binding determinant, from a laboratory independent of the three that built the corpus's WWOX enzymology
- **Status:** open · **Tag:** **DATO** for the binding and the fragment mapping, **INFERENZA** for any functional reading of it.
- **Source:** PMID 37248434 ([[paper_registry_current#PAPER 245]]), Institut Curie / INSERM, receipt `FTR-20261004-37248434-01`; landed by `BATCH_20261004_005` from `CC-20261004W11-A-ORTHOGONAL-01` (intake wave 11, Scientist A). Blind locator audit 2026-10-04: **11 triples, 11/11 SUPPORTED**.
- **What is measured:** a WWOX-MERIT40 interaction, in yeast two-hybrid, in HEK293 co-immunoprecipitation of tagged constructs, and in an endogenous MCF7 co-IP with the group's own antibody.
- **Domain mapping:** binding is lost with a WW1-WW2 fragment and retained with a WW2-SDR fragment, and is retained with the WW1 ligand mutant Y33R, though equality with wild type is not measured (one blot, Figure 1B; the printed densities give about 0.6 of wild type per immunoprecipitated MERIT40, no replicate or statistic; corrected 2026-11-25, ADV-279, SCI reading); the authors *suggest* the determinant lies in the N-terminal part of the SDR domain.
- **🔴 Transfer limit, and it is the point of the entry:** this is **protein-protein binding and says nothing about catalysis, substrate or cofactor.** The paper contains **no enzymatic or oxidoreductase measurement of WWOX whatsoever** and **no affinity constant, stoichiometry or purified-protein experiment** — the audit measured zero occurrences of each. ⚠️ The fragment mapping itself is **co-IP in cells, not purified protein** (Fig. 1D-E), and the paper's own basis for calling the interaction direct is the two-hybrid format plus a personal communication. No WWOX disease allele is studied, and nothing transfers between P47T, Q230P, G372R, A141T and P252A.
- **Two internal limits that travel with it:** the direction of WWOX's effect on homologous recombination is unsettled in the source's own words (*«The effect of WWOX on HR seems therefore to depend on the cell type.»*, against Aqeilan's osteosarcoma result); one step of the authors' model is *«unpublished data»*; and the nuclear-foci experiment counted 50 cells per condition and *«was done once»*. The hypotheses its closing sentence leaves to be validated are about **aneuploidy**, not about the binding.
- **What would falsify it:** a purified-protein binding experiment (ITC or NMR) showing no WWOX-SDR / MERIT40 interaction, or a demonstration that the co-IP signal is bridged by a third protein.
- **Why it matters:** the corpus's SDR reading has rested on one laboratory's crude-extract enzymology (a 2015 review, PMID 25662954, states, as preliminary and without data, rate, constant or construct, that a bacterially purified recombinant SDR domain appears to interconvert retinol and retinal, while PMID 21476439 reports that the oxidoreductase activity was lost on purification; neither statement is used here as a substrate or binder). This is an independent measurement **on the same region** that is nevertheless **not** enzymology, so it raises the SDR's standing as a *binding* surface and adds nothing to its standing as a *catalytic* one.
- **Links:** [[paper_registry_current#PAPER 245]] · `DL-MECH-116` · `research/intake_wave_20261004w11_A.md`
- **Not medical advice.**

### DL-MECH-116 — Assay specification for any future WWOX domain-binding measurement (method-only lead; no WWOX datum)
- **Status:** open · **Tag:** **ESPANSIONE** — a method imported from an adjacent literature; nothing about WWOX is measured in the source.
- **Source:** PMID 38719828 ([[paper_registry_current#CORPUS-STUB-181]]), Helmholtz Munich / TUM, receipt `FTR-20261004-38719828-01`; landed by `BATCH_20261004_005` from `CC-20261004W11-A-ASSAYSPEC-01` (intake wave 11, Scientist A). **WWOX occurs twice in that paper** — one Discussion sentence and the title of the reference it cites (PMID 22634283) — and **no WWOX experiment is performed.** Blind locator audit 2026-10-04: 9 triples, **7 SUPPORTED, 2 NOT_SUPPORTED_AS_LABELLED**, both repaired in this text before landing.
- **What it specifies** for a WWOX WW-domain or SDR-region binding claim: (1) **construct boundaries justified by data rather than by annotation** — a previously published tandem-WW structure was superseded here by SAXS and RDC data, and the authors offer **two possible causes, hedged**: a truncation of the C-terminal helix **or** erroneous automated NOE assignments (⚠️ the earlier draft of this lead asserted the truncation as the cause; the source does not); (2) affinity and stoichiometry by **ITC on purified protein**, with buffer, temperature and replication stated (*«performed at least in duplicate»*); (3) a test of whether two domains are coupled or independent, by relaxation / RDC / PRE rather than by assertion; (4) a **causal mutant** that removes the proposed determinant and restores the behaviour it was said to suppress; (5) a cellular check against a **mutated-construct** control rather than an untagged one alone; (6) **agreement between orthogonal techniques** before a structural interpretation is believed — here NMR and SAXS, with PRE and relaxation data besides. ⚠️ The source does not say two techniques are *required*; that generalisation is this repository's.
- **Baseline to read any WWOX number against, and it is CITED rather than measured here:** the paper states, citing prior work, that individual WW domains bind proline-rich peptides *«typically in the range of hundreds of micromolar»*, and reports for its own protein individual-domain affinities of about 150-600 micromolar with a highest-affinity tandem peptide at Kd about 1 micromolar.
- **🔴 Caution it supplies against this corpus's own habit:** the intra-tandem **chaperoning** idea that the WWOX literature treats as settled was proposed for PRPF40A by another group and **failed when tested** — *«our data demonstrate that WW2 can be folded independently of WW1»*. The analogy is a hypothesis in both directions.
- **Transfer limit:** assay design only. No affinity, residue, motif or conclusion of that paper applies to WWOX; the paper touches **no SDR domain of any protein**; and ⚠️ **WWOX is not in the authors' own list of WW-tandem proteins that may be autoinhibited**, so «WWOX is autoinhibited» must not be written from it. No WWOX allele is involved and nothing transfers across P47T, Q230P, G372R, A141T or P252A.
- **Links:** [[paper_registry_current#CORPUS-STUB-181]] · `DL-MECH-115` · `DL-BIO-001` · `research/intake_wave_20261004w11_A.md`
- **Not medical advice.**

## Run 2026-10-19 — metabolic batch wave 1: leads staged by four Scientists

Leads staged in the candidates of `BATCH_20261019_001` (groups G1 to G4). All are leads, none is a claim; each is a research-layer entry only.

### DL-MECH-117 — Where WWOX and HIF1A transcripts are uncorrelated, the WWOX/HIF1A ratio's correlations with HIF1A-induced genes are carried by HIF1A, not by WWOX

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-B-G2-HUMAN-AXIS-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** In the gestational-diabetes leukocyte series ([[paper_registry_current#PAPER 262]]) WWOX and HIF1A transcripts are uncorrelated (rho -0.05 in cases, -0.12 in controls) while the ratio tracks HIF1A (rho -0.79); in the TCGA ratio analysis ([[paper_registry_current#PAPER 266]]) the favourable glioblastoma group has WWOX up and HIF1A down. Where two transcripts are uncorrelated, their ratio is dominated by the denominator by arithmetic coupling only when the denominator's variance is the larger (the paper prints case-control fold changes, HIF1A 3.8 against WWOX 1.4, and no variances, so the condition is inferred from the ratio tracking HIF1A, not measured; Mirror A5, `BATCH_20261019_007`); so in the leukocyte series, the only data set shown to be uncorrelated, the ratio-based reading adds nothing about WWOX loss that HIF1A alone does not carry. The TCGA leg is not shown to meet the condition: no WWOX-HIF1A correlation is reported there, and a favourable group with WWOX up and HIF1A down is a between-group contrast, so the arithmetic-coupling argument is not applied to it (restricted at `BATCH_20261019_006`, Mirror M2). This is a conditional on uncorrelated transcripts, not a general statement about ratio readings: it does not hold where WWOX and HIF1A are correlated, or where the ratio is validated against a separate WWOX measurement (recast at `BATCH_20261019_003`, Mirror F4).
- **Falsifying experiment / counter:** A dataset in which WWOX and HIF1A protein or activity are measured separately and the ratio still adds information beyond HIF1A alone.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-118 — The effect-allele convention at rs17797882 conflicts between the Han Chinese and the Japanese reports, and the Japanese older-control odds ratios fall below 1

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-B-G2-HUMAN-AXIS-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** The Han Chinese report ([[paper_registry_current#PAPER 263]]) analysed the T allele as the reported risk allele (frequency about 0.24); the Japanese replication ([[paper_registry_current#PAPER 264]]) analysed C (about 0.79). With controls aged 50 or older the Japanese OR is 0.94 to 0.95 and with controls aged 60 or older 0.88 to 0.89, opposite to the original direction. Sign-dependent statements about this SNP cannot be carried until the effect allele is fixed.
- **Falsifying experiment / counter:** The originating East Asian meta-analysis table, which fixes the effect allele.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-119 — A citation chain ends in an unreproduced datum: 'WWOX is related to HOMA-beta' rests on one nominal control-only coefficient

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-B-G2-HUMAN-AXIS-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** The mGWAS report ([[paper_registry_current#PAPER 265]]) states that WWOX is related to HOMA-beta, citing the Han Chinese replication ([[paper_registry_current#PAPER 263]]), whose only support is a nominal control-only coefficient (P 0.014, uncorrected for about 64 tests, uninterpretable scale) not reproduced by the Japanese replication ([[paper_registry_current#PAPER 264]], P 0.91). Any registry sentence relaying the statement must carry this chain. [Addition 2026-11-25, IT from SCI's re-read of PMID 33854788 (held text; SCI blind second reader): the mGWAS's own WWOX datum is one SNP, rs72487966 (allele G, MAF 0.03), with leucine/isoleucine, beta 0.411 ± 0.088, p 2.92 × 10⁻⁶ (human cohort; suggestive, not genome-wide; the authors write the correlations were suggestive and need validation). Its Mendelian randomisation concerns leucine/isoleucine and type 2 diabetes, not WWOX; the paper prints 'OR = 0.004, 95% CI 1.001–1.006'; the interval implies the printed figure is a log-odds or a rate (OR about 1.004), our inference, not the authors' statement. The chain above is unchanged.]
- **Falsifying experiment / counter:** A reproduction of the HOMA-beta association in an independent cohort with the effect allele fixed.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-120 — The sign of the metabolic target in WWOX loss must be fixed by a brain measurement before any dietary rationale is chosen

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-B-G2-KD-PRIOR-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** The metabolic-control literature supports both inhibiting glycolysis and supplying energy ([[paper_registry_current#PAPER 273]]); for WWOX loss the fibroblast lesion (lactate up) and the Wwox-null mouse (hypoglycaemic) point in different directions. [Addition 2026-11-25, IT from SCI's re-read of PMID 33363507 (held text; SCI blind second reader): the review frames the sign as state-dependent (hypometabolism may initiate seizures and energy supply is then proposed; reducing metabolism during seizures is called helpful); its 2-deoxyglucose evidence is animal models; its Conclusion states efficacy more flatly than its own section; its five figures are mechanism schematics (caption reading, images not opened by the verifier).]
- **Falsifying experiment / counter:** A brain energy measurement in Wwox-null or hypomorph tissue showing hypermetabolism or hypometabolism.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-121 — A ketogenic-diet response does not identify the mechanism of a lesion

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-B-G2-KD-PRIOR-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** In Glut1 deficiency, a known bypassable fuel defect, only 61 percent of 44 epileptic patients respond to the diet alone and at least 10 of 17 non-responders were first responsive ([[paper_registry_current#PAPER 269]]); across DEE syndromes the 50-percent responder fraction is 47 to 100 percent among the groups the review tabulates as responders, and 0 of 10 for CDKL5 in the same gene-level study, in small refractory-pre-selected cohorts ([[paper_registry_current#PAPER 268]]; the Glut1 figures rest on [[paper_registry_current#PAPER 269]], a `partial_fulltext_read` with Figures 2 and 4 at legend depth only). A response count in WOREE is not distinguishable from the DEE base rate (see the evidence boundary of CLAIM 042).
- **Falsifying experiment / counter:** A WOREE or WWOX-DEE series with the exposed denominator, a defined response and a matched DEE comparator, or brain energy measurement paired with response.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-122 — Timing reverses the sign of a HIF1A intervention in hypoxic brain

- **Tag:** ESPANSIONE
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-B-G2-KD-PRIOR-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** In male Sprague-Dawley rats with endothelin-1 cortical ischaemia, 2-methoxyestradiol (2.5 mg/kg intravenously, once; not a selective HIF-1 inhibitor) at 0.5 h reduced infarct size and TUNEL-positive cells, whereas at 8 h it did not reduce infarct size, lowered NeuN-positive counts, raised TUNEL-positive cells and worsened adhesive-removal (from day 4), swing and neurological scores (from day 8) ([[paper_registry_current#PAPER 275]], via the review PMID 42171828 and the primary PMID 21029239, n = 4 per group; correction 2026-11-25, ADV-276 step 2, SCI with one blind second reading). Any HIF1A-directed rationale for WWOX loss needs a timing axis stated before it is entertained.
- **Falsifying experiment / counter:** A primary showing the same direction at both times.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-123 — Brain lactate in P7 pups of fructose-fed dams is about 2.5-fold higher after a fructose injection, so a lactate difference in a Wwox-null brain is not by itself a HIF1A-driven glycolytic shift

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-B-G2-FRUCTOSE-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** In P7 mouse pups born to and nursed by dams on a 15 kcal% fructose or control diet, each injected with 4 g/kg [2-13C]-fructose 15 minutes before harvest, the total brain lactate pool was about 10.7 against 4.3 umol/g (5 against 4 pups; image readings) and GLUT5-null exposed pups stayed near control ([[paper_registry_current#PAPER 276]]). The labelled species rose by only about 0.24 umol/g and no uninjected value is reported, so this does not show a rise from diet alone. [Corrected 2026-11-25, IT blind check; the earlier title said a diet exposure alone raises it about 2.7-fold.]
- **Falsifying experiment / counter:** Matched-diet Wwox-null versus wild-type brain lactate with cell-type resolution.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-124 — Two microglial fructose routes disagree: hexokinase to F6P in neonatal hypo-phagocytic microglia against KHK to NOX4-ROS shown in pup-derived primary microglia and BV2 cells, with an adult-mouse hippocampal knockdown that is not microglia-specific

- **Tag:** ESPANSIONE
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-B-G2-FRUCTOSE-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 276]] against [[paper_registry_current#PAPER 277]]; no single rule 'fructose makes microglia X'. Correction 2026-11-25 (ADV-276 step 2, SCI reading with one blind second reading; PAPER 277): primary microglia from P1 to P3 pups; in vivo male db/db mice at 24 weeks, CMV-driven AAV-shRNA-Khk injected at week 20; neonatal and adult microglia were not compared. Decision (not a claim): fructose/KHK is not a WWOX-DEE priority unless Wwox-null microglia show high Slc2a5 expression or a phagocytosis deficit (REVIVAL_TRIGGER).
- **Falsifying experiment / counter:** Wwox-null microglia with high Slc2a5 or a phagocytosis deficit would revive it.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-125 — PUFA-triglyceride and lipid-droplet bridge: if WWOX deficiency limits oxidative phosphorylation even mildly, a lipid-droplet and PUFA-TG signature with higher GPX4 would follow

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-C-G3-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Source: [[paper_registry_current#PAPER 283]]. The repository holds WWOX loss as raising glycolysis in fibroblasts and as perturbing respiratory function in the fly. Readout in donor-derived WWOX-deficient fibroblasts: BODIPY area per cell, targeted TG lipidomics, GPX4.
- **Falsifying experiment / counter:** No difference at equal passage between WWOX-deficient and matched control fibroblasts.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-126 — Replication-stress hypomorph dose: chronic low-dose replication stress lowers WWOX transcript by about 40 percent in a dividing non-cancer human cell type

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-C-G3-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Source: [[paper_registry_current#PAPER 280]] (one cell type, one schedule, mRNA only; the WWOX row sits in a figure panel and a supplementary table). Readout: WWOX protein and mitochondrial ROS in a donor-derived line under the same aphidicolin schedule.
- **Falsifying experiment / counter:** A protein null closes the lead.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-127 — Junction microhomology of human WWOX copy-number alleles scored against a chance model, with PARK2 as comparator

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-C-G3-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Source: [[paper_registry_current#PAPER 288]]. The repository holds a murine WWOX-loss measurement shifting class-switch junctions toward long microhomology (CLAIM 029, in observation) and no record of the junction structure of human WWOX copy-number alleles.
- **Falsifying experiment / counter:** Counter: germline events from earlier generations; a chance model that explains the microhomology.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-128 — BNIP3 and BNIP3L under WWOX loss: transcript plus LC3/TOMM20 colocalisation in the WWOX-deficient lines

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-C-G3-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Source: [[paper_registry_current#PAPER 289]] (a mitophagy review that cannot arbitrate CLAIM 010).
- **Falsifying experiment / counter:** No change in either receptor or in colocalisation.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-129 — Iron observables in WWOX case reports: scan reports already in the repository for ferritin, haemoglobin or susceptibility imaging; record 'none stated' per report

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-C-G3-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Source: [[paper_registry_current#PAPER 290]]. No WWOX record holds any iron observable.
- **Falsifying experiment / counter:** Reports state values and they are normal.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-130 — MAM terms against the WWOX interactome: look up the seven tether and channel proteins in the interactome paper already receipted

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-C-G3-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Source: [[paper_registry_current#PAPER 285]]. No WWOX record names any of the seven terms, so the MAM frame has no anchor; if none appears it stays vocabulary.
- **Falsifying experiment / counter:** None of the seven appears.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-131 — Total WWOX beside pTyr33-WWOX with an inactive-peptide arm would separate peptide inhibition from WWOX consumption

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-C-G3-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Source: the Carvalho 2022 resume closed by this batch ([[paper_registry_current#PAPER 097]]); the missing total-WWOX blot is the standing gap.
- **Falsifying experiment / counter:** Total WWOX unchanged and pTyr33 falling with the active peptide only.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-132 — Wwox-null brain HO-1, ferritin or labile iron under a registry-held HIF1A rise, independently of seizure-driven accumulation

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-C-G3-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Source: [[paper_registry_current#PAPER 279]] with a seizure-driven HIF-1a/HO-1 iron primary it cites. The HIF1A reading is non-neural, the null mouse is short-lived and the seizure-driven response cannot separate cause from consequence.
- **Falsifying experiment / counter:** No difference in HO-1, ferritin or lipid-peroxidation readouts between Wwox-null and control cortex or hippocampus at a pre-lethal age.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-133 — Retrieve the WWOX VABAM anchor and read its treatment histories for co-administered hormonal therapy

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTISTD-G4-REGISTRY-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Blocked on acquisition ([[paper_registry_current#PAPER 003]] has no receipt). Both non-WWOX cohorts, read at partial depth, associate hormonal therapy with symptomatic VABAM and neither associates it with the MRI finding alone; they point the same way and are underpowered (corrected at `BATCH_20261019_003`, Mirror B1; the earlier wording said they disagree) ([[paper_registry_current#PAPER 294]], [[paper_registry_current#PAPER 295]]).
- **Falsifying experiment / counter:** Falsifier of 'hormonal co-therapy is irrelevant to WWOX VABAM': both WWOX children exposed. Falsifier of 'relevant': neither exposed.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-134 — ACTH-responsiveness and neurosteroid readouts (adrenal and brain DHEA, androstenedione, pregnenolone) in Wwox-null mice

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTISTD-G4-REGISTRY-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** ACTH efficacy in infantile spasms is proposed to run partly through neurosteroidogenesis ([[paper_registry_current#PAPER 302]], a review) and a gonadal steroidogenesis defect exists in Wwox-null mice (PAPER 076), confounded by systemic illness; the adrenal and neurosteroid readouts are in no source read. The cheapest first step is a literature check, not an animal experiment.
- **Falsifying experiment / counter:** Normal adrenal and brain neurosteroid ratios in Wwox-null mice.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-135 — A single CSF monoamine panel (HVA, 5-HIAA, ratio, pterins, 3-O-methyldopa) with event EEG in a WWOX child with hypokinetic-rigid features, logged with drug and seizure state

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTISTD-G4-REGISTRY-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Reads against the discriminator table of the wave note ([[paper_registry_current#PAPER 296]], [[paper_registry_current#PAPER 299]], [[paper_registry_current#PAPER 298]]). The owed measurement already exists as an unmeasured item in PAPER 145.
- **Falsifying experiment / counter:** A panel inside the normal age range with the confounders recorded.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-METH-122 — Method: canonical splice-site alleles are classified likely pathogenic on predicted loss of function without an RNA study in the two SLC18A2 case reports; the same evidential step exists for a WWOX canonical splice-acceptor allele

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTISTD-G4-REGISTRY-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 306]] and [[paper_registry_current#PAPER 307]]. A methodological observation about evidence strength, not a statement about any individual: a patient or cell RNA readout would move the allele from predicted to observed.
- **Falsifying experiment / counter:** An RNA study showing the predicted effect.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-METH-123 — Method note for question 1 of the metabolic batch: species to read if a Wwox-null or P47T brain lipidomics is ever run

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-A-LIPID-04` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** C16-C18 versus C22-C24 ceramides, sphingomyelins, hexosylceramides and sulfatides; white-matter imaging; raft-fraction lipids at P20; a neuron-OPC co-culture with independently genotyped partners separates cell-autonomous from non-cell-autonomous action ([[paper_registry_current#PAPER 252]], [[paper_registry_current#PAPER 253]]). No such measurement exists in the repository.
- **Falsifying experiment / counter:** Not applicable (method note).
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-METH-124 — Method note: if brain sterol is ever measured in Wwox-null or P47T brain, a post-lanosterol profile by GC- or LC-MS; plasma cholesterol is not a proxy

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-19 · `BATCH_20261019_001`, from `CC-20261019-SCIENTIST-A-LIPID-05` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Cholesterol, desmosterol, lathosterol, 7-dehydrocholesterol and lanosterol, as named by [[paper_registry_current#PAPER 258]]. No such measurement exists in the repository.
- **Falsifying experiment / counter:** Not applicable (method note).
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

## Run 2026-10-20 — metabolic batch waves 2 and 3: leads staged by Scientists B, C and D

Leads staged in the candidates of `BATCH_20261019_003` (groups H3, H4 and H5). All are leads, none is a claim; each is a research-layer entry only.

### DL-MECH-136 — The class label "adrenergic" has no direction: across five readings the same receptor family is beneficial, harmful or both

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTIST-B-H3-ADRENERGIC-SEIZURE-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** A beta2 agonist (salbutamol 10 nmol into area tempestas 5 min before bicuculline, adult male rats, 8 per group, one experiment) left 3 of 8 rats seizing against 8 of 8, in a perspective article's preliminary data ([[paper_registry_current#PAPER 311]]), alpha2 agonists lengthened absence activity ([[paper_registry_current#PAPER 312]]), a three-antagonist cocktail (prazosin, propranolol, atipamezole intraperitoneally from 5 min after kainate, daily for 3 days, male mice) lengthened the mean convulsive seizure without changing their number and, 3 to 4 weeks later, the surviving treated mice had fewer and shorter convulsive seizures; mortality over 10 days was lower with the cocktail ([[paper_registry_current#PAPER 313]]; correction 2026-11-25, ADV-276 step 2), alpha blockade after injury left seizures unchanged ([[paper_registry_current#PAPER 314]]) and each receptor subtype carries both protective and harmful findings in one review ([[paper_registry_current#PAPER 315]]). For WWOX the first question is therefore which receptor and which tissue, not whether adrenaline helps (INFERENZA from DATO as printed).
- **Falsifying experiment / counter:** A WWOX-deficient system in which one named receptor-subtype manipulation has a measured seizure or survival effect would replace the class label with a direction.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-137 — A post-injury alpha-adrenergic effect on lactate and glucose exists in a developing-brain model; it is the only measured adrenergic effect on a metabolic readout in this wave

- **Tag:** ESPANSIONE
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTIST-B-H3-ADRENERGIC-SEIZURE-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** In the preterm fetal sheep after hypoxia-ischaemia, alpha blockade lowered post-insult lactate (4.1 against 1.6 mmol/L at 2 h) and glucose while seizures were unchanged ([[paper_registry_current#PAPER 314]]). No WWOX link.
- **Falsifying experiment / counter:** A replication in a second developing-brain model, or a null result for lactate under alpha blockade.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-138 — A Wwox-null monoamine measurement (CSF or brain HVA, MHPG, 5-HIAA, 3-OMD) would be the cheapest first adrenergic datum

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTIST-B-H3-ADRENERGIC-SEIZURE-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** No WWOX tissue has any adrenergic readout in the repository records (a null result of term queries; an empty result is not evidence about the literature). The template is the CSF monoamine panel of the movement-disorder DEE case report already in the registry ([[paper_registry_current#PAPER 299]]).
- **Falsifying experiment / counter:** Monoamine metabolites within the age-matched range in a Wwox-null or patient series would remove the motivation for an adrenergic arm.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-139 — A resuscitation or metabolic surrogate can move without the patient-relevant outcome: any adrenergic hypothesis for WWOX must name its outcome first

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTIST-B-H3-EPINEPHRINE-SAFETY-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Epinephrine raises return of circulation about 3.4-fold without improving neurological outcome ([[paper_registry_current#PAPER 316]]); the paediatric protocol takes time to return of circulation among those who achieve it as its primary outcome ([[paper_registry_current#PAPER 317]]); lactate was higher and mitochondrial respiration lower at 60 minutes in rats in which epinephrine had restored pressure and survival ([[paper_registry_current#PAPER 318]]; the design has no epinephrine-alone group and the shock-only group was sampled at 15 minutes after dying, so the study cannot show that the impairment persists after epinephrine, or that epinephrine did not cause it; caveat added at `BATCH_20261019_006`, Mirror M3, as `DL-METH-125` already states it).
- **Falsifying experiment / counter:** A surrogate that predicts the outcome in a population relevant to WWOX would make the surrogate sufficient.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-METH-125 — Method rule: an epinephrine arm needs an epinephrine-alone control and a time-matched disease-only control before a respiratory or lactate change is read as a drug effect

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTIST-B-H3-EPINEPHRINE-SAFETY-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** The rat anaphylaxis study has neither control, so the attribution of impaired respiration to epinephrine is untestable by its own design ([[paper_registry_current#PAPER 318]]).
- **Falsifying experiment / counter:** Not applicable (method note).
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-140 — The measurement panel a WWOX hypoglycaemia or movement-disorder case would need: glucose with insulin, glucagon, epinephrine, growth hormone, cortisol, free fatty acids and ketones at one time point, and CSF HVA, 5-HIAA, MHPG and 3-OMD with age-matched ranges

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTIST-B-H3-AUTONOMIC-HYPOGLYCAEMIA-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Counter-regulatory responses are blunted after antecedent hypoglycaemia ([[paper_registry_current#PAPER 323]]); a ketogenesis-defect crisis was normoglycaemic with none of these measured ([[paper_registry_current#PAPER 322]]); the CSF panel template is [[paper_registry_current#PAPER 299]]. None exists in the repository records for WWOX.
- **Falsifying experiment / counter:** A WWOX case or model in which the panel is normal.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-141 — Counter-regulation versus energy failure in the Wwox-null mouse cannot be separated with a glucose value alone

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTIST-B-H3-AUTONOMIC-HYPOGLYCAEMIA-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** A severe crisis can be normoglycaemic ([[paper_registry_current#PAPER 322]]); the null mouse is hypoglycaemic by a single reading ([[paper_registry_current#PAPER 005]]); neither separates a hormonal from a fuel lesion.
- **Falsifying experiment / counter:** Paired glucose, insulin, glucagon and epinephrine in the null mouse at one time point that show a normal hormonal response to the low glucose.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-142 — Blood-pressure or autonomic data in WWOX-DEE cohorts are an open question; a gene-level association in one ancestry group is a reason to ask, not an answer

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTIST-B-H3-WWOX-BP-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** WWOX is one of 17 genes with differential distributions in a young-onset hypertension scan, with no SNP at the stated threshold and replication only within the Han Chinese family study ([[paper_registry_current#PAPER 324]]).
- **Falsifying experiment / counter:** A WWOX-DEE cohort with blood-pressure or heart-rate-variability data showing no difference from age-matched controls.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-143 — WWOX case-report oximetry scan: reports already in the repository can be scanned for overnight oximetry, polysomnography or breathing-pattern statements, recording "none stated" per report

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTIST-C-H4-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Absence of a statement is not absence of the finding. The adult WWOX case with respiratory decline ([[paper_registry_current#PAPER 015]]) is the nearest record.
- **Falsifying experiment / counter:** Any report stating normal sleep oximetry.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-144 — Incubator-oxygen control for WWOX-null oligodendrocyte cultures: culture at 2 versus 20 percent oxygen

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTIST-C-H4-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Mouse OPC growth and survival differ about 2.6-fold in apoptosis between 2 and 20 percent oxygen ([[paper_registry_current#PAPER 336]]); any WWOX-null versus control myelination readout is confounded by oxygen unless it is matched.
- **Falsifying experiment / counter:** A WWOX-null versus control myelination difference that is the same at both oxygen levels would remove the confound.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-145 — Tissue oxygen in a WWOX-null brain: the hyperoxia rationale of hypoxia therapy needs a measured tissue oxygen or iron-sulfur protein proxy

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTIST-C-H4-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Hypoxia rescued disease where, in two mouse models, an electron-transport lesion lowers tissue oxygen use and raises tissue oxygen (a sufficient condition seen twice, not shown necessary; wording corrected at `BATCH_20261019_006`, Mirror M3) ([[paper_registry_current#PAPER 325]], [[paper_registry_current#PAPER 338]]); that precondition is not established for WWOX loss, so hypoxia or HIF logic cannot be transferred without it.
- **Falsifying experiment / counter:** Tissue oxygen in a Wwox-null brain not raised relative to control.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-146 — Task fNIRS feasibility: cortical oxygenation by fNIRS is feasible at a patient conference in older, higher-functioning patients, but its own headline conflicts with its figures, so it is a feasibility datum and not a biomarker

- **Tag:** ESPANSIONE
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTIST-C-H4-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 333]]: the title says reduced oxygenation, the body shows higher left-prefrontal HbO and mostly null intervals.
- **Falsifying experiment / counter:** A pre-registered fNIRS contrast in a WWOX series with a matched comparator.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-147 — Neonatal oxygen-window caution: the only trial-derived numbers in the oxygen group are preterm saturation targets, and they do not apply to a genetic encephalopathy without a stated gap

- **Tag:** DATO
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTIST-C-H4-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** A 90 to 95 percent target is suggested for infants under 28 weeks and the lower target raised death in two preterm trials, as restated in a review ([[paper_registry_current#PAPER 334]]). Class level only.
- **Falsifying experiment / counter:** Not applicable (class-level statement, not a hypothesis).
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-148 — A fasting seizure-threshold experiment in a Wwox-deficient mouse, prediction fixed before data

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTISTD-H5-REGISTRY-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Prediction: a 24 h fast lowers PTZ seizure incidence in Wwox+/+ and Wwox+/- animals as in the controls of the Depdc5 study (about 56% to about 22%; [[paper_registry_current#PAPER 340]]), because no record in this repository measures mTORC1 signalling in a Wwox-deficient neuron (cancer-cell WWOX over-expression records report a WWOX-mTOR association and raised phospho-mTOR, [[paper_registry_current#PAPER 148]] and [[paper_registry_current#PAPER 152]]; neither is a neuron or a null; premise reworded at `BATCH_20261019_006`, Mirror M4); the alternative is loss of protection as in the Depdc5 knockout. This is a plan for an experiment, not an indication for any fasting.
- **Falsifying experiment / counter:** Falsifier of "fasting protection is intact": incidence unchanged in the deficient genotype with glucose lowered and ketones raised.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-149 — Resolve the cell-versus-organism polarity of nutrient stress in WWOX loss: a glucose-withdrawal experiment in Wwox-null neurons

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTISTD-H5-REGISTRY-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Wwox-null fibroblasts resisted serum-withdrawal death in the held WWOX-direct reading while the null mouse dies hypoglycaemic. A glucose-withdrawal (not serum) experiment in null neurons with ATP, ROS and viability readouts would say which direction applies to neurons.
- **Falsifying experiment / counter:** Falsifier of "loss protects neurons from nutrient stress": null neurons die faster than wild-type under glucose withdrawal.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-150 — pWWOX and mitochondrial readouts in a WWOX-deficient neuron exposed to 10 and 25 mM glucose, with a genetic control for the peptide

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_003`, from `CC-20261019-SCIENTISTD-H5-REGISTRY-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** The high-glucose damage reading of the held WWOX-direct reports is tested against the conditions they used, with knockdown cells as the control.
- **Falsifying experiment / counter:** Falsifier of "WWOX activation mediates high-glucose damage": the damage is unchanged in knockdown cells.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

## Run 2026-10-20 — metabolic batch, reading-debt wave: leads staged by Scientists C and D (BATCH_20261019_004)

### DL-MECH-151 — Normalised redox readout in WWOX-depleted human neural progenitors: repeat resazurin with cell-number or protein normalisation plus a second mitochondrial readout in the same knockdown cells

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_004`, from `CC-20261019-SCIENTIST-C-HELD-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 022]] shows a PrestoBlue curve about 32 percent lower at 270 min in knockdown hNPC as raw RFU with no normalisation and no n; the only redox readout in a human neural cell with WWOX depleted, and a weak one.
- **Falsifying experiment / counter:** Falsifier: No difference after normalisation, or no difference in membrane potential or oxygen consumption in the same cells.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-152 — Weight-matched or pair-fed controls for the Wwox-null fat and temperature phenotype: compare subcutaneous fat, FABP4 and core temperature in null pups against weight-matched wild-type pups or pair-fed littermates

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_004`, from `CC-20261019-SCIENTIST-C-HELD-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 129]] reports a subcutaneous fat layer of about 10 against 270 um and a skin surface temperature of 31.3 against 35.8 C in the null, while the null pups are smaller from P4-P6; the differences cannot be separated from runting.
- **Falsifying experiment / counter:** Falsifier: Equal fat and temperature at equal weight.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-153 — Direction of the G6PD and NFE2L2 contribution in the hNPC data against the mouse fibroblast redox heatmap: obtain the fold changes behind Supplementary Table 1 and compare with the early-passage Wwox-null redox set

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_004`, from `CC-20261019-SCIENTIST-C-HELD-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 022]] gives contributions, not directions (G6PD, NFE2L2, TXNIP, UCP2 and CYCS rank high); [[paper_registry_current#PAPER 130]] Supplementary Figure 8 carries an early-passage Wwox-null redox transcript set (G6pdx, Nfe2l2, Nqo1; one sample per genotype). Co-occurrence only; no direction is known.
- **Falsifying experiment / counter:** Falsifier: Opposite signs in the two systems.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-154 — ROS re-measurement under NAC in Wwox-null fibroblasts: DHE flow in NAC-treated null MEFs and p53 sequencing in NAC-treated clones

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_004`, from `CC-20261019-SCIENTIST-C-HELD-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 130]]: NAC rescues senescence markers with WWOX still absent, but ROS was one unquantified DHE histogram and was not re-measured after NAC, and the p53 point mutations are one clone.
- **Falsifying experiment / counter:** Falsifier: ROS unchanged by NAC, or the p53 mutation unchanged by NAC.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-155 — Serum-replete glucose uptake in WWOX-depleted cells: repeat the 2-deoxyglucose assay in the four oxygen and glucose conditions with and without serum and with a dose series of WWOX depletion

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_004`, from `CC-20261019-SCIENTIST-C-HELD-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 023]]: the uptake sign is condition-specific (knockdown above control only in normoxia with normoglycaemia), the assay is serum-free for 48 h, and overexpression also raises lactate.
- **Falsifying experiment / counter:** Falsifier: The sign does not depend on serum, or tracks the dose of depletion monotonically.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-156 — Antibody specificity for the pS14 model: blot the laboratory-made phospho-site antibodies on a WWOX-null lysate

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_004`, from `CC-20261019-SCIENTISTD-DEBT-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 362]] and [[paper_registry_current#PAPER 359]] rest the Ser14 phosphorylation work on laboratory-made phospho-site antibodies.
- **Falsifying experiment / counter:** Falsifier: Bands persist in the null lysate.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-157 — Drosophila-style enhancement in mammalian cells: test whether WWOX-null cells are more sensitive to a respiratory-chain inhibitor than matched controls at equal passage

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_004`, from `CC-20261019-SCIENTISTD-DEBT-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 363]] summarises the fly design (reduced WWOX worsens tissue phenotypes caused by mitochondrial deficiency); the primary is unread (subscription). [Precision 2026-11-25, IT from SCI's re-read of PMID 34210081 (held text; SCI blind second reader): the review's fly sentence names no mitochondrial lesion and carries no citation, and the same review says fly WWOX deficiency alone has no phenotypic consequences.]
- **Falsifying experiment / counter:** Falsifier: No differential sensitivity.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-158 — eQTL allele orientation: resolve whether the GTEx "Alt" allele of rs12918952 is the rare A allele of the Taiwanese series

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_004`, from `CC-20261019-SCIENTISTD-DEBT-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 360]]: the eQTL class sizes imply an alternate-allele frequency near 54 percent against about 5 percent in the study's own controls, and the paper does not say which allele GTEx calls "Alt".
- **Falsifying experiment / counter:** Falsifier: They are different alleles, so the eQTL trend says nothing about the studied variant.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-159 — Mitochondrial purity controls for WWOX fractions: re-run the MOLT-4 and Jurkat fractionations with a mitochondrial matrix and a cytosolic marker row and a protease-protection step

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_004`, from `CC-20261019-SCIENTISTD-DEBT-01` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 362]] (Fig 4C an alpha-tubulin row under the cytosol lanes only and Fig 4D a cytochrome C row under the mitochondria lanes that is faint in Control, 0 and 1 h and strong at 2 and 3 h by eye; no blot carries both, and no n is stated for either) and [[paper_registry_current#PAPER 361]] (confocal overlap only).
- **Falsifying experiment / counter:** Falsifier: WWOX is a cytosolic contaminant of the mitochondrial pellet.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-160 — Flux control for the Wwox MEF LC3 arm: LC3-II in Wwox +/+, +/- and -/- fibroblasts with and without a lysosomal inhibitor, three biological replicates

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_004`, from `CC-20261019-SCIENTISTD-DEBT-02` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** The only germline Wwox arm of the autophagy paper is one pair of MEF blots (LC3-II 1.0, 1.9, 1.7) with no flux control (read in the resume of the Tsai 2013 reading, receipt `FTR-20261019-24008736-03`).
- **Falsifying experiment / counter:** Falsifier: No genotype difference in flux.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-161 — Same-tissue test of the Kozak variant: measure WWOX mRNA and protein by rs11545028 genotype in one tissue type with the allele frequency known

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_004`, from `CC-20261019-SCIENTISTD-DEBT-02` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 368]] finds lower expression in oral tumour tissue; [[paper_registry_current#PAPER 369]] finds no effect in head and neck tumours.
- **Falsifying experiment / counter:** Falsifier: No difference in either mRNA or protein.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-162 — Heterozygous Wwox tumour incidence in an untreated cohort with the same strain and a stated onset age, before any peptide effect is cited

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_004`, from `CC-20261019-SCIENTISTD-DEBT-02` (metabolic batch 2026-10-19). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 366]] shows one heterozygous Wwox mouse (Figure 5E: tumour about 2,150 to about 200 mm3 over 50 days, six injections) and claims a 70 percent cure rate in ten mice (legend: 75 percent) without per-mouse data, an untreated heterozygote curve or an onset age; the Discussion concedes that wild-type mice tend to grow spontaneous tumours (correction 2026-11-25, ADV-276 step 2, SCI with one blind second reading).
- **Falsifying experiment / counter:** Falsifier: The incidence equals wild type.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-163 — WWOX expression against alkylator sensitivity in the NCI-60 panel: test the weak negative correlation per cell line against copy number and methylation

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_006`, from `CC-20261019-SCIENTIST-C-W4-01` (metabolic batch 2026-10-19, wave 4). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 414]] reports, in supplementary tables, a weak negative correlation of WWOX expression with IC50 for five alkylating agents (rho about -0.20 to -0.25) in the same direction as copy number, while the transcript differences between sensitive and resistant quartiles are not significant; the main text omits the correlation. Tumour-line observation only; not metabolic evidence.
- **Falsifying experiment / counter:** Falsifier: the correlation disappears after tissue-of-origin adjustment.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-164 — Count WWOX loss properly in the NASH-associated hepatocellular carcinoma series: per-case loss percentages at a stated threshold

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_006`, from `CC-20261019-SCIENTIST-C-W4-01` (metabolic batch 2026-10-19, wave 4). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 412]] headlines WWOX loss in 4 of 11 cases but marks 15 percent loss in a fifth case in a figure, states no loss threshold, and prints one case's value in two colours in a supplementary figure; two cases have no panel.
- **Falsifying experiment / counter:** Falsifier: case 1 falls below the threshold used for the four counted cases once the per-case percentages are re-derived.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-165 — Temperature as an in vivo variable in Wwox-null pups: core temperature against body weight in weight-matched controls

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_006`, from `CC-20261019-SCIENTIST-C-W4-01` (metabolic batch 2026-10-19, wave 4). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 411]] has no in vivo cold or fever experiment and shows Wwox-null MEFs resisting a cold-dependent death; a whole-body-null hypothermia read earlier in this batch therefore has no mechanistic bridge in it, and a runted, fat-depleted animal may be cold for that reason alone.
- **Falsifying experiment / counter:** Falsifier: equal temperature at equal weight.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-166 — Share of WWOX among early-infantile epileptic encephalopathy: about 4 percent of an unselected-by-gene series

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_006`, from `CC-20261019-SCIENTISTD-W4B-01` (metabolic batch 2026-10-19, wave 4). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 425]] finds WWOX in 3 of 80 recruited children and 3 of 53 molecular diagnoses in one referral-biased private-hospital series; a proportion in one centre, not an incidence. Overlap (Mirror A3, `BATCH_20261019_007`): the Literature column cites an earlier report for each of the three rows; the two same-variant rows are not the homozygous patient of [[paper_registry_current#PAPER 117]] (sex and onset differ, checked in its supplement), but overlap with a patient reported elsewhere is not excluded, and the deletion row cites an earlier report of the cohort's collaborators that is not read (`FT-201`): overlap not excluded. The proportion is this cohort's own; the rows are not to be added to a pooled count until traced.
- **Falsifying experiment / counter:** Falsifier: other prospective, gene-agnostic early-infantile cohorts with a WWOX count well outside 1 to 8 percent.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-167 — An intragenic WWOX deletion can be missed by exome-based testing and found by array

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_006`, from `CC-20261019-SCIENTISTD-W4B-01` (metabolic batch 2026-10-19, wave 4). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** In [[paper_registry_current#PAPER 425]] one WWOX case is listed as a homozygous intragenic deletion found by array, a route the Methods apply to children undiagnosed after sequencing (inference from the Methods and Table 4; per-case exome copy-number calling is not stated). The row's Literature entry cites an earlier report of the cohort's collaborators (`FT-201`, not read): overlap with a previously published patient is not excluded (Mirror A3, `BATCH_20261019_007`).
- **Falsifying experiment / counter:** Falsifier: the cohort's exome copy-number output for that case, or a WWOX series reporting exome detection of intragenic deletions.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-168 — A normal neuroimaging entry is listed for one early-onset WWOX case in one series (a single table entry)

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_006`, from `CC-20261019-SCIENTISTD-W4B-01` (metabolic batch 2026-10-19, wave 4). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** [[paper_registry_current#PAPER 425]] lists one WWOX case with onset at 21 days and a normal neuroimaging entry (another with a thin corpus callosum); a single table entry (the title was narrowed to that, Mirror A4, `BATCH_20261019_007`).
- **Falsifying experiment / counter:** Falsifier: the primary report of this case, or serial imaging of the same child.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

### DL-MECH-169 — No WWOX-null amino-acid, folate, carnitine or bile-acid measurement exists: the measurement that would turn a substitute axis into evidence

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-20 · `BATCH_20261019_006`, from `CC-20261019-SCIENTISTD-W4B-01` (metabolic batch 2026-10-19, wave 4). The candidate staged the lead; the integrator assigned the next free number.
- **Causal statement:** Seven substitute records ([[paper_registry_current#PAPER 419]], [[paper_registry_current#PAPER 420]], [[paper_registry_current#PAPER 421]], [[paper_registry_current#PAPER 422]], [[paper_registry_current#PAPER 423]], [[paper_registry_current#PAPER 424]] and [[paper_registry_current#PAPER 416]]) describe work-ups for folate, biotin, branched-chain amino-acid, carnitine, bone and bile-acid classes and contain no WWOX occurrence. A plasma amino-acid panel, CSF 5-methyltetrahydrofolate and an acylcarnitine profile in WWOX-null patients or models would be the measurement.
- **Falsifying experiment / counter:** Falsifier: 'WWOX loss does not alter these axes' fails if an abnormal value is measured in WWOX-null patients or models.
- **Transfer limit to WWOX:** an adjacent or comparator source or a method note; no WWOX loss-of-function measurement exists for this lead unless stated. P47T, Q230P, G372R, A141T and P252A are not interchangeable.
- **Not medical advice.**

## Run 2026-10-21 — leads appended by the validated writer (discovery_lead.py)

### DL-MECH-170 — Ethosuximide suppressed a provoked seizure genotype-specifically in the one assay that ran all three Wwox genotypes, and no follow-up exists

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-21 · deepdive_manifests/PMID32000863.json entries 1 and 17 (first-hand panel reading, Figure 7b inspected as an image); the reconnaissance that found it: disease-models/wwox/research/repurposing_known_roads_20261020_scientist-a.md section 2.3; the lithium contrast in the same figure: section 2.2 and the CLAIM 016 boundary note. Appended by `discovery_lead.py`.
- **Causal statement:** In the single published experiment where lithium and ethosuximide were applied to the same animals in the same PTZ assay across +/+, +/- and -/- Wwox genotypes, ethosuximide's suppression was marked not significant in +/+ and +/- and significant in -/-, while lithium suppressed the seizure in wild type as significantly as in the null. If that contrast is real, a T-type calcium-channel block acts on something the loss of WWOX creates rather than on seizure threshold in general, which would make the T-type axis a mechanism to test rather than a symptomatic option. IPOTESI: the contrast is one figure from one laboratory and the paper's own text asserts the genotype specificity for ethosuximide while never stating the converse for lithium, so the asymmetry may be reporting rather than biology.
- **Falsifying experiment / counter:** Repeat the three-genotype comparison with an explicit drug-by-genotype interaction test and an EEG or spontaneous-seizure endpoint rather than a provoked behavioural one. The lead is DISCARDED if the interaction is not significant, if ethosuximide suppresses in +/+ as it does in -/-, or if the original panel does not reproduce. It is also DISCARDED as a mechanism claim if a second T-type blocker of a different chemical class shows no genotype dependence.
- **Transfer limit to WWOX:** One experiment, one laboratory, one assay, one species, acute intraperitoneal pretreatment, constitutive null genotype only, behavioural endpoint. A provoked-seizure threshold is not a spontaneous-seizure outcome and genotype-specific suppression of a provoked seizure is symptomatic-class at best: it says nothing about disease modification. No measurement exists in a missense or compound-heterozygous genotype, and FT-115 records that the repository holds no patient-level T-type evidence. Filing this lead is not a promotion of ethosuximide and carries no dose, route or paediatric suitability.
- CLAIM 016
- FT-115
- **Counter-evidence and qualifiers (appended 2026-10-22 by `BATCH_20261019_012` from the R2 commit candidate; the lead is NEITHER narrowed NOR promoted — its tag stays `IPOTESI`, its status stays `open`, the Causal statement and the Falsifying experiment above are not edited).** The R2 blind audits covered three manifests only (Cheng 2020, Hussain 2023, Steinberg 2021); the wording repairs applied after them are unaudited, and the items marked *unaudited* below come from manifests no audit has covered.
  - **Plausible as a category, not established for Wwox.** The time-resolved reading of Figure 7b and 7d (`deepdive_manifests/PMID32000863.json` entries 26 to 29, receipt `FTR-20261021-32000863-03`; audited SUPPORTED with soft corrections) restates the contrast as a late-phase reduction in a six-animal null arm: the null-panel separation behind the three-asterisk bracket is confined to the second half of the hour and rests on the PTZ-alone group's late phase (about 1.6 to 2.8), which the wild-type panel does not have (about 0.2 to 0.3); the wild-type ethosuximide and PTZ-alone curves cross rather than separate; the lithium experiment's own PTZ-alone null control (N = 6) differs from the ethosuximide experiment's PTZ-alone null control in late values by an order comparable to the ethosuximide effect (whether they are separate cohorts is not stated); and the stated statistic is one-way ANOVA across groups with **no genotype-by-drug interaction term** (entry 30).
  - **An ethosuximide effect does not imply T-type excess** (*unaudited*): ethosuximide efficacy is reported alongside reduced T-type current in the proposed target cells (PMID 35243344, reticular PV neurons; PMID 24953239, relay neurons of an absence strain against its control); non-T-type routes of ethosuximide are reported in non-WWOX systems (GIRK inhibition, PMID 37275776; broad-band cortical suppression, PMID 42536722; FOXO-pathway rescue in worms, PMID 36282524 and its primary PMID 26419537, in which ethosuximide extended the lifespan of the dnj-14 mutant by 26.29 percent on control RNAi and by 5.60 percent, not significant, on daf-16 RNAi (separate log-rank comparisons against their own controls, no interaction test, and daf-16 RNAi shortened baseline lifespan); wild-type N2 lifespan was unchanged at 1, 2 and 4 mg/ml without RNAi (Table S1, n 52 to 54; N2 on hsp-1 RNAi did extend, +17.72 percent) and wild-type thrashing was tested at 1 mg/ml only (Fig S1C); in the separate Tau V337M model loss of the worm T-type channel cca-1 did not remove the thrashing or lifespan benefit (+29.26 percent against +26.62 percent, Table S1; the main text prints 25 and 16 percent for a cohort whose control lifespans differ from Table S1); Table S1 also shows +18.85 percent (P = 0.0038) for dnj-14 at 4 mg/ml where the text says no significant increase); the burst-firing challenge is to site and mode, not to Cav3 (PMID 30955423).
  - **Designs with a wild-type arm, all NOT WWOX EVIDENCE** (*unaudited*): a Grin2b rat (PMID 40827489) shows an ethosuximide reduction in discharge number in both genotypes (interaction p = .71) and a restriction only on average duration (interaction p = .044, wild-type n = 5, the authors' floor explanation); a Cntnap2 null (PMID 40834072) shows a T-type blocker lengthening PTZ latency in wild type and mutant; an APP/PS1 line (PMID 31781019; 8 male APP/PS1 and 6 wild-type littermate mice, 5 to 6 months, ethosuximide 200 mg/kg intraperitoneal, within-animal crossover, three-hour recordings; per-mouse Supplemental Table 1 recomputed 2026-11-26) changed cortico-hippocampal spikes (down), fast-spindle spikes (down) and spindle-associated spikes (up) in the same direction in both genotypes by group means; simple cortical spikes had opposite signs by group means once the one wild-type outlier the authors remove from the cortical analysis is excluded (wild type up, APP/PS1 down; neither significant; with the outlier kept the wild-type sign is down); muscle-twitch spikes and spike-wave discharges showed no significant effect in either genotype; significance differs by genotype (wild type: spindle-associated and fast-spindle; APP/PS1: cortico-hippocampal and fast-spindle; these are omnibus tests across saline, ethosuximide and levetiracetam, and ethosuximide-specific post hoc tests are shown only for both genotypes pooled); and no genotype-by-drug test exists (the authors write that the wild-type response 'seemed to follow' the APP/PS1 pattern and that they could not apply a two-way ANOVA); in a Neuroligin 2 knockout with spike-wave discharges, ethosuximide (200 mg/kg intraperitoneal, before/after; no vehicle arm for the behavioural tests in the main text) partially improved behaviour; in wild-type mice it had no effect on locomotion, anxiety-like behaviour or social recognition memory, and the social-memory deficit was not rescued in PAK3-transgenic mice (no seizures, by citation) or FMR1-knockout mice (increased susceptibility to non-absence seizures, by citation); whether those lines have absence-type discharges was not recorded in the main text; the pattern is consistent with, and does not prove, an action that depends on the discharges (the authors' own caution); in thalamic slices of wild-type and knockout mice ethosuximide 500 uM reduced the number of action potentials in the rebound burst (PMID 32719346); Gnb1 (PMID 37275776) and Gabrb3 (PMID 42274296) show the wild-type-floor hazard and, in the second, no wild-type drug arm. Across separate studies (not a matched comparison), the thalamic reticular low-threshold (T-type) current density differs in sign between mouse models: higher in Cntnap2 knockout (net inward current, T-type-attributed but not isolated; adult males, 8 to 14 weeks; PMID 40834072, targeted search only), lower in redox or neurodevelopmental models (PMID 35079122: germline Gclm knockout at postnatal day 60 to 75 but not day 20 to 30; at day 20 to 30 only after an added early-life challenge or prenatal MAM, as a decrease across prepulse potentials that is not significant at resting potential; ex vivo, neuron-level statistics).
  - **Carrier phenotype does not settle direction.** Whether a T-type block opposes the defect depends on the measured direction of the individual variant, not on whether the carrier has seizures (our inference; no cited paper tests a blocker on a variant channel, though PMID 33704440 reports one clinical case, an I860N carrier, whose seizure control improved on ethosuximide). In CACNA1I (Cav3.3), four variants classed gain-of-function in transfected HEK293T cells were found in six individuals with neurodevelopmental phenotypes; two carriers (Patients 3 and 4; age at last examination 28 years 11 months and 31 years, seizures «No» for both, in Supplementary Table S1 (held supplement); the main text prints 28 and 31 years) are recorded without seizures, while a third carrier developed late-onset seizures at 58 years (PMID 33704440). A second series reports a partial loss-of-function variant (p.Ala398Val) in two unrelated children, aged 13 and 4 years, without seizures so far, and a gain-of-function carrier (M1425V, 25 years) without documented seizures but with lifelong staring spells; its authors write that both gain- and loss-of-function variants can cause neurodevelopmental disease (PMID 40825030). Neither supports a rule for T-type channels as a class. No Wwox T-type measurement of function exists; the lead's «acts on something the loss of WWOX creates» remains a hypothesis.
  - **Two WWOX-deficient transcript datasets disagree and the disagreement is UNRECONCILED.** The P47T knock-in hippocampal RNA-seq table (PMID 36828035, supplementary workbook; homozygous P47T against wild type, 150 to 280 days, n = 5 per group, bulk mRNA, partial loss of function) lists CACNA1G up (log2 +1.22, FDR 1.7e-8) and CACNA1H down (log2 -1.02, FDR 1.1e-5); none is discussed in the paper. The P17 re-analysis of public deposits (n = 2 to 4 per group, whole tissue, no differential-expression test) shows Cacna1g with no consistent direction and Cacna1i lower in all four comparisons (see `DL-MECH-171`). The knockout-organoid Tables EV1 and EV2 of PMID 34268881 (n = 2 against 4, unadjusted lists at fold change above 1.2 and P below 0.01) list none of CACNA1G, CACNA1H or CACNA1I and list CACNA1A and CACNA1E up. They differ in age, genotype, n, tissue and method; none measures current, and the scientist who produced the second has been asked to reconcile them. Until that note says reconciled, both stand with their n.
  - **A direct drug-by-genotype test exists in one other mutant and runs the opposite way** — see `DL-MECH-172` (trimethadione works in wild type and is much weaker in the hyperexcitable mutant, one star against mutant vehicle on the blind audit's reading; both vehicle groups at a ceiling). It does not test the Wwox contrast.
  - **A zero is a zero of the queries.** PubMed and Europe PMC queries of 2026-10-21 and 2026-10-22 joining WWOX to a T-type gene returned one cohort record (gene counts only) and nothing else: *none indexed in those queries*, which is not «never measured» (D-37).
  - Class level; no dose, route, schedule or paediatric suitability is carried by this note. Not medical advice.
- **UPDATE 2026-10-29 (`BATCH_20261019_026`, `CC-20261029-INTEGRATOR-IT5-BATCH2-01`; IT5 P5, card H01 and `drug_repurposing/pharmacology_it5_20261029/ttype_cav3_h01.tsv`; EXPLORATORY; NOT WWOX EVIDENCE; values are ChEMBL and Guide-to-Pharmacology curated, the primary papers largely unread; the lead stays IPOTESI and `open`, and the Causal statement above is not edited):** the premise that ethosuximide's effect in the Wwox-null mouse is a T-type effect stays UNRESOLVED and is now quantitative. Ethosuximide's measured T-type potency is in the sub-millimolar to millimolar, state-dependent range: a persistent-current IC50 of 0.6 mM on cloned human channels (abstract level; other laboratories saw no block in rat and cat neurons at therapeutic concentrations) and a calcium-flux IC50 above 5 mM at Cav3.3; the 0.3 to 1.2 mM inactivated-state KI values belong to the methsuximide metabolite, not to ethosuximide. The apinocaltamide family blocks Cav3.1, Cav3.2 and Cav3.3 at about 6 to 18 nM in one laboratory's flux assay (span under three-fold; one source, GtoPdb repeats it) with about 75-fold state dependence at Cav3.3 by patch clamp. The nominal gap is about 4.5 to 5 orders of magnitude against 0.6 mM and at least 5.8 orders against the flux bound above 5 mM; the endpoints differ (patch-clamp persistent current against calcium flux), so the gap is nominal only. Exposure in the Wwox-null PTZ experiment was not measured (no plasma or brain concentration); an arithmetic upper bound of about 1.5 mM total drug, if the whole amount distributed in total body water without elimination, makes the block figures neither clearly reachable nor clearly out of reach, and free brain level is unknown. Net: 'same target class' is weakened as an anchor, and an apinocaltamide discriminator would be informative in both directions (a negative result with confirmed brain exposure counts against T-type mediation; a positive result does not exclude ethosuximide's other actions). Class level; no dose, route or paediatric suitability. Not medical advice.
- 🔵 **NOTE 2026-10-30 (`BATCH_20261019_030`, `CC-20261030-INTEGRATOR-IT8-BATCH-01`; IT8 P3 pharmacological qualification; EXPLORATORY; NOT WWOX EVIDENCE; non-canonical note; the Status, the absence of a ranking line and the reopening condition are unchanged; no claim is promoted and no support is added)** Quantified reason for a potent tool, decision unchanged: ethosuximide has a database T-type IC50 of 600,000 nM with target unspecified and above 5,000,000 nM on a FLIPR alpha1I assay, the label gives an accepted plasma range (the numbers are not reproduced here), and no readable patch-clamp Cav3 potency was found (one automated patch-clamp row records 100 micromolar on human Cav3.2 without a value); apinocaltamide is nanomolar on Cav3.1, Cav3.2 and Cav3.3 (6.4, 18 and 7.5 nM; Cav1.2 2,410 nM) but its access was not determined. A potent, selective tool is needed to test T-type mediation; ethosuximide's other actions are not excluded. Source: `drug_repurposing/pharmacological_qualification_it8_p3_20261029/README.md` (database and label values; primary papers largely unread; a database measure is not proof of functional benefit). Association is not modulation is not rescue. Not medical advice; no dose.
- 🔵 **NOTE 2026-11-15 (IT; dated pointer, append-only; the Causal statement, the Status `open` and the tag `IPOTESI` are unchanged; "genotype-specifically" in the title is SUPERSEDED FOR SPECIFICITY).** A quantification of the same figure from its plotted means and SEMs (`research/drug_repurposing/fig7_quant_ethosuximide_lithium_sci_20261115/`) shows a late-phase gap in the null mice that exceeds the curve's own scatter but reverses in the middle of the hour, and does not show a null-specific effect: the wild-type and heterozygous panels cannot exclude a proportional effect and no drug-by-genotype test exists. Wording: the dated Update in `research/drug_repurposing/cards_early/README.md` (one reading, interpretation inferred, not verified). Not medical advice.
- **Not medical advice.**

## Run 2026-10-22 — leads appended by the validated writer (discovery_lead.py)

### DL-MECH-171 — Wwox-null and neuronal-deletion hippocampus at P17 shows LOWER T-type transcripts (Cacna1i in all four comparisons; Cacna1h not consistently) [corrected 2026-10-22 from «LOWER T-type transcripts (Cacna1h, Cacna1i), not higher» by `BATCH_20261019_012` on the strength of the blind table check], not higher, and no consistent Cacna1g change: UNRECONCILED with the P47T CACNA1G-up observation

- **Tag:** DATO + INFERENZA
- **Status:** open
- **Created:** 2026-10-22 · scientist-b, task REPURP-10H-R2b-B-20261022; public GEO deposits GSE158681 (hippocampus, null, Syn-Cre and Nestin-Cre deletion, P17) and GSE158682 (cortex, Syn-Cre), TPM tables read as supplementary data of the Aqeilan-laboratory Wwox neuronal-deletion work (the deposits carry no PubMed link; the summary text merges two papers); sha256 52ff4f078fc3d7600dceb716ddb26bbb2c6bb4134736a388a39d10915399e483 and 77aecf5cdd194ad638e2e7c5886e04f2583d6c425c6dea22ed3b131be2e8060f. WWOX-DIRECT data; no receipt (a dataset, not a paper reading). Integrator note: appended with an UNRECONCILED marker added to the causal statement; the staged file under lead_staging/scientist-b is otherwise unchanged. Appended by `discovery_lead.py`.
- **Causal statement:** DATO (group means of summed transcript TPM, n = 2 to 4 per group, transcripts matched to a current Ensembl annotation, Wwox itself falling to 0.06 to 0.32 of control as the internal positive control): hippocampus, Wwox-null vs wild type, Cacna1h 0.47, Cacna1i 0.50, Cacna1g 0.73; Syn-Cre deletion Cacna1h 0.73, Cacna1i 0.46, Cacna1g 1.06; Nestin-Cre deletion Cacna1h 0.90, Cacna1i 0.33, Cacna1g 0.49; cortex Syn-Cre Cacna1h 0.92, Cacna1i 0.52, Cacna1g 0.82. Cacna1i is lower in all four comparisons; Cacna1g has no consistent direction and is not up. INFERENZA: a T-type excess is not visible at the mRNA level at P17 in these Wwox-deficient brains; this does not bear on current density, which is unmeasured, and cell-composition changes (reduced interneuron and oligodendrocyte populations are reported elsewhere) could produce the transcript differences without any change in neuronal T-type expression. UNRECONCILED (integrator wording, BATCH_20261019_012, 2026-10-22): two WWOX-deficient transcript datasets on disk disagree and no reconciliation has been written. The P47T knock-in hippocampal RNA-seq table (homozygous P47T against wild type, 150 to 280 days, n = 5 per group, bulk mRNA, partial loss of function) lists Cacna1g up (log2 +1.22, FDR 1.7e-8) and Cacna1h down (log2 -1.02, FDR 1.1e-5); this P17 re-analysis (n = 2 to 4 per group, whole tissue, no test) shows Cacna1g with no consistent direction and Cacna1i lower in all four comparisons. They differ in age, genotype, n, tissue and method, and either could be right for its own conditions. The lead does not rescue or refute DL-MECH-170, which concerns an ethosuximide effect, not T-type expression.
- **Falsifying experiment / counter:** Whole-cell T-type current density, or Cacna1g/h/i in situ or single-nucleus counts by cell type (a single-nucleus hippocampal deposit, GSE158684, exists for the Syn-Cre deletion), in Wwox-null thalamic reticular and relay neurons at a fixed postnatal age. The mRNA reading is refuted if cell-type-resolved counts show the opposite direction.
- **Transfer limit to WWOX:** Mouse, bulk RNA, P17, n = 2 to 4 per group, no differential-expression test run (n = 2 does not support one), gene sums use a partial transcript mapping (8 of 15 current Cacna1h transcripts matched; 9 of 27 for Wwox), whole hippocampus and cortex, not thalamus or reticular nucleus, the structures that matter to the absence-type circuit; constitutive null and neuronal deletion only. Class level, no dose, no paediatric suitability, not medical advice.
- **Audit note (appended 2026-10-22 by `BATCH_20261019_012`; `research/page_adjudications/locator_audit_R4b_R2b_20261022.md`, GEO table check):** the Wwox fall to 0.06 to 0.32 of control, Cacna1i lower in all four comparisons (0.33 to 0.52) and n of 2 to 4 per group are reproduced. Limits the reading must carry: the transcript mapping is partial for Wwox (9 of 27) and Cacna1h (8 of 15), so ratios are for the mapped subset only; Cacna1h ratios run 0.47 to 0.92 and the cortex control group has one sample at 0.47 TPM among others near 10 to 16, so Cacna1h is **not** consistently lower; for Cacna1i the group ranges overlap in the wild-type against knockout hippocampal comparison (wild type 8.3, 19.4, 20.7 against knockout 6.2, 9.9) and no test was run; the hippocampal series mixes three comparison designs. A table check of numbers, not a replication of a differential-expression result.
- DL-MECH-170
- CLAIM 016
- **Not medical advice.**

### DL-MECH-172 — A direct genotype-by-treatment test of a T-type blocker exists in one mouse mutant and runs opposite to the DL-MECH-170 direction: trimethadione's effect was much weaker in the hyperexcitable mutant [corrected 2026-10-22 from «trimethadione lost its effect in the hyperexcitable mutant» by `BATCH_20261019_012`: the blind audit reads one star against mutant vehicle for trimethadione, so «lost» fits phenytoin and only partly trimethadione]

- **Tag:** DATO + INFERENZA
- **Status:** open
- **Created:** 2026-10-22 · scientist-b, task REPURP-10H-R2b-B-20261022; deepdive_manifests/PMID34483921.json (GluA1 C811S palmitoylation-deficient mouse, PTZ seizure score, wild-type and mutant arms, two-way ANOVA with interaction); receipt FTR-20261022-34483921-01 (staged). NOT WWOX EVIDENCE. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/scientist-b/lead_trimethadione.json`.
- **Causal statement:** DATO (printed numbers; the trimethadione interaction F recomputes from them to 20.4 against 20.43 printed; the phenytoin interaction recomputes to 23.7 against 26.22 printed, not reproduced exactly): in a mouse mutant with raised seizure susceptibility, trimethadione (an oxazolidinedione, described by the authors as acting through T-type channels by citation, no current measured) lowered the PTZ seizure score in wild type (4.86 to 1.43) and much less in the mutant (4.90 to 4.00), genotype x treatment interaction F(1,43) = 20.43. Phenytoin behaved the same way; the AMPA antagonist did not interact. INFERENZA: this is the only direct drug-by-genotype interaction test of a T-type-class anticonvulsant found for DL-MECH-170 in the searches of 2026-10-22 (PubMed title/abstract queries and a Europe PMC full-text query for genotype-by-treatment wording, titles screened; a zero or a single hit licenses only 'no other paper found in those queries'), and it shows that the interaction can be detected at group sizes of 6 to 20, that it can run in the direction OPPOSITE to the lead (effect lost, not gained, in the mutant), and that a shared PBS control and a ceiling in both vehicle groups shape it. It does not test, and so neither supports nor undermines, the Wwox contrast; it removes the premise that 'a hyperexcitable genotype shows more T-type-blocker effect'.
- **Falsifying experiment / counter:** Run trimethadione or ethosuximide and a second class in the Wwox three-genotype design with a concurrent vehicle arm per genotype and an interaction test; the present reading is refuted as a general rule if a hyperexcitable genotype shows a larger blocker effect than wild type in a second independent mutant.
- **Transfer limit to WWOX:** One mouse mutant of an AMPA-receptor palmitoylation site, adult males, one provoked endpoint (PTZ, Racine score 0 to 6 over a 20-minute observation, ceiling in both vehicle groups), one blocker class by citation of mechanism, no genotype with a seizure-resistance phenotype; heteroscedastic ordinal data analysed by ANOVA. Not WWOX evidence, symptomatic class, carries no dose, route or paediatric suitability. Not medical advice.
- **Audit note (appended 2026-10-22 by `BATCH_20261019_012`; `research/page_adjudications/locator_audit_R4b_R2b_20261022.md`, 8 of 8 triples SUPPORTED):** the printed values and the interaction recompute (trimethadione F(1,43) 20.37 against 20.43 printed; phenytoin 23.69 against 26.22 printed, a discrepancy that is not a rounding effect and does not change the direction or p below .0001). Both vehicle groups sit at stage 5, a ceiling for survivors, so vehicle equality does not show equal excitability. In the mutant the phenytoin group is not marked different from mutant vehicle and the trimethadione group carries one star (p below .05) against mutant vehicle: «drug works in wild type, much weaker in the mutant» is supported, «fails» fits phenytoin and only partly trimethadione. The T-type action of trimethadione is cited, not measured (no electrophysiology in the paper).
- DL-MECH-170
- **Not medical advice.**

## Run 2026-10-26 — leads appended by the validated writer (discovery_lead.py)

### DL-MECH-173 — Integrated stress response in WWOX loss: the fly Atf4 rise needs amyloid and the one human knockout transcriptome shows the ATF4/ISR target set LOWER than chance, so no signed human ISR readout exists (NOT WWOX-DEE evidence for the fly part)

- **Tag:** DATO + INFERENZA
- **Status:** open
- **Created:** 2026-10-26 · scientist-c, task LC-FOLLOWUP 2026-10-26; PAPER 567 manifest entries 57-59 (receipt FTR-20261026-42909904-01); gse156243/prediction_isr_ldh_chain_20261026.md; card P4-E-01 in drug_repurposing/cards/E01_isr_modulators.card.json. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/scientist-c/lead_isr_signed_readout_gap.json`.
- **Causal statement:** DATO (fly, Drosophila amyloid model): Atf4 immunofluorescence rises with neuronal Wwox reduction only when Abeta42 is present (n 6, P 0.0022) and not without it (P 0.9305). DATO (exploratory, one human knockout organoid deposit, no amyloid): the 12-gene ATF4/ISR target set is lower than 10,000 random sets (mean shift -0.288, P 0.0005); ATF4 transcript is flat, which says nothing about ATF4 protein. INFERENZA: the Atf4-to-Ldh step is the authors' inference, since Atf4 is never perturbed. An ISR-attenuating drug therefore has no signed WWOX readout to be chosen on; the decisive first datum is eIF2 alpha phosphorylation and ATF4 protein in a WWOX-deficient human neural system, with and without a proteotoxic challenge.
- **Falsifying experiment / counter:** eIF2 alpha phosphorylation and ATF4 protein NOT raised in WWOX-deficient human neural cells at matched maturity with or without a defined proteotoxic challenge falsifies the strand for WWOX-DEE; a raised signal that an eIF2B activator reverses, with a functional endpoint moving, would support it.
- **Transfer limit to WWOX:** The fly effect is amyloid-conditional and partial-RNAi; the human transcript is six libraries with genotype and composition confounded and no protein-level readout; the adult-ALS trial of an eIF2B activator engaged the target without clinical benefit; nothing here transfers to a Q230P or splice-allele lesion. Not medical advice; no dose.
- **UPDATE 2026-10-28 (`BATCH_20261019_024`, `CC-20261027-SCIENTIST-C-ISR-01`; PMID 41380592, complete full-text read, receipt `FTR-20261027-41380592-01`; EXPLORATORY; NOT WWOX-DEE EVIDENCE):** a fly model of mitochondrial prolyl-tRNA synthetase (PARS2) deficiency gives a genetic, partial and non-WWOX precedent that an ISR driven by a neuronal mitochondrial translation lesion can be harmful, since pan-neuronal RNAi against GCN2 or ATF4 partly reduced the bang-sensitive fraction; it does not show that WWOX loss engages the ISR, adds no pro or contra to the WWOX question, and leaves the status and the falsifying experiment above unchanged.
- [[paper_registry_current#PAPER 567]]
- **UPDATE 2026-10-29 (`BATCH_20261019_026`, `CC-20261029-INTEGRATOR-IT5-BATCH2-01`; IT5 P6 and P7; EXPLORATORY; COMPUTATIONAL_RESULT at transcript level, not eIF2 alpha phosphorylation or ATF4 protein; the Status `open` and the Causal statement above are not edited):** the sign of the human ISR transcript signal is UNRESOLVED between two systems of very different design, not two equal data of opposite sign. Knockout organoid, four against two libraries: the 12-gene target set is lower (-0.33 on the P7 same-sets method; the -0.288 above is the earlier method; CHAC1 t -11.6, TRIB3 -4.1, SESN2 -4.3). shRNA-silenced progenitor and neuron deposit GSE126075 ([[paper_registry_current#PAPER 022]]; ONE library per arm, n=1 per arm; WWOX not lower at tag level in the progenitor library; control arm possibly native rather than scrambled; progenitor markers also lower in the silenced library): the same set is higher (+0.64 in progenitors; +1.32 in neurons, composition-sensitive), resting on a handful of genes; ATF4 mRNA is flat in the progenitors and sparse in neurons (6 against 41 tags, set aside by the 10-tag rule). Only PSAT1 is higher in every system; the UPR branches show no signal in any. The deposit's own differential-expression and GSEA statistics cannot be re-derived from one library per arm, and the knockdown is not demonstrated in the progenitor library. Consequences: no human transcript signal is the sign of a WWOX-dependent ISR change; a drug-signature reversal built on the organoid list inherits the organoid's lower sign with no basis that it generalises; the next datum is a matched phospho-eIF2 alpha, ATF4 protein and target-mRNA measurement in one WWOX-deficient human neural system with a transduction-matched control.
- **UPDATE 2026-10-29 (`BATCH_20261019_027`, `CC-20261029-INTEGRATOR-IT6-REGISTRIES-01`; IT6 P3 and P4; EXPLORATORY; COMPUTATIONAL_RESULT at transcript level, never eIF2 alpha phosphorylation, ATF4 protein, translation or flux; the Status `open`, the Causal statement and the earlier updates are not edited).** The sign of the human ISR transcript signal stays UNRESOLVED after a third system. In the mouse P17 deposit with an unambiguous deletion (hippocampus: neuron-targeted, neural-stem-and-progenitor-targeted and germline-null; cortex: neuron-targeted; 2 to 4 animals per arm; summed Wwox TPM 85, 94, 91 and 68 percent lower) the pre-declared ISR target set sits inside its matched null in every contrast (centred means +0.135, -0.134, -0.019, +0.051; none animal-separated), so the mouse sides with neither the organoid (lower) nor the shRNA deposit (higher). The defensible statement is 'no resolvable sign at about 0.3': at animal level an organoid-sized fall is excluded at about 2.5 SE (neuron-targeted hippocampus), about 5 SE (null) and about 4.7 SE (cortex) but NOT in the neural-stem-and-progenitor-targeted contrast (2 against 2 animals), and Chac1 is a few TPM, Sesn2 5 to 8 TPM and Trib3 below 1 TPM in this tissue, so the three-gene organoid set is not evaluable. Atf4 mRNA is lower in all four contrasts (uncentred log2 -0.55, -0.97, -0.60, -0.71; animal-separated in two): an mRNA observation, not an ISR call (ATF4 is translationally controlled) and not support for either human system. The positive control passes (myelin and oligodendrocyte transcripts -0.8 to -1.8 in all four contrasts); the germline-null contrast is exposed to a wild-type against Cre-line control difference (transcriptome-wide IQR about +-0.35 to 0.41, against +-0.13 between the two Cre-line control groups); sex is not balanced; the Cre drivers, the control genotype and the allele are not stated by the deposit. A census of public deposits (Europe PMC, GEO, PRIDE keyword search, a MassIVE metadata filter, MetaboLights and ArrayExpress listings; 2026-10-29) did not find a deposited, downloadable proteome, phospho-proteome, translation, eIF2 alpha phosphorylation or PERK/GCN2 activation, ATF4 protein or enzyme and flux record (OCR, ECAR, PDH, NAD(H)) for a genetically WWOX-deficient neural system; not found by that search is not shown absent, and the accession and keyword routes cannot see a table published only as a journal supplement. Non-neural records exist, given as examples and not as a complete list (the metabolic search vocabulary was narrow): a WWOX-silenced endothelial TMT proteome table ([[paper_registry_current#PAPER 113]]); WWOX-null and add-back ovarian cells with phospho-eIF2A and phospho-IRE-1 blots and a PERK band shift read with a TOTAL-PERK antibody, not a phospho-PERK antibody (Janczar 2017, [[paper_registry_current#CORPUS-STUB-126]]); glycolysis and respiration in Wwox-deficient cells (mouse embryonic fibroblasts per the registry record; abstract level, [[paper_registry_current#PAPER 024]]); and a muscle-specific ablation with lower mitochondrial activity. In a neural system the nearest metabolic readout is a lowered mitochondrial redox potential (a dye readout, not an OCR, ECAR, PDH or NAD assay) in WWOX-silenced human neural progenitors. The only candidate found that could reach pyruvate and TCA pools in a WWOX-deficient neural-targeted model, the fly head metabolomics deposit, is not public (checked twice on 2026-10-29). The fly head RNA deposits show no visible Wwox change in the deposited counts; the fly paper's Supplementary Figure 1 reports the knockdown depth by qPCR in newly eclosed heads, so the deposit offers no check of depth at the sequenced age, which is not the same as no evidence of depth. (perimeter wording narrowed by BATCH_20261019_029) Which measurement to do first is a judgement: a matched protein and phospho-protein measurement with target mRNA is less likely to be superseded than another transcript re-analysis. Sources: `drug_repurposing/wwox_data_census_it6_20261029.md`, `drug_repurposing/mouse_wwox_p17_it6_p4_20261029/README.md`; independent rerun byte-identical, nine wording defects repaired.
- **UPDATE 2026-10-29 (`BATCH_20261019_029`, `CC-20261029-INTEGRATOR-IT7-REGISTRIES-01`; IT7 P0a and P4; EXPLORATORY; COMPUTATIONAL_RESULT, descriptive, at transcript level except where a row says otherwise; the Status `open`, the Causal statement and the earlier updates are not edited).** (1) The census sentence of the update above is narrowed in place to a neural perimeter with named non-neural examples, after an independent check of every statement of absence; the narrowing changes no result. (2) The sign of the human ISR transcript signal stays UNRESOLVED when 13 contexts (human organoid, shRNA progenitors and neurons, four mouse contrasts, fly with and without amyloid, rat, the P47T knock-in and two patient-line organoid classes) are put side by side in a pre-declared 182-cell matrix (89 cells are UNKNOWN: gaps, not zeros) with no combined statistic: organoid lower, shRNA progenitors and neurons higher, mouse without a resolvable sign at about 0.3 in every contrast, an ISR protein-level readout (Atf4 immunofluorescence, unchanged without amyloid) exists only in the fly among these contexts. Whether the human difference is biology, line state or composition is not decided by the held data. (3) Atf4 mRNA is lower in sign in all four mouse contrasts, but this rests partly on the control group: the Cre-line controls sit above wild type while the knockouts sit below it, and control-against-control differences are as large as the neuron-targeted effect, so only the germline-null contrast against wild type is free of it (2 against 3 animals, not animal-separated); it is an mRNA observation, not an ISR call. Leave-one-animal-out under either statistic leaves the ISR-set sign unstable in three of four mouse contrasts. (4) The WOREE-against-SCAR12 organoid difference (radial-glia proportion, layer markers lower in WOREE and wild-type-like in SCAR12, week-16 firing about 3-fold higher in WOREE) is reported by its source, from lines of three and two individuals, and is confounded with variant type, individual and batch, from one laboratory and unreplicated: a contextual hypothesis about model systems, not a subgroup. NO PATIENT SUBGROUP is supported, no clustering was done and no response label is given to anyone. Sources: `drug_repurposing/census_reconciliation_it7_20261029.md`, `drug_repurposing/context_differences_it7_p4_20261029/README.md`; independent verifier reports `locator_audits/2026-10-29_it7_p0a_verifier.md` and `locator_audits/2026-10-29_it7_p4_verifier.md`.
- **Not medical advice.**
- 🔵 **Append-only correction, 2026-12-21 (`BATCH_20261221_001`, `CC-20261220-ADV-DL173-SETCOMPARISON-01`; dated addendum, the Causal statement above is not edited).** The clause «is lower than 10,000 random sets (mean shift -0.288, P 0.0005)» in the Causal statement reads as if none of the 10,000 random sets were lower, and that is not what was measured: four of 10,000 random same-size sets had a mean shift at or below the observed -0.288 log2 (add-one empirical lower tail 0.0005), compared within the same six libraries. The statistic and the P are unchanged: (4+1)/10,001 is the 0.0005 already printed, and the upper tail of 0.9996 in the source table is the same count read from the other side (`drug_repurposing/gse156243/prediction_isr_ldh_chain_20261026.md`; 10,000 draws from 19,694 expressed genes). The E01 card carries the same wording since ADV-756, where the count was re-measured before the edit. Status, falsifying experiment and every limit above are unchanged.

### DL-REPO-004 — LDH lowering rescued fly locomotion once in the amyloid-plus-Wwox-reduction genotype; the approved paediatric epilepsy drug usually linked to LDH inhibits it only weakly in the retrieved measurements (NOT WWOX-DEE evidence)

- **Tag:** DATO + INFERENZA
- **Status:** open
- **Created:** 2026-10-26 · scientist-c, task LC-FOLLOWUP 2026-10-26; PAPER 567 manifest entries 50-56 (receipt FTR-20261026-42909904-01); ChEMBL activity rows of stiripentol (document CHEMBL4311969), 2024 and 2026 stiripentol abstracts; card P4-E-02 in drug_repurposing/cards/E02_ldh_inhibition.card.json. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/scientist-c/lead_ldh_stiripentol_weak_link.json`.
- **Causal statement:** DATO: Ldh RNAi added to Abeta42 plus Wwox RNAi raised climbing at 14, 21 and 28 days (t 3.182, 6.832, 5.198; N 4-6 vials) to or above the control line; no Ldh-alone arm, no Wwox-mRNA check, lactate not measured in the double line, and the authors cite Ldh knockdown as detrimental in other fly amyloid models. DATO (ChEMBL, abstract-level for the papers): stiripentol inhibits human LDH5 and LDH1 by single-digit percent at a single high millimolar-range concentration and about a tenth at a high micromolar concentration in a chemistry paper; a 2026 paper calls it moderate but not potent. INFERENZA: an LDH-directed lever for WWOX-DEE would need a more potent LDHA agent or proof of brain LDH engagement by stiripentol at tolerated exposure, and a separate control for stiripentol's other pharmacology.
- **Falsifying experiment / counter:** Lactate and LDH activity not altered in WWOX-deficient human neural cells at matched maturity, or Ldh lowering failing in a second Wwox RNAi line or a null allele, or an Ldh-alone arm showing the same benefit with Wwox intact.
- **Transfer limit to WWOX:** Fly amyloid model, partial RNAi, whole-head metabolomics; human lactate in WWOX deficiency is reported normal or extremely low (DL-BIO-008, DL-BIO-009); stiripentol's labelled use sits on clobazam co-therapy; no WWOX datum for any LDH agent. Not medical advice; no dose.
- **UPDATE 2026-10-26 (`BATCH_20261019_022`, `CC-20261026-SCIENTIST-B-SADA-LDH-01`; EXPLORATORY, NOT WWOX EVIDENCE):** the stiripentol-LDH potency is unresolved rather than weak: only single-concentration measures exist (about forty percent second-hand from the 2015 report, whose article is paywalled and UNREAD here; about a tenth for the racemate and a third for the enantiomers in the 2024 enzyme paper, [[paper_registry_current#PAPER 568]], whose IC50 for stiripentol is a bound; single-digit percent at a higher concentration in the ChEMBL document, which is Bai 2019); stiripentol also inhibits mitochondrial complex I directly. A weak measure does not establish inefficacy and no source tests any LDH agent in a WWOX system. Status stays `open`.
- [[paper_registry_current#PAPER 567]]
- **UPDATE 2026-10-29 (`BATCH_20261019_026`, `CC-20261029-INTEGRATOR-IT5-BATCH2-01`; IT5 P7; EXPLORATORY; COMPUTATIONAL_RESULT; the Status `open` and the potency statements above are not edited):** the human-side LDHA datum is now two transcript systems, each with its own confound. LDHA and a hand-picked HIF-type glycolysis subset are higher in the knockout organoid (confounded with maturity) and in the shRNA-silenced progenitor library (ONE library per arm, n=1; the same genes rise while progenitor markers fall, so one 'less advanced tissue' explanation does not cover both); the broader 19-gene glycolysis panel is not distinguishable from chance in the progenitor library. Lactate, ECAR and LDH activity remain unmeasured in any human neural WWOX system. Transcript is not flux; the falsifying experiment above is unchanged.
- **Not medical advice.**
- **CORRECTION 2026-10-29 (`BATCH_20261019_026` addendum, `CC-20261029-INTEGRATOR-IT5-BATCH2-01`; dated addendum, nothing above is edited).** **D1, gene list:** the five-gene list (HK2, SLC2A1, SLC2A3, SLC16A3, LDHA) in the update of 2026-10-29 above is the organoid's driver set and must not be read as scored in both systems: the progenitor library was scored on the 10-gene HIF-type set (8 of 10 measurable; SLC16A3 is absent from its gene table), where LDHA and the set mean are higher, and that result is marked sensitivity-unstable at n=1. 'Higher in both' therefore applies to LDHA and to the sign of the HIF-type set, not to the five named genes in each system.
- 🔵 **UPDATE 2026-10-29 (`BATCH_20261019_027`, `CC-20261029-INTEGRATOR-IT6-REGISTRIES-01`; IT6 P4; EXPLORATORY; COMPUTATIONAL_RESULT; Status `open` and the potency statements are not edited).** 'LDHA and the HIF-type glycolysis set are higher in both human neural systems' is not extended to the mouse: in P17 mouse brain with Wwox deletion the 10-gene lactate set is -0.09 and -0.19 and the 19-gene panel -0.07 and -0.09 in the two cell-targeted hippocampal contrasts, nothing outside the null there (the germline-null contrast, -0.18 and -0.21, is the one exposed to the wild-type against Cre-line control difference, and only the 19-gene panel leaves its null there). The human statement stays set-dependent and two-system; this is not a refutation (different species, tissue and composition). Lactate, ECAR and LDH activity remain unmeasured in any WWOX neural system. Transcript is not flux; the falsifying experiment above is unchanged.
- 🔵 **NOTE 2026-10-30 (`BATCH_20261019_030`, `CC-20261030-INTEGRATOR-IT8-BATCH-01`; IT8 P3 pharmacological qualification; EXPLORATORY; NOT WWOX EVIDENCE; non-canonical note; the Status, the absence of a ranking line and the reopening condition are unchanged; no claim is promoted and no support is added)** Whether stiripentol reaches an inhibitory LDH level is now answered WITHOUT enzyme-level support (not proven absent) and is no longer asked of this compound: no fitted LDH potency is held for the racemate; the one document that reports a number gives 7.0 percent inhibition at 2 millimolar (cell-free) and an independent recombinant human LDHA assay about 10 percent at 0.5 millimolar, i.e. an IC50 of millimolar order or higher; the 42 to 500 micromolar range is withdrawn as an exposure target. A contrary cell-level signal (a mouse hepatocyte oxalate readout in a glycolate-oxidase/LDHA series) is weighed: not human, not neural, not an enzyme potency, mechanism not established, so it does not establish LDH engagement. Stiripentol stays only as a complex I and GABA-A comparator; the compound arm of the lactate/LDH need becomes a nanomolar human LDHA inhibitor whose selectivity over LDHB is to be established per compound (the best characterised one was LDHA-preferring or dual, about 17 fold in one document). Source: `drug_repurposing/pharmacological_qualification_it8_p3_20261029/README.md` (database and label values; primary papers largely unread; a database measure is not proof of functional benefit). Association is not modulation is not rescue. Not medical advice; no dose.
- 🔵 **NOTE 2026-10-30 (`BATCH_20261019_031`, `CC-20261030-INTEGRATOR-IT9-BATCH-01`; EXPLORATORY; NOT WWOX EVIDENCE; non-canonical note; Status, ranking and reopening condition unchanged; no claim promoted and no support added)** IT9 P4a (`drug_repurposing/qualification_it9_p4a_20261030/README.md`) restates the IT8 wording on complete counts. Stiripentol: all 88 ChEMBL rows of the racemate were read without a type filter (IT8 had left 2 unread); 8 concern LDH, four enzyme-level rows of one document (7.0 percent at 2 mM, relation '=') and four cell-level rows (relative oxalate output in mouse hepatocytes, a readout shared with glycolate oxidase), and none of the IC50, Ki, EC50 or Potency rows concerns LDH. The verified formulation is 'not sufficiently supported as an LDH-engagement probe' (no enzyme-level support; a cell-level signal that does not establish LDH engagement), not 'has no LDH activity'. LDHA arm: 205 human LDHA molecules have an '=' value of 100 nM or less (1,428 of 1,428 LDHA rows read; IT8 had read 1,000); 116 of the 205 have no LDHB row in ChEMBL (selectivity UNKNOWN, neither selective nor non-selective); 89 have a same-document LDHA and LDHB pair, 74 of them under 10-fold on at least one pair, and only 2 are 30-fold or more on every pair. An LDHA agent for this lever therefore needs its own LDHB datum; availability for research use is not stated by any source consulted. Transcript is not flux; the falsifying experiment above is unchanged.

## Run 2026-10-29 — leads appended by the validated writer (discovery_lead.py)

### DL-MECH-174 — A six-gene glycolysis and lactate module built in two human WWOX-loss transcript systems does not transfer conclusively to the P47T mouse deposit, and a bounded network comparison found no added value for a signed network or for four duplicate HIF1A edges labelled 'WWOX-enriched' in IT7 (EXPLORATORY, COMPUTATIONAL_RESULT; the signature route is not detected, not excluded)

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-29 · integrator, mandate IT7 registries step; drug_repurposing/network_comparison_it7_p3_20261029/README.md (pre-registered, deviations declared) and the independent verifier report locator_audits/2026-10-29_it7_p3_verifier.md (numbers reproduced, no defect changing a verdict); module and signs from drug_repurposing/subnetwork_it7_p1_20261029; GSE215425 (P47T knock-in, 5 against 5 animals). Appended by `discovery_lead.py`.
- **Causal statement:** COMPUTATIONAL_RESULT, exploratory, transcript level, no receipt-backed paper reading behind it. (1) Transfer of the module (SLC2A1, HK2, LDHA, LDHB, BNIP3 up; PDK1 down in the human WWOX-loss build systems) to the independent P47T deposit (the module was chosen with the mouse P17 deposit already seen as discordant for LDHA and LDHB, and the neuron library agreed on only 2 of 6 genes, so the human side is a two-system observation): hippocampus contrast +0.329 (positive = WWOX-loss-like), inside the decile-matched null band (95th percentile about 0.39 on the producer's and on the verifier's draw), exact one-sided p = 0.060 over 252 assignments, 5 of 6 genes in the build direction (LDHB against, -0.10); other regions leaned the same way without reaching the registered threshold. The pre-registered verdict is INCONCLUSIVE; the module is not shown to be a reproducible WWOX-loss feature. (2) Method comparison on 256 compound families that have a strict neural signature in both a progenitor-like and a neuron-like LINCS context (a stated subset of the catalogue, not a screen): a signed external-only network (NET) and a network with four curated HIF1A edges added (labelled 'WWOX-enriched' in IT7; a misnomer, see the correction below: all four edges were already in the external network) gave no detectable gain over an unsigned overlap reference (NET rho 0.047; enriched minus external-only -0.0015, 90 percent interval -0.004 to +0.0002), so NO ADDED VALUE for the network (minimum detectable effect about rho 0.157 at 256 families; NET-EXT, upper bound 0.15, is the better-supported negative) and for the four-edge condition (a paired difference, -0.0015 with a 90 percent interval of -0.004 to +0.0002, four HIF1A edges only; the 0.157 does not apply to it). The transcriptional-signature route (the six-gene opposition score read across neural contexts) reached rho 0.143 against the registered 0.15 (90 percent interval 0.039 to 0.243, under its own random-readout null): effect NOT DETECTED, NOT EXCLUDED; it is not evidence that the signature route does not work. The compound results are module opposition in wild-type neural cells and carry no demonstrated WWOX-loss relevance, exposure or efficacy.
- **Falsifying experiment / counter:** Reopen the module-transfer question with a replicated WWOX-deficient human neural contrast that carries a matched protein or activity readout (or a larger P47T-type cohort). Reopen the compound-ranking comparison with a compound-response measurement in a WWOX-deficient human neural system with biological replication, potency taken from the ChEMBL activity endpoint, LINCS phase II (GSE70138) signatures, or a module larger than six genes. A concordant, replicated module in such a system with a matched readout would support using it as a readout; a discordant one (for example LDHB or PDK1 against the build direction again) would remove it.
- **Transfer limit to WWOX:** Transcript level only; one partial-loss missense knock-in with 5 against 5 animals, regions not independent; five of the six readout genes are inferred, not measured, in the LINCS platform; the universe is 256 compound families, one concentration and mostly one time point, wild-type cells, no exposure for any compound; the build systems are n=1 per arm in one of the two. No hypothesis status, ranking or support changes; association is not modulation is not rescue. Not medical advice; no dose.
- **CORRECTION 2026-10-30 (`BATCH_20261019_030`, `CC-20261030-INTEGRATOR-IT8-BATCH-01`; IT8 P4 and its independent verifier report; dated addendum, the results, criteria, Status and falsifier above are not edited).** The IT7 condition labelled 'WWOX-enriched' added four HIF1A edges (to HK2, SLC2A1, LDHA and PDK1), all four already present in the external network with the same sign: it added 0 edges, 0 nodes and 0 signs, duplicated four existing edges (parallel edges; HIF1A out-degree 306 to 310) and moved no family score by more than 1.4e-5. 'No added value' for that condition therefore says nothing about WWOX knowledge and is not a test of it; the label is a misnomer, and 'WWOX-enriched' in this record, in `HYP-20260709-05` and in `HYP-20261026-11` reads 'four duplicate HIF1A edges'. None of the 211 WWOX inputs classified could change the network input without exposing held-out truth; that is a property of the method's input grammar (signed gene-to-gene edges, compound-target actions, a fixed readout), not a finding about the WWOX record. A new network comparison is not justified by the inputs now held (reopening condition: P4 README, section 7). Sources: `drug_repurposing/wwox_marginal_value_it8_p4_20261029/README.md`, `locator_audits/2026-10-30_it8_p4_verifier.md`.
- **Not medical advice.**
- 🔵 **NOTE 2026-10-30 (`BATCH_20261019_031`, `CC-20261030-INTEGRATOR-IT9-BATCH-01`; EXPLORATORY; NOT WWOX EVIDENCE; non-canonical note; Status, ranking and reopening condition unchanged; no claim promoted and no support added)** the six IT7 readout genes (SLC2A1, HK2, LDHA, LDHB and BNIP3 higher, PDK1 lower) are now usable seeds of IT9 P1 question Q2 under the guard tag IT7_READOUT6: no candidate seeded from them may be scored by signature reversal of that readout. IT9 P4 qualification of the Q2 proposals of the seed-based engine (`drug_repurposing/qualification_it9_p4b_a_20261030`, `qualification_it9_p4c_e_20261030`): balsalazide DROP (the PPARG credit belongs to the metabolite and the cited activation is at 30 mM), ramelteon DROP (the chain comes from a coupling assay, an overexpression result in glioma stem-like cells and a skin transcriptome), ceperognastat DROP (the only edge is an O-GlcNAc record on a glycolytic enzyme applied to a transcript seed), roxadustat DROP (the proposal moves in the disease direction by construction and the FOXO3 to SLC2A1 record states repression), belzutifan INCONCLUSIVE (a go/no-go measurement of HIF-2alpha protein in WWOX-deficient neural cells is defined), PX-478 KEEP-AS-PROPOSAL as an experiment about the HIF1A axis (direct WWOX support for the axis exists in non-neural cells; the compound has no ChEMBL activity rows and an adult intravenous phase 1 only), dichloroacetate and AR-12 REFERENCE-ONLY. These are statements about proposal chains and compound-to-target steps ('insufficient support'), never 'inactive', and no compound-response measurement exists in a WWOX system. The 'no added value' of the IT7 network comparison above is unchanged.

## Run 2026-10-30 — leads appended by the validated writer (discovery_lead.py)

### DL-MECH-175 — The sign of a mitochondrial-origin integrated stress response depends on the lesion: AFG3L2 evidence points to protective, PARS2 evidence to harmful, and neither fixes a prior for WWOX (EXPLORATORY, OTHER_DISEASE_PRECEDENT)

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-30 · integrator, IT8 batch path; drug_repurposing/advance_it8_p5_20261029 (loop READMEs, partial full-text readings, receipts recorded in the ledger) and its independent verifier report locator_audits/2026-10-30_it8_p5_verifier.md. NOT WWOX EVIDENCE. Appended by `discovery_lead.py`.
- **Causal statement:** INFERENZA from two partial full-text readings of other-disease precedents, not WWOX evidence. In an AFG3L2 spastic-ataxia model (mouse and patient fibroblasts) the ISR behaves as protective: silencing the HRI/DELE1 arm worsens fibroblast growth and a drug of disputed target (reported to act on the GADD34 phosphatase; that target is disputed in an abstract-level source) raises phospho-eIF2a and improves cell survival. In a PARS2 fly seizure model, already carried in the E01 card, kinase or ATF4 knock-down is reported as beneficial. The two precedents differ in species, endpoint, readout and manipulation, so they are not a controlled contrast; together they give no basis for assuming the sign of a WWOX ISR from the words 'mitochondrial lesion', and an attenuation-only framing of the ISR lever is incomplete. No kinase has been identified in any WWOX system, and the AFG3L2 kinase evidence is a fibroblast siRNA result that does not exclude GCN2 or PERK in brain.
- **Falsifying experiment / counter:** In a WWOX-null versus isogenic corrected human neural pair at matched maturity, assign the kinase by genetics and read an endpoint after loss and after potentiation of the ISR; the lesion-dependence reading is refuted for WWOX if both manipulations move the endpoint in one direction in the WWOX-null line and the corrected line shows no such change, or if the ISR is not raised beyond activity (see the activity-control lead).
- **Transfer limit to WWOX:** Two other-disease models (a lethal ataxia mouse whose spectrum includes myoclonic epilepsy; a fly seizure model); fibroblast siRNA for the kinase evidence; no WWOX system. Not medical advice. No dose, route or schedule. Transfer to WWOX is UNVERIFIED.
- `DL-MECH-173`
- `HYP-20261026-10`
- **Not medical advice.**

### DL-MECH-176 — ATF4 protein and phospho-eIF2a rise within minutes of mGluR activation in neurons without a change in ATF4 mRNA, so a raised ATF4 protein in a hyperexcitable WWOX system needs an activity-silencing control (EXPLORATORY, OTHER_DISEASE_PRECEDENT)

- **Tag:** INFERENZA
- **Status:** open
- **Created:** 2026-10-30 · integrator, IT8 batch path; drug_repurposing/advance_it8_p5_20261029 (loop READMEs, partial full-text readings, receipts recorded in the ledger) and its independent verifier report locator_audits/2026-10-30_it8_p5_verifier.md. NOT WWOX EVIDENCE. Appended by `discovery_lead.py`.
- **Causal statement:** DATO from one partial full-text reading of a neuronal study (not WWOX): mGluR agonism raises ATF4 protein and phospho-eIF2a in neurons within minutes without a change in ATF4 mRNA. INFERENZA: ATF4 mRNA therefore cannot report ATF4 protein in neurons in either direction (ATF4-target transcripts remain an indirect readout); and because hyperexcitability is the most concordant WWOX quantity (higher in every system that measured it), a raised ATF4 protein or phospho-eIF2a in a WWOX-deficient hyperexcitable network is ambiguous between proteostatic stress and activity. That network activity itself drives the rise is a hypothesis: the source uses an agonist and has no silencing, firing or release manipulation, and it shows the effect for Atf4 only, not for canonical ISR targets.
- **Falsifying experiment / counter:** Read ATF4 protein and phospho-eIF2a in isogenic WWOX-null and corrected neural lines with and without activity silencing (tetrodotoxin; an mGluR5 antagonist as a second arm), sampled around the first hyperexcitability; the confound is removed as a concern if silencing does not change the readout, and the stress reading is supported only by a genotype x silencing interaction.
- **Transfer limit to WWOX:** One neuronal study with an agonist stimulus; time scale of minutes; no WWOX system; no canonical ISR target tested. Not medical advice. No dose, route or schedule. Transfer to WWOX is UNVERIFIED.
- `DL-MECH-173`
- `HYP-20261026-10`
- **Not medical advice.**

### DL-MECH-177 — Post-onset restoration of circuit and behaviour endpoints is shown for Shank3 (same gene, within-animal) and Meis2 (a different gene, bypass) but not for Csnk2b, which supports an endpoint-class hypothesis for WWOX, not a finding (EXPLORATORY, OTHER_DISEASE_PRECEDENT)

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-30 · integrator, IT8 batch path; drug_repurposing/advance_it8_p5_20261029 (loop READMEs, partial full-text readings, receipts recorded in the ledger) and its independent verifier report locator_audits/2026-10-30_it8_p5_verifier.md. NOT WWOX EVIDENCE. Appended by `discovery_lead.py`.
- **Causal statement:** DATO from three partial full-text readings of other-disease mouse models, none WWOX evidence. Shank3: re-expression in adult mice after a lifelong deficit restores sociability and social encoding, with within-animal tracking (heterozygous, males only, one circuit). Meis2: over-expression of a different gene in adult Cntnap2-null mice moves circuit and cognitive endpoints toward wild type (a bypass that also changes wild-type cells; comparator is control-virus null, not a same-animal baseline), and a seizure result that is suppression after treatment before the stated typical onset age, so reversal and prevention are not separable. Csnk2b: treated at P3 only, and its authors say efficacy after symptoms remains to be investigated. IPOTESI: against the WWOX record (every mouse gene-addition endpoint prevention or early window; one organoid post-onset functional add-back that did not correct radial-glia abnormalities) these leads support an endpoint-class hypothesis, that circuit-level function is recoverable after onset while prenatal progenitor composition is not, which WWOX can test in organoids and in a slower-onset allele. The progenitor half of the hypothesis is not supported by the leads. They do not show that WWOX restoration works after onset.
- **Falsifying experiment / counter:** Post-onset add-back in WWOX-null organoids with a same-organoid baseline, a vector control, persistence and a variant-class contrast; or restoration after an EEG-defined onset in a slower-onset allele. The hypothesis is refuted for WWOX if a circuit endpoint does not recover after onset while the same add-back before onset prevents it.
- **Transfer limit to WWOX:** Three other-disease models differing from WWOX in lesion (haploinsufficiency or viable null versus a null lethal by about P15, or a missense), mechanism (bypass versus replacement) and endpoint; sociability and ECoG are not WWOX-DEE endpoints. Not medical advice. No dose, route or schedule. Transfer to WWOX is UNVERIFIED.
- `DL-MECH-173`
- **Not medical advice.**

### DL-REPO-005 — IT9 P1 question set: seven questions and 131 seed rows of WWOX observations are now the input of candidate generation, and the six IT7 readout genes are seeds under an evaluation guard (EXPLORATORY, COMPUTATIONAL_RESULT, research material)

- **Tag:** DATO + INFERENZA
- **Status:** open
- **Created:** 2026-10-30 · integrator, IT9 batch path, `BATCH_20261019_031`, `CC-20261030-INTEGRATOR-IT9-BATCH-01`; drug_repurposing/generation_it9_p1_20261030 (README, questions.tsv, seeds.tsv, guards.tsv, CHANGES.md) and its independent verifier report locator_audits/2026-10-30_it9_p1_verifier.md. A pointer to research material, not a claim; the observations are carried from the needs table and earlier cycles, not newly read. Appended by `discovery_lead.py`.
- **Causal statement:** DATO: the IT9 P1 package selects, question first, the qualified WWOX observations that may seed candidate generation. Seven questions are retained (Q1 residual function and protein fate of the missense and splice alleles; Q2 glycolysis, lactate and the HIF1A-PDK-PDH axis; Q3 integrated stress response and proteostasis-adjacent sets; Q4 excitation-inhibition state, circuit state only; Q5 myelination and glial state; Q6 MYC and radial-glia state, secondary; Q7 GSK3B de-repression by phospho, secondary), six candidate questions are dropped with their rows kept (Wnt bulk readouts, mTOR and autophagy, chloride and GABA polarity, read-through and NMD, systemic glycaemia, redox). The table has 131 seed rows (65 usable for generation, 26 reserved for evaluation as intervention responses or held-out endpoints, 35 unusable with a reason class, 5 named gaps) over 108 items considered (90 needs observations as the primary denominator); 48 gene symbols were checked against the live HGNC service. The vocabulary gains one direction value, 'unchanged' (an observed no-change), which the generation engine must treat as non-directional, not as 'uncertain'. The six genes of the IT7 readout (SLC2A1, HK2, LDHA, LDHB and BNIP3 higher, PDK1 lower) are now usable Q2 seeds carrying the guard tag IT7_READOUT6, so no candidate seeded from them may be scored by signature reversal of that readout; the ISR rows carry ISR_SIGN_UNRESOLVED and the endpoint-magnitude rows HELD_OUT_ENDPOINT. INFERENZA: the verifier's repairs (v1 to v2) matter more than the table's size: two cytokine rows contradicted the primary paper, the PDK row misstated its source, and an asymmetric confound standard was equalised (a transcript row from the four-against-two organoid contrast is usable only if a second independent system agrees in sign or the row is at protein or function level). Seed counts depend on how a statement is split into rows; the needs observations are the denominator.
- **Falsifying experiment / counter:** The selection is wrong for any row that a re-derivation from its locator contradicts; the verifier found such cases in v1 (repaired in v2) and a further sample would be expected to find some. The usable/reserved/unusable split is a judgment table: it is overturned for a question if a verifier shows that a usable row leaks a held-out endpoint or that a dropped question has a measurement in a WWOX-deficient neural system that the package missed (the reopening conditions are listed per dropped question in the package README).
- **Transfer limit to WWOX:** A selection of observations is not a finding about WWOX biology and carries no efficacy statement. Rows are mouse, rat, fly, human organoid and fibroblast measurements, mapped to human symbols by ortholog link, never pooled across systems; the reference genotype is a WWOX-DEE genotype class and no individual-level record is used. Not medical advice; no dose.
- `DL-MECH-174`
- `DL-MECH-173`
- **Not medical advice.**

### DL-REPO-006 — IT9 P2 method note: WWOX-loss seeds enter a signed-propagation engine and move scores with exact attribution, and the provenance-repaired version types edges by record mode, resolves targets by identifier and flags prodrugs, with no truth to test against (EXPLORATORY, COMPUTATIONAL_RESULT, research material)

- **Tag:** DATO + INFERENZA
- **Status:** open
- **Created:** 2026-10-30 · integrator, IT9 batch path, `BATCH_20261019_031`, `CC-20261030-INTEGRATOR-IT9-BATCH-01`; drug_repurposing/generation_it9_p2_20261030 (README, PRE_REGISTRATION.md, v3/README.md, v3/PRE_REGISTRATION_V3.md). A method note, not a claim. Appended by `discovery_lead.py`.
- **Causal statement:** DATO: a simplest method that uses the IT9 P1 seeds to propose compounds runs: signed K-hop propagation (K = 3) of the seed vector over the IT7 external signed network (70,461 edges, 8,769 genes), scored against each compound family's signed target actions; seeds keep their level and direction, uncertain-direction seeds run as two conditional arms with an exact range, levels are never merged. The registered tests show that the seeds enter the score and move it with exact attribution (T1 and T5 pass in all ten v2 seed sets; in v3 two sets are degenerate, Q4 protein with one non-zero family and Q1 protein with all scores zero), that guard tags are read mechanically (T6), that results are seed-specific against random seeds in every set but pass the sign-shuffle criterion in 7 of 10 (it fails where all defined seeds share one sign, Q2 and Q4 expression, and by a hair on the decoy criterion in Q7), and that dichloroacetate in Q2 is recovered only through its own target. The v3 repair (provenance, written and registered before the run) types each network edge by record mode (transcriptional, post-translational, coupling), resolves compound targets by HGNC identifier instead of symbol (72 alias-collision rows dropped, the PDK1 and PDPK1 collision among them; complex members no longer inherit the sign of the whole complex), and flags 350 catalogue prodrug families whose targets are credited only as an uncertain active moiety: all seven registered provenance artefacts leave the seed-specific arms, six proposals that were not provenance failures stay under the registered two nulls, and one of those six (belzutifan) is lost under the stricter admissible-degree null added later. INFERENZA: the repaired lists are larger than the v2 lists because the nulls tightened, so a longer list is not a better list; seed-specific lists remain only where the seeds have transcriptional regulators in the network, and are empty for Q1, Q3, Q4 protein and Q7.
- **Falsifying experiment / counter:** The method note is refuted as a statement about the engine if a mutation test shows a seed or a guard that does not change the score it should (the registered mutation tests and T1, T5, T6 are the standing check), or if a qualification of the v3 seed-specific proposals finds provenance artefacts of the registered kinds at a rate the filters should have prevented; it makes no claim that any proposal helps, and nothing in it can be tested for benefit, because no compound-response measurement exists in a WWOX-deficient system.
- **Transfer limit to WWOX:** A context-free network built largely from curated and text-mined transcription-factor and signalling records in non-neural cells; one regulatory level; equal seed weights because P1 gives no magnitude; mouse and organoid seeds mapped by symbol; no tissue, potency, exposure or brain-reach information. A compatible action is a direction compatibility, never a predicted benefit. Not medical advice; no dose.
- `DL-MECH-174`
- **Not medical advice.**

### DL-REPO-007 — IT9 P3 funnel note: 'resolved to usable' is an intersection of 4,038 families and not a nested count, 12,560 of 40,268 families were examined, and two coding limits (a PDK1 alias and a missing molecular-glue action type) produce wrong proposals (EXPLORATORY, COMPUTATIONAL_RESULT, research material)

- **Tag:** DATO + INFERENZA
- **Status:** open
- **Created:** 2026-10-30 · integrator, IT9 batch path, `BATCH_20261019_031`, `CC-20261030-INTEGRATOR-IT9-BATCH-01`; drug_repurposing/exploration_it9_p3_20261030 (README, funnel.tsv, selected.tsv, excluded.tsv, selection_rules.md, p4b_work_order.tsv). A funnel note, not a claim. Appended by `discovery_lead.py`.
- **Causal statement:** DATO: of 40,268 catalogue families, 16,475 are identity-resolved, 13,379 are usable by the method and 12,560 (31.2 percent) were examined (usable, with a gene symbol and a target in the network graph). The P2 funnel line 'resolved 16,475, then usable 13,379' reads as nested and is not: only 4,038 families are both ChEMBL-resolved and usable, and 9,341 usable families are DGIdb-only; 26,889 records have no usable signed action and 28,776 no structure key (UNKNOWN, not inactive). That datum changed the identity rule from 'no ChEMBL identifier means out' to identity routes, and 221 of the 606 seed-specific parent compounds remain unresolved and are excluded for identity only. The consolidation collapses 778 seed-specific families to 606 parents, takes 20 to deepening (15 proposals, 5 references; two of the 15 are artefact controls) and spans thirteen target classes, with antiseizure and NMDAR compounds at 10 percent against a pre-written cap of 25 percent; 316 of 606 parents (52 percent) reach their seed through a hub target, reported as a flag and a tie-break and not as an exclusion. Two coding limits were found by reading: 'PDK1' is an alias of PDPK1, so a PDPK1 inhibitor appeared in the Q2 direct-search arm as if it acted on the PDH kinase (it does not), and the catalogue has no 'molecular glue' action type, so cereblon modulators are coded as inhibitors of a ligase and receive a wrong MYC sign. INFERENZA: a funnel count is not a scientific result, and a count of sources or of families examined says how much of the catalogue the method could see, not how much was ruled out.
- **Falsifying experiment / counter:** The funnel statement is refuted if a recount from the catalogue cache gives a different intersection (the numbers are reproducible with the scripts in the package); the two coding limits are removed, not refuted, when the catalogue codes a molecular-glue action type and resolves targets by identifier (the second was done in the v3 repair of IT9 P2).
- **Transfer limit to WWOX:** The funnel describes a drug catalogue, not WWOX biology. Feasibility judgments in the package are the scientist's general knowledge unless they cite a database field, and identity of 234 parents is name-exact only. Not medical advice; no dose.
- `DL-MECH-174`
- **Not medical advice.**

### DL-REPO-008 — IT9 P4 cross-cutting lesson: generated proposals fail in five ways that a mode or identity filter does not all see, and the Q6 MYC seed is weak for direction only (EXPLORATORY, COMPUTATIONAL_RESULT, research material)

- **Tag:** DATO + INFERENZA
- **Status:** open
- **Created:** 2026-10-30 · integrator, IT9 batch path, `BATCH_20261019_031`, `CC-20261030-INTEGRATOR-IT9-BATCH-01`; drug_repurposing/qualification_it9_p4a_20261030, qualification_it9_p4b_a_20261030, qualification_it9_p4b_b_20261030, qualification_it9_p4b_c_20261030, qualification_it9_p4c_d_20261030, qualification_it9_p4c_e_20261030 (READMEs, per-candidate records, edge-provenance tables). Qualification outcomes are abstract-level and database-level unless a README states a partial full-text reading; no outcome is a finding that a compound is inactive. Appended by `discovery_lead.py`.
- **Causal statement:** DATO: 32 qualification decisions on 31 distinct compounds (JTE-151 was qualified twice) from rounds P4b-a, P4b-b, P4b-c, P4c-d and P4c-e: DROP 16, KEEP-AS-PROPOSAL 4, INCONCLUSIVE 5, REFERENCE-ONLY 7. KEEP-AS-PROPOSAL means an experiment about a mechanism, not a treatment: belnacasan (gated, low priority), apabetalone (conditional, class evidence in microglia), PX-478 (the HIF1A axis has direct support in non-neural WWOX cells; the compound has no ChEMBL activity rows) and sulfopin (after a MYC-specific lever). INCONCLUSIVE: belzutifan, JTE-151 (twice), infigratinib, gamcemetinib. DROP: balsalazide, ramelteon, ceperognastat, fosfestrol, implitapide, curcumin, harmine, pomalidomide, defosbarasertib, pinometostat, dimethyl fumarate, ceralasertib, roxadustat, nirogacestat, STM2457, D4476. REFERENCE-ONLY: AR-12, dichloroacetate, felbamate, memantine, sirolimus and the two artefact controls (lenalidomide, AT9283). INFERENZA: the proposals failed in five ways, and the first three are the ones the provenance filters of IT9 P2 v3 were built to remove, which they did for the registered cases: (1) record-mode mismatch, a protein-activity, cleavage or coupling record applied to a transcript seed (ceperognastat, ramelteon, belnacasan); (2) a symbol that is not an identity, or credit given to a complex member (AR-12 and PDK1, implitapide and P4HB, pomalidomide and CUL4A); (3) a target that belongs to the active moiety and not to the prodrug (balsalazide, fosfestrol). Two further types are not visible to those filters: (4) edges that rest on cancer or transformed cell lines or on a review alone (family-level credit in the gamma-secretase and FOXO6 chains, SIGNOR HIF records citing one review, the dimethyl fumarate chain joining two ligases through shared complex members), and (5) a sign contradiction in the cited paper or a level mismatch with the seed (FOXO3 repressing SLC2A1 where the network says activating; EGLN2 to FOXO3 and METTL3 to USP13 are protein or mRNA stability records; PIN1 to MYC is labelled transcriptional while its papers concern protein stability). Local data can also contradict an edge sign (FOXO6 lower with MYC higher in the knockout organoid). The seed itself was assessed for Q6: MYC higher in WWOX-deficient radial glia is supported at transcript and protein level in several organoid systems, but valence is not established, the one causal test used a multi-kinase inhibitor, the single-cell contrast has one library per genotype and the paper is single-laboratory, so the Q6 MYC seed is WEAK-DIRECTION-ONLY for candidate generation and the next experiment is at the seed (a MYC-specific graded lever), not at a compound.
- **Falsifying experiment / counter:** The five-type reading is refuted for a type if a further qualification round finds no proposal failing that way, or if a primary-paper reading of the edge behind a KEEP-AS-PROPOSAL item contradicts it (each KEEP rests on a stated edge reading and a stated missing datum); the WEAK-DIRECTION-ONLY verdict is revised if MYC valence is established in a within-cell-type contrast with replicated libraries or by a MYC-specific lever that moves a functional endpoint.
- **Transfer limit to WWOX:** Thirty-one compounds chosen by registered selection rules from the seed-specific lists are not a sample of the proposal space, and a count of failure types in them is not a rate; no WWOX-system compound-response measurement exists for any of them and none was sought at the bench; most literature claims are abstract-level. The outcomes are statements about proposal chains and compound-to-target steps, never about activity in a WWOX system. Not medical advice; no dose, route or schedule.
- `DL-MECH-174`
- `HYP-20261025-09`
- `DL-MECH-072`
- **Not medical advice.**

### DL-MECH-178 — HIF axis in the WWOX-deficient glycolytic shift: a mechanism experiment, not a treatment; step 0 is the missing measurement of HIF-1 alpha and HIF-2 alpha protein by compartment and oxygen condition in WWOX-deficient versus corrected neural cells

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-10-30 · orchestrator, task ORCH-ROADMAP-IT9-20261030; disease-models/wwox/research/drug_repurposing/case_it9_p6_hif_axis_20261030/ (README, premises.tsv, verifier locator_audits/2026-10-31_it9_p6_verifier.md); the case chain: non-neural WWOX-null cells with higher nuclear HIF-1 alpha (receipt FTR-20260814-25012504-01), a human KO organoid with higher EPAS1, HK2 and SLC2A1 transcripts (4 vs 2 libraries, descriptive), a signed-propagation proposal (IT9 P2 v3, Q2 opposes arm) and its qualification (IT9 P4b-a, P4c-e). Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/orchestrator/lead_it9_hif_axis.json`.
- **Causal statement:** IPOTESI: the raised glycolytic transcripts in WWOX-deficient neural systems may be HIF-dependent, which would make the HIF axis, not a single enzyme, the lever that the earlier LDH and PDK cards approach from below; the direct evidence for HIF protein is non-neural only, a human fibroblast line shows lower cytoplasmic HIF-1 alpha in two of four conditions with the nuclear fraction unchanged, and no source read measures HIF protein in WWOX-deficient neural cells, so step 0 is a measurement before any lever.
- **Falsifying experiment / counter:** HIF-1 alpha and HIF-2 alpha protein, nuclear and cytoplasmic, in normoxia and hypoxia, not higher in WWOX-deficient neural cells than in corrected cells; or knockdown of HIF1A or EPAS1 moving lactate, acidification and glucose uptake not at all; the six IT7 readout genes and the ten-gene glycolysis set cannot decide (guard IT7_READOUT6)
- **Transfer limit to WWOX:** a mechanism experiment in a cell system; no efficacy, dose or route statement; the only compound named as a lever (PX-478) has no activity annotation in ChEMBL, a nitrogen-mustard alert and adult intravenous phase 1 data only; the prolyl-hydroxylase inhibitor arm is a direction control that raises HIF and lists seizures on its label; belzutifan stays inconclusive because HIF-2 alpha protein in WWOX-deficient neural cells was never measured. Not medical advice.
- **Not medical advice.**

## Run 2026-11-08 — leads appended by the validated writer (discovery_lead.py)

### DL-MECH-179 — MYC level versus MYC occupancy at early-neuron genes across the knockout, SCAR12-class and corrected organoid lines: a readout that separates a MYC driver from a disengaged MYC level (cross-line contrast, no compound)

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-11-08 · harness-engineering (plan), DREAM-2 pass 2026-11-08; disease-models/wwox/research/dream2_20261108/ (README); built from rows already in disease-models/wwox/research/drug_repurposing/nb1_myc_20261107/output/evidence.tsv: E03 (SCAR12-class line, MYC-positive fraction up with a wild-type-like radial-glia fraction), E80 (MYC ChIP-seq in knockout neural stem cells: binding at early-postmitotic-neuron gene promoters lost while MYC protein is high; independent auditor's reading of one figure, not receipted) and E06 (POU5F1 as prominent as MYC); PMID 42397075 (complete read FTR-20260810-42397075-04 for the paper, rows E80-E83 not read by the producer). Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/plan/lead_dream2_myc.json`.
- **Causal statement:** IPOTESI: investigation INV-17 asks whether the MYC rise is a driver, a marker or a consequence; the three rows above add a fourth reading, that the MYC level is high but disengaged at neuronal targets, in which case the composition phenotype should track MYC occupancy at early-neuron genes and not MYC level, and the SCAR12-class line (MYC up, composition wild-type-like) should keep that occupancy while the knockout loses it; the combination across lines is new, each row was already in the module and the occupancy datum exists for the knockout only.
- **Falsifying experiment / counter:** MYC occupancy at early-neuron gene promoters equally lost in the SCAR12-class line, or retained in knockout cells when sorted for the same cell-cycle stratum and MYC protein level; or occupancy lost in the knockout and equally reduced in a MYC-high wild-type progenitor control (then loss follows progenitor state, not WWOX); or no occupancy difference once library depth and peak calling are matched.
- **Transfer limit to WWOX:** one study (PMID 42397075), human organoid-derived neural stem cells for the ChIP; the occupancy datum is an auditor's visual reading of one figure with supplements not held, not a receipt; the SCAR12-class occupancy is not stated in the sources read, so the contrast is a proposal, not an observation; loss of binding can follow a closed chromatin state rather than precede it; no direction is carried to a compound, no lever follows from it, and nothing here changes INV-17, the MYC need or its direction (uncertain). Not medical advice.
- **Not medical advice.**

### DL-MECH-180 — One measurement set in the existing Wwox-null / neuronal-rescue mouse cohort that separates an endocrine IGF-1 deficit from growth failure secondary to seizures, feeding or metabolic derangement, and from a tissue-autonomous effect: serum IGF-1 and GH read against weight-matched controls

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-11-08 · harness-engineering (plan), DREAM-3 pilot 2026-11-08; disease-models/wwox/research/dream3_20261108/ (README); rows already in the repository: the lde/lde growth premise and its unfired revival trigger (c) (dismissal_ledger_current.md, entry on the GH premise, PMID 17803050 'not significant' GH difference); PMID 34747138 dossier (hypoglycaemia and growth failure rescued by neuronal AAV; IGF-1 not stated; tissue of origin ambiguous); analysis/DISCOVERY_TRACE_metabolic_gating_20260922.md (hypoglycaemia is one limb of a multi-system derangement; lde/lde uremic without hypoglycaemia); a muscle-specific deletion with a cell-autonomous glucose phenotype cited in the PMID 34747138 Discussion. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/plan/lead_dream3_igf.json`.
- **Causal statement:** IPOTESI: the growth failure of two WWOX-deficient models (lde/lde rat; Wwox-null mouse) has been explained by glucose, by GH and by neuronal loss in separate notes, and no source in the repository measures the IGF axis in either; low IGF-1 would fit an endocrine deficit, a consequence of malnutrition or seizures, or a cell-autonomous skeletal or muscle effect, and the three are separated by the same readout only if serum IGF-1 and GH are measured together in animals matched for body weight and feeding: low IGF-1 with high GH points to GH resistance (consequence), low IGF-1 with low GH to a pituitary or hypothalamic origin, normal IGF-1 with small size to a local effect; the combination of these rows around one unmeasured axis is new in the repository.
- **Falsifying experiment / counter:** Serum IGF-1 and GH within the wild-type range in untreated Wwox-null pups at a stage when growth is already reduced, with body weight, feeding and fed glucose recorded (no endocrine arm to separate); or IGF-1 low in null pups and equally low in wild-type pups made small by restricted feeding or seizure burden, so that the axis follows size and not genotype.
- **Transfer limit to WWOX:** the repository holds no IGF-axis measurement in any WWOX-deficient animal; the lde/lde GH result is a small-sample non-significant difference, not a normal value; PMID 34747138 glucose is a single tail-prick reading with unstated fed state and the rescue covers glucose, seizures, feeding and growth together, so it does not say which one the neurons act on; the human GWAS lists naming IGF1 or IGFBP7 beside WWOX (PMID 22479346, PMID 28763065) are separate loci in one sentence and carry no WWOX-IGF link; an IGF-1 and microglia result in a myelination model (another package) is a different context and is not used here as support; a mouse and a rat model are not the human genotype class; no direction is carried to a compound and nothing here changes a need, a card or the ranking. Not medical advice.
- **Not medical advice.**

### DL-MECH-181 — Composition-graded versus allele-general signatures across axes in WWOX-deficient human organoids: within-radial-glia contrasts across knockout, SCAR12-class and WOREE-class lines separate a signature that scales with the progenitor fraction from one that does not

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-11-08 · harness-engineering (plan), DREAM-4 pass 2026-11-08; disease-models/wwox/research/dream4_20261108/ (README, needs_human_neural_systems.tsv); needs.json human-neural observations of ISR, PDH, lactate, mitochondrial, inhibitory, GABA-chloride, Wnt, mTOR, glia and NRF2 needs (week-15 bulk organoid, GSE156243, WiBR3 hESC knockout, 4 v 2 libraries); gse156243/independent_reanalysis_wnt_vs_maturation_20261025.md (composition scores collinear with genotype, cannot separate); PMID 42397075 original text and Figure 1 (main knockout is the iPSC line JH-iPS11, patient lines WOREE and SCAR12, SOX2-positive share at week 7 graded WT < patient lines < knockout, severity gradient stated in the text; MYC-positive share of SOX2-positive cells raised about equally in knockout and both patient lines per needs.json, week 16); census_reconciliation_it7_20261029.md C8 (E-MTAB-14792: preprint methods, one library per condition). Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/plan/lead_dream4_composition.json`.
- **Causal statement:** IPOTESI: the human-neural sign of at least ten needs rests on one week-15 bulk deposit of a WiBR3 hESC knockout whose composition differs from wild type and cannot be separated from genotype by adjustment (2 wild-type libraries); the 2026 single-cell study uses a different background (JH-iPS11) and adds patient-derived lines whose progenitor fraction is intermediate; a signature that is composition-driven should scale with that fraction (knockout greater than patient lines greater than wild type) and shrink within radial glia, while a cell-autonomous or allele-general change should be present within radial glia at similar size in all three mutant lines, as the MYC-positive share is; the repository has this contrast stated for MYC and for Wnt only, and carries the line identity in none of the needs; composition-driven, cell-autonomous and regional-identity drift (non-cortical shift in the bulk reanalysis) remain concurrent readings, and the first and third would turn several 'pathway' needs into one phenomenon seen through different gene sets, which is a hypothesis, not an observation.
- **Falsifying experiment / counter:** Within radial glia of E-MTAB-14792 (once accessible), the gene sets of the ISR, glycolysis, OXPHOS, Wnt, NRF2 and GABA-marker needs show the same direction and similar size in the knockout, SCAR12-class and WOREE-class lines as in the pseudobulk, with no grading by progenitor fraction (cell-autonomous reading survives); or the pseudobulk effect is absent in the patient lines while the progenitor fraction is raised (then the signature is knockout-specific, not composition-graded); or the single-cell lines carry no replicate and the contrast reduces to concordance of direction only, in which case no reading is resolved.
- **Transfer limit to WWOX:** the bulk deposit and the single-cell deposit are different genetic backgrounds (WiBR3 hESC versus JH-iPS11 iPSC), so a within-cell-type result in the second replicates or fails to replicate a signature, it does not adjust the first; the week-7 progenitor fractions are hand readings of one figure; the single-cell study has one library per condition in its preprint methods (published methods not read for this); E-MTAB-14792 answers HTTP 403 and the release request is an unsent draft for the operator; transcript level only, no protein or activity; organoids are immature tissue by construction; no direction is carried to a compound and nothing here changes a need, a card or the ranking. Not medical advice.
- **Not medical advice.**

### DL-MECH-182 — A guanidine-hydrazone compound class (Sephin1, guanabenz) as a possible second class of ifenprodil-site GluN2B modulators: a second, ISR-independent action that is established in neurons and a subunit action that is not

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-10 · SCI (ADV-614); disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/sephin1_glun2b_adv614_20261210_sci/RESULT.md; PMID 43036320 (PMC13769554, DOI 10.1016/j.bbrep.2026.102879; full text via PMC, figure images not read; **the authors develop the compound**), PMID 32846985 (independent laboratory, full text via PMC, figure images not read), PMID 10974308 and PMID 30427758 (abstract only), PMID 43152665 (abstract only); related: `research_portfolio.tsv` RP-024 / RP-025 / RP-028, `target_first_it15_qa_nmdar_20261101/reopen_searches_it15_qa.tsv` row NP5A2.
- **Causal statement:** IPOTESI: two readings of one compound class. (E1) Sephin1 and guanabenz bind the GluN1/GluN2B amino-terminal interface at or near the ifenprodil site and reduce channel gating, so they are a chemically distinct, orally given, adult-exposed second class of GluN2B negative allosteric modulators; (E2) they reduce NMDA-evoked calcium without subunit preference (voltage-dependent pore-region block, as the abstract of PMID 10974308 describes for the related imidazolines) and the native-membrane ifenprodil displacement does not identify GluN2B. The established part is functional and in neurons: an independent laboratory found block of NMDA-induced death and of the calcium rise independently of the integrated stress response (PMID 32846985); the unestablished part is the subunit (PMID 43036320: no GluN2A or other-subunit control, no current recording, n = 2 in the recombinant and binding assays, an unresolved readout name in the recombinant Methods). Joining two strands the programme treats separately (an integrated-stress-response probe with a disputed target, and the excitatory-gain NMDAR node) is new in the repository, and so is the consequence that any Sephin1 or guanabenz effect in an NMDAR-dependent preparation is not attributable to the ISR.
- **Falsifying experiment / counter:** In one system under voltage clamp, block of GluN1/GluN2A equal to GluN1/GluN2B, or block that is unchanged after GluN2B knockdown or in saturating ifenprodil (no occlusion), ends E1 and leaves a non-selective NMDAR blocker. The design template exists for a different guanidine-class ligand (agmatine, loss of effect in GluN2B-knockdown dorsal horn, PMID 30427758, abstract). A Wwox slice arm with the compound has no reading until E1 and E2 are separated, because d-APV alone removes the bursts.
- **Transfer limit to WWOX:** no WWOX datum exists for the compound or for any GluN2B negative allosteric modulator; the only direction evidence for the NMDAR node in a WWOX-deficient system is acute d-APV in neuron-specific knockout slices (5 slices, 3 animals, one laboratory, AMPA receptors untested); GluN2B-selective effects are reported to fade across the juvenile mouse window; the paper gives no exposure and the open record gives no unbound brain level to set against the assay ladders, so whether the action is reachable in a human brain is unknown; human data are adults only, and the phase 2 report in bulbar ALS (PMID 43152665, 2026-12-08) records two unexplained sudden deaths on the compound as an unresolved safety signal, which by itself bars any child-directed use until explained; the authors of the source have a financial interest in the compound; a rat or human recombinant system is not the human genotype class; no compound is ranked or carded and nothing here changes a need, a card or the ranking. Not medical advice.
- **Not medical advice.**

## Run 2026-12-28 — leads appended by the validated writer (discovery_lead.py)

### DL-MECH-183 — Does the transition precede the end of the discharge?

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 110 · targeted passages and public reanalysis. Sharma preprint PMID 42996074 and pediatric MEG PMID 34759883. CHB-MIT 1.0.0 aggregate reanalysis. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c110-offset.json`.
- **Causal statement:** A state transition could help end a discharge or follow it. An early joint delta and gamma rise also appears at shifted control times.
- **Falsifying experiment / counter:** Reject the predictive version if clean pre-offset measures fail to separate imminent termination from state- and duration-matched continuation with adequate precision. Score behavioral recovery separately.
- **Transfer limit to WWOX:** The public EEG stress test does not identify WWOX or isolate absences. Power is sensitive to movement. No inference about awareness.
- [Scientific comparison and replay](protection_activation_recovery/arousal.md) · RP-082
- **Not medical advice.**

### DL-MECH-184 — Recruitment and the next correctly timed inhibitory response can dissociate

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 110 · targeted passages and public reanalysis. Cycles 97–109, including a failed held editing prediction. PMID 34634460, PMID 32653807 and Baylor AES 2026 abstract 1.019. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c110-precision.json`.
- **Causal statement:** In WWOX deficiency the residual limitation after an interneuron spike could be transmission, recipient efficacy or local recovery. Recovered firing alone would then overstate functional rescue.
- **Falsifying experiment / counter:** Retire a residual transmission mechanism if matched axonal spikes consistently restore late inhibitory charge and correct responses with no added benefit of the proposed partner.
- **Transfer limit to WWOX:** The Baylor intervention is not identified. Substrate replacement in a different preparation is not evidence that a WWOX compound combination works.
- [Scientific comparison and replay](protection_activation_recovery/arousal.md) · RP-082
- **Not medical advice.**

### DL-BIO-096 — Regional HCN2 to HCN4 balance may reflect different processes in Wwox models

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 110 · targeted passages and public reanalysis. Public GSE158681, GSE158682, GSE158684, GSE215425 and GSE156243. Channel context PMID 31045576 and PMID 30877792. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c110-relay.json`.
- **Causal statement:** A regional shift in HCN4 contribution could alter the timing of the next response. The prefrontal P47T change largely reflects Hcn4 RNA. A cortical neuronal deletion comparison instead implicates Hcn2.
- **Falsifying experiment / counter:** Drop the neuronal compensation account if the shift resolves after matching cell state or if altered transcript ratios leave channel contribution and response timing unchanged.
- **Transfer limit to WWOX:** No relay tissue or isolated thalamic current in the reanalysis. Sparse Hcn4 nuclear counts. No mechanism for clinical motor preservation established.
- [Scientific comparison and replay](protection_activation_recovery/arousal.md) · RP-082
- **Not medical advice.**

### DL-BIO-097 — Thalamic adrenergic gain may differ from the pooled forebrain HCN prediction

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 111 · targeted results and public data. PMID 42039528. Cycle 111 guide-label reanalysis, 63 mice and eight litters on five-band support. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c111-gain.json`.
- **Causal statement:** A change in thalamic beta-adrenergic responsiveness may alter state entry. Higher Adrb1 RNA could also compensate for a weaker response. A ratio shift alone cannot specify function.
- **Falsifying experiment / counter:** Retire the proposed increase in beta sensitivity if verified Wwox loss leaves matched beta-sensitive cAMP and channel responses unchanged or reduced in independently identified relay cells.
- **Transfer limit to WWOX:** Post hoc shared-control comparisons with guide labels. The rare joint contrast is not a probability, and P47T, cell type and perturbation are not interchangeable.
- [Timing, thalamus and controls](protection_activation_recovery/transition.md) · RP-082
- **Not medical advice.**

### DL-MECH-185 — State entry and persistence may have different determinants

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 111 · targeted results and public data. Setzer et al. PMID 36114170, Figure 6 source workbook. PMID 32826310, Figures 5–6. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c111-hold.json`.
- **Causal statement:** A transient response could follow preserved entry into an active state, with failure to maintain subsequent appropriate responses. A common cause of discharge termination and activation remains possible.
- **Falsifying experiment / counter:** If the late thalamic difference vanishes after matching the early response and subsequent movement, withdraw it as a specific persistence marker. Compare ordinary arousals and internal pauses.
- **Transfer limit to WWOX:** Healthy sleep and postictal rats do not establish benefit from seizures, a WWOX arousal defect or a treatment.
- [Timing, thalamus and controls](protection_activation_recovery/transition.md) · RP-082
- **Not medical advice.**

### DL-MECH-186 — Lasting state changes should distinguish true discharge ends from internal pauses

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 111 · targeted results and public data. Cycle 111 continuing seizure contrast, CHB-MIT DOI 10.13026/C2K01R. PMID 37404335 Figures 5–6. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c111-pause.json`.
- **Causal statement:** If a shared upstream process precedes termination and sustained response it should distinguish true endings from pauses followed by resumed discharges. The proposed generic gamma relative to delta increase failed.
- **Falsifying experiment / counter:** Withdraw a candidate state marker if matched pauses show the same change, or if the first appropriate response is explained entirely by movement or stimulus-response time windows crossing offset.
- **Transfer limit to WWOX:** No behavioral validation in CHB-MIT. Absence fragmentation and refractory seizures in another cohort do not establish episode type in WWOX.
- [Timing, thalamus and controls](protection_activation_recovery/transition.md) · RP-082
- **Not medical advice.**

### DL-MECH-187 — Brief inhibitory input may lengthen local adrenergic responsiveness

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 112 · targeted evidence. PMID 14678496 Figures 5 and 7. PMID 42039528 descriptive reanalysis. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c112-history.json`.
- **Causal statement:** Inhibitory history could change the relation between state entry and persistence through local modulation of Ih.
- **Falsifying experiment / counter:** Withdraw the relay explanation if history has no effect on matched adrenergic current or its time course. If only current changes, withdraw the behavioral extension.
- **Transfer limit to WWOX:** No functional test of this coupling in WWOX. Pharmacology did not isolate beta1.
- [Scientific comparison and replay](protection_activation_recovery/within.md) · RP-082
- **Not medical advice.**

### DL-MECH-188 — Electrical interruption can precede metabolic failure in recruited interneurons

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 112 · targeted evidence. PMID 36787751 Figures 1 and 5. PMID 20927409 Figure 8. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c112-interrupt.json`.
- **Causal statement:** An inhibitory input might temporarily stop a recruited neuron or shift release out of the useful timing window.
- **Falsifying experiment / counter:** Reduce priority if matched axonal spikes and synchronous charge persist through failure and recovery follows terminal ATP instead.
- **Transfer limit to WWOX:** CA1 and neocortical models are distinct. Neither tested the Baylor intervention.
- [Scientific comparison and replay](protection_activation_recovery/within.md) · RP-082
- **Not medical advice.**

### DL-MECH-189 — Early and late maintenance can diverge

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 113 · targeted evidence. PMID 26446125 Figures 3–5. PMID 18274271 Figures 2–3. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c113-cross.json`.
- **Causal statement:** Transitions can appear more stable early even while prolonged useful performance becomes less likely.
- **Falsifying experiment / counter:** Withdraw evidence for a distinct maintenance deficit if the difference disappears when short entries and prior wake history are retained.
- **Transfer limit to WWOX:** Orexin loss in mice and adult narcolepsy are external comparisons.
- [Scientific comparison and replay](protection_activation_recovery/convergence.md) · RP-082
- **Not medical advice.**

### DL-BIO-098 — Joint receptor and potassium detection may mark a specific relay subgroup

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 113 · targeted evidence. PMID 42039528 reanalysis. PMID 17881477 subtype mapping. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c113-six.json`.
- **Causal statement:** The excess of paired beta and channel detections with GABA-B and two potassium transcripts could mark a subset with different sensitivity to recent inhibition.
- **Falsifying experiment / counter:** Downgrade specificity if depth and related comparators explain the excess, or if matched local responses remain unchanged.
- **Transfer limit to WWOX:** One guide screen. Detection does not measure conductance.
- [Scientific comparison and replay](protection_activation_recovery/convergence.md) · RP-082
- **Not medical advice.**

### DL-MECH-190 — KCTD16 could alter late inhibition through two opposed mechanisms

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 114 · targeted evidence. PMID 39914775, PMID 28003345 and PMID 29106983. Public guide reanalysis. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c114-scaffold.json`.
- **Causal statement:** Voltage recruitment of tethered channels may shorten inhibition while altered potassium kinetics prolong it elsewhere.
- **Falsifying experiment / counter:** Separate the two by varying prior inhibition with voltage matched and quantifying both local cAMP and late current. Reject a tether explanation without localization and selective dependence.
- **Transfer limit to WWOX:** Kctd16 detection is common. The direct scaffold experiment concerns dopamine neurons.
- [Scientific comparison and replay](protection_activation_recovery/specificity.md) · RP-082
- **Not medical advice.**

### DL-BIO-099 — Selecting entries by duration can mimic maintained function

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 114 · targeted evidence. PhysioNet Sleep-EDF SC doi 10.13026/C2X676. Public aggregate reanalysis and PMID 22727943. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c114-survival.json`.
- **Causal statement:** Omission of brief failures could inflate the apparent persistence of a response even over equal future intervals.
- **Falsifying experiment / counter:** Weaken this explanation if unconditional accuracy from all attempts and fixed-landmark persistence improve together with unchanged entry rates.
- **Transfer limit to WWOX:** Wake labels lack behavioral information. No direct WWOX data.
- [Scientific comparison and replay](protection_activation_recovery/specificity.md) · RP-082
- **Not medical advice.**

### DL-MECH-191 — Loss of drive to inhibitory cells may precede apparent late failure

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 115 · targeted evidence. PMID 21857658 Figure 7 and PMID 36070750 Figure 8. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c115-afferent.json`.
- **Causal statement:** Isolated inhibitory output could rise while an afferent input fails to recruit that output consistently.
- **Falsifying experiment / counter:** If direct activation fails as much as cortical drive after matching early spikes, weaken an afferent-only interpretation.
- **Transfer limit to WWOX:** Distinct receptor and pharmacological models. No direct WWOX response.
- [Scientific comparison and replay](protection_activation_recovery/assembly.md) · RP-082
- **Not medical advice.**

### DL-BIO-100 — The relative GluA4 signal may be more pronounced in cortical SST than PV profiles

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 115 · targeted evidence. PMID 42039528 guide reanalysis. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c115-sst.json`.
- **Causal statement:** A receptor composition difference might shift the timing of recruitment in a separate inhibitory class.
- **Falsifying experiment / counter:** Downweight the lead if litter, guide or denominator changes erase the difference. Require protein and synaptic confirmation.
- **Transfer limit to WWOX:** Exploratory screen with 33 targeted SST profiles and shared controls.
- [Scientific comparison and replay](protection_activation_recovery/assembly.md) · RP-082
- **Not medical advice.**

### DL-MECH-192 — Loss of adaptation could mimic recovery during repetitive activity

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 116 · targeted evidence. PMID 29069595 Figure 3 and PMID 28509666 Figures 4–5. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c116-adapt.json`.
- **Causal statement:** Less recruited inhibition might increase a repeated response without improving discrimination.
- **Falsifying experiment / counter:** Weaken this alternative if unprompted output stays low while late discrimination and time-locked inhibition improve at matched entry.
- **Transfer limit to WWOX:** External cortical studies. The mosaic transcript contrast cannot specify the physiological direction.
- [Scientific comparison and replay](protection_activation_recovery/sst.md) · RP-082
- **Not medical advice.**

### DL-MECH-193 — Rapid compensation may uncouple AMPA inhibition from the energetic cost of excitation

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 116 · targeted evidence. PMID 36070750 Figure 2 and PMID 34634460 Figure 3. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c116-comp.json`.
- **Causal statement:** A presynaptic response to acute AMPA antagonism could preserve NMDA-dependent demand in part.
- **Falsifying experiment / counter:** Reject this transfer if absolute NMDA charge and total cost both decline at equal input and maintained useful output.
- **Transfer limit to WWOX:** A larger ratio alone cannot show increased work. No direct WWOX drug result.
- [Scientific comparison and replay](protection_activation_recovery/sst.md) · RP-082
- **Not medical advice.**

### DL-MECH-194 — Creatine loading might conflict with glutamine-derived inhibitory transmitter supply

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 117 · targeted evidence. PMID 1971006 abstract and PMID 17290782 abstract. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c117-creatine.json`.
- **Causal statement:** The proposed buffer could reduce the available GABA increment when the partner supplies precursor.
- **Falsifying experiment / counter:** Remove the concern for the tested exposure if new GABA and correctly timed inhibition are maintained after verified loading across matched substrate conditions.
- **Transfer limit to WWOX:** High-concentration rat slice exposure. No clinical or WWOX effect inferred.
- [Scientific comparison and replay](protection_activation_recovery/two_clock.md) · RP-082
- **Not medical advice.**

### DL-MECH-195 — Initial membrane response and timed spiking could dissociate

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 117 · targeted evidence. PMID 28509666 Figures 4 and 5 source workbooks, PMID 36371511 Figure 4. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c117-decouple.json`.
- **Causal statement:** A maintained voltage response could coexist with impaired temporal selectivity.
- **Falsifying experiment / counter:** Weaken this alternative if matched time windows show that sustained voltage predicts accurate late firing and rejection of non-targets within recorded cells.
- **Transfer limit to WWOX:** Window summaries differ and cannot recover joint dynamics.
- [Scientific comparison and replay](protection_activation_recovery/two_clock.md) · RP-082
- **Not medical advice.**

### DL-MECH-196 — Transmitter availability may alter vesicle recycling independently of an ATP limitation

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 118 · targeted evidence. PMID 24094108 and PMID 23486948 Figure 7. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c118-fill.json`.
- **Causal statement:** A smaller cycling pool could reflect transmitter depletion, even when increasing energy supply adds little.
- **Falsifying experiment / counter:** If restoring precursor at similar local ATP leaves content and cycling unchanged, lower this explanation. Check postsynaptic efficacy separately.
- **Transfer limit to WWOX:** No demonstration of preserved terminal ATP in the cited supply studies.
- [Scientific comparison and replay](protection_activation_recovery/spread.md) · RP-082
- **Not medical advice.**

### DL-MECH-197 — A common cue may initiate a response with locally varying persistence

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 118 · targeted evidence. PMID 28509666 Figure 6 supplement 5 and PMID 34634460 Figure 2. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c118-sites.json`.
- **Causal statement:** A widespread initial response may be followed by different local recovery times.
- **Falsifying experiment / counter:** Reduce priority if matched windows and controlled input eliminate the difference. Disrupting the connection should reduce distant effects if cortical propagation is required.
- **Transfer limit to WWOX:** Noise and common drive remain viable. No human WWOX inference.
- [Scientific comparison and replay](protection_activation_recovery/spread.md) · RP-082
- **Not medical advice.**

### DL-BIO-101 — Two creatine kinase transcripts could change in different directions across inhibitory populations

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 119 · targeted evidence. PMID 42039528 secondary reanalysis, 98 PV and 33 SST guide profiles. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c119-kinases.json`.
- **Causal statement:** Buffer use and mitochondrial replenishment might have different constraints even with a similar combined transcript amount.
- **Falsifying experiment / counter:** Reduce the hypothesis if unrelated mitochondrial and cytosolic markers show the same pattern or if it depends on a few profiles.
- **Transfer limit to WWOX:** Post hoc nuclear RNA without activity or PCr data.
- [Scientific comparison and replay](protection_activation_recovery/supply.md) · RP-082
- **Not medical advice.**

### DL-MECH-198 — Similar GABA conductance may yield different effective inhibition across states

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 119 · targeted evidence. PMID 37659408 Figure 2 and PMID 25392490 Figures 3 and 6–7. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c119-shunt.json`.
- **Causal statement:** A state-dependent driving force could change the relation between delivered GABA and useful output.
- **Falsifying experiment / counter:** Retire a chloride-specific explanation if reversal and target spike suppression remain stable across matched transitions.
- **Transfer limit to WWOX:** Awake shunting and epileptic afterdischarges are distinct conditions.
- [Scientific comparison and replay](protection_activation_recovery/supply.md) · RP-082
- **Not medical advice.**

### DL-MECH-199 — Creatine kinase could constrain effective inhibition in a specific receiving cell

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 120 · targeted evidence. PMID 16336223 abstract and PMID 42039528 post hoc marker contrast. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c120-cklocal.json`.
- **Causal statement:** Local energy exchange may influence restoration of GABA driving force separately from total ATP.
- **Falsifying experiment / counter:** Weaken if CK disruption leaves native chloride recovery and effective inhibition unchanged at matched activity.
- **Transfer limit to WWOX:** Cell-type localization and transfer to WWOX remain open.
- [Scientific comparison and replay](protection_activation_recovery/evoked.md) · RP-082
- **Not medical advice.**

### DL-BIO-102 — Persistence may change disproportionately to early recruitment in an electrical state comparison

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 120 · targeted evidence. PMID 37358562 DANDI 000458 six aggregate comparisons. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c120-evoked.json`.
- **Causal statement:** The late component may depend on recurrent activity even after the initial response is held fixed.
- **Falsifying experiment / counter:** Downgrade if multiple input levels explain the apparent state difference through the initial signal alone.
- **Transfer limit to WWOX:** Electrical mouse stimulation, anesthetic state and a selected recording subset.
- [Scientific comparison and replay](protection_activation_recovery/evoked.md) · RP-082
- **Not medical advice.**

### DL-BIO-103 — Reference drift could inflate an apparent deficit in late recovery

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 121 · targeted evidence. PMID 37358562 DANDI 000458 four recording subset. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c121-drift.json`.
- **Causal statement:** Familiarity or technical drift might reduce the reference even within wakefulness.
- **Falsifying experiment / counter:** Check whether a local time-matched awake reference preserves the effect and its magnitude.
- **Transfer limit to WWOX:** A separate counterbalanced session would be needed for causal attribution.
- [Scientific comparison and replay](protection_activation_recovery/trajectory.md) · RP-082
- **Not medical advice.**

### DL-MECH-200 — Reduced cytosolic kinase capacity may be secondary to abnormal activity

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 121 · targeted evidence. PMID 20979657 Figure 1 and PMID 42039528 secondary contrast. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c121-kinaserev.json`.
- **Causal statement:** Abnormal activity could change kinase availability after the primary network problem.
- **Falsifying experiment / counter:** Weaken if neuronal protein and exchange differ before seizure exposure at matched development.
- **Transfer limit to WWOX:** Astrocytic rat protein is a different endpoint from SST guide RNA.
- [Scientific comparison and replay](protection_activation_recovery/trajectory.md) · RP-082
- **Not medical advice.**

### DL-MECH-201 — Sustained relay and rule discrimination could have different preferred firing modes

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 122 · targeted evidence. PMID 24748112 and PMID 42581298 Figure 6. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c122-discrim.json`.
- **Causal statement:** Tonic transfer during repetition could coexist with a requirement for specific bursts during learning.
- **Falsifying experiment / counter:** Weaken if matching cue salience and reward history removes the burst contribution to discrimination.
- **Transfer limit to WWOX:** Separate perturbations and readouts, no direct WWOX test.
- [Scientific comparison and replay](protection_activation_recovery/alignment.md) · RP-082
- **Not medical advice.**

### DL-BIO-104 — Aligned evoked signals can overstate restoration of temporal precision

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 122 · targeted evidence. PMID 37358562 six mouse recording subset, four with recovery. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c122-lagctrl.json`.
- **Causal statement:** Shared spontaneous activity can generalize a selected lag across channels.
- **Falsifying experiment / counter:** Discount if the independent-channel gain persists beyond a matched pre-event window across sessions.
- **Transfer limit to WWOX:** No spike-level synchrony measurement in the chosen files.
- [Scientific comparison and replay](protection_activation_recovery/alignment.md) · RP-082
- **Not medical advice.**

### DL-MECH-202 — Useful bursts can carry learned information independently of total output

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 123 · targeted evidence. PMID 42581298 Figures 1–3 and 6f, animal-level reanalysis. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c123-bursts.json`.
- **Causal statement:** Reducing cue-specific bursts could impair discrimination despite sustained throughput.
- **Falsifying experiment / counter:** Weaken if movement and choice explain the entire change under matched trial histories.
- **Transfer limit to WWOX:** Somatosensory discrimination in mice, different from WWOX arousal.
- [Scientific comparison and replay](protection_activation_recovery/relay.md) · RP-082
- **Not medical advice.**

### DL-BIO-105 — Sparse CaV3.2 transcript detection could reflect a specific relay subpopulation

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 123 · targeted evidence. PMID 42039528, thalamic matched secondary analysis. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c123-sparseca.json`.
- **Causal statement:** A small subgroup might change rebound availability despite little change in the common channel.
- **Falsifying experiment / counter:** Weaken if detection enrichment is nonspecific or disappears against comparable low-count markers.
- **Transfer limit to WWOX:** Nuclear detection and RNA abundance cannot establish channel conductance.
- [Scientific comparison and replay](protection_activation_recovery/relay.md) · RP-082
- **Not medical advice.**

### DL-MECH-203 — Ascorbate can change firing without replenishing antioxidant reserves first

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 124 · targeted evidence. PMID 19357270 Figures 2 and 6. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c124-ascchannel.json`.
- **Causal statement:** Extracellular channel modulation may alter responses independently of global redox reserve.
- **Falsifying experiment / counter:** Weaken if relevant free concentration has no channel effect in the identified population.
- **Transfer limit to WWOX:** Post-status midline thalamus, no WWOX pharmacokinetics.
- [Scientific comparison and replay](protection_activation_recovery/sparse.md) · RP-082
- **Not medical advice.**

### DL-BIO-106 — Fewer units with positive cue contrast may coexist with a stable average contrast

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 124 · targeted evidence. PMID 42581298 Figure 6j source values. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c124-cuesign.json`.
- **Causal statement:** Redistribution across units could change the relation of bursting to sensory decisions.
- **Falsifying experiment / counter:** Challenge by obtaining complete units linked to animal, choice and firing rate.
- **Transfer limit to WWOX:** The direction of the mean shift remains partially identified.
- [Scientific comparison and replay](protection_activation_recovery/sparse.md) · RP-082
- **Not medical advice.**

### DL-MECH-204 — Baseline extracellular ascorbate may limit additional channel effects

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 125 · targeted evidence. PMID 18003836 Figures 1 and 2 with sensitivity calculations. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c125-margin.json`.
- **Causal statement:** A large bath response from a depleted baseline could coexist with little remaining effect at a physiological baseline.
- **Falsifying experiment / counter:** Reject if a measured small increment at a physiological baseline strongly changes reticular current and output.
- **Transfer limit to WWOX:** Only two non-reticular fitted curves, no direct local concentration response.
- [Scientific comparison and replay](protection_activation_recovery/headroom.md) · RP-082
- **Not medical advice.**

### DL-BIO-107 — Higher T-current after antioxidant rescue can coexist with little change in a state threshold

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 125 · targeted evidence. PMID 35079122 Figure 3. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c125-switchgain.json`.
- **Causal statement:** Parallel potassium conductance or voltage history might offset a change in calcium entry.
- **Falsifying experiment / counter:** Weaken if matching starting voltage restores a monotonic relation between native current and transition threshold.
- **Transfer limit to WWOX:** A developmental oxidative challenge, not WWOX.
- [Scientific comparison and replay](protection_activation_recovery/headroom.md) · RP-082
- **Not medical advice.**

### DL-MECH-205 — Shorter individual bursts may sustain a longer rhythmic network state

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 126 · targeted evidence. PMID 23035101 Figures 2, 4 and 7–8. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c126-burststate.json`.
- **Causal statement:** Repolarization can favor another rebound despite weaker individual inhibitory bursts.
- **Falsifying experiment / counter:** Weaken if matching prior voltage has no influence on the transition or output in the relevant cells.
- **Transfer limit to WWOX:** SK2 overexpression cannot predict an inverse effect of lower RNA.
- [Scientific comparison and replay](protection_activation_recovery/history.md) · RP-082
- **Not medical advice.**

### DL-BIO-108 — PV detectability may change while inhibitory output is constrained

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 126 · targeted evidence. PMID 21315745 Figure 2 and PMID 42039528 mixed RT-ZI comparison. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c126-marker.json`.
- **Causal statement:** Changing cellular marker intensity may obscure a functional transition defect.
- **Falsifying experiment / counter:** Check independently labeled cell numbers, per-cell signal and firing after the same prior voltage.
- **Transfer limit to WWOX:** Sparse mixed-class nuclear RNA with no direct firing readout.
- [Scientific comparison and replay](protection_activation_recovery/history.md) · RP-082
- **Not medical advice.**

### DL-MECH-206 — Reducing fragmentation might leave a deficit in the next useful response

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 127 · targeted evidence. PMID 35902628 Figures 1 and 5. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c127-consolidation.json`.
- **Causal statement:** State consolidation and circuit integration could recover separately.
- **Falsifying experiment / counter:** Weaken if tracking shows simultaneous normalization of coupling and correct discrimination under matched state exposure.
- **Transfer limit to WWOX:** Developmental oxidative stress model without direct WWOX validation.
- [Scientific comparison and replay](protection_activation_recovery/cosk.md) · RP-082
- **Not medical advice.**

### DL-BIO-109 — Guide-depth conditioning may shift the comparison set more than the biological signal

- **Tag:** IPOTESI
- **Status:** open
- **Created:** 2026-12-28 · Strategy Lead · cycle 127 · targeted evidence. PMID 42039528 mixed RT-ZI, rebuilt matches. Appended by `discovery_lead.py`. Staged as `disease-models/wwox/research/lead_staging/strategy-lead/c127-reweight.json`.
- **Causal statement:** Dropping unmatched profiles can change the estimated contrast even without changing the controls within each group.
- **Falsifying experiment / counter:** Weaken if the same profiles retain the ratio after alternative control weighting.
- **Transfer limit to WWOX:** Few profiles and no direct electrophysiology.
- [Scientific comparison and replay](protection_activation_recovery/cosk.md) · RP-082
- **Not medical advice.**
