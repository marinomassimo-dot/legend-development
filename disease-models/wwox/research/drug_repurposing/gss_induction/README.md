# Can γ-glutamylcysteine induce full-length GSS after WWOX loss?

**Decision.** Keep γ-glutamylcysteine (γ-GC) as a test of substrate delivery and inducibility. The evidence for restoring the canonical glutathione synthetase (GSS) product is weaker. Prioritize a contrast between cortex and hippocampus before combining mechanisms. No γ-GC challenge, neural free exposure, enzyme activity or seizure benefit was measured in these WWOX series. Research only.

**Atlas route.** SCI_CODEX checked finding:neuronal-gss-induction at af0560cf968eb0204360d6a88e30befdfe5f0844 against Fig. 4 and Table S1 below. The assay audit changes the interpretation of that node. The same rat signal can come from several transcripts. The [preceding product analysis](../neuronal_gss/README.md) supplies the frozen mouse estimates. Tissue, nuclei and organoid summaries below replay the preceding public Gene Compass work. The selection control, assay mapping and recovery scenarios extend it. No independent biological replication by reanalysis.

## What remains measurable before treatment?

**Upstream availability.** In [P17 hippocampal nuclei](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) after neuronal Wwox deletion, 313 control and 208 loss excitatory-enriched nuclei overlap in 63 strata. Matched loss/control ratios are Prkce 1.104, Gclc 0.713, Gclm 0.612 and Gss 0.394. Only 5 control and 2 loss Nfe2l2 UMIs were observed. One pool per genotype. Prkce RNA persists. PKCε activation, nuclear NRF2 and the ability to respond remain unknown.

**Selection control.** Further matching on Prkce count bands brings Gss to 0.534. Exact counts yield 0.839 among 100 and 86 nuclei with just 11 and 8 Gss UMIs. Keeping these same nuclei and weighting only by the original state strata gives 0.970. Selection alone substantially attenuates the initial contrast. This cannot establish mediation by PKCε. See [conditional](conditional.tsv), exc 2 state, PKCbin, PKCexact and PKCsupport.

**Glial rival.** In the alternative astrocyte gate (at least two of Gja1, Slc1a3, Glul and Sox9), 203 control and 185 loss nuclei give Nfe2l2 0.409 and Gss 3.077 with 5 vs 16 Gss UMIs. Sparse, secondary cell state and compositional effects remain plausible. Glia are bystanders in this neuronal deletion model. The RNA directions can diverge even within a gate.

**Regional check.** Total RNA geometric ratios for Prkce / Nfe2l2 / Gss / six response genes are 0.645 / 0.762 / 0.677 / 0.823 in [P17 hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) (3 loss, 2 controls), 0.824 / 0.721 / 1.080 / 0.989 in [P17 cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) (3, 4), and 0.806 / 0.753 / 1.121 / 1.047 in [human cerebral organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) (week 15, 4, 2 retained libraries). Human gene counts cannot resolve the mouse products. The response summary excludes Gss and averages log expression of Nqo1, Hmox1, Srxn1, Txnrd1, Gclc and Gclm. This is a shared stress program with several regulators. Total Nfe2l2 decline alone fails to predict its output.

## Can the published induction experiment identify the product?

**Transfer.** [Rat ischemia and PC12 study](https://www.mdpi.com/2076-3921/11/9/1653), Figs 4–7. In PC12 cells following deprivation and reoxygenation, γ-GC at 3.5 mM increased the GSS band at 8 and 12 h. PKCε phosphorylation increased at 12 h. ε-V1-2 attenuated NRF2 nuclear translocation and ML385 attenuated the GSS and glutathione responses (n=3 reported). These are separate inhibitor observations in a transformed line. Neither selective direct binding of γ-GC nor a complete causal chain in WWOX neurons follows. Viability also changed. Rat cortex at 24 h includes mixed cells and survival effects.

**Assay identity.** [Supplementary Table S1](https://www.mdpi.com/article/10.3390/antiox11091653/s1), Gss row, [NM_012962.1](https://www.ncbi.nlm.nih.gov/nuccore/NM_012962.1). The 247 nt product is identical across all three checked Ensembl GRCr8 rat cDNAs. In the 474 aa reference it spans residues 266–348. Fig. 4A,D,F and Fig. 6A show a 52 kDa band compatible with that product. Predicted unmodified masses of 52.34 and 51.51 kDa for the 474 and 463 aa models make its identity unresolved. The 524 aa model predicts 57.34 kDa. The reference models need not all be expressed. See [mapping](rat_assay.tsv) and [versioned inputs](rat_sources.tsv). Rat transcripts cannot certify a mouse or human splice rescue.

**External challenges.** [Human promoter](https://pmc.ncbi.nlm.nih.gov/articles/PMC1198932/), Fig. 3B, NRF2 overexpression increased reporter activity to 168% of control in Chang cells. NRF1 also increased it. [Mouse astrocytes](https://pmc.ncbi.nlm.nih.gov/articles/PMC6185788/), Fig. 6C, neuronal co-culture increased NRF2 occupancy at the Gss regulatory element 1.8-fold. [Bell et al.](https://pubmed.ncbi.nlm.nih.gov/25967870/), abstract, describe repression of Nrf2 in maturing mouse cortical neurons. A glial response could dominate a mixed preparation. None establishes selective production of a long transcript.

## How much could a common transcriptional increase accomplish?

**Product distinction.** Mouse Ensembl 92 Gss-201 encodes all 474 residues of P51855. Gss-203 encodes residues 70–474 and its activity remains open. A 135 nt exon present in 201 and absent from 203 also occurs in 206, 207 and 209. Hippocampal Syn loss/control is 0.515 for the sum containing that exon versus 0.021 for 201 alone. Neither a shared exon nor a common downstream signal certifies intact molecules. This is a calculation from transcript estimates, not measured junction counts.

**Recovery scenarios.** Let L denote mean Gss-201 TPM and T the sum of mean Gss-201 and Gss-203 TPM. Set T in loss tissue to the control amount in both scenarios. Scaling all existing transcripts within this pair proportionally gives (L_loss/T_loss)/(L_ctrl/T_ctrl) of reference L. Adding the missing RNA at the control long fraction, keeping the initial molecules unchanged, gives L_loss/L_ctrl + 1 − T_loss/T_ctrl. These are arithmetic scenarios at a fixed library denominator. No drug fold or intracellular kinetics are assumed.

| P17 bulk loss vs control | Libraries loss/control | L ratio | T ratio | Long share control → loss | Long after proportional scaling | Long after control-like addition |
|---|---:|---:|---:|---:|---:|---:|
| Neuronal deletion, hippocampus | 3/2 | 0.021 | 0.339 | 32.1% → 2.0% | 6.2% | 68.2% |
| Neuronal deletion, cortex | 3/4 | 0.805 | 0.793 | 68.7% → 69.8% | 101.5% | 101.2% |
| Progenitor-lineage deletion, hippocampus | 2/2 | 0.608 | 0.434 | 35.6% → 50.0% | 140.3% | 117.5% |
| Global deletion, hippocampus | 2/3 | 0 | 0.591 | 9.1% → 0% | 0% | 40.9% |

**Sensitivity.** In neuronal deletion hippocampus, 47.5% of the added pair would have to be 201 to reach the original L. Omitting one library gives 31.6–74.0%, with recovery of 0–12.1% under scaling and 61.2–77.2% under control-like addition. Two of three loss libraries have zero assigned 201. Only [91/1889 potential 75 nt windows](../neuronal_gss/windows.tsv) distinguish 201 within the gene. Small groups, allocation error, cell mixture, alternative starts and RNA stability can explain the apparent regional contrast. Omission ranges cannot quantify these biases. No inference of a splicing defect or confirmed neuronal loss of protein.

## Which result changes the decision?

**Discriminator.** In matched WWOX loss and reference neurons with and without astrocytes, compare γ-GC with vehicle and NAC, retaining a separate NRF2-responsive control. Compare nuclear NRF2 and PKCε engagement, intact full-length RNA, canonical protein confirmed by end-specific peptides plus intact size, GSS activity, newly synthesized glutathione and repeated evoked recovery at matched viable-cell number and work. A rise in common RNA without canonical protein or active synthesis weakens the long-product route. A gain in synthesis without induction retains substrate delivery. Benefit confined to co-culture favors glial support. A drop in peroxides alone could involve [direct GPX1 use](https://pmc.ncbi.nlm.nih.gov/articles/PMC3316877/), Fig. 2e. [Gss heterozygous mice](https://pubmed.ncbi.nlm.nih.gov/21802407/), abstract, retained basal glutathione despite half the enzyme activity. Preserved resting levels cannot resolve a reserve deficit.

## Replay

Python 3 and NumPy. Run from this directory. FILES denotes the public LEGEND files cache. Use [the previous inputs](../neuronal_gss/README.md) and the committed product_samples.tsv in that sibling directory. The last command retrieves missing public FASTA references into an external cache. Check hashes against the committed TSVs for release drift.

    python3 -B tissue.py "$FILES"
    python3 -B nuclei.py "$FILES"
    python3 -B conditional.py "$FILES"
    python3 -B test_bridge.py "$FILES"
    python3 -B assay.py "$CACHE"

Wwox tissue TPM, organoid CPM and within-pool weighted nuclear UMIs have separate denominators. Nuclei use at least 500 UMIs, two of Slc17a7, Camk2a, Satb2, other lineage exclusions and matched depth, Dcx/Sox11, Calb1, Prox1, Wfs1 and Grik4 indicators. Each stratum receives the smaller arm size. Analyses are descriptive, post hoc and use no pseudocount. Zero assignment cannot establish absence. Access was targeted to cited results, figures, reference sequences and public tables. Atlas links are documentary. No therapeutic rank or individual information.
