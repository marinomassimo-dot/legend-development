# WOREE | Does NAC change how much sulforaphane reaches a target?

2026-12-27T06:05:34Z · Research cycle 84 · Public evidence · No clinical use

Compare the timing and matrix of the two agents. Separate loss of cellular exposure from feedback after glutathione synthesis. Determine whether either mechanism has been resolved in WWOX.

Keplero assessed uptake and washout, SCI_CODEX compared the neural models, Galeno separated central analytes and Lead reviewed the primary panels and recalculated exposure scales. Repeated sampling does not create independent people. No treatment schedule is inferred.

## A · A chemical interaction can mimic biological antagonism

**NAC reduced cellular accumulation of a labelled inducer.** At a 500 to 1 NAC to sulforaphane molar excess, the authors reported eightfold lower cellular radioactivity from labelled sulforaphane in Hep3B cells and a greater than 28-fold reduction in the protein fraction at four hours. Figure 2A right and results for Table S2. Total label does not specify free parent. The direct medium chromatogram for another isothiocyanate must not be assigned to sulforaphane.  [PMID 20541518](https://pubmed.ncbi.nlm.nih.gov/20541518/) · queried not full read.

**Removing extracellular NAC can restore an effect.** Removing NAC before sulforaphane restored protection against pyroptosis in the macrophage assay and partially restored inhibition of cytokine processing. Figure 5. This effect was studied outside neurons on an inflammasome endpoint. Restoration supports a role for overlap. It does not establish a neural NRF2 mechanism.  [PMID 26269198](https://pubmed.ncbi.nlm.nih.gov/26269198/) · queried not full read.

**A conjugate can return parent compound.** In human plasma incubations the reported mean disappearance half-life of the NAC conjugate was 19 minutes and parent sulforaphane appeared. Figure 5. Ex vivo plasma kinetics cannot predict neuronal free concentrations. Treating conjugation as permanent elimination would overstate antagonism.  [PMID 34202008](https://pubmed.ncbi.nlm.nih.gov/34202008/) · queried not full read.

## B · Can prior induction preserve the intended benefit?

**A neural cell line shows loss of transcriptional induction.** In PC12 cells NAC one hour before sulforaphane blocked induction of Gpx4, Nqo1 and Sod1 at four hours. A second inducer retained activity. Figure 14 and accompanying text. This is a cell line and a transcriptional endpoint. No functional comparison at equal intracellular sulforaphane.  [PMID 38925635](https://pubmed.ncbi.nlm.nih.gov/38925635/) · queried not full read.

**A larger nominal thiol excess can coexist with a response after earlier induction.** In cortical cultures, sulforaphane preceded acute NAC by 24 hours. Mitochondrial hyperpolarization at 25–30 minutes was greater with the pair in the reported comparison even at a nominal molar ratio of 2000 to 1. Republished study, Figure 2 and culture methods. Different assays and cells preclude inferring an order effect from this contrast. Membrane potential alone cannot establish useful recovery. The in vivo study included subsequent inducer alone. [Nominal comparisons](cycle84_nominal.tsv). A universal cutoff based on the input ratio would be inappropriate. [PMID 31145451](https://pubmed.ncbi.nlm.nih.gov/31145451/) · queried not full read.

## C · Bound the exposure extrapolation

**Most CSF samples cannot quantify the parent.** In a subarachnoid haemorrhage substudy, 5 of 95 CSF samples were above the parent quantification limit of 5 ng/mL or 0.0282 micromolar. For glutathione and NAC conjugates, 5 of 96 and 0 of 96 exceeded their respective limits. Figure 3 and pharmacokinetic results. The 6 micromolar hepatic condition is about 213 times this parent measurement limit. The limit is neither a zero concentration nor an efficacy threshold. Repeated samples and barrier injury constrain transfer. [Conversions](cycle84_exposure.tsv). Separate parent, conjugated and unbound forms. Do not combine concentrations from different trials into a neuronal ratio. [PMID 39028412](https://pubmed.ncbi.nlm.nih.gov/39028412/) · queried not full read.

**A paediatric CSF measurement concerns a different partner.** In severe paediatric brain injury with probenecid, reported total CSF NAC means were 269.3 and 467.9 ng/mL at 24 and 72 hours, approximately 1.65 and 2.87 micromolar. Figure 3A. Total NAC is not the free thiol concentration. No sulforaphane arm, intact-barrier comparison or component-alone estimate of probenecid contribution.  [PMID 28686657](https://pubmed.ncbi.nlm.nih.gov/28686657/) · queried not full read.

## D · Which signal could explain unequal intracellular exposure?

**An efflux candidate shows opposite relative shifts with similar final abundance.** At five depth bands Abcc1 was 1.359 in Pvalb 052 and 0.808 in other inhibitory profiles versus their respective controls. The guide means were nevertheless close at 43.4 and 44.0 UMI per million. The two control means differed. Nfe2l2 contributed only two and one guide molecules respectively, making it unsuitable to infer transcription factor activation. Carrier RNA does not establish efflux or altered drug retention. [Panel](cycle84_supply.tsv) and [sampling units](cycle84_units.tsv). Compare the classes in shared animals before prioritizing the efflux hypothesis. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## Reproducibility and next questions

[Code](cycle84.py) takes the same public mosaic cache with [features](cycle84.sha256) and an output path. ng/mL divided by molar mass in g/mol gives micromolar. Nominal concentrations are experimental context only. A decisive comparison separates joint exposure, preceding induction and washout at equal intracellular parent availability. Check absolute extracellular and intracellular glutathione species, export, glutamate and second response. No oral timing recommendation follows.

## Decision and delivery review

Retain a high priority for resolving the interaction. The evidence weakens an assumption of concurrent complementarity. A sequence comparison has more decision value than another pooled antioxidant measurement.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Weakened | 1 → 1 | 3 → 3 (B) | B. Separate human studies do not establish joint active exposure. Conjugate reversibility prevents treating every interaction as irreversible loss. |
| N-acetylcysteine (NAC) (medicine and supplement) + Probenecid (prescription drug) | Stable | 6 → 6 | 3 → 3 (B) | Paediatric coexposure is injury-specific. No central exposure upgrade from conversion of reporting units. |

[Decisions](cycle84_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.84.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.84.json)
