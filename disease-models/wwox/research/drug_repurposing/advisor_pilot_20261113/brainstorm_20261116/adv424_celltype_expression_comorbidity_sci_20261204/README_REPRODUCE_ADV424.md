# ADV-424 reproduce (SCI, 2026-12-04; hypothesis level; nothing here is medical advice)

Nothing third-party raw is tracked here (release-surface rule). Digests of every downloaded or saved response are in `raw_SHA256SUMS.txt`; the raw copies stayed in the job scratch directory and are not kept. Total downloaded or saved this window: about 100 MB (HPA zips 24 MB, CELLxGENE responses and lists about 35 MB, Campbell GEO matrix 44 MB); the Campbell matrix and every other download were outside the repository and are deleted at the end of the window.

## Routes and what each returned (all plain HTTP client, no bypass, 2026-12-04)
| Route | Result |
|---|---|
| Human Protein Atlas bulk TSV (`rna_single_cell_type`, `rna_single_nuclei_cluster_type`, `rna_brain_region_hpa`) | reachable; WWOX rows extracted by `hpa_extract.py` (155, 48, 11 rows); the file reports nCPM (nTPM for regions) only: no cells per class, no detection fraction |
| CELLxGENE Discover WMG v2 `query` (gene filter; dataset filter) | reachable. Tissue filter is not accepted by the v2 filter; development-stage filters not retried (500 in ADV-147). A query with one dataset id returned HTTP 500 for the mouse nervous-system census (Zeisel 2018) and for the fetal medulla dataset (Braun 2023): treated as "dataset not in the WMG snapshot", route stopped for those two |
| CELLxGENE curation API (collections list, per-dataset metadata) | reachable; used for dataset ids, ages, nuclei or cells, donor counts |
| GEO (GSE93374, Campbell 2017 arcuate Drop-seq) | reachable; DGE matrix (44 MB) and cell metadata parsed with numpy; raw matrix counts |
| UCSC Cell Browser `dev-brain-regions/wholebrain` | matrix 1.14 GB: over the 200 MB budget; route stopped, nothing downloaded |
| Allen, Hipposeq, DropViz, mousebrain.org | not tried (no small table route identified) |

## Steps
1. `wmg_pool.py ORG pfd.json OUT [dataset ids]` queries WWOX/Wwox plus the ADV-147 pool of 20 control genes (WMG snapshot 1762972271). `wmg_query.py` is the one-gene variant used for the first probe. `groups.py` builds dataset-id groups from the curation collections list; `dataset_meta.py` fetches per-dataset age, cell count and donor count into `TABLE_DATASET_METADATA_ADV424.json`.
2. `build_wmg_tables.py RAW_DIR OUT_DIR` writes `TABLE_WMG_CLASS_DETECTION_ADV424.tsv` and `TABLE_WMG_SOURCE_GROUPS_ADV424.tsv`. Detection fraction = `pc` of the WMG summary (cells with expression above 0 over cells of the class); the identity n / pc = class size was checked on the tissue totals in this window.
3. `campbell_wwox.py DGE METADATA OUT` writes the two Campbell tables (cells with count above 0 per cluster, Wilson 95 percent interval, median counts per cell as depth, matched-control ratio when at least 3 pool genes fall within plus or minus 25 percent of Wwox's overall detection; here only 1 did, so UNMATCHED).
4. `QUOTED_HPA_*.tsv` are the WWOX rows only of the HPA bulk files (HPA licence CC BY-SA 4.0), quoted, not recomputed.

A blind recompute by a delegate of a different model of the headline rows is in `delegate_blind/` (see the result file).
