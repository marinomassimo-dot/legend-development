# WOREE | How much protection can the active enzyme retain?

2026-12-27T04:11:44Z · Research cycle 71 · Public evidence · No clinical use

Could a few large counts explain the kinase result? What evidence connects available creatine to release, and can a thiol preserve or restore enzyme function quickly enough?

Lead tested leverage, shuffled assignments within the same mouse screen and recalculated two public release contrasts. SCI_CODEX challenged the terminal interpretation, Keplero separated kinds of enzyme damage and Galeno tested a direct chemical explanation. A competing explanation is altered substrate delivery to a normal enzyme.

## A · Challenge the class contrast

**High counts amplify the contrast but one profile does not explain it.** With five depth bands and shared mouse support, limiting high CPM to the pooled class and gene 90th percentile gives Ckmt1 to Ckb contrasts of 0.661 in Lamp5 and 1.484 in Sst. Capping at one count before depth adjustment gives 0.872 and 1.278. Detection gives 0.957 and 1.210. The lowest uncapped Sst over Lamp5 contrast after removing one profile per class is 2.038. Only 38 and 23 contributing guide profiles. The order is robust to individual influence, the size depends on count information. [Caps](cycle71_caps.tsv) and [omissions](cycle71_omit.tsv). [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**A local reassignment check leaves selection bias open.** Under reassignment within exact matched strata, 9 of 20000 draws reached both observed directional extremes and 30 reached or exceeded the observed ratio of 2.386 on shared support at five bands. The same screen suggested these classes and genes. Exchangeability is uncertain. Neither count is a confirmatory probability or independent replication. [Sensitivity across support and depth choices](cycle71_shuffle.tsv). [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## B · Locate the energy requirement

**Mitochondrial location can change terminal reliance on phosphocreatine.** In salamander cones with mitochondria distant from the terminal, kinase inhibition impaired the postsynaptic response and supplying ATP to the cone prevented the fall. The vascularized mouse retina tolerated loss of brain creatine kinase much better. Figures 4 and S9. Species, terminal structure and chronic compensation differ. The relevant location of mitochondria in WWOX inhibitory axons is unknown.  [PMID 20445106](https://pubmed.ncbi.nlm.nih.gov/20445106/) · queried not full read.

**Changing the release contrast changes the GABA direction.** Recalculated GABA release in WT and transporter loss preparations was 0.324 and 0.257 nmol/min for stimulated minus basal, seven samples per group. The calcium increment was 0.307 and 0.382 in a separate series of five per group. Creatine itself showed a lower increment in both. Figure 5 B–G. These two contrasts have different baselines and preparations. No significant GABA difference was established. No identified interneurons, depletion trajectory or second response. [Public workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10735228.1/elife-89317-fig5-data1.xlsx) and [recalculation](cycle71_release.tsv). [PMID 38126335](https://pubmed.ncbi.nlm.nih.gov/38126335/) · dataset only.

## C · Identify the lesion and the window

**Glutathione can protect before a kinase lesion becomes persistent.** In rat cortical cytosol exposed to 3-hydroxykynurenine, concurrent glutathione preserved kinase activity. Delayed addition did not restore it. Different injury chemistry. Protection by glutathione does not show that NAC reaches the same site, works after injury or preserves terminal function.  [PMID 17097623](https://pubmed.ncbi.nlm.nih.gov/17097623/) · abstract only.

**Protein damage can also reduce activity at unchanged abundance.** PIMT-deficient mice had approximately 30% lower brain kinase activity at similar protein abundance. In aged recombinant human CKB, PIMT with its methyl donor restored 69% of lost activity and removed 57% of isoaspartyl sites. Figures 2, 3, 5 and 6. This is a separate damage mechanism. A low activity per protein does not by itself identify reversible thiol injury.  [PMID 24955845](https://pubmed.ncbi.nlm.nih.gov/24955845/) · queried not full read.

## D · Can direct scavenging act on the time scale of a train?

**Two central NAC estimates draw on the same adult cohort.** The plotted total CSF estimate of 10.1 micromolar reuses the clinical series reported in PMID 25765302. Treat 9.26 and 10.1 as sensitivity inputs from a single family. Figure 6 and prior adult Parkinson study. CSF sampled near 90 minutes cannot specify local free compound at a human neuronal kinase. [Earlier source](https://pubmed.ncbi.nlm.nih.gov/25765302/). [PMID 26572666](https://pubmed.ncbi.nlm.nih.gov/26572666/) · queried not full read.

**Direct peroxide removal by NAC is too slow in this reference calculation.** Using Table 1 at 37 degrees Celsius and a constant accessible 10.1 micromolar NAC, the simple reaction would consume 0.0097 percent of peroxide in 60 seconds. The alternative rate measured at 25 degrees gives 0.0515 percent. Sensitivity calculation in an idealized volume. It excludes glutathione production, enzyme catalysis, disulfide exchange, changing concentrations and other oxidants. [Kinetic calculation](cycle71_kinetics.tsv). Fraction removed equals one minus exp of minus rate constant times molarity times seconds. The two rates come from different experiments. [PMID 34208683](https://pubmed.ncbi.nlm.nih.gov/34208683/) · queried not full read.

**A faster chemical reaction would still leave metabolism unresolved.** At the same hypothetical concentration the measured 37 degree rate constant of 2.36 per molar per second gives 0.143 percent removal in one minute. Figures 3–4. This is a matched chemical illustration. Neither equal free brain concentrations nor superiority of a compound was observed.  [PMID 31862934](https://pubmed.ncbi.nlm.nih.gov/31862934/) · queried not full read.

**A thiol and an electrophile may require separate timing controls.** In Hep3B cells, high extracellular NAC exposure reduced uptake of radiolabel from sulforaphane about eightfold. A simultaneous pair may alter the available inducer before glutathione changes. Figure 2A. Millimolar exposure in cancer cells is far above the adult CSF reference. Neural antagonism remains unproven. Compare parent and conjugate exposure with simultaneous and separated timing before inferring a signalling interaction. [PMID 20541518](https://pubmed.ncbi.nlm.nih.gov/20541518/) · queried not full read.

## Reproducibility and next questions

[Class sensitivity](cycle71.py) uses the cycle 69 cache and a destination directory. Shuffle arm labels within matched strata keeping their sizes, seed 20261227. [Release](cycle71_release.py) takes the checked workbook and destination. [Kinetics](cycle71_kinetics.py) takes only a destination. Questions carried ahead are substrate uptake versus synthesis, GSH dependence versus direct thiol chemistry, timing of inducer exposure, and the choice of buffering versus replenishment at equal work.

## Decision and delivery review

Retain a prevention comparison for NAC with creatine. Stop using rapid direct peroxide removal to support the pair. Keep the delivery order unchanged.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + Creatine (supplement) | Stable | 13 → 13 | 3 → 3 (B) | Repeated adult CSF estimates count once. Direct peroxide chemistry is slow in the reference calculation. Local joint access is unmeasured. |
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Stable | 1 → 1 | 3 → 3 (B) | A high concentration interaction in cultured cells cannot establish a central exposure penalty in WOREE. |
| Pyruvate (metabolic substrate) + N-acetylcysteine (NAC) (medicine and supplement) | Stable | 3 → 3 | 9 → 9 (C) | A chemical comparison at equal concentration gives no evidence that both substrates reach the same compartment. |

[Decisions](cycle71_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.71.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.71.json)
