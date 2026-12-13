# ADV-617 — Splice alleles among WWOX biallelic loss-of-function families: transcript consequence and rescue routes

**Window:** SCI, bounded, started by ADV (operator order: the science team must not sit idle). **Date:** 2026-12-13.
**Branch:** `sci_adv617_20261213`. Sibling of ADV-616 (`ADV-616_result.md`, `ADV-616_families.tsv`). Public sources only. The unit is the independent family; no individual-level data of any real person. Nothing here is medical advice; no drug, dose, regimen or concentration appears anywhere in this file.

---

## 0 · Prediction and decision rule — FIXED 2026-12-13 BEFORE any new data were looked up

*(Committed on its own, ahead of any lookup. Disclosure of what had been seen before writing this section: (a) `ADV-616_families.tsv`, from which the splice rows were hand-listed — 8 distinct canonical-splice alleles in 13 of the 42 families; (b) the repository's earlier splice work, read as the duplicate check: `analysis/splice_allele_rna_evidence_20260922.md` (exon-phase table, 3 measured splice alleles), `analysis/exon9_cryptic_acceptor_test_20260922.md` (reference-genotype acceptor, cryptic +8), `research/commit_candidates/CC-20260922-EXON7-NATURAL-EXPERIMENT-01.md` (exon-7 in-frame skip judged non-functional on structural grounds). Those files set several of the predictions below by arithmetic; the predictions are therefore not blind to them. What had NOT been done: no new database lookup, no sequence fetch, no splice-predictor run, no PubMed search for this window, no reading of any splice paper for this window.)*

**Definitions fixed in advance.**
- *Splice family:* an independent family in the ADV-616 set A (42) with ≥1 canonical ±1/±2 splice allele (alleles at ±1/±2 plus the two small deletions that remove a canonical site). Count rule of ADV-616 unchanged (siblings merged; patient reuse merged).
- *Resolved consequence:* the allele has an assigned transcript-level outcome, either **measured** (RNA readout in a source) or **predicted** from the NM_016373.4 exon table by a named rule. The evidence tier is always stated beside it; a prediction is never written in the indicative.
- *Routes:* **R-site** = restore the canonical site (a change at DNA level, or a base-level RNA fix): not a splice-modulating route in the strict sense, listed for completeness. **R-skip-frame** = force co-skipping of one or more neighbouring exons so the reading frame is restored (RNA-level, in principle). **R-cryptic** = steer use of a different, in-frame cryptic site. **Neither** = no route in principle.
- *Plausible in principle* (the gate for counting a family as reached by an RNA-level route): the route is mechanistically possible AND the product keeps the reading frame AND retains both WW domains, the catalytic triad (S281/Y293/K297) and the 388-407 region AND does not delete an exon whose in-frame loss is already carried by a published pathogenic in-frame allele in the ADV-616 table (exon 6-8 deletion/duplication, exon 7 deletion). This is a screen on plausibility, never a prediction of function.

**Predictions (point, with range).**
1. Splice families: 13 of 42 (31%) in 8 distinct alleles. Fewer than ~8 independent families with a resolved consequence would trigger the thin-denominator stop. (Predicted: not triggered; every one of the 13 gets a *predicted* consequence.)
2. Default consequence by exon arithmetic: exon skip, frameshift, for the alleles flanking exons 2, 3, 4, 5, 6 (9 families); exon skip, in-frame, for c.606-1G>A (exon 7, 3 families); no exon skip defined for the exon-1 donor allele (1 family; cryptic donor or retained intron 1 expected, translation initiation intact only if the ATG exon is kept).
3. **Measured** transcript data: at most 5 of the 13 families (c.172+1G>C ×2, c.516+1G>A, c.517-2A>G ×2), all at minigene or abstract depth except one; the others predicted only.
4. Reach by route, as a share of the 42: **R-site 13/42 (31%) in principle for the single-base alleles, not by an oligonucleotide, which cannot rebuild an invariant dinucleotide**; **RNA-level routes that clear the plausibility gate: 0-3 families (0-7%)**, most likely 0; the in-frame co-skip arithmetic exists for several alleles but each pairing deletes a WW domain or ≥ a fifth of the SDR domain, or reproduces a deletion carried by published pathogenic alleles.
5. The reference genotype class of this public edition (canonical acceptor of the terminal exon 9, plus a destabilising missense, N/M) carries an allele **not present in any of the 42** and of a different splice class (terminal exon; cryptic +8 predicted in-frame by the repository's earlier work, unmeasured). It is **not** reached by the numerical result of this window (0 of 42 families share its allele); its only conceivable RNA-level route is R-cryptic, conditional on an unmeasured prediction.
6. Ascertainment: direction upward for the splice share (exome and gene-panel pipelines detect ±1/±2 changes cheaply; recurrent alleles in Gulf and founder populations; canonical splice alleles are counted as LoF by rule without RNA proof, although for an in-frame outcome like exon 7 that label is unproven); direction downward for splice alleles outside ±1/±2 (deep-intronic, +3 to +6, branch-point) which are excluded by the definition.

**Decision rule (applies to the splice families reached by an RNA-level route that clears the plausibility gate, family count beside every line).**
- **Reopen** splice-modulating strategies on a numeric basis if ≥6 independent families (≥14% of 42) clear the gate, in ≥2 distinct alleles, not all in one founder lineage. The first realistic target is then the allele with the most families that clears it.
- **Keep deferred** if ≤2 families clear the gate (or no allele does). In that case the numeric result is a negative for RNA-level routes, and the only splice-related route left is R-site (DNA-level), reported separately and not counted as splice-modulating.
- **Indeterminate** in between (3-5 families): name the one measurement that would settle it.
- **Thin denominator:** <~8 splice families with a resolved consequence (measured or rule-predicted, tier stated) → say so and stop; if resolved *measured* is <8 but predicted ≥8, continue and report the result as prediction-tier throughout.
- A reference-genotype statement is always separate from the family counts: it is a class statement, never a share.

---
