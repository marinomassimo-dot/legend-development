import sys
def fa(p): return "".join(l.strip() for l in open(p) if not l.startswith(">")).upper()
C = str.maketrans("ACGT", "TGCA")
rc = lambda s: s.translate(C)[::-1]
ref = sys.argv[1]
loci = {"WWOX": (fa(ref + "/wwox_locus.fa"), 78097000), "PPP1R12C": (fa(ref + "/aavs1_locus.fa"), 55089000)}
guides = {"WWOX-row": "GTCACCAATCCTGTCCCTAG", "AAVS1-row (CACCG removed)": "CATGGCAGCGCTGCGCTACG",
          "AAVS1-row (CACC removed)": "GCATGGCAGCGCTGCGCTACG"}
def hits(seq, q, maxmm):
    # seeds: with <= maxmm mismatches, one of maxmm+1 pieces is exact
    n = len(q); step = n // (maxmm + 1); found = {}
    for i in range(maxmm + 1):
        piece = q[i*step:(i+1)*step if i < maxmm else n]; j = seq.find(piece)
        while j >= 0:
            s = j - i*step
            if 0 <= s <= len(seq) - n:
                mm = sum(a != b for a, b in zip(q, seq[s:s+n]))
                if mm <= maxmm: found[s] = mm
            j = seq.find(piece, j + 1)
    return found
for g, q in guides.items():
    for name, (seq, off) in loci.items():
        for strand, s in (("+", q), ("-", rc(q))):
            for pos, mm in sorted(hits(seq, s, 3).items()):
                n = len(q)
                pam = seq[pos+n:pos+n+3] if strand == "+" else rc(seq[pos-3:pos])
                print(f"{g} in {name} {strand} start {off+pos} mismatches {mm} PAM {pam}")
    print("--", g, "done")
