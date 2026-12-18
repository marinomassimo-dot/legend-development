# ADV-623 — What does the held Riva 2022 fibroblast RT-PCR say about the c.790C>T (p.Arg264*) transcript, and does any other held source add transcript data on a WWOX stop allele?

**Window:** SCI, bounded, started by ADV. **Date:** 2026-12-13. **Branch:** `task/sci-adv623`. Public sources only; the unit is the independent family (never lanes, parents, controls or technical replicates). No dose, regimen, reagent or bench step; no contact; nothing here is medical advice. Labels: **[WWOX datum]**, **[other model]**, **[hypothesis]**.

---

## 0 · Prediction and decision rule — FIXED 2026-12-13 BEFORE the Figure 1 image and the Methods/Results RT-PCR text were opened

*(Disclosure of what had been read first: ADV-622 §7 row 3 (the claim to test); the existing dossier `fulltext_dossiers/PMID35573960.md` and the receipt ledger entries for this PMID, which state that Figure 1C "carries a full-length-sized product, which can only come from the stop allele", "nothing is quantified and NMD was not tested". Figure 1 is not persisted in `files/` (panel B has portraits); the held PDF `files/fulltext/adv255_sci_20261125/PMID35573960_PMC9100683_bucket.pdf` and the held JATS XML exist. No content search of other held sources has been done yet.)*

**Informative-for-the-NMD-decision rule (all three required):**
- (a) at least 2 independent individuals or families carrying a stop allele are shown (parents, controls and lanes of one child do not count; the child and its parents are one family);
- (b) a comparator allele or control is in the same panel, so the stop-allele signal can be read against something;
- (c) a quantity, or an unambiguous band-intensity statement (in text or legend), exists for the stop-allele product.

Otherwise the verdict is **"detected, not informative for the order decision"**.

**Prediction (stated before reading):**
1. Riva 2022 fails (a): one family, one affected child (n = 1 independent family). Expected verdict: detected, not informative.
2. The "full-length-sized product" in the child's lane is a band on an agarose gel without quantification; the legend says nothing about intensity; no NMD block was used; whether the deletion-allele product and the stop-allele product are both seen is readable from the gel only qualitatively.
3. A content search of other held sources will find no transcript-level measurement of a WWOX stop allele in a second family (the ADV-616 statement "NMD never measured on any WWOX allele" stays true). If a held source does show one, it will be a splice allele, not a stop allele.
4. Therefore the 2-of-9 ADV-622 order result is not moved; ADV-622's decision (letter of the rule governs, no laboratory contact) stands. What changes is only the wording: "stop-allele product detected once in one family, not quantified" replaces "unquantified, material not identified".

**What would falsify the prediction:** a held source showing at least 2 independent stop-allele families with a comparator and a stated intensity or ratio.

**Stop rule:** if Figure 1 cannot be read from the held files and no open-access copy exists, say so and stop; no PDF request to anyone.

---

## 1 · Question

Does Figure 1C (and the text) of Riva 2022 (PMID 35573960, PMC9100683) allow a semi-quantitative reading of the c.790C>T (p.Arg264*) transcript against the other allele or controls, with the independent family as the unit? What exactly is shown? Is it enough to move the NMD decision of ADV-622, or only "detected, not quantified"? Is there any other held source with transcript-level data on a WWOX stop allele?

## 2 · What was done

- Read from the held JATS XML (`files/fulltext/PMID35573960_Riva2022_PMC.xml`, sha256 `e74bfe47…dc2dd98868a39094fba51c4ddc`, unchanged since the 2026-10-03 complete read): Methods (RT-PCR paragraph), Results (genetics paragraph), Figure 1 legend.
- Looked at **Figure 1C** (gel) and 1E/1F (DNA qPCR, array-CGH) in the held PDF `files/fulltext/adv255_sci_20261125/PMID35573960_PMC9100683_bucket.pdf` (sha256 `d081399d…`), by extracting the embedded page-3 figure and cropping to the gel and DNA panels. The crop was written to the job tmp directory only; panel B (patient portraits) was not opened and nothing was persisted in the repository. The figure is open access (Frontiers, PMC), so the stop rule was not triggered.
- Content search of the held full texts (`files/fulltext/`, 1283 entries): (i) every file with WWOX and NMD / nonsense-mediated / cycloheximide / emetine (37 files, WWOX-relevant ones read in context); (ii) every file with ≥15 WWOX mentions plus RNA terms (RT-PCR, cDNA, qPCR, mRNA level) plus stop-allele terms plus patient-material terms (49 files, the plausible ones read in context). Also the repository census `analysis/wwox_nmd_assay_census_20260922.md` §4 (transcript sub-census T-1…T-10).

## 3 · What Riva 2022 Figure 1C shows (unit: independent families = 1)

**Method [WWOX datum]:** endpoint RT-PCR, primers exon 4F / exon 7R across exon 6, "TaKaRa LA Taq", **33 cycles**, agarose gel; RNA "from fibroblast extracts of patient and unaffected parents and age-matched neurotypical control" (Methods, Agarose Gel Electrophoresis). One gel, one lane per individual: Pt, Mo, Fa, Ctrl (+ ladder). No replicate lanes, no loading control, no densitometry, no NMD block (no cycloheximide, emetine or other perturbation anywhere in the paper), no qPCR on RNA (the qPCR in Figure 1E is on **DNA**, exon dosage).

**Genotype [WWOX datum]:** proband = c.790C>T (exon 7) on one allele + 84.8 kb deletion of exon 6 only on the other, each inherited from a different parent. Lane Mo = the stop-allele carrier parent; lane Fa = the deletion-carrier parent (Figure 1E: exon 6 dosage ≈ 0.5 in the proband and in the deletion carrier, ≈ 1.1 in the stop carrier).

**What the lanes show (my reading of the image; nothing in the paper states it):**

| Lane | Alleles | Upper "Wt"-size band (exon 6 present) | Lower "del" band (exon 5→7, 89 nt shorter) |
|---|---|---|---|
| Pt | stop (c.790C>T) + exon-6 deletion | **present but faint** | **clearly stronger than the upper band** |
| Mo | stop + normal | strong single band | none |
| Fa | normal + deletion | strong | **weaker than the upper band** |
| Ctrl | normal + normal | strong single band | none |

Allele assignment follows from the genotype: in the proband the exon-6-containing product can only come from the stop allele (the other allele lacks exon 6); the shorter product only from the deletion allele.

Text/legend statement: "RT-PCR by fibroblasts showing that the proband and his father had the same product pattern. Arrows indicate the Wt product and deleted one." Results: "the proband and his father had the same deleted exon 6 fragment … fusing exon 5 and 7". **The paper says nothing about the intensity of the exon-6-containing product in the proband, does not name it as the stop allele, and makes no statement about NMD.** Legend and text state a *presence* pattern only.

## 4 · Verdict against the pre-fixed rule (§0)

| Criterion | Met? | Basis |
|---|---|---|
| (a) ≥ 2 independent families/individuals with a stop allele | **NO** | one proband; mother carries the same stop allele but is the same family and her lane cannot separate stop from normal allele. n = **1 family** |
| (b) comparator allele or control in the same panel | yes | the deletion allele in the same lane; father and mother lanes; age-matched control |
| (c) quantity or unambiguous intensity statement | **NO** | no number, no densitometry, no text statement; the visible fainter upper band is an eye reading of one endpoint gel |

**Verdict: detected, not informative for the order decision** (fails (a) and (c)). Prediction 1 and 2 of §0 confirmed.

## 5 · What holds and what does not

**Holds (WWOX datum, n = 1 family):** the stop allele's exon-6-containing transcript is detectable in patient fibroblasts at 33 PCR cycles; the deletion allele gives an exon 5→7 fusion product (Sanger, Figure 1D) in the same cells; the DNA dosage is as stated.

**Visible but not usable as a measurement (hypothesis):** in the proband lane the stop-allele band looks fainter than the deletion-allele band, although the shorter product is the one expected to amplify more efficiently in a competitive end-point PCR, and although in the Fa lane (normal + deletion) the longer, normal-allele band is the stronger. Read at face value that points to a *lower* steady-state stop-allele product than the deletion product; it is also compatible with a lower product of the stop allele than the normal allele, since the proband upper band is fainter than that of the Fa, Mo and Ctrl lanes. It does not separate NMD from lower transcription, unequal input, primer-site or PCR-plateau effects: 33 cycles is likely near plateau for the strong lanes, there is no input normalisation, and a single image has no variance.

**Does not hold:** any ratio, any statement that the stop allele is degraded, any statement about the order of stop versus splice routes.

**Rival explanation [hypothesis]:** the faint upper band is a PCR competition artefact (the 89-nt-shorter template wins in a shared reaction) and says nothing about steady-state abundance of the stop allele; the same artefact would also explain the father's lane only partly, since there the longer product wins.

## 6 · Other held sources with transcript-level data on a WWOX stop allele

**Scope update, 18 December 2026.** The search result below records the 13 December review. [Census entry T-12](WWOX_T12_source.md) adds a qualitative stop-bearing cDNA observation at c.864G>A in a different cell system (PMID 42397075). The observation does not replicate the c.790C>T result. Neither source quantifies an allele-specific response to NMD inhibition. The decision in section 7 stands.

By content search (§2): **none found.** The held items that touch transcripts or NMD for WWOX are not stop alleles:

| PMID | Allele class | What is shown | Unit | Bearing |
|---|---|---|---|---|
| 30362252 Davids 2019 | homozygous exon-6 deletion (UPD16), **not a stop** | 4 junction qPCRs in patient fibroblasts: exon 5–6 not detected, exon 7–8 "negligible", exon 1–2 decreased; text infers NMD of the two long transcripts | 1 family | same exon-6-out-of-frame product class as Riva's deletion allele; supports, at n = 1, that a transcript missing exon 6 is low in fibroblasts [WWOX datum] |
| 30853297 Weisz Hubshman 2019 | splice c.517-2A>G (exon 6 skipped, 504 vs 593 bp), **not a stop** | blood cDNA: homozygote shows only the skipped band; qPCR exon 8–9 vs GAPDH, 1 patient vs 12 controls, P = 0.0003; text suggests NMD | 1 family (12 controls are not families of patients) | low total mRNA in the exon-6-skipped homozygote, no NMD block [WWOX datum] |
| 32581702 Iacomino 2020 | c.790C>T homozygous, fetal brain | **no RNA taken**; NMD only as a possibility in the Discussion | 1 family | no transcript data (census T-8, re-confirmed by text hit) |
| 27495153 Elsaadany 2016 | W44X | NMD "predicted"; no RNA | 1 family | none |
| 29808465 Johannsen 2018 | missense, fibroblasts, qPCR + western | not a stop allele | 1 | not transferable |
| 33916893 Aqeilan 2021 | review | NMD inhibition mentioned as an idea for splice-site cases | — | none |

Riva 2022 is therefore, among held sources, the **only** one with an RNA-level product of a stop allele, and it is not in the repository's NMD census (T-1…T-10), which was written before this paper was read. It should be added as T-11: *c.790C>T + exon-6 deletion; fibroblast endpoint RT-PCR; detected; not quantified; no NMD arm; n = 1 family.*

Not searched: closed or unheld literature (no new PubMed sweep was run in this window; the ADV-622 sweep of 2026-12-13 found 3 records, none a perturbation assay).

## 7 · The decision it changes

**ADV-622's decision does not move.** The 2-of-9 order result stands, the letter of the pre-fixed rule governs, and no laboratory contact follows. What changes is the wording and one fact in the record:

1. ADV-622 §7 row 3 ("stop-allele product visible, unquantified") is replaced by the stricter statement: **"detected in 1 family, one endpoint gel, no quantity, no NMD arm; fails the pre-fixed informative rule (a) and (c)"**.
2. The NMD question for c.790C>T is **not** partly answered by existing data. At most the image is a weak, hypothesis-level hint (stop-allele band fainter than the deletion-allele band in one gel) that can be compared with Davids 2019 and Weisz Hubshman 2019 (exon-6-absent transcript low) only as a pattern in 3 independent families, none with an NMD block.
3. For a future design: Riva's proband already shows that this compound heterozygote (stop + exon-6 deletion) has both alleles separable by size in one RT-PCR, which is the property a two-allele NMD design needs. That is a design fact about the material, not a data fact, and it does not by itself justify a contact (Foundation bar, RP-062).

## 8 · Next step

None required inside this window. If the operator ever reopens the NMD question, the first action remains the one ADV-622 fixed; this result adds only the T-11 row and the corrected wording. A receipt for this question-driven reread was recorded (see below).
