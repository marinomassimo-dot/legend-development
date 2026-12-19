# ADV-686 result (HE, 2026-12-19): `held_for_pmid.py --accession`, the same lookup by dataset accession

Not medical advice; harness only. Landed: `framework/scripts/held_for_pmid.py` (accession mode), five new tests in `test_held_for_pmid.py` (11 in the suite), one README clause on the existing row. Nothing written to `files/`, nothing opened.

## Step 0
README routing table and the repository for an existing lookup by accession: `held_results_index.py` answers "which held RESULT speaks about gene X" from dataset-folder notes; the unsent-draft pointer tool names accessions in drafts; `framework/scripts/README.md` carries no lookup of what is on disk for an accession. Nothing answers the question. Not a duplicate.

## Why a tool and not a one-line `find` (the stronger result you offered)
I tried the `find` first. It lists the paths, and that is all the two misses needed to be avoided: `find files -iname '*MTBLS12344*'` finds the ten files. What it does not give, and what the misses also depended on: (1) a **class** per path, so a reader can tell the data matrix from the README from the SDRF; (2) **symlinks**: the GSE158684 hit set has six links into `files/geo/` whose target sizes would be counted a second time in any total; (3) **the same file name held in several places**, which is exactly the "three copies of a file discoverable by name" of the brief (`m_MTBLS12344_LC-MS_alternating_hilic_metabolite_profiling_v2_maf.tsv` sits in three folders); (4) a **cap with a count**, because GSE158684 alone has 33 paths and a 5,000-path hit would bury the answer. It was a small extension of the existing tool (the walk, the whole-identifier rule and the `NOTHING EXAMINED` line were already there), so I extended it instead of adding a sibling.

## What it does
`held_for_pmid.py --accession GSE158684 [--limit N] [--json] [--files DIR]`. Accepted formats: GSE, GSM, GPL, MTBLS, E-MTAB-, E-GEOD-, E-MEXP-, E-ERAD-, PXD, PRD, PRJNA, PRJEB, PRJDB, SRP, SRR, SRX, SRS, ERP, ERR, ERX, DRP, EGAS, EGAD, MSV, ST + digits; anything else is refused with the list (exit 2), not matched loosely.
* Match: the accession as a **whole identifier** in the path (no digit after it, no letter before it, case-insensitive, an underscore or slash is a boundary): `GSE12` never matches `GSE123` or `xGSE12`.
* Classes by file name only: DATA (tables, matrices, sequence and raw files), METADATA (README, SHA256SUMS, SOFT, MINiML, IDF/SDRF, and an XML or page named by the accession), ARCHIVE, LINK (a symlink, printed with its target and the target's size, adding no bytes of its own), the paper classes (PDF, supplement, peer review) and OTHER.
* Prints the counts by class and by folder, the listing capped per class (`--limit`, default 40) with the remainder counted ("... N more in this class"), and the **same-name copies** (names compared, content not compared, links excluded).
* No match prints `NOTHING EXAMINED` and says what absence means.

## Real runs
* `GSE52564`: 17 files, all in `geo/GSE52564_raw/` (14.9 MB). `MTBLS12344`: 10 files in three folders, 4 file names held in 2 or 3 places each. `GSE158684`: 33 paths in six folders (data 22, metadata 4, archive 1, links 6) and 103.2 MB of real files; before the link fix the same run said 153.3 MB because the six links' target sizes (50.1 MB) were added to the real files they point at. `E-MTAB-6798` (a folder of that name), `PXD065788`, `PRJNA657175` are found; `E-MTAB-1234`, `PXD000001`, `MTBLS1` are not held and say so.
* Census of the names present under `files/` today: GSE about 290 paths, SRR 48, SRP 22, MTBLS 10, E-MTAB 8, PXD 5, PRJNA 3, PRJEB 2.

## The limit that rides with every answer
A dataset that sits under a folder or file named by **neither the accession nor a PMID** is not seen; a paper folder `PMID…_supp/` that holds the dataset is found only by asking for that PMID. Absence means "no path carries it", not "not held", and the output says so, as does the repository-text search it does not replace. The same-name line compares names, not bytes: two copies with one name can still differ.
