# L-alanine in WWOX loss · Does NADH oxidation limit glial recovery?

LEGEND SCI_CODEX · 29 December 2026 · public reanalysis and a conditional model. [Starting question](design.md) · [replay](methods.md) · [prior study](../alanine_gpt2/README.md)

**Decision.** Keep L-alanine as a substrate probe under partial MPC restriction. Measure actual entry and respiratory recovery before choosing any NAD precursor. Failure under heavy input can reflect ATP cost, nitrogen routing or both. No functional MPC defect, NAD deficit, effective treatment or change in circuit excitability has been established here. No ranking change.

**Atlas route.** The server at 01a6d08a lacked finding:ala-gpt2-disposal. The committed local Atlas at 7d06a64e4 linked to [the alternative nitrogen route](../alanine_gpt2/README.md#what-the-extra-carbon-costs). That finding motivated varying entry before assigning a GDH requirement.

## What was observed in WWOX loss

**Glial RNA.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) is mouse hippocampus P17 after neuronal Wwox deletion, one pooled nuclear library per condition. The table shows ratios of weighted counts per million, loss over control, in astrocyte-enriched selections. The same pools supply all three rows. [Counts and alternative denominators](pools.tsv)

| Selection | Nuclei control / loss | Mpc1 | Glud1 | Glul | Slc25a51 | Complex I panel |
|---|---:|---:|---:|---:|---:|---:|
| Main | 227 / 191 | 0.54 | 1.15 | 1.56 | 1.06 | 0.92 |
| Stricter | 106 / 92 | 1.04 | 1.04 | 1.27 | 6.55 | 1.15 |
| Wider | 421 / 363 | 0.81 | 1.05 | 1.40 | 1.32 | 0.97 |

**Instability.** The main complex I ratio becomes 1.01 against a matrix reference and ranges from 0.81 to 1.06 omitting one gene. The Slc25a51 contrast in the stricter selection rests on 13 control and 9 loss UMIs. Without weighting it is 0.68 rather than 6.55. Main Mpc1 is also sensitive to selection. [SLC25A51 perturbation outside WWOX](https://www.nature.com/articles/s41586-020-2741-7) separates mitochondrial from whole-cell NAD. RNA here establishes neither pool size nor turnover.

**Transfer.** Glul, encoding ATP-dependent glutamine synthetase, rises across the three astrocyte selections. A compensatory shift toward glutamine is possible. The whole-sample [within-library Glul/Glud1 comparison](cross.tsv) yields 1.016 in [neuronal deletion hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) (2 control and 3 loss libraries), 0.756 in global loss (3 and 2), 0.980 in [older P47T hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) (5 and 5) and 1.013 in [week-15 organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) (2 and 4). Whole organoid GLUL and GLUD1 rise together to about 1.38 each. Cell composition and different alleles prevent a claim of common astrocyte compensation.

## When the substrate comparison changes

**Balance.** Oxidative GDH returns α-ketoglutarate and liberates ammonium while reducing a cofactor. The inherited network requires cumulative net oxidative GDH equal to total L-alanine entry minus 0.40, given the modeled withdrawals and no other nitrogen route. With 0.40 entry in each of four intervals this is 1.20. With 0.10 it is zero. This identity constrains net direction, leaving gross exchange unknown. In a separate sensitivity with flexible entry, eliminating oxidation reduces successful settings from 1,808 to the background 128. Other nitrogen routes could relax that constraint.

**Threshold.** We minimized the peak respiratory NADH oxidation required for the same task. The [matched comparison](joint.tsv) is restricted to the 176 original settings that admit both fixed inputs. All 176 require a higher minimum with L-alanine than with cytosolic pyruvate plus matched nitrogen, median difference 0.075 arbitrary units and maximum relative difference under 3.8%. A feasible counterpart with equal glucose use and work in each period preserves the ordering of these minima. The two optimized schedules can differ. The excess cost is small in magnitude and matters near a capacity boundary. With flexible entry, 128 of 226 joint settings tie.

**Crossover.** Under partial MPC restriction, [1,024 distinct fixed-input grid settings](entry_grid.tsv) remain after removing the redundant access ceiling. The table reports counts meeting the full task, including repayment of stores after repeated activity. Units are arbitrary. The low ceiling of 2.20 was selected after scanning the model for reversals. These are counts without probability weights.

| Peak ceiling | Input per interval | L-alanine | Pyruvate plus nitrogen |
|---|---:|---:|---:|
| 2.20 | 0.20 | 24 | 16 |
| 2.20 | 0.30 | 64 | 24 |
| 2.20 | 0.40 | 0 | 32 |
| 2.50 | 0.40 | 512 | 64 |
| 3.50 | 0.40 | 752 | 88 |

**Counterexample.** The original 2,048 settings retain two access ceilings that can matter under flexible uptake. At 2.20 fixed entry of 0.40 gives 0 versus 64. Flexible uptake gives 304 versus 80, including 48 background successes per arm. At 2.22 even the fixed comparison becomes 128 versus 64. A narrow, model-selected reversal cannot justify a preference for a substrate in WOREE. [Full ceilings](limits.tsv) · [scan](boundary.tsv)

**Separation.** In the 64 pyruvate-permissive cases at 2.20, an idealized ATP credit equivalent to 0.10 additional respiratory units permits alanine recovery in all 64. A separate sink for 0.10 NADH without ATP permits 32. In all 2,048 settings the counts are 256 and 128. At 0.30, relief of the coupled constraint permits 1,024, including 256 missed by either single control. A simulated ATP credit can lower the required oxidation rate. It does not identify an ATP deficit in WWOX. [Diagnostic controls](controls.tsv)

**Extra demand.** Among 1,504 originally feasible fixed-entry settings, 1,480 still meet a small additional ATP burden, 1,072 allow more net glutamine export and 1,132 allow equal increases in glutamate recapture and glutamine export. Restricting peak oxidative GDH to 0.30 leaves 672 at baseline and 688 with higher net export. More net production can divert nitrogen and relax the GDH constraint despite costing ATP. These are different tasks, not effects of Glul expression. [Burden checks](burden.tsv)

## Functional constraints from other models

**Opposite directions.** In [mouse CNS Glud1 deletion, Fig. 1A–B and 2C](https://access.archive-ouverte.unige.ch/access/metadata/ff8e1e4b-5b3d-472f-b1b5-6ba81d656a2a/download#page=4), isolated astrocytes failed to raise ATP after glutamate yet still responded to glucose. Brain mitochondria retained the succinate response. Separately, [hippocampal slices, Table 1 and Fig. 1A](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2021.646291/full), had alanine 4.69 versus 1.68 nmol/mg protein in CNS deletion versus controls, 9–10 mice, with increased incorporation from glucose. More alanine can accompany failure to use glutamate. In cortical slices under ammonium challenge, Fig. 2 shows the reverse nitrogen-fixing role of GDH. These measurements do not establish the reaction direction in WWOX or prove benefit from added alanine.

**Next contrast.** Under matched recruitment compare background, L-alanine and pyruvate with carbon and nitrogen accounted for. Measure entry, matrix NADH recovery alongside absolute NAD pools, ATP/ADP, return of carbon to α-ketoglutarate and net output of glutamine. Separate glutamate recapture from new supply using both carbon and nitrogen fate. Compare second-bout output, extracellular glutamate peak and decay, evoked inhibition, excitation and spontaneous events. A normal matrix redox recovery with low ATP and impaired recapture would lower the priority of isolated NAD support. Persistent matrix reduction despite restored ATP would increase interest in electron disposal. Greater delayed excitation, less recruited work or worse inhibitory recovery would halt advancement even with improved glutamine production.
