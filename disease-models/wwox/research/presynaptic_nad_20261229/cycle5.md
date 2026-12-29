# 5 · Can the same compound help both sides of the balance?

**Current choice.** Separate a substrate response, a distal enzyme preservation response and an activity-dependent consumption response. An agent could help all three indirectly, for example by preserving local NMNAT2, but the same NAD endpoint is compatible with every route. A production probe plus an allosteric probe remains an experimental comparison. No pair qualifies as a demonstrated dual rescue.

## 5.1 A new stress test of NAMPT activation

[PMID 31324777](https://pmc.ncbi.nlm.nih.gov/articles/PMC6642140/), Figs. 2a–b, 4a–h and 5a–c. I recalculated six comparisons across the complete positive series and both tracer comparisons from [the source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC6642140.1/41467_2019_11078_MOESM4_ESM.xlsx). Use tab names and metabolite headers. Several A1 captions still describe earlier panel letters. This extends [the same study](cycle1.md), without adding a replication.

| Source series, four hours | NMN relative to control | NAD⁺ relative to control | Relative shift of NMN versus NAD⁺ |
|---|---:|---:|---:|
| A549, ascending SBI-797812 | 3.00, 6.60, 17.63 | 1.48, 1.73, 2.22 | 2.02, 3.83, 7.95 |
| Primary myotubes, same series | 1.43, 2.02, 2.48 | 1.15, 1.20, 1.22 | 1.24, 1.69, 2.03 |
| A549, labeled pool with SBI-797812 | 16.58 | 5.95 | 2.79 |
| A549, labeled pool with FK866 | 0.242 | 0.141 | 1.71 |

Reproduce with `python3 -B salvage.py /path/to/41467_2019_11078_MOESM4_ESM.xlsx`. [Full table](salvage.tsv) gives group sizes and omission bounds. Divide the fold of group means for NMN by that for NAD⁺. On dropping any one measurement independently from each of the four vectors, the lowest value across the six total-pool contrasts remains 1.137. All six median-based shifts also exceed one. The vehicle measurements recur, with 35 versus 32 in A549 and 24 per group in the myotube series. The tracer has five measurements per arm. Unclear biological independence. Omission bounds do not estimate biological uncertainty.

**The useful surprise.** Both activating and inhibiting NAMPT raised the ratio of *labeled* responses, while absolute label signals moved in opposite directions. A relative shift in labeled peak area is neither a molar NMN/NAD⁺ ratio nor evidence of SARM1 activation. Product labeling is also shaped by pool size and recycling, as in [PMID 27735788](cycle4.md). Compare appearance with pre-existing-pool loss. The SBI effect in the enzyme assay depends on ATP. Declining ATP might constrain the downstream conversion even as substrate increases.

A second trap concerns sample handling. SBI lowered H4 acetylation, an indirect readout compatible with a change in sirtuin activity. The PARP1 signal rose when the lysis step allowed additional PARylation. With this artifact blocked at lysis, SBI alone did not increase auto-PARylation, including against the oxidative challenge comparator. Quench immediately and verify with an independent intact-cell measurement before turning this into a consumption claim. A PARP inhibitor used solely during extraction cannot count as a biological intervention.

## 5.2 Can preserving NMNAT2 close the gap?

[PMID 40931339](https://doi.org/10.1186/s12964-025-02415-5), Figs. 2b–c, 3a–c and 5. Caffeine in the Wobbler model preserved cervical cord NAD at P41 (approximately 1.11 versus 0.92 in the mutant, wild-type reference about 1.13 in plot units, adjusted P = 0.0241, four per arm). ROS fell, adjusted P = 0.0007. The calnexin-normalized NMNAT2 protein comparison remained unresolved. Grip improved at P23 and P26 in the early series (16 per arm) with a late floor. These ages cannot establish mediation. Fig. 5 is a hypothesis. [PMID 32471290](https://doi.org/10.3390/antiox9060460), Figs. 4–5, had increased Nmnat2 RNA in dissociated cultures. [PMID 35730144](https://doi.org/10.1111/acel.13658), Figs. 2–3, shows the limits of inferring respiratory recovery from cofactor responses to NR and caffeine in precursor and astrocyte preparations. None establishes a terminal effect in WWOX loss.

[PMID 27732853](https://pmc.ncbi.nlm.nih.gov/articles/PMC5075525/), Figs. 3C–D, 4A–D. Lowering NMNAT2 removed much of the protection associated with lowering Skp1a in sensory axons. A separate experiment showed spontaneous degeneration with reduced axonal ATP after lowering NMNAT2. [PMID 23610559](https://pmc.ncbi.nlm.nih.gov/articles/PMC3627647/), Figs. 3 and 4, cautions that a variant with little vesicle co-migration can protect severed neurites. Stable protein, delivery to terminals, catalysis and post-injury survival are separable.

[PMID 30333228](https://doi.org/10.1074/jbc.ra118.004578), Figs. 3E–H and 4A–F, links JNK to SARM1 phosphorylation and catalytic activity in expression systems. This gives GNE-3511 a second plausible route to investigate alongside distal NMNAT2 preservation. It does not show both effects of the same upstream perturbation at functioning terminals. MEK and JNK should not be pooled as one target. [PMID 41619208](https://pubmed.ncbi.nlm.nih.gov/41619208/), abstract only, reports that the transcriptional dependency on MEK–ERK in sensory neurons did not generalize to cortical and spinal neurons.

[PMID 35737728](https://pmc.ncbi.nlm.nih.gov/articles/PMC9223315/), Fig. 4A–B. In fly larvae, extra dNMNAT did not prevent the developmental bouton overgrowth or the nerve cord cADPR signal from a catalytically enhanced dSarm1. This is a challenge to universal suppression, with a special genotype and developmental context. It does not demonstrate a developmental requirement for sustained activation in mammalian terminals.

## 5.3 Free brain exposure can bring its own hazard

[PMID 40529094](https://pmc.ncbi.nlm.nih.gov/articles/PMC12169474/), Fig. 7A–C and results immediately following. Compounds 16 and 22 in this paper are distinct from numbered NMNAT2 discovery compounds. Mouse unbound brain-to-plasma partition coefficients were 0.33 and 0.61, with oral bioavailability 55% and 38%. Biochemical potencies of 0.013 and 0.069 µM shift to 0.66 and 1.7 µM in the cortical axotomy assay, about 51 and 25 times as high. Assays differ in substrate, duration, intracellular exposure and endpoint. These ratios cannot provide a therapeutic margin.

Panel C concerns **22**. Its ATP-based viability readout worsened along part of the exposure curve under partial vacor challenge. The subsequent mouse work concerns **16**. At the lower exposures fatal events prevented NfL measurement in the vacor model. In sciatic nerve transection, low exposure increased NfL. Absence of the first measurement is informative censoring. High-exposure protection cannot clear a transient activation risk. This work overlaps mechanistically and in reporting with the [base-exchange studies](cycle1.md). Do not extend this liability automatically to a C311 ligand or assume the C311 ligand is safe.

[PMID 42736471](https://pubmed.ncbi.nlm.nih.gov/42736471/) and [PMID 33798699](https://pubmed.ncbi.nlm.nih.gov/33798699/) are abstract-only leads on B339 and a NAMPT series, respectively. Neither supplies verified free terminal exposure in the relevant model. Do not equate oral availability or peripheral conduction with a sufficient CNS time course.

## 5.4 Is CD38 an easier alternative?

[PMID 33871064](https://doi.org/10.1111/jnc.15367), Fig. 4, studied the timing of apigenin or NR in inflammatory glial activation. The timing comparisons do not estimate an incremental benefit from combining them. [PMID 32572044](https://pubmed.ncbi.nlm.nih.gov/32572044/), Fig. 6a–d, examined brain-region NAD after NR in male mice with a CD157 comparison. CD157 and CD38 must be kept distinct. [PMID 33468661](https://doi.org/10.1073/pnas.2023151118), Fig. 1D and text on S1C, identifies a reaction product. Finding nicotinamide as a product cannot establish feedback inhibition in viable terminals.

**Implication.** If the rescue is non-cell-autonomous, neuronal enzyme activity can remain unchanged as glia supply more usable precursor. Distinguish this from reduced terminal SARM1 with compartmental precursor enrichment, an independent catalytic comparison and evoked release. A lower total cADPR signal alone will not separate the two routes.

**Next questions.** Can NAM itself reduce a verified consumption route? Can a reduced precursor bypass NAMPT without accumulating a problematic intermediate? Which combination actually beats its better component? Does any intervention work in native neural material with evoked function preserved?
