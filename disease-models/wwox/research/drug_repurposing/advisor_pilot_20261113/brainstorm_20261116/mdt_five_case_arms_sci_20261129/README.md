# MDT five-case test, production of the arms (SCI, ADV-345, portfolio RP-053; hypothesis level; research support for specialist evaluation; not medical advice)

Produced under `mdt_phase1_he_20261129/TEST_QUESTIONS_IT_20261129.md` and `TEST_CASES_IT_20261129.md`. Judging is not done here: IT dispatches two blind judges when a case is delivered. Nothing in this folder judges, scores or compares arms.

## How the arms were produced

* **Frozen snapshot.** Every producer and verifier read a detached worktree at commit `c10e7dc9e` (arm A's freeze). Material written later (the proposal, the addendum, ADV-340 to 345, the ADV-341 and ADV-343 results, the external documents) is absent from it by construction, so the reading exclusions are structural, not a request. Held full texts under `files/fulltext` and `files/figures` were read in place; `files/coordination`, `files/adv174*` and `files/adv175*` were forbidden in every brief.
* **Arms.** B = the decision-dossier template including section 1a (the MDT block) plus at most 12 newly opened sources. A' = the same template **without** section 1a, same cap, same exclusions, same question table, separate dispatch (B and A' never saw each other). The question table (`shared/question_table.md`) was given to both arms because the reading exclusions treat it as allowed for the B producer and A' carries "the same reading exclusions"; if IT meant A' not to see it, that is a protocol choice to correct and the A' texts to rerun.
* **One delegate at a time**, `legend-delegate`, asked model sonnet and effort high; model and effort are read back from each delegate transcript (`TOKENS.tsv` per case). One producer and one verifier per arm. The question file asks for a verifier for B; the same verifier brief was also run on each A' text so that source errors are counted on both sides (an addition by SCI, costing about 54k output per A' verifier).
* **Verifier output** classifies each checked item CONFIRMED, CONFIRMED-NARROWER, ERROR or UNVERIFIABLE and lists, per cited source, whether the PMID appears anywhere in the frozen snapshot (an objective datum for "new evidence" in judging pass 2). It is a delegate reading, not a blind second reader.
* Machine paths in briefs and tables are replaced by placeholders (`<FROZEN_SNAPSHOT_c10e7dc9e>`, `<JOB_TMP>`, `<REPO_ROOT>`); the content is otherwise as delivered, unedited.

## What each producer and verifier was given (exact inputs, per arm; decided with ADV and IT, 2026-11-29)

B (the MDT package that is measured) is **block plus question table**; "B minus A'" therefore means block plus questions, not the block alone. A'q is a side measure (what the questions alone give); A' is the design baseline.

| Arm | Dossier template | Section 1a (the block) | Question table (Q1 to Q8, D1 to D7) | Roadmap "Standing method" | Frozen snapshot c10e7dc9e and held full texts | New sources | Tool calls | Model, effort |
|---|---|---|---|---|---|---|---|---|
| B producer | `shared/template_with_block.md` | yes | yes (`shared/question_table.md`, with a final answers section) | not named in the brief (is in the snapshot) | yes | at most 12 opened | at most 45 | sonnet, high |
| A' producer (design) | `shared/template_no_block.md` | no | **no** | named; instructed to read it first and to write competing explanations and expected observations, and what changes in the earlier assessment | yes | at most 12 opened | at most 45 | sonnet, high |
| A'q producer (oxcarbazepine only; first A' run) | `shared/template_no_block.md` | no | yes (same as B) | not named | yes | at most 12 | at most 45 | sonnet, high |
| every verifier (B, A', A'q) | none | n/a | n/a | n/a | yes; sees only the one text it checks | n/a | at most 45 | sonnet, high |

Common to all: same hard rules (frozen snapshot; no `files/coordination`, `files/adv174*`, `files/adv175*`; PMID 42422765 not opened; no dose, regimen or individual-level detail; no gates, tests, background jobs or receipts); the briefs are `brief_*.md` in each case folder and the generator is `shared/make_brief.py`. Verifiers received only the text to check and a checklist (verbatim anchor and locator, number, unit, replicate unit and species, over-statement; three re-run negative searches; per cited PMID a grep of the snapshot). Model and effort are read back per delegate in `TOKENS.tsv` (every turn of every delegate ran sonnet-5-5 at effort high).

**The verifier on each A' and A'q text was not requested** in the question file (it asks for a verifier for B). SCI added it, ADV approved it, so that source errors are counted on both sides. Who counted what: the delegate verifiers produced the counts; SCI copied their own totals into this README below and did not re-check them; judging is IT's.

**A'q.** The first oxcarbazepine A' run received the question table (SCI's reading of "same reading exclusions"). ADV ruled on 2026-11-29 that A' must not receive it, so oxcarbazepine A' was rerun without it and the question-aware text is kept, unedited, as `Aq_*` ("A'q, question-aware, not the design arm"), judged only if IT asks.

## Cases delivered

| Case | Role | Arms present | Folder |
|---|---|---|---|
| oxcarbazepine | negative control | B, A', A'q (each producer plus verifier) | `oxcarbazepine/` |
| nicotinamide riboside | fifth case (seeded draw) | B, A' (each producer plus verifier) | `nicotinamide_riboside/` |
| lithium | reference (higher preclinical maturity) | B, A' (each producer plus verifier) | `lithium/` |
| ethosuximide | reference | B (producer plus verifier; A' not run for this case by design) | `ethosuximide/` |
| perampanel | reference | B (producer plus verifier; A' not run for this case by design) | `perampanel/` |

Delegates' own counts as reported to me (not checked by me, not judged): oxcarbazepine B verifier, 35 items, three hard errors, one unsupported addition, two attribution slips, five narrowed readings; oxcarbazepine A'q verifier, 46 items, 21 confirmed, 17 narrower, 6 errors, 2 unverifiable; oxcarbazepine A' verifier, 35 items, 5 errors, 8 confirmed-narrower, 1 unverifiable; nicotinamide riboside B verifier, 41 items, 25 confirmed, 11 narrower, 4 source errors, 1 unverifiable; nicotinamide riboside A' verifier, 42 items, 27 confirmed, 13 narrower, 1 error, 1 unverifiable. lithium B verifier, 40 items, 26 confirmed, 12 narrower, 2 errors (side arguments), 0 unverifiable, all seven sources presented as new already held in the snapshot; lithium A' verifier, 50 items, 36 confirmed, 12 narrower, 0 errors, 2 unverifiable, items presented as new already in the snapshot except one source opened and not used. ethosuximide B verifier, 40 items, 22 confirmed, 11 narrower, 4 errors, 3 unverifiable (one item the dossier calls new was already held); perampanel B verifier, 38 items, 28 confirmed, 4 narrower, 5 error rows (4 distinct errors), 1 unverifiable. Deviations reported by producers: the perampanel B producer used 3 tool calls over the cap of 45 (three wording edits) and displayed 16 PubMed records against the 12-source cap (6 used); the ethosuximide and perampanel producers read the Taniguchi and label passages through a summarising fetch tool. One A' producer reported exceeding the 12-source limit if every abstract displayed during triage is counted (8 opened and used). No refusal or safeguard stop in any producer or verifier.

## Totals at delivery of all five cases

| Case | Output tokens | Cache-read tokens |
|---|---|---|
| oxcarbazepine | 275,580 | 12,247,202 |
| nicotinamide_riboside | 160,935 | 8,707,720 |
| lithium | 158,529 | 8,765,111 |
| ethosuximide | 80,286 | 5,012,931 |
| perampanel | 76,297 | 3,620,244 |
| **All 18 delegate runs** | **751,627** | **38,353,208** |

The coordinator's own tokens are not included. Budget set by ADV: 0.75 to 1.0 million output and 55 to 85 million cache read for the whole test; the total is inside it. Arm B (producer plus verifier) and arm A' are tabulated per run in each case's `TOKENS.tsv`.
