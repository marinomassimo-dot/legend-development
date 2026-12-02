# ADV-369: predicted RT-PCR products, frame, first stop and NMD-rule status for every exon 5 outcome class,
# from the Ensembl cDNA (ENST00000566780, CDS 1245 nt) and the held exon table. Stdlib only.
# Run: python3 -I products_and_ptc.py SEQDIR OUTDIR     (SEQDIR holds cds.txt, in4_3p250.txt, ex5.txt ...)
import sys, os, itertools
sd, od = sys.argv[1], sys.argv[2]
cds = open(os.path.join(sd, "cds.txt")).read().strip()
rd = lambda n: open(os.path.join(sd, n + ".txt")).read().strip()
ex5, in4 = rd("ex5"), rd("in4_3p250")
b = "TCAG"; aa = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
CT = {x + y + z: aa[n] for n, (x, y, z) in enumerate(itertools.product(b, b, b))}
def tr(s):
    p = ""
    for i in range(0, len(s) - 2, 3):
        a = CT[s[i:i+3]]
        p += a
        if a == "*": return p, i // 3 + 1, i + 3
    return p, None, None
EX = {1:(1,107),2:(108,172),3:(173,230),4:(231,409),5:(410,516),6:(517,605),7:(606,791),8:(792,1056),9:(1057,1245)}
def cut(s, a, bb): return s[:a-1] + s[bb:]          # delete c.a..c.bb (1-based inclusive)
out = []
w = out.append
w("# check of the wild-type allele at the variant")
w(f"c.409-411 = {cds[408:411]} ({CT[cds[408:411]]}); c.410 = {cds[409]}; c.411 = {cds[410]}; mutant codon 137 = {cds[408]}A{cds[410]} ({CT[cds[408]+'A'+cds[410]]})")
w(f"exon 5 first 12 nt {ex5[:12]}; intron 4 last 12 nt {in4[-12:]}; mutant creates 'AG' at c.410-411: {('A'+ex5[1:2])=='AG'}")
w("")
w("outcome\tdeleted_nt\tdeleted_mod3\tfirst_stop_codon\tprotein_len_aa\tstop_in_cDNA_pos(c.)\tlast_junction_c_in_product\tdist_PTC_to_last_junction_nt\tNMD_rule(>=50nt)")
def run(name, seq, last_j):
    p, cod, pos = tr(seq)
    if cod is None:
        w(f"{name}\t-\t-\tno stop within CDS\t-\t-\t-\t-\t-"); return
    dist = last_j - pos
    natural = (pos == len(seq))
    verdict = 'in frame, natural stop (no PTC)' if natural else ('premature stop: predicted NMD target (50-55 nt rule)' if dist>=50 else 'premature stop <50 nt from last junction: escape')
    w(f"{name}\t{1245-len(seq)}\t{(1245-len(seq))%3}\t{cod}\t{cod-1}\t{pos}\t{last_j}\t{dist}\t{verdict}")
# last exon-exon junction position in the product = end of exon 8 = 1056 minus deleted nt
run("normal", cds, 1056)
def skip(exons):
    s = cds; dele = 0
    for e in sorted(exons, reverse=True):
        a, bb = EX[e]; s = cut(s, a, bb); dele += bb - a + 1
    return s, dele
for name, ex in [("skip exon 5", [5]), ("skip exon 4", [4]), ("skip exon 6", [6]), ("skip exons 5+6", [5, 6]), ("skip exons 4+5", [4, 5]), ("skip exons 4+5+6", [4,5,6]), ("skip exon 7 (in frame, for contrast)", [7])]:
    s, d = skip(ex); run(name, s, 1056 - d)
# cryptic acceptor c.412 : mutant AG at c.410-411, new exon starts c.412 -> c.410,c.411 deleted (mutant background)
mut = cds[:409] + "A" + cds[410:]
run("cryptic acceptor at c.412 (2 nt deleted, mutant background)", cut(mut, 410, 411), 1054)
# every AG inside the first 60 nt of exon 5 (downstream cryptic acceptors), mutant background
w("")
w("# AG dinucleotides in exon 5, c.410-470, mutant background; a cryptic acceptor there would delete the exonic bases up to the base before the first exonic base c.x")
w("AG_at_c(first_exonic_base_after_AG)\tdeleted_nt\tdeleted_mod3\tfirst_stop_codon\tprotein_len\tdist_PTC_to_last_junction")
for i in range(409, 470):
    if mut[i:i+2] == "AG":
        newstart = i + 3   # 1-based c. of base after the AG
        s = cut(mut, 410, newstart - 1); d = newstart - 410
        p, cod, pos = tr(s)
        w(f"AG at c.{i+1}-{i+2}; new exon starts c.{newstart}\t{d}\t{d%3}\t{cod}\t{cod-1 if cod else '-'}\t{(1056-d-pos) if cod else '-'}")
# upstream AGs : new exon would carry n extra intronic nt
w("")
w("# AGs in the last 250 nt of intron 4, before the native acceptor AG (intron numbering from the native AG: -1 = last intron base). Use of one adds the intronic bases after it to the exon.")
w("AG_ends_at_intron_pos\textra_nt_in_mRNA\textra_mod3")
L = len(in4)
for i in range(0, L - 2):
    if in4[i:i+2] == "AG":
        extra = L - (i + 2)
        w(f"AG {in4[max(0,i-3):i]}|AG at -{L-i}..-{L-i-1}\t{extra}\t{extra%3}")
open(os.path.join(od, "products_and_ptc.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
