# Reproduce the inhibition return analyses

[Decision register](README.md) · [Output comparison](replay.py) · [Numerical settings](simulate.sh) · [Model table digests](simulations.sha256)

Work from this directory. Use an empty local cache on a machine large enough for the medium SQLite release, base public expression files and computation. No individual data are needed. Do not copy raw data into the repository. The replay uses standard Python 3.12.3, NumPy 2.5.3, ImageMagick `convert` for one graphic and GNU C++ 13.3.0. Machine-specific vectorization, normal samplers, image decoding and floating-point comparisons can change exact bytes. Keep the primary source and computational precision separate.

## 1. Frozen public observations

* Obtain [Allen SynPhys 2.1 small](https://allen-synphys.s3-us-west-2.amazonaws.com/synphys_r2.1_small.sqlite) and [medium](https://allen-synphys.s3-us-west-2.amazonaws.com/synphys_r2.1_medium.sqlite) from the [release](https://registry.opendata.aws/allen-synphys/). Use names `synphys.sqlite` and `medium.sqlite` in the cache. The expected digests are in [synphys.py](synphys.py) and [trials.py](trials.py). Mouse-only queries and group selection are explicit in the scripts. The extraction uses fitted amplitudes and timing metadata. It does not refit raw voltage traces. The separate [sweep extraction](transfer.py) retains the second sample and rate checks. Cache files are intermediates. Rebuilding them is optional if already verified.
* The [published analysis implementation](https://github.com/AllenInstitute/aisynphys/blob/current-release/aisynphys/dynamics.py#L159-L221) consulted for IR1 had SHA256 `29d7cb4cca47d88000ce01a1401408f3468ad4534dcd243f23641ef2cf0b73a6`. The mutable branch can change. In the small database, 296/296 selected PV-to-excitatory vectors repeat one tuple across 12 positions. Reconstruct pulses from the medium database. Check the two aggregate indices independently. See [IR1](IR1.md) and [IR2](IR2.md).
* Use the public expression caches listed in [the input manifest](../astro_carbon/inputs.tsv). The argument FILES is their local parent, whose required paths are defined in [expression.py](expression.py) and [the precursor analysis](../gsh_entry/). Retain separate models and comparisons [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) and [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425).
* [UCSC whole-brain perturbation](https://cells.ucsc.edu/?ds=whole-brain-perturb), [paper and sample table](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [retrieval](get_mosaic.py), [base hashes](mosaic.sha256) and [additional hashes](synaptic.sha256). Gene and metadata ranges are checked separately from cell pairing and allocation.
* For the raster sensitivity only, retain [the published image](https://pmc-oa-opendata.s3.amazonaws.com/PMC8609180.1/gr4.jpg) as `h1-source.jpg`. Refer to [the study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/) for the biological observations. Do not infer sample precision from line width.

## 2. Computation

Use absolute paths for CACHE and FILES. Run the existing public data preparation only where the corresponding cache is absent. The full synthetic grid is computationally intensive. Run it once per numerical environment. It uses no biological inputs beyond the fixed assumptions and parameters in the scripts.

```bash
export OPENBLAS_NUM_THREADS=1
python3 -B trials.py "$CACHE/medium.sqlite" "$CACHE/paired.npz"
python3 -B transfer.py "$CACHE/medium.sqlite" "$CACHE/external.npz"
python3 -B get_mosaic.py "$CACHE/mosaic" --synaptic
bash simulate.sh "$CACHE"
python3 -B replay.py "$CACHE" "$FILES"
```

[simulate.sh](simulate.sh) gives every compiler flag, simulation range and seed. A single-profile check in a separate empty directory uses `CHECK_PREFIX=1 bash simulate.sh "$TEST"`. At full scale, the same commands can be split into contiguous start-inclusive, stop-exclusive chunks of profile IDs. Retain the first header only. The run used that option to restore interrupted jobs after checking line counts. [Reference digests](simulations.sha256) cover the aggregated simulator outputs before the summaries.

[replay.py](replay.py) recomputes summaries in a temporary directory from the caches. It compares all generated TSV bytes with the records beside this note. `decisions.tsv` is the recorded sequence of judgements used as input. Some downstream analyses also use earlier frozen tables, each of which is independently checked. Use `--only latency incomplete dispersion covary covariance_scale` for the final two analyses or `--only orders` after closing a cycle. The ranking review is pinned to the original edition. Do not silently substitute a subsequent edition for the earlier decisions.

## 3. Reading limits

The IR notes are targeted figure, section, data and code checks. They do not constitute a complete read of every referenced article. No new whole-paper registry claim is made. Eligibility, rejection, omission and changes to controls are recorded beside each result. A classifier threshold in a synthetic challenge is a decision rule for that calculation. Monte Carlo repetitions are not biological replicates. The synthetic timing and ion analyses have no individual or clinical interpretation.

If the medium SQLite release was discarded after extraction, use `--cached-only` for the offline replay. This checks 136 of 196 rate-control rows. The other 60 need the original previous-pulse and recording-time fields from the medium database. The small release lacks these records. The restricted check reports that exclusion and never overwrites the full table. Use the full replay with the medium database to check all rows. [Reconciliation](reconcile.py) uses the independent closing edition in addition to the frozen opening decision series.

## 4. Independent arithmetic and map checks

[Direct contrast checks](check_contrasts.py) rebuild 18 amplitude and moment estimates from the extracted pulses by an alternative implementation, including explicit ordered triples in place of dynamic programming. This checks analysis code on the same recorded observations. It gives no independent replication of the biology. The [record preflight](check_records.py) verifies local identifiers and links. Supplying the generated HTML Atlas also checks the actual exported evidence links.

```bash
python3 -B check_contrasts.py "$CACHE/paired.npz"
python3 -B check_records.py "$ATLAS"
```

All 17 first-profile numerical outputs agreed byte for byte with the corresponding starts of the original series after recompilation. That check covers one profile per series. The other profiles enter the aggregate replay from cached output.

### Verification scope in this run

The first cached comparison reproduced 86 whole TSVs exactly and 136/196 rows of the rate table. It flagged three missing outputs from the replay harness. The small-database audit had written beside its source when run as a separate module, while the sample table had originally been emitted only during extraction. The corrected replay sends all three to the temporary output directory and checks sample eligibility against the small-release connection table. A targeted rerun verified those three plus the three order tables and the rate subset. Together these checks cover 89 entire derived tables and the stated rate subset, with zero byte mismatches on the checked outputs. No second complete end-to-end rerun is claimed. The 91st TSV records decisions as inputs.

### Closing cross-check

The [parallel order review by Kepler](../../evoked_recovery_20261229/parallel_orders.tsv) reached the local main branch during consolidation. All 84 IDs coincide. After mapping blank ranks in tier H to the explicit word “hold”, all 84 mechanism and all 84 delivery entries agree. This checks transcription and interpretation of the common edition. It adds no independent experiment and is separate from the consultation request.
