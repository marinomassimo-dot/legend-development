# WOREE | Could local selenium retention uncouple a peripheral interaction from neuronal supply?

2026-12-27T05:59:55Z · Research cycle 83 · Public evidence · No clinical use

Challenge the cellular contrast with technical and biological reweighting. Then distinguish hepatic supply, local retention and alternative receptor functions before inferring a neuronal shortage.

Lead repeated the within-animal analysis, Keplero separated systemic from central supply, SCI_CODEX assessed receptor function and Galeno checked the exposure scale and interaction report. The nutritional and genetic models answer different questions.

## A · Test leverage, control matching and the transporter

**Txnrd1 separation survives several technical models.** Across seven matching specifications and three weighting schemes, the subclass 052 to other inhibitory quotient of guide effects ranged from 1.226 to 2.492 for Txnrd1. For Gpx1 it ranged from 0.525 to 1.061. Equal litter weighting with mitochondrial percentage matching yielded 1.034 for Gpx1. The 21 specifications reuse one experiment. Extra matching can condition on consequences of the perturbation and change the animals represented. [Technical checks](cycle83_controls.tsv). Under the main specification, omitting one mouse or litter at a time kept the Txnrd1 quotient between 1.746 and 2.336. [Influence](cycle83_influence.tsv). [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**No comparable Lrp8 separation in these profiles.** Within the 35 shared mice, Lrp8 RNA guide to control was 1.030 in subclass 052 and 0.945 in other inhibitory cells. The class quotient across the same sensitivities spanned 0.910 to 1.101. This does not establish equivalent receptor function or unchanged splicing. Other inhibitory profiles had higher mean expression than 052 in this sample. Selenop itself was too sparse for a cell-specific transport conclusion.  [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## B · Can the liver rescue a problem it need not cause?

**Hepatic loss can spare brain selenium.** Liver-specific Trsp deletion lowered serum selenium from 298 to 50 micrograms per litre while brain selenium was preserved. Hepatic disruption affects many selenoproteins. The comparison does not imply that peripheral supply is dispensable during prolonged deprivation.  [PMID 15638810](https://pubmed.ncbi.nlm.nih.gov/15638810/) · abstract only.

**A liver source can rescue global carrier loss.** In mice lacking endogenous Selenop, a human transgene under a hepatocyte-specific promoter prevented seizure activity under the reported dietary condition and preserved cortical PV labelling. Figure 6. Rescue in a globally depleted model establishes an available route. It does not show that an isolated hepatic change produces a neuronal deficit when local supply persists.  [PMID 36182809](https://pubmed.ncbi.nlm.nih.gov/36182809/) · queried not full read.

**Cell-specific local deletion leaves other brain sources.** Nestin-mediated deletion reduced Selenop in astrocytes while microglia and endothelial cells retained expression. Regional Gpx1 RNA showed no clear loss. Figures 1–2 and 6. Residual supply and a transcript endpoint preclude concluding that local retention is dispensable.  [PMID 41612851](https://pubmed.ncbi.nlm.nih.gov/41612851/) · queried not full read.

## C · Distinguish a carrier receptor from a synaptic signal

**Receptor signalling and gross selenium content can separate.** Four ApoER2 intracellular-domain mutant lines retained brain selenium within the sensitivity of the comparison despite alterations of receptor regions implicated in synaptic signalling. Figure 2A. A bulk pool cannot exclude a local distribution defect. Total Lrp8 alone is insufficient to identify a synaptic mechanism.  [PMID 19007311](https://pubmed.ncbi.nlm.nih.gov/19007311/) · queried not full read.

## D · Reconsider simultaneous exposure to the leading redox pair

**NAC could attenuate both a liability and intended induction.** The authors report that NAC counteracted both the fall in hepatocyte selenoprotein P and NRF2 activation with sulforaphane. The illustrated simultaneous exposure used a 500 to 1 nominal NAC to sulforaphane molar ratio. Supplement pages 13 and 22, S9b and S18. The liver GSH comparison in S9a uses mice. It cannot verify the mechanism of the cell blot in S9b. No replicate-level uncertainty or neural recovery is shown in that panel. [Supplement, page 13](https://pmc-oa-opendata.s3.amazonaws.com/PMC10587141.1/42003_2023_5449_MOESM1_ESM.pdf#page=13). [PMID 37857700](https://pubmed.ncbi.nlm.nih.gov/37857700/) · queried not full read.

**A high cellular parent exposure cannot be inferred from total circulating conjugates.** Parent blood peaks for one enteric formulation ranged from 3.86 to 9.03 ng/mL. The glutathione conjugate was much more abundant. Table 4 and pharmacokinetic results. Circulating parent, local hepatic exposure, free neuronal compound and labile conjugates are distinct. A concentration mismatch cannot quantify a therapeutic margin.  [PMID 39520658](https://pubmed.ncbi.nlm.nih.gov/39520658/) · queried not full read.

## Reproducibility and next questions

[Code](cycle83.py) uses the cycle 72 public mosaic cache with [features](cycle83.sha256) and an output path. Seven checks use three depth choices and four additional matching variables at five depth levels. Equal mouse or litter contributions are alternatives to shared mass weighting. Sex strata describe subsets only. Next assess whether direct chemical sequestration, intracellular feedback or timing explains loss of induction, and how this changes the comparison to nicotinamide with pyruvate.

## Decision and delivery review

Weaken the expectation of an unconditional concurrent benefit. Preserve priority for a comparison capable of distinguishing compatibility from interference. A change in peripheral carrier alone cannot establish brain harm.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| Sulforaphane (supplement) + Sodium selenite (trace element source, experimental comparison) | Stable | Hold → Hold | Hold → Hold (H) | No automatic CNS penalty from a peripheral decrease alone. Paired central exposure and incorporation remain unresolved. |
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Weakened | 1 → 1 | 3 → 3 (B) | B retained. High nominal exposure in liver cells cannot be assumed to occur at a neural target. |

[Decisions](cycle83_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.83.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.83.json)
