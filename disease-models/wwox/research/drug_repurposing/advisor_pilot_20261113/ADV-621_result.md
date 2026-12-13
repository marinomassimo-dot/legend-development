# ADV-621 (SCI, independent check): recount of the ADV-615 headline numbers

Nothing here is medical advice. Public sources only; no individual-level data of any real person.

## Question

Do the headline numbers of [ADV-615](ADV-615_result.md) hold when the same six public runs
(GSE156243, SRR12453540–45) are counted by a different route? The answer keeps or withdraws the
decision "GSE156243 is not a known *WWOX* RNA null".

## Pre-registration (written 2026-12-13, before any read was downloaded or counted in this window)

**Not blind.** The ADV-615 result, its counts table and two of its short scripts were read first.
The prediction is that the numbers replicate; the rules below fix what would count against that.

**Route (different from ADV-615).** Exact k-mer counting, no mismatches and no genome placement.
- Reference transcript: RefSeq NM_016373.4 from NCBI (ADV-615 used an Ensembl transcript and locus).
- A read is assigned to an exon-exon junction if it contains an exact 24-mer of the spliced
  transcript with at least 8 nt on each side of the junction; to the reference or edited allele if it
  contains an exact 24-mer spanning the cut site with at least 8 nt on each side.
- Alleles are also listed without assuming the edit: every sequence found between a left and a right
  flank of the cut site.
- Gene level: reads holding an exact 31-mer of the transcript, for *WWOX* and for expression-matched
  genes chosen from the deposited GEO count table by wild-type expression alone.
- Normalisation: primary = per million total reads; secondary = median-of-ratios over the matched
  genes counted here, and the deposited table.

**Match rules (fixed now).**

| Claim | Match | Mismatch |
|---|---|---|
| 1. KO/WT 1.35–1.53 | Primary estimate (exons 2–9 reads per million total reads, mean of 4 KO over mean of 2 WT) within 10% of 1.53, or the interval of my three normalisations overlaps 1.35–1.53 **and** the primary estimate is above 1.0 | otherwise |
| 1. conclusion "RNA retained, not null" | ratio above 0.35, or at least one KO library not below the lower WT library (the ADV-615 rule) | ratio at most 0.35 and all four KO below both WT |
| 2. edit | the only frequent non-reference KO allele is a single T insertion at the cut site, and translating it gives a stop at codon 15 | any other allele or codon |
| 2. guide swap | the WWOX-row sequence is absent from the *WWOX* locus and present in the AAVS1 (*PPP1R12C*) locus, and the AAVS1-row sequence is in *WWOX* exon 1 next to a PAM | any of the three fails |
| 3. reads per library | each count within 10% of the reported one; also reported: same gate outcome (allele identity: no more than 1 reference read per KO library and no edited read per WT library; median canonical junction below 10 in at least one WT library) | counts outside 10% are written as number mismatches even where the gate outcome is the same |
| 4. library sizes, 12.4 GB, 14.6 GB | read counts and file bytes within 10% | otherwise; 14.6 GB (a record of one window's transfers) is "cannot-check" unless a log survives |

A claim whose step needs a tool that is not installed is reported as cannot-check. Nothing is installed.
