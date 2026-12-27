# WOREE | Does a mitochondrial transcript identify a redox bottleneck?

2026-12-27T05:13:30Z · Research cycle 76 · Public evidence · No clinical use

Challenge the Nnt observation against other genes, animals and human material. Determine how substrate choice, transmitter demand and chemical identity could each reverse a decision.

Lead compared backgrounds within mouse, transferred the question to two independent model families and checked the chemical constants in Figure 2d. Keplero assessed directional uncertainty, SCI_CODEX challenged the functional denominator and Galeno evaluated monomethyl fumarate. A simple reduction of first-train output is a rival to any putative recovery benefit.

## A · Test specificity and transfer

**The mouse contrast survives several mitochondrial denominators.** At five bands, Pvalb Nnt was 0.711 relative to Mdh2, Ogdh, Sdha and Ndufs1, 0.746 relative to Vdac1 and Tomm20, and 0.789 relative to Sdhb, Uqcrc2, Atp5a1 and Cox5a. Raw Sirt3 and Slc25a51 folds were 0.993 and 0.924. The same mosaic. Mitochondrial content, Nnt alleles, protein and reaction direction cannot be inferred. [Denominators and litter omissions](cycle76_matrix.tsv). These are nuclear-encoded markers. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**A selective lesion of Pvalb cells is less supported.** Comparing the first normalized Nnt statistic in Pvalb with the same measure in other GABA classes on shared mouse support gave 0.981 with a central resampling range of 0.679–1.589. Versus glutamatergic cells it was 0.761 with 0.570–1.140. Eight litters, overlapping controls and post hoc selection. The data also fit a change shared across several classes. [Same-mouse contrasts](cycle76_shared.tsv). [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**Two mouse regions and a human organoid comparison do not agree.** Relative to the four-gene mitochondrial panel, P17 neuronal deletion gave 0.658 in hippocampus and 0.621 in cortex. WiBR3 human organoids gave 1.206. Relative to CS, VDAC1 and TOMM20, organoids gave 1.017 with a single-library omission range of 0.971–1.067. P17 mouse hippocampus 3 versus 2 and cortex 3 versus 4, both from one study. Human organoids 4 versus 2 libraries of one background. Model composition and timing differ. [All tissues](cycle76_bulk.tsv) and [label sensitivity with a synaptic reference](cycle76_assignments.tsv). Mouse PMID 33914858. No conserved human decrease established. [PMID 34268881](https://pubmed.ncbi.nlm.nih.gov/34268881/) · dataset only.

## B · Can changing substrate reverse the expectation?

**The brain mitochondrial phenotype depends on respiratory conditions.** Mouse brain mitochondria lacking NNT showed slower peroxide removal under restricted substrate supply. A genotype difference in release was not apparent during ADP phosphorylation. With rotenone, the synaptosome comparison depended on whether the substrate was glucose, lactate or a mixture. Figures 2–4 and 6. These conditions do not isolate added pyruvate. No matched firing, inhibitory output or direct reverse flux measurement. Compare substrates at constant glucose and verify matrix entry, ATP, NADH, NADPH and membrane potential separately. [PMID 30281804](https://pubmed.ncbi.nlm.nih.gov/30281804/) · queried not full read.

**NNT direction cannot be assigned from a low membrane potential alone.** Cardiac overload provides precedent for NADPH consumption through reverse operation. In a neural context preserved ATP with worse matrix redox recovery could motivate a directional flux test. Cardiac precedent only. Neither a transcript nor a pool change establishes reverse operation in an interneuron. An improvement that persists without NNT requires another mechanism.  [PMID 26256392](https://pubmed.ncbi.nlm.nih.gov/26256392/) · abstract only.

## C · Challenge an apparent second response

**The glutathione pathway can change transmitter availability.** In cortical neurons GCL inhibition lowered glutathione, raised intracellular glutamate and increased miniature excitatory event frequency. Sulforaphane changed the two metabolites in the opposite direction. Figures 1–2 and supplementary results. The electrophysiology with inhibition cannot establish an inverse functional effect of the inducer. Intracellular glutamate is distinct from ambient extracellular glutamate.  [PMID 30692251](https://pubmed.ncbi.nlm.nih.gov/30692251/) · queried not full read.

**A larger paired response ratio can be driven by loss of the first response.** NAC reduced initial excitatory transmission and increased the paired ratio under one condition in rat accumbens. In the cystine comparison, reported relative means of 0.88 and 1.11 would multiply to 0.977. Figures 2–3 and 5. Arithmetic illustration only. Multiplying group means cannot reconstruct paired second responses. Receptor context and concentration matter. Require absolute second-train inhibition per verified axonal spike, first output, spontaneous activity, excitatory responses and ambient glutamate together. [PMID 22137594](https://pubmed.ncbi.nlm.nih.gov/22137594/) · queried not full read.

## D · Resolve the active fumarate species

**Direct reaction with NAC differs sharply between parent and metabolite.** Figure 2d gives 0.52 and 0.007 per molar per second for DMF and MMF. Holding free NAC at a hypothetical 10 micromolar for one hour gives estimated direct losses of 1.855 and 0.025 percent respectively. Idealized constant NAC, pH 7.4, no other thiols, metabolism or compartmentalization. A CSF reference is not intracellular exposure. [Calculation](cycle76_rates.tsv). Use the untagged compounds, not the tagged probes. [PMID 36493513](https://pubmed.ncbi.nlm.nih.gov/36493513/) · queried not full read.

**An alternative explanation survives even if direct thiol loss is small.** In mixed hippocampal cultures MMF reduced hyperexcitability-related oxidative injury via a pathway reported as glutathione-independent, with lower glycolytic capacity. Cell culture exposure and time cannot establish GSR engagement at human central concentrations. A reduction in injury is distinct from preserved inhibitory output.  [PMID 36521578](https://pubmed.ncbi.nlm.nih.gov/36521578/) · abstract only.

## Reproducibility and next questions

[Mosaic code](cycle76.py) takes the same cache and output arguments as cycle 75 with [feature hashes](cycle76.sha256). Scale within each arm and divide by the mean control value for each gene before combining folds geometrically. Match on the smaller shared weight per animal. Resample whole litters 20000 times with fixed weights. [Tissue code](cycle76_tissue.py) uses the cycle 62 sources and an output directory. [Reaction code](cycle76_rates.py) takes an output directory. Next challenge glutamate diversion against reduced release and early work loss. Verify whether the two joint leaders would survive comparison on actual inhibitory output.

## Decision and delivery review

Retain a substrate-dependent matrix question in mice. Drop any claim of a general human NNT decline. Weaken the fumarate pair for the specific GSR mechanism while retaining it as a control.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + Dimethyl fumarate (prescription drug) | Weakened | Hold → Hold | Hold → Hold (H) | Hold. The chemistry objection weakens for MMF, while exposure to parent and metabolic benefit in the target remain unverified. |
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Stable | 1 → 1 | 3 → 3 (B) | No central dosing inference follows from the exposure model for a different inducer. |
| Nicotinamide (NAM) (supplement) + Pyruvate (metabolic substrate) | Stable | 1 → 1 | 9 → 9 (C) | No new evidence that the components reach the relevant mitochondrial pool together. |

[Decisions](cycle76_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.76.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.76.json)
