# Cycle 160 · Can the target cell maintain inhibitory contacts?

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Add a target-cell question alongside intrinsic recruitment. In a separate disease model the same postsynaptic protein supports specific inhibitory contacts. In WWOX, a hippocampal signal warrants verification at the protein level, while a common donor shortage is not demonstrated. Keep ribitol plus NAD⁺ as an external comparison only.

## 1 · Does the target express the relevant cargo?

**Cells.** [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [code](anchor160.py), [input hashes](anchor160.sha256), [table](anchor160.tsv). Run python anchor160.py CACHE AUTHOR_METADATA OUT with [159](glyco159.md) inputs. Matched cortical excitatory profiles show Dag1 0.961, Fkrp 1.095 and Pomt2 1.12. Among 77 hippocampal excitatory guide profiles from 33 mice, Dag1 is 0.621 (40 guide UMIs, litter omissions 0.586–0.668) and Fkrp 0.733 (52 UMIs, 0.652–0.896). Pomt2 is 1.25, and Gmppb/Gmppa is 0.976. Removing state indicators gives Dag1 0.573 and Fkrp 0.899. The CA3 subset contributes only 14 Dag1 UMIs in 36 profiles and CA1-ProS only eight in eleven profiles. A zero from a sparse subgroup, e.g. Gmppb in dentate, does not identify absence of a protein.

**Denominator.** [Tissue table](anchor160bulk.tsv) and [input manifest](../drug_repurposing/redox_lipid_recovery_20261225/inputs.tsv). FKRP/DAG1 coding ratio in GSE158681 Syn hippocampus is 0.551 (omissions 0.503–0.634), opposite the matched hippocampal guide comparison 1.178. Syn cortex GSE158682 is 1.158, organoid GSE156243 is 0.738. In organoids both FKRP and DAG1 increase relative to the four neuronal markers in [157](matched157.md), to 1.470 and 1.991. These are different cell mixtures and perturbations. An enzyme-to-cargo ratio cannot show missing glycan or normalize for postsynaptic contacts.

## 2 · Track CCK and PV in parallel

**Selectivity.** [PMID 27707967](https://pmc.ncbi.nlm.nih.gov/articles/PMC6705590/), Figs 4 and 9–11. Dystroglycan deletion in pyramidal neurons reduced CCK terminal markers. The VGAT/PV proportion was 31.05% versus 33.24%, p=.422. Total spontaneous inhibitory frequency fell from 8.71 to 4.46 Hz. T190M retained CCK terminals despite reduced glycosylation. Preservation of marker proportion cannot certify normal PV release.

**Exception.** [PMID 38179984](https://elifesciences.org/articles/87965), Figs 1, 5 and 6. Forebrain Pomt2 deletion impaired responses to carbachol. Partial B4gat1 and Fkrp models lost some puncta without a detected functional deficit. A cytoplasmic-domain perturbation retained the IIH6 glycan signal and synapse density while basal inhibitory frequency fell from 4.46 to 2.27 Hz. Carbachol changes recruitment. Pair separate CCK and PV output at verified spikes with total dystroglycan, glycan reactivity per protein and binding. There is no established threshold for WWOX.

## 3 · Preservation or recovery?

**Time.** [PMID 40473926](https://pmc.ncbi.nlm.nih.gov/articles/PMC12141699/), Fig 5. Purkinje-cell Dag1 deletion around P7–14, overlapping synaptogenesis. No detectable miniature inhibitory amplitude or frequency difference at P25–35 (five mice per group). Both fell at P55–65 (five controls and four mutants). Different cohorts. [PMID 24753587](https://pmc.ncbi.nlm.nih.gov/articles/PMC4020085/), Figs 3–5. In hippocampal cultures after 24 hours of disinhibition, miniature inhibitory current rose from 32.6 to 50.5 pA in controls versus 33.8 to 37.7 with sparse neuronal dystroglycan knockdown. Agrin required intact dystroglycan. This supports a role in adaptive strengthening, not rapid arousal or reversal of established loss.

## 4 · Why not a new combination yet?

**Partner test.** [PMID 33513091](https://pmc.ncbi.nlm.nih.gov/articles/PMC7924940/), Figs 4 and 5. In one human FKRP-mutant myotube model, ribitol plus β-NAD⁺ increased IIH6 signal 59% over ribitol, with improved laminin binding but no detected additional CDP-ribitol. The response was absent in FKRP knockout and C318Y. No formal synergy claim. Missing functional glycan, retained enzyme capacity and additional recovery beyond both singles are all unverified in WWOX.

**Exposure.** [Regulatory letter](https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/220905Orig1s000ltr.pdf) and [label section 12.3](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/220905Orig1s000lbl.pdf) concern ribitol for LGMD2I/R9. Reported mean total plasma peak 141 mg/L divided by 152.15 mg/mmol gives 0.927 mM, about 54 times below the 50 mM bath concentration. This comparison does not fix a required brain level. The experimental β-NAD⁺ cannot be replaced by nicotinamide or NR by assumption. No evidence of neural coexposure.

**Next four questions.** Do independent P17 hippocampal nuclei and guide splits sustain the Dag1 signal? Does reduced cholinergic recruitment mimic missing contacts? Could altered cannabinoid feedback transiently suppress CCK output with preserved contact number? What existing compound test can separate acute feedback from maturation?
