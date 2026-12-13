# ADV-620 — Do the survivors differ in genotype class? A bounded per-family check of the survivor-selection hypothesis

**Window:** SCI, bounded, started by ADV (operator order: the science team must not sit idle). **Date:** 2026-12-13.
**Branch:** `task/sci-adv620`. Public sources only. The unit is the independent family; ages and survival are stored only as a per-family flag (Y/N/U) plus the report year, never as an individual value. Nothing here is medical advice; no drug, dose, regimen or concentration appears. Labels: **[WWOX datum]**, **[other model]**, **[hypothesis]**.

---

## 0 · Prediction and decision rule — FIXED 2026-12-13 BEFORE any age or survival value was read

*(Committed on its own. Disclosure of what had been seen first: ADV-616 result and family table (42), ADV-617 and ADV-618 results (context), ADV-619 result and enlarged table (its section 5 says 2 of the 30 new families carry a flag, 28 are U; it quotes second-hand that "at least one missense allele" raises 5-year survival from below 50% to above 75%), and the RP-015 / RP-061 portfolio text (adult homozygous missense cases exist in both the WW region and the SDR core; Q230P alone spans early death and survival to 23 years; report age is censored). I had NOT opened any age, death or follow-up column of any source for this window, and had not counted any flag by class.)*

**Hypothesis under test [hypothesis, from two independent opinions].** Null/null families die earlier, so among families whose affected member was alive and aged ≥5 y at the last report, residual-protein classes are over-represented relative to their share among all resolved biallelic families.

**Family set.** ADV-616 set A (F01-F42), the 30 resolved non-LoF families of ADV-616 set B (hand-counted, ±2), and the ADV-619 additions (14 new LoF/LoF, 16 non-LoF counted; merged rows are not counted twice). Merge rule of ADV-619 unchanged. Where set B and the ADV-619 non-LoF rows overlap, the ADV-619 `merged_into` markers decide; the final family count is stated.

**Survivor flag (as in ADV-619 §0).** `Y` = the source states ≥1 affected member alive at the last report and aged ≥5 y. `N` = all affected members died, or are described as <5 y. `U` = unknown or not stated. If the source gives death at ≥5 y for all affected members, that is `N` only if no member is stated alive ≥5 y at report; a family with one affected member dead young and another alive ≥5 y is `Y`. Next to the flag: **report year** (publication year; and the year of last follow-up if the source states it). Only a flag is stored; no age value enters any file.

**Genotype classes, assigned in this order (first match wins).**
1. **C — residual-protein (any missense or in-frame allele):** ≥1 allele missense, in-frame deletion/duplication (DEL_IF, DUP_IF), or another non-null allele (including a non-canonical/deep-intronic allele and a start-loss with a missense second allele, stated by name).
2. **B — LoF/LoF with ≥1 splice or last-exon stop** (and no class-C allele): ≥1 canonical ±1/±2 splice allele, or ≥1 nonsense allele in exon 9 (last exon).
3. **A — null/null:** both alleles null = nonsense in exons 1-8 (p.Trp335* at the 50-nt edge counted null), frameshift, out-of-frame or multi-exon/whole-gene deletion or duplication, start-loss.
"Non-null" = B + C pooled; "residual-protein classes" of the hypothesis = the same pooled set.

**Rule for the verdict (family counts always beside every share).** Let `known` = Y + N. Survivor share of a class = Y / known in that class.
- **Stop rule:** if fewer than **25** families have a known flag in total, say so and stop; no class table is presented as a result.
- **SUPPORTED** only if (i) the A class has ≥**10** known-flag families, AND (ii) the non-null pooled class has ≥5 known-flag families, AND (iii) the non-null survivor share ≥ **2 ×** the A survivor share (if the A share is 0, (iii) holds when the non-null share is >0).
- **NOT SUPPORTED** if (i) and (ii) hold and the non-null share is <1.2 × the A share (including lower).
- **INDETERMINATE** otherwise (A has <10 known; non-null has <5 known; or the ratio is between 1.2 and 2).
- Beside the rule: Wilson 95% intervals, two-sided Fisher exact p as an index only (no claim of significance on small cells), the exact U share overall and per class, and B and C reported separately as well as pooled.
- **Sensitivity (reported, not substituted):** (a) drop the families flagged `merge_candidate`; (b) drop sources published before 2015 (follow-up length differs) ; (c) move deep-intronic/other non-canonical alleles out of C; (d) count a family `Y` only if the source states age ≥5 y explicitly (not inferred from a later report).
- **Ascertainment direction, stated before data:** reports of older patients are typically milder AND selected for being reportable (a survivor is worth a case report; a dead neonate may be a fetal or post-mortem diagnosis in a different report), so Y is over-represented among reported families overall; U is probably not random with respect to class (series that give ages tend to be clinical series, which are richer in survivors; diagnostic-lab series that omit phenotype are rich in deletions). A positive result therefore cannot separate "null/null die earlier" from "non-null survivors are reported more often"; the rival is named in the file.

**Predictions (point, range).**
1. Total known-flag families (Y+N): about 40 (range 20-60). Probability that fewer than 25 are known (stop rule): about 25%.
2. A class has ≥10 known families: about 65%.
3. Survivor share among known: A about 35%, non-null about 60%; the ratio point estimate about 1.7 (range 1.0-3.0).
4. Verdict probabilities: SUPPORTED about 25%, INDETERMINATE about 45%, NOT SUPPORTED about 30% (reason: known deletions and truncating alleles with survival past 5 y exist, e.g. an out-of-frame deletion lineage and a frameshift/deletion compound with a patient aged ≥5 y in the held tables; and U share among new families is 28 of 30).
5. U share overall: about 55%.

**What each outcome changes.** SUPPORTED → for older children and adults the relevant denominator is the residual-protein one (splice, in-frame, missense) and a rescue strategy would first apply there; the stop-codon and splice denominators of ADV-616/617/619 remain the denominators for infants. NOT SUPPORTED or INDETERMINATE → ADV-616/617/619 denominators stand unchanged.

---

*Everything below was written after the tabulation.*
