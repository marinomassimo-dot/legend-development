# Creatine and the glycerol-3-phosphate shuttle

20 December 2026. **A second explanation to test if creatine improves energy recovery.** In an independent mouse exposure dataset, the RNA signal for both sides of the glycerol-3-phosphate shuttle increased after prolonged creatine exposure. The two genes that activate riboflavin showed no corresponding increase. This observation directs attention to use of the cofactor. It does not show that the vitamin and creatine work together.

[Study GSE5140](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE5140) · [Exposure metadata](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM115526) · [Platform GPL1261](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL1261). Male wild-type mice, six after six months of dietary creatine and seven equicaloric controls. Brain hemisphere RNA, one endpoint. This is the same experiment used for the [earlier activity-gene analysis](../continuous_compounds/creatine/README.md).

**Processed matrix replay.** For each array take log₂(1 + median submitted intensity of the probe sets assigned to one symbol). Report exposed minus control mean and the range from omitting any one array. The relative comparison subtracts the mean log signal of the same six malate–aspartate shuttle genes (MAS) used in the [WWOX comparison](shuttle.md).

| RNA signal | Shift | Omission range | Absolute contrasts at least as large among 1,716 allocations |
|---|---:|---:|---:|
| Gpd1, cytosolic side | +0.288 | +0.221 to +0.325 | 16 |
| Gpd2, FAD-dependent mitochondrial side | +0.249 | +0.217 to +0.282 | 8 |
| Gpd2 relative to MAS | +0.263 | +0.224 to +0.306 | 12 |
| Rfk | −0.041 | −0.072 to −0.009 | 941 |
| Flad1 | −0.016 | −0.051 to +0.033 | 1,414 |

**Counterchecks.** The Gpd2 shifts for the four assigned probe sets are +0.267, +0.014, −0.022 and +0.388. The separately examined 1417434_at set stays positive relative to MAS (+0.280). Probe sets differ in specificity and do not provide biological replication. The gene and these comparators were selected after the Gpd2 lead was known. Counts use all allocations of six arrays among thirteen and absolute differences of means. They are descriptive and unadjusted for selection or multiplicity. A gene-specific effect cannot be established from those counts.

The relative Gpd2 direction opposes that in WWOX knockout organoids and Syn1 deletion tissues. Two other mouse deletion contrasts lack that pattern. Opposite directions in different genotypes, regions, ages and platforms do not establish reversal. Changes in cell mix, general transcription, altered energetic demand and mitochondrial content remain possible. No RNA comparison resolves how much FAD is bound.

**Discriminating observation.** Separate rapid [phosphocreatine buffering](buffer.md) from a slower change in shuttle capacity. If energy recovery improves while new FMN and FAD formation remain flat, check GPD2 abundance, loading and activity during comparable work. More enzyme could increase FAD demand. Improved loading alongside recovery of sustained output would give a reason to compare the combination directly with each single arm. The [overall decision](README.md) remains conditional. There was no B2 arm or WWOX intervention in this experiment.

[Reader](creatine_shuttle.py) · [All aggregate results](creatine_shuttle.tsv). Supply the [submitted matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE5nnn/GSE5140/matrix/GSE5140_series_matrix.txt.gz) and [platform annotation](https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL1nnn/GPL1261/annot/GPL1261.annot.gz) in the same folder. The reader verifies both archive hashes and uses accession-linked titles. It does not remap individual oligonucleotides or reprocess raw CEL files.

```sh
python3 -B creatine_shuttle.py INPUT_FOLDER | cmp - creatine_shuttle.tsv
```
