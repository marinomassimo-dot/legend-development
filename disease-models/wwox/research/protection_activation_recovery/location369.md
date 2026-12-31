# Distinguishing mural and neuronal channels

[Plan before counts](plan369.md) · [Reader](location369.py) · [Input fingerprints](location369.sha256) · [Detection, counts and CPM](genes369.tsv) · [Paired detection, all populations and sensitivities](location369.tsv).

Public [GSE98816](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE98816), adult mouse brain. Use [counts](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE98nnn/GSE98816/suppl/GSE98816_Brain_samples_raw_read_counts_matrix.txt.gz), [GEO sample map](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE98nnn/GSE98816/matrix/GSE98816_series_matrix.txt.gz), [Figshare 6170075 v1](https://doi.org/10.6084/m9.figshare.6170075.v1) file 11188505 saved as annotation.xlsx. Preserve the compressed filenames. These are one study family, [PMID 29443965](https://pubmed.ncbi.nlm.nih.gov/29443965/) and [PMID 30129931](https://pmc.ncbi.nlm.nih.gov/articles/PMC6103262/), Data Records and Figure 2 legend. Use the actual 3,186 brain columns. The descriptor mentions an additional 250 astrocytes. Its abstract reports 3,436 brain cells and the legend refers to 3,418. Do not equate any discrepancy with a biological loss.

Matrix order differs from metadata order. Join by processed column then by GSM and require matching sample title, uniqueness and brain origin. Marker checks after the join yield Pdgfrb in 1,088/1,088 pericytes, Myh11 in 130/130 arterial smooth muscle cells and Cldn5 in 405/405 capillary endothelial cells. Mouse labels are local to a population when listed as source1, source2, etc. The two pericyte preparations each represent a single mouse. The matrix includes a pooled source outside that group. [Mouse gene 59010](https://www.ncbi.nlm.nih.gov/gene/59010) provides the Sqrdl alias used for Sqor.

For the other matrix use the public UCSC postnatal perturbation files from [arms359.py](arms359.py) with the same checksums. Run with Python and NumPy.

```sh
python3 location369.py VASCULAR_CACHE UCSC_CACHE OUT
```

All counts are detections above zero unless floor10 is stated. The last five columns count detection of the third marker together with the pair. Calculate expected intersections by summing the products of stratum detection counts divided by stratum size. Convolve fixed-margin hypergeometric distributions for both inclusive tails. These are descriptive conditional diagnostics across many dependent questions. A one-read intersection in one rare cell does not establish a second cell class. An excess of ten observations in over a thousand cells at a higher cutoff may reflect coordinated transcription, variable quality, cell state or detection. The cell tails do not describe population uncertainty across mice.

| Population | Kcnj8 with Abcc9 | Kcnj11 with Abcc8 | Interpretation |
|---|---:|---:|---|
| Pericytes |1,045/1,088|1/1,088|535/561 and 510/527 for the first pair in two sources. With at least ten reads per gene the first pair persists in 968/1,088.|
| Arterial smooth muscle |38/130|0/130|A pooled mural label conceals differences.|
| Capillary endothelium |7/405|0/405|Low joint coverage under this assay.|
| Microglia captured in this series |2/14|0/14|Insufficient to assign an immune route.|
| Pvalb cortical nuclei, non-target |1/12,578|6,439/12,578|The second pair exceeds the depth- and source-conditioned expectation of 6,359 by only 0.64 percentage points.|
| Pvalb cortical nuclei, safe target |0/5,206|2,673/5,206|The second pair gives 2,666 expected.|
| Pvalb cortical nuclei, Wwox guide |0/99|54/99|All selected nuclei, without restricting to common support. Four strata inform the second intersection.|

Only 13, 15, 115, 11 and 14 of the 1,045 pericytes with both transcripts also show Mpst, Cth, Sqor, Kcnq5 and Kcnma1 respectively. Among 54 Wwox-tagged cortical Pvalb nuclei with both neuronal partner RNAs the corresponding counts are 6, 0, 0, 23 and 54. Sparse expression and differences between whole cells and nuclei preclude comparing production, oxidation, channel density or signaling across studies. A neighboring source or another sulfur pathway remains possible. Neither dataset measures functional heteromers.
