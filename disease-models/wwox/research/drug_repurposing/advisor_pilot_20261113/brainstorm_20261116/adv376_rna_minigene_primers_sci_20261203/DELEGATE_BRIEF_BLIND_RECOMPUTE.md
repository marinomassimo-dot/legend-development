# Delegate brief: blind recompute of splice-reporter RT-PCR product sizes (ADV-376)

Role: independent verifier (sonnet, effort medium). Hypothesis-level work on a gene (WWOX) and a coding-sequence variant class; no individual-level information is involved and none may be added. No drug, dose or concentration appears anywhere. Use `python3 -I` for any script you run, stdlib only. Do not read any other file of the repository and do not look for another answer: you are the second, independent computation. You see only the sequences and the rules below.

Inputs (read-only, one sequence per file, one line, plus-strand 5' to 3'; folder `/home/desktop/.claude/jobs/f1092a3b/tmp/delegate_in/`): `in3_3p250.txt`, `ex4.txt`, `in4_5p150.txt`, `in4_3p250.txt`, `ex5.txt`, `in5_5p250.txt`, `in5_3p150.txt`, `ex6.txt`, `in6_5p150.txt`, `in7_3p250.txt`, `ex8.txt`, `in8_5p250.txt` (names: `in<N>_3p<L>` = the last L nt of intron N, `in<N>_5p<L>` = the first L nt of intron N, `ex<N>` = exon N), `cds.txt` (the 1,245-nt coding sequence, A of ATG = c.1), and `rat_ins2_cdna.txt` (the 446-nt spliced cDNA of a rat gene; exon lengths in transcript order 43, 201, 202).

The reporter. A reporter plasmid carries two constant exons, called here VEC2 (= rat cDNA exon 2, nt 44 to 244 of the cDNA file) and VEC3 (= rat cDNA exon 3, nt 245 to 446). When no other exon is included they are spliced to each other and the RT-PCR product is the stretch of the rat cDNA file between the two primers. A human insert is placed in the intron between VEC2 and VEC3; every human exon that is included in the mRNA sits between VEC2 and VEC3, and only the exon sequences (not introns) enter the mRNA.

Primers (5' to 3'; a reverse primer is written as ordered, i.e. it is the reverse complement of the plus strand):
- V1: forward CAGCACCTTTGTGGTTCTCA ; reverse AGAGCAGATGCTGGTGCAG
- V2: forward GCGTGGATTCTTCTACACACCCAT ; reverse TGCCAAGGTCTGAAGGTCACCT

Constructs (inserts, in this order, joined directly):
- M1: in4_3p250 + ex5 + in5_5p250
- M2P: in3_3p250 + ex4 + in4_5p150 + in4_3p250 + ex5 + in5_5p250 + in5_3p150 + ex6 + in6_5p150
- E8: in7_3p250 + ex8 + in8_5p250
First check: ex4, ex5, ex6, ex8 equal CDS c.231-409, c.410-516, c.517-605 and c.792-1056 respectively; report it.

Tasks (write every number with the rule you used; do not round):
1. Locate each of the four primers in the rat cDNA file (forward on the plus strand; reverse by its reverse complement): start, end, which vector exon it lies in, number of occurrences. For each pair V1 and V2 compute V = the amplicon length in nt when VEC2 and VEC3 are joined and no human exon is included.
2. For M1, M2P and E8, and for each pair, compute the amplicon length of every outcome below as V plus the nt of human exons that are included (state the exon nt you used for each outcome):
   (a) all construct exons included (M1: exon 5; M2P: exons 4, 5, 6; E8: exon 8);
   (b) M1: exon 5 excluded; M2P: each of exons 4, 5, 6 excluded alone, each pair of them excluded, and all three excluded; E8: exon 8 excluded;
   (c) exon 5 present in the mutant form with its first base changed from G to A (this is c.410 in the CDS); then list every AG dinucleotide inside the 107-nt mutant exon 5: if the splice acceptor were the AG at exon-5 offset i,i+1 (0-based), exon 5 would begin at the base after that AG; for each such AG give the number of nt lost from exon 5 and the amplicon length for M1 and M2P (all other exons included);
   (d) for the last 250 nt of intron 4 (`in4_3p250.txt`): list every AG dinucleotide; for each AG except the one at the last two bases of the file, the exon-5 start would move upstream so that the intron bases after that AG are added to exon 5; give the nt added and the amplicon length for M1 and M2P (all other exons included).
3. For each pair and construct, find the smallest difference in length between two distinct outcomes in the list, and say whether any two distinct outcomes have the same length.
4. Report any inconsistency, any assumption you had to make and anything you could not do.

Output: write one markdown file `RESULT_BLIND_RECOMPUTE.md` and the script you used as `compute.py` in `/home/desktop/legend-development/.claude/worktrees/sci_adv376_20261203/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv376_rna_minigene_primers_sci_20261203/delegate_blind/`. Write nothing anywhere else. Final message: a five-line summary and the two file paths.
