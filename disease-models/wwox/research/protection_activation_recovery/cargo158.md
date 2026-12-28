# Cycle 158 · Is the impaired step recycling, first delivery or release?

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Deprioritize a simple dose-dependent WWOX to Rab11a expression mechanism. Keep the distinction between first delivery of a mature protein and recycling of a previously exposed molecule. Compare inhibition per arriving spike before choosing a supply partner. No new drug pair qualifies.

## 1 · What survives guide separation?

**Guide audit.** [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [code](cargo158.py), [input hashes](cargo158.sha256), [table](cargo158.tsv). Run python cargo158.py CACHE AUTHOR_METADATA OUT with [156](shuttle156.md) inputs. Rebuild three-arm support after restricting guide identity. Divide Rab11a by the geometric mean of arm-level Rab4a, Rab5a, Rab7, Rab8a and Rab10 profile means before estimating the guide contrast. This is a comparator panel and not a functional pathway score.

**Mismatch.** Annotated PV gives 1.382 for Rab11a relative to this panel. Every single-guide omission preserves the direction (1.268–1.395). Yet separating the four guides yields 1.243, 1.564, 0.902 and 1.450 (37, 13, 27 and 19 target profiles). The third has the lowest Wwox RNA fold, 0.524, with Rab11a 0.953. The second has Wwox 1.254 and Rab11a 1.488. Guide identity can move the denominator and cell mix. These are not measurements of editing efficiency. Stability on omission can hide a contrary single-guide result.

**Which cargo.** In PV, Cacna2d2 has 1,020 guide UMIs versus 30 for Cacna2d1 and 20 for Cacna2d3, whereas in cortical excitatory profiles the counts are 196, 5,046 and 1,077 respectively. Gene lengths and different denominators preclude stoichiometry. Cacna2d2, Cacna1a and Cacna1b PV contrasts are 0.992, 1.057 and 0.963. The first is 0.937–1.067 on individual omissions. No demonstrated shortage of these transcripts. Surface localization and assembly could still fail.

## 2 · Production, sorting or active recycling?

**Activity.** [PMID 19699304](https://pmc.ncbi.nlm.nih.gov/articles/PMC2798579/), Figs 1–2 and 4, Huntington mice. Stable total Rab11, 3.4-fold higher membrane-associated amount, reduced nucleotide exchange assayed with recombinant substrate. [PMID 36604604](https://pmc.ncbi.nlm.nih.gov/articles/PMC9816018/), Figs 5–6, ATP9A loss, total Rab11 stable in N2a and active Rab11 reduced, with Rab5 also affected. [PMID 20357106](https://pmc.ncbi.nlm.nih.gov/articles/PMC3842456/), Figs 3 and 5, same Huntington line of evidence as [156](shuttle156.md). Active Rab11 restored surface EAAC1 from 57% to 97% of wild type. Cysteine uptake differences appeared at 10–50 µM and were not detected at 0.1–5 µM. [PMID 19752198](https://pmc.ncbi.nlm.nih.gov/articles/PMC2772576/), Fig 6 and S5 discussion, constitutive activation can slow recycling in normal fibroblasts. A high activity signal alone cannot stand in for recycling kinetics.

**Upstream.** [PMID 42523332](https://pmc.ncbi.nlm.nih.gov/articles/PMC13405132/), preprint Figs 3C, 5 and S4, [public review](https://doi.org/10.7554/eLife.112810.1.sa1) and [prior dossier](../drug_repurposing/continuous_compounds/d_mannose/README.md). In RPE1 cells, WWOX knockdown altered Golgi organization and surface lectin binding. Limitations include a single siRNA, no rescue and proximity rather than direct binding. The COG association and Rab11 regulators near EARP do not prove a neuronal WWOX–Rab11 step. Separate maturation and first surface delivery from return of prelabelled cargo. Normal recycling with abnormal maturation would redirect attention upstream.

## 3 · Calcium versus transmitter content

**Coupling.** [PMID 33986433](https://pmc.ncbi.nlm.nih.gov/articles/PMC8119971/), Fig 3B–C, dominant-negative Rab11a reduced surface CaV2.2 by about 44% with α2δ1 while sparing α2δ3 in dendrite-like neurites. [PMID 32414783](https://pmc.ncbi.nlm.nih.gov/articles/PMC7326358/), Fig 4F–J, developing cultures implicate α2δ3 and CaV2.2 in inhibitory events. [PMID 17329622](https://pubmed.ncbi.nlm.nih.gov/17329622/), abstract, prefrontal fast-spiking to pyramidal output depended on CaV2.1 rather than CaV2.2. The exact subunit and synapse matter. At equal arriving spikes compare bouton calcium, fusion and quantal content. A failure of calcium entry with preserved vesicular content weakens a primary filling problem.

## 4 · Why a trafficking probe is not a new pair

**Probe.** [PMID 20861389](https://pmc.ncbi.nlm.nih.gov/articles/PMC6633565/), Fig 8, chronic 1 mM gabapentin gave neurite surface α2δ2 around 60% with wild-type Rab11 versus 105% with S25N relative to the respective controls. Occlusion cannot identify selective action. [PMID 1373372](https://pubmed.ncbi.nlm.nih.gov/1373372/), abstract, single adult exposure study in five with CSF to plasma ratio 0.10 at six hours. This is not a measurement of intracellular exposure under sustained treatment. [PMID 18182059](https://pubmed.ncbi.nlm.nih.gov/18182059/), Fig 1d, acute 100 µM also reduced inhibitory currents by about 32% in a mouse locus coeruleus injury setting. Different circuit, state and timescale. Do not rank the probe as a partner.

**Next four questions.** Do the neuronal data support a secretory defect or a change in donor synthesis? How independent is evidence for a WWOX role upstream of recycling? Could maturation of α2δ2 alter function despite normal surface counts? Which existing metabolic comparisons would fail if trafficking, not supply, were limiting?
