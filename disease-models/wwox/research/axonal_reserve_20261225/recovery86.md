# WOREE | Can a gain in NAC exposure be distinguished from an effect on channel activity?

2026-12-27T06:13:58Z · Research cycle 86 · Public evidence · No clinical use

Separate pharmacokinetics, transmitter release and transfer of glutathione precursors. Compare the scale of a measured CSF exposure with channel pharmacology and test whether the Wwox screen identifies a cell target.

Galeno checked units and corrected the concentration panel. Keplero separated cell-specific and global loss. SCI_CODEX reviewed precursor transfer. Lead verified the concentrations against the table text and repeated the public screen. The relevant concentration panels are [Figure 3A and 3B](https://pmc.ncbi.nlm.nih.gov/articles/PMC5501440/#pone.0180280.g003). The earlier study locator was corrected in place.

## A · Separate CSF concentrations from cellular target engagement

**Probenecid in CSF is measurable without resolving the neural target.** The reported group means of 5.4, 6.2 and 4.6 micrograms per mL at 24, 48 and 72 hours correspond to 18.9, 21.7 and 16.1 micromolar probenecid. Figure 3B, total CSF after severe paediatric brain injury. The individual peak, unbound concentration and exposure in WOREE neurons are unknown. [Conversions](cycle86_probenecid.tsv). The paired thiol measurement is in Figure 3A. [PMID 28686657](https://pubmed.ncbi.nlm.nih.gov/28686657/) · queried not full read.

**A large direct channel block is a weak default explanation.** The approximate half-inhibitory concentration for pannexin currents in the oocyte study was 150 micromolar, almost seven times the highest of those three mean CSF concentrations. Figure 2. Comparisons across species, preparations and total versus free levels cannot determine occupancy or rule out a partial effect. Do not equate transport inhibition with channel inhibition.  [PMID 18596212](https://pubmed.ncbi.nlm.nih.gov/18596212/) · queried not full read.

**Human peripheral and cerebral tracer responses can diverge.** In seven adults probenecid reduced urinary clearance of tracer radioactivity relative to plasma by about half. No clear cortical or cerebellar elimination change was detected. Figures 3–5. Limited sensitivity for slow brain elimination. This is neither NAC kinetics nor a direct test of astrocytic glutathione export.  [PMID 39920267](https://pubmed.ncbi.nlm.nih.gov/39920267/) · queried not full read.

## B · Can global inhibition cancel two opposite effects?

**Neuronal and astroglial channel deletion can oppose one another.** In a kainate comparison, mean times from the first EEG spike to status were 14.69 minutes in controls, 21.80 with neuronal deletion, 10.69 with astroglial deletion and 12.76 with global deletion. Figure 3B, 7, 6, 6 and 6 mice respectively. The global difference was not significant. This is a progression endpoint in a provoked model. First seizure and repeated physiological responses are distinct.  [PMID 33910381](https://pubmed.ncbi.nlm.nih.gov/33910381/) · queried not full read.

**A pharmacological effect can persist as a separate question after gene deletion.** Probenecid blocked NMDA-associated microglial extension in CA1, while the response remained observable after Panx1 deletion. Figures 8 and 10. A mechanistic specificity check in another preparation. The comparison does not establish a specific alternative transporter.  [PMID 25100586](https://pubmed.ncbi.nlm.nih.gov/25100586/) · queried not full read.

## C · Distinguish neuronal retention from extracellular processing

**The pair can outperform NAC after direct neuronal injury.** After mechanical stretch, the combination improved intracellular GSH preservation and reduced neuronal death compared with NAC alone. Figure 1A and D. Neuronal injury and survival do not measure donor glial supply or a second functional response. An incremental result does not by itself establish synergy.  [PMID 26830358](https://pubmed.ncbi.nlm.nih.gov/26830358/) · queried not full read.

**Extracellular processing can supply a substrate for neuronal synthesis.** In neuron and astrocyte cultures, inhibition of gamma-glutamyl processing removed the neuronal GSH gain. Cysteinylglycine and cysteine with glycine supported synthesis at similar half-maximal concentrations. Figures 4–7. Processing is one route under those conditions. This does not demonstrate dominant entry of intact glutathione in WWOX neurons.  [PMID 9880576](https://pubmed.ncbi.nlm.nih.gov/9880576/) · queried not full read.

## D · What does the public Wwox screen actually support?

**A purinergic signal needs a cell identity check.** At five depth bands Panx1 guide to control was 1.014 in Pvalb 052 and 1.016 in predicted excitatory cells. P2rx7 was 1.448 and 1.333 on only 33 and 63 guide molecules respectively. Slc1a1 was 1.045 and 0.988. Ggt1 and the organic anion transporters were sparse. RNA in a neuronal profile cannot assign receptor protein or barrier function. [Panel](cycle86_supply.tsv) and [sampling units](cycle86_units.tsv). [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**A glial origin remains a serious alternative.** A reporter and nanobody comparison detected dominant P2X7 protein in microglia, Bergmann glia and oligodendrocytes and did not verify widespread neuronal expression. Mouse model and detection sensitivity matter. Neuronal assignment requires independent protein and functional evidence even if the nuclear RNA survives a contamination check.  [PMID 30074479](https://pubmed.ncbi.nlm.nih.gov/30074479/) · queried not full read.

## Reproducibility and next questions

[Code](cycle86.py) takes the same public cache with [features](cycle86.sha256) and an output path. Concentrations in micrograms per mL are multiplied by 1000 and divided by 285.36. Compare free NAC at equal exposure, glial precursor support, initial and late inhibition, and recovery of normal activity separately. Next test co-detection of glial transcripts and genomic overlap before assigning the receptor to neurons.

## Decision and delivery review

Retain the exposure comparison, separate cell-specific effects and check glial origin before considering a purinergic mechanism. No new channel intervention earns a position.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + Probenecid (prescription drug) | Stable | 6 → 6 | 3 → 3 (B) | B. Evidence for systemic disposition is stronger than evidence for target engagement at brain channels. Injury-specific CSF measurements do not identify free neuronal exposure. |
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Stable | 1 → 1 | 3 → 3 (B) | No gain in joint exposure evidence from the separate NAC and probenecid study. |

[Decisions](cycle86_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.86.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.86.json)
