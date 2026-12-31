# Public data, computation and limitations

[Decision](README.md) · [Prospective and post hoc boundaries](scope.md) · [Offline consistency check](verify.py). LEGEND SCI_CODEX conducted the analyses here. The underlying data and figures are credited to the primary authors in the linked cycle notes. External numerical archives, article text, individual movies and molecular structures are not redistributed. All new data tables describe public experimental models, summary comparisons, technical checks or simulations.

## Reading the results

* **Measured** includes reported results and secondary summaries of public counts or recordings. A profile, a guide, a library, an interval and an animal belong to different denominators. A second analysis of the same inputs is no biological replication.
* **Simulated** includes every terminal-history, detection and burden comparison. E and I are labels on hypothetical glutamate and GABA output functions. The timing arrays are pooled across transmitter classes. The distributions in [VM3](VM3.md) are measured *completed events*. Complete periods omit still-inactive particles. State separation is explicitly hypothetical. No kinetic parameter was inferred from an RNA fold change.
* **Uncertainty** ranges over guides, source lists, supported strata, hypotheses or simulation error as indicated per note. The three-SE rule is numerical. Meeting an engineering margin cannot prove a clinical safety bound. A zero across scenarios means a missed condition on the tested grid.
* **Selection** is tracked in the four-way overlap, in each guide and reference comparison, and by counts into matched sets. [VM68](VM68.md) supersedes raw symbol matching in [VM59](VM59.md). [VM111](VM111.md) relaxes the perfect reset of [VM107](VM107.md). Neither extension replaces the original result. [VM116](VM116.md) and [VM117](VM117.md) are inhibitor controls.

## Public input families and file layout

Treat the absolute environment variables below as paths to verified inputs. The workflow reuses public data caches and is not an all-in-one downloader.

* **WT** is the LEGEND checkout and **ROOT** the checkout with the public mirrors under files. [P17](VM4.md), [matched mosaic](VM39.md), [GSE156243](VM12.md) and [annotation](VM22.md) use the previously indexed public series. **VGT** is the [vesicle loading](../vesicle_loading/README.md) cache containing nuclear.npz and mosaic/. **RA** is the [reacidification](../vesicle_reacidification/reproduction.md) cache with the release 99 reference. **PREV** is the [assembly](../vesicle_thiol/reproduction.md) cache with the earlier mosaic vectors, control workbooks and modes.xlsx (S15 and Fig. 4). **FLY** points to the previously indexed public fly inputs.
* **CACHE** is a writable local area for the additional public inputs. For the six cell-line sequence libraries [read_panel.sh](read_panel.sh) builds compatible words and summaries from the [prior run manifest](../vesicle_reacidification/runs.tsv), retaining a marker per completed stream. The replay starts from those checked summaries. Do not equate compatible reads with phased molecules. See also [mouse paths](VM22.md) and the [organism-specific limits](VM24.md).
* [UCSC whole-brain perturbation](https://cells.ucsc.edu/?ds=whole-brain-perturb), [reference vectors](reference_sources.tsv), [additional checks](VM49.md). Use mosaic and mix/ input vectors at the recorded release. The reader modules in vesicle_thiol and [axonal reserve](../../axonal_reserve_20261225/mosaic.py) define vector ordering. The extra ion vectors are retrieved by [ion_fetch.py](ion_fetch.py). Retain reference, batch and litter linkage.
* [2022 kinetics workbooks](source_2022.tsv) named kos*.xlsx and [2026 complete events](VM3.md). [VM60](VM60.md) uses the single representative field as kinetics.tif. [Reference clock audit](VM2.md), [observability](VM64.md) and [transfer](VM89.md) distinguish source overlap from independence. [GSE267989](VM25.md) uses the GEO expression and matrix archives. [Receptor control](VM48.md) and [spiking control](VM48.md) document the external source families.
* [C381](VM42.md) requires c381.sd01.csv. [PDB files](d1_inputs.tsv) are stored in pdb/ as compressed mmCIF. [Mass assignment](s7a_input.tsv) uses sola.pdf, corresponding to mmc1.pdf. [Copy number](copy_inputs.tsv), [VGAT fusion](isolated_input.tsv), [paired conductance](cck_inputs.tsv) and [HCN](VM48.md) use the listed source data. The fusion archive caveat is in [VM84](VM84.md).
* [Human perturbation](human_input.tsv), [linkage](VM55.md), [GSE152988](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE152988). The tian/ directory holds the four filtered count matrices and pertpy annotation. Place the supplemental workbooks as number.xlsx, neural.xlsx and crop.xlsx according to the [workbook index](tian_sources.tsv). [V1A comparison](VM93.md) uses [GSE128367](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE128367), v1a.tsv.gz and v1a.mat.gz, with [hashes](v1a_input.tsv). No participant samples are needed.
* The [portfolio reconciliation](portfolio.py) reads two local Git revisions and checks the same immutable editions. The paired and individual rows record the effect of this branch on the pre-existing prioritization. They are not new evaluations of all compounds.

## Numerical replay

Use Python 3.12 without optimization, NumPy, scipy, h5py, tifffile and g++ with C++17 and zlib. The original run pinned BLAS and OpenMP threads to one. The local extensions used scipy 1.18.1, h5py 3.16.0 and tifffile 2026.12.12. Support modules as of LEGEND 6b0c7a140 are in vesicle_thiol (tools_vt, slice_check, carrier, coding_paths, expanded, feature_keys, human_recount, relabel), vesicle_reacidification (fly_rna), vesicle_loading (nuclear_balance) and axonal_reserve_20261225 (mosaic). The replay assumes that the same public versions are available. Earlier acquisition and normalization described by the predecessor studies are separate prerequisites.

From this directory, after exporting the absolute paths above and preparing inputs, run the following in a fresh directory. Some runners reuse completed blocks by filename. Do not reuse a directory from a different revision or parameterization. Partial blocks are not counted as complete. Compare even if an intermediate script only warns.

```bash
set -euo pipefail
code="$PWD"
scratch=$(mktemp -d)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd "$scratch"
bash "$code/replay.sh"
for job in extra ions human post final rates rotation decision joint late transfer inventory windows retention receiver converge empirical_load
do
    bash "$code/replay_$job.sh"
done
PYTHONPATH="$code/../vesicle_thiol" python3 "$code/portfolio.py" "$WT"
python3 "$code/paused.py"
cmp paused.svg "$code/paused.svg"
cd "$code"
python3 verify.py "$scratch"
```

The [offline checker](verify.py) works without inputs when run with no argument. With a replay directory it also compares every tracked TSV byte-for-byte, including row order. The solver families share release histories and sometimes share random draws between interventions. This reduces numerical noise while precluding interpretations as independent replication. [VM118](VM118.md) records the actual replay scope.

For the optional precision check run in another empty directory with the same definitions of code and PREV. Keep the integrated repository off the import path by exporting only the solver files, tools_vt.py and slice_check.py. The new simulation count and random stream verify a decision, not an identical byte stream.

```bash
PYTHONPATH="$code/../vesicle_thiol" python3 -B "$code/precision.py" "$PREV/modes.xlsx" "$code/joint_benefit.tsv"
```
