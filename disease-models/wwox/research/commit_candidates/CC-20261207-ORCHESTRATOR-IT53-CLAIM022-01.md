# COMMIT CANDIDATE — CC-20261207-ORCHESTRATOR-IT53-CLAIM022-01

**Actor:** `orchestrator` (IT, successor 53) · **Task:** ORCH-ROADMAP-IT59-20261119 (ADV approval of 2026-12-07) · **Date:** 2026-12-07 · **State:** NOT APPLIED. No `BATCH_COMMIT` while the translation branch (`worktree-it47-g01-it52q01-20261206`) is unlanded.

> Public, disease-level, de-identified. Hypothesis level; nothing here is medical advice.

## 1 · CHANGE CLASS
**MINOR, no version bump** (status flag for ADV). One record: `CLAIM 022`.

| Record | Change | Kind |
|---|---|---|
| `CLAIM 022`, title and `Summary` | «Severe WWOX-null phenotypes can begin prenatally…» narrowed to a report in one family: homozygous p.Arg264Ter fetus (Sicilian family) terminated at 21 weeks, mild cerebellar vermis hypoplasia on fetal and post-mortem MRI, external granular layer migration anomaly on histology, cortical gyration and lamination appropriate for age on MRI | **edit** |
| `CLAIM 022`, `Genotype/model relevance` | «deletion of the first six exons» replaced by the genotype of the identified fetus; the old wording kept as a dated pointer (no record in the pool carries it) | **edit** |
| `CLAIM 022`, `Source` and wikilinks | add `PAPER 020` (PMID 32581702) as the identified source; `CORPUS P216` kept as history, not identified | **edit** |
| `CLAIM 022`, status | `consolidated baseline`: flag for ADV review (one family, one fetus) | **flag** |

## 2 · Sources
`drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/it_claim022_20261207/`: `PREREG_CLAIM022_IT_20261207.md`, `POOL_CLAIM022.tsv`, `delegate_blind/TABLE_D1_CLAIM022.md`, `RESULT_CLAIM022_IT_20261207.md`.

## 3 · Checks
One blind reader (sonnet, medium). Classification stated in the RESULT: ABNORMAL on histology; if read as MILD-OR-NORMAL the rule gives a downgrade. A second reader on the composed wording is owed before the batch is applied.

## 4 · Consumer
The `CLAIM 022` lines above only. Dependants to regenerate on landing: any card or view that copies the `CLAIM 022` sentence (`copied_card_sentences.py --base <old tip>`).
