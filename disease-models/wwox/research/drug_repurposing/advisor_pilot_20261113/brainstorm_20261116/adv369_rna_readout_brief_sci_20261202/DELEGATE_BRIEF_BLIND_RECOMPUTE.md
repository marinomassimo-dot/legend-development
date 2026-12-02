# Delegate brief: blind recompute of amplicon sizes and truncation points (ADV-369)

Role: independent verifier (sonnet, effort high). Hypothesis-level work on a gene (WWOX) and a coding-sequence variant class; no individual-level information is involved and none may be added. No drug, dose or concentration appears anywhere. Use `python3 -I` for any script you run, stdlib only. Do not read any other file of the repository, and do not look for another answer to these questions: you are the second, independent computation.

Input (one file, read-only): `CDS_FILE` = the 1,245-nt coding sequence of human WWOX transcript ENST00000566780 (c.1 to c.1245, A of ATG = c.1; 414 codons + stop), one line, written by the requester. Path: `/home/desktop/.claude/jobs/fe47eddf/tmp/cds_input.txt`.

Exon table (coding nucleotides, c. numbering, inclusive): exon 1 c.1-107; exon 2 c.108-172; exon 3 c.173-230; exon 4 c.231-409; exon 5 c.410-516; exon 6 c.517-605; exon 7 c.606-791; exon 8 c.792-1056; exon 9 c.1057-1245. First check that the sequence has a start codon, ends with a stop codon and has no internal stop; report it.

Primers (5' to 3'; reverse primers are given as written, i.e. the reverse complement of the plus strand):
- A_F CACCACTGCCATGGAAATTCTCCA ; A_R AGAGCGAGGTCCAGGGTCATTG
- B_F TTGCCATACGGATGGGAACAAGAA ; B_R AAAGTTGCTGCGTTGCACACAA
- L_F ACAGTGAGGACGAGCTGCCT ; L_R TCGCTCTGAGCTTCTGGTGAGG

Tasks (write every number with the exact rule you used; do not round):
1. Locate each primer in the CDS (forward on the plus strand; reverse by its reverse complement). Report for each: c. start, c. end, exon, and the number of occurrences found in the CDS. State if any primer straddles an exon-exon boundary.
2. For each pair (A, B, L) compute the amplicon length, in nt of spliced cDNA, for these templates (an "outcome" deletes the stated c. interval from the CDS; if a primer site is deleted, write "no product"): (a) normal; (b) exon 5 deleted (c.410-516); (c) c.410-411 deleted; (d) c.410-426 deleted; (e) c.410-467 deleted; (f) exon 4 deleted; (g) exon 6 deleted; (h) exons 4 and 5 deleted; (i) exons 5 and 6 deleted; (j) exons 4, 5 and 6 deleted; (k) exon 7 deleted.
3. For the same templates (b) to (k) plus (a): translate from the ATG to the first stop codon. Report the codon number of the first stop codon, the encoded protein length (residues before the stop), the identity of the stop codon triplet, and the c. position (in the edited sequence) of the last base of the stop codon. For (b), also give the amino acid at codon 137 (it is formed from c.409 and the first two bases of the next retained exon).
4. For each template with a premature stop (stop before the end of the edited CDS), compute the distance in nt between the last base of that stop codon and the last exon-exon junction that remains in the edited transcript (the junction between exon 8 and exon 9 is at c.1056|c.1057 in the unedited transcript; shift it by the deleted length), and state whether the distance is at least 50 nt.
5. Report any inconsistency, any assumption you had to make and anything you could not do.

Output: write one markdown file `RESULT_BLIND_RECOMPUTE.md` and the script you used as `compute.py` in `/home/desktop/legend-development/.claude/worktrees/adv_successor_a_20261120/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv369_rna_readout_brief_sci_20261202/delegate_blind/`. Write nothing anywhere else. Final message: the five-line summary and the two file paths.
