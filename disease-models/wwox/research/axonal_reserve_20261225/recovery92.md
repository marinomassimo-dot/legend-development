# WOREE | Does nicotinamide entry or downstream salvage deserve the next comparison?

2026-12-27T06:42:00Z · Research cycle 92 · Public evidence · No clinical use

Quantify matched cell classes in the public mosaic. Relate precursor entry to neural NAD production and consider the sign of adenosine feedback during activity. Audit the human exposure denominator.

Lead recovered 26 features from the public perturbation atlas and compared both control groups. Keplero looked for alternative entry and direct axonal incorporation. SCI_CODEX compared activity regimes. Galeno checked experimental concentrations and the denominator for parent nicotinamide in CSF.

## A · Entry and incorporation leave different signatures

**Neither transporter shows a large uniform reduction.** Within subclass 052, Slc29a1 and Slc29a2 Wwox-guide ratios were 0.922 and 0.932 with 138 and 108 UMIs. Relative detection was 0.970 and 1.053. For GABA broadly, expression ratios were 1.010 and 1.039. Five depth bands and shared support within mouse, batch and predicted groups. In 052 both genes contributed lower means in five of eight litters. The broad inhibitory group includes 052. Neither transcript demonstrates a transport defect. [Matched contrasts](cycle92_supply.tsv) and [control and unit checks](cycle92_units.tsv). [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**A downstream difference is more visible in predicted excitatory profiles.** In matched excitatory profiles Slc29a1 was 1.156, Nampt 1.071 and Nmnat2 0.912. Nmnat2 relative to Nampt was 0.852 overall, 0.823 and 0.882 against separate controls. For 052 this ratio was 1.001. Nmnat2 contributed a lower excitatory mean in seven of eight litters. RNA profiles are from a mosaic screen. Differences between classes were selected retrospectively. No axonal NMN to NAD ratio or SARM1 activity is available. [Pathway contrasts](cycle92_contrast.tsv). Nominal matched weights were 406 and 98 per arm respectively. No common support for chandelier or oligodendroglial calls. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## B · Can one tell entry from conversion?

**Transporter perturbation changes labelled nicotinamide accumulation.** Introduction of ENT1 or ENT2 in CHO cells increased labelled nicotinamide uptake 4.31 or 2.32 fold at 100 micromolar. Combined knockdown in two other cell models left about one quarter to one third of the original accumulation. Figure 1. Knockdown may be incomplete. These non-neural results cannot establish obligatory entry through either transporter or inhibition of adenosine export by nicotinamide.  [PMID 39885119](https://pubmed.ncbi.nlm.nih.gov/39885119/) · queried not full read.

**Axons can use the precursor without identifying the carrier.** In mouse sensory axons labelled nicotinamide supported new NAD production at a reported basal fractional rate of 6.9 percent per hour. Figure 4A and supplements. Tracer enrichment and sensory axons differ from a developing forebrain circuit. Distinguish parent accumulation, NMN formation, NAD synthesis and loss.  [PMID 27735788](https://pubmed.ncbi.nlm.nih.gov/27735788/) · queried not full read.

## C · The same transporter perturbation need not have the same sign

**Blocking transport can raise purine tone.** In nominally magnesium-free hippocampal preparations transport inhibition raised purine tone in seven of nine slices. Mean fEPSP fell to 20.5 percent of control. Figure 6C and text. The field amplitude is reported in text. This is a pharmacological perturbation of purine transport, not an observed nicotinamide effect.  [PMID 18957298](https://pubmed.ncbi.nlm.nih.gov/18957298/) · queried not full read.

**Blocking transport can remove restraint in another activity state.** During established activity following extracellular calcium withdrawal, transporter inhibitors reduced the sustained sensor current from 345 to 120 pA. Pyramidal neurons depolarized by 12 mV on average and firing increased. Figure 5C–E. Six slices for the sustained signal. Different ionic conditions and preparations. The two papers do not isolate a threshold for switching direction in WOREE.  [PMID 29066955](https://pubmed.ncbi.nlm.nih.gov/29066955/) · queried not full read.

## D · Parent exposure and the functional stopping rule

**Separate the cohort average from the selected responder mean.** At twelve months the treated adult group mean CSF nicotinamide was 18 micromolar. Only six of nineteen had elevated parent compound. Their subgroup mean was 57 micromolar. Figures 1–3. The 57 and 86 micromolar CSF and plasma values describe differently selected groups. Their ratio cannot estimate individual penetration. Neither represents unbound concentration at a neuronal membrane.  [PMID 40069789](https://pubmed.ncbi.nlm.nih.gov/40069789/) · queried not full read.

**A larger second response can mask a loss of restraint.** In CA3 under ictal activity, adenosine receptor blockade increased depolarising GABA responses and postdischarges. Figures 1–3. No inference of nicotinamide-induced blockade. A larger second field potential with more pathological recruitment fails the function criterion. Follow endogenous chloride, delivered spikes, inhibition and spontaneous discharges together.  [PMID 22496577](https://pubmed.ncbi.nlm.nih.gov/22496577/) · queried not full read.

## Reproducibility and next questions

[Code](cycle92.py) takes the public mosaic cache and an output path. Use [feature hashes](cycle92.sha256) and the existing resolution and mosaic readers. Three, five and ten depth bands, matched guide and both controls. Next compare the Nmnat2 to Nampt separation against other perturbations and independent tissues. Ask whether the functional case for nicotinamide survives if transport is preserved.

## Decision and delivery review

Carry the excitatory Nmnat2 to Nampt ratio forward for a specificity challenge. Separate drug access, precursor flux and adenosine feedback. No broad entry lesion established.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| Nicotinamide (NAM) (supplement) + Creatine (supplement) | Stable | 6 → 6 | 1 → 1 (A) | A conditional on separate central evidence. Parent elevation in six of nineteen adults is heterogeneous and penetration is not an individual 66 percent estimate. |
| Nicotinamide (NAM) (supplement) + Pyruvate (metabolic substrate) | Stable | 1 → 1 | 9 → 9 (C) | C retained. Heterogeneous nicotinamide CSF and uncertain pyruvate delivery remain separate limitations. |

[Decisions](cycle92_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.92.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.92.json)
