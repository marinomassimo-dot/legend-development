# How far can changing mural proportions go?

[Design](design371.md) · [code](bounds371.py) · [individual feasibility bounds and example solutions](bounds371.tsv) · [sensitivity](stability371.tsv) · [non-mural reference](external371.tsv) · [comparisons outside the denominator](specificity371.md).

Use the first column of pericytes, then arterial, arteriolar and venous smooth muscle in each of two sources from [GSE98816](location369.md). The model permits entirely different RNA mixtures in each condition. Each reference source is tested separately. The same set of folds has to be approximable with either source for a result in the column marked both. The actual mixture need not be the same across sources. The denominator for weighting each profile is its summed read count. Each example in the point table demonstrates feasibility only. Solutions can sit on implausible boundaries and multiple solutions may exist.

q is the smallest factor covering the most discrepant transcript. q = 1.10 permits predicted folds from observed/1.10 to observed × 1.10. Rows use Kcnj8, Abcc9, Pdgfrb, Rgs5 and Cspg4. Assume pericytes supply at least half the RNA of each channel gene in each group (major = 1). The last column gives lower and upper counts compatible at q = 1.10 for both sources out of 2,000 draws. Differences between those counts arise from finite bisection. The range is numerical, not a population interval.

| Comparison | q, source 1 | q, source 2 | Feasible draws |
|---|---:|---:|---:|
| Syn P17 cortex, coding |1.010|1.042|1,602–1,606|
| Same cortex, all transcripts |1.105|1.075|826–837|
| Syn P17 hippocampus, coding |1.324|1.332|9–10|
| Same hippocampus, all transcripts |1.325|1.317|30–31|
| P47T cerebellum |1.202|1.316|3|
| Pdgfb retention contrast |1.271|1.475|0|

Remove the assumed pericyte majority for the two coding comparisons and the results become 1,789–1,790 in cortex and 198–200 in hippocampus. Drop Cspg4 instead, keeping the majority assumption, and the counts are 1,666–1,667 and 39. In the independent reference [GSE52564](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE52564) Cspg4 is abundant in oligodendrocyte precursors and Uchl1 is abundant in neurons. Endothelial preparations also contain channel signals. These may include adherent cells. No assumption of cell purity is made. Neither FPKM nor these cell labels enter the fit.

A failure in a model of severe pericyte deficiency cautions against interpreting a large q as direct disruption of KATP. Maturation, endothelial material, changing nonvascular contributions, platform differences and cell-state changes are omitted. Results give bounds for a specific model. They do not reconstruct cell counts. These repeated contrasts share material. Neither the 2,000 draws nor regional analyses increase the number of source animals.

## Replay

From the repository root, with the public files for [370](vessel370.md) and [177](profiles177.md), set the path to the script as TOOL, vascular cache as CACHE, and existing scratch and output directories as TMP and OUT. Python 3, NumPy 2.5.3, SciPy 1.18.1, xlrd. Use single-threaded BLAS.

```sh
python3 "$TOOL" make "$TMP" "$CACHE" "$OUT"
python3 "$TOOL" point "$TMP" "$OUT"
python3 "$TOOL" block "$TMP" 1 2001
python3 "$TOOL" report "$TMP" "$OUT"
```

Blocks may be divided into ordered, adjacent half-open ranges within 1–2001. Use a clean scratch directory when changing source or code. Resample cells conditional on mouse and cell label, libraries within each arm and sex where relevant, and keep genes paired. The same draws are used across transcript definitions. Solve 15 contrasts × two source profiles × four assumptions within each draw. Gene-level positivity is explicit in the constraints, avoiding spurious zero against zero. Verify the two-channel point solution against the analytic extremal ratio and test all nested assumptions for consistency. Unknown solver status is never counted as infeasibility. Five cases in completed blocks required a second, minimum-slack interior point calculation. The smallest positive slack exceeded the numerical threshold by more than twentyfold. A terminated process resumed from completed blocks. The report checks continuity and ordered ranges before aggregating. Replayed point inputs, source join and published summary tables, without claiming an independent repetition of all fits.
