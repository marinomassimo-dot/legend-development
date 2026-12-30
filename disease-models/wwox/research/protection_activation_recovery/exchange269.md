# Cycle 269 · Is the neuronal proton response specific to parvalbumin cells?

## Test two directional predictions first

**Presynaptic clue.** [PMID 30541023, abstract and Results on Fig. 7C–G](https://doi.org/10.1093/cercor/bhy308). In mice, Nhe1 disruption in PV-positive cells produced epileptic activity. In CA1 pyramidal cells mIPSC frequency fell and amplitude rose. The Results and Discussion report that alkalinization normalized amplitude while leaving frequency impaired. The accessible caption text was inconsistent on amplitude rescue, so rely principally on the failure to restore frequency. Miniature frequency need not specify release probability per arriving spike. The contrast with Emx1 disruption motivates separating cell types.

**Known context.** The [P17 public hippocampal nuclei](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) used in [256](source256.md) give Slc9a1 1.245 and Slc4a4 0.468 relative to control among excitatory profiles with Prox1 or C1ql2. Further matching by marker state changes those ratios to 1.202 and 0.571. Slc9a5 is 0.588 or 0.798 inside and 1.606 or 1.726 outside this subset. This is the original discovery pool with one filtered matrix per genotype.

**Hippocampal transfer.** In the [postnatal mouse mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb), [PMID 42039528, data availability](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), match within source animal, batch, predicted subclass and depth fifth. For hippocampal excitatory profiles the Wwox guide contrast is 0.915 and 0.902 for Slc9a1 versus non-target and safe-target controls respectively. Slc4a4 is 1.241 and 1.181 with sign instability at ten depth bands. These aggregates fail the prespecified reciprocal transfer. Restriction to predicted dentate cells gives 0.627 and 0.631 for Slc9a1 from just 13 Wwox molecules, below the support flag. Different age, area coverage, perturbation completeness and cell definitions preclude a claim of true reversal within neurons.

**Cortical transfer.** In cortical Pvalb (052), 98 Wwox profiles remain on common support from 45 animals in eight litters. The hypothesis of lower Slc9a1 also fails. The measured ratios are 1.092 and 1.084 from 247 Wwox-arm molecules, both above one after removing any single litter at each of one, five and ten depth bands. Wwox itself is 0.763 against both controls. In hippocampal PV only five Wwox profiles remain and the two comparisons disagree. Do not equate transcript abundance to terminal transport.

## What was hidden by pooling?

**Other interneurons.** In the cortical inhibitory remainder the same ratios are 0.778 and 0.776 from 106 Wwox-arm molecules in 98 supported profiles. Both detection and expression among detected cells contribute. A secondary mask including predicted chandelier cells (051) with Pvalb leaves the direction intact. With equal weight per animal in the intersection of 35 mice the contrast between classes on an additive scale is +40.25 and +43.49 per million respectively. Only 18/35 and 24/35 individual contrasts are positive. Synaptic GABA marker ratios do not specify output.

**Subclass comparison.** Lamp5 (049) has 47 Wwox-arm molecules over 63 profiles, with Slc9a1 ratios 0.757 and 0.696. Sst (053) gives 0.880 and 0.910. After recomputing depth fifths from controls alone and restricting to 27 animals with both 052 and 049 supported, the Pvalb ratios are 1.047 and 1.059 while Lamp5 ratios are 0.844 and 0.727. The paired difference of differences stays positive after any single litter omission. The signal depends more on Lamp5. At ten bands Pvalb is close to unity. No claim of Pvalb induction or an interaction test.

**Specificity challenge.** Of 1,945 other perturbation labels with paired coverage in at least two litters, 222 reach or exceed both observed additive contrasts for this same gene. Of 925 with 22–32 supported mice, 87 do so and 73 also have both class directions. At ten rather than five bands 155/917 do so. Control labels, tissue and features are reused. These are descriptive comparisons after choosing the subclasses. They are not independent validation or tail probabilities.

## Acid removal may carry a cost

**Alternative route.** [PMID 24936055, Fig. 15A–G](https://pmc.ncbi.nlm.nih.gov/articles/PMC4110295/) links AMPK activation, redistribution of NHE5 and intracellular pH in hippocampal cultures. Under bicarbonate the pH response is delayed or attenuated. Surface recruitment and endosomal localization cannot be resolved by this RNA analysis.

**Ion cost.** [PMID 16339021, Figs. 4D and 5A–C](https://pmc.ncbi.nlm.nih.gov/articles/PMC6725894/) reports sodium accumulation around 1.0 versus 0.54 mM/min in wild-type versus NHE1-null neurons during reoxygenation with bicarbonate at 37°C after 2 h deprivation. Reverse Na/Ca exchange contributes to calcium accumulation in related assays. This is severe injury. Do not assign those rates to physiological recruitment.

**Paired exposure.** A Galeno 2.0 method reader and local check agree. [PMID 17997838, Results Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2206055/) found no detected plasma pyruvate increase after oral creatine pyruvate in six adults. The salt is distinct from separate constituents. [PMID 24477453, abstract](https://pubmed.ncbi.nlm.nih.gov/24477453/) shows that IV lactate raised brain extracellular lactate and pyruvate after severe injury, with glucose also changing. This establishes neither oral co-exposure nor neuronal benefit. Retain creatine and pyruvate before creatine and L-lactate as an experimental contrast, without a delivery upgrade.

**Functional discriminator.** [PMID 35247821, Figs. 2–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC8894274/) connects lactate uptake and near-membrane acidification to ASIC1a signaling. In [PMID 23951229, Figs. 4–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC3741165/) similar suppression of spiking with less transported D-lactate argues against explaining that endpoint entirely by entry. Check timing, signaling, substrate oxidation and absolute late inhibitory output independently.

## Replay

From repository root, set P to this directory. With NumPy run `python3 "$P/exchange269.py" CACHE OUT`, then repeat with `within269.py` and `breadth269.py`, using the same two arguments. First script verifies or retrieves public UCSC files by feature and [manifest](exchange269.sha256) and uses the existing public P17 inputs. The other scripts are secondary sensitivity work. All seven TSVs were regenerated and byte-compared. No pseudocounts. Each stratum gets the smallest arm size as shared weight before means across the three arms. Paired animal checks instead weight eligible mice equally within each comparison. The broader screen uses fixed control-based depth bands for all labels. NA indicates undefined ratios or absent support. Targeted results, captions and indicated abstracts, no whole-paper validation.

## Next four

1. Can lactate give an energy benefit and a separate decrease in the response to weak input?
2. Which evidence separates transported carbon, local proton signaling and HCAR1 action?
3. Does terminal energy supply preserve output when the first response and activity history are controlled?
4. Which comparison and which outcome should change priority between phosphagen reserve and monocarboxylate partners?
