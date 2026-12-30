# Reproduction and evidence boundaries

This is a numerical research record. Use a disposable working area and the public inputs below. The automated [replay](replay.sh) builds new tables and checks both directions against every TSV. It accepts a cache of verified read summaries. It does not retrieve the source libraries or certify a fresh read of a paper. Retrieval and counting are separate steps. Small differences in release, sorting, floating point or reference annotations require a review of the affected estimates.

## Public inputs

* **ROOT** points to a LEGEND checkout containing local public source mirrors under files, separate from the task checkout if needed. The tracked directory does not redistribute the source archives. [P17 metadata](p17_availability.tsv) uses the SRA ESummary JSON for the 29 listed UIDs as CACHE/p17_summary.json, with the [earlier UID crosswalk](../gse158684_identity_it14_p1a_20261101/results/sra_experiment_status_esummary.tsv). This is an availability observation, not an alignment or a negative expression result.
* **VGAT** is the public-input scratch cache from [vesicle loading](../vesicle_loading/README.md), including nuclear.npz and mosaic/. **PREV** is the corresponding cache for [reacidification](../vesicle_reacidification/reproduction.md), including Ensembl 99 and the external ATPase control workbook. Respect the source units. [Mouse input checksums](public_inputs.tsv), [additional erythroid sources](erythroid_inputs.tsv), [carrier references](carrier_reference.tsv). Mouse GRCm38 release 92, human GRCh38 release 99. GSE158681, GSE158682 and GSE158684 are related study material. GSE215425 regions are not independent models.
* **CACHE** holds the additional data for this work. [OxiMouse](https://oximouse.hms.harvard.edu/download.html) site_all.csv, All_young_sites.xlsx and All_old_sites.xlsx. [Reference peptides](pep_reference.tsv) pep.92.gz (mouse) and pep.99.gz (human), [structural data](cif_models.tsv) as pdb/ID.cif.gz from RCSB plus pdb/ACCESSION.json from UniProt for the four listed accession links. [Proteomics API](peptide_source.tsv) as ACCESSION.json except Q9BZJ4 as prot.json. [Sorted controls](sorted_inputs.tsv), mmc2, mmc4 and mmc5 XLSX from [PMC10686415](https://pmc.ncbi.nlm.nih.gov/articles/PMC10686415/), and [PXD039946](https://www.ebi.ac.uk/pride/archive/projects/PXD039946) SampleAnnotation.xlsx and CellTypes_BrainRegions_Library.txt saved as timingLibrary.txt. These are control preparations. For the blood sensitivity use the GEO resources named by [the reader](erythroid.py).
* [UCSC whole-brain perturbation](https://cells.ucsc.edu/?ds=whole-brain-perturb). [Indexed files](perturb_inputs.tsv) and [extension](extended_perturb_inputs.tsv). Use the matching dataset, index and source annotations in VGAT/mosaic, with additional processed public vectors in CACHE/mosaic. [pieces.py](pieces.py) and [expanded.py](expanded.py) accept these two paths in order. Never mix revisions, count a cell as a mouse or infer complete protein loss from assignment.
* [CLN7 source for VT29](VT29.md) as cln.xlsx, [VT36 PDF](VT36.md) as g6.pdf, [VT37 workbook](VT37.md) as v1d.xlsx and [VT53 source](VT53.md) as modes.xlsx. Rechecked named columns and panel contents because source sheet numbering differs from print. Only nonhuman measurements used from the latter. One biological transfer study underlies multiple tables.
* **FLY** and **ALT** point to the existing public fly and metabolomics caches described in [the earlier analysis](../vesicle_reacidification/reproduction.md). For E-MTAB-14948 and E-MTAB-14949 add ENA run reports PRJEB87283.tsv and PRJEB87284.tsv, including file names, byte sizes and MD5, and the genome/annotation pair in [fly_key_summary.tsv](fly_key_summary.tsv). Peak analysis uses the same MTBLS12344 acquisitions as the preceding run. These [comparisons](VT25.md) are sensitivity checks, not new injections.
* All inputs are public research materials or reproducible local derivatives. GSE156243 is an experimental cell line model. No private records or individual clinical observations enter the analysis.

## Generate read summaries once if unavailable

Set V to this directory and export the paths used below. Use Python 3, NumPy, xlrd, g++ with zlib and the module paths at the top of replay.sh. The helper scripts below have explicit network steps. Provide source caches first. Save outputs only in a new disposable scratch directory, with V reachable on PYTHONPATH.

~~~bash
export PYTHONPATH="$V:$V/../vesicle_reacidification:$V/../vesicle_loading:$ROOT/framework/scripts:$V/../../axonal_reserve_20261225"
work=$(mktemp -d "$CACHE/start.XXXXX")
mkdir "$work/project"
ln -s "$V/../vesicle_reacidification" "$work/vesicle_reacidification"
cd "$work/project"
python3 "$V/fly_redox.py" "$FLY"
python3 "$V/coding_paths.py" "$ROOT/files" "$PREV" "$CACHE"
python3 "$V/feature_keys.py" "$CACHE"
g++ -O3 -Wall -Wextra -std=c++17 "$V/../vesicle_reacidification/count.cpp" -lz -o "$CACHE/count"
"$CACHE/count" "$CACHE/words.txt" ref "$PREV/cdna.99.gz" > "$CACHE/valid.txt"
python3 "$V/feature_keys.py" "$CACHE"
python3 "$V/stream_counts.py" "$CACHE" "$V/../vesicle_reacidification/runs.tsv" SRR1245354{0..5}
python3 "$V/fly_keys.py" "$FLY" "$CACHE/heads" "$CACHE/count"
for group in FG HI JK; do
    python3 "$V/fly_fetch.py" "$FLY" "$CACHE/heads" "$group"
    python3 "$V/fly_keys.py" "$FLY" "$CACHE/heads" "$CACHE/count" "$group"
done
python3 "$V/shaft_fly.py" "$FLY" "$CACHE/mates" "$CACHE/count" prepare
python3 "$V/shaft_fly.py" "$FLY" "$CACHE/mates" "$CACHE/count" FG
~~~

Human single-end and fly paired-end libraries have separate metadata. The fly counter removes only its disposable, downloaded local fastq.gz after verified counts in its dedicated working folder. The mate summary requires the matching fly_head_units and fly_head_changes tables generated by fly_redox.py. Both derive from the same material as R1. A failure at that final summary can be resumed from verified counts. Never analyze a truncated group.

## Replay

Export ROOT, CACHE, PREV, VGAT, FLY and ALT as absolute paths and run `bash "$V/replay.sh"`. Generated results are kept in a fresh directory printed on startup. The recorded reference profiles, read-hit caches and input hashes are used to verify feature selection, availability and provenance. The replay regenerates reference keys independently and recomputes downstream quantities. The portfolio check reads exact historical Git revisions even when main advances. For a changed release run a new comparison rather than silently replacing frozen controls.

The direct numerical checks use independent units where available and document where these are missing. Tail counts under alternative assignments measure sensitivity to exchangeability and post-selection. Ratios fail if the required reference is absent. A measured null, a failed marker and a missing assay are distinct.

## Local integrity check

Run `python3 verify.py` from this folder, without optimization. This checks 206 tabular results, study and read denominators, the relationship of mate pairs, the duty-factor sensitivity, unequal-variance slice comparisons by independent numerical integration, gene matching, selection tails, compound scope, source line and blob anchors and reproducible SVG rendering from the tables. This works without source caches. A failed assertion invalidates that check. Passing cannot verify source authenticity or imply biological replication.

The [active-fraction comparison](VT53.md) adds the primary Fig. 4 workbook with checksum in [duty.py](duty.py). The [own-target calibration](VT54.md) reuses the already indexed genes with five targets, two reference groups and no additional biological specimens. [Replay](replay.sh) includes these additions and the [plot](contrast.svg). Use the same input documents and observation order. Small floating-point changes across runtimes should be investigated separately from missing or reordered observations.

[VT55](VT55.md) adds a separate conditional simulation from the three-arm cache. It uses no new biological units. Draws are reproducible with the recorded seed and the order in [visibility_pv.py](visibility_pv.py). The full replay includes this late check immediately after the self-target diagnostic.
