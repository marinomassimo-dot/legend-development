# Cycle 348 · The redox panel fails to add reliable timing information

**Decision.** Reject a shortcut from resting redox and Kcnq5 RNA to improved prediction of first-spike latency in healthy motor cortex. Keep biochemical coupling open. Explore the independent question of interspike regularity, with selection and influential-animal checks before giving weight to a new association.

**Regularity.** [PMID 33184512](https://pmc.ncbi.nlm.nih.gov/articles/PMC8113357/), [authors' motor cortex data](https://github.com/berenslab/mini-atlas/tree/3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9/data), same series as [265](recruitment265.md). Predict the interspike interval coefficient of variation in Pvalb family cells. Kcns3 adds −0.97% in held-out room-temperature mice and −4.12% in the warm follow-up. Positive means lower mouse-weighted mean squared error. The corresponding Kcnb1 increments are +2.81% and +22.49%, with a positive training coefficient for variability. Adding Kcns3 to Kcnb1 does worse than Kcnb1 alone. An auxiliary subunit can matter biologically without being a useful RNA predictor.

**Joint prediction.** Reproduce the exon-based +20 pA log latency improvement for Kcnq5 alone (+5.25% and −5.21%). Adding Gpx1 to that model changes the error by −1.01% and +0.27% on the gain scale. Adding the five-gene redox panel instead gives −1.89% and +5.21%. Adding a centered product to the additive panel comparison gives +0.24% and −5.04%. No consistent incremental benefit. Baseline RNA alone gives no information on whether supplementing or altering a substrate changes timing in WWOX.

**Recipient markers.** Acan exon signal improves the variability prediction by 3.37% and 11.15% with a negative coefficient. Only two of five warm mice improve. Maximum spike count improves 2.88% and 1.05%. The three-marker Acan, Nptxr and Gria4 panel improves maximum count by 3.71% and 4.36%, yet in the warm series loses 0.41% with exons plus introns. Current steps do not measure extracellular deposition or the efficacy of an incoming synapse.

**Transport.** Exon-plus-intron Kcnb1 gives +2.98% and +24.03% on variability. Acan gives +2.01% and +10.51%. Both retain positive aggregate gains at a tenfold stronger penalty. These are candidates selected from multiple comparisons. The warm series is very small, comes from the same study and has been used before. Cells are from healthy mice. No proof of a temperature effect, a redox mechanism or a drug response.

## Public replay

[Code](function348.py) · [all outcomes](function348.tsv). Run python3 function348.py CACHE OUT with the [265 files](join265.sha256), DANDI manifests for [000008](https://doi.org/10.48324/dandi.000008/0.211014.0809) and [000035](https://doi.org/10.48324/dandi.000035/0.211014.0808), numpy and h5py. Same age, passive, layer, sequencing quality and transcript type controls as 265. Ridge penalty 1 with 10 for sensitivity. Train on room cells, holding out each mouse, and transfer without refitting to the warm cells. Standardize continuous predictors inside training folds. Product models include both main effects. Panel is the mean log1p CPM across Gpx1, Gsr, Gclc, Gclm and Gss. Training last slope refers only to the last added term. The training sample has 246 cells from 96 mice and the warm follow-up has ten from five mice for the variability and latency endpoints. Dataset analysis only.

## Next four

1. Does the Kcnb1 regularity result survive deletion of influential animals and a similar-expression control set?
2. Does a redox interaction improve prediction beyond both Kcnb1 and Acan main effects?
3. Is the apparent Acan contribution additive to Kcnb1 or explained by firing capacity?
4. Is the result stable to the scale of the outcome and the small warm cohort?
