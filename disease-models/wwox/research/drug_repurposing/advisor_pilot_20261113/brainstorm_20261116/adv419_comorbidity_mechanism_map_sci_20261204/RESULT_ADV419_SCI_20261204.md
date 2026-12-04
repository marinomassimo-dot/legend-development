# RESULT ADV-419: comorbidity mechanism map (vision, sleep, feeding and growth) (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class and published aggregates only; no individual-level record; no dose, regimen or exposure of any drug in this folder. Codex dossiers not opened, SCI_CODEX not contacted, no mandate bound or touched, no outside contact, no spend, no full text requested from the operator. Order: `assignments/ADV-419.md` (main fd534ad01). Method was mine; no external report is involved.

Cost (`session_model_census.py --json --dir <own project folder>`, this window, before the closing message): 49 turns, model claude-sonnet-5-5, peak context 169,271 tokens, cache read 4,666,008, output 54,712. One delegate (legend-delegate, sonnet, effort medium, one blind reader): 72,041 tokens, 4 tool uses, about 194 s.

Files: `PREDICTIONS_ADV419_FIXED_BEFORE_SEARCH.md`, `MAP_ADV419.md` (the map, final), `SOURCE_LINES_ADV419.md` (28 verbatim source blocks), `DELEGATE_BRIEF_ADV419.md`, `DELEGATE_BLIND_ADV419_AS_DELIVERED.md` (reader's report as delivered), and `MAP_ADV419_AS_GIVEN_TO_READER.md` with `SOURCE_LINES_ADV419_AS_GIVEN_TO_READER.md` (what the reader saw).

## Decision first

1. **No consolidated comorbidity map existed** (duplicate check by content, map section 0). Pieces are scattered across the retina and optic dossiers, the hypothalamus and brainstem audits, the metabolic dossiers and the sleep ledger lead. So the map was built.
2. **The assignment's premise is partly wrong.** Sleep is not empty in the held material: a suggestive human locus (Korean community cohorts, adults not stated, intronic variants, p = 1.11e-7 and 2.05e-7, not genome-wide significant by the authors' own limitation) and two Drosophila datasets (a hypomorph with shorter daytime and longer night sleep; a knockdown with raised sleep pressure) are held (DL-MECH-013, two dossiers). The two fly datasets differ in direction of the sleep-episode length and are not reconciled. What is empty: any vertebrate sleep datum, any sleep outcome in a child, any sleep measure in the held cohort tables. Prediction P2 was refuted for this reason.
3. **Vision has the richest model-system material and the least tissue-specific causal data.** Five model-system tissue data points (retina localisation in rat and mouse; optic nerve atrophy with severe hypomyelination in the systemic Wwox-null mouse; optic tract expression; rat retinal mRNA after immune injury; diabetic mouse photoreceptors, opposite direction). No retina-, ganglion-cell- or oligodendrocyte-restricted knockout was found, so a direct retinal or optic nerve role (E1) cannot be separated from myelin change (E3) in the systemic null, where hypomyelination and optic nerve atrophy occur together.
4. **Feeding and growth: systemic null data plus two tissue-restricted manipulations, none a feeding or brainstem datum.** Neuron-restricted restoration normalises glucose, growth, fertility and bone in one mouse paper (one lab, P0 dosing, partial transduction); a muscle-specific deletion moves glucose the opposite way. Seizure or feeding as intermediaries were not tested, so a direct role cannot be separated from a secondary one. Hypothalamus and brainstem WWOX expression exists in rat and mouse papers; "never assayed" is true of the gene-therapy paper only. No growth-hormone or feeding-behaviour study of a Wwox mutant was found.
5. **No domain is separated by one measurement.** The cheapest candidates sit on tissue or animals a brief probably already collects (inference, feasibility UNCONFIRMED, the brief details were not part of the sources): optic nerve EM and VEP latency with the myelin brief for vision; hypothalamus and brainstem staining, weight and glucose with the pup cohort for growth and feeding. Sleep has no such candidate.

## Predictions against outcomes

P1 holds (5 against at least 2); P2 refuted; P3 holds (0); P4 partly refuted; P5 partly holds (vision with myelin and growth with pup cohort rest on assumptions about the briefs; sleep shares nothing certain); P6 holds. Table with counts and loci: map section 1.

## Validation rule (research decisions only; map section 5)

Decision: whether a comorbidity measurement is added to an existing brief or a portfolio row is opened for one domain. Minimum useful result: one measurement per domain on existing tissue or animals that separates E1 from E3 or E4. GO: add it as a labelled extra endpoint (investigated only unless it discriminates), feasibility UNCONFIRMED. NO-GO: no row is opened; the map stays a held lead and sleep stays DL-MECH-013. Inconclusive: recorded as investigated only, never read as support.

## Blind reader (one sonnet delegate, medium; report as delivered)

73 statements checked against the cited lines only: MATCH 56, MISMATCH 0, CANNOT 17. What the CANNOT items changed (all applied to the final map; the reader's version is kept):
- six source blocks lacked lines the map used (fly n, activity monitor and light-dark cycle, mean sleep-episode duration, the glucose panel details, the rat genotypes, the clock-driver period): the lines exist in the held dossiers and were added as source blocks (S14, S18, S20, S27, S28); the clock-driver result (period lengthened in one fly line) also corrected the map's "circadian arm empty" wording;
- wording overreach corrected: "no child cohort reports sleep" became "no sleep outcome in the held cohort tables and abstracts"; "adults" removed for the Korean cohorts; "species" and cell-type claims for the rat expression datum softened;
- absence sentences rewritten as "not found after" with query terms, with the oligodendrocyte, swallow and lde-retina gaps named as not searched;
- five separation questions re-worded because they would not separate as first written: vision E1 against E3 in the systemic null (reduced ganglion-cell response follows either); feeding E2 "matched seizure state" (the treated mice stop seizing, so the design is unsolved); sleep E2 (seizure-free nights are few, medication constant); feeding E3 (a correlation can reflect global severity); the feeding counterexample (glucose was reported normalised in the neuron-restricted arm);
- P4 and P5 verdict cells corrected.
Unverifiable by the reader and stated in the map's limits: PubMed record counts and the "fixed before the queries" claim.

## Absence sentences (query, corpus, date; full text in the map)

Not found after the queries listed in the map, PubMed, 2026-12-04, plus grep of the held folders named in map section 0: a retina or optic nerve cell-type-specific Wwox knockout phenotype; a pattern ERG or VEP in a Wwox animal; any vertebrate Wwox sleep study; a WWOX growth-hormone or IGF1 study; a hypothalamic Wwox manipulation; a food-intake measurement in a Wwox mutant. The swallow, bulbar and oligodendrocyte-lineage terms were not queried.

## Limits

Abstract-level for most model-system rows; the Korean cohort and the fly datasets are not WWOX-DEE; clinical counts are carried from ADV-413 and not recounted; the search is one day's PubMed and held-folder grep, not a systematic review; papers read beyond abstract level were read only through existing held dossiers; no reading receipt is claimed for any paper in this act. No shared file was edited: the roadmap, portfolio and registries are unchanged, so any dated line there (RP-049, RP-031) is left to the owner of those files.
