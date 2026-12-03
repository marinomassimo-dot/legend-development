# ADV-402 G1 addendum: empty-vector bands stated in open user papers, and the published vector-exon primers mapped on rat Ins2 (2026-12-03)

Found by a local sentence scan (`own_checks/size_scan.py`, sentences with a size in bp or nt and a word tying it to the insulin exons or the empty vector) of every full-text XML file then in the download folder (the two partial downloads of 2026-12-03: the first, stopped for slowness, taken from the 43-record Europe PMC list of pSpliceExpress user papers, and the 16-record priority list of G2) that mentions pSpliceExpress, Exontrap or pET-01; 6 files gave sentences. The 43-record list was not fully downloaded: the papers not downloaded are NOT_READ, not a negative. Depth: FULLTEXT_OPEN. The primers behind these two bands are not given in the text read (they are in supplementary tables that were not reached).

## K1 Wang L et al., 2026 (PMID 42471654; PMC13663244), PARP2 rs2297616 minigene

- Figure legend: "E Agarose gel of cDNA from minigene transfection assay with pSpliceExpress plasmids. pSpliceExpress has nothing inserted between the control rat insulin sequences. pSplice Express-G and pSpliceExpress-A have the DNA sequence from the end of exon 2 to the beginning of exon 3 of PARP2 inserted with either the rs2297616 G or A allele."
- "Transfection with pSpliceExpress empty vector shows a 200 bp band consistent with the rat insulin exon sequence length."
- "Transfection of pSpliceExpress-G reveals a cDNA product at 425 bp consistent with a shorter splice product." and "Transfection with pSpliceExpress-A reveals a product at 464 bp which is consistent with a splice donor site and therefore larger splice product."
- "This experiment was conducted 2 times." (the replicate unit is not defined in the sentence; the host cell of the minigene transfection is not named in the extracted lines)
- Methods: "The backbone minigene plasmid, pSpliceExpress, was a gift from Stefan Stamm (Addgene plasmid # 32,485)."

## K2 Alaa El Din F et al., 2015 (PMID 26176610; PMC4503601), ACVRL1 minigenes

- "The lower band of 235bp was the same in both cases and represents the insulin exons, which are present in the pSpliceExpress and are constitutively spliced together in most cases to serve as an internal positive control."
- "Two bands were observed on gel, one of 235bp corresponding to the insulin exons and one heavier band of 380bp." (the 380-bp band is the exon 9 construct with the insulin exons)
- "The uppermost band in lane 2 of 525 bp corresponds to the normally spliced wt mRNA of the exon 7 with exons 2 and 3 of insulin." and "The uppermost band of 397 bp in lane 3 corresponds to the normally spliced wt mRNA of the exon 6 with exons 2 and 3 of insulin."
- Supplement named, not read: "S2 Table Primers sequences used for generation of minigene reporters."

## K3 Vector-exon primers printed in open papers, with the paper's label (exact strings)

- Gordon ER et al., 2024 (PMID 39737004; PMC11683094), TGFB2: "primer sequences in the rat insulin exons (RIE2 or RIE3) (5'-CCTGCTCATCCTCTGGGAGC-3' and 5'-AGGTCTGAAGGTCACGGGCC-3')".
- Junkiert-Czarnecka A et al., 2025 (PMID 41282475; PMC12630569), COL5A1: "previously reported PCR primers specific for the rat insulin 2 exons (Ins2-F: 5'-AGGTCTGAAGGTCACGGGCC-3' and Ins2-R: 5'-CCTGCTCATCCTCTGGGAGC-3)". (the labels F and R are swapped relative to the sequences: the sequence labelled F is the reverse-strand exon-3 primer)
- Yuan Y et al., 2026 (PMID 42642428; PMC13507059), UPF1: "upstream and downstream insulin exons (forward: 5'-GATCGATCCGCTTCCTGCCCC-3'; reverse: 5'-CTGCCGGGCCACCTCCAGTGCC-3')".
- Payer LM et al., 2019 (PMID 30418605): the V1 pair, as in the brief.

## K4 Own mapping on rat Ins2 (Ensembl ENSRNOT00000027656, 446 nt; read 2026-12-03) and on rat Ins1 (ENSRNOT00000016052, 445 nt; two exons of 43 and 402 nt)

Scripts and outputs: `own_checks/map_published_vector_primers.py` and `map_published_vector_primers_output.txt`, `map_unmatched_primers_mismatch_output.txt`.
- V1 (published, Payer): forward exact at cDNA 139-158, reverse exact at 342-360 (reverse strand): product 360 - 139 + 1 = 222 nt. V2 (designed in ADV-376): forward exact at 192-215, reverse exact at 279-300: 300 - 192 + 1 = 109 nt. Neither V1 nor V2 has an exact match on Ins1.
- TGFB2/COL5A1 pair: the exon-2 primer `CCTGCTCATCCTCTGGGAGC` matches Ins2 exactly at cDNA 93-112 (plus strand). The exon-3 primer `AGGTCTGAAGGTCACGGGCC` has no exact match on Ins2: its best placement is the reverse strand at cDNA 276-295 with 2 mismatches, at its positions 16 and 17 from the 5' end (5th and 4th from its 3' end); the reference reads `AGGTCTGAAGGTCACCTGCC` there. It has 3 mismatches at its best placement on Ins1 (the same site). On native Ins2 the pair would give 295 - 93 + 1 = 203 nt.
- The V2 reverse primer (`TGCCAAGGTCTGAAGGTCACCT`, cDNA 279-300, its 3' end pairing with cDNA 279) covers both cDNA positions (279 and 280) at which the printed exon-3 primer differs from the Ensembl reference; V2 reverse has 0 mismatches on Ins2 and 3 on Ins1.
- UPF1 forward `GATCGATCCGCTTCCTGCCCC`: best placement plus strand, cDNA 65-85, 3 mismatches; UPF1 reverse `CTGCCGGGCCACCTCCAGTGCC`: exact, reverse strand, cDNA 297-318.
- Two readings of the 2-mismatch exon-3 primer: (a) the vector's exon 3 differs from the Ensembl reference at cDNA 279-280 (strain or allele difference), which would put two mismatches at the 3' end of V2 reverse; (b) the printed primer carries a typing or design difference and works with two mismatches. The text read does not decide between them.
