# TABLE D2 (ADV-358), as delivered: source checks and neglected-source search, WWOX missense proteostasis question

Producer: legend-delegate, requested model sonnet, requested effort high (read-back not done by the delegate; the census is the Orchestrator's). Date of all searches: 2026-12-01. Hypothesis-level research support; nothing here is medical advice. No dose, exposure, concentration or potency figure of any drug appears in this file by design. No individual-level detail.

Attribution: bibliographic data below come from PubMed (via the PubMed tools and NCBI E-utilities queries) and the DOIs are given per row. Depth labels: TITLE, ABSTRACT, FULL TEXT (PMC). Every row says its depth; anything stated at ABSTRACT depth is not a statement about Methods or figures.

Repository check (read-only, `grep -rl <PMID>` over `disease-models`, this package folder and `assignments/ADV-358.md` excluded because they only quote the brief): count and up to three file names are given as "repo".

---

## Part A. Source checks

| PMID / DOI / PMC | Species, preparation, age/stage | Replicate unit, n | What the paper shows (one sentence) | Verdict on the paraphrased claim | Depth; repo |
|---|---|---|---|---|---|
| 22160715 / 10.1073/pnas.1119181109 / PMC3248545 | Human. Cultured fibroblasts from Gaucher disease patients carrying the N370S or L444P variant of glucocerebrosidase (GCase, a lysosomal enzyme), plus HeLa cells transfected with the same variants. Age of donors not stated. | Not stated in abstract. | Mutant GCase half-life tracks protein level and activity; GCase binds Hsp70 (directing it to TCP1 for folding) and Hsp90 (directing it to ubiquitin-proteasome degradation); a known and a novel HDAC inhibitor raised level and activity, which the authors attribute to longer half-life with less Hsp90 binding and ubiquitination, with Hsp70 and TCP1 binding unchanged. | SUPPORTS as the authors' own attribution. Qualifies: the attribution rests on binding (co-IP) plus half-life as summarised in the abstract; the drug acted on a different class of folded client (an ER-processed lysosomal glycoprotein), so transfer to a cytosolic SDR enzyme is an inference not tested here. Which cells: patient fibroblasts and HeLa. Which variants: N370S and L444P. | ABSTRACT. repo: 0 files (PMID, DOI and PMC id all 0). Not held before this package. |
| 24312699 / 10.1021/ml400204n / PMC3845967 | Human cancer cell lines (breast cancer MDA-MB-231 and MCF-7); liver microsome stability assay; NMR titration with the chaperone protein. | Not stated in abstract. | Analogues of the allosteric Hsp70 inhibitor MKT-077 (the most active named JG-98) were more active than the parent against the two breast cancer lines, modestly destabilised the clients Akt1 and Raf1, induced apoptosis, were more metabolically stable, and by NMR bind the same allosteric site. | SUPPORTS with a qualifier: the abstract says "modestly" destabilised clients (two clients, both kinases, two cell lines), not a broad lowering of client kinases. The paper is an anticancer chemical-probe paper, not a rescue-of-missense paper; an Hsp70 inhibitor lowering client level is the opposite direction to a rescue strategy. | ABSTRACT. repo: 0 (PMID, DOI, PMC 0). |
| 24064216 / 10.1074/jbc.M113.498980 / PMC3820894 | Human P-glycoprotein (ABCB1) expressed in HeLa cells. Engineered double cysteine substitution D164C/D805C in a cysteine-less background (not a patient variant). | Not stated in abstract. | The double mutant is misprocessed (ER-trapped, fails to transport); it can be rescued to the surface by growth at lower temperature, by P-gp substrates and modulators (cyclosporine A, FK506, tariquidar) and by small corrector molecules; the trapped mutant associates more with Hsp70 and cyclosporine A reduces that association; rescued surface protein functions like wild type. | SUPPORTS the Hsp70-association observation, QUALIFIES the "proxy" reading: the abstract reports association measured and its reduction on rescue, not a test that Hsp70 binding quantifies misfolding. Rescue readout: maturation and surface expression, then transport function (so abundance AND function both measured). The "small molecule" is cyclosporine A (a P-gp substrate), not an Hsp70 inhibitor. A membrane ABC transporter; transfer to a cytosolic SDR enzyme is an inference. | ABSTRACT. repo: 0 (PMID, DOI, PMC 0). |
| 36455410 / 10.1016/j.ebiom.2022.104374 / PMC9713282 | Mouse, Npc1-null (BALB/cNctr-Npc1m1N/J, "Npc1nih") and wild-type littermates; in vivo, intraperitoneal; brain tissue (cerebellum, cortex, corpus callosum). Treatment from postnatal day 7 to 34 (neonatal-to-juvenile), tissue at P35. | Animal is the unit; several analyses are nested with images per animal. Group sizes in the full text: blots 3 to 6 mice per group; electron microscopy and white-matter area use 2 animals per group (images nested); oligodendrocyte counts 4 to 6; saracatinib arms 4 to 6. | Bimoclomol (an analogue of arimoclomol) or recombinant human HSP70 raised myelin basic protein, the myelinated-axon fraction by EM, mature oligodendrocyte counts and the active-to-inactive Fyn ratio in the Npc1-null cerebellum; bimoclomol also preserved cerebellar weight, abolished by co-administration of a Src-family kinase inhibitor. | SUPPORTS, with qualifiers: the compound studied is bimoclomol (arimoclomol's analogue), not arimoclomol; the model is a null (no detectable NPC1 protein), not a folding-mutant model, so it says nothing about rescuing a destabilised protein; controls were vehicle-treated Npc1-null mice, with untreated wild-type littermates as comparators that were excluded from the statistics; EM and white-matter area rest on 2 animals per group; the funder is a company whose former employees and a founder are among the authors (declared in the full text). Readouts were myelination, not NPC1 abundance. | FULL TEXT (PMC). repo: 2 files (RESULT_ADV350_SCI_20261129.md; TABLE_D3_ADV350_AS_DELIVERED.md). Held previously. |
| 34418116 / 10.1002/jimd.12428 / PMC9293014 | Human patients with Niemann-Pick disease type C, multinational, randomised 2:1 to arimoclomol or placebo, stratified by concomitant miglustat use; routine care continued. | 50 patients enrolled, 42 completed; duration 12 months; ages 2 to 18 years. | Primary endpoint was the change over 12 months in the 5-domain NPC clinical severity scale; progression was lower with arimoclomol, a nominally significant treatment difference whose confidence interval ran close to no effect; the miglustat subgroup showed stabilisation with the larger difference; fewer serious adverse events on arimoclomol, two treatment-related serious events (urticaria, angioedema). | QUALIFIES the paraphrase. "Children and adults": the abstract states patients aged 2 to 18 (MeSH adds "young adult"), so the population is mainly paediatric to adolescent. "Marginal significance": numerically the primary difference sits just on the significant side with an interval nearly touching no effect, but the authors call it "significant and clinically meaningful" and well tolerated, i.e. they called the result positive. Regulatory outcome is NOT stated in the abstract (I did not verify it elsewhere). The trial has a small n and one primary endpoint; it is a phase 2/3, not a confirmatory pair. | ABSTRACT. repo: 1 file (module_batch_selection_scientist-b_20261023.md). |
| 32954282 / 10.1093/braincomms/fcaa021 / PMC7425526 | Human (patients with myasthenia gravis or systemic lupus erythematosus treated with the proteasome inhibitor bortezomib; CSF sampled) and adult C57Bl/6 mice (brain tissue and serum, hippocampus and neocortex); in vitro neuronal cell injury test. | Six patients for cognitive testing before and after treatment; number of mice not stated in the abstract. | Using liquid chromatography-tandem mass spectrometry, the drug reached the CSF and mouse brain only at a small fraction of its serum level, with similar levels in hippocampus and neocortex, and neither patients nor mice showed cognitive impairment; neuronal damage in vitro needed higher levels than the brain reached. | SUPPORTS in words: low penetration of the intact blood-brain barrier and no cognitive impairment. Qualifiers: only six patients, non-oncology autoimmune indications, mouse n not in abstract; low penetration means this drug is a poor example for reaching brain proteasomes (a point against, not for, a systemic proteasome-inhibitor route in brain). | ABSTRACT. repo: 0 (PMID, DOI, PMC 0). |
| 26681765 / 10.1093/neuonc/nov299 / PMC4864261 | Cynomolgus monkeys and rats (brain distribution and proteasome activity); human glioma cell lines U-251 and D-54; orthotopic xenograft in immunocompromised mice. | Not stated in abstract. | The irreversible, lipophilic proteasome inhibitor marizomib distributed into rat brain at a fraction of its blood level and significantly inhibited chymotrypsin-like proteasome activity in monkey brain tissue; it also inhibited glioma cell proteasome activity and prolonged survival in the xenograft model. | SUPPORTS in words: brain distribution (rat) and proteasome inhibition in monkey brain. Qualifier: the readout is baseline proteasome activity in brain tissue and a glioma efficacy model, not neuronal function or a protein-rescue readout; drug effect on non-tumour neurons is not addressed in the abstract. | ABSTRACT. repo: 0 (PMID, DOI, PMC 0). |
| 39039877 / 10.3760/cma.j.cn112140-20240229-00135 / no PMC id | Human children, Chinese-language case series from one paediatric neurology department (Peking University First Hospital), admitted June 2019 to December 2023. | n = 12 (7 boys, 5 girls). | Median age at seizure onset 1.8 months (range 10 days to 6 months); focal seizures in 10, epileptic spasms in 9, microcephaly and global delay in all 12; 8 had infantile epileptic spasm syndrome; 9 still had seizures after multiple anti-seizure medicines at last follow-up, 2 were seizure-free, 1 died. | CONFIRMED: n = 12 and median 1.8 months. Age definition: "age of seizure onset" (the same word the table claim uses); last follow-up age ranged from 11 months to 5 years 3 months. Genotypes (class level): all 12 had compound heterozygous variants, a mix of missense, frameshift, nonsense, splice-site and one multi-exon intragenic deletion, listed as not previously reported; the PubMed abstract's counts of variants ("20 variants, 11 variants") read as garbled in the record, so the number of distinct variants is not confirmed here. Whether the recurrent variant of this question occurs in the cohort is not stated in the abstract. | ABSTRACT (PubMed record, Chinese journal, abstract in English). repo: 47 files (missense_splice_reclassification_risk_20260921.md; wwox_myelin_oligodendrocyte_census_20260921.md; woree_therapeutic_class_census_20260921.md). Held. |
| 42721537 / 10.1016/j.seizure.2026.08.027 / no PMC id | Human, retrospective case series of 7 patients with pathogenic or likely pathogenic WWOX variants from two Argentine centres; paediatric. | n = 7. | Median seizure onset 3 months (range 2 to 6); five had focal seizures evolving to infantile epileptic spasms syndrome, two had it at onset; epilepsy drug-resistant in all seven; hypsarrhythmia on EEG in six; MRI abnormal in all. | CONFIRMED: n = 7, median 3 months, drug-resistant in all seven. Variants (class level only): eight pathogenic or likely pathogenic variants including one novel nonsense variant, and one recurrent splice-site variant carried by five of the seven, which the authors suggest may be a regional founder effect; missense variants are not mentioned in the abstract. Published online 2026-08-30, issue November 2026. | ABSTRACT. repo: 105 files (splice_allele_rna_evidence_20260922.md; next_node_scout_20260921_orchestrator.md; wwox_splice_transcript_census_20260921.md). Held. |

Two additional PMIDs the brief names as background and held, read at ABSTRACT depth because Part B topics 3, 5 and 7 turn on them:

| PMID / DOI | Species, preparation | What the abstract says | Note |
|---|---|---|---|
| 29808465 / DOI not resolved in this session | Human; fibroblasts of one patient; two related patients, exome sequencing | Homozygous novel missense variant at the evolutionarily conserved Gln230 in the SDR domain; transcript normal, protein absent; authors suggest impaired translation or premature degradation. | The abstract names "Gln230" and does not say proline; the substitution to proline (c.689A>C, p.Gln230Pro) is given in PMID 30853297, which also reports it as a compound heterozygous allele in two further patients. "Soluble lysate" is not in the abstract (it sits in the held full-text read, not re-read here). repo: 221 files. |
| 41124647 / DOI not resolved in this session | Human tumour and cell models; mouse xenograft | Germline homozygous missense variants P252A and P282A of WWOX lose tumour-suppressive activity; WWOX P252A undergoes accelerated degradation via HSC70 chaperone-mediated autophagy in the lysosome. | The brief says "lysosome-dependent turnover route"; the abstract is more specific: HSC70-dependent chaperone-mediated autophagy. This bears directly on Part B topic 4. repo: 142 files. |

(DOIs for 29808465 and 41124647 were not captured in this session; no DOI is printed that was not seen. The brief's claims about 29808465 and 41124647 were checked at abstract depth only.)

---

## Part B. Neglected-source search

Search limits: PubMed only (plus PMC full text for two papers and one UniProt feature record). No bioRxiv or Embase search; no full-text sweep of the Methods sections of candidates. Hit counts are PubMed counts at 2026-12-01. "Bears on a buried-core SDR missense?" is my inference from abstracts, not the papers' claim.

### Topic 1. Pharmacological chaperone or proteostasis rescue of missense variants in SDR or Rossmann dehydrogenases (abundance readout and, separately, activity readout)

| PMID / DOI | Species, preparation | Depth | What it shows | Bears on a buried-core SDR missense? Reject if |
|---|---|---|---|---|
| 40222685 / DOI not captured (J Steroid Biochem Mol Biol 2025; no PMC id) | Human enzyme NSDHL (an NAD(P)-dependent steroid dehydrogenase-like SDR-family enzyme), 13 disease missense variants and one deletion expressed in cultured cells (cell line not stated in the abstract) | ABSTRACT | Protein expression was low for all mutants; some were rescued by lower temperature and/or the chemical chaperone glycerol; Hsp70 and Hsp90 were needed for optimal NSDHL expression. Abundance is the readout; the abstract gives no catalytic-activity readout. | Closest SDR-family precedent found: abundance rescue of disease missense variants by temperature and a chemical chaperone, with chaperone dependence. Reject relevance if the full text shows rescued variants stay catalytically dead or if the rescued ones are not core-buried. Not tested for activity. |
| 20062057 / 10.1038/nsmb.1737 / PMC2857674 | Human ALDH2*2 variant (a Rossmann-fold aldehyde dehydrogenase) as enzyme and structures | ABSTRACT | A small molecule that activates wild-type ALDH2 restored near-wild-type activity to the common variant and, by crystal structures, acts as a structural chaperone. | Rossmann-fold precedent that a ligand can restore activity of a destabilised dehydrogenase variant; activity is the readout, abundance is not the abstract's focus. Reject if the same compound fails on a core-buried substitution far from the binding site. repo: 3 files. |
| 17314322 / PMID resolved; DOI not printed here | Human 11-beta-hydroxysteroid dehydrogenase type 2 (SDR family); variants Tyr338His and Arg337His; expressed cells | ABSTRACT | Mutants have a much shorter half-life than wild type; Tyr338His kept partial activity at low temperature or with the chemical chaperones glycerol and dexamethasone; degradation of mutant and wild type through the proteasome. | SDR family, abundance by half-life, partial activity rescue; the substitutions are in a C-terminal stability cluster, not necessarily a buried core. Reject if the rescue is limited to surface/C-terminal variants. repo: 8 files. |
| 17925390 / 10.1074/jbc.M706372200 | Human retinol dehydrogenase 12 (SDR), mutants T49M and I51N in cells | ABSTRACT | The mutants keep substantial activity in vitro but fail in cells because of reduced NADPH affinity and much lower protein expression. No rescue attempted. | SDR with buried-region missense: low abundance plus cofactor-binding defect, so abundance rescue alone may not restore function. Reject if rescue of abundance restored cellular function. repo: 0 files (PMID and DOI). |
| 28888424 / PMID resolved | Human HSD17B10 (SDR5C1/HSD10), V12L and V176M, recombinant protein | ABSTRACT | Both mutants reduced dehydrogenase, methyltransferase and tRNA-processing activities; no rescue tried. | SDR enzyme, multifunctional scaffold-plus-enzyme protein; abundance rescue not tested. Reject if function loss is independent of structure. repo: 4 files. |
| 35065072 / 10.1016/j.jbc.2022.101610 / PMC8861134 | Human G6PD (Rossmann-like NADP-binding), recombinant enzymes and variants | ABSTRACT | Stabilising the dimer and tetramer improved protein stability in clinical variants and, for tetramerisation, activity of severe variants. | Structural-stabiliser precedent in a Rossmann dehydrogenase; oligomeric, not a monomeric SDR. Reject for a monomeric or differently assembled enzyme. repo: 3 files. |

Gap statement: no PubMed hit combined "SDR" with a pharmacological chaperone and both an abundance and an activity readout on the same missense variant (E1 0 hits, M1 0, M4 0; M10 and E7 returned 3 each and on reading none matched that description). The nearest items above split abundance (NSDHL) from activity (ALDH2*2).

### Topic 2. Abundance rescue that did not restore activity, or restored it partly (any dehydrogenase)

None of the retrieved papers is a head-to-head "protein rescued, activity not" experiment. Papers below show dissociation by mutation, or partial rescue. This is stated rather than hidden: the search (queries E11 to E14 and E51 to E54 in the log: hits 2, 1, 22, 164, 0, 1, 0, 0) did not retrieve a dehydrogenase paper that reports abundance rescue without activity rescue as its main finding.

| PMID / DOI | Species, preparation | Depth | What it shows | Bears on buried-core SDR missense? Reject if |
|---|---|---|---|---|
| 28859874 / PMID resolved | Human HSD17B3 (SDR), T54A, M164T, L194P, G289S in HEK-293 cells | ABSTRACT | T54A and L194P had normal protein expression but no activity; M164T partly active; G289S a polymorphism, wild-type-like. | Direct SDR examples of normal abundance with no function, one of them a Leu to Pro substitution; supports "abundance is not function". Not a rescue experiment. Reject if expression was measured by an assay that does not report folded protein. repo: 2 files. |
| 26545797 / PMID resolved | Human HSD17B3 G133R, HEK-293 | ABSTRACT | Expression and localisation comparable to wild type but activity almost abolished; G133 is in a conserved cofactor motif. | Cofactor-motif SDR example of abundance without function. Reject if the glycine is not part of the buried core. repo: 0. |
| 17314322 | as above | ABSTRACT | Activity partly retained under low temperature or chemical chaperones. | Partial restoration in an SDR enzyme. repo: 8. |
| 37257730 / PMID resolved | Human MCAD (an acyl-CoA dehydrogenase, flavoprotein, not Rossmann/SDR), 12 variants, recombinant | ABSTRACT | Several variants lose FAD; cofactor supplementation structurally rescued some, activity depends on cofactor availability. | Non-SDR example that rescue can be cofactor-limited. Reject for SDR. repo: 0. |
| 32876354 / PMID resolved | Human SCHAD (HADH, a 3-hydroxyacyl-CoA dehydrogenase, Rossmann-type, not SDR), 16 missense variants in a knockout HEK293 line plus E. coli enzyme | ABSTRACT | Some disease variants unstable with low protein, others normal protein but loss of an interaction with glutamate dehydrogenase. | Dissociation of stability from function in a non-SDR dehydrogenase. Reject for SDR. repo: 0. |
| 25356417 / PMID resolved | Human PDH complex, patient fibroblasts | ABSTRACT | Missense variants at one residue were proteasome-directed and unresponsive to short exposure of a chemical chaperone; longer exposure raised both protein and activity. | Concordant, not dissociated; included as the contrast (a PDHA1 subunit, not SDR). repo: 0. |

### Topic 3. Route assignments (proteasome, lysosome, chaperone-mediated autophagy, HSP70/HSC70/HSP90 client dependence) for other missense variants in the SDR family or cytosolic scaffold-plus-enzyme proteins

| PMID / DOI | Species, preparation | Depth | Route shown | Bears on? Reject if |
|---|---|---|---|---|
| 41679585 / PMID resolved; no PMC id | Retinol dehydrogenase 5 (SDR) L310delinsEV in cultured cells (species and cell line not in abstract) | ABSTRACT | Wild type is degraded in autophagy-lysosomes, the mutant relocates to the ER, is polyubiquitinated by the E3 AMFR (lysines 179 and 263) and degraded by the ubiquitin-proteasome pathway. | SDR example where the variant switches route (lysosome to proteasome). Reject if the same route holds for wild type. repo: 1 file (TABLE_D1_ADV356_AS_DELIVERED.md). |
| 17314322 | 11-beta-HSD2 | ABSTRACT | Proteasome degrades both misfolded mutant and wild type. | Proteasome in an SDR. repo: 8. |
| 40222685 | NSDHL | ABSTRACT | Hsp70 and Hsp90 required for optimal expression; authors suggest translation-stage effect. | HSP70/HSP90 client dependence in an SDR-family protein. repo: 0. |
| 14506246 / PMID resolved | Human SCAD (acyl-CoA dehydrogenase, not SDR) variants in cells | ABSTRACT | Variants stay bound to mitochondrial hsp60 longer, misfold, are degraded and aggregate. | Mitochondrial chaperone route for a non-SDR enzyme. repo: 0. |
| 15978546 / PMID resolved | Variant MCAD | ABSTRACT (title and journal read; abstract not printed in this session) | Differential degradation by the protein-quality-control proteases Lon and ClpXP. | Mitochondrial protease route, non-SDR; a WWOX mitochondrial pool, if real, would be exposed to such proteases. Reject if WWOX is not intramitochondrial. repo: 0. |
| 40114294 / 10.1080/15548627.2025.2480037 / PMC12282993 | SERPINA1 E342K (Z) alpha-1 antitrypsin in cells and mouse liver | ABSTRACT | Chaperone-mediated autophagy degrades the Z variant through a KFERQ-like motif and HSC70; the CMA activator AR7 promoted its clearance in vivo. | Precedent that a missense variant can be a CMA substrate and that pharmacology (an activator) can accelerate its removal, the opposite of rescue. Not an enzyme. repo: 0. |

For WWOX itself (held, not new): PMID 41124647 reports HSC70-dependent chaperone-mediated autophagy for the P252A variant; PMID 14695174 reports proteasome-sensitive truncated WWOX in cancer lines; PMID 16288044 links tyrosine-kinase Ack1 to polyubiquitination of Wwox.

### Topic 4. CMA and LAMP2A in the developing brain; CMA blockers selective for CMA over bulk lysosomal function

| PMID / DOI / PMC | Species, preparation | Depth | What it shows | Bears on? Reject if |
|---|---|---|---|---|
| 42446720 / 10.1007/s00018-026-06330-x / PMC13650094 | Mouse and rat embryonic cortex (E12.5 to E17.5, immunostaining); ex vivo cultured rat neural stem cells with shRNA knockdown and overexpression of LAMP2A | FULL TEXT (searched for species, stage and method; not read in full) | LAMP2A is present in neural progenitors and enriched in the neuronal lineage, rising as neurogenesis proceeds; CMA suppresses NOTCH1 signalling and promotes neuronal differentiation. | Positive evidence that CMA machinery is active in developing rodent cortex, so a CMA route is plausible for a neurodevelopmental WWOX variant. Reject if LAMP2A is low in WWOX-expressing neurons at the relevant stage. repo: 1 (only ADV-358 file). |
| 41358563 / PMID resolved | Adult mouse, excitatory-neuron Lamp2a deletion (commentary on a 2025 primary paper) | ABSTRACT | CMA remodels the synaptic proteome in a sex-specific way; reactivating CMA, genetically or pharmacologically, rescued synaptic dysfunction, seizure susceptibility and memory deficits in aged mice and Alzheimer models. | Adult, not developing; connects CMA to seizure susceptibility. repo: 0. |
| 35365237 / PMID resolved | Mouse neural retinal progenitor cells | ABSTRACT | HSC70 and LAMP2A upregulated on lysosomal activation in progenitors. | Progenitor CMA, retina not brain. repo: 0. |
| 37163909 / PMID resolved | Epileptic rats | ABSTRACT | Selective inhibition of mTORC2 raised LAMP2A in hippocampus and reduced neuronal injury. | CMA and epilepsy, adult-injury model. repo: 0. |
| 40490560 / 10.1038/s44321-025-00254-y / PMC12254369 | Human non-small-cell lung cancer cells, xenograft mouse | ABSTRACT | Authors state that CMA had so far been blocked only genetically or by global lysosomal inhibitors; compound CIM7, disrupting RAR-alpha/NCoR1, is reported as a CMA inhibitor without effect on macroautophagy. | Only a cancer-cell, single-lab claim of selectivity; no brain or neuron data. Reject as a tool for brain if no neuronal selectivity test exists. repo: 0. |
| 37311689 / PMID resolved | Human NSCLC cells | ABSTRACT | States that chemical CMA inhibitors had not been discovered; polyphyllin D disrupts HSC70-LAMP2A binding and also blocks a macroautophagy compensation axis. | Evidence that selectivity over bulk lysosomal function is not established. repo: 0. |

One-line answer: as of 2026-12-01 PubMed does not return a CMA blocker validated as selective in brain or neurons; the two 2025 candidates are cancer-cell papers, and one of them describes blocking macroautophagy compensation as well.

### Topic 5. Mapping of the WWOX mitochondrial-targeting region (UniProt 209-273; localisation reference PMID 14695174)

| Source | What was done | Depth |
|---|---|---|
| UniProt Q9NZC7 (REST record, 2026-12-01) | Region 209-273 "Mediates targeting to the mitochondria" carries an empty evidence list in the record (no PubMed citation attached to the feature). The subcellular-location note cites PMID 14695174 only for "partially localizes to the mitochondria". | Feature record read |
| 14695174 (Cancer Res 2003; no PMC; DOI not shown by the tool) | Immunoblot and immunohistochemistry of endogenous WWOX with new monoclonal antibodies; WWOX associated mainly with mitochondria in subconfluent human fibroblasts (KMS-6) and with the nucleus when confluent. No constructs, deletions or residues in the abstract. | ABSTRACT |
| 11058590 (J Biol Chem 2001; 10.1074/jbc.M007140200; no PMC) | Murine WOX1, "mainly located in the mitochondria, and the mitochondrial targeting sequence was mapped within the ADH domain"; release and nuclear translocation after permeability-transition triggers; stable transfectants in L929 cells. | ABSTRACT |
| 14555208 (2003 review) | States the p53/WOX1 complex translocates to mitochondria and nuclei. | ABSTRACT |

Finding: the 209-273 interval is not supported by 14695174 (an endogenous-localisation paper with no mapping at abstract depth). The mapping to the dehydrogenase domain traces to 11058590, an abstract that says "within the ADH domain" with no residue range, in murine cells, by (inferred, not read) deletion or fragment constructs. No paper found tests single residues; a Gln230 substitution has no mitochondrial datum. Reject the "buried inside the targeting segment, so localisation stays abnormal" inference if the mapping used domain-sized fragments and no residue-level test exists, which is what the abstracts allow. repo: 11058590 34 files, 14695174 64 files.

### Topic 6. WW-domain-only fragments and PPxY binding; any binding datum for an SDR-domain missense

| PMID / DOI / PMC | Species, preparation | Depth | What it shows |
|---|---|---|---|
| 24308844 / 10.1021/bi400987k / PMC3906126 | Human WWOX WW1 and WW2 recombinant fragments and ErbB4 peptides, biophysics | ABSTRACT | WW1 binds PPxY motifs alone; WW2 does not (a tyrosine replaces a signature tryptophan) but augments WW1 binding in the tandem. |
| 22634283 / 10.1016/j.jmb.2012.05.015 / PMC3412936 | Recombinant WW1 and WW2 with WBP1/WBP2 | ABSTRACT | WW1 binds PPxY ligands; WW2 does not; WW2 stabilises WW1. |
| 35716775 / 10.1016/j.jbc.2022.102145 / PMC9293652 | Recombinant WW1-WW2 tandem, NMR and calorimetry | ABSTRACT | WW2 raises affinity to dual-motif peptides; chaperone-like for WW1. |
| 25703206 / 10.1002/jmr.2419 / PMC4376589 | Recombinant WW1, WW2, tandem | ABSTRACT | Tandem binds more strongly than WW1 alone; allosteric lid. |
| 24550385 / 10.1074/jbc.M113.506790 / PMC3979411 | Human cells, mass spectrometry, phage display, GST pulldown | ABSTRACT | WW1 is the main interacting domain; WWOX is a substrate of ITCH (K63 ubiquitination), which moves it to the nucleus. |
| 36828035 / PMID resolved | Mouse knock-in of WW1 variant P47T | ABSTRACT | A WW1 missense that impairs PPxY interaction gives epilepsy and cerebellar degeneration in the mouse, i.e. WW1-domain binding is functionally required. |

Answer: WW-domain-only fragments bind PPxY partners independently of the SDR domain (WW1 does; WW2 does not alone). I found no published binding datum for a WWOX protein carrying an SDR-domain missense; the held repository notes treat the question as open (reject this "no datum" statement if a paper outside the PubMed query reports a pulldown with a Q230P or other SDR variant). Queries E42 and E44 returned 0 hits.

### Topic 7. Work on Gln230Pro, G137E-type SDR missense, or WWOX missense stability in neurons or iPSC-derived neurons

- Gln230Pro: only the patient-fibroblast western blot (29808465) and the first description of the variant in compound heterozygous patients (30853297, c.689A>C, p.Gln230Pro, Yemenite Jewish families). No neuron, iPSC, or protein-stability study of the variant itself in PubMed at 2026-12-01 (dated negative). Query "WWOX AND (Gln230Pro OR Q230P OR "p.Gln230Pro")" gave 1 hit (30853297); "WWOX AND "Gln230"" gave 1 hit (29808465).
- G137E-type: "WWOX AND (G137E OR Gly137Glu OR "p.Gly137Glu")" gave 0 hits (dated negative).
- Chaperone, heat shock or proteasome-inhibitor work on WWOX epilepsy variants: query gave 0 hits.
- Neurons or iPSCs: 42397075 (Brain 2026; PMID resolved; ABSTRACT) uses neural organoids from wild-type, CRISPR WWOX-knockout and patient-derived iPSCs; patient organoids showed milder phenotypes than knockouts (hyperexcitability, delayed differentiation), and gene therapy restored neuronal function; no variant-specific protein stability measured in the abstract. repo: 519 files. Also 42128308 (Neurobiol Dis 2026 review of WWOX in brain development; repo 111) and 33914858 (Wwox neuronal deletion; repo 566).
- Rule-out for the reader: the Q230P token query in the query log returned 113 hits because the string matches many unrelated papers; only the two named hits matter.

---

## Query log (all dates 2026-12-01)

Tool "MCP" = PubMed tool search_articles (hit count = total_count). Tool "EU" = NCBI E-utilities esearch with a generic client name (research-script/1.0), the same PubMed index. Counts are PubMed total counts.

| # | Tool | Verbatim query | Hits |
|---|---|---|---|
| M1 | MCP | short-chain dehydrogenase/reductase missense variant protein stability pharmacological chaperone | 0 |
| M2 | MCP | hydroxysteroid dehydrogenase missense mutation misfolding proteasome degradation rescue | 0 |
| M3 | MCP | retinol dehydrogenase RDH12 missense mutations protein stability degradation | 1 |
| M4 | MCP | ALDH2 Alda-1 chaperone mutant enzyme stability activity restoration | 0 |
| M5 | MCP | dehydrogenase deficiency missense chemical chaperone protein level increased but activity not restored | 1 |
| M6 | MCP | chaperone-mediated autophagy LAMP2A developing brain | 19 |
| M7 | MCP | Alda-1 ALDH2 mutant | 14 |
| M8 | MCP | RDH12 missense retinol dehydrogenase | 9 |
| M9 | MCP | HSD17B10 missense mutation | 15 |
| M10 | MCP | short-chain dehydrogenase misfolding chaperone | 3 |
| M11 | MCP | glucose-6-phosphate dehydrogenase variant structural stabilizer small molecule | 2 |
| M12 | MCP | acyl-CoA dehydrogenase misfolding chaperone | 8 |
| E1 | EU | "short-chain dehydrogenase/reductase"[Title/Abstract] AND missense[Title/Abstract] AND (chaperone[Title/Abstract] OR proteasom*[Title/Abstract]) | 0 |
| E2 | EU | "hydroxysteroid dehydrogenase"[Title/Abstract] AND missense[Title/Abstract] AND (degradation[Title/Abstract] OR misfolding[Title/Abstract] OR stability[Title/Abstract]) | 12 |
| E3 | EU | HSD3B2 AND missense AND (stability OR degradation OR expression) | 20 (top 8 ids listed, none opened) |
| E4 | EU | HSD17B3 AND missense AND (expression OR stability) | first call HTTP 429 (rate limit; recorded, not worked around), re-run once after pacing: 5 |
| E5 | EU | HSD17B4 AND missense AND (stability OR folding) | first call HTTP 429; re-run once: 0 |
| E6 | EU | "retinol dehydrogenase"[Title/Abstract] AND (mutant[Title/Abstract] OR missense[Title/Abstract]) AND (degradation[Title/Abstract] OR stability[Title/Abstract] OR protein level[Title/Abstract]) | 7 |
| E7 | EU | "pharmacological chaperone"[Title/Abstract] AND dehydrogenase[Title/Abstract] | 3 |
| E8 | EU | "chemical chaperone"[Title/Abstract] AND dehydrogenase[Title/Abstract] | 16 (top 8 ids listed; NSDHL 40222685 found here and via E-query below) |
| E9 | EU | DHRS AND missense AND (stability OR proteasom*) | first call HTTP 429; re-run once: 0 |
| E10 | EU | PHGDH AND missense AND (stability OR degradation) | 7 (not opened) |
| E11 | EU | dehydrogenase[Title/Abstract] AND mutant[Title/Abstract] AND (MG132[Title/Abstract] OR "proteasome inhibitor"[Title/Abstract]) AND (activity[Title/Abstract]) | 2 (both irrelevant) |
| E12 | EU | dehydrogenase[Title/Abstract] AND missense[Title/Abstract] AND "low temperature"[Title/Abstract] AND (activity[Title/Abstract]) | 1 |
| E13 | EU | dehydrogenase[Title/Abstract] AND ("protein level" OR abundance) AND ("not restored" OR "without restoring" OR "did not restore" OR "failed to restore") AND mutant[Title/Abstract] | 22 (noise) |
| E14 | EU | "pharmacological chaperone"[Title/Abstract] AND ("catalytically inactive" OR "no increase in activity" OR "without increasing activity") | 164 (noise; first 8 are lysosomal enzymes and PAH) |
| E15 | EU | ALDH2*2 OR "ALDH2 Glu504Lys" AND (degradation OR proteasome OR stability) | 76 (noise) |
| E16 | EU | "retinol dehydrogenase" AND (misfolding OR "endoplasmic reticulum" OR ERAD) AND mutant | 8 |
| E17 | EU | dehydrogenase[Title/Abstract] AND (phenylbutyrate[Title/Abstract] OR "chemical chaperone"[Title/Abstract]) AND (mutant[Title/Abstract] OR missense[Title/Abstract]) | 4 |
| E18 | EU | dehydrogenase[Title/Abstract] AND HSP90[Title/Abstract] AND (mutant[Title/Abstract] OR missense[Title/Abstract]) AND (degradation[Title/Abstract]) | 4 |
| E19 | EU | dehydrogenase[Title/Abstract] AND (missense[Title/Abstract] OR variant[Title/Abstract]) AND ("rescued protein" OR "rescue of protein" OR "protein rescue") AND activity | 22 |
| E20 | EU | MCAD[Title/Abstract] AND (K304E OR misfolding) AND (chaperone OR temperature) | 10 |
| E21 | EU | dehydrogenase[Title/Abstract] AND missense[Title/Abstract] AND "chaperone-mediated autophagy" | 0 |
| E22 | EU | dehydrogenase[Title/Abstract] AND missense[Title/Abstract] AND lysosom*[Title/Abstract] AND degradation[Title/Abstract] | 0 |
| E23 | EU | "short-chain dehydrogenase"[Title/Abstract] AND (HSP70[Title/Abstract] OR HSP90[Title/Abstract] OR HSC70[Title/Abstract]) | 2 (both irrelevant) |
| E24 | EU | NSDHL AND (proteasom* OR degradation OR HSP90) | 90 (noise) |
| E25 | EU | sepiapterin reductase AND missense AND (stability OR degradation) | 4 (clinical genotype papers, not read) |
| E26 | EU | "hydroxysteroid dehydrogenase"[Title/Abstract] AND (ubiquitin[Title/Abstract] OR proteasom*[Title/Abstract]) AND (mutant[Title/Abstract] OR mutation[Title/Abstract]) | 2 |
| E27 | EU | "chaperone-mediated autophagy"[Title/Abstract] AND (LAMP2A[Title/Abstract]) AND (neuron*[Title/Abstract]) AND (postnatal OR embryonic OR neonatal OR development) | 16 |
| E28 | EU | LAMP2A AND (cortex OR hippocampus OR brain) AND (age OR aging OR postnatal OR neonatal) | 28 |
| E29 | EU | "chaperone-mediated autophagy" AND (inhibitor OR blocker) AND (selective OR specific) AND (macroautophagy) | 30 |
| E30 | EU | AR7 OR CA77.1 OR "CMA activator" LAMP2A | 12 |
| E31 | EU | LAMP2A AND (neurodevelopment OR "neural stem" OR "developing brain" OR "brain development") | 5 |
| E32 | EU | "chaperone-mediated autophagy" AND review AND (selective AND inhibitors) AND (lack OR limitation OR absence) | 3 |
| E33 | EU | WWOX AND mitochondri* AND (targeting OR localization OR localisation) AND (domain OR region OR sequence) | 8 |
| E34 | EU | WWOX AND "WW domain" AND (PPxY OR "PY motif" OR "PPXY") AND (binding) | 13 |
| E35 | EU | WWOX AND (Gln230Pro OR Q230P OR "p.Gln230Pro") | 1 |
| E36 | EU | WWOX AND (missense) AND (iPSC OR "iPSC-derived" OR neuron*) AND (stability OR "protein level" OR degradation) | 2 |
| E37 | EU | WWOX AND (G137E OR Gly137Glu OR "p.Gly137Glu") | 0 |
| E38 | EU | WWOX AND "short-chain dehydrogenase" AND (missense OR mutation) AND (stability OR expression) | 10 |
| E39 | EU | WOX1 AND mitochondria AND (sequence OR domain OR deletion) | 12 |
| E40 | EU | WWOX AND mitochondria AND (deletion OR truncat* OR mutant) AND (localization OR targeting) AND (WW domain OR "SDR domain" OR "oxidoreductase domain") | 2 |
| E41 | EU | Chang NS[Author] AND WOX1[Title/Abstract] AND mitochondria | 11 |
| E42 | EU | WWOX AND (SDR OR "short-chain dehydrogenase") AND (missense OR variant) AND (WW domain) AND (binding OR interaction) AND (loss OR retain*) | 0 |
| E43 | EU | WWOX AND (p.Gly372Arg OR G372R OR "Pro47Thr" OR P47T) AND (protein OR stability) | 1 |
| E44 | EU | WWOX AND missense AND (HEK293 OR "COS-7" OR HeLa) AND (overexpress* OR transfect*) AND (stability OR degradation OR "protein level") | 0 |
| E45 | EU | WWOX AND (iPSC OR "induced pluripotent") AND (neuron* OR neural) AND (patient OR variant OR knockout) | 1 |
| E46 | EU | WWOX AND (proteasome OR lysosome OR ubiquitin*) AND (degradation) AND (variant OR mutant OR missense) | 4 |
| E47 | EU | WWOX AND (organoid OR iPSC OR "stem cell-derived") AND (neuron* OR neural OR cortical) | 5 |
| E48 | EU | WWOX AND "Gln230" | 1 |
| E49 | EU | WWOX AND ("c.688A>C" OR "p.Q230P" OR "Q230P") | 113 (noise) |
| E50 | EU | WWOX AND (epilepsy OR WOREE OR SCAR12) AND (chaperone OR "heat shock" OR HSP70 OR HSP90 OR proteasome inhibitor) | 0 |
| E51 | EU | dehydrogenase[Title/Abstract] AND mutant[Title/Abstract] AND (MG132[Title/Abstract] OR bortezomib[Title/Abstract] OR "proteasome inhibition"[Title/Abstract]) AND "protein level"[Title/Abstract] AND (inactive[Title/Abstract] OR "no activity"[Title/Abstract] OR "enzymatic activity"[Title/Abstract]) | 0 |
| E52 | EU | (dehydrogenase[Title/Abstract] OR reductase[Title/Abstract]) AND ("protein stabilization" OR "stabilized protein" OR "increased protein") AND ("not restore" OR "did not restore" OR "without restoring" OR "failed to restore" OR "no recovery" OR "remained inactive") AND missense | 1 (irrelevant) |
| E53 | EU | ALDH2*2 AND (protein level OR "protein stability" OR degradation) AND Alda-1 AND (increase* OR stabil*) | 0 |
| E54 | EU | "Rossmann" AND missense AND (misfolding OR "protein stability") AND (rescue OR chaperone) AND dehydrogenase | 0 |

Other retrievals: PubMed tool get_article_metadata for the nine Part A PMIDs; convert_article_ids (one batch returned API_ERROR, re-run once with a smaller batch, which succeeded); PMC full text for PMC9713282 (read) and PMC13650094 (saved to the tool-result file and searched by keyword for species, stage and method, not read end to end); UniProt REST record Q9NZC7 (HTTP 200, saved to `/home/desktop/.claude/jobs/a530b4d9/tmp/d2_raw/uniprot_Q9NZC7.json`); E-utilities esummary and efetch for titles and abstracts. No 403 and no challenge page was met; the only blocks were three HTTP 429 rate-limit replies (E4, E5, E9), each recorded and re-run once after pacing, not circumvented.

Scripts: `/home/desktop/.claude/jobs/a530b4d9/tmp/d2_scripts/es.py`. Raw: `/home/desktop/.claude/jobs/a530b4d9/tmp/d2_raw/` (UniProt JSON and one DOI listing).

Repository greps, all read-only, as above. New-versus-held: everything in Part A is held except 22160715, 24312699, 24064216, 32954282 and 26681765, which are new to the repository by PMID, DOI and PMC id. In Part B, 40222685, 17925390, 26545797, 36563763, 29229831, 14506246, 15978546, 24718418, 37257730, 38066190, 32876354, 25356417, 31654490, 41358563, 37311689, 40490560, 40114294, 37163909, 35365237, 25681554 and 16269441 returned 0 files by PMID and by DOI.

## Not verified

- No full-text read of the abstract-only Part B papers (all except the two PMC texts named in the query log); every "bears on" cell rests on abstracts and my inference.
- Cell-line identity for NSDHL (40222685) and RDH5 (41679585) and whether NSDHL activity was measured are not in the abstracts.
- The UniProt 209-273 entry's actual origin (no evidence code in the record); 11058590's construct design (abstract only).
- Regulatory outcome of the arimoclomol trial (not in abstract).
- DOI or PMC id not captured for 29808465, 41124647, 40222685, 17314322, 28859874, 28888424, 26545797, 37257730, 32876354, 41679585 and several other Part B rows (convert_article_ids returned no PMC id for the ones I tested: 40222685, 41679585, 17925390, 28859874, 28888424, 37311689, 17314322); the repository DOI grep for the 0-file rows used DOIs from E-utilities esummary.
- Mouse n for 32954282 and per-group n for 22160715, 24312699, 24064216, 26681765.
- Whether the E3, E10 and E25 hit lists contain relevant SDR rescue papers: top ids listed, not opened.

NOT DONE / not reachable: bioRxiv/medRxiv and non-PubMed sources; full text of 40222685 (no PMC id), 41679585, 17314322, 28859874, 11058590 and 14695174 (no PMC id); the end-to-end read of PMC13650094; DOI resolution of the ten PMIDs listed above; a head-to-head search for LAMP2A protein level in human fetal brain beyond the queries logged; any check of Danon-disease (LAMP2 isoform) literature; any assessment of the regulatory outcome of the arimoclomol programme.
