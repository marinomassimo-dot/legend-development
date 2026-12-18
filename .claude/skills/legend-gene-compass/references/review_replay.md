# Replaying the 2.1 pharmacology review

Use the [decision contract](pharmacology.md) and [public example cards](public_reviews.json). Every entry is a research question or a comparator. No entry establishes treatment suitability. This layer preserves the public RNA order and its unresolved rows.

## Reference run

Rebuild and verify the [2.0 inputs and outputs](screening.md). From the repository root, set `T` to an external scratch directory. Here the verified RNA directory is `$T/public-v2`. Two further inputs are needed for the exact reference run.

- Obtain [FDA Orange Book data files](https://www.fda.gov/drugs/drug-approvals-and-databases/orange-book-data-files) as `$T/regulatory/OrangeBook.zip` from the [FDA archive](https://www.fda.gov/media/76860/download?attachment=). The reference ZIP has SHA-256 `6fcd9fda20cbfde1f089722b80e90cb1b5ff57d772685205c68b16eef9f920da`. The online archive changes.
- For the continuous ReFRAME table only, retrieve the Title and InChIKey properties for its 12,377 distinct numeric CIDs from [PubChem PUG REST](https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest). Write `pubchem.tsv` in ascending numeric CID order with columns `compound_id`, `pubchem_title`, `inchi_key`, `source`. Use `PubChem:2` and `https://pubchem.ncbi.nlm.nih.gov/compound/2` as the ID and source pattern. Reference SHA-256 `346042749591c1157ad85446870b8eb3cad9d978bfea686bcf7a794a2d8d3985`. Omit this option to leave CID placeholders unresolved. A changed input produces a new receipt.

```bash
S=.claude/skills/legend-gene-compass/scripts
python3 -B "$S/pharmacology_v21.py" run \
  --rna "$T/public-v2" \
  --sha256 e572e22e48a98eb2a8b6e0ac8e612be4edfc9d09800ccc890aeba28b67c689fa \
  --provenance "$T/GSE92742.tsv.provenance.tsv" \
  --provenance "$T/GSE70138.tsv.provenance.tsv" \
  --orange-book "$T/regulatory/OrangeBook.zip" \
  --pubchem "$T/pubchem.tsv" \
  --out "$T/review21"
python3 -B "$S/pharmacology_v21.py" verify --out "$T/review21" \
  --sha256 3027337adf824d47cae7589e03a57e0762187b1d878138dc55e0a835e3aa569f
```

The program verifies the locked 2.0 receipt, validates both provenance files, reruns the identity and product checks, binds each card once and writes a new directory. A missing label, mismatched receipt, ambiguous card or repeated scope fails the run. Verify against a separately retained expected digest. Verifying output bytes and replaying the run from original inputs answer different questions.

## Reading the results

- `assessments.tsv` keeps every original compound row in order. `stratum_n` counts scores in the exact source, context, program, basis and coverage stratum. Top ten uses rank ≤10. Top decile uses 10 × rank ≤ N. Both keep ties. The adverse bound uses the candidate's lowest and competitors' highest observed condition medians. A single observed exposure offers no within-ID replication. `cortical_failed_checks` retains the failed controls. Empty fields outside that assay mean inapplicable.
- `identity.json` reports full-key conflicts within an exact LINCS name and release. A single ID under one name may share a key with another name. Never merge by name. A same-key result leaves the preparation and exposure to check. Chemical conflicts and missing keys remain visible even on unscored rows.
- `fda.tsv` and `fda.audit.json` keep product IDs and counts. Only whole single-ingredient names match after ASCII case and space normalization. Salt stripping, combination inference and fuzzy matching are disabled. RX or OTC is a lookup result. A negative lookup can reflect a label difference. The two ReFRAME views reuse observations.
- `decisions.json` preserves the evidence, alternative, comparator, stop rule and full RNA row per reviewed question. `summary.json` separates warning counts, review coverage and rank sensitivity. Counts refer to rows, which can overlap across diagnostics. `receipt.json` binds all six output files to the inputs and review code.

## Extending a public review

Pass `--reviews` with the same schema and the new, independently trusted RNA receipt. A card covers one question for a study ID. Use a separate run for a different question about the same assay. Name the exact formulation, chemical species and route where known. Use `label_only` when the assay identifies a name without verifying the preparation. Reserve `confirmed` for a verified preparation. Document the relevant unbound exposure or peripheral mechanism before using `bridged`. Specify the age, indication, interacting drugs and alternate explanation. Record source URLs for each judgment. An unresolved risk remains unresolved until independently reviewed. A missing card always stays unassessed.

The disposition is the first decision to address. Review every field even when an earlier concern stops progression. A material exclusion, opposing mechanism or infeasible exposure blocks advancement. An ambiguous identity requires reconciliation. A comparator tests an interpretation. A hypothesis requires a functional test. A candidate with functional evidence still requires identity, exposure, pediatric precedent and safety review. The highest available disposition is preclinical review. The RNA position and product count have zero influence on this logic.

## Reference checks

The reference run preserved 90,450 study ID × context × program rows, including unscored and membership views. Of 27,477 source–ID pairs, 1,438 matched a listed RX or OTC ingredient and 356 matched only discontinued entries. These are lookup counts. Six public cards cover two comparators, two exclusions and two mechanism checks. All other questions are explicitly unassessed.

The entire 218 × 3 cortical screen failed at least one original robustness requirement per row. In GSE70138, 52 top-decile rows have multiple conditions. Two retain that position under the adverse bound. In GSE92742 the corresponding count is 38 of 130. Inferred inputs and repeated observations limit interpretation. These diagnostics do not calibrate efficacy, statistical error rates or medical safety.

Run `python3 -B -m unittest discover -s "$S" -p 'test_*.py'` and retain any failed checks with their input version. A fresh review cannot silently replace the archived reference.
