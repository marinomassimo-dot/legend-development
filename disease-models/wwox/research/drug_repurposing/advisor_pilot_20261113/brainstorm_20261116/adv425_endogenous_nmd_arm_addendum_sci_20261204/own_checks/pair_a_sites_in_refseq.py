#!/usr/bin/env python3
"""ADV-425 own check: minimum mismatches of the RNA brief's endogenous primer pair A
(both strands, ungapped, every placement) against RefSeq records, and what follows
the exon 5 end in the short record.

Usage: python3 -I pair_a_sites_in_refseq.py <dir with NM_*.fa>
Primer sequences are the ones already printed in section 2 of the brief (pair A).
c. numbering in the long record: forward primer starts at c.330, so c.N is at
(forward start + N - 330); exon 5 ends at c.516 and long exon 6 starts at c.517.
"""
import os
import sys

PRIMERS = {
    "A_F (exon 4, c.330-353)": "CACCACTGCCATGGAAATTCTCCA",
    "A_R (exon 6, c.536-557)": "AGAGCGAGGTCCAGGGTCATTG",
}
COMP = str.maketrans("ACGT", "TGCA")


def rc(s):
    return s.translate(COMP)[::-1]


def read_fa(path):
    return "".join(l.strip() for l in open(path) if not l.startswith(">")).upper()


def scan(seq, p):
    """best (mismatches, strand, start0) over both strands"""
    best = None
    for strand, q in (("+", p), ("-", rc(p))):
        n = len(q)
        for i in range(len(seq) - n + 1):
            m = sum(1 for a, b in zip(seq[i:i + n], q) if a != b)
            if best is None or m < best[0]:
                best = (m, strand, i)
    return best


def main(d):
    recs = {f[:-3]: read_fa(os.path.join(d, f)) for f in sorted(os.listdir(d)) if f.endswith(".fa")}
    for name, seq in recs.items():
        print(f"{name}: length {len(seq)}")
        for label, p in PRIMERS.items():
            m, strand, i = scan(seq, p)
            print(f"  {label}: min mismatches {m} (strand {strand}, record position {i + 1})")
    long_ = recs["NM_016373.4"]
    m, strand, i = scan(long_, PRIMERS["A_F (exon 4, c.330-353)"])
    assert m == 0 and strand == "+"
    c = lambda n: i + (n - 330)
    exon5_end = long_[c(497):c(516) + 1]
    exon6_start = long_[c(517):c(517) + 20]
    print("long c.497-516 (last 20 nt of exon 5):", exon5_end)
    print("long c.517-536 (first 20 nt of exon 6):", exon6_start)
    for name, seq in recs.items():
        if name == "NM_016373.4":
            continue
        k = seq.find(exon5_end)
        if k < 0:
            print(f"{name}: exon 5 last 20 nt not found exactly")
            continue
        nxt = seq[k + 20:k + 40]
        print(f"{name}: exon 5 end found at {k + 1}; next 20 nt {nxt}; equal to long exon 6 start: {nxt == exon6_start}")


if __name__ == "__main__":
    main(sys.argv[1])
