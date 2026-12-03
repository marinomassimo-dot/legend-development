# ADV-376: insert-amplification primers for the BP-recombination route (4 G + 25-nt attB + gene-specific 3' part, as in Kishore 2008, PMID 18930792).
# attB1 forward tail and attB2 reverse tail are the standard 25-nt Gateway sites (public manufacturer-derived sources; see the brief, section 13).
# Insert definitions come from the segment files; no primer here was ordered or specificity-checked. Stdlib only.
# Run: python3 -I insert_primers.py SEQDIR OUTDIR
import sys, os, math
sd, od = sys.argv[1], sys.argv[2]
rd = lambda n: open(os.path.join(sd, n + ".txt")).read().strip()
comp = {"A": "T", "T": "A", "G": "C", "C": "G"}
rc = lambda s: "".join(comp[c] for c in reversed(s))
NN = {"AA":(-7.9,-22.2),"TT":(-7.9,-22.2),"AT":(-7.2,-20.4),"TA":(-7.2,-21.3),"CA":(-8.5,-22.7),"TG":(-8.5,-22.7),"GT":(-8.4,-22.4),"AC":(-8.4,-22.4),
      "CT":(-7.8,-21.0),"AG":(-7.8,-21.0),"GA":(-8.2,-22.2),"TC":(-8.2,-22.2),"CG":(-10.6,-27.2),"GC":(-9.8,-24.4),"GG":(-8.0,-19.9),"CC":(-8.0,-19.9)}
def tm(s, na=0.05, c=250e-9):
    h = s_ = 0.0
    for i in range(len(s) - 1):
        dh, ds = NN[s[i:i+2]]; h += dh; s_ += ds
    for e in (s[0], s[-1]):
        if e in "GC": h += 0.1; s_ += -2.8
        else: h += 2.3; s_ += 4.1
    s_ += 0.368 * (len(s) - 1) * math.log(na)
    return h * 1000.0 / (s_ + 1.987 * math.log(c / 4.0)) - 273.15
ATTB1_F = "ACAAGTTTGTACAAAAAAGCAGGCT"        # 25 nt, forward primer tail
ATTB2_R = "ACCACTTTGTACAAGAAAGCTGGGT"        # 25 nt, reverse primer tail (primer orientation)
assert len(ATTB1_F) == 25 and len(ATTB2_R) == 25
INS = {"M1": ["in4_3p250", "ex5", "in5_5p250"],
       "M2P": ["in3_3p250", "ex4", "in4_5p150", "in4_3p250", "ex5", "in5_5p250", "in5_3p150", "ex6", "in6_5p150"],
       "E8": ["in7_3p250", "ex8", "in8_5p250"]}
out = ["construct\tinsert_nt\tprimer\tgene_specific_part_5to3\tlen\tTm_C_of_gene_specific_part\tfull_primer_5to3"]
for k, parts in INS.items():
    ins = "".join(rd(p) for p in parts)
    f = ins[:24]; r = rc(ins[-24:])
    out.append(f"{k}\t{len(ins)}\tF\t{f}\t{len(f)}\t{tm(f):.1f}\tGGGG{ATTB1_F}{f}")
    out.append(f"{k}\t{len(ins)}\tR\t{r}\t{len(r)}\t{tm(r):.1f}\tGGGG{ATTB2_R}{r}")
    # uniqueness of the gene-specific parts inside their own insert
    assert ins.count(f) == 1 and ins.count(r) == 0 and ins.count(rc(r)) == 1, k
out.append("")
out.append("note: the 5' end of the plus-strand insert is joined to attB1 and the 3' end to attB2, as in Kishore 2008; confirm the orientation against the vector sequence file (the minigene reads from the vector exon 2 into the vector exon 3); Tm by the ADV-369 nearest-neighbour model on the gene-specific part only")
open(os.path.join(od, "insert_primers.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
