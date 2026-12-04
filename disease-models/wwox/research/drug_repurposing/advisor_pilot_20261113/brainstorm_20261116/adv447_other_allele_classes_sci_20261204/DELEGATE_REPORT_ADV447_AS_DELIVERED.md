# ADV-447 blind reader report (as delivered)

Hypothesis-level reading. Not medical advice. Read: the brief, `TABLE_OTH_TYPES_ADV447.md` and `CITED_LINES_ADV447.md`, nothing else. No dose, amount or individual-level detail.

Scope limit that colours everything below. The cited lines quote none of the CV counts (the `OUTPUT_CLASSIFY_V2` file is named, not quoted), none of the PIA phenotype subset counts (`OUTPUT_SUBSET_COUNTS` is named, not quoted), and only the OTH column of the ADV-423 matrix (no DEL, MWW or MSD column, no text of L03, L04, L05, L07, L08, L12). Every CV count and the phenotype counts are therefore CANNOT BE CHECKED against the cited lines. Where I could recompute from what is printed, I did.

## 1. Arithmetic

| Item | Table | My number | Result |
|---|---|---|---|
| 14 = 10 + 3 + 1 | 14 | 14 | MATCH |
| 45 of 200 | 22.5% | 22.5% | MATCH |
| 38 of 200 | 19.0% | 19.0% | MATCH |
| 38 = 45 - 3 - 3 - 1 | 38 | 38 | MATCH |
| 73 = 47 + 26 | 73 | 73 | MATCH (the 24 of 26 is uncheckable) |
| 80 = 36 + 26 + 18 | 80 | 80 | MATCH |
| PIA 36 = 18 x 2; ALB 18 = 9 x 2 | | | MATCH |
| OLI 26 = 13 patients x 2 | 26 | The printed OLI type breakdown sums to 8+3+3+2+6+1+1 = **24** slots in 12 entries. 26 is reached only by counting the brother pair's entry twice (24 + 2). | MATCH only under that assumption; otherwise MISMATCH (24). The pair carries the same alleles, so slots are not independent. With 24 the share is 7 of 78 = 9.0%. |
| 7 of 80 = 8.8% | 8.8% | 8.75% | MATCH |
| 7 = 4 + 2 + 1 (PIA S1 in-frame) | 7 | 7 | MATCH |
| PIA S1 class sum | 36 | 14+7+5+4+3+2+1 = 36 | MATCH |
| 6 patients = 3 + 2 + 1 | 6 | 6 | MATCH (assumes each entry is a different patient) |
| 3 patients carry 4 slots, one homozygous | | 2 + 1 + 1 = 4 | MATCH |
| PIA 29 = 10 + 19 | 29 | 29 | MATCH |
| 14 of 27 families | 52% | 51.9% | MATCH |
| S1 class totals 28+23+14+14+9+2 | 90 | 90 | MATCH |
| 28 of 90 | 31.1% | 31.1% | MATCH |
| Literature CNV alleles exons 6 to 8: 5 + 1 | 6 of 10 CNV | 6 | MATCH |
| T4 8 = 5 + 1 + 2 | 8 | 8 | MATCH |
| T8 deep intronic 241 = 1+7+2+228+3 | 241 | 241 | MATCH |
| T8 splice-region 22: 1 P/LP + 16 VUS | | 17 shown, 5 unlisted | CANNOT BE CHECKED (not claimed as a sum) |
| T9 synonymous 235 = 0+4+5+225 | 235 | **234** | **MISMATCH by 1** (one record unlisted, probably "none") |
| T10 5' UTR 8 = 0+2+6 | 8 | 8 | MATCH |
| T10 3' UTR 33 = 0+3+1+28+1 | 33 | 33 | MATCH |
| Exon lengths: exon 6 = 89, exon 7 = 186, exon 8 = 265, 6 to 8 = 540 | | 89+186+265 = 540; 540/3 = 180; 186/3 = 62 | MATCH |
| Residues 173 to 352 = 180; 203 to 264 = 62; 414 - 62 = 352; 414 - 113 = 301 | | all hold | MATCH |
| Exon 5 = 107 nt out of frame; exons 3 + 4 = 58 + 179 = 237 in frame; exon 7 the only exon in frame when skipped alone | | holds (exon 1 107, 2 65, 3 58, 4 179, 5 107, 6 89, 8 265 all not multiples of 3) | MATCH |
| About 20 kDa and about 7 kDa | | 180 and 62 residues at about 110 Da each give about 19.8 and 6.8 kDa | MATCH |
| T1 "1 A + 8 C = 9 lines" | 9 | L06 A; C = L02, L03, L04, L05, L07, L08, L11, L12 = 8 | MATCH |
| "against 2 in the matrix" | 2 | matrix reach: L02 C + L06 A = 2; 9 of 11 U (L03, 04, 05, 07, 08, 09, 10, 11, 12) | MATCH |
| Section 4: "re-codes 8 C cells" | 8 | L02 is **already C** in the matrix, so 7 cells are new C cells (U to C). The measurement would resolve all 8 C cells, but "re-codes 8" mixes the two senses. | MATCH on the 8, with a wording defect |
| Derived check not printed by the table: T1 14 + T2 2 + T3 8 + T4 8 + T5 2 + T7 1 + T8 2 + T11 1 | | 38 = OTH proper 38 | MATCH, but the table never prints this reconciliation |
| "Commonest by every count above" | | See section 4 | Not arithmetic; fails on all-record counts |

Hypergeometric check of my own (not in the table): if the 7 in-frame slots were spread over the 80 slots at random, the chance that all 7 fall in the 36 PIA slots is C(36,7)/C(80,7), about 0.0026. Slots are not fully independent, so read it as a heterogeneity flag, not a test.

Verdict: the printed arithmetic is sound except the synonymous total (234 vs 235), the OLI 26 vs the printed 24 (true only if the brother pair is counted twice), and the "re-codes 8 C cells" wording (7 are new).

## 2. Support (cited lines only)

S = SUPPORTED, P = PARTLY SUPPORTED, N = NOT SUPPORTED, C = CANNOT BE CHECKED. Columns: Type / Counts / Phenotype / Consequence / Lines. Reasons for every P and N follow the grid.

| Row | Type | Counts | Phenotype | Consequence | Lines |
|---|---|---|---|---|---|
| T1 | S | P | P | P | P |
| T2 | S | P | S | S | P |
| T3 | P | P | S | P | N (in part) |
| T4 | S | C | S | S | P |
| T5 | S | P | S | P | P |
| T6 | P | C | S | S | S |
| T7 | S | P | S | S | C |
| T8 | P | P | S | S | N (in part) |
| T9 | S | C | S | S | S |
| T10 | S | C | S | S | S |
| T11 | S | P | S | S | S |
| T12 | S | P | S | S | S |

Reasons.

- **T1 counts (P).** PIA 4 + 2 slots, 3 + 2 patients, one homozygous, PIA text "deletion (five alleles)", S1 4 observations: SUPPORTED by PIA-S1, PIA-text and S1. CV 10 / 3 / 1 / 14: CANNOT BE CHECKED (output file not quoted). The exons 3 + 4 record is in frame by exon-map arithmetic, but the record itself is not quoted.
- **T1 phenotype (P).**
  - The 5/6, 6/6, 5/6, 4/6, 5/6 and 2/2 counts are CANNOT BE CHECKED (PIA-S1 says only that SCI produced them).
  - "No cohort prints a phenotype for the type" is supported by "the paper prints no such table".
  - The DSD item is attributed to WH, but the cited WH abstract says nothing about DSD. The DSD sentence is in PIA-text: "first associated with DSD in a young male patient". The word "46,XY" appears in no cited line.
  - The six-patient set includes the duplication patient (T2), while T2 says "none printed".
  - Except for the exon 7 pair, the table does not say that the other allele of these patients is unstated. The severity may come from that other allele.
- **T1 consequence (P).**
  - Supported: cDNA M (WH: "exon 5 being spliced directly onto exon 9", "maintained the reading frame") and protein N (PIA "predicted", S1 "not based on experimental evidence").
  - "No protein measurement for this allele found" ignores the [AB] line. In it a tumour-transcript study did not see products of aberrant transcripts, and the census says an N-terminally intact internal-deletion product "would have been visible". That is not the germline allele, but it is the closest existing observation and the table does not mention it.
  - "Keeps WW1, WW2" is CANNOT BE CHECKED (no domain coordinates are cited). "SDR largely missing" is supported by PIA-text.
- **T1 lines (P).** L06 A, L02 C, L09 X, L10 X and L11 C are consistent with the quoted M423 texts. L03, L04, L05, L07, L08 and L12 are CANNOT BE CHECKED (no text cited).
- **T2 counts (P).** PIA 1 slot and the one-allele duplication are supported. CV 2 is not checkable.
- **T3 type (P).** The row says it "removes no whole coding exon", yet it holds OLI's exon 5 duplication, a whole-exon, out-of-frame (107 nt) duplication. Section 1 excludes "3 out-of-frame exon duplications that behave like frameshift" from OTH proper. The same kind of event is classified opposite ways.
- **T3 counts (P).** The OLI items are supported ("five CNVs ... two ... of uncertain pathogenicity", intron 3 and 4 deletions, exon 5 duplication in brothers). CV 7 + 1 and the VUS, B/LB counts are not checkable.
- **T3 consequence (P).** OLI says RT-PCR "suggested" a benign intron 3 deletion, exon 5 skipping, and premature termination. The table says "gave ... no effect" and "null-like by measurement". The transcript was measured; "null-like" and "premature termination" are inferences from sequence, and no protein was measured.
- **T3 lines (N in part).** See section 3.
- **T4 counts (C).** All CV, including "7 of the 8 ... past the last 3' UTR position". The stop codon sits in exon 9 (c.1243 to 1245), so removal is arithmetically supported.
- **T4 lines (P).** L11 and L12 are U although a stable product to residue 352 is predicted. Under T1 the same condition gives C.
- **T5 counts (P).** The two P records (single submitter each, ataxia and DEE labels) and 0 cohort slots are supported. The cross-reference "not found after (section 4)" is **dangling**: section 4 has no search. The search evidence is in [PM] (a), (b), (f): title/abstract and held-file only.
- **T5 consequence (P).** Methionine positions 114, 158, 180 and the 301-residue figure are supported by [MET]. "Both WW domains lost" is CANNOT BE CHECKED.
- **T6, T7.** Only one T6 record (VUS) and one T7 record (P) are quoted. The other VUS counts are CANNOT BE CHECKED. T7 "others as MSD" is CANNOT BE CHECKED (the MSD column is not cited). T7 cohort 0 rests on class labels only. A codon deletion could be filed under "missense" or "in-frame" by a cohort.
- **T8 type (P).** "Beyond +6 or -3, or at +3 to +6 and -3" names -3 on both sides and cannot be applied as written.
- **T8 counts (P).** The two quoted records are supported, and intron 5 = 220 kb is supported by PIA-text. The rest is not checkable.
- **T8 lines (N in part).** L09 X and L11 X are not supported by the quoted rules. See section 3.
- **T11 (P on counts).** The SIRPG-WWOX quote is supported. "No WWOX disease phenotype stated there" is CANNOT BE CHECKED (only one sentence is quoted). The CV t(5;16) record is not checkable.
- **T12 (P on counts).** OLI 0 hits, the S1 class list, the PIA class list and "no other type" for ALB are supported. CV 0 is not checkable. [PM] (c) shows one hit, about other genes, which fits "no WWOX case".

Verdict: the type, phenotype and consequence columns are mostly sound where the cited lines reach them. The counts column leans on CV and phenotype outputs that are not in the packet. The weak cells are the T1 DSD attribution (WH vs PIA, "46,XY"), the omitted [AB] non-detection, the T3 "by measurement" wording, the T3 vs CV classification of out-of-frame exon duplications, the dangling "section 4" reference, and the T8 lines.

## 3. Matrix logic

The OTH column of the matrix: L01 X, L02 C, L03 to L05 U, L06 A, L07 to L12 U. The only rule texts available are L02 (interference by a residual product "is an inference, not a test"), L06 (A in every class), L09 ("X ... (no stop codon)"), L10 (only exon 7 keeps the frame; its skip gives a 352-residue product, function unmeasured) and L11 ("Needs a retained protein").

**T1.** Consistent with the rules.
- L06 A: consistent with the matrix. L02 C: consistent, since the named property is residual-product behaviour. L09 X: consistent (no stop codon is created). L10 X for the genomic deletion: consistent (no pre-mRNA target).
- L11 C and L12 C "only if a stable product exists": consistent with "needs a retained protein".
- L03, L04, L05, L07, L08 C: a single named property (product absent, inert or interfering) is applied to five lines whose texts are not cited. Not checkable. If a line truly presumes a null, C is the right code while null-ness is unmeasured.
- Observation the table does not use. The exon 7-deleted product is the same 352-residue product that L10 calls "unmeasured". So the T1 measurement and the phenotype of the exon 7 patients bear on L10's premise too, even though L10 is X for T1 itself.

**T3.** Not internally consistent.
- Coding "as DEL" cannot be checked, because the DEL column is not cited.
- L09: the DEL rule is X "(no stop codon)". The exon 5 duplication is reported to give **premature termination**, so a stop codon exists. L09 should not be inherited as X for that allele. I would code it U or C.
- L02 A: T4 and T5 code L02 C because a residual product is not excluded, and L02's own text says interference is "an inference". T3's null-likeness is an RT-PCR transcript result with no protein measurement. The same condition applies, so I would code L02 C for the exon 5 duplication (and for the intron 4 deletion until a protein result exists).
- L04, L07, L08 C: no named unmeasured property is given, so the C code has no stated condition. L03 and L05 A is not argued either.

**T5.**
- L06 A, L02 to L08 C ("null-like unless reinitiation gives a product"), L09 X (no stop codon) and L10 X are consistent.
- L11 and L12 are coded U, but T5 itself names the property (reinitiation at residue 114, 301-residue product). Under the T1 usage that is C, not U. I would code L11 and L12 C.

**T8.**
- L06 A and L10 C (pseudoexon yes or no) are consistent.
- L09 X is not. L09's X rests on "no stop codon", and the T8 outcome is RNA that the row itself calls unmeasured. A pseudoexon or exon skip can create a stop codon. I would code U or C.
- L11 X is not. "Needs a retained protein", and a partial splicing effect (the +5 splice-region record especially) could leave a retained protein. The row codes L02 to L08 as C on "RNA outcome unmeasured", yet X on L11 on the same unmeasured outcome. I would code L11 C.
- L12 is missing from the T8 list.
- The splice-region record c.605+5G>A is a donor-region variant, and the table does not say why it belongs under OTH and not a splice class.

**T4 (not asked, same defect).** L11 and L12 U beside a predicted product to residue 352.

Verdict: T1 is consistent with its rule. T3 (L09, L02, unexplained C cells), T5 (L11 and L12 U against T1's C) and T8 (L09 X, L11 X, L12 absent) each break the "C if a named unmeasured property decides it, X only if the rule excludes it" principle that T1 follows.

## 4. Inference

**Is T1 the "commonest type by every count above"?** Only in a narrower sense, and the sentence overstates.
- Among P/LP ClinVar records (14 vs 8 vs 8, with a single subtype 10 vs 8 vs 8) and among cohort slots (7 vs 0 to 1), T1 leads.
- By all-record counts above, T8 deep-intronic (241) and T9 synonymous (235) exceed T1's 24 (14 + 8 + 2). "By every count" is false; it should say "commonest pathogenic-class type".
- T1 is a lump of three different alleles (exons 6 to 8, exon 7, exons 3 + 4). Its lead over T3 and T4 shrinks if rows are split, but exons 6 to 8 (10) still leads.
- The cohort evidence is one series: 7 of 7 slots in PIA, 0 of 26 in OLI (which did detect whole-exon deletions) and 0 of 18 in ALB. Hypergeometric about 0.003 for that clustering.
- The ClinVar count is records. The table itself says one event may carry several records.

**Do the "two cheapest measurements" follow?** No. The section says "cheapest" but gives reasons that are counts, a known cDNA, an existing antibody and re-coded cells. No cost is compared against T3, T4 or T5.
- T5 (two records, a simple N-terminal-loss reporter and a Western blot) re-codes about 6 to 8 cells and looks at least as cheap as T1.
- T1 as worded needs "cells that carry only" the deleted allele, which is not the cheapest route. An expression construct of the deleted cDNA would be cheaper but would not test the allele.
- T8 needs patient RNA (likely unavailable) or a minigene covering a variant 33.8 kb from the nearest exon, and it rests on one single-submitter record.
- "Three independent records of the exons 6 to 8 allele ... in the cohorts" is not supported: 3 patients, one homozygous, one series, no family structure given.
- "The cDNA is already known in frame" rests on one carrier (WH); RNA was unavailable in 16 of 18 PIA entries.
- [AB] is cited but not used: a prior non-detection of internal-deletion products in a tumour setting. It should be reported as partial prior evidence.

**Strongest alternative reading (T1 is not the best row to open).**
- The cluster of exons 6 to 8 events comes from one series and from a region with huge introns (220 and 780 kb) that harbour translocation breakpoints (PIA-text). So the events may be recurrent, with few independent origins.
- Heterozygous carriers (the WH mother and the parents) are described without disease. The homozygous patient is the only one whose phenotype speaks for the in-frame allele alone.
- The severe phenotype counts (not walking 6/6) come mostly from compound heterozygotes whose other allele is out of frame or unknown. So the severity need not reflect the in-frame allele.
- The antibody non-detection in [AB] already suggests no stable product, so the "band absent = null" outcome may be the likely one and would change little (the DEL coding applies). Then T3 (RNA already measured) or T5 (two records, unmeasured reinitiation) is the better opening.

**What would distinguish the two readings.**
- The number of independent families or breakpoints behind the 10 ClinVar records and the 3 PIA patients.
- A population frequency of the exons 6 to 8 deletion (table says gnomAD was not consulted).
- The genotype and phenotype of the one homozygous patient against the compound heterozygotes.
- The protein result itself: a band present supports opening T1; band absent makes T1 a null, which is already coded in the DEL column.
- A cost comparison with T5.

Verdict: "commonest" follows only if restricted to pathogenic-class counts and read as one series; "cheapest" does not follow from anything printed and is not compared with T3 or T5. T1 can reasonably be the first question for its link to L10, but the table gives a different reason.

## 5. Overreach

1. "Commonest type by every count above" (section 3). False against the 241 and 235 record counts.
2. "Three independent records of the exons 6 to 8 allele exist in the cohorts" (section 4): independence, family structure and "records" are not in the cited lines.
3. "The cDNA is already known in frame" (section 4): one carrier measured, other alleles not.
4. T1 phenotype counts under the heading "Phenotype said by the cohorts for the type" while the same cell says no cohort prints one. Counts are SCI's, include the duplication patient, and 6/6 and 5/6 rates are attached to patients most of whom carry another, mostly unstated, allele. The caveat "counts not rates" and the exon 7 note do not cover this.
5. DSD: the report is attributed to WH, 46,XY is not in a cited line, and PIA frames it as one young male patient. The association is from n = 1 and the table's UNKNOWN (c) correctly keeps it open.
6. T3 "null-like by measurement" and "gave ... no effect" from RT-PCR results that OLI says "suggested". The table promotes transcript findings to a null, and codes L02 A on it.
7. T3 lines "behave as DEL column" for an allele with a premature stop.
8. T8 L09 X and L11 X: no cited rule gives X for an unmeasured RNA outcome.
9. Section 4 "re-codes 8 C cells at once": 7 are new; and the C codes of L03 to L08 rest on a premise that no cited line states.
10. T5 "both WW domains lost" and T1 "keeps WW1, WW2": labelled P, but domain coordinates are not in the packet.
11. T5 "not found after (section 4)": reference to a section that has no search.
12. The "OTH proper 38" includes T11 and the +5 splice-region record and excludes three out-of-frame exon duplications "that behave like frameshift", while T3 keeps OLI's out-of-frame exon 5 duplication: the same event class is treated two ways.

The items that are properly labelled and do not overreach: the P marks on T2, T4, T5, T11, the "counts of 6, 3 and 2 patients are not rates" caution, and the second-hand flag on S1.

Verdict: there is no dose, causal or rate claim from 2 or 3 patients stated outright. The overreaches are in inference words ("commonest", "cheapest", "independent", "by measurement", "known in frame") and in two codings (T3, T8).

## Fix first

(1) Rewrite the T1 "commonest" and "cheapest" sentences: restrict to pathogenic-class counts, say the cohort evidence is one series (0 of 44 slots elsewhere), drop "independent", use the [AB] non-detection, and compare cost against T5 and T3. (2) Recode T3 (L09, L02, unexplained C), T5 (L11, L12 as C) and T8 (L09, L11, add L12) by the one rule T1 follows, and treat OLI's exon 5 duplication and CV's out-of-frame exon duplications the same way. (3) Correct the attributions and slips: DSD and "46,XY" to PIA not WH; separate T1 from the duplication patient in the phenotype counts and say the other alleles are unstated; OLI 26 vs 24 (brothers); synonymous 235 vs 234; "re-codes 8" vs 7; the dangling "section 4"; the T8 definition with -3 twice.
