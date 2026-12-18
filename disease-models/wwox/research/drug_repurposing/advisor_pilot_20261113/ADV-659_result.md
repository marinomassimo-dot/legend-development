# ADV-659 — Set B of ADV-616 resolved to a family-level allele table, and the reach of each modality class on it

**Window:** IT Orchestrator, 2026-12-18. Public sources and held compilations only. Unit = the independent family (ADV-616 count rule). Aggregate counts; no per-individual row, no individual identifier, no individual linkage. Nothing here is medical advice; no treatment claim, no dose, route or schedule. Labels: **[checked]** = read in a named source in this window; **[derived]** = arithmetic on a held coordinate map; **[prediction]** = a mechanistic consequence, never measured here. The reference genotype class appears only as a class statement (section 7).

Files: `ADV-659_setB_families.tsv` (30 rows), `ADV-659_compute.py`, `ADV-659_compute_output.txt` (rerun: `python3 -I ADV-659_compute.py`; it reads this folder's TSVs and the ADV-616 and ADV-619 tables and writes nothing).

---

## 0 · Step 0 — duplicate check by content (reported to ADV before the main work)

| Read | What it holds for set B | Verdict |
|---|---|---|
| `ADV-616_result.md` section 3 | set B named by source, "30, hand-counted, ±2"; no allele pair | list only |
| `ADV-617_result.md` | set A only; names this enumeration as its own next step | not set B |
| `ADV-619_result.md`, `ADV-619_families_enlarged.tsv` (78 rows) | 19 rows outside the LoF/LoF definition: 3 cross-references to set B (Bayanova, Teplyshova, the G372R family), 15 new families classed non-LoF (P01-P03, P05-P16) and 1 non-canonical LoF (P04); tabulated "for the survivor check only" | does not resolve the 30 |
| `ADV-620_families_survivor.tsv` (found by grepping result files) | B01-B30 in ADV-616's order, one coarse class per family, no alleles | a list, not a resolution; I keep its ids |
| `analysis/missense_splice_reclassification_risk_20260921.md` | allele-level splice-proximity table of 19 missense alleles | used for the splice annotation |
| `analysis/oliver2023_tableS1_and_q230p_cohort_map_20260923.md` and the Table 1 reconstruction | Oliver S1 has no zygosity column; 31 keys carry one allele; Q230P map | used, with its own warning |
| `analysis/variant_triage_rescuability.md` | allele-level, "deliberately not combined" | not contradicted; I did not use its three CSV artefacts |

No resolved family-level table of set B exists, so the main work was needed. **Whole question answered by existing artefacts: no.**

## 1 · Rule used

- **Count rule (ADV-616):** one family once however many papers report it; siblings and re-reported individuals merged; recurrent alleles flagged per independent family.
- **Pair status:** `RESOLVED` = both alleles stated in a source I read, or homozygosity stated (Piard Supplement 1, Cells 2021 Table S1, Oliver Table 1, a held full text, or Kocaeli 2026 read through PubMed Central); `CLASS_ONLY` = both alleles known to be missense but which two of three listed alleles is unresolvable (B09); `SECOND_ALLELE_UNSTATED` = one allele row in a compilation with no zygosity statement anywhere I could read (B16, B18; the source paper is paywalled).
- **Allele classes:** `MIS` missense; `DEL_IF` in-frame exon-level deletion; `SPL_CAN` canonical ±1/±2; `SPL_NONCAN` (+3 to +6, branch point, deep intronic); `START` start-loss; `PTC_NS` nonsense; `PTC_FS` small frameshift; `DEL_OOF` out-of-frame exon deletion [derived from the exon map where the paper gives only exon numbers]; `DEL_NS` deletion, extent and frame not stated (the authors class it null). An exonic splice-risk annotation (analysis note of 2026-09-21) is carried as a separate column and never replaces `MIS`.
- **Modality classes:** (a) protein-directed, counted two ways: missense only, and missense or in-frame (the brief's form); (b) readthrough-reachable (nonsense only, the unit ADV-616 reported) and NMD-modulating (nonsense or frameshift): the brief's single class (b) is split because a frameshift is not a readthrough target; (c) RNA-level splice, canonical and non-canonical apart; (d) allele-agnostic gene addition. Start-loss is shown as its own row.
- **Units:** *any-allele* (the primary unit, because of the ADV-616 hypothesis that heterozygous null carriers are unaffected) and *both-allele* (the conservative bound). For the two families with an unstated second allele each cell has a **lower** bound (the unknown allele counted outside the class) and an **upper** bound (inside).
- **Intervals:** Wilson 95 % on the lower bound.

## 2 · The table: what set B is, family by family (aggregate)

30 families. **[checked]** Pair status: 27 resolved, 1 class-only (B09), 2 with the second allele unstated (B16, B18).

| Genotype pattern | Families | Which |
|---|---|---|
| missense / missense (including homozygous) | 15 | B04, B06, B08, B09 (class only), B10, B11, B13, B14, B15, B17, B20, B21, B26, B28, B29 |
| one null-like allele + one missense ("N/M" class) | 12 | B01, B03, B05, B07, B12, B19, B22, B23, B24, B25, B27, B30 |
| missense / in-frame exon deletion | 1 | B02 |
| missense / second allele not stated | 2 | B16, B18 |

The 12 N/M families by their null-like partner: small frameshift 3 (B01, B03, B23), out-of-frame exon deletion 4 (B05, B07, B19, B24), deletion with no stated extent 1 (B22), canonical splice 3 (B12, B25, B27), start-loss 1 (B30).
Pure homozygous missense (a single allele twice): 11 families. Recurrent protein changes **carried by more than one family**: p.Gln230Pro 8 (+1 unresolved, B09), p.Leu239Arg 5, p.Glu17Lys 3, p.Ser318Leu 2, p.Gly137Glu 2.
**Lineage clustering:** declared groups sharing a recurrent allele and a region (ADV-616 lineage rule): Q230P Italy (B19, B20), Q230P France (B03, B09), Q230P North Africa (B10, B21), L239R Turkey (B15, B16, B17, B18, B28). Collapsed, **30 becomes 23 lineages**. The Q230P lineage count (six) agrees with the independent "8 patients across 6 families" of the earlier analysis note.

## 3 · Reach of each modality class on set B (primary denominator 30)

| Modality class | any-allele (lower, Wilson 95 %) | any (upper) | both-allele (lower, Wilson 95 %) | both (upper) |
|---|---|---|---|---|
| protein-directed, missense only | 30/30 (89-100 %) | 30 | 15/30 (33-67 %) | 17 |
| protein-directed, missense or in-frame | 30/30 (89-100 %) | 30 | 16/30 (36-70 %) | 18 |
| readthrough-reachable (nonsense only) | 0/30 (0-11 %) | 2 | 0/30 | 0 |
| NMD-modulating (nonsense or frameshift) | 3/30 (3-26 %) | 5 | 0/30 | 0 |
| RNA-level splice, canonical | 3/30 (3-26 %) | 5 | 0/30 | 0 |
| RNA-level splice, non-canonical | 0/30 (0-11 %) | 2 | 0/30 | 0 |
| start-loss | 1/30 (1-17 %) | 3 | 0/30 | 0 |
| gene addition (allele-agnostic) | 30/30 | 30 | 30/30 | 30 |

**How to read it.** The protein-directed any-allele cell is **100 % by definition**: set B is defined as "at least one missense or other non-LoF allele". It carries no information about the class. The informative cells are the both-allele bound, the lineage-collapsed counts below, and the combined denominator in section 4. Gene addition is 100 % by construction and says nothing about delivery or efficacy.
**Lineage-collapsed (23 lineages; lower-upper over the choice of representative per lineage):** protein-directed missense only: any 23-23/23, both 9-12/23; missense or in-frame: both 10-13/23; nonsense 0-1/23; NMD-modulating 2-4/23; canonical splice 3-4/23; non-canonical 0-1/23; start-loss 1-2/23.

## 4 · The same classes on a wider denominator, so that set B can be compared with set A

**A + B = 72 resolved biallelic families** (A = both alleles LoF, 42; B = at least one non-LoF allele, 30). Descriptive only: A and B are disjoint by definition but differ in ascertainment, and set C (about 75 reported, abstract-level, overlap unknowable) is **not** in either denominator. The A-side numbers reproduce ADV-616 and ADV-617 exactly (nonsense 15/42 any and 7/42 both; canonical splice 13/42), as a check on the classification.

| Modality class | A alone (42): any / both | B alone (30): any / both | A + B (72): any / both |
|---|---|---|---|
| protein-directed, missense only | 0/42 / 0/42 | 30/30 / 15/30 | 30/72 (31-53 %) / 15/72 (13-32 %) |
| protein-directed, missense or in-frame | 7/42 (8-31 %) / 1/42 | 30/30 / 16/30 | 37/72 (40-63 %) / 17/72 (15-35 %) |
| readthrough-reachable (nonsense) | 15/42 (23-51 %) / 7/42 | 0/30 / 0/30 | 15/72 (13-32 %) / 7/72 (5-19 %) |
| NMD-modulating (nonsense or frameshift) | 21/42 (36-64 %) / 10/42 | 3/30 / 0/30 | 24/72 (24-45 %) / 10/72 (8-24 %) |
| splice, canonical | 13/42 (19-46 %) / 9/42 | 3/30 / 0/30 | 16/72 (14-33 %) / 9/72 (7-22 %) |
| splice, non-canonical | 0/42 | 0/30 | 0/72 (upper 2) |

**Sensitivity: set B plus the 15 non-LoF families that ADV-619 resolved from open-access text (45 families; P16, a thyroid-cancer case, dropped as not a DEE family).** Protein-directed missense only: both-allele 25/45 (41-69 %); nonsense 0/45; NMD-modulating 4/45; canonical splice 3/45; **non-canonical splice 2/45, both homozygous** (P03, a +5 allele classed VUS; P04, a deep-intronic allele with the RNA effect shown in its own paper). Lineage-collapsed: 33 lineages, because five Turkish L239R families (P09-P13) join the L239R lineage; both-allele protein-directed 14-17/33; non-canonical splice 2-3/33. Seven of these 15 are flagged merge candidates in the ADV-619 table (P05, P09-P13, P15); that flag is kept, not resolved here.

## 5 · What the counts say, and what they do not

1. **Protein-directed class now has a population denominator.** On the resolved 72, the missense-or-in-frame class reaches 37/72 any-allele (40-63 %) and 17/72 both-allele. That is larger than nonsense readthrough on the any-allele bound (15/72), and on the both-allele bound it is more than twice nonsense (7/72) and nearly twice canonical splice (9/72). **Caveat that limits the comparison:** 30 of the 37 are set B by definition, and set B is the part of the resolved population whose members reach the clinic through a milder or atypical route (SCAR12-type families sit here); set A is the severe end. The any-allele ordering is therefore partly the ordering of A against B, not a ranking of modality classes against one population.
2. **The both-allele bound is the cleaner comparison.** 17/72 protein-directed (both alleles missense or in-frame) against 7/72 nonsense and 9/72 canonical splice. For half of set B (15/30) a single approach would touch both alleles.
3. **ADV-617 section 9 rival (leaky splice alleles sit in set B):** the numbers do not support a large pool there. Canonical splice any-allele in B is 3/30 (3-26 %) against 13/42 (19-46 %) in A, and all three pair a canonical splice allele with a missense allele (B12, B25, B27). Non-canonical classes: 0/30 in set B; 2/45 only after adding the 2024-26 families, both homozygous. So the canonical splice reach of 13/42 is not enlarged by set B: B adds three canonical alleles at a lower share than A, and no non-canonical one; the two non-canonical alleles found elsewhere are homozygous families, one LoF-proven in its own paper and one VUS. **This is a count result on a published, ascertained population, not a measurement of any RNA consequence.**
4. **Readthrough on set B is 0 of 30** (no nonsense allele: the PTC alleles in B are three frameshifts), upper 2 if the two unstated alleles were nonsense. The nonsense share therefore lives entirely in set A.

## 6 · Ascertainment direction, per share

| Share | Direction of the ascertainment bias [prediction; no source measures it] |
|---|---|
| Protein-directed, any-allele | **Probably downward in B, upward within lineages.** Missense-only and compound families that present milder or atypically are less likely to be published or to be found in a DEE registry; but the counts inside B are inflated by recurrent alleles in consanguineous and founder populations (Q230P and L239R account for 13 of the 30 families, 14 if B09 carries Q230P; collapsed to lineages the count falls from 30 to 23). |
| Nonsense and NMD-modulating | Concentrated in A by definition; the 15/42 depends on a few founder stops (ADV-616); B adds frameshifts only. |
| Canonical splice | Probably upward in A (founder alleles: two Saudi and two Yemenite families share one allele each, as ADV-616's lineage-collapsed variant records), flat in B. |
| Non-canonical splice | **Probably downward**: +3 to +6, branch-point and deep-intronic alleles are found by genome-level sequencing and by RNA work; the only two found are from 2024-26 genome-era papers; earlier compilations come from panel and exome work. |
| Gene addition | none (by construction). |

## 7 · The reference genotype class (a class statement, never a share)

The reference genotype of this edition is an N/M class (canonical acceptor of the terminal exon 9 plus a destabilising missense). **Set B contains a recognisable N/M subgroup: 12 families, of which 3 carry a canonical splice allele plus a missense allele (B12, B25, B27).** No family in set B, nor in the 15 additional ADV-619 families, nor in set A (ADV-617), carries an exon-9 acceptor allele: **the exact allele pair is a singleton in the whole resolved population, but the class is not**. This does not mean any share of 12/30 "reaches" the reference class; it says that if the class-level questions (does a corrected missense allele suffice in the presence of one null-like allele; is a splice-lesion partner leaky) are ever to be studied in published families, the N/M subgroup is where they sit. **[prediction]** that the 12 N/M families, not the 15 missense/missense ones, are the informative published comparison for this class.

## 8 · Predictions, written as predictions

- A protein-directed agent acts only on a full-length product carrying a substitution: **[prediction]** it has no target on the B02 in-frame deletion allele, which removes exons 6-8 (most of the SDR-domain region), so the "missense or in-frame" row over-states reach by up to the number of in-frame families (A: 7, B: 1).
- **[prediction]** If exon-edge missense alleles act at the RNA level, protein-directed reach falls: four families carry an allele annotated by the 2026-09-21 note as at splice risk (G137E, first nucleotide of exon 5, in B05 and B08; K200E and T358I in B09; I136V, 4 nt from the exon 4 donor, in B29). The both-allele protein-directed count would fall by at most 3 (B08, B09, B29) and the any-allele count by none (B05 has a deletion partner but still a missense allele). **Annotation only; the only missense allele with RNA examined (p.Ser318Leu) was negative, in leukocytes, which is the lowest-WWOX tissue.**
- **[prediction]** In the 12 N/M families the single missense product is the only full-length protein; under the hypothesis that heterozygous null carriers are unaffected (gnomAD LoF o/e quoted in ADV-616), correcting that one allele could suffice, and any-allele is the correct primary unit for them. For MIS/MIS homozygous families a single agent corrects both alleles by construction.
- No RNA outcome is measured for any set B allele **except one**, below.

## 9 · A dated disagreement line, both readings (not adjudicated here)

*2026-12-18.* The brief states "no RNA outcome is measured for any set B splice allele". **Reading 1 (brief):** none measured. **Reading 2 (this window, [checked] in the held Weisz-Hubshman reading and the Q230P map):** the canonical allele **c.517-2A>G**, present in B12, has exon 6 skipping **measured at band level** (593 to 504 bp, the 89 bp of exon 6) in the primary paper (PMID 30853297), carried as row M-3 ("measured") of `analysis/splice_allele_rna_evidence_20260922.md`, which ADV verified at the source on 2026-12-18 and accepted as correcting the brief; the same allele is in two set A families. The other two canonical splice alleles of set B (c.173-2A>G in B25, c.230+1G>T in B27) have no RNA read that I could find in the sources held. So the statement holds for 2 of 3 canonical alleles, not for all, and not for B12. The frame effect of the skip is LEGEND's arithmetic, not the paper's word.

## 10 · Residual: what the table cannot say

- **B16, B18:** second allele not stated by the compilation; the source is paywalled (not asked for, per the operator's order). Each is a lower and an upper bound above.
- **B09:** both alleles are missense, but which two of the three listed alleles is unresolvable from the published report (the authors say so).
- **Primary reports not read at full text:** Mignot, Yang 2019, Havali, Mallaret/Gribaa (alleles taken from two or three compilations that agree; the compilations are not independent of each other, and Oliver's table has its own defects, recorded earlier). I read none of the four primaries in this window.
- **Frames derived, not stated:** B19's exon 7-8 deletion (451 nt, not a multiple of 3) and B24's exon 6 deletion (89 nt, stated by the held primary); B22's extent is not stated (the authors class it null).
- **Set C is outside every denominator** (about 75 reported families at abstract level; Gao 2025 is paywalled). The share of families with a missense allele among all reported WWOX families is not estimated here.
- Zygosity of homozygous families rests on one stated source each (Piard S1, Cells S1, Oliver Table 1, a held full text or Kocaeli 2026); no segregation record was re-read.

## 11 · What changes, and what does not

- **Protein-directed class, population denominator:** now exists. On the resolved 72 its both-allele reach (17/72) is more than twice that of nonsense readthrough (7/72) and nearly twice canonical splice (9/72); the any-allele ordering is partly the A-against-B ordering (section 5.1).
- **ADV-617's recommendation not to reopen splice-modulating strategies:** it survives on this denominator for the canonical and non-canonical classes (section 5.3); the one non-canonical subgroup that exists is two homozygous families found only in genome-era work.
- **No rank, qualification or evidence label changed; no commit candidate written; nothing propagated.** A dated line on RP-015 is **not** owed: the denominator adds a population statement and changes no sentence there. Portfolio rows RP-063 and RP-064 receive the pointer to this file.

## 12 · What I checked, beside what I infer

**[checked] hashes of the held inputs (sha256 prefixes):** Oliver Table S1 `7825f659c03c`; Piard Supplement 1 `8fca3cff5489`; Piard Supplement 3 `f624234ee978`; Cells 2021 Table S1 extract `4cefb752b229`; Oliver 2023 PMC xml `780f42de9b39`; Sukkar 2022 xml `b199ddb48050`; Yang 2022 EIMFS xml `1f7246194d9b`. Kocaeli 2026: [PubMed record 42092735 and PMC13378201](https://doi.org/10.1111/jpc.70401), read through the PubMed tool on 2026-12-18; homozygous, both parents reported as carriers.
**[checked] A-side reproduction:** nonsense 15/42 and 7/42, canonical splice 13/42, as in ADV-616 and ADV-617. **[checked]** no allele string in set B contains the exon-9 acceptor position.
**[inferred]** the class assignments of out-of-frame deletions where only exon numbers were given; the lineage groups; the ascertainment directions of section 6.
