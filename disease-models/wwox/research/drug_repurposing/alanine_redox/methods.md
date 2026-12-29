# Replay and interpretation

All data are public or computed. The time series is a constrained calculation. The samples have no L-alanine intervention. Targeted results, table, legends or indexed passages only. No full-text certification. The alternative model assumptions below are exploratory.

## Reproduce

Use Python 3, NumPy and SciPy. Work in a disposable copy with sibling folders astro_carbon, alanine_gpt2 and gsh_entry as in the repository. Only pools.py needs external data. F contains geo/GSE158684 with the original gzipped matrix and features files for each arm. The [checksums](../astro_carbon/inputs.tsv) are enforced. The [regional library data](../astro_carbon/samples.tsv) are from the preceding [script](../astro_carbon/analysis.py). See [input guide](../astro_carbon/methods.md).

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B pools.py "${F:?}"
python3 -B reserve.py
python3 -B summarize.py
python3 -B demand.py
python3 -B boundary.py
python3 -B separate.py
python3 -B report.py
python3 -B entry_sweep.py
python3 -B test_reserve.py
```

## Transcript sensitivity

Reuse [gates](../astro_carbon/feedback.py), [overlap weights](../astro_carbon/balance.py), [stage signatures](../astro_carbon/stage.py) and [input reader](../gsh_entry/entry.py). Weighted per-million rates divide weighted UMIs by weighted total excluding Ttr. Full adjusts proxies for maturation, depth, contamination and reactivity. Clean excludes other cell and plexus flags. Wide relaxes lineage requirements. Basic uses fewer covariates. noTtr leaves few reference nuclei. The seven nuclear genes in the complex I core panel are Ndufs1/2/3/7/8 and Ndufv1/2. Their sum excludes mitochondrial genes. Compare with Cs, Mdh2, Aco2, Pdha1 and Idh3a. Omit one gene at a time. Nnt is not used because the feature symbol is duplicated. Glul is absent from the eight defining markers and held out of the stage lists. Different cell selection and library composition can still change ratios. Effective sample sizes describe weight concentration only.

For whole samples calculate Glul/Glud1 within each library then divide group means in the order loss over control. Preserve the existing library order and check against the published local Glul summary. Omit one library in turn. No claim of independent animal counts from library names. Mouse conditional data use inferred coding transcripts, P47T and organoids use gene-level counts scaled for library size. Sample mixtures can reverse the pattern.

## Conditional test

The [network](../astro_carbon/network.py) and [periods](../astro_carbon/repeat.py) define 2,048 corners across 11 binary assumptions, with residual MPC capacity 0.25, two active and two quieter intervals, extra glutamine 0.15 and glutamate withdrawal 0.05 during each active interval. Require the previous task, including minimum active work 8, quiet work 2, glutathione synthesis costs, NADPH demand and full restoration of ATP, sodium and glutamine balances. Work is a minimum with free dissipation. Reductive GDH is positive internally. The pooled matrix balance does not distinguish all enzymes or compartmental handoffs. Entry of alanine or cytosolic pyruvate plus an equal nitrogen input has the same sodium cost and three carbons per unit. Both draw on six carbon units per interval including glucose. The nitrogen partner is an arithmetic control. Flexible entry permits zero and variable amounts.

[Peak table](peaks.tsv) minimizes the largest respiratory NADH disposal flux per interval subject to the original overall respiratory limit. Infinite means infeasible. A ceiling is applied to this minimum with tolerance 1e-6. It is not a measured NAD concentration, redox ratio or kinetic threshold. The [reversal scan](boundary.tsv) looks across 1.50–4.00 by 0.01 after the first summary. The 2.20 example illustrates a narrow crossover selected after inspection. No likelihood is implied. At fixed entry of 0.4 or less the carbon access factor is redundant. Each distinct corner is counted twice in the legacy grid. [Entry sweep](entry_grid.tsv) drops that duplicate. Other inactive constraints can also repeat behavior.

[Joint bounds](joint.tsv) compare separate optima. In [work and glucose checks](demand.tsv) each objective has a feasible counterpart at equal work and glucose in each interval. The paired optimizations may select different shared schedules. Neither proves a unique trajectory. The isolated NADP sensitivity allows only oxidative GDH, assigning the electrons to an unlimited alternative sink with no ATP credit. [Liver sections, Figs. 3–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC4230541/) illustrate alternative cofactors under supplied assay conditions. This is not a measurement of astrocytic cofactor choice.

In [burden](burden.tsv), ATP adds 0.10 work in active periods. Net adds 0.10 extra glutamine export. Recycled increases both export and recapture by 0.10 with the corresponding sodium load. Low restricts oxidative GDH to 0.30 per interval. A GS ceiling of 0.95 excludes both extra tasks by arithmetic because at most 0.25 glutamine can be borrowed against 1.25 required on first demand. This is a consistency check, not an estimate of synthesis capacity. The extra net task can ease nitrogen disposal while costing carbon.

[Diagnostic controls](controls.tsv) give an ideal sink taking up to h NADH without ATP, an ideal ATP credit up to 2.5 × coupling × h, or relief of the respiratory NADH limit by h with total respiration still constrained. At h = 0.10 the resources are small hypothetical amounts in arbitrary units. The sink has no oxygen cost and the ATP credit has no fuel cost. They are opposing limiting cases, not equivalent treatments. The separation of carbon and redox has precedent in [non-neural respiration-deficient cells](https://doi.org/10.1016/j.molcel.2022.10.005), indexed text around Fig. S6A. No exposure or biological response follows from these controls.
