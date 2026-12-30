# Reproduce the vesicle-loading checks

SCI_CODEX, 30 December 2026. Targeted results, RNA reanalysis and simulated sensitivity checks. No full-paper coverage or new animal observations are claimed. Python 3.12.3, NumPy 2.5.3, Linux, ImageMagick, OpenBLAS with one thread. Use a disposable checkout of this revision so all sibling modules and fixed checks are present. Keep the public inputs outside tracked directories. Models take substantial CPU time.

## Inputs and overlap

* Repudi and colleagues. [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) TPM columns and [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) filtered matrix and feature files for ctrl and ko. The hippocampal nuclear deposits have one pool per group. Match the directory names under files/geo and the public [input manifest](inputs.tsv). The [reader](../../axonal_reserve_20261225/astrostate.py) checks the deposited inputs. Same study family regardless of assay, gate or denominator. Genotypes analyzed separately. No independent replication from reusing these files.
* Steinberg and colleagues. [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), processed six-library organoid comparison, two WT and four KO. Use the same public manifest. Gene counts do not resolve coding sequences. [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), P47T model, separate stage and genotype. Under files/deepening_downloads/gse215425 the processed and series gzip SHA256 values are `d654f6bdd2a4ac5b3e24741f16962503a711575c72aa92a2c729a7a0cf04c18c` and `73aa99a6b2a7e5f4018726cb7145fea6be5873d5d3bc77d9550fb9bd03980052`.
* Mouse GRCm38 release 92 [annotation](https://ftp.ensembl.org/pub/release-92/gtf/mus_musculus/) saved as r92.gtf.gz at the [input manifest path](inputs.tsv) and [cDNA](https://ftp.ensembl.org/pub/release-92/fasta/mus_musculus/cdna/) under files/reference_ensembl_r92. Put [NCBI RefSeq UCSC table](https://hgdownload.soe.ucsc.edu/goldenPath/mm10/database/ncbiRefSeq.txt.gz) in the scratch cache as refseq.mm10.gz and [mouse Pkm annotation](https://rest.uniprot.org/uniprotkb/P52480.txt) as pkm_annot.txt. [Checksums](pkm_inputs.tsv), version-sensitive.
* Shi and colleagues. [Mouse mosaic guide data](https://cells.ucsc.edu/?ds=whole-brain-perturb), [article and supplementary sample mapping](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/). See [feature files](mosaic_inputs.tsv), [additional routes](routes_inputs_mosaic.tsv), [assembly](assembly_inputs_mosaic.tsv), [factors](factors_mosaic.tsv), [co-detection](cotransmit_inputs.tsv). Fetch ranges by name in the order below. Additional ranges for assembly and co-detection are retrieved on demand. A missing Gapdh entry is excluded, never a zero. Profile and guide analyses share animals and controls.
* Bretón et al. [P13–17 Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/). Use [publisher image](https://ars.els-cdn.com/content/image/1-s2.0-S0969996121002783-gr4_lrg.jpg) as gr4lrg.jpg, SHA256 `526b8122a3dc301d2c30757f7b3c6f7a081497e90675e011052ccd856e6b3de0` and [smaller copy](https://pmc-oa-opendata.s3.amazonaws.com/PMC8609180.1/gr4.jpg) as gr4.jpg, `384ee6a8f13cc04a1f60bd243abecf7d90065ebeb5d5dbc4f7bddd3aec99f1b5`. These display the same events. Independent authorship from the RNA studies does not establish independent animal ancestry. [VL6](VL6.md) gives the external figure anchors used by [geometry.py](geometry.py).
* Allen Institute SynPhys 2.1, mouse subset only. Use existing paired.npz from the [inhibition return replay](../inhibition_return/reproduction.md) or rebuild with [trials.py](../inhibition_return/trials.py) from the medium database. This run used the existing extracted fits (archive SHA256 `c2beece582c049f3f71afed4dfdd34382117376e96208487603fee81747ea74c`). No new raw sweep fitting. Different schedules share recordings. No WWOX comparison in these data.

## Replay

From the disposable directory corresponding to this one, point ROOT to the absolute checkout with public inputs, CACHE to a fresh absolute scratch directory with the items above, and PAIR to the mouse archive. Use a separate model cache. Avoid parallel writers to any cache.

```bash
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
mkdir -p "$CACHE/mosaic" "$CACHE/model"
python3 ../inhibition_return/get_mosaic.py "$CACHE/mosaic" --synaptic
python3 retrieve.py "$CACHE/mosaic"
python3 resources.py "$CACHE/mosaic"
bash recompute.sh "$ROOT" "$CACHE" "$PAIR"
bash simulations.sh "$CACHE/model"
```

[Model assumptions](design.md) · [detector](visibility.py) · [amplitude benchmark](models.py) · [compensated fusion](compensation.py) · [aligned sensitivity](alignment.py). Each complete setting is saved as one atomic block. Only resume with the same code, inputs and seeds. Check the per-block hashes before trusting repeated output. Settings are sensitivity analyses with common random numbers within a comparison. No independent sample size is inferred from simulated traces, cells or parameters.

In the original unmodified directory run `python3 validate.py /path/to/recomputed/tables` to refresh [calibration](calibration_checks.tsv) and [byte comparisons](replay.tsv). Supply distinct directories when stages are split. Do not retain old outputs in a replay location. The check compares all lines in position including headers. Matching checksums only validate the computation given these inputs. The prior 220, 130, mosaic and SynPhys estimands are checked separately from the fresh extensions. Reproduction here starts with the public expression inputs, figures and the existing Allen fits. It does not repeat causal inference or primary assays.

## Replay strata and dependencies

The extra analyses in VL16–23 use the same archived public inputs plus the indexed UCSC rows in [traffic_inputs](traffic_inputs.tsv) and [uncoat_inputs](uncoat_inputs.tsv), which are fetched on demand. The score review is pinned to 2026-12-30.27 and 2026-12-30.42, and the round 314 base rows. Use a fresh copy retaining the relative paths to the ranking data. The local run includes [44 carrier and energy calibration rows](entry_calibration.tsv) in addition to the 258 earlier calibration checks. Recalculation with the same source is a consistency check only.

The [table replay](replay.tsv) compares 110 tables, including the three VL15 outputs regenerated by running the aggregation against the 52 saved simulation blocks. An aggregation comparison cannot certify regeneration of the underlying traces. Use `python3 seedcheck.py /path/to/second/model` against the separate second run. It exits 2 on any missing setting and raises on a different digest or duplicate key. It ignores unfinished atomic files. For the other simulation tables, the earlier replay started from seeds. All settings are artificial counterexamples built from one published display.

A minimal check for the decision on carrier ordering is to read [entry](entry.tsv), then [gatecheck](gatecheck.tsv), selecting DLX, depth 2000, route A. Compare the primary and extra exclusions, original to common support to weighted effect. Inspect each numerator and denominator before deciding which change should affect the interpretation. The two rows reuse profiles.

## Additional seed coverage at the window boundary

A separate run with identical seeds regenerated 47 of 52 VL15 settings with matching SHA-256 digests. The five unchecked blocks were `249_0`, `1393_0`, `1129_0`, `277_100` and `259_100`. The time limit stopped both workers. No unfinished file counted. All 52 archived blocks were available for the distinct aggregation test. Across [110 table checks](replay.tsv), 48,410 rows matched. Neither check supplies new biological samples.
