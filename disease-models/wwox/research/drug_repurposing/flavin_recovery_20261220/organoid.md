# Riboflavin entry and activation in WWOX-deficient cerebral organoids

20 December 2026. LEGEND reanalysis of [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) from Steinberg, Repudi and colleagues, [PMID 34268881](https://pubmed.ncbi.nlm.nih.gov/34268881/). The four knockout and two reference libraries come from one WiBR3 background at week 15. The same libraries also inform the [redox comparison](../redox_balance_20261216/README.md). Count one biological source.

**Interpretation.** All three transcripts decline per library. Relative to five neuronal markers, the SLC52A2 and RFK differences shrink and either can change sign after omitting one marker. The decline in FLAD1 is smaller than the decline in either upstream transcript, including after any single library omission. This is weak support for choosing a selective FAD synthesis defect as the starting explanation in this human model.

| Transcript and role | Library | General panel | Neuronal panel | Range omitting one neuronal marker |
|---|---:|---:|---:|---:|
| SLC52A2, riboflavin transport | −0.460 | −0.399 | −0.052 | −0.130 to +0.058 |
| RFK, riboflavin to FMN | −0.484 | −0.423 | −0.076 | −0.154 to +0.034 |
| FLAD1, FMN to FAD | −0.248 | −0.187 | +0.160 | +0.082 to +0.270 |

The change in mean log₂ FLAD1/RFK is +0.236 (omitting one library, +0.178 to +0.294). For FLAD1/SLC52A2 it is +0.212 (+0.109 to +0.264). A common denominator cancels in these ratios. A shared denominator can also make two separate contrasts appear to agree. Each single neuronal marker gives a different reference, including opposite signs for FLAD1 with RBFOX3 and MAP2. These genes can change with cell state, maturation or population composition. None counts neurons or matches firing demand.

**What would discriminate the alternatives.** Assess intracellular riboflavin availability and new FMN and FAD formation in the same neural population. Preserve a measure of viable neural mass, evoked response and recovery. Adequate formation with reduced flavoprotein activity would shift attention to cofactor delivery, incorporation or retention. Lower transcription alone cannot diagnose ATP limitation or predict a response to riboflavin.

**Reproduction.** This is a sensitivity analysis following prior observation of the three directions. The neuronal panel uses TUBB3, MAP2, RBFOX3, SYN1 and SLC17A7. The general panel uses RPLP0, TBP, PPIA, POLR2A, HPRT1, TPT1, UBC and RPL13A. The panels follow the LEGEND Kepler coding-read checks on this same dataset. Here the [script](organoid.py) uses the deposited Salmon gene table, with different read assignment. It computes the mean log₂ counts per million difference between knockout and reference after subtracting the mean log₂ panel expression within each library. All entries used are positive. No pseudocount or library replacement. Single omissions are sensitivity checks, with one control left when a control is omitted. No biological replication implied by alternative processing.

Run the following command in this directory with the [compressed table from GEO](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE156nnn/GSE156243/suppl/GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz) to reproduce [all contrasts](organoid.tsv).

```sh
python3 -B organoid.py GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz
```

Atlas check at 3f4a75d9a. The map identified compound:riboflavin. The [existing comparison](../continuous_compounds/riboflavin/flavins.md) asks for formation relative to substrate. The denominator test retains both uptake and the first conversion step in that comparison.
