# Can ATP availability and GCL assembly constrain the same reaction?

26 December 2026 · WOREE research · Review 8 · [Glial challenge](astrostate.md) · [Decision history](../resilience_combinations/README.md)

**Decision.** Strengthen NAC plus sulforaphane as a comparison of cysteine supply against inducible synthesis capacity. Retain the initial tie. Test the modifier protein in glia and hippocampus before treating this as a neuronal liability. The strongest challenge is that excitatory Wwox RNA does not reproduce the relative loss of the modifier. The public Atlas GCLM topic led to glial sulforaphane data. Here we re-examine the two subunits within the same samples.

## First ask which transcript was counted

**Tissue result.** We calculated the geometric mean of within-library Gclm/Gclc ratios, loss divided by control, from [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), PMID 33914858. Four contrasts in one study family cannot supply four independent studies.

| Mouse tissue, loss / control libraries | All | Coding | Coding length floor | Reference pair | Reference pair omission range |
|---|---|---|---|---|---|
| Synapsin hippocampus 3 / 2 | 0.733 | 0.441 | 0.649 | 0.663 | 0.541–0.814 |
| Nestin hippocampus 2 / 2 | 0.639 | 0.416 | 0.557 | 0.632 | 0.610–0.654 |
| Constitutive hippocampus 2 / 3 | 0.817 | 0.761 | 0.837 | 0.897 | 0.831–0.937 |
| Synapsin cortex 3 / 4 | 1.278 | 0.704 | 1.032 | 1.098 | 0.953–1.303 |

**Failed cortical transfer.** One processed transcript, ENSMUST00000137540.1, dominates all-transcript cortical Gclm estimates (221.1 to 291.9 mean TPM). Restricting to coding models still counts ENSMUST00000199699.4 (9.97 to 2.31 TPM). Its entire 292-base length cannot encode the 274-residue [mouse GCLM reference](https://www.uniprot.org/uniprotkb/O09172/entry). Dropping models shorter than three times the respective protein lengths removes the cortical decrease. The same check uses 637 residues for [GCLC](https://www.uniprot.org/uniprotkb/P97494/entry). A length floor cannot verify an intact coding frame. The reference pair uses the two UniProt-linked Ensembl stems in release 92, ENSMUST00000029769 and ENSMUST00000034905. Weighting length-compatible TPM by deposited effective length leaves the cortical estimate at 1.057 and Synapsin hippocampus at 0.660. This proxy cannot reconstruct fragment counts. The single-reference contrast is invariant to fixed length factors.

**Human check.** [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), PMID 34268881, four KO and two WT organoid libraries. GCLM/GCLC fell to 0.774 (omissions 0.732–0.828). All eight cross-group pairs had the same sign but share six libraries. A gene table cannot distinguish the mouse transcript alternatives. Bulk CPM changes of 0.885 and 1.144 become 1.273 and 1.645 relative to neuronal markers. Neither subunit's absolute abundance is established.

**Cell counterexample.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), PMID 33914858. P17 hippocampal excitatory folds of the ratio were 1.164 with marker matching, 1.081 with stricter selection and 1.072 with state matching. In the astrocyte gate the ratio was 0.382, driven by Gclc at 2.701 with Gclm 1.033. Sparse counts, one pool per arm and the [lineage discrepancy](astrostate.md) limit attribution. This could reflect more catalytic subunit without any loss of assembled enzyme.

**Independent model.** In the [postnatal mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb), PMID 42039528, hippocampal glutamatergic profiles with Wwox guides yielded relative Gclm/Gclc of 1.263 and 0.994 against the two shared references. Nfe2l2 guides gave 0.791 and 0.755. This weakens a general neuronal NRF2-loss interpretation. The two references share guide observations and regional support is limited.

## Why measure energy and antioxidant demand together?

**Biochemical bridge.** Recombinant mouse GCLC alone versus GCLC with GCLM gave apparent ATP Km of 5.0 versus 0.87 mM, with catalytic turnover 1.9 versus 8.2 per second. Cysteine Km showed no significant difference ([PMID 16081425](https://www.sciencedirect.com/science/article/pii/S0021925820789593), Tables 1–2 and Eq. 1). In a different human recombinant assay the corresponding ATP Km values were 2.68 and 0.44 mM ([PMID 21657237](https://pmc.ncbi.nlm.nih.gov/articles/PMC3142541/), wild-type rows, Tables 1–2). This supports an enzyme-level interaction between assembly and ATP sensitivity. It cannot give a cellular ATP threshold.

**Model challenge.** With fixed 3 mM GSH in the published mouse equation, a hypothetical ATP change from 3 to 2.7 mM retains 95.8% of the starting free-enzyme rate and 97.9% of the bound rate. A fall from 3 to 1 mM retains 56.0% versus 72.1%. Even 10% bound in the simplified mixture gives 68.1% retention. If GSH also falls from 3 to 1 mM in the larger ATP change, feedback relief reverses the relative ordering (113.5% and 97.0% of each starting rate). The free rate is still much smaller in absolute terms. In the human illustration, ignoring possible substrate inhibition gives 51.4% versus 79.6% retention for the larger change. Adding a sensitivity term for the authors' reported possible inhibition can even change the sign of a rate change. No in vivo concentrations, protein fractions or actual flux were inferred. The scenarios explain why measuring ATP alone could misclassify the bottleneck.

Mouse calculation uses turnover × ATP divided by [Km × (1 + GSH/Kis) + ATP × (1 + GSH/Kii)] for each form. The human sensitivity uses ATP divided by [Km + ATP + ATP²/Ki], optionally dropping the last term. The reported human substrate inhibition data were not shown. Variations of Km use the reported spreads as scenarios, without a probability interpretation. These one-substrate curves assume availability of the other substrates and ignore transport. No scaling from RNA.

## Does the partner address the problem?

**Opposing glial perturbations.** In unstimulated primary mouse astrocytes carrying complete Nrf2 loss, both GCL subunits fell at RNA and protein level. With partial loss, xCT RNA decreased without detectable loss of transporter activity ([PMID 39859401](https://pmc.ncbi.nlm.nih.gov/articles/PMC11765531/), Figs. 1–3). Wwox astrocyte profiles lack that combined subunit pattern. A different experiment found 34% more astrocytic GCLM immunofluorescence after seven days with neurons. Blocking activity interfered with the thiol response ([PMID 30043519](https://pmc.ncbi.nlm.nih.gov/articles/PMC6185788/), Figs. 3D–E, 4B and 5C). Altered neuronal input is a rival cause of altered glial synthesis.

**Sulforaphane.** In the [same neonatal mouse astrocyte tracks](sfn.md), PMID 37549281, Gclm increased more than Gclc. Relative induction was 1.596 without cytokines and 1.572 with cytokines. All four active/control track pairings exceeded 1.52 for the full gene bodies. End trimming retained the direction. Nascent RNA cannot establish assembly or functional correction. These shared tracks also show the potential xCT cost.

**NAC counterexample.** In developing Gclm-null mice, NAC normalized several cortical metabolites including glutamine and glutamate at P20 without a detected brain GSH increase ([PMID 21945305](https://cibm.ch/wp-content/uploads/Duarte-Kulak-et-al-Biol-Psy-2012-fin.pdf), Fig. 1A, Table 1 and Discussion on GSH levels). Basal pool size and challenged flux differ. A broader neurochemical improvement cannot validate glutathione synthesis as the mediator.

**Decision test.** Resolve cell-specific free GCLC and assembled GCL, cysteine availability and new gamma-glutamylcysteine before measuring new GSH. Compare the singles with the pair at matched work and glucose. If NAC restores cysteine but the first product lags under load, ask whether glial conditioning changes assembly and flux at the same ATP and GSH. If the first product rises and GSH does not, examine GSS, glycine, recycling and export. If the difference disappears when energy recovery is matched, prioritize the existing pyruvate plus NAC comparison. Reject a functional gain accompanied by a larger extracellular glutamate burden, delayed maturation or impaired first output.

## Reproduction

Targeted primary passages and published tables, descriptive post hoc RNA comparisons and scenario analysis. From the [existing cache](pgd.md), D is this directory and OUT a separate empty directory.

```sh
python3 -B "$D/gclreserve.py" "$OUT"
python3 -B "$D/gclreserve_length.py" "$OUT"
python3 -B "$D/gclreserve_kinetics.py" "$OUT"
```

[Within-library contrasts](gclreserve_tissue.tsv) · [Biotypes](gclreserve_parts.tsv) · [Transcript estimates](gclreserve_transcripts.tsv) · [Length sensitivity](gclreserve_length.tsv) · [Cells and intervention](gclreserve_cells.tsv) · [Mouse model](gclreserve_mouse.tsv) · [Human sensitivity](gclreserve_human.tsv). Cell summaries are ratios of matched means using previous [P17](nrfwindow_transfer.tsv), [mosaic](pgd_guides.tsv) and [astrocyte](sfn_rna_folds.tsv) outputs. No pseudocounts or independent-replication claims.
