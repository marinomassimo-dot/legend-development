# WOREE | Does efflux remove a protective agent or supply a neighbouring neuron?

2026-12-27T06:09:57Z · Research cycle 85 · Public evidence · No clinical use

Check whether Abcc1 changes imply different final levels, whether its substrates include the measured agents, and which compartment could benefit from retaining glutathione.

Lead compared baseline levels and shifts across shared animals. Keplero reviewed astrocyte-to-neuron support. SCI_CODEX checked conjugate transport. Galeno separated NAC transport from that of the sulforaphane conjugate. These comparisons do not assume that expression identifies direction of flux.

## A · Compare the endpoint as well as the change

**Most of the relative contrast starts in the controls.** Across 35 shared mice the ratio between Pvalb 052 and other inhibitory profiles was 0.608 for control Abcc1 and 0.914 for Wwox guides. The corresponding normalized guide means were 44.5 and 48.7 UMI per million. The quotient of guide effects was 1.504. An increase relative to a lower starting level does not make the perturbed Pvalb group the higher expressing group. The two classes may also differ in total cellular RNA. [Three arms](cycle85_levels.tsv). The 1.504 relative contrast is 0.914 divided by 0.608 within rounding. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**An internally stable contrast is not necessarily specific.** The central 95 percent litter resampling interval for the Abcc1 quotient was 1.198 to 1.854. In the matched screen, 125 of 1,281 other targets gave a quotient as large. With detection frequency, the quotient fell to 1.366 and 142 targets matched or exceeded it. Other genetic targets do not constitute a randomized null. The exploratory multigene tails were selected post hoc and cannot establish specificity. [Resampling](cycle85_overlap.tsv) and [other perturbations](cycle85_depth.tsv). The same animals and shared control families are reused. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## B · Separate conjugated sulforaphane and NAC

**MRP1 can export a glutathione conjugate and shorten induction.** In engineered cells and membrane vesicles, MRP1 transported the sulforaphane glutathione conjugate. Nuclear NRF2 persisted for less time in MRP1 expressing cells, particularly with GSTP1. Figures 1–2 and 4–6. Non-neural cells. This does not show that raising ABCC1 transcription reduces neuronal GSH or that MRP1 is the only route.  [PMID 18204073](https://pubmed.ncbi.nlm.nih.gov/18204073/) · queried not full read.

**A transporter result for NAC differs from that for the inducer conjugate.** Juvenile rat plasma NAC exposure increased 1.65-fold and brain exposure 2.41-fold with probenecid. NAC transport was detected via OAT1 and OAT3 but not in the MRP1 or MRP4 vesicle assays. Figures 1–2 and 5. Dividing exposure increments gives a relative brain to plasma shift of about 1.46. It cannot locate a barrier, identify unbound concentrations or prove an MRP1 mechanism.  [PMID 27278858](https://pubmed.ncbi.nlm.nih.gov/27278858/) · queried not full read.

## C · Challenge the assumption that retention is protective

**Higher astrocyte GSH can accompany loss of oxidized glutathione export.** Mrp1-deficient mouse astrocytes contained about 50 percent more GSH. Release fell from about three to one nmol per hour per mg and stress-associated GSSG export became undetectable. A larger intracellular pool is compatible with impaired export. No paired synaptic response.  [PMID 16539673](https://pubmed.ncbi.nlm.nih.gov/16539673/) · abstract only.

**Astrocyte export was required for protection in a coculture.** In a mutant SOD1 astrocyte model, glial NRF2 protected motor neurons. Reducing Mrp1 expression or activity abolished the survival benefit. Figures 2–3. One study with converging perturbations. Total glutathione and survival cannot specify the transferred molecular species, cortical physiology or WOREE rescue.  [PMID 19074031](https://pubmed.ncbi.nlm.nih.gov/19074031/) · queried not full read.

**An export response does not require detectable induction of transporter RNA.** In a separate mixed culture, blocking MRP1 prevented protection associated with astrocyte glutathione release. The authors did not detect a change in steady-state Mrp1 RNA after cytokine exposure. Figure 6 and supplementary result S2. Pharmacological perturbation is not selective proof of the route. No intervention on WWOX.  [PMID 30044427](https://pubmed.ncbi.nlm.nih.gov/30044427/) · queried not full read.

## D · Which premise changes the ranking?

**Blockade could preserve inducer exposure and diminish intercellular support.** Measure unbound parent, conjugate efflux, glial GSH and GSSG release, neuronal GSH synthesis and second-train inhibition independently. The retention explanation loses support if neuron-specific recovery worsens while astrocytic stores increase. The premise depends on substrate and cell type. No triple combination or general MRP1 blockade is supported by these studies.  [PMID 19074031](https://pubmed.ncbi.nlm.nih.gov/19074031/) · queried not full read.

## Reproducibility and next questions

[Code](cycle85.py) repeats the cycle 82 procedure with the [cycle 84 feature hashes](cycle84.sha256). The comparison with other targets conditions on overlap mass within a factor of 1.5, five depth bands and paired class contributions within mouse. Next examine which non-transport effects could account for apparent benefit from probenecid and whether extracellular glutathione reaches neurons as a usable substrate.

## Decision and delivery review

Weaken the simple retention rationale for NAC with probenecid. Retain the distinct exposure question. New information about efflux must be interpreted by species and cellular source.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + Probenecid (prescription drug) | Weakened | 6 → 6 | 3 → 3 (B) | B retained on separate injury-specific evidence. Direct parent transport evidence favours organic anion transporters. The cellular benefit of retaining GSH is unresolved. |
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Stable | 1 → 1 | 3 → 3 (B) | B retained. CNS coexposure and the local persistence of the active species remain uncertain. |

[Decisions](cycle85_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.85.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.85.json)
