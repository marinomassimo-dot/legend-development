# ADV-370 predictions, fixed 2026-12-02 BEFORE any abstract or metadata of the nine was opened (SCI)

Basis available when fixed: titles only (registry catalogue lines), ADV-367 section 1, and the held RNA file
`analysis/splice_allele_rna_evidence_20260922.md` (which already holds 22071891 as B-1, abstract depth, and lists
11896615 as an oncology record). Nothing else was read.

## Predictions

1. **The two records most likely to hold an RNA datum on a human WWOX variant:** PMID 31056747 (title: "aberrant
   transcripts of WWOX" in a germline-mutation case) and PMID 22071891 (multi-exon deletion; held already as B-1 with a
   patient cDNA statement). Third in line: 25403906 (whole-exon deletion; RT-PCR is plausible but not named in the title).
2. **No abstract of the nine will settle the RNA outcome of any allele that bears on c.410G>A or on the exon-5 region.**
   I expect this with high confidence (about 85 percent, a stated belief, not a measurement). The only exon-5-adjacent
   statement I expect is the held one (exon 5 spliced onto exon 9, 22071891), which shows that the exon-5 donor works in a
   deletion allele; it says nothing on the exon-5 ACCEPTOR where c.410 sits.
3. **Compound-heterozygous clinical case reports (31669195, 32037574, 34034642) and the genotype-phenotype review
   (25411445) will report DNA-level variants only** (exome or Sanger of genomic DNA, ACMG-style in-silico), with no RT-PCR.
4. **11896615** (breast tumours, 2002) holds an RNA datum, but on tumour-derived alternative transcripts, not on a
   germline variant; its bearing on P1 is none, on the transcript-census (isoform structure) small.
5. **27121845** (consanguineous Arab families, three genes) is exome-level; no RNA.

## Two readings per group, one separating observable, one counterexample

| Group | Reading 1 (lean) | Reading 2 | Observable that separates | Counterexample to reading 1 |
|---|---|---|---|---|
| Clinical case reports and exome series (31669195, 32037574, 34034642, 27121845, 25411445) | DNA-level only: the abstract names HGVS variants and phenotype, no transcript assay | one of them did RT-PCR on a splice-adjacent or exon-boundary variant and says so in the abstract | the words RT-PCR, cDNA, mRNA, transcript, minigene, splicing in the abstract or in the structured metadata | an abstract sentence reporting a transcript product for a named allele |
| Deletion and transcript records (31056747, 25403906, 22071891) | at least one RNA datum on a deletion or truncating allele, none on a missense or exon-5 acceptor allele | the RNA datum covers exon 4/5/6 junction in a way that constrains the exon-5 acceptor | the exon boundaries named in the product (which exons are joined) | a joined product that includes the exon 4 to exon 5 junction in a patient allele carrying an exon-5-adjacent change |
| Oncology transcript record (11896615) | the transcripts are tumour-specific alternative isoforms; no germline-variant claim | the isoform structure (exons joined) is the same as a variant-created product | named exon structure of the alternative transcripts | exon-5 skipping reported as a transcript |

## Ranking rule for manual-PDF acquisition (fixed now)

Rank by what a full text could change for P1 and the held RP-015 note: (a) does the paper print a transcript or RNA
panel (gel, electropherogram, minigene) for an allele at or next to exon 5 (c.410, intron 4 acceptor, exon 5) or an
exon-5-spanning product; (b) does it print an allele for which the existing RNA file states only abstract depth
(upgrade of a held abstract-level datum counts less than a first RNA datum); (c) a paper whose abstract already
shows a DNA-only design ranks last. No numeric score.

## Replicate unit, species, label rules

Every number carried is labelled by record (PMID), section of the abstract or table row, with the unit it counts
(patients, families, tumours, alleles) and species; a negative carries date, query and corpus; an abstract is not a
read; a citing-paper restatement is labelled SECOND-HAND.
