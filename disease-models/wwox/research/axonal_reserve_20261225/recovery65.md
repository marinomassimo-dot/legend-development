# WOREE | Is the limiting step before or after cytosolic pyruvate?

2026-12-27T02:36:56Z · Research cycle 65 · Public evidence · No clinical use

Can reduced cytosolic supply, impaired mitochondrial entry and altered calcium sensitivity produce similar late failure? Would succinate add anything to creatine?

The starting idea was a second entry barrier at MPC. A competing explanation is that less pyruvate is made inside the neuron when the malate-aspartate shuttle cannot respond to demand. A third possibility is an intact substrate pathway with a calcium-dependent response that fails only at high input. Lead compared genes and cell states, Keplero examined stimulus intensity, SCI_CODEX challenged substrate attribution and Galeno checked the bypass.

## A · Can gene span or developmental state account for the two transport signals?

**The cell entry signal survives matching on transcript span.** In P17 excitatory nuclei, Slc16a7 loss/control was 0.571 and Mpc1 0.594. Of 300 genes matched by mean RNA, detection and genomic span, 3 and 13 fell as far respectively. Selecting on control abundance and detection gave 2 and 16. The stricter identity gate gave 2 and 9 with pooled matching. One pair of nuclear pools. Descriptive neighbours depend on the gene set and distance. Transcribed span controls only part of intronic sampling. [Matched spans and diagnostics](cycle65_spans.tsv). No expression-to-flux conversion. [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/) · dataset only.

**The two transport signals diverge in a subset.** With Dcx or Sox11 detected versus both undetected, Mpc1 was 0.571 versus 0.606, Slc16a7 0.527 versus 0.619. With Calb1 detected the ratios were 0.799 and 0.581, with 60 and 14 of 300 neighbours as low. The latter matched weight was only 113 per arm. The subsets overlap. Detection can reflect depth or subtype and cannot date maturation. Do not use the aggregate drop to assume mitochondrial limitation in every cell. [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/) · dataset only.

## B · Can a shift in the calcium threshold conceal a capacity limit?

**Calcium sensitivity and channel availability separate at higher input.** In hippocampal axons, the matrix calcium reporter peak for control, MICU3 knockdown and MCU knockdown was 0.41, 0.04 and 0.04 at 20 pulses and 20 Hz. At 100 pulses and 100 Hz it was 1.33, 1.04 and 0.28. Figures 2 and 5 share control data. Pulse count and frequency change together. Lack of a detected difference at high input cannot establish equivalence. Test sensitivity at equal calcium near the outer membrane and capacity across several inputs. [PMID 31862210](https://pubmed.ncbi.nlm.nih.gov/31862210/) · queried not full read.

**Sensitivity could preserve a weak response while capacity limits a strong one.** In the same nuclear comparison Micu3 was 1.187 and Mcu 0.745. A relatively spared weak response with a reduced high-input response would fit a sensitivity adjustment on top of a capacity loss. The knockdown comparison does not imply reciprocal effects of greater expression. Neither protein amount nor the assembled complex was measured in this Wwox comparison. Compare equal spike counts across frequencies and equal frequencies across counts. Preserved scaling at equal input weakens this account. [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/) · dataset only.

## C · Does the neuron make enough pyruvate?

**Limited cytosolic production can resemble failed uptake.** With NMDA in Aralar-deficient mouse cortical neurons the peak cytosolic pyruvate increment fell from 0.059 to 0.033 in reporter units. The lactate increment showed no detected loss. Figure 5. Separate genetic lesion. Production, reduction to lactate, exchange and consumption all influence a cytosolic measurement. Resolve cytosolic redox and extracellular uptake together. [PMID 35387872](https://pubmed.ncbi.nlm.nih.gov/35387872/) · queried not full read.

**Blocking lactate production can enlarge the evoked reducing signal.** In dentate neurons LDH inhibition attenuated the response to supplied lactate while increasing the activity-evoked cytosolic NADH response by 37% in 54 neurons. Figure 3. Cells are nested within mice. The same reporter can move in opposite directions with input source. Lactate accumulation alone cannot identify supply or demand. [PMID 28768175](https://pubmed.ncbi.nlm.nih.gov/28768175/) · queried not full read.

**Loss of mitochondrial entry leaves a separate functional signature.** Neuronal MPC1 depletion removed the mitochondrial reporter response to supplied pyruvate. After 100 impulses at 10 Hz, reintroducing wild-type MPC1 restored vesicle retrieval whereas the acetylation mimic did not. Figures 2 and 5. Depletion destabilizes the complex and a mimic does not demonstrate endogenous acetylation. No WWOX intervention. Match cytosolic substrate, mitochondrial pH and workload. If matrix entry then normalizes, give priority to production or cellular entry. [PMID 39546604](https://pubmed.ncbi.nlm.nih.gov/39546604/) · queried not full read.

## D · Would a separate route to complex II add to phosphocreatine buffering?

**A succinate prodrug delivers labelled carbon to mouse brain.** Fifteen minutes after oral exposure in mice, brain labelled succinate from NV354 exceeded that from equimolar free succinate by over two orders of magnitude. In vitro plasma half-lives differed sharply between mouse and human, 0.887 versus 52.2 minutes. Figure 1. Brain tissue does not identify neurons, intact parent exposure or subsequent oxidation. In vitro stability cannot predict human exposure by itself. Verify incorporation downstream from neuronal succinate before crediting an alternative energy route. [PMID 41704780](https://pubmed.ncbi.nlm.nih.gov/41704780/) · queried not full read.

**Respiratory preservation leaves the functional question open.** NV354 attenuated a 20% deficit in complex I-linked respiratory capacity in brain homogenates after a metabolic insult in rats. Figure 5. A tissue respiratory response cannot establish improved ATP recovery in an active neuron. No creatine arm or neuronal repeat response. Test whether the agent supplies usable carbon with glucose present and cytosolic substrate matched. [PMID 36282352](https://pubmed.ncbi.nlm.nih.gov/36282352/) · queried not full read.

**A bypass needs to preserve work beyond both single agents.** If pyruvate carbon access limits oxidation, a separate supply at complex II might complement creatine loading. If mitochondrial signalling or ATP use limits recovery, more carbon may accomplish little. No proof of independence from neuronal MCT2, or of any extra benefit over creatine in WOREE. Require absolute and fractional PCr restoration and a better second evoked response than either constituent without pathological recruitment. [PMID 41704780](https://pubmed.ncbi.nlm.nih.gov/41704780/) · queried not full read.

## Reproducibility and next questions

[Code](cycle65.py) uses the pinned P17 inputs plus the mouse Ensembl release 92 cDNA file listed in the redox lipid recovery input manifest. Run from repository root with an existing output directory. Maximum genomic span of a coding transcript on a chromosome, unique detected gene symbols, squared log distance for mean CPM, detection and span. Control-only matching still restricts to joint positive expression. Gate, neighbour count and no-span sensitivities are included. Duplicate computations agreed.

Next questions. A. Is a malate-aspartate shuttle signature stronger than pyruvate entry after subtype matching? B. Could complex II support fail when oxaloacetate rises? C. Could succinate worsen membrane oxidation on reoxygenation? D. Does NV354 deliver usable carbon or primarily another active product?

## Decision and delivery review

Compare cytosolic production with matrix transport before assigning any bypass. Weaken the rationale for automatically combining lactate and pyruvate. Keep NV354 with creatine on hold.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| Creatine (supplement) + Pyruvate (metabolic substrate) | Stable | 3 → 3 | 9 → 9 (C) | No new central exposure evidence for the combination. RNA cannot set a dose or select responders. |
| L-lactate (metabolic substrate) + Pyruvate (metabolic substrate) | Weakened | 23 → 23 | 16 → 16 (D) | No new joint delivery evidence. Retain the route barrier and require a comparison to pyruvate alone. |
| NV354 (investigational drug) + Creatine (supplement) | New | New → Hold | New → Hold (H) | H. Labelled succinate in mouse brain provides a lead for mechanism testing. Human joint neuronal exposure remains unknown. |

[Decisions](cycle65_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.65.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.65.json)
