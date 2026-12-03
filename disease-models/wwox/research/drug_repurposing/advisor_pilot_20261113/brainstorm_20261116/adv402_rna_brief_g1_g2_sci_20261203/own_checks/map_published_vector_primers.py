#!/usr/bin/env python3
"""ADV-402 G1 own check: map the vector-exon primers printed in open pSpliceExpress user papers onto the rat Ins2 (and Ins1) cDNA
and compute the product size of the insulin-exons-only spliced product (the empty-vector band) for each pair.

Usage: python3 -I map_published_vector_primers.py <Ins2_cdna.txt> <Ins1_cdna.txt>
The cDNA files are Ensembl REST plain-text sequences (ENSRNOT00000027656 = rat Ins2, 43/201/202-nt exons;
ENSRNOT00000016052 = rat Ins1, 43/402-nt exons). Junction exon2|exon3 of Ins2: between cDNA nt 244 and 245 (ADV-376 receipt).
Stdlib only. Product size = from the 5' end of the forward primer to the 5' end of the reverse primer on the plus strand (inclusive),
the same convention as the brief (section 13.1)."""
import sys

def rc(s):
    return s[::-1].translate(str.maketrans("ACGT", "TGCA"))

def load(p):
    return "".join(open(p).read().split()).upper()

ins2, ins1 = load(sys.argv[1]), load(sys.argv[2])
J = 244  # last nt of Ins2 exon 2 (1-based)

# (label, source, forward primer 5'->3' as printed, reverse primer 5'->3' as printed)
PAIRS = [
    ("V1", "Payer 2019 (PMID 30418605; PMC6326789)", "CAGCACCTTTGTGGTTCTCA", "AGAGCAGATGCTGGTGCAG"),
    ("V2", "designed in ADV-376 (not published)", "GCGTGGATTCTTCTACACACCCAT", "TGCCAAGGTCTGAAGGTCACCT"),
    ("RIE2/RIE3 as labelled by Gordon 2024 (PMID 39737004; PMC11683094)", "TGFB2 paper", "CCTGCTCATCCTCTGGGAGC", "AGGTCTGAAGGTCACGGGCC"),
    ("Ins2-F/Ins2-R as labelled by Junkiert-Czarnecka 2025 (PMID 41282475; PMC12630569)", "COL5A1 paper", "AGGTCTGAAGGTCACGGGCC", "CCTGCTCATCCTCTGGGAGC"),
    ("UPF1 paper pair (Yuan 2026; PMID 42642428; PMC13507059)", "UPF1 paper", "GATCGATCCGCTTCCTGCCCC", "CTGCCGGGCCACCTCCAGTGCC"),
]

def find(seq, p):
    out = []
    for strand, q in (("+", p), ("-", rc(p))):
        i = seq.find(q)
        while i != -1:
            out.append((strand, i + 1, i + len(q)))
            i = seq.find(q, i + 1)
    return out

print("# primer placement on rat Ins2 cDNA (ENSRNOT00000027656, 446 nt) and rat Ins1 cDNA (ENSRNOT00000016052, 445 nt); exact full-length matches only")
for lab, src, f, r in PAIRS:
    print(f"\n## {lab} [{src}]")
    for name, p in (("forward", f), ("reverse", r)):
        h2, h1 = find(ins2, p), find(ins1, p)
        print(f"{name} {p}: Ins2 {h2 if h2 else 'no exact match'}; Ins1 {h1 if h1 else 'no exact match'}")
    hf, hr = find(ins2, f), find(ins2, r)
    if hf and hr:
        (sf, af, bf), (sr, ar, br) = hf[0], hr[0]
        if sf == "+" and sr == "-":
            V = br - af + 1  # 5' end of F to 5' end of R (on the plus strand the R primer's 5' end is its last position), inclusive
            print(f"orientation OK (F plus, R minus). F cDNA {af}-{bf}; R cDNA {ar}-{br}; product V = {br} - {af} + 1 = {V} nt; "
                  f"junction between {J} and {J+1}: F 3' end is {J - bf} nt before it, R 3' end (cDNA {ar}) is {ar - J - 1} nt after it")
        elif sf == "-" and sr == "+":
            print(f"orientation reversed relative to the label (the printed 'forward' is on the minus strand): "
                  f"printed forward {af}-{bf}, printed reverse {ar}-{br}; outer extent {max(bf, br) - min(af, ar) + 1} nt")
        else:
            print("both primers on the same strand: no product")
    else:
        print("no exact match for one primer on Ins2: product not computed")
