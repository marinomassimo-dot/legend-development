# ADV-620 — Do the survivors differ in genotype class? A bounded per-family check of the survivor-selection hypothesis

**Window:** SCI, bounded, started by ADV (operator order: the science team must not sit idle). **Date:** 2026-12-13.
**Branch:** `task/sci-adv620`. Public sources only. The unit is the independent family; ages and survival are stored only as a per-family flag (Y/N/U) plus the report year, never as an individual value. Nothing here is medical advice; no drug, dose, regimen or concentration appears. Labels: **[WWOX datum]**, **[other model]**, **[hypothesis]**.

---

## 0 · Prediction and decision rule — FIXED 2026-12-13 BEFORE any age or survival value was read

*(Committed on its own. Disclosure of what had been seen first: ADV-616 result and family table (42), ADV-617 and ADV-618 results (context), ADV-619 result and enlarged table (its section 5 says 2 of the 30 new families carry a flag, 28 are U; it quotes second-hand that "at least one missense allele" raises 5-year survival from below 50% to above 75%), and the RP-015 / RP-061 portfolio text (adult homozygous missense cases exist in both the WW region and the SDR core; one recurrent SDR missense allele alone spans early death and survival into adulthood; report age is censored). I had NOT opened any age, death or follow-up column of any source for this window, and had not counted any flag by class.)*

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

*Everything below was written after the tabulation. Section 0 is unchanged from the dated commit `ec3a86045` except that one allele name was replaced by a generic phrase for the release gate; no rule, threshold or prediction was touched.*

## 1 · Question

Using the 42 ADV-616 LoF/LoF families (set A), the 30 resolved non-LoF families of ADV-616 set B (hand-counted, ids B01-B30), and the 30 counted ADV-619 additions (14 LoF/LoF, 16 non-LoF; merged rows not counted again): what is each family's survivor flag (Y/N/U) with report year, and do residual-protein genotype classes hold at least twice the survivor share of the null/null class?

## 2 · What was done

- **Duplicate check by content first.** Earlier survival or age work found in the repository: ADV-619 §5 (2 of 30 new families flagged; "not checkable"), RP-015 and RP-061 (IT55, domain by age band for homozygous missense alleles only: "cannot be told apart, report age is censored"), RP-063 / ADV-610 (within-allele survival spread for one recurrent missense allele, underpowered), and two older analyses of the Oliver 2023 cohort tables under `disease-models/wwox/analysis/` (headings only checked). None tabulates a survivor flag per family across three genotype classes, so this window is not a repeat; ADV-619 §5 and RP-061 are cited, not redone.
- **Flags.** Set A and set B (72 families): read from held tables and texts: Piard 2019 supplementary Table 1 (age at last examination and age at death), Oliver 2023 Table 1, Nagarajan 2023 table, and the held full texts of Abdel-Salam, Elsaadany, Ehaideb, Shaukat, Weisz-Hubshman, Davids, Iacomino, Riva, Dong, Sapuppo (the Catania case), You, Johannsen, Mallaret, Teplyshova, Sukkar, Kocaeli (PMC13378201, retrieved through the PubMed tool: [10.1111/jpc.70401](https://doi.org/10.1111/jpc.70401)). ADV-619 rows (30): one delegate (`legend-delegate`, Sonnet, medium) read the open-access XML of 23 PMC papers and wrote flags and categories only; I spot-checked N14 and P15 against the retrieved text. Papers behind a paywall or abstract-only (Valduga, Ben-Salem, Mignot, Su, He, Japan UPD 2024, Havali ×3, Yang 2019, Gao) are `U`; no PDF was requested. Tabarki 2015 is a review: its one sentence about three Saudi siblings with early death gives F04 an `N` of low confidence.
- **Classes assigned by computation, in the order fixed in §0.** Whole-exon deletions were classified in frame or out of frame from exon lengths on NM_016373.4 (e3 58 nt, e4 179, e5 107, e6 89, e7 186, e8 265): exons 3-4 (237 nt), exon 7 and exons 6-8 are in frame; this moves F12 (labelled DEL in ADV-616) to class C, as the §0 rule requires; sensitivity (f) shows the reverse.
- **P16** (ADV-619: adult thyroid-cancer patient with two homozygous missense variants, no neurological disease) is `U` in the main table: the delegate read `Y`, but the person is not an affected member of a WWOX-DEE family and survival after surgery is not stated. I decided this before running the tabulation; the effect is shown in the file note.
- Files: `ADV-620_families_survivor.tsv` (102 rows: fam_id, set, source, class, count_status, merge_candidate, flag, basis, lived5, report year, read depth, note), `ADV-620_compute.py` (run `python3 -I ADV-620_compute.py`), `ADV-620_compute_output.txt`. Only flags and report years are stored; no individual age, date or sex enters any file. No drug, dose or regimen anywhere.

## 3 · Numbers (unit: independent family)

**Stop rule:** known flags = 64 of 102, so ≥25: **not triggered**. **Exact U share: 38/102 = 37.3%** (A 10/28 = 35.7%; B 6/15 = 40.0%; C 22/59 = 37.3%; ADV-616 set A 9/42 = 21.4%; set B 8/30 = 26.7%; ADV-619 21/30 = 70.0%).

| Class (first match wins) | Families | Y | N | U | Known | Y / known | Wilson 95% |
|---|---|---|---|---|---|---|---|
| A null/null (both alleles null) | 28 | 6 | 12 | 10 | 18 | 33.3% | 16.3-56.3 |
| B LoF/LoF with ≥1 splice or last-exon stop | 15 | 1 | 8 | 6 | 9 | 11.1% | 2.0-43.5 |
| C any missense or in-frame allele (incl. non-canonical) | 59 | 12 | 25 | 22 | 37 | 32.4% | 19.6-48.5 |
| **Non-null B + C** | 74 | 13 | 33 | 28 | **46** | **28.3%** | 17.3-42.5 |
| All | 102 | 19 | 45 | 38 | 64 | 29.7% | |

**Rule of §0:** A has 18 known (≥10) and non-null 46 known (≥5); ratio non-null/A = 28.3/33.3 = **0.85** (<1.2); Fisher two-sided p = 0.76 (index only). **Verdict: NOT SUPPORTED.**

Of the 45 `N`: 17 deceased (A 5, B 3, C 9) and 28 alive but under 5 y at the last report (A 7, B 5, C 16). Report years of the known-flag families run from 2014 to 2026 (median 2019 in B and C, 2023 in A); the per-family year is in the file.

**Sensitivities** (rule applied to each; reported, not substituted):

| Variant | A Y/known | Non-null Y/known | Ratio | Verdict |
|---|---|---|---|---|
| (a) drop 9 `merge_candidate` rows | 6/18 | 12/43 | 0.84 | not supported |
| (b) drop sources before 2015 | 6/17 | 11/44 | 0.71 | not supported |
| (c) P03, P04 (non-canonical alleles) left out | 6/18 | 13/45 | 0.87 | not supported |
| (d) Y only where "alive" is stated, not implied by a listed age (4 rows to U) | 5/17 | 10/43 | 0.79 | not supported |
| (e) POST-HOC: "lived to ≥5 y, alive or dead" instead of "alive at report" | 8/18 | 15/45 | 0.75 | not supported |
| (f) POST-HOC: in-frame whole-exon deletions/duplications counted as null | 6/24 | 13/40 | 1.30 | **indeterminate** |
| (g) set A only (42 LoF/LoF) | 5/17 | 1/16 | 0.21 | not supported (reverse direction) |

Two post-hoc observations, **hypothesis only**, not part of the verdict: (1) every `Y` in class C (12) comes from a family with a missense allele; the 8 set-A families in class C (an in-frame deletion/duplication paired with a null or splice allele) have 0 `Y` of 7 known (Wilson 0-35.4%). Missense-bearing families: 12/30 known = 40.0% (24.6-57.7) against 33.3% in A, ratio 1.20. (2) Splice and last-exon-stop families (class B) have the lowest `Y` share, 1/9, the opposite of the hypothesis for exactly the alleles it names; n = 9.

## 4 · Ascertainment bias, with direction

| Bias | Direction on "non-null Y share minus null/null Y share" |
|---|---|
| Right-censoring: 28 of 45 `N` are alive children under 5 y, not deaths; a series of young cohort children (Nagarajan, Shaukat, Weisz) is `N` however long they live | Pulls all classes down; 7 of the 12 null/null `N` are censored children, so it understates the null/null `Y` share and would favour the hypothesis if anything; the hypothesis still failed |
| Reportable survivors: adults and older children are written up as cases (Johannsen, Mallaret SCAR12, Teplyshova, Oliver's adult), mostly missense | Upward for class C |
| Diagnostic-lab and deletion papers give no phenotype or ages (N03-N05, N08, N09, N11) and are rich in deletions | `U` is not random: class A is the larger source of unreadable flags among new rows; direction unclear |
| `U` = 37.3%, 70% among the new ADV-619 families | A flag known for 64 families only; the 21 `U` among the 30 new rows come from cohort papers that list genes, not follow-up |
| Family counted once; at most one `Y` per family | A family with a dead sib and a living sib is `Y`, which favours any class with multi-member families |

## 5 · What holds, what does not

**Holds [WWOX datum, family-level flags from open or held text].** 64 of 102 families have a known flag; null/null families do reach ≥5 y in the literature (6 of 18 known; F09, F25, F30, F31, F34, N14: Qatar, USA, Italy); the null/null survivor share is at or above the non-null share in the main table and in six of the seven sensitivities (only (f) reverses it). The rule's thresholds were met, so the verdict is a result, not a shortfall.

**Does not hold / not established.** (i) A survivor share is not survival: right-censored children are `N`; (ii) the intervals overlap widely (A 16-56%, non-null 17-43%), so the data do not exclude a true doubling in either direction; they show no sign of it; (iii) the dedicated series (Gao 2025 with 45 families, Wang, Chong, Al Baradie, Argentina) are closed or unreachable (ADV-619 §3); Gao's reported median age of 2.5 y suggests many would be `N`; (iv) 4 of the 19 `Y` rest on an age listed at testing or examination, not on the word "alive" (sensitivity (d)); (v) class assignment of in-frame whole-exon deletions is a modelling choice and flips the verdict from not supported to indeterminate (sensitivity (f)), so "in-frame deletion" and "missense" should not be pooled for this question; (vi) second-hand "missense allele raises 5-year survival from below 50% to above 75%" quoted in ADV-619 was not re-read in Oliver 2023 and is not tested here.

## 6 · Prediction scorecard (§0 vs observed)

| # | Predicted | Observed | Verdict |
|---|---|---|---|
| 1 | known about 40 (20-60); stop probability about 25% | 64 known | above the range; set A and set B tables carry ages for most families |
| 2 | A has ≥10 known, probability about 65% | 18 | hit |
| 3 | A about 35%, non-null about 60%, ratio about 1.7 (1.0-3.0) | A 33.3%, non-null 28.3%, ratio 0.85 | non-null share wrong by about 30 points; A hit |
| 4 | supported 25%, indeterminate 45%, not supported 30% | not supported | the outcome I rated 30%; the reasoning about known long-lived deletion and frameshift families was right and I under-weighted it |
| 5 | U about 55% | 37.3% | miss (more flags than expected from tables in Piard and Oliver) |

## 7 · Rival explanation

The straightforward reading is that genotype class does not separate survivors among reported families. The rival that would hide a real effect: mild families are reported at older ages and censoring removes young non-null children from the denominator of survivors, so a true difference (null/null die earlier) is diluted by 28 alive-under-5 `N` in both classes. Against that: the "lived to ≥5 y, dead or alive" variant, which removes the death-versus-age confusion, still shows null/null at 8/18 against non-null 15/45. Unresolved: the dedicated series, which are the most likely to contain both the severe nulls and the older survivors.

## 8 · Decision it changes

The hypothesis is not supported on 64 known families under the rule fixed before tabulation; **the stop-codon and splice denominators of ADV-616, ADV-617 and ADV-619 stand as they are**. For older children and adults the residual-protein denominator is not shown to be the relevant one: in the held literature null/null families are about as likely to be reported alive at ≥5 y as non-null ones, so a rescue strategy that targets nonsense or splice alleles should not be dropped for older patients on survival grounds. One qualification, hypothesis only: families with a missense allele hold all the survivors in class C (12/30), whereas splice/last-exon-stop families hold 1/9; if any survivor-based argument is made, it concerns missense, not "splice, in-frame, missense" together.

## 9 · Next step

1. Missense-bearing against null/null, with ages by family from a source that is not paywalled and not a young cohort: the one candidate is the full Oliver 2023 text plus its literature table; not attempted here (RP-061 already used the held missense table by region).
2. Resolve the age columns of the three open-access cohorts whose WWOX rows sit in supplements (ADV-619 §10 step 2).
3. If a future window needs "survival", extract death versus alive-under-5 as separate fields from the start, so censoring is not folded into `N`.

## 10 · Provenance and receipts

- **Depth of reading:** table rows and targeted passages; **no `complete_fulltext_read` is claimed and no receipt was appended to the ledger from this task branch** (`framework/protocols/fulltext_read_receipt.md`). Piard 2019 supplementary Table 1 and Oliver 2023 Table 1 were read at table level (held); the delegate's 23 PMC XML files were read at table-row and passage level (not persisted in the repository).
- PubMed attribution: Kocaeli 2026 full text retrieved through the PubMed tool, [10.1111/jpc.70401](https://doi.org/10.1111/jpc.70401); other texts as listed in ADV-616 §13 and ADV-619 `ADV-619_sources.tsv`.
- One delegate read the 30 ADV-619 rows; I decided classes and the P16 call. Its output was verified only by the two spot checks above.
