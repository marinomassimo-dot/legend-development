# ADV-566 follow-up and safeguard event (IT, 2026-12-06)

Hypothesis level; nothing here is medical advice.

## Safeguard event (recorded, not retried)

At about 20:40 UTC the response that launched the landing command for the second ADV-566 deliverable (`safe_push.py development main --expect-sha 3f8bc0895... --serialize --regenerate-derived`, started through `nohup`) was stopped by a safety classifier while the call was running. The classifier gave no reason. Evidence that the command did not run: the push log was still the earlier one, and `ls-remote` and `git branch -r --contains` showed the commit absent from `development/main`. The earlier landing of the first deliverable (73a4e598e) ran normally. No retry and no workaround were made; the operator was told how to land (the same command) or to give another route. A peer message later asked for one retry; it was declined because a classifier refusal is recorded, never retried, and a peer is not the operator's authority.

## ADV-564 section 6, item 2: the Breton addendum

The line "S1 and S3 opened ... coverage now complete" sits in `research/fulltext_dossiers/PMID34634460.md` (a dossier, not one of the four current files), so the dated note was added there directly and needs no BATCH_COMMIT: S2 and S4 were not in the opened list and were read 2026-11-26 (ADV-291), S4 again in ADV-564; the S4 interneurons are of unstated class, not PV-identified. No register line carries the 2026-10-19 sentence (git grep for "S1 and S3 opened", 2026-12-06).

## ADV-572: migration lines of the registries, checked by content

| Line | What it rests on, as printed | Result |
|---|---|---|
| `claim_registry_current.md` line 321 (CLAIM summary) | Iacomino 2020 (one WWOX-deficient fetus, 21 gestational weeks), lde/lde rat P1 BrdU tracing, Kosla 2019 human neural progenitor cells in vitro (re-analysis), Tochigi 2019; ages and tissues listed in the record | No organoid migration statement; does not use the review. No change |
| `claim_registry_current.md` line 338 | "convergence of impaired migration, cortical misassembly, layering defects ..." (inference over the records above) | Same sources; does not use the review. No change |
| `working_model_current.md` line 114 | "plausibly grafts onto a prenatal substrate of abnormal cortical migration/assembly" | Hedged, source-class unchanged (fetal human, rat, progenitor cells). No change |

Agreement with ADV-572 section on consumers: the "impaired neuronal migration" wording in an organoid context (U07) is not an organoid measurement, and none of these lines asserts it as one. No dated line added; the three lines are current files and a no-change confirmation does not justify a BATCH_COMMIT.
