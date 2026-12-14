# ADV-616 — Public denominator of premature-stop alleles among WWOX biallelic loss-of-function genotypes

**Window:** SCI, bounded, started by ADV (operator order: the science team must not sit idle). **Date:** 2026-12-13.
**Branch:** `task/sci-adv616-stopcodon-denominator`. Public sources only. The unit is the independent family; no individual-level data of any real person. Nothing here is medical advice and no drug dose, regimen or concentration appears.

---

## 0 · Prediction and decision rule — FIXED 2026-12-13 BEFORE the data were tabulated

*(Committed on its own, ahead of any tabulation. Prior knowledge only: a glance at an older internal triage note had shown that a few nonsense alleles exist and that p.Arg264Ter recurs; no family count, no stop-codon tally and no exon position had been tabulated.)*

**Definitions fixed in advance.**
- *Biallelic LoF family:* an independent family whose affected member(s) carry two WWOX alleles each of which is nonsense, frameshift, canonical ±1/±2 splice, start-loss, or an exon-level/whole-gene deletion. Missense and in-frame alleles are excluded from the LoF denominator but counted in a side column (a "LoF + missense" family is not biallelic LoF).
- *Nonsense family, any-allele:* an independent biallelic-LoF family with ≥1 premature-stop allele (substitution to UGA/UAA/UAG). This is the reachable unit for a stop-codon strategy, because heterozygous carriers of a null allele are unaffected (WWOX datum, to be checked against the sources), so restoring one allele might be sufficient (hypothesis).
- *Nonsense family, both-allele:* both alleles are premature-stop (homozygous or compound).
- *NMD call:* a stop located ≥50-55 nt upstream of the last exon-exon junction is predicted NMD-sensitive; a stop in the last exon or in the last ~50 nt of the penultimate exon is predicted NMD-escaping. Prediction only, never measured here unless a source measured it.
- *Count rule:* one family counted once however many papers report it; patients reported again in a later paper are merged; founder alleles are counted per independent family but flagged.

**Predictions (point, with range).**
1. Documented independent biallelic-LoF families in public sources: about 80 (range 40-150). Fewer than 20 would trigger the thin-denominator stop.
2. Any-allele nonsense families: about 25% of LoF families (range 15-40%).
3. Stop codon type among distinct nonsense alleles: UGA about 45% (30-60%), UAG about 25%, UAA about 30%. Reason: CpG-driven CGA→UGA (Arg) is the dominant human nonsense route.
4. NMD: at least 85% of nonsense alleles fall in exons 1-8 with predicted NMD; at most 15% escape (last exon or last ~50 nt of exon 8).
5. Amino acid to restore: Arg most frequent (~40%), then Gln, Trp, Glu, Tyr, Lys, Ser.
6. Ascertainment: the literature is biased toward severe early-onset phenotypes (WOREE) and toward consanguineous families, which inflates null homozygotes and founder alleles; survivors of the mild SCAR12 phenotype are probably under-counted among the LoF families.

**Decision rule (applies to the any-allele nonsense family share, with the family count beside every line).**
- **Reopen** stop-codon strategies (as a numeric-basis, still hypothesis-level programme) if ≥20 independent biallelic-LoF families are documented AND any-allele nonsense families are ≥15% of them AND ≥6 families in absolute number AND ≥1 UGA/UAA/UAG class is not carried only by a single founder family.
- **Keep deferred** if <10% or <4 families, or if all nonsense alleles resolve to ≤2 independent founder lineages.
- **Indeterminate** (report as such, keep deferred, name what would settle it) in between.
- **Thin denominator:** <~20 documented independent families → say so and stop, no share reported as a result.
- A UGA-only or NMD-escape-only subset is reported separately; readthrough is generally judged more feasible on UGA and on NMD-escaping stops, and that is a hypothesis, not a WWOX datum.

---

*Everything below was written after the tabulation. Section 0 is unchanged from the dated commit `bb0d17bb2`.*

## 1 · Question

Among independent families with biallelic WWOX loss-of-function (LoF) in public literature and public variant resources: what share carry a nonsense (premature-stop) allele, by stop codon (UGA, UAA, UAG); where does each stop fall relative to the last exon-exon junction (NMD-predicted vs NMD-escaping); which amino acid would have to be restored; with founders and patient reuse flagged. Labels: **[WWOX datum]** = read from a WWOX source or computed on the WWOX reference transcript; **[other model]** = general biology of translation/NMD, not tested on WWOX; **[hypothesis]**.

## 2 · What was done

1. Reference: NM_016373.4 fetched from NCBI nuccore; CDS 1,245 nt = 414 aa + UAA stop (translated and checked). Exon boundaries in c. coordinates: 1 ≤107 · 2 108-172 · 3 173-230 · 4 231-409 · 5 410-516 · 6 517-605 · 7 606-791 · 8 792-1056 · 9 ≥1057. **Last exon-exon junction = c.1056|1057.** Codon, new stop codon, amino acid lost, exon and distance to the last junction were *computed*, not copied from papers (script kept outside the repo; method in § 10). [WWOX datum]
2. Family table (`ADV-616_families.tsv`, 42 rows): built from the compilations held locally (Cells 2021 Table S1, Piard 2019 supplementary Tables 1/3, Oliver 2023 Table S1 and Table 1) and from the primary reports held locally or fetched (PMC) for 2018-2026. Each row = one independent family, both alleles known, both LoF. Siblings, proband+fetus and repeated reports merged.
3. PubMed sweep (title/abstract `WWOX` with biallelic / WOREE / DEE28 terms, 2021-2026 and earlier) to find reports after Oliver 2023 and ones Oliver's list omits.
4. Public resources: ClinVar (NCBI esummary, 35 `WWOX` nonsense-consequence records) and gnomAD v4 (GraphQL: constraint and allele counts of the literature alleles). Used as a *variant census*, never as a family count.

Not done: no individual-level data, no PDF requests; no drug dose or regimen appears anywhere.

## 3 · The denominator, and why it is not larger

| Set | Independent families | Note |
|---|---|---|
| **A. Biallelic LoF, both alleles resolved (the denominator)** | **42** | `ADV-616_families.tsv` |
| B. Biallelic, ≥1 missense/other non-LoF allele, resolved | 30 | Mignot F3; Piard P3, P6, P7, P9, P12, P15/16, P17, P19, P20; Johannsen; Weisz F2; Mallaret ×2 (SCAR12); Serin; Havali ×3; Oliver pt 1, 2, 5, 6, 11, 12; Yang 2019; Teplyshova; Bayanova; Kocaeli 2026; Sukkar (c.406A>G, effect uncertain); Yang 2022 EIMFS (start-loss + missense VUS). Hand-counted, ±2. |
| C. Reported, alleles NOT resolved here (abstract only or genotypes unreachable) | about 75 or more reported, overlap unknowable | Gao 2025 (Neurology, 45 families, abstract only); Al Baradie 2022 (6 families, Saudi); Wang 2024 (12 children, China); Chong 2023 (5); Argentina 2026 (7 patients); Havali pt 3; Burgess 2019 (row incomplete); Feng 2024 |

Resolved biallelic families = 42 + 30 = 72, of which 42 (58%) are LoF/LoF. Independent cross-check: Gao 2025 reports 56.8% null/null among its genotyped individuals [WWOX datum, abstract]. **42 ≥ 20 → the denominator is not too thin; the stop rule is not triggered.** Sets A and C overlap in unknowable ways (Gao 2025 is a registry from the same community as Oliver 2023), so C is never added to A.

Sensitivity variants of the denominator: **strict** (drop the 7 families whose only LoF evidence includes an in-frame exon deletion/duplication) = 35; **lineage-collapsed** (merge families that share an allele *and* a region: c.606-1G>A Saudi ×2; c.517-2A>G Yemenite ×2; c.790C>T Sicily/Italy ×3; c.790C>T India ×2) = 37.

## 4 · Numbers

All counts are independent families (n beside each line). 95% Wilson intervals.

| Quantity | k / n | % (95% CI) |
|---|---|---|
| Families with ≥1 premature-stop (nonsense) allele | **15 / 42** | **35.7 (23.0-50.8)** |
| … strict denominator | 15 / 35 | 42.9 (28.0-59.1) |
| … lineage-collapsed | 12 / 37 | 32.4 (19.6-48.5) |
| Families with both alleles nonsense (all homozygous) | 7 / 42 | 16.7 (8.3-30.6) |
| Alleles in the 42 families: nonsense / splice / deletion-duplication / frameshift | 22 / 22 / 31 / 9 of 84 | 26.2 / 26.2 / 36.9 / 10.7 (homozygotes count twice) |

**Nonsense alleles — nine distinct, each with family count (n = 15 families):**

| Allele | Codon change | Stop | Residue lost | Exon | Nt to last junction | NMD (50-nt rule, prediction only) | +4 base | Families |
|---|---|---|---|---|---|---|---|---|
| c.160C>T p.Arg54* | CGA→TGA | **UGA** | Arg | 2 | 894 | predicted | G | 3 (Egypt hom; Saudi hom; France compound) |
| c.790C>T p.Arg264* | CGA→TGA | **UGA** | Arg | 7 | 264 | predicted | T | 5 (India hom ×2 reports; Sicily ×2; Italy hom) |
| c.744C>A p.Cys248* | TGC→TGA | **UGA** | Cys | 7 | 312 | predicted | C | 1 (India) |
| c.864G>A p.Trp288* | TGG→TGA | **UGA** | Trp | 8 | 192 | predicted | G | 1 (Australia) |
| c.1005G>A p.Trp335* | TGG→TGA | **UGA** | Trp | 8 | **51** | borderline (at the 50-nt edge) | T | 1 (Portugal/France) |
| c.131G>A p.Trp44* | TGG→TAG | **UAG** | Trp | 2 | 924 | predicted | G | 1 (Qatar hom) |
| c.889A>T p.Lys297* | AAG→TAG | **UAG** | Lys | 8 | 165 | predicted | C | 1 |
| c.984C>G p.Tyr328* | TAC→TAG | **UAG** | Tyr | 8 | 72 | predicted | T | 1 (China) |
| c.1193G>A p.Trp398* | TGG→TAG | **UAG** | Trp | **9 (last exon)** | −138 (inside last exon) | **escapes** | G | 1 (India) |

*(Nt to last junction = nucleotides from the 3' end of the stop codon to c.1056|1057; positive = upstream.)* The reference stop codon of WWOX is UAA; **no family in set A carries a UAA allele.**

| Summary | Distinct alleles (n = 9) | Families (n = 15) |
|---|---|---|
| UGA | 5 (56%) | **11 (73%)** |
| UAG | 4 (44%) | 4 (27%) |
| UAA | 0 | 0 |
| NMD-predicted | 8 (incl. 1 borderline) | 14 (incl. F07 borderline) |
| NMD-escaping (exon 9) | 1 | 1 |
| Residue to restore: Arg | 2 | 8 (53%) |
| Trp | 4 | 4 |
| Cys / Lys / Tyr | 1 / 1 / 1 | 1 / 1 / 1 |

Relative to all 42 LoF families: UGA-bearing 11 (26.2%, CI 15.3-41.1), UAG-bearing 4 (9.5%, CI 3.8-22.1), Arg-restoration 8 (19.0%).

**Readthrough decoding fit [other model — general near-cognate decoding at UGA (Trp, Cys, Arg) and UAG/UAA (Gln, Tyr, Lys); not verified here against a source]:** in 13 of 15 nonsense families the native residue is one of the amino acids a ribosome can insert at that stop (Arg, Cys, Trp at UGA; Lys, Tyr at UAG). The two exceptions are both Trp→UAG (p.Trp44*, p.Trp398*), where the native residue is not an expected insertion product. 13/42 = 31.0% (19.1-46.0) of the LoF families. [hypothesis: native-residue insertion is *possible*, not that it is efficient or functional]

**The overlap that matters most.** Readthrough needs mRNA to act on; NMD-predicted stops lose most of it. Families whose stop escapes NMD *and* whose native residue is a near-cognate insertion: **0 clear, 1 borderline (p.Trp335*, 51 nt, 1 of 42 = 2.4%)**. The single clear NMD-escaping stop (p.Trp398*, UAG) is a Trp→UAG case. [WWOX datum for positions; NMD rule is other model] **Whether any WWOX nonsense transcript is actually degraded has never been measured** — an earlier repository census (`analysis/wwox_nmd_assay_census_20260922.md`) found zero NMD-perturbation assays on any WWOX allele. So the 14/15 "NMD-predicted" is a rule-of-thumb prediction, not a result.

## 5 · Public resources as cross-check (variant census, not families)

- **ClinVar, `WWOX` nonsense consequence: 35 records; 33 are single-nucleotide stop-gains; 28 are P/LP.** Computed stop type of the 28 P/LP distinct stop-gain variants: UGA 10 (36%), UAA 9 (32%), UAG 9 (32%). Residue: Tyr 6, Gln 5, Trp 5, Glu 4, Gly 3, Arg 2, Ser 2, Lys 1. In the last exon or last 50 nt of exon 8: 3 of 28 (11%). [WWOX datum] ClinVar therefore holds **19 P/LP nonsense variants with no family in set A** and 9 UAA ones against none in the literature set. Under the ClinVar mix, 0 UAA among 9 literature alleles has probability (0.68)^9 = 3.1% — borderline, consistent with chance or with the literature being dominated by CpG Arg→UGA alleles; not a finding that UAA alleles are absent from patients.
- ClinVar lists p.Trp398* (c.1193G>A) as *uncertain significance* (single submitter) while a 2023 cohort reports it as one allele of a compound-heterozygous family [WWOX datum]; it stays in set A as reported, flagged.
- **gnomAD v4:** WWOX LoF is not constrained (pLI ≈ 0; o/e LoF 1.49, 1.23-1.82) [WWOX datum, aggregate], consistent with healthy heterozygous carriers. Allele counts in 1.61 M alleles: c.160C>T (Arg54*) 11 (≈7×10⁻⁶), c.790C>T (Arg264*) 18 (≈1×10⁻⁵); c.1005G>A, c.889A>T, c.984C>G 1 each. Both recurrent literature alleles are CpG CGA→TGA transitions, the expected recurrent-mutation class [other model].

## 6 · Founder, reuse and merge flags

- **Merged (counted once):** Piard P13+P14 (sibs, c.790C>T); Iacomino 2020 (two affected members of one family, one prenatal); Ehaideb fam B (two affected members, c.160C>T); Oliver sibs 9-10; Valduga (two sibs + prenatal case); Elsaadany (2 patients); Weisz-Hubshman families are separate families of a Yemenite-Jewish founder allele (c.517-2A>G).
- **Probable patient reuse, counted once:** Piard 2019 P8 (Romania, c.173-1G>T + c.918del) and Tarta-Arsene 2017 carry the same two alleles; Oliver 2023 Table S1 itself reuses patient identifiers (a "pt #19" row lists three alleles — that row is excluded; this is Oliver's own table defect, recorded earlier in `oliver2023_tableS1_and_q230p_cohort_map_20260923.md`).
- **Founder / regional recurrence among the nonsense families:** c.790C>T — Sicily/Italy ×3 (F27, F28, F31) and India ×2 (F21, F40) are plausibly 2 regional lineages; c.160C>T — Saudi Arabia, Egypt, France are three ancestries, more consistent with independent CpG events. Effective independent nonsense lineages after collapsing: 12 of 15.
- **Unphased:** Catania 2026 (exon 6-7 deletion + c.1043del) has no parental testing; it carries no stop allele, so no nonsense number depends on it.
- **Excluded from set A:** Burgess 2019 (source row incomplete — coordinates truncated, possible overlap with the Australian cohort of Oliver); Chong 2023 (variants not extractable; ≥70% of its alleles are deletions, so it holds at most 3 SNV alleles); Havali pt 3 and Feng 2024 (second allele not stated at the depth reached).

## 7 · Prediction scorecard (§ 0 vs observed)

| # | Predicted | Observed | Verdict |
|---|---|---|---|
| 1 | ~80 families (40-150) | 42 resolved LoF/LoF (72 resolved biallelic; about 75 more reported but unresolved) | within range, low end |
| 2 | any-allele nonsense ≈25% (15-40) | 35.7% (23.0-50.8) | within range, above point |
| 3 | UGA ≈45%, UAG ≈25%, UAA ≈30% | by allele UGA 56 / UAG 44 / UAA 0; by family UGA 73 / UAG 27 / UAA 0 | UGA right; UAA wrong (0, vs 32% in ClinVar P/LP); two stops whose residues (Lys, Tyr) are commonly read as UAA-type are UAG when computed (Lys297*, Tyr328*) |
| 4 | NMD-predicted ≥85% | 14/15 families, 21/22 alleles | hit |
| 5 | Arg most frequent ≈40% | Arg 8/15 families (53%); 2 of 9 distinct alleles | hit by family, not by allele |

## 8 · Ascertainment bias (what could move the numbers, and which way)

| Bias | Direction on the nonsense share | Basis |
|---|---|---|
| **Survivors.** Null/null infants die early; those reported are the ones diagnosed alive or post-mortem by exome. Mild SCAR12 survivors are missense (hypomorphic) and sit outside the LoF denominator. | Not estimable | [WWOX datum: early-death phenotype across reports] |
| **Detection method.** Exon deletions need CNV methods and are missed by SNV-only pipelines (a 2023 cohort states small intragenic deletions were easily missed). | **Upward** (SNV-type alleles, nonsense included, over-represented in older exome-only reports) | Chong 2023 (chunk text) |
| **Novelty reporting.** Papers highlight novel variants; known recurrent alleles (R54*, R264*) are under-described and Oliver's table is the only place their recurrence shows. | Ambiguous (hides recurrence, which my family count partly recovers) | Oliver Table S1 |
| **Consanguinity and geography.** Reports cluster in Gulf, Indian, Mediterranean, Chinese centres. Homozygotes (7/15 nonsense families) are over-represented relative to outbred populations. | Upward for homozygous (both-allele) nonsense share | Table above |
| **Resolved vs unresolved sources.** Set A comes from compiled tables; newer abstract-only series are in set C. Set C is known to contain at least two further stop alleles (p.Gln191* UAG, argentine series; p.Trp218*, Chinese series; stop type UGA or UAG, never UAA, as Trp is TGG). | Probably upward | abstracts only |
| **Variant-resource gap.** ClinVar holds 28 P/LP stop-gains against 9 in published families: published reports capture only part of what laboratories find. | Upward (more nonsense alleles exist than the family list shows); denominator also under-counted | § 5 |
| **Founder inflation.** 5 of 15 nonsense families share c.790C>T. | Upward; handled by the lineage-collapsed variant (32.4%) | § 6 |

## 9 · What holds, what does not

**Holds.**
- 42 independent biallelic-LoF families are documented with both alleles and codon-level computation; the any-allele nonsense share is about one in three (23-51%; 32-43% under the sensitivity variants) [WWOX datum].
- UGA is the dominant stop (11/15 families; 5/9 alleles); UAA is absent from the family set; Arg is the most frequent residue lost, through two CpG CGA→TGA alleles (R54*, R264*) [WWOX datum].
- 14/15 nonsense families are NMD-*predicted*; the only clear NMD-escaping stop is p.Trp398* in the last exon (UAG, Trp) [WWOX datum for position; prediction].
- The result is stable under the strict and lineage-collapsed denominators.

**Does not hold / not established.**
- No NMD measurement exists for any WWOX allele; "NMD-predicted" is a rule, not a result.
- Whether a readthrough, suppressor tRNA or editing outcome would give functional WWOX protein is untested; WWOX has no measured threshold of residual protein needed to rescue. [hypothesis]
- The 15-family numerator rests on 9 distinct alleles; two of them (R54*, R264*) carry 8 families.
- Set C (about 75 reported families) is not resolved; the true share may differ in either direction. Oliver 2023 Table S1 is a compilation, not independent observation.
- The "native residue is a near-cognate insertion" claim is general translation biology applied by hand; it has not been checked against sources in this window.

## 10 · Rival explanation

The one-in-three share could be an artefact of *what gets published*, not of what patients carry: SNV-detectable, recurrent CpG alleles in consanguineous or founder populations are easy to find and report, while deletions and unpublished diagnostic alleles are not. The sensitivity variants (lineage-collapsed 32%; strict 43%) and the ClinVar gap (19 further P/LP stop-gains without a published family) argue the share is not *smaller* than reported; they cannot say how much *larger* or whether the real distribution of stops is closer to ClinVar's balanced UGA/UAA/UAG mix. A second rival: the readthrough-relevant reach is far smaller than 36% because 14 of the 15 families sit in NMD-predicted positions, so the *usable* share is 0-2.4% (NMD-escaping, native residue insertable) unless NMD is attenuated at the same time.

## 11 · Decision it changes

Rule fixed in § 0: reopen if ≥20 families, any-allele nonsense ≥15% and ≥6 families, and a stop class not carried by one founder family alone. Observed: 42 families; 35.7% (CI 23.0-50.8), 15 families; UGA carried by 5 distinct alleles. **All criteria are met → the stop-codon strategies (readthrough, suppressor tRNA, RNA editing) should be reopened as a numerically grounded, hypothesis-level programme, not kept deferred on the "unknown reach" argument.** Two qualifications travel with it:
1. The reachable core is narrower than 36%: UGA at CGA-Arg (R54*, R264*) = 8 families (19%, n = 42); and 14/15 stops are NMD-predicted. The first experiment is therefore an NMD measurement (patient-derived or engineered cells, with and without an NMD-pathway block), not a readthrough trial. If the stops are not degraded, the reach is about one in three; if they are, it is about 1 in 40.
2. The reference-genotype class of this public edition carries no stop allele (a canonical splice acceptor allele and a missense allele), so stop-codon strategies would not reach it; the decision is a programme-level one for the WWOX-DEE population, not for the reference genotype.

## 12 · Next step

1. File this as a numeric basis for the deferred stop-codon strategies on the roadmap; no commit candidate written here.
2. Resolve set C where possible without asking the operator for PDFs: Gao 2025 allele list (abstract only), Al Baradie 2022, Wang 2024, Argentina 2026 — a larger denominator and the true UAA/UAG/UGA mix. The 19 ClinVar P/LP stop-gains without a family are the cheapest hint of unpublished stop alleles.
3. NMD assay design for p.Arg54* / p.Arg264* (UGA, Arg, 8 families), per the earlier NMD-assay census: nothing in this file implies a dose or regimen.

## 13 · Provenance and receipts

- **Depth of reading (no `complete_fulltext_read` is claimed by this window).** Table/supplement-level: Cells 2021 Table S1 (PMID 33916893), Piard 2019 supplementary Tables 1 and 3 (PMID 30356099), Oliver 2023 Table S1 and Table 1 (PMID 36779245). Section/snippet-level on locally held texts: Ehaideb 2018, Iacomino 2020, Riva 2022, Dong 2023, Nagarajan 2023 (variant table), Bayanova 2023, Yang 2022, Sukkar 2022, Chong 2023 (chunk text), Elsaadany 2016, Shaukat 2018, Davids 2019, Weisz-Hubshman 2019, You 2024, Teplyshova 2024. Read end to end through the PMC route but **not persisted as files**: PMC13205014 (PMID 42193054) and PMC13378201 (PMID 42092735). **Abstract only:** Gao 2025 (PMID 40875931; the PDF is not held), Argentina 2026 (42721537), Wang 2024 (39039877), Al Baradie 2022 (35792847), Havali 2021 (34034642), Japan UPD 2024 (38407561), Su 2020, He 2020.
- No receipt was appended to the hash-chained ledger from this window: nothing read here meets the full-text criterion with a persisted artefact, and the ledger is not touched from a task branch (see `framework/protocols/fulltext_read_receipt.md`).
- PubMed attribution: article metadata and full text retrieved through the PubMed tools, e.g. [10.3390/cimb48050449](https://doi.org/10.3390/cimb48050449), [10.1111/jpc.70401](https://doi.org/10.1111/jpc.70401), [10.1212/WNL.0000000000213883](https://doi.org/10.1212/WNL.0000000000213883) (Gao 2025, abstract), [10.1002/ajmg.a.63074](https://doi.org/10.1002/ajmg.a.63074).
- Method for computed fields: CDS and exon boundaries from NM_016373.4; stop type = first stop codon after the substitution; NMD call = stop codon ≥50 nt upstream of c.1056|1057; +4 base = first base of the next codon. Scratch scripts live in the job directory, not the repository; the family table is in `ADV-616_families.tsv` so the numbers can be recomputed.

---
**ADV correction 2026-12-14 (provenance, after STRATEGY-33; the table file is not edited).** In `ADV-616_families.tsv` rows 7-9 (F06, F07, F08, labelled "Mignot 2015 fam 1, 2, 4") carry PMID 24520212. That PMID is Li et al. 2014 (Int J Biol Sci, a review of WWOX in metabolic disorders and tumours, DOI 10.7150/ijbs.7727), not the family report. The Mignot et al. 2015 paper (J Med Genet 52:61-70, DOI 10.1136/jmedgenet-2014-102748) is PMID 25411445. Checked against the PubMed records of both PMIDs by ADV. The alleles of these three rows were taken from secondary tables (Piard supplementary Table 3, Oliver 2023 Table S1), not from Mignot's own text, so the family-to-allele match is not confirmed from the primary; it is consistent with the Mignot abstract (four deletions and two nonsense alleles among the seven reported families; F06-F08 hold four deletions and two nonsense alleles), which orients but does not prove it. Readers must use 25411445 as the source of those three rows and keep "table consulted" apart from "study of origin". Effect on counts, recomputed by ADV: replacing the PMID changes nothing (42 families, 21 distinct PMIDs, nonsense 15, splice 13); the valid Li 2014 PMID is not to be replaced anywhere else. Sensitivity (the three rows left out) is not a reason to drop them: it would give 39 / 20 / 13 / 13.
