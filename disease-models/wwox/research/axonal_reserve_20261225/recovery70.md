# WOREE | Does the kinase balance reverse in cells from the same mice?

2026-12-27T04:03:08Z · Research cycle 70 · Public evidence · No clinical use

Could an opposing Lamp5 and Sst RNA contrast reflect sampling across animals? Would a thiol-sensitive loss of enzyme activity or a postsynaptic problem change the compound comparison?

The starting expectation was that the difference between inhibitory classes would weaken when compared within mouse. Lead restricted the same perturbation screen to shared animal support and challenged the scale. Keplero separated protein locations, SCI_CODEX considered postsynaptic alternatives and Galeno evaluated the evidence for preserving enzyme activity.

## A · Match both classes within the same mice

**Opposing class contrasts persist with identical mouse weights.** At five depth bands, using 18 mice in eight litters with matched weight 22 per class per arm, the Ckmt1 to Ckb ratio relative to controls was 0.641 in predicted Lamp5 and 1.529 in Sst. The latter divided by the former was 2.386 versus 2.180 on separate support. One mosaic screen. Molecular labels can depend on cellular state. This is a relative expression contrast and cannot identify an enzyme defect. [Class contrasts](cycle70_classes.tsv). Components were 0.710 and 1.108 for Lamp5, 1.181 and 0.772 for Sst, each compared with the mean of two control arms. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**The magnitude is sensitive to detection versus abundance.** The common-mouse contrast for mean CPM ranged from 2.221 to 2.406 across three depth choices. Omitting each litter in turn at five bands left 1.910–2.792. With weighted counts it was 2.029 and with detection fractions 1.265. Resampling only eight litters gave broad descriptive central 95% ranges of 1.226–4.945, 0.984–3.834 and 0.913–2.281 respectively. Post hoc, fixed support, unadjusted for gene and class selection. [Omissions](cycle70_omit.tsv). Detection prevalence alone is a weaker explanation than a shift in the distribution of detected counts. Check the influence of individual high-count cells. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## B · Can other perturbations produce the same two directions?

**A rare joint contrast does not establish a unique mechanism.** At five depth bands on common mouse support, 22 of 510 other guide targets had Lamp5 as low and 9 had Sst as high. None matched both extremes and 2 reached the same ratio of ratios. With wider support tolerance, Camk2b and H3f3a reached both thresholds among 1216. Changing to ten bands and the original tolerance allowed Ephb1 to reach both. Different perturbations draw on different matched mice and share controls. No mechanistic relation to the named targets follows. [Reference distributions](cycle70_background.tsv). A similar ratio could reflect a single altered class. Retain the two component directions separately. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## C · Require the relevant protein in the relevant compartment

**Protein localization differs between the neuronal body, terminals and glia.** In human tissue, brain-type creatine kinase overlapped with parvalbumin and glial staining. In cerebellar glomeruli mitochondrial kinase overlapped with vesicular transporter markers where cytosolic kinase did not. Figures 3 and 5. Different circuits. This cannot identify either protein specifically in Lamp5 or Sst terminals. Require kinase protein per identified terminal, mitochondrial content and separate glial signal. [PMID 23715059](https://pubmed.ncbi.nlm.nih.gov/23715059/) · queried not full read.

**Loss of cytosolic kinase can alter organelle recruitment.** The mobile fraction of mitochondria rose from 10.5% to 14.1% in neurons lacking brain creatine kinase. Figure 4C. A mobility difference alone does not demonstrate compensation or restoration of ATP at an active synapse. Measure local residence and delivery separately from total mitochondrial abundance. [PMID 18662381](https://pubmed.ncbi.nlm.nih.gov/18662381/) · queried not full read.

**A smaller inhibitory response can originate across the synapse.** A dominant-negative kinase changed a chloride-sensitive readout with KCC2 in a heterologous model. The cortical neuronal test used a nonselective inhibitor. Earlier receptor work also permits a decline in conductance at preserved chloride. The previously reviewed KCC2 and local glycolysis results are reused alternatives. The mosaic comparison concerns the inhibitory source cell, not a measured postsynaptic recipient. Separate native reversal potential, conductance and transmitter output before attributing an impaired late response to the presynaptic kinase. [PMID 16336223](https://pubmed.ncbi.nlm.nih.gov/16336223/) · abstract only.

## D · Test whether the enzyme can still be protected

**NAC limited oxidative inhibition in cytosolic kinase preparations.** In rat cytosolic preparations including brain, NAC attenuated kinase inhibition under peroxide and xanthine oxidase challenge. No isolated inhibitory terminal, combined creatine intervention or WWOX-specific rescue. A fall in protein abundance need not respond to reducing conditions. Measure kinase activity per protein under the relevant exposure before assigning a role to thiol protection. [PMID 10976754](https://pubmed.ncbi.nlm.nih.gov/10976754/) · abstract only.

**Repeated CSF samples rarely contained quantifiable parent sulforaphane.** In an adult study of stabilized SFX-01 after subarachnoid haemorrhage, 5 of 95 CSF samples had quantifiable parent, 5 of 96 the glutathione conjugate and none of 96 the NAC conjugate. Figure 3 and pharmacokinetic results. Samples are repeated measurements. A conjugate cannot document coadministration. CSF alone cannot exclude a longer-lived intracellular response. Reused exposure constraint. Keep delayed induction distinct from immediate protection of kinase activity. [PMID 39028412](https://pubmed.ncbi.nlm.nih.gov/39028412/) · queried not full read.

**Thiol protection should depend on residual enzyme and the kind of injury.** A pair could help only if the enzyme is present yet reversibly impaired and if loaded creatine can be used. With loss of active protein, diminished postsynaptic conductance or reduced workload a larger pool may add little. No evidence yet for this combination in working WWOX terminals. Protein oxidation, substrate availability and enzymatic flux are distinct. The strongest falsifier is normal specific activity with no incremental gain after verified loading. Track ambient glutamate, matched early and late work, and both inhibitory and excitatory responses. [PMID 10976754](https://pubmed.ncbi.nlm.nih.gov/10976754/) · abstract only.

## Reproducibility and next questions

[Code](cycle70.py) uses the cycle 69 feature manifest and the same cache and output arguments. Match within mouse, batch, predicted group, subclass and depth. In common mode, give each mouse the smaller of the two subclass weights in both classes. Equal mode gives each common mouse one unit. Litter mode matches summed weight across classes by litter. Divide each guide ratio by the arithmetic mean of the same ratio in the two control arms. Resample whole contributing litters together in both classes 20000 times with fixed matches and seed 20261227. Repeated calculations agreed.

Next questions. A. Is the imbalance driven by a few high-count cells? B. Which local process changes first when cytosolic kinase is reduced? C. Are redox-sensitive and structural kinase lesions reversible under the same conditions? D. Could direct NAC chemistry change the interpretation of a combination even before glutathione rises?

## Decision and delivery review

Strengthen the conditional mechanism for NAC with creatine. Keep current ranking positions. The pair still lacks joint exposure and functional evidence in the affected cells.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + Creatine (supplement) | Strengthened | 13 → 13 | 3 → 3 (B) | B retained. Separate human central observations provide no joint concentration at the affected enzyme. |
| Sulforaphane (supplement) + Creatine (supplement) | Stable | 23 → 23 | 16 → 16 (D) | Sparse quantifiable parent in adult CSF remains an exposure constraint. Do not penalize the same observation twice. |
| OV350 (investigational drug) + Creatine (supplement) | Unresolved | Hold → Hold | Hold → Hold (H) | No verification of combined delivery or active kinase in the relevant recipient. |

[Decisions](cycle70_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.70.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.70.json)
