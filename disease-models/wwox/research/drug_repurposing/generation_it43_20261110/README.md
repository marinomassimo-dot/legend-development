# IT43: from qualified knowledge to effective pharmacological generation

Non-canonical working note. Not medical advice; no dose, schedule or route. Reference genotype class only. No predictive validation exists.

## P1: the comparison rows now decide a role (comparison_engine.py, test_comparison_engine.py)

`comparison_engine.py` reads, through Harness's `hypothesis_package`, the explicit fields of every pharmacological_comparison package registered for the investigation (decisive.tsv depth, class and system; new_measurements.tsv blocks_which_comparison_row; comparison.tsv) and writes `compound_decisions_it43.tsv`: evidence tier, derived role, comparison state, premise still needed (measurement ids), the discriminating measurement, public-source work and the question it relaunches. No score, no probability. Rules: only a proposition that names one compound and was read in a primary source gives PRIMARY; a statement naming two compounds never transfers a measure to either (it is a class statement); a limit proposition ("limit of Dnn") removes Dnn from the evidence; potency values from different systems, holding potentials or co-agonist levels are NOT_COMPARABLE; no proposition at all means not stated, never tested and absent.

| | Before (IT42) | After (IT43) |
|---|---|---|
| Tool entry V02 | "ifenprodil; Ro 25-6981" one probe | only ifenprodil is a probe (primary read, D01-D03) |
| Second ifenprodil-site tool | listed as a tool | moved to the unresolved entry V08: abstract values (D05, D06), triheteromer behaviour transferred (D11) |
| Next work for it | none stated | reading its primary source, open question IT43-Q01 (zero spend); no new measurement |
| Reference control | assigned by hand | derived: the design row names it the reference; evidence tier does not apply |
| Gate | none | `test_view_never_exceeds_the_engine`: a probe or requalified entry must be PRIMARY, or cite a source outside the registered packages (NP10679 rests on an abstract-level PMID and search rows: out of the engine's perimeter, said so) |

Contrast cases (synthetic packages, tests): a measure for one molecule does not reach a second named in a shared statement; potency under different holding potentials gives NOT_COMPARABLE and the same conditions give COMPARABLE; an unknown premise leaves the role unresolved and never "weakened".
Consumers changed: `compound_view.tsv` (V02, V08), `open_questions_map.tsv` (IT43-Q01), translations in four languages. Unchanged: INV-05's first experiment (its next_test already named the removable-fraction measurement).
Limits: the engine matches names by whole word and reads the producer's own labels; AMPA perampanel is PRIMARY in the engine but sits inside the unresolved entry V03 (grouped by the AMPA question, not split).

## P2: coverage without losing provenance (dgidb_listing.py, test_dgidb_listing.py)

**Cause of each omission, checked in the held sources before touching anything** (cache read-only):
* DGIdb claims were read by no search path: the catalogue holds them (81 572 claims, export 2024-06-10) on every record, but `action_search.py` reads only ChEMBL mechanism rows and GtoPdb interactions. A path-coverage gap, now closed by a separate listing path (`dgidb_listing.py`), not by changing the IT41/IT42 tables, so their evaluation stays reproducible.
* Ifenprodil and Ro 25-6981 (Q1 positives) are in no table because **the held sources do not carry the datum**, not because of a filter, identity or parser limit: ChEMBL records of ifenprodil (CHEMBL305187 and the tartrate) have no mechanism row; the DGIdb records of ifenprodil list only CYP1A2/CYP2D6/MTOR/DRD1 (DTC, no interaction type) and none names a GRIN gene; the GtoPdb release holds a ligand entry (id 5472) with no interaction row in `interactions.csv`; Ro 25-6981 is in none of the three. Retrieval by symbol could not have reached them; they stay known from primary sources (decisive.tsv D01-D06) and the identity table.

**Listing path.** For the relations S1-S8, every DGIdb claim whose gene is a relation target becomes one row, always UNKNOWN (`listing_only`): DGIdb carries no potency, species or site, and an interaction type ("blocker", "agonist") is recorded as a documented action, never as the relation's direction; radiolabelled forms and empty names are dropped.

Measured against the simple search (ChEMBL mechanisms plus GtoPdb, same relations, names matched after removing salt and stereo prefixes; `dgidb_summary_it43.tsv`):

| Distinct from the simple search | Count over S1-S8 |
|---|---|
| Molecules listed by DGIdb | 353 (relation x molecule) |
| New molecules reached | 106 (DGIdb-only records, identity not reconciled with another source; the count moved from 105 after the name key stopped merging single enantiomers, a fix prompted by Harness's parent_form finding) |
| Of these with a documented action type | 18 |
| Qualification improved | 0 (by rule) |
| New hypotheses generated | 0 (by rule) |

Examples reached as new listings (known compounds; path coverage, not predictive value): a second ifenprodil-site modulator for S1 (eliprodil) and valproic acid for S7. Part of the "new" list is not a candidate: co-agonists and ions (aspartic acid, a divalent ion), compounds listed against a GRIN gene through other claim sources (typical DTC off-target listings). DGIdb's `claim_source` is kept per row; non-commercial claim sources keep their names out of the shareable edition.
Limits: names are matched by a normalised string, so a different salt or code name of a known molecule can still count as "new"; the DGIdb export is old (2024-06) and carries ChEMBL 33 claims.

## P3 to P7, short (details in the files named)
| Piece | Files | Result |
|---|---|---|
| P3 | `third_relation_it43.md` (frame before the search, with an addendum after the earlier INV-07 package was read), `relations_it43.tsv`, `s9/`, `apply_p3.py` | PDK inhibition: three typed molecules, all conditional on an unmeasured premise; the lever is known in WWOX and the compounds known in the repository; what changed is that two compounds the older generator listed as unsigned now have typed per-isoform rows; V13 on the cards |
| P4 | `eval_protocol_it43.md`, `eval_it43.py`, `eval_results.tsv`, `eval_summary_it43.md`, `verify/VERDICTS.md` | source value large, qualification value small on these three questions, generation kept conditional; independent reader: devimistat direction and one species corrected, inorganic ions returned as candidates (open gap) |
| P5 | `../generation_it42_20261110/README.md` (dated update) | IT42 introductory counts reconciled with run 4 |
| P6 | `compound_view.tsv` (column `origin`), `repurposing_view.py`, five-language strings | each card says where the hypothesis came from; the label says why this priority and the evidence |
| P7 | `apply_dream.py` | INV-07 and INV-19 share one isogenic sample series; the reading of each outcome is written in both investigation tables |

## P8 second generative case
`fourth_relation_it43.md` (frame before the search), `relations_it43.tsv` row S10, `s10/result_it43.md`: a transcription-factor axis ran through the unchanged path with a row and no code; the opposite-direction rows became controls for the one rival explanation (a benefit independent of NRF2) that a search cannot detect; no compound is new.

## P8 scouting
Taken from the current weekly scouting table of Harness (`governance/candidates/`), no new search and no dependency. Relevant to this iteration: the lookup retrieval-contract idea (entity, identifier, build and version, count before paging, log of every page) matches what the DGIdb listing rows already carry (source, claim source, cache digest); nothing to install. The ions gap noted by the independent reader is the one implementable defect left: a `non_drug_entity` verdict for inorganic ions in `action_search.qualify()`; it changes IT41/IT42 tables, so it is a separate, dated change with its own battery, not folded into this candidate.

Added after the S10 run: the same listing path over S10 (KEAP1/NFE2L2) returns 857 molecules, none with a typed action: those two symbols are listed for hundreds of compounds by oncology-oriented claim sources, so the listing there is a flood without information. It is not counted in the S1-S8 figures above and is not used for any decision; the typed rows (ChEMBL, GtoPdb) are the 14 molecules of `s10/result_it43.md`.

### 2026-12-17 correction to INV-08

The decision generator now excludes superseded propositions before deriving tiers and pairs. For V19, RA839 retains SCI48 N01 and bardoxolone methyl retains SCI46 D05. Dropping the retired SCI46 D20 leaves a single proposition for bardoxolone methyl. Neither role nor evidence tier changes.

The original SCI46 tables and earlier decisions remain traceable. For current decisions use the registered packages via `hypothesis_package.load_all()`. The [supersession](../comparison_supersessions.tsv) and [wording corrections](../comparison_corrections.tsv) carry the [SCI48 review and dated correction](../nrf2_comparator_sci48_20261112/README.md) to C-K6 and M-K4. The archived and current cells share one source history. The correction creates no new observation.

### Checking a copied edition

The manifest binds each revised package to its complete set of approved supersessions and wording corrections. `revision_sha256` is empty for a package with no edits. File order can change without altering this value. An absent, truncated or changed edit set stops the registered reader. Obtain all three tables from the same commit before retrying. This check assumes a trusted manifest. A separate digest of the distributed archive is needed to verify the whole copy.

When preparing a reviewed revision, calculate each affected digest from the repository root with the command below. Verify the cell changes against the dated source before recording the new digest in `hypothesis_packages.tsv`. Keep the manifest and both tables in one change.

```bash
PYTHONPATH=framework/scripts python3 -B - <<'PY'
import hypothesis_package as hp

tables = hp.read_revision_tables()
for entry in hp.read_manifest():
    key = entry["package"]
    digest = hp.revision_digest(key, tables)
    if digest or entry.get("revision_sha256"):
        print(key, digest)
PY
python3 -B framework/scripts/hypothesis_package.py check
```

### 2026-12-17 source coverage

When no package establishes a potency pair, a package with several eligible propositions takes precedence over one with zero or one. Replaying all 33 comparisons changes only this description for GYKI 53655, NBQX and sulforaphane. The evidence tiers and roles are unchanged. Where the engine declares a role table it must be readable and supply the compound and role fields. A missing table could otherwise remove a restriction on the role. Check the entire source inventory before using a transferred copy. Equal-priority explanations still follow manifest order.
