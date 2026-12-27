# WOREE | Which partner reaches a usable pool?

2026-12-27T04:15:48Z · Research cycle 72 · Public evidence · No clinical use

Test the alternative that the brain has too little accessible creatine upstream of either kinase. Distinguish glutathione dependence from concurrent chemical interactions when choosing the second compound.

Lead returned to the cortical mosaic before inferring supply from the kinase contrast. SCI_CODEX examined synthesis, transport and glial donation. Keplero compared cellular contexts for NAC. Galeno tested whether a conjugate removes the inducer irreversibly. A free second reading raised a separate question about transmitter-driven glial export.

## A · Does neuronal creatine uptake look uniformly limited?

**The cortical mosaic gives little support for widespread loss of transporter RNA.** At five depth bands, matched guide to control Slc6a8 RNA ratios were 1.087 in GABA and 1.055 in glutamatergic cells. In Lamp5, Pvalb and Sst they were 1.096, 1.062 and 1.056. Omitting each litter left 1.053–1.131 for pooled GABA. Predicted classes, one postnatal perturbation screen, different support for each subset. RNA cannot establish surface delivery or uptake against an impaired ionic gradient. [Matched estimates](cycle72_supply.tsv). Sst omitted-litter range includes one. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**Removing creatine uptake from PV cells can affect network susceptibility.** After loss of the transporter in PV cells, animals had more frequent and longer kainate-provoked seizures than controls, with 18 mice per group. Figure 7g–k. The model establishes a requirement under that challenge. It cannot establish transporter insufficiency in WOREE or a response to supplementation.  [PMID 36882863](https://pubmed.ncbi.nlm.nih.gov/36882863/) · queried not full read.

**Partial return of brain creatine separates functional outcomes.** Perinatal transporter restoration in deficient mice brought brain creatine to roughly half the wild-type value. At P100 object recognition improved while Y-maze performance did not. Figure 6D–E and brain concentration results. The two tasks cannot supply a general threshold for inhibitory recovery.  [PMID 40729420](https://pubmed.ncbi.nlm.nih.gov/40729420/) · queried not full read.

## B · Can local synthesis or neighbouring cells replace uptake?

**Sparse synthesis counts prevent assigning the creatine source.** Gamt contributed only 8 molecules in matched inhibitory guide profiles and 26 in excitatory profiles at five bands. No oligodendrocyte or precursor stratum in isocortex supported all three arms at any of the three resolutions. Missing overlap cannot establish loss of synthesis. The oligodendroglial source remains unresolved.  [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**Separate tracer experiments show two distinct ways to build a neuronal pool.** Cultured granule neurons accumulated labelled exogenous creatine to 91 percent of the intracellular pool in one assay. In another, precursor labelling accounted for about 2.7 percent after 24 hours. Figure 2 and Table 2. Culture media and starting pools differ. These figures cannot be added or used to estimate in vivo reliance.  [PMID 22536786](https://pubmed.ncbi.nlm.nih.gov/22536786/) · queried not full read.

**A glial synthesis defect can change myelin repair without demonstrating export.** Conditional Gamt loss delayed remyelination after a focal lesion, with lower lesion MBP coverage at day 20. Figure 6. This result can reflect a requirement within glia. Transfer into a neighbouring axon was not measured.  [PMID 36732069](https://pubmed.ncbi.nlm.nih.gov/36732069/) · queried not full read.

**Could inhibitory transmission recruit a local creatine supply?.** In engineered 293 cells the apparent rate of creatine export fell from 428 to 25 pmol per minute per mg between HEPES-containing and zwitterion-free buffers. GABA could drive exchange with an EC50 near 0.8 millimolar. Figures 3 and 5. Physiological exposure at a glial membrane, direction of transfer and the identity of a natural driver remain open. Reserve judgement until spatial overlap and duration of the relevant transient are known. Compare with controls for buffer-driven transport. [PMID 39792585](https://pubmed.ncbi.nlm.nih.gov/39792585/) · queried not full read.

## C · Will a cysteine donor translate into new glutathione?

**The small coordinated change in synthesis genes warrants a class check.** In the same GABA profiles Slc1a1 was 1.048 while Gclc, Gclm and Gss were 0.865, 0.913 and 0.885. In excitatory profiles they were 0.988, 0.977, 1.056 and 0.904. Lamp5 Gclc alone was 1.129. A small exploratory contrast. Inhibition of synthesis, a cell-type interaction and cysteine sufficiency have not been established. Test the influence of general RNA composition.  [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**NAC protection was sensitive to synthesis blockade in a cysteine transport model.** In EAAC1-deficient mice, blocking GCL prevented the NAC-related gain in neuronal glutathione and protection against oxidative markers in a later slice challenge. Figures 2–3. The animal prevention arm is distinct from the adult CSF analysis in this paper. It did not measure train recovery.  [PMID 26572666](https://pubmed.ncbi.nlm.nih.gov/26572666/) · queried not full read.

**Protection can persist under attempted synthesis blockade in another system.** HT22 cells showed less lipid oxidation and better viability when NAC was present during BSO exposure. Figure 3H–N. A cell line and different injury. Residual synthesis during the combined condition remains unresolved. The result cannot identify persulfides or direct scavenging as the route.  [PMID 42032582](https://pubmed.ncbi.nlm.nih.gov/42032582/) · queried not full read.

## D · Does conjugation eliminate exposure to the inducer?

**A medium measurement and cellular uptake answer different questions.** In a human lens epithelial system, mass spectrometry found no decrease in free sulforaphane in medium after one hour with NAC. Results referring to S2.2. The matrix, processing, concentration and endpoint differ from Hep3B radiolabel uptake. The free fraction in living neural tissue remains unknown.  [PMID 34854886](https://pubmed.ncbi.nlm.nih.gov/34854886/) · queried not full read.

**Conjugated sulforaphane can regenerate parent compound.** In human plasma ex vivo the NAC conjugate had a reported half-life of 19 minutes and released detectable parent, which subsequently declined. Figure 5c–d. Ex vivo stability cannot set an administration interval or estimate brain target engagement. Measure free parent and intracellular response across orders of exposure. Conjugate detection alone cannot classify the combination as effective or incompatible. [PMID 34202008](https://pubmed.ncbi.nlm.nih.gov/34202008/) · queried not full read.

## Reproducibility and next questions

[Code](cycle72.py) takes the public mosaic cache and destination directory, using [gene hashes](cycle72.sha256) and the existing fetch utility. Match each subset separately within source, batch, group, subclass and depth. Average each arm in weighted CPM and divide by the arithmetic mean of the two controls. Drop one litter without refitting. Zero reads under sparse capture are uninformative. Next compare the spatial GABA signal with glial transport, verify alternative export routes, test if the inhibitory synthesis contrast is selective and decide whether the two could coincide in one circuit.

## Decision and delivery review

Preserve both creatine pairs as conditional tests and distinguish NAC response by synthesis competence. Reopen glial release as a question only. Neither co-presence nor separation of NAC and sulforaphane has established superiority.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + Creatine (supplement) | Stable | 13 → 13 | 3 → 3 (B) | No shared central exposure or glial transfer measurement. The expression screen does not remove a delivery constraint. |
| Creatine (supplement) + Pyruvate (metabolic substrate) | Stable | 3 → 3 | 9 → 9 (C) | No upward change from animal transporter restoration. Joint access to a working human terminal remains unverified. |
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Stable | 1 → 1 | 3 → 3 (B) | Parent regeneration in plasma is compatible with reversible conjugation. This cannot establish simultaneous engagement in brain. |

[Decisions](cycle72_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.72.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.72.json)
