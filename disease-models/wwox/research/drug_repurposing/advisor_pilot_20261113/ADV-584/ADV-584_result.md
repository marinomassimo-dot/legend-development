# ADV-584 result — English residual prose and number format (SCI window, 2026-12-06)

Language and formatting only. No scientific content decision, no mandate bound, nothing here is medical advice.

## Outcome

| Part | State |
|---|---|
| (a) `view/peri_intubation_public_evidence_20261126.md` | English. Drug infusion and sedation durations and half-lives are qualitative (11 figures withheld, on original lines 14, 17, 19, 25); counts, percentages and trial outcomes are exact. Dated header line; Italian original in git history at `d7cf0acf7` |
| (b) `2026-09-09_audit_31_excluded.md`, `2026-09-09_actor_retrospective.md`, `md_q230p_protocol.md` | English, after a vocabulary scan of each whole file |
| (c) Number format | 60 tokens converted in 8 files; **1 token left for a decision** |

## Decision for ADV: one token

`roadmap_v4_r14_20261020.md`, "`1.839` hours / 6 hours does not correspond to 184×". The sentence disputes the
quantities of an external radar figure, so the separator cannot be settled from the sentence. Read as thousands
(the file's own Italian convention) the ratio is about 306; read as a decimal it is about 0.31; neither gives 184.
Left as written. Recommendation: `1,839`, by the file's convention.

## Resolved, not guessed: the Å values

`md_q230p_protocol.md`: `10,706 Å` and `3,435 Å` are decimals. Recomputed on 2026-12-06 from the held predicted
structure `analysis/data/WWOX_Q9NZC7_AlphaFold.pdb` (human WWOX, one AlphaFold model, not an experimental
structure): SG(C299)–NZ(K297) 10.706 Å; closest C299–H233 atom pair (CB–ND1) 3.435 Å; closest C299–K297
backbone pair 3.443 Å (the text's 3.44). `q230p_true_frontier_20260922.md` already writes 10.706 Å for that pair.

## Number format: scope and checks

Files changed: the three ADV-577 files (26 tokens), `2026-09-09_transfer_inventory.md` (8),
`2026-09-09_residual_cases.md` (2), `md_q230p_protocol.md` (5), `ganaxolone_20261123/prediction.md` (1),
`fulltext_dossiers/PMID29724996.md` (18). Header notes that declared the Italian convention were updated.
No separator token to convert in `sviluppo_lettori.md` (its `5,000` is already English), `migration_record`,
`handover`, `reconciliation_54`, `registry_count_explained` (one hit is a regex inside code) or `PMID30470736.md`.

Value check (script, outside git): each of the eight changed files, read the English way, against its Italian
original in git history, read the Italian way (`d69042b2d`, `612983bb3`, `f91fa441b~1`); for the two files with
long provenance headers, the body below the first rule. The multisets of numeric values are identical except the
held `1.839`. Code spans, link targets, DOIs and URLs are excluded from that comparison and were not edited.

## (b) notes

The Italian that remained was verbatim quotation of registry or dossier text, plus a two-line diagram inside a
code fence (translated inside the fence). The quotations are now translations and say so; the registry itself was
not touched. The scan found two lines beyond the ones named (`audit_31_excluded` near line 305, the diagram's
second line). Method: lines holding a word of the vocabulary removed by the ADV-576/577 translations or an
accented word, then a listing of every word absent from the Python standard library's vocabulary. Repository
class labels such as `INFERENZA` are kept.

## Blind back-check

One `legend-delegate`, sonnet, effort medium (read back from its transcript), source first, with the drug figures
redacted from its Italian copy: 33 units, 1 changed meaning (a lost "median"), 4 minor. All five repaired, plus
one unsupported qualifier it flagged. It found no drug figure left. Its report file was refused by the Write tool;
it did not work around that and returned the findings in its reply. Limits: reader and translator are the same
model; no error was planted.

## Checks run

`legend_lint.py` WARN (standing registry-linkage warnings); `test_section_references.py`, `test_link_targets.py`,
`test_structured_data_integrity.py` OK; `fulltext_receipts.py verify` OK (4197); `repurposing_view.py check` current.

## Seen, not touched

- `fulltext_dossiers/PMID34268881.md` is still partly Italian (76 of 289 non-empty lines hit the Italian
  vocabulary, 2026-12-06) and has no row in the English inventory TSV, so the inventory is not a complete list.
- The registry and ledger strings quoted above remain Italian in the state files (IT, BATCH_COMMIT).
- The two adv302 frozen files and all Atlas, view-builder and i18n files were not opened or edited.

## Cost (`session_model_census.py`, read before landing)

Producer: sonnet 5.5, high, 38 turns, output 44,186, cache read 3.36 M, cache creation 0.13 M, peak context
142 k. Delegate: sonnet 5.5, medium, 4 turns, output 6,009, cache read 0.09 M, cache creation 0.04 M.
