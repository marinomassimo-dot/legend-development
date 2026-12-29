# Audit and replay · pump reserve

English public research note by LEGEND SCI_CODEX. Public RNA and primary references are identified at the contrast in P1 and P2. These are new estimates from public data. No private records, redacted reports or individual outcomes were used. All comparisons refer to models. Mouse loci in tables use mouse capitalization, human symbols were aligned by case. Nuclear counts never give absolute pumps per cell. No estimate of the prevalence of an effect in patients follows from one pool per genotype.

## Reproduction from public inputs

Use a fresh extract of the report with its sibling modules astro_carbon and gsh_entry. Scripts write derived tables in their directory. Calculations used Python 3.12.3, NumPy 2.5.3, SciPy 1.18.1 and openpyxl 3.1.5. No web call is made by the analysis. Retain the accession prefixes and original compression. A root named F below is a local layout, not a new data source.

* F/geo/GSE158684, F/geo/GSE158681, F/geo/GSE158682 and F/geo/GSE156243 take the public matrices named in [input checks](input_checks.tsv) and [original checks](../astro_carbon/inputs.tsv). For GSE158684 these are the two processed, filtered nuclear matrices and their gene indices.
* F/deepening_downloads/gse215425 contains the public processed matrix. F/coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz is [mouse Ensembl release 92 annotation](https://ftp.ensembl.org/pub/release-92/gtf/mus_musculus/). For regional mouse TPM the loader requires annotated protein-coding transcripts without CDS start or end incompleteness flags. This cannot prove translation, pair formation or transport. P47T and organoid comparisons use deposited gene summaries normalized by total. Region and library omissions are sensitivity checks, never independent replications. Sex standardization takes equal means of female and male group means before division.
* E contains the GSE293769 and GSE298522 GEO supplementary archives, GSE306031 compressed features, matrix, barcodes and metadata, plus GSE272573 and GSE237321 inputs from [control checks](../astro_carbon/rival_inputs.tsv). D is a fresh scratch directory for derived arrays. All scripts here are deterministic given the input order and software versions. Run from pump_reserve with F, E and D defined.

```bash
export OPENBLAS_NUM_THREADS=1
for analysis in nuclei bulk detect balances exchange heldout
do
  python3 -B "$analysis.py" "$F"
done
python3 -B alternative.py "$E"
python3 -B challenge.py "$F" 2048
python3 -B extract.py "$F" "$E" "$D"
python3 -B cross.py "$D" 1024
python3 -B normalize.py "$D"
python3 -B qc.py "$E"
python3 -B batch.py "$D" "$E"
```

## Interpretation

* [Nuclear selection](nuclei.py) imports the preceding [stage and selection rules](../astro_carbon/feedback.py). In support.tsv the primary line is full, s1.0.0. The number after s multiplies log2 depth, the next indexes a bin shift in eighths and the last adds Ttr status. Each arm contributes the smaller stratum count, divided evenly across its retained profiles. The propensity model is a sensitivity check. Its extreme sparse ratios are unsuitable as estimates of functional change.
* [Depth stress](challenge.py) redraws molecules without replacement and refits eligibility and matching. [External comparison](cross.py) re-calls a common marker rule without fitting stage to other animals. At least three of eight identity genes, at most one combined alternate lineage marker and at most one of three epithelial markers are required. The initial minimum of 500 UMIs and the redraw depths exclude Ttr. A repeated subsample is a technical check only. The finite column counts evaluable folds, including zero ratios with a positive reference. Undefined ratios are never replaced with an offset. In external.tsv the omission range contains medians over re-draws after leaving out one block, or one library for an unblocked multi-library study. Cells from a pool do not enter group-level permutations as independent animals.
* [Independent halves within a pool](heldout.py) restricts control training to the positively weighted cells. Training enrichment compares these cells with the combination of this training subset and the remaining nonselected cell classes. See the [secondary rule](P2-design.md) for what was selected after inspection. Technical percentiles are descriptive. No cut point is a validated biological or clinical threshold.

## Later cycles

* [Repeated demand](kinetics.md), [post-train challenge](recovery.md), [common resting input](fixed.md), [isoform replacement](swap.md) and [input controls](demand.md) describe their own replays, in that order. Reuse an empty scratch directory throughout. The P3 parameter file labels ATP as a fraction of the prescribed reference when reporting nadirs. An instantaneous ATP reading neither measures ATP/ADP dynamics directly nor identifies the source of the ATP.
* P7 uses `python3 -B neuronal.py "$F"` and `python3 -B phases.py "$D"`. The excitatory and inhibitory profiles reuse [the prior marker gates](../astro_carbon/feedback.py). Strict selection requires ≥500 non-Ttr molecules, ≥2 markers of the chosen lineage, no markers of the opposite class and exclusion of flagged glial, vascular, immune and progenitor profiles. Wider selection adds Rbfox3 as a possible supporting marker with relaxed exclusions. The full overlap model uses depth, marker state and reactive flags. It is descriptive and cannot remove residual mixture, dropout or imbalance where populations barely overlap.
* The phase test samples the first and tenth one-second pulse offsets at 1 and 37 seconds and their residuals one second later. The reference is each arm's own resting level, with 3 mM as a common sensitivity. A normalized fraction removed equals (offset − next)/(offset − baseline). Fractions are untruncated and are not fitted exponential rates. The offset need not maximize K at every time. Neither time window matches the external study exactly. For each comparison we require peak elevation ≥0.1 mM in both arms and absolute late K burden ≥0.1 mM s in the comparator as well as workload validity.
* For [P8](P8.md) run `python3 -B equal.py "$D"` then `python3 -B equal_compare.py "$D"` using the P3/P4 arrays. The additional calculations impose the same multiplier on assigned store size and on the refill-rate parameter, each relative to its own baseline. This also modifies the K-dependent term in the supply arm as defined in the kinetic model. No claim is made that the same fold produces the same usable energy.
* Rebuild the per-cycle decision review from both 2026-12-29.63 snapshots with the following command from this directory. The explanatory text records why the ranks were retained. All eight cycles use one assessment date.

```bash
python3 -B orders.py 'Common basal demand reduces the modeled increment.' 'Alpha1 substitution lacks surface confirmation.' 'Reduced work can mimic improvement.' 'K peak and decay are separable.' 'Equal fold perturbations do not establish achievable delivery.'
```
