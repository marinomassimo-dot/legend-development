# ADV-369: predictions fixed before any sequence is fetched or any amplicon is computed (SCI, 2026-12-02)

Hypothesis level. Not medical advice. WWOX c.410G>A (p.Gly137Glu) is an allele class; no individual-level detail. No dose, regimen, concentration or exposure figure of any drug.

Written after reading only: the assignment, the held exon table (`splice_allele_rna_evidence_20260922.md` section 2.2, ClinVar-derived, NM_016373.4, plus strand), `missense_splice_reclassification_risk_20260921.md` section 1.4 (second, independent anchor of the same boundaries), ADV-365 section 3, ADV-368 result. No nucleotide sequence of WWOX has been read in this window. The ADV-368 SpliceAI line for c.410G>A (0.02, acceptor gain at +2) was read before this file and is used below.

## 0. Inputs taken from the held table (exon: cDNA span, coding nt)

1: c.1-107, 107; 2: c.108-172, 65; 3: c.173-230, 58; 4: c.231-409, 179; 5: c.410-516, 107; 6: c.517-605, 89; 7: c.606-791, 186; 8: c.792-1056, 265; 9: c.1057-1245, 189 (+ 3' UTR). Exon 5 is c.410-516 = 107 nt; 107 mod 3 = 2. Codon 137 = c.409-411; c.409 is the last base of exon 4, c.410 and c.411 are the first two bases of exon 5.

## 1. Nominal primer layouts (positions in c. numbering of the spliced cDNA; real sequence will move them by a few nt, the sizes are recomputed then, and the predictions below are for THESE nominal positions)

- **Pair A (core, junction-flanking):** forward primer occupying c.350-372 (exon 4), reverse primer occupying c.545-567 (exon 6).
- **Pair B (wide, co-skipping aware):** forward c.190-212 (exon 3), reverse c.640-662 (exon 7).

## 2. Predicted amplicon sizes (cDNA, nt), computed by hand from the exon lengths above

| Product | Pair A | Pair B |
|---|---|---|
| normal (exons 4-5-6 present) | 567 - 350 + 1 = **218** | 662 - 190 + 1 = **473** |
| exon 5 skipped (-107) | **111** | **366** |
| cryptic acceptor 2 nt into exon 5 (first exonic base c.412; the SpliceAI +2 gain; -2) | **216** | **471** |
| exon 6 skipped (-89) | not detected (reverse primer in exon 6) | **384** |
| exons 5 and 6 skipped (-196) | not detected | **277** |
| exon 4 skipped (-179) | not detected (forward primer in exon 4) | **294** |
| exons 4 and 5 skipped (-286) | not detected | **187** |

Stated consequence: a 2-nt difference (216 against 218; 471 against 473) is NOT resolvable on any agarose gel and is marginal for a polyacrylamide gel; fragment analysis at single-nucleotide resolution or Sanger of the product is needed. The 107-nt skipped product (111 against 218) is easily resolved.

## 3. Predicted frame and truncation of the exon 5 skipped product (before any sequence)

P-A. Skipping exon 5 joins c.409 to c.517. Codon 137 is then c.409 + c.517 + c.518, and the downstream reading frame is shifted by +2 relative to the native frame of exon 6 (native codon 173 = c.517-519). Frameshift; the first in-frame stop codon is predicted within 40 codons downstream of codon 137 (the chance of no stop in 40 codons of random sequence is about 0.15, so I expect to be right about 85 percent of the time; a stop later than codon 177 would be a counterexample to the estimate, not to the frame call).
P-B. The product retains both WW domains (codons about 16 to 92 are upstream of codon 137) and ends within about 40 codons of codon 137, so it is an N-terminal fragment of at most about 180 residues.
P-C. By the 50 to 55 nt rule, that stop lies far upstream of the last exon-exon junction (c.1056 | c.1057), so NMD is expected for the exon 5 skipped product (arithmetic, not a measurement; the held record notes that NMD is not absolute: M-3 sequenced a skipped product).
P-D. The cryptic acceptor product at c.412 (2 nt deleted) is also a frameshift and its stop and NMD expectation are the same kind; I do not predict its stop codon position.

## 4. Predictions about the held controls and the ClinVar series (read from the held csv; outcome not measured)

P-E. The ClinVar csv holds, at the same position, c.410G>A (G137E), c.410G>T (G137V), c.410G>C (G137A) and the synonymous c.411G>T (G137=, second exonic base). I predict that all four alter the same first-base acceptor position class, so one minigene can carry the whole series; c.411G>T is the natural second-base control (synonymous at the protein level, so any difference from wild type there is splicing, not amino acid).
P-F. The positive control c.516+1G>A (held, exon 5 loss in patient blood RNA, abstract level) must give the 111 (A) / 366 (B) product; the negative control S318L (c.953C>T, exon 8, held leukocyte negative) is on the far side of exon 5 and in this primer window gives the 218 / 473 product only; a minigene that does not show exon 5 loss for c.516+1G>A has no power to see the class (decision rule, not a prediction).

## 5. Two explanations, a predicted observable and a counterexample, fixed for each readout that will matter

| Observation | Explanation 1 | Explanation 2 | Predicted observable that separates them | Counterexample that would break the separation |
|---|---|---|---|---|
| one band at the normal size for the c.410G>A construct | correct splicing | a 2-nt cryptic product (c.412) co-migrating, or a skipped product removed by NMD | Sanger of the band shows c.409/c.410-c.411 intact (E1) or a clean c.409/c.412 junction (E2); with an NMD block the 111 band rises (E2b) | a mixed Sanger trace that is neither (heterogeneous products; the trace must be read at the mixed base) |
| the 111 band is faint or absent for c.516+1G>A in the endogenous-allele arm | the assay cannot see exon 5 loss | the skipped product is degraded by NMD | a translation-block or NMD-inhibited arm restores the 111 band for c.516+1G>A (E2); the minigene arm shows it without any block (E1 is excluded if it does) | the minigene lacks NMD (the product is not a target for it): the minigene arm cannot test NMD at all |
| a smaller product in the minigene but not in the endogenous allele | a minigene artefact (truncated flanking introns, missing enhancers) | the endogenous allele is spliced differently in the cell | the same variant in the minigene with the longer native flanks and in a second host cell | one host cell only: cell-type-specific splicing cannot be separated from the construct |
| the exon 5 skipped product appears in both the minigene and the endogenous arm | the variant itself disrupts the acceptor | over-expression of the minigene saturates the splicing machinery | wild-type minigene at the same expression gives no skipping; the c.411G>T and S318L-equivalent controls give none | wild-type minigene also shows partial skipping (then the construct, not the variant, drives it) |

## 6. What would make these predictions wrong, stated as rules

- Any amplicon size in section 2 that differs from the size computed from the real sequence at the real primer positions is a mismatch to report; a size that differs only because a primer moved to the real sequence is recomputed, not a failure, but reported as such.
- If the first in-frame stop after the exon 5 skip is later than codon 177, P-A's estimate is wrong; the frame call (+2 shift) stays correct by arithmetic.
- If the fetched cDNA does not reproduce the held exon lengths (107, 65, 58, 179, 107, 89, 186, 265, 189), the held table is wrong and that is the first finding.
