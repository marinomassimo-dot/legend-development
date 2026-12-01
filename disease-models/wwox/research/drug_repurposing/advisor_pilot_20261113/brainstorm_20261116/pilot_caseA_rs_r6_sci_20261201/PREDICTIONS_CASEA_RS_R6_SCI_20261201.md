# Pilot case A (RS-R6): predictions fixed BEFORE any new query or computation

Date and window: 2026-12-01 (UTC), SCI session 9d2348f4, assignment ADV-357. Public edition, WWOX-DEE reference genotype class. Hypotheses; nothing here is medical advice; no dose, regimen or exposure figure of any drug anywhere in this folder.

## What was read before these predictions (disclosed, so the reader can judge the prior)
The row RS-R6 of the open-questions map (pinned commit 66d9f0271) and its own pointers: `rs_r6_it30_20261106/README.md` and `evidence_rs_r6.tsv` and `hypotheses.md`, `deepening_he_20261116/rsr6_public_data/RSR6_RESULT.md`, the row of IT56-Q09, the downstream rescue census of 2026-09-21. No new query, download or computation had been run when this file was written. The ADV-356 package and the MDT_15 report were not opened.

## One-sentence question
Is there any perturbation of another gene or pathway that suppresses a phenotype caused by loss or reduction of Wwox in a fly, zebrafish, mouse, organoid or cell system, and if the public record shows none, is that because none exists in the contexts tested or because the contexts that could show one were never run?

## Hit definition (adopted unchanged from HE, 2026-11-17, so results are comparable)
A hit is a perturbation of another gene or pathway (genetic or pharmacological) that suppresses a phenotype caused by loss or reduction of Wwox in an animal, organoid or cell system, with a within-experiment comparison against the Wwox-deficient state. Restoring Wwox itself is excluded. Wwox acting as the modifier of another gene's phenotype is excluded (wrong direction). The comparator I add for specificity: a Wwox-intact arm receiving the same perturbation; a hit without it is labelled `NON-SPECIFIC OR UNTESTED`.

## Two explanations
- **E1, untested context (a capability and case limit).** No suppressor has been found because the models in which one could be scored were not screened: fly loss of Wwox alone has no phenotype, mouse genotypes in MGI are single-marker, ORCS and HAP1 screens never used a Wwox-deficient background with a scoreable phenotype. Absence is absence of testing.
- **E2, real scarcity in tested contexts.** Where a Wwox-deficient phenotype and a genetic or pharmacological perturbation do coexist, the modifiers found are partial, single-laboratory and not specific to Wwox loss, so a clean single-gene suppressor may not exist because the phenotype is pleiotropic and downstream of a scaffold with many partners.

## Predicted observables and what each would favour
1. **Fresh PubMed strings (dated, run once, Wwox or WWOX with suppress*, rescue*, epistasis, double mutant, double knockout, modifier, genetic interaction, in the four model classes).** Prediction: 0 records since 2026-11-17 meeting the hit definition (probability 80 percent); at most 1 new candidate (15 percent); 2 or more (5 percent). Zero favours neither explanation alone; it fixes the state of the public record.
2. **Search of held full texts and supplements with synonyms (suppress, rescue, epistasis, double mutant, cross, modifier, enhancer-suppressor, synthetic viable), opened at primary level.** Prediction: no paper beyond the nine measured-modifier rows M01 to M09 of `evidence_rs_r6.tsv` meets the definition (75 percent). A new row would favour E1 (a suppressor was in held text but not tabulated).
3. **The one place where phenotype and genetics coincide: Lucas-Clarke 2026 (PMID 42909904, Wwox knockdown with amyloid-beta 42, fly, Ldh knockdown, startle locomotion).** The discriminating observable is the comparator set of the rescue panel (Ldh reduction alone, amyloid-beta 42 alone, Wwox knockdown alone, replicate unit and n per arm). Prediction: the rescue panel lacks at least one of the Wwox-intact or Ldh-alone comparators, or the rescue is not larger than in the comparator (60 percent), so the hit is `NON-SPECIFIC OR UNTESTED`; fully specific with all comparators (25 percent); full text not readable at this depth (15 percent). Specific favours E1 (the only well-formed test yielded a suppressor); non-specific or untested favours E2 and also exposes that "tested" is itself thin.
4. **Open screen resources by plain request (one request per route, generic client name; a 403 or challenge page is a result and is not retried).** Prediction: no screen in a Wwox-deficient background is listed (85 percent); the ORCS blocker named in the row (rows not extracted) is already resolved by HE's file of 2026-11-17, which holds 1,409 WWOX rows with 16 flagged hits, all hits of other phenotypes.

## One strong counterexample (what would overturn the expected negative)
A held or open primary full text in which loss or knockdown, or overexpression, of a second gene restores a neural, developmental or survival phenotype of a Wwox-null, hypomorph or morphant animal or organoid, with the Wwox-intact comparator arm present and a within-experiment statistic. One such paper, opened at primary level, changes the state from "no suppressor in curated or screened data" to "a suppressor exists and the curated resources lag".

## Diagnosis predicted if nothing emerges
Capability plus case, not absence of opportunity: public data cannot answer RS-R6 because no resource scores a Wwox-deficient phenotype against a perturbation library; the open item then moves from "extract more rows" to "which already held measurement could supply a phenotype-by-perturbation comparison", named from existing rows.

## Stop rule for this increment
One bounded increment (this one). A second only if it changed a decision or state of knowledge, established a reasoned negative, or named one concrete discriminating step. At most one delegate (legend-delegate, sonnet, effort stated in the dispatch, no dose line). Safety-classifier stops in this window: recorded in the result header, never retried or reworded.
