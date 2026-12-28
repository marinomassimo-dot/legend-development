# Public analysis replay

Results are exploratory, including post hoc rivals. Read the [main analysis](README.md) first. Ratios compare loss with its own control. The cohorts were already known before the narrower read contrast. Within-study reprocessing is one evidence family. Neither re-analysis nor marker normalization independently replicates a published result. No material from private sources is an input.

## Recalculate

Use a disposable copy of this directory for writes, Linux with Python 3.11 or later, NumPy, openpyxl, pyahocorasick 2.3.1, a C++17 compiler and zlib. Run from that copy. The offline checks use the Python standard library. For full regeneration set DATA to a public input tree and CACHE to a writable reference cache. Use absolute paths.

1. In DATA/geo place each accession in its own directory, using the original filenames in [source_bulk.tsv](source_bulk.tsv) and [nucleus_files.tsv](nucleus_files.tsv). Sources are GEO [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) and [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684). Place [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) in DATA/deepening_downloads/gse215425. In DATA/coordination/GC_220_ISOFORMS_20261217/source use Ensembl release 92 Mus_musculus.GRCm38.92.gtf.gz as r92.gtf.gz, SHA256 2d60a8dd1ce98c88dbd4419f40044ecd55f0faa644d2da233683f827641d4b6b.
2. In CACHE place the [references](sources.tsv). Use [Ensembl](https://ftp.ensembl.org/pub/) release 99 GRCh38 human cDNA all, peptide all and GTF as h99.cdna.gz, h99.pep.gz and h99.gtf.gz. Use human 110 and mouse 92 cDNA all as human110.fa.gz and mouse92.fa.gz. UniProt P48637 and P07203 FASTA are GSSref.fa and GPXref.fa. Match sequences and version if headers change.
3. For the [age references](age_sources.tsv) use the processed Development workbook and TPM table from GSE161398 and GSE272573 in CACHE. Place Mouse.RPKM.txt from E-MTAB-6798 in DATA/geo/E-MTAB-6798_mouse_timecourse. Boisvert, Farhy-Tselnicker and colleagues’ RiboTag series uses three, four and five pools of two mice per library for P7, P14 and P28 respectively, excluding input and adult samples. The Olsen magnetic isolation series uses four, four, three and three male cortical libraries from P7 through P28. Forebrain uses four libraries per stage. The age comparison uses a reference gradient from log2 P14/P28. Regress the log2 mutant effect of the eight identity markers excluding both test genes on that gradient with an intercept, bound the slope to [0,1] and multiply it by the held-out log2 SLC38A3/GLUL gradient. Add two uptake markers as a sensitivity. A slope at zero with poor correlation signals a weak transfer. It is not evidence that developmental state has no effect.
4. Mouse bulk data sum TPM within annotated genes. Bulk organoids and adult tissues use CPM. Compare geometric means on positive samples without offsets. The adult sensitivity weights apparent sex suffixes equally within region. Age, genotype, preparation and region differ. Do not pool adult P47T with juvenile nulls. Group definitions and omitted markers are visible in [background.py](background.py) and [modules.tsv](modules.tsv). Peer counts use 200 nearest expressed genes by control or overall log abundance, excluding the query set. They do not address every confounder or define a multiplicity-adjusted test.

```bash
python3 -B test_reserve.py
python3 -B background.py "$DATA"
python3 -B age.py "$CACHE" "$DATA"
for analysis in astro state shuttle leverage
do
    python3 -B "$analysis.py" "$DATA"
done
python3 -B ceilings.py
```

[Repudi et al.](https://doi.org/10.1093/brain/awab174) provide one usable matrix per genotype for nuclei. Match within strata and weight gene and depth totals separately by the smaller arm size. Start with at least 500 UMIs. State matching for excitatory nuclei uses half-log2 depth bands, Dcx or Sox11, Calb1, Prox1, Wfs1 and Grik4 indicators. Glial state uses marker count and any of five reactivity indicators. For the glutamine comparison use three of eight markers outside the cycle, separate depth, Ttr, exclusion and threshold sensitivities. In [attenuation.tsv](attenuation.tsv), subtracting apparent excitatory CPM is a deliberately crude challenge. Those counts can be endogenous. No independent estimate of ambient RNA was available. In [one_cell.tsv](one_cell.tsv) 0 means control and 1 mutant. All gate changes reuse the same nuclei.

## Human read-level verification

[Mouse accession check](mouse_access.tsv) found no released run via the 21 tested GEO to NCBI experiment pages at analysis time. This does not exclude other routes. Human SRR12453540–45 are single-end, each 86 bases. Retain the supplied ENA run manifest. Put SRA Toolkit 3.4.1 vdb-dump and vdb-validate in CACHE, provide curl and a clean dedicated SCRATCH with several GB free. The fetcher removes validated raw run intermediates only in a dedicated directory named sci_ggc_reserve. The analysis is reproducible with larger scratch if the files are retained.

```bash
python3 -B targets.py "$CACHE"
python3 -B annotation.py "$CACHE"
python3 -B markers.py "$CACHE"
g++ -O3 -std=c++17 scan.cpp -lz -o "$CACHE/scan"
runs=(SRR1245354{0..5})
python3 -B sra.py "$CACHE" "$SCRATCH" "${runs[@]}"
python3 -B anchors.py "$CACHE" reference
python3 -B anchors.py "$CACHE" reads "${runs[@]}"
python3 -B windows.py "$CACHE" scan
python3 -B windows.py "$CACHE" "${runs[@]}"
python3 -B contrasts.py "$CACHE"
```

The 27-mer prefilter covers the primary 28-base anchors and 86-base windows. The 20-base sensitivity is conditional on a further 27-base match in that read. Count a marker at most once per read, and full-read matches in either orientation. Screen cross-gene matches against releases 99 and 110. This does not screen every genomic locus or unannotated isoform. Use sum of first junctions for GSS-205, 217 and 228 over mean junctions 4–10 of GSS-205. Compare the geometric mean of per-library ratios, leaving zeros without a pseudocount. Exact label fractions use absolute log differences over all 15 two-control allocations and are descriptive. A control gene needs a sufficiently covered first and internal region and specificity in both references. The script outputs additional intermediate tables. No read sequences or expression matrices are required for the offline tests.

## Orthogonal perturbation

[UCSC processed resource](https://cells.ucsc.edu/?ds=whole-brain-perturb), [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-1.xlsx) sheet 1 rows 5547–5550 and [Table S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx) mouse and litter columns. The resource has 6,348,631 nuclei. Only use annotated single guides with both control sets available in each exact region, mouse, class, subclass and log2 depth band. Match each control to the number of targeted nuclei per stratum. Convert log-normalized values back to integer counts using recorded UMI depth and verify rounding. Compare mean within-mouse CPM and pooled matched counts. Resample eight litter blocks, omitting each in turn for sensitivity. Check both class and subclass. Coverage limitations and regional variation preclude timing or causal conclusions.

```bash
python3 -B fetch_fields.py "$CACHE/shi"
for analysis in mosaic others overlap pseudo
do
    python3 -B "$analysis.py" "$CACHE/shi"
done
```

The downloader selects compressed byte ranges for public genes and checks metadata against the [hashes](mosaic_files.tsv). Cs and Gpx4 are missing as endpoint symbols from the index. The [four-arm comparison](common_drivers.tsv) takes the minimum supported number across all arms. In cortex 2 of 570 similarly covered targets fell as far as the Gclm-targeted Gss contrast against non-targeting controls by equal mouse, versus 14 with safe controls. The matched background is a perturbation distribution, not a null distribution. The pseudotarget check samples a matched number of control nuclei with replacement from each stratum 2,000 times and keeps the bank mean fixed. Treat the spread as a support diagnostic, not a confidence interval. [Mosaic estimates](mosaic.tsv), [empirical background](specificity_drivers.tsv), [hippocampal check](hip_specificity.tsv).

## Conditional arithmetic

[ceilings.py](ceilings.py) evaluates f(x)=x^n/(1+x^n). x is free intracellular substrate relative to half-saturation. The flux ratio at t times the reference substrate is r f(tx)/f(x), where r is the residual maximum at the given workload. Test n=1 and 0.69. No physiological concentration is assigned. Capacity includes enzyme, ATP and glycine limitations, held fixed in each illustration. A mass upper bound for k identical demands starting from one pair of reduced thiols is 1/[1+(k−1)(1−h)] per demand if fraction h of each consumed pair returns before the next demand. [Examples](repeat.tsv) assume no additional supply. GSR-mediated regeneration of one GSSG needs one NADPH. Other peroxide sinks and alternative reduction routes remain unquantified.

Run `python3 -B format_tables.py` from the replay directory to quote empty final fields without changing their parsed values. Then rerun `python3 -B test_reserve.py`.
