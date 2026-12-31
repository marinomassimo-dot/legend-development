# Reproduction and scope

Re-run from LEGEND using this directory as F. The portable check reads only derived tables. Complete rebuilding requires dependencies and large public files. Do not copy raw data into the repository. Keep source terms, citations and any further use permissions with their respective suppliers. No donor-level estimates, subject linkage or treatment claims.

## Environment

Python 3.12.3, numpy 2.5.3, scipy 1.18.1, h5py 3.16, requests 2.31 and APSW 3.55.0.0, GNU C++17 and zlib. Use absolute environment paths. Set A, STEIN, SYNDB, NUC, HIP, BULK, ASSETS, JOG, OLD, ISO and LINK to separate cache directories, P47 to a file and OUT to a **new** directory. Set SYNPHYS_TEMP to a working directory with space for one transient NWB and sufficient free headroom. Multiple gigabytes are required. No writing inside the source tree. No automated downloads by the portable check.

```bash
export P="$(dirname "$F")"
export PYTHONPATH="$F:$P/protection_activation_recovery:$P/inhibitory_window_20261231:${PYTHONPATH:-}"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
```

## Recording caches

* **A**. Allen Institute [Visual Behavior Neuropixels](n1.md), project manifest v0.5.0 at the URL in [roster.py](roster.py). Save as manifest.json and fetch channels.csv, units.csv and ecephys_sessions.csv via its metadata URLs. Check the [input hashes](inputs.sha256) and the manifest BLAKE2 digests. Match [roster.tsv](roster.tsv) before acquisition. Run acquire.py first second, then reserve.py with a scratch output TSV and collect. Both use version-checked byte ranges. Inspect failures and retry missing IDs via acquire.py. Two panels share animals. The second draws 16 unused units per area, where available. Chronological replay is fixed by the experiment. No assertion of randomized state.
* **STEIN**. Run [stein.py](stein.py) then [stein_mask.py](stein_mask.py) with this directory, verifying [Steinmetz et al.](https://doi.org/10.6084/m9.figshare.9598406.v2) and the versioned masks. Use an empty cache. [Index check](n8.md) precedes interpreting channel labels.
* **SYNDB**. Same public mouse recording selection and caches as [the preceding window](../inhibitory_window_20261231/reproduction.md), including the small r2.1 release, prior recording extracts and draw.tsv. Use the existing scripts and filtering rules there. Provider [Allen Institute Synaptic Physiology](https://registry.opendata.aws/allen-synphys/). Run crossrun.py, anchor.py, then anchor.py detail for crossed controls. Match [crossed.tsv](crossed.tsv) and the extraction audits before using the counts. r2.1 medium reads through [conditional byte ranges](medium.py). Run neighbor.py ex 43 then neighbor.py in 127 with SYN_LIMIT=22000. The budget limits range requests, with a resumable local cache. Save the [single exception NWB](https://allen-synphys.s3-us-west-2.amazonaws.com/synphys-1495659736.172.nwb) as A/exception.nwb. Hash in [exception.py](exception.py).
* For the independent voltage estimator, run [quietraw.py](quietraw.py) with the same A, temporarily using one NWB at a time. This uses the frozen N61 eligibility and verifies endpoints by channel and command times. The expected acquisitions are a subset of the previous schedule, not independent samples. Compare byte count, SHA256 and multipart signature to [the audit](quiet_provenance.tsv). Cache files are never redistributed.

## Molecular caches

* **NUC**, **BULK**. Same input names in [nuclear](../inhibitory_window_20261231/nuc.sha256) and [bulk](../inhibitory_window_20261231/bulk.sha256) manifests. Include the two feature tables, the two sparse matrices and the mouse Ensembl 92 references where listed. **HIP** uses GSE74985_mergedCount.txt.gz from [Hipposeq](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE74985). **P47** is GSE215425_processed_data.csv.gz from [GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), regional labels as deposited. No assumptions of paired animals across regions or validation of a derived workbook.
* **ASSETS**. Obtain [AM418837](https://www.ebi.ac.uk/ena/browser/api/embl/AM418837) as rat.embl and the [reference record](https://rest.uniprot.org/uniprotkb/Q9UBS5.json) as Q9UBS5.json. See [byte hashes](inputs.sha256) and [canonical sequence hash](iso_domain.tsv). Public annotations can change. Use [UCSC mm10 sequence](https://api.genome.ucsc.edu/getData/sequence?genome=mm10;chrom=chr17;start=37045000;end=37076000) as m17.json. Add [Ensembl 116 inputs](ref116.sha256) from [the two release directories](n47.md). Run long_gb.py with ASSETS/long to read the processed [NeMO reference](n43.md) by locus. **JOG** uses the [same public study](n45.md) at a pinned revision, with inputs in [model195](../protection_activation_recovery/model195.sha256) and [long195](../protection_activation_recovery/long195.sha256).
* **OLD** uses six derived accepted counts from [the prior human panel](../inhibitory_charge_20261230/README.md), checked against [the hashes](../inhibitory_charge_20261230/libraries.tsv). **ISO** begins with only [GRCh38 Ensembl 113 files](../evoked_recovery_20261229/ensembl.sha256). **LINK** starts empty. Both are reuses of exactly the [same six public runs](../evoked_recovery_20261229/PRJNA657175.tsv). To avoid repeat transfer where disk permits, use read-only links to verified SRR*.fastq.gz files in both directories before streaming. See [the phasing plan](link_rules.md).

```bash
python3 -B "$F/isopanel.py" "$ISO"
python3 -B "$P/inhibitory_charge_20261230/stream.py" "$ISO"
python3 -B "$F/link41.py" "$ISO" "$LINK"
python3 -B "$F/test_anchor.py" "$LINK"
python3 -B "$P/inhibitory_charge_20261230/stream.py" "$LINK"
bash "$F/replay.sh" "$OUT"
for i in "$F"/*.tsv; do cmp "$i" "$OUT/${i##*/}" || exit 1; done
```

[Replay order](replay.sh) includes the fixed selection and seeded computations. In a fresh A leave out derived temporal, thinning and amplitude-plant caches if a full rebuild of those stages is desired. Reusing these stage caches only checks the corresponding aggregation and reporting. Bytes may vary across numerical libraries. Do not ignore a disagreement before checking denominators, missing rows, labels, solver diagnostics and individual terms. Use the same versioned ancestor scripts, not a separately edited copy. The comparison is exploratory and no source cohort was sampled again.
