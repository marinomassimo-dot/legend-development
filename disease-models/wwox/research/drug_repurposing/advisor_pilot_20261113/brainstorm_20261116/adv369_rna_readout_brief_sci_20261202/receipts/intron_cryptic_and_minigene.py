# ADV-369: (1) upstream cryptic acceptors in the last 250 nt of intron 4: extra nt, frame, stop in the insert, size change;
# (2) minigene insert design sizes and genomic coordinates; (3) sha256 of every fetched genomic segment. Stdlib only.
# Run: python3 -I intron_cryptic_and_minigene.py SEQDIR OUTDIR
import sys, os, hashlib, itertools
sd, od = sys.argv[1], sys.argv[2]
rd = lambda n: open(os.path.join(sd, n + ".txt")).read().strip()
cds = rd("cds"); in4 = rd("in4_3p250"); ex5 = rd("ex5")
b = "TCAG"; aa = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
CT = {x + y + z: aa[n] for n, (x, y, z) in enumerate(itertools.product(b, b, b))}
def first_stop(s):
    for i in range(0, len(s) - 2, 3):
        if CT[s[i:i+3]] == "*": return i // 3 + 1, i + 3
    return None, None
out = []
w = out.append
w("# 1. upstream cryptic acceptors in intron 4 (mutant background; the intronic bases after the AG are added to exon 5)")
w("AG_position(intron, -1 = last base)\textra_nt\tmod3\tinserted_frame_first_stop_codon\tprotein_len_aa\tPair_A_size(normal 228 + extra)\tPair_B_size(467 + extra)")
L = len(in4)
mut = cds[:409] + "A" + cds[410:]
for i in range(0, L - 2):
    if in4[i:i+2] == "AG":
        extra = L - (i + 2)
        s = mut[:409] + in4[i+2:] + mut[409:]
        cod, pos = first_stop(s)
        w(f"-{L-i}..-{L-i-1}\t{extra}\t{extra%3}\t{cod}\t{cod-1}\t{228+extra}\t{467+extra}")
w("")
# minigene designs
seg = {"ex4": (78114976, 78115154), "in4_5p150": (78115155, 78115304), "in4_3p250": (78163933, 78164182), "ex5": (78164183, 78164289),
       "in5_5p250": (78164290, 78164539), "in5_3p150": (78386710, 78386859), "ex6": (78386860, 78386948), "in6_5p150": (78386949, 78387098)}
w("# 2. fetched genomic segments (GRCh38, plus strand; Ensembl REST sequence/region, 2026-12-02) and sha256")
w("segment\tchr16_start\tchr16_end\tlength\tsha256")
for k, (a, bb) in seg.items():
    t = rd(k); assert len(t) == bb - a + 1, k
    w(f"{k}\t{a}\t{bb}\t{len(t)}\t{hashlib.sha256(t.encode()).hexdigest()}")
w("")
w("# 3. minigene insert sizes (genomic, nt); intron fragments are joined; M1 = exon 5 with short native flanks; M2 = native flanks with exons 4 and 6")
m1 = 250 + 107 + 250
m2 = 179 + 150 + 250 + 107 + 250 + 150 + 89
w(f"M1 insert = in4 3' 250 + exon 5 107 + in5 5' 250 = {m1}")
w(f"M2 insert = exon 4 179 + in4 5' 150 + in4 3' 250 + exon 5 107 + in5 5' 250 + in5 3' 150 + exon 6 89 = {m2}")
w(f"M2 spliced product (cDNA part, exons 4+5+6) = {179+107+89}; exon 5 skipped = {179+89}; the vector contributes a constant V on each side that depends on the vector and the primers")
# exon 8 control (S318L = c.953C>T)
ex8_start = 78432488
w(f"S318L c.953C>T genomic position = {ex8_start + 953 - 792} (exon 8 starts c.792 at {ex8_start})")
w(f"exon 8 control insert (exon 8 265 + 250 flanks each side) = {265+500}; coordinates intron 7 3' 250: {ex8_start-250}-{ex8_start-1}; intron 8 5' 250: 78432753-78433002")
# base at S318L
c = 953
w(f"c.953 base in CDS = {cds[c-1]} (S318 codon c.952-954 = {cds[951:954]} -> {CT[cds[951:954]]}; mutant {cds[951:953]+'T'} -> {CT[cds[951:953]+'T']}) ")
# sibling alleles
for name, pos, ref, alt in [("c.410G>A", 410, "G", "A"), ("c.410G>T", 410, "G", "T"), ("c.410G>C", 410, "G", "C"), ("c.411G>T", 411, "G", "T"), ("c.406A>G", 406, "A", "G")]:
    assert cds[pos-1] == ref, name
    s = cds[:pos-1] + alt + cds[pos:]
    cod = (pos - 1) // 3
    mk_ag = (s[409:411] == "AG")
    w(f"{name}: ref base matches; codon {cod+1} {cds[cod*3:cod*3+3]}({CT[cds[cod*3:cod*3+3]]}) -> {s[cod*3:cod*3+3]}({CT[s[cod*3:cod*3+3]]}); AG at c.410-411 created: {mk_ag}")
open(os.path.join(od, "intron_cryptic_and_minigene.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
