# WOREE | Which side of the creatine kinase system changes?

2026-12-27T03:55:02Z · Research cycle 69 · Public evidence · No clinical use

Could selection alone erase the mitochondrial pyruvate signal while leaving a shift in the balance of creatine kinase transcripts? What would this predict about creatine use?

The starting idea was a limitation of phosphate transfer upstream of reserve loading. A second reading suggested that the two enzyme pools could compensate for one another at rest and diverge under load. Lead evaluated marker selection and screen specificity. SCI_CODEX proposed the conditional redistribution check. Keplero separated exchange from reserve after hypoxia and Galeno assessed supply versus enzyme transfer.

## A · Check the kinase signals against other perturbations and mitochondrial references

**The unusual position of Ckmt1 depends on the comparator.** At five depth bands in class 049, Ckmt1 was 0.750. Eight of 910 other perturbations with comparable support fell at least as far. Relative to four mitochondrial transcripts it was 0.813 and 46 of 910 were as low. For detection relative to that panel it was 0.910 with 98 of 910 as low. Shared controls, exploratory selection and incomplete perturbation. No calibrated probabilities. Several mitochondrial references are not a direct measure of mitochondrial mass. [Three RNA scales](cycle69_other.tsv). Check enzyme amount and activity in the same compartment. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**The mitochondrial to cytosolic kinase contrast switches direction across inhibitory classes.** Ckmt1 relative to Ckb was 0.718 in predicted Lamp5, 0.886 in Pvalb and 1.565 in Sst. In Sst the component ratios were 1.171 and 0.748. Only 3 of 944 other perturbations reached this high a relative value, versus 25 for detection and 14 for weighted counts. Weight 33 per arm for Sst. A high ratio may originate in a low denominator. These are separate matched cell sets from the same material. Test the subclass interaction on common animal support and check if other perturbations frequently produce the same opposing directions. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## B · Can loss of common support alone explain the change of sign?

**Restriction explains most of the Mpc1 reversal in one matching choice.** At five depth bands the initial Mpc1 ratio was 0.843. Keeping original weights on only the cells with four-marker overlap gave 1.036. Rebalancing coarsely within these cells gave 1.041 and exact marker balance 1.044. Corresponding Ckmt1 values were 0.750, 0.713, 0.767 and 0.761. Order-dependent diagnostic. Restricted arms need not retain the same weight until rebalanced. Weight 41 represents common support per arm under the final match. [Decomposition](cycle69_match.tsv). Group omissions in the preceding marker analyses refer to marker-refined strata rather than independent biological subtypes. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**The Mpc1 sign change is ordinary under conditional reallocation at five depth bands.** Within arm and the Lamp5 plus Reln strata, randomly reassigning the observed fine weights for Ndnf and Cplx3 yielded Mpc1 at or above one in 13266 of 20000 draws. In 4394 it reached the observed 1.044 or higher. At three depth bands only 2 of 20000 reached one. Ckmt1 did not reach one in any five-band draw. These draws preserve selected totals. They ask whether the association with additional marker labels is needed for the observed shift. They do not test a random genotype effect, and do not give 20000 biological replicates. [Conditional sensitivity](cycle69_permute.tsv). The large dependence on binning argues against interpreting one sign flip as correction of a biological state. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## C · Challenge an obligatory failure of phosphocreatine regeneration

**Mitochondrial kinase loss has different consequences under two loads.** In mice lacking ubiquitous mitochondrial creatine kinase, baseline exchange was higher. During provoked seizures the expected acceleration failed and energy pools declined. During recovery from hypoxia, PCr and ATP instead rose about 20% above baseline in mutants. Figures 1–5. Brain spectroscopy, variable demand and minute-scale sampling. An overshoot is insufficient to identify a faster refill time. Separate PCr-to-ATP exchange from rebuilding PCr between matched events. [PMID 11746413](https://pubmed.ncbi.nlm.nih.gov/11746413/) · queried not full read.

**Loss of one isoenzyme can leave the resting pool intact.** Brain PCr in wild type, mitochondrial kinase knockout and brain cytosolic kinase knockout mice was 3.7, 4.0 and 4.4 mM respectively. In the double knockout it was undetectable with resting ATP preserved. Table 1. Small groups of three to five animals. Chronic compensation and brain averaging limit inference about one inhibitory terminal. Measure local output during repeated work even when ATP is preserved. [PMID 15341516](https://pubmed.ncbi.nlm.nih.gov/15341516/) · queried not full read.

**Creatine loading remained possible without mitochondrial creatine kinase.** Creatine increased brain creatine and PCr and attenuated MPTP-related injury even in mice without mitochondrial creatine kinase. No matched repeated output or identification of the compensating cell. The result does not establish a benefit from a combination. Do not exclude a creatine comparison on a lower Ckmt1 transcript alone. [PMID 15056469](https://pubmed.ncbi.nlm.nih.gov/15056469/) · abstract only.

## D · Can provision of enzyme distinguish a transfer defect from a supply defect?

**Separate acute benefits did not recur on a chronic EEG readout.** In rats, latency to provoked epileptiform discharges was 598 seconds with saline, 1236 with creatine and 1598 with Tat-BCK. The separate interventions did not detectably alter EEG patterns in the short chronic epilepsy recordings. Figures 3–6. Increased B-CK immunoreactivity was prominent in astrocytes. No demonstrated enzyme delivery to Lamp5 or Sst terminals and no combination arm. The acute provocation and chronic observation address different questions. Do not rank the pair by adding their individual delays. [PMID 20979657](https://pubmed.ncbi.nlm.nih.gov/20979657/) · queried not full read.

**Cell classes could preserve a reserve yet differ in how they use it.** An intact cytosolic enzyme could support some loading when the mitochondrial arm falls. A lower cytosolic reserve could instead impair immediate local use before the next refill. Two hypotheses with potentially overlapping compensation. Neither cell compartment nor isoenzyme activity follows directly from nuclear RNA. At equal initial recruitment ask where PCr is generated, where it is consumed and whether cytosolic ATP and inhibition are sustained. Normal kinetics with reduced drive would redirect attention to recruitment. [PMID 15341516](https://pubmed.ncbi.nlm.nih.gov/15341516/) · queried not full read.

## Reproducibility and next questions

[Code](cycle69.py) and [conditional check](cycle69_conditional.py) take the mosaic cache and an existing output directory. [Feature hashes](cycle69.sha256) and the existing public metadata are used. Compare other perturbations within 25% of support. Use the geometric mean of Vdac1, Tomm20, Ndufs1 and Sdha within each arm and divide by the mean control statistic. For the conditional check redistribute fine weights, including zero, within coarse stratum and arm. Keep target expression fixed. Seed 20261227, 20000 draws per setting. Both analyses were replayed with identical output.

Next questions. A. Is the opposite kinase balance stable in the same animals and litters? B. Which other perturbations reproduce both signs? C. Are protein locations in Sst and Lamp5 known? D. Does any partner specifically preserve local use when the cytosolic kinase arm is weak?

## Decision and delivery review

Withdraw a universal link between low mitochondrial kinase and poor refill. Retain the reserve comparison. Place Tat-BCK plus creatine on hold solely as an untested enzyme-versus-substrate control.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| Creatine (supplement) + Pyruvate (metabolic substrate) | Stable | 3 → 3 | 9 → 9 (C) | No added joint delivery evidence. Retain the comparison without selecting cells on one transcript. |
| L-glutamine (supplement) + Creatine (supplement) | Unresolved | Hold → Hold | Hold → Hold (H) | Hold remains. No demonstrated correction of both targets in the relevant terminals. |
| Tat-BCK (experimental probe) + Creatine (supplement) | New | New → Hold | New → Hold (H) | H. No active enzyme delivery to identified human inhibitory terminals or joint exposure demonstrated. |

[Decisions](cycle69_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.69.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.69.json)
