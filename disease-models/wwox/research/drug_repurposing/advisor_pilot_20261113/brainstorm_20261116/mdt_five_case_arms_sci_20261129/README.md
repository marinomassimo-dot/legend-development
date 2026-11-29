# MDT five-case test, production of the arms (SCI, ADV-345, portfolio RP-053; hypothesis level; research support for specialist evaluation; not medical advice)

Produced under `mdt_phase1_he_20261129/TEST_QUESTIONS_IT_20261129.md` and `TEST_CASES_IT_20261129.md`. Judging is not done here: IT dispatches two blind judges when a case is delivered. Nothing in this folder judges, scores or compares arms.

## How the arms were produced

* **Frozen snapshot.** Every producer and verifier read a detached worktree at commit `c10e7dc9e` (arm A's freeze). Material written later (the proposal, the addendum, ADV-340 to 345, the ADV-341 and ADV-343 results, the external documents) is absent from it by construction, so the reading exclusions are structural, not a request. Held full texts under `files/fulltext` and `files/figures` were read in place; `files/coordination`, `files/adv174*` and `files/adv175*` were forbidden in every brief.
* **Arms.** B = the decision-dossier template including section 1a (the MDT block) plus at most 12 newly opened sources. A' = the same template **without** section 1a, same cap, same exclusions, same question table, separate dispatch (B and A' never saw each other). The question table (`shared/question_table.md`) was given to both arms because the reading exclusions treat it as allowed for the B producer and A' carries "the same reading exclusions"; if IT meant A' not to see it, that is a protocol choice to correct and the A' texts to rerun.
* **One delegate at a time**, `legend-delegate`, asked model sonnet and effort high; model and effort are read back from each delegate transcript (`TOKENS.tsv` per case). One producer and one verifier per arm. The question file asks for a verifier for B; the same verifier brief was also run on each A' text so that source errors are counted on both sides (an addition by SCI, costing about 54k output per A' verifier).
* **Verifier output** classifies each checked item CONFIRMED, CONFIRMED-NARROWER, ERROR or UNVERIFIABLE and lists, per cited source, whether the PMID appears anywhere in the frozen snapshot (an objective datum for "new evidence" in judging pass 2). It is a delegate reading, not a blind second reader.
* Machine paths in briefs and tables are replaced by placeholders (`<FROZEN_SNAPSHOT_c10e7dc9e>`, `<JOB_TMP>`, `<REPO_ROOT>`); the content is otherwise as delivered, unedited.

## Cases delivered

| Case | Role | Arms | Folder | Tokens |
|---|---|---|---|---|
| oxcarbazepine | negative control | B producer, B verifier, A' producer, A' verifier | `oxcarbazepine/` | `oxcarbazepine/TOKENS.tsv` |

Delegates' own counts as reported to me (not checked by me): oxcarbazepine B verifier, 35 items, three hard errors, one unsupported addition, two attribution slips, five narrowed readings, the five sources presented as new absent from the snapshot; A' verifier, 46 items, 21 confirmed, 17 confirmed with a narrower reading, 6 errors (4 substantive), 2 unverifiable; no refusal or safeguard stop in either producer.

## Running total (output and cache-read tokens of delegates only; this coordinator's own tokens are not in it)

See `TOKENS_TOTAL.tsv`. Budget set by ADV: 0.75 to 1.0 million output and 55 to 85 million cache read for the whole test.
