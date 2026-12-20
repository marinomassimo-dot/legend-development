# Ascorbate and mitochondrial glycerol-3-phosphate dehydrogenase

20 December 2026 · [GPD2 comparison](gpd2_pharmacology.md) · Research question for WWOX loss

**Decision.** Keep ascorbate as a variable to control when measuring GPD2. The evidence reviewed here does not establish an increase in GPD2 flux at native neuronal exposure. Three explanations for the signal remain open. The assay may report extra electrons without additional substrate oxidation. A preparation may actually recover activity lost during handling. An intact neuron may have a reversible limitation. Only the last would support pursuing an intervention on this basis.

## What was measured

| Source and preparation | Observation | Boundary |
|---|---|---|
| [Jung and Wells, PMID 9344851](https://pubmed.ncbi.nlm.nih.gov/9344851/), guinea pig brain | Half-maximal stimulation at 7.1 µM. Above 500 µM the readout approached the no-addition level. Erythorbate was equally potent in washed material. Calcium restored the effect after EGTA but failed to restore it after iron chelation. | The half-maximum does not locate the peak. The negative control was succinate dehydrogenase. This weakens a simple common background explanation if the assays were comparable. |
| [Wells et al., PMID 11060297](https://pubmed.ncbi.nlm.nih.gov/11060297/), pig brain | Mitochondria, 2.2-fold at 50 µM. Purified enzyme, +56% with 150 µM ascorbate, +62% with 300 µM iron, 2.6-fold with both. Apparent turnover rose from 21.1 to 64.1 per second with both, without a significant increase in substrate Km. | The two papers share an investigator. The purified and mitochondrial observations cannot be joined into a single concentration curve. The product of the two single-agent factors is 2.53. No interaction estimate or uncertainty supports a synergy claim. |

Both historical results are **abstract only**. The original electron acceptors, blank corrections and independent product measurements could not be verified. Enzyme purification reduces cellular confounding but can change cofactor content. [Cottingham and Ragan, PMID 6796038](https://pubmed.ncbi.nlm.nih.gov/6796038/) reported FAD loss in a separate pig brain purification. This is a risk to check in each preparation.

A concrete example of assay interference is the use of DCPIP to report GPD2 activity in [Pecinová et al., §2.7, PMID 32717855](https://pmc.ncbi.nlm.nih.gov/articles/PMC7464303/). That same reagent can be used to [measure ascorbate itself in acidic solution, PMID 18961793](https://pubmed.ncbi.nlm.nih.gov/18961793/). Rates may differ in assay buffer. This example does not identify the historical readout. A concentration-dependent change in reporter yield can scale a fitted maximum while preserving the apparent substrate Km. Even a declining chemical contribution at high concentrations is possible if an acceptor is depleted before the first reading. A blank establishes the background under the conditions tested. Independent product formation tests the reaction.

## Oxygen use before and after added substrates

[Dixit et al., PMID 28863942](https://pmc.ncbi.nlm.nih.gov/articles/PMC5623070/), Fig. 3A, compared paired wild-type mouse cortical mitochondrial preparations exposed to vehicle or 100 µM ascorbate. A difference in oxygen consumption was already present **before** adding glutamate, malate or ADP. No glycerol 3-phosphate challenge was reported.

| Sequential condition | Control | Ascorbate | Difference |
|---|---:|---:|---:|
| Initial baseline | 16 | 14 | −2 |
| Vehicle or ascorbate | 18 | 73 | +55 |
| Glutamate | 51 | 117 | +66 |
| Malate added | 87 | 154 | +67 |
| ADP added | 166 | 225 | +59 |

Approximate pmol oxygen per second per mg protein, read from the plotted means. On the 800-pixel-wide panel, 0 to 300 spans rows 349 to 43. Control bar tops were approximately 333, 331, 297, 260 and 180. Treated tops were 335, 275, 230, 192 and 120. Scale each height by 300/306. The final gap minus the gap immediately after ascorbate is about +4. The incremental response to ADP is about +71 versus +79 in control. Moving each bar top by two pixels can shift a four-bar contrast by nearly eight units. This sensitivity check accounts only for graph reading. It does not quantify sampling uncertainty. Paired observations are unavailable for testing these contrasts. Neither equivalence nor inhibition follows.

The authors checked auto-oxidation. Their blank measured over one hour at about 5 pmol/s/mL corresponds to 10 pmol/s/mg at 0.5 mg/mL. This is smaller than the early gap. The check cannot isolate reactions that require tissue or establish a matched early rate. A separate inventory check gives 200 nmol added ascorbate in 2 mL with 1 mg total protein. With one oxidation per ascorbate, no recycling and no additional donors, the two electrons per molecule could consume 100 nmol oxygen if reduced to water or 200 nmol if reduced to peroxide. At a hypothetical constant excess of 55 pmol/s, these amounts cover about 30 or 61 minutes respectively. These are conditional bounds. The graph supplies neither an integrated excess nor its chemical source. See [Wagner et al., reactions 1–2, PMID 37808406](https://pmc.ncbi.nlm.nih.gov/articles/PMC10552410/) and [Shen et al., PMID 33795736](https://pmc.ncbi.nlm.nih.gov/articles/PMC8016884/).

## Exposure and work in neural systems

| Evidence | Decision effect |
|---|---|
| [Steinberg et al., cerebral organoid methods, PMID 34268881](https://pmc.ncbi.nlm.nih.gov/articles/PMC8350905/) used 400 µM vitamin C in maturation medium from day 16, with exchanges every 2–4 days. | Direct WWOX model context. Both groups received ascorbate. [Ascorbate oxidation can also consume medium pyruvate, PMID 19695227](https://pubmed.ncbi.nlm.nih.gov/19695227/), a separate metabolic confound. [Ascorbate oxidation can also consume medium pyruvate, PMID 19695227](https://pubmed.ncbi.nlm.nih.gov/19695227/), a separate metabolic confound. The recipe gives no concentration at GPD2 and no response to extra ascorbate. The [opposing SLC23A2 RNA directions](gpd2_bulk.tsv) in human organoids and mouse cortex do not diagnose uptake or depletion. |
| [MacDonald and Brown, PMID 8579375](https://pubmed.ncbi.nlm.nih.gov/8579375/) place the proposed substrate site on the side of the inner membrane facing the intermembrane space. [Rice and Russo-Menna, PMID 9466441](https://pubmed.ncbi.nlm.nih.gov/9466441/) calculated about 10 mM for neurons. | Cell averages, extracellular ascorbate, plasma, culture medium and free reduced ascorbate near the enzyme are different measurements. Local saturation remains unresolved. |
| [Terpstra et al., PMID 21674654](https://pmc.ncbi.nlm.nih.gov/articles/PMC3335753/), Fig. 3 and discussion, found no detectable occipital ascorbate rise at 2–24 hours despite a systemic increase. Ten treated and two sham observations came from eleven vitamin C-sufficient adults. | This limits expectations of a large average increase in replete tissue. It does not exclude transient, local or deficiency-dependent responses. |
| [Pierce et al., PMID 26366722](https://pmc.ncbi.nlm.nih.gov/articles/PMC4618169/), Fig. 4A, show roughly half the initial ascorbate remaining in mouse cortical synaptosomes after 30 minutes at 37 °C. [Rice et al., PMID 8035238](https://pubmed.ncbi.nlm.nih.gov/8035238/) report about 70% loss after six hours in rat slices. | Preparation may create responsiveness to replenishment. Neither study measured GPD2 in the historical assay. |
| [Heruye et al., PMID 35276972](https://pmc.ncbi.nlm.nih.gov/articles/PMC8839482/), Fig. 2 and §3.3, report smaller presynaptic fiber volleys and postsynaptic responses with 0.2 mM ascorbate in wild-type mouse hippocampal slices. | A smaller energy cost could accompany less recruitment. Check initial recruitment and total evoked work alongside transmission and recovery. |

## Results that would change the decision

1. **Reaction.** In a defined GPD2 preparation compare the initial formation of labeled dihydroxyacetone phosphate (DHAP) from labeled glycerol 3-phosphate with electron transfer to oxidized coenzyme Q. Quantify product independently of a redox dye, resolve DHAP from glyceraldehyde 3-phosphate, exclude cytosolic GPD1 carryover and check recovery of an added standard in each matrix and include matched no-enzyme and no-substrate controls. Resolve ascorbate alone, iron alone and both at controlled free calcium, substrate and FAD loading. Use the ascorbate increment in active material minus the corresponding increment in a catalytically deficient control. Use the ascorbate increment in active material minus the corresponding increment in a catalytically deficient control. Extra reporter signal without additional DHAP argues for interference or electron donation elsewhere.
2. **Preparation.** Compare freshly preserved and washed material from the same origin. Measure reduced ascorbate over time, membrane integrity and the baseline before addition. An increase in product confined to depleted preparations supports replenishment. It would not justify an extrapolation above normal availability.
3. **Function.** Require the increase at measured native availability in WWOX-deficient neural systems against matched controls, with GPD2 dependence and restored activity after catalytic rescue. Whole-cell DHAP has several sources and sinks, as illustrated in [Yao et al., Fig. 1E, PMID 37084714](https://pmc.ncbi.nlm.nih.gov/articles/PMC10131091/). Track flux separately from pool size. Require better energy recovery and preserved evoked responses at comparable work outside discharges. Benefit persisting without functional GPD2 would redirect the mechanism.

Evidence review used targeted passages and figure readings. The plotted means and chemical bounds are independent checks of interpretation using published inputs. They add no biological replicates and change no therapeutic ranking.
