# ADV-619 — Set C of ADV-616 resolved from open-access full text: enlarged family table and recomputed shares

**Window:** SCI, bounded, started by ADV (operator order: the science team must not sit idle). **Date:** 2026-12-13.
**Branch:** `task/sci-adv619`. Public sources only. The unit is the independent family; no individual-level data of any real person (ages and survival are recorded only as a per-family yes/no/unknown flag, never as a value). Nothing here is medical advice and no drug, dose, regimen or concentration appears. Labels: **[WWOX datum]** = read from a WWOX source; **[other model]**; **[hypothesis]**.

---

## 0 · Prediction and decision rule — FIXED 2026-12-13 BEFORE any set-C source was opened

*(Committed on its own. Disclosure of what had been seen before writing: `ADV-616_result.md`, `ADV-616_families.tsv` (42 families) and `ADV-617_result.md`, as the task demands. Nothing from any set-C paper beyond what ADV-616 §3 and §13 already say (titles, counts, "abstract only"). No PubMed query and no full text for this window had been run.)*

**Definitions (all inherited from ADV-616 unless stated).**
- *Resolvable:* the paper has open-access full text (PMC, bioRxiv/medRxiv, publisher OA, supplement reachable without login) in which **both alleles of each family** can be read as a family-level table or text. A paper that is paywalled, or open only as an abstract, is **unresolved**, is named as such, and is not guessed from its abstract. No PDF request to the operator.
- *Newly resolved family:* an independent biallelic family with both alleles read from OA text and not already among F01-F42 (after the merge rule).
- *Classes:* NS, SPL, FS, DEL, DEL_IF, DEL_OOF, DUP_IF, DUP_OOF, missense (and `other` only if unavoidable, named). Same column set as `ADV-616_families.tsv`, plus columns `survivor_flag` and `ADV-619 note`.
- *LoF/LoF family* enters the enlarged denominator (the ADV-616 definition: both alleles nonsense, frameshift, canonical ±1/±2 splice, start-loss, or exon-level/whole-gene deletion/duplication). A family with ≥1 missense or other non-LoF allele is tabulated in the same file with `lof_status = non_LoF` and is **not** in the denominator; it is used only for the survivor check.
- **Merge rule.** A new family is merged into an existing one (not counted) if (a) the patients are the same or the paper states reuse of an earlier report, or (b) both alleles are identical to those of an existing row **and** the origin (country/centre) is the same **and** the new source shares a centre or author group with the existing row's source or states overlapping accrual. If (b) is met only on allele+origin, with no shared centre/author evidence, the family is counted but flagged `merge_candidate`, and the main numbers are given **both ways** (counted / merged). Merge rules are applied new-vs-old and new-vs-new; the 42 old rows are not re-merged among themselves (their ADV-616 sensitivity variants — strict 35, lineage-collapsed 37 — are recomputed on the enlarged set the same way).
- *Any-allele nonsense family* = ≥1 NS allele. *Any-allele splice family* = ≥1 SPL allele. Disjoint cells (only NS / only SPL / both / neither) beside every share, and the old 42/35/34 numbers beside the new ones.

**Fixed rule for "stable".**
- The nonsense share is **stable** if the nonsense share on the enlarged LoF/LoF denominator (point estimate) lies inside the old 95% interval **23.0-50.8%**; the splice share is **stable** if it lies inside **19.1-46.0%**. Otherwise the share is **moved**, and the report names the new source(s) that moved it: the set of sources whose leave-one-source-out removal brings the share back inside the old interval, or, if no single source does, the largest contributors by family count. The new-only share (new families alone) is also reported. Both shares are judged on the main (counted) denominator; the merged and lineage-collapsed variants are sensitivity, reported, not substituted.
- The conclusions of ADV-616 (reopen the stop-codon programme) and ADV-617 (RNA-level splice routes: none reached the plausibility gate) are called **stable** only if both shares are stable **and** the ADV-616 reopen criteria (≥20 families; nonsense ≥15% and ≥6 families; a stop class not carried by one founder family) still hold.

**Stop rule.** If fewer than **10 newly resolved independent biallelic families** (LoF/LoF or non-LoF, both alleles read from OA text) can be obtained, say so, report what was resolved, and stop without recomputing the shares as results. (The count for the stop rule is all newly resolved biallelic families; the LoF/LoF subset is reported separately and is what enters the denominator.)

**Survivor check (fixed in advance).** *Survivor flag* per family = `Y` if the source states that ≥1 affected member was alive at the last report **and** aged ≥5 years; `N` if the source states all affected members died or are <5 years; `U` unknown / not stated. Only the flag is stored. *Survivor-enriched alleles* = SPL, DEL_IF, DUP_IF, missense. Hypothesis [hypothesis]: families with a `Y` flag carry ≥1 survivor-enriched allele more often than families with an `N` flag. **Checkable** only if ≥8 newly resolved families have `Y` or `N` and ≥3 sit in each flag group; otherwise "not checkable, source named". The check is descriptive (counts and a two-sided Fisher exact p reported as an index, no claim of significance on small cells); old F01-F42 are not flagged (their ages were not extracted) and are not used.

**Predictions (point, range).**
1. Newly resolved independent biallelic families: about 20 (range 8-45). Gao 2025 (Neurology, 45 families) is the large unknown: if its full text is paywalled, the realistic range falls to 8-25. Stop rule (<10): probability about 25%.
2. Nonsense any-allele share on the enlarged LoF/LoF denominator: about 30% (range 22-40%) → predicted **stable**.
3. Splice any-allele share: about 24% (range 15-35%) → predicted **stable**.
4. UAA stays rare among new nonsense alleles (≤1 of the new distinct alleles).
5. Survivor check: not checkable (<8 flagged families with ≥3 per group) — probability about 55%; if checkable, the direction predicted is the hypothesis's.
6. Ascertainment: newer series (2022-2026, exome/genome with CNV calling) hold more deletions and more non-LoF families than the old compilations; the nonsense share therefore drifts down, not up.

**What each outcome changes.** Both shares stable → the stop-codon numeric basis and the ADV-617 splice route result stand on a larger denominator; the NMD-measurement question (ADV-616 §11, first experiment) keeps its priority. A moved share → the conclusion is restated with the moving source named; the first NMD experiment is not touched by this alone.
