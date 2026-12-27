# WOREE | Does the redox split survive a comparison within the same animals?

2026-12-27T05:56:23Z · Research cycle 82 · Public evidence · No clinical use

Evaluate the Wwox two-class observation against other perturbations. Test whether a biochemical response to two compounds could be offset by altered selenium delivery.

Lead evaluated paired class effects and selection sensitivity. SCI_CODEX considered metabolic state and ionic work. Keplero separated glial induction from neuron-specific activity. Galeno identified a challenge to the selenium delivery premise. The comparison is retrospective.

## A · Balance animal representation between cell classes

**The stronger class contrast is in Txnrd1.** Restricting to 35 shared mice from eight litters with overlap mass 51 per class, Txnrd1 guide to control was 0.974 in predicted subclass 052 and 0.481 in other inhibitory profiles. The quotient was 2.024. Litter resampling gave a central 95 percent range of 1.394 to 3.130. For Gpx1 the quotient was 0.625 with a range of 0.282 to 1.069. Uncertainty includes no class contrast for Gpx1. Only 19,989 of 20,000 draws were finite and positive for that comparison. These are exploratory resampling ranges. [Matched analysis](cycle82_overlap.tsv). Equal mass per mouse across classes does not equalize prior activity or the number of detectable molecules. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**Other target contrasts show the class separation is unusual.** The Txnrd1 contrast between the two classes was at least as large for 3 of 1,281 other targets with similar support. The ratio of Txnrd1 to Gpx1 contrasts was 3.237 for Wwox, matched or exceeded by 7 of 1,281. With weighted counts it was 2.673 and with detection rates 2.231. These are counts among other genetic targets with shared controls. They are neither independent replicates nor calibrated null probabilities. The two genes were selected after viewing the screen. [All scales](cycle82_depth.tsv). Against Lamp5 alone, 38 of 1,235 reached the two-gene contrast. Against Sst alone, 70 of 1,059 did. No exclusive assignment to either subtype follows. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## B · Can a secondary state lower GPX1?

**Glutathione depletion can precede a fall in the interneuron marker and GPX1.** In rat dentate gyrus, inhibiting glutathione synthesis reduced parvalbumin and GPX1 alongside mitochondrial fragmentation without clear degeneration in the early comparison. Figures 1–3. Multiple changes follow the perturbation. Marker selection can therefore distort the apparent susceptibility of surviving cells. No WWOX-specific direction.  [PMID 39349423](https://pubmed.ncbi.nlm.nih.gov/39349423/) · queried not full read.

**Inhibitory subtypes can face different ionic work.** During epileptiform activity an intracellular chloride reporter showed opposing median shifts in SST and PV interneurons. Figure 6B–C. Distinct from postsynaptic chloride in a principal cell. It motivates matching ionic burden alongside firing. There is no paired reductase assay.  [PMID 37034992](https://pubmed.ncbi.nlm.nih.gov/37034992/) · queried not full read.

## C · Does enzyme induction ensure selenium delivery?

**Sulforaphane can lower the circulating selenium carrier.** In cultured hepatocytes sulforaphane increased lysosomal degradation of selenoprotein P. Mouse injection lowered serum carrier levels. The cellular effect persisted with NRF2 suppression. Systemic exposure in mice and hepatocyte models. A fall in this carrier does not itself quantify brain delivery or oral effects.  [PMID 37857700](https://pubmed.ncbi.nlm.nih.gov/37857700/) · abstract only.

**Carrier internalization can overestimate usable selenium.** Sulforaphane modified selenoprotein P. HepG2 cells internalized the modified carrier but its capacity to induce glutathione peroxidase expression was lower. Same research line as the carrier study. This measures a different endpoint from intracellular TXNRD1 induction. No demonstration in neurons or in WOREE.  [PMID 39419192](https://pubmed.ncbi.nlm.nih.gov/39419192/) · abstract only.

## D · Human coexposure and a test of antagonism

**Human exposure markers do not identify the active pair.** In a four-week study involving 76 healthy people, selenium-enriched broccoli increased serum selenium by up to 25 percent. Four sulforaphane conjugates were measured. The study did not detect a corresponding difference in those metabolites compared with ordinary broccoli. The dietary matrix and total serum selenium cannot establish exposure to sodium selenite, neuronal selenoprotein synthesis or the absence of an interaction in brain.  [PMID 21732669](https://pubmed.ncbi.nlm.nih.gov/21732669/) · abstract only.

**Cellular induction and systemic delivery could act in opposing directions.** A direct exposure benefit might be attenuated with carrier-mediated supply. Separate intact carrier, selenium incorporation, active GPX and thioredoxin reductase, and late inhibition under equivalent recruitment. Selenium source and route matter. A decline only under carrier-dependent conditions would argue against extrapolating a direct cell exposure experiment to oral coadministration.  [PMID 39419192](https://pubmed.ncbi.nlm.nih.gov/39419192/) · abstract only.

## Reproducibility and next questions

[Code](cycle82.py) takes the cycle 81 cache, its [manifest](cycle81.sha256) and an output path. Use the same three-arm balancing within each target. For within-mouse rows, weight each mouse to the smaller supported mass of its two cell classes. Subgroup zero pools all other inhibitory profiles. Main contrast uses five depth bands and controls within a factor of 1.5 of the target support. Other thresholds are sensitivity checks. Draw litter clusters with replacement. Omit undefined or nonpositive bootstrap ratios. Compare single enzymes separately before interpreting their ratio. Next assess leverage and expression matching and whether actual selenoprotein transport is buffered centrally.

## Decision and delivery review

Keep sulforaphane plus selenite on hold with a weaker transfer rationale. Prioritize a class-resolved reductase comparison over an assumption of general GPX1 deficiency.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| Sulforaphane (supplement) + Sodium selenite (trace element source, experimental comparison) | Weakened | Hold → Hold | Hold → Hold (H) | Dietary coexposure markers do not demonstrate delivery of the specified pair. Test carrier function and central incorporation before advancing. |
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Stable | 1 → 1 | 3 → 3 (B) | Peripheral carrier data create a conditional exposure concern. No joint neural gain or harm demonstrated. |
| Sodium selenite (trace element source, experimental comparison) + Alpha-tocopherol (vitamin E) (supplement) | Stable | Hold → Hold | Hold → Hold (H) | A separate dietary selenium study does not demonstrate delivery of this pair. |

[Decisions](cycle82_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.82.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.82.json)
