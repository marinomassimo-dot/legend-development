# ADV-369: example primer pairs (not ordered, not specificity-checked) and the amplicon size of every outcome class,
# computed from the Ensembl cDNA and the held exon table. Stdlib only. Run: python3 -I primers_amplicons.py SEQDIR OUTDIR
import sys, os, math
sd, od = sys.argv[1], sys.argv[2]
cds = open(os.path.join(sd, "cds.txt")).read().strip()      # c.1 .. c.1245 (CDS)
EX = {1:(1,107),2:(108,172),3:(173,230),4:(231,409),5:(410,516),6:(517,605),7:(606,791),8:(792,1056),9:(1057,1245)}
comp = {"A":"T","T":"A","G":"C","C":"G"}
rc = lambda s: "".join(comp[c] for c in reversed(s))
NN = {"AA":(-7.9,-22.2),"TT":(-7.9,-22.2),"AT":(-7.2,-20.4),"TA":(-7.2,-21.3),"CA":(-8.5,-22.7),"TG":(-8.5,-22.7),"GT":(-8.4,-22.4),"AC":(-8.4,-22.4),
      "CT":(-7.8,-21.0),"AG":(-7.8,-21.0),"GA":(-8.2,-22.2),"TC":(-8.2,-22.2),"CG":(-10.6,-27.2),"GC":(-9.8,-24.4),"GG":(-8.0,-19.9),"CC":(-8.0,-19.9)}
def tm(s, na=0.05, c=250e-9):
    h = s_ = 0.0
    for i in range(len(s)-1): dh, ds = NN[s[i:i+2]]; h += dh; s_ += ds
    for e in (s[0], s[-1]):
        if e in "GC": h += 0.1; s_ += -2.8
        else: h += 2.3; s_ += 4.1
    s_ += 0.368 * (len(s)-1) * math.log(na)
    return h*1000.0/(s_ + 1.987*math.log(c/4.0)) - 273.15
gc = lambda s: 100.0*sum(x in "GC" for x in s)/len(s)
def ok(s):
    if not 40 <= gc(s) <= 60: return False
    if any(r*4 in s for r in "ACGT"): return False
    if sum(x in "GC" for x in s[-5:]) > 3: return False
    return s[-1] in "GC" or True
def best(lo, hi, rev, exon):
    a, b = EX[exon]; res = []
    for L in range(20, 25):
        for st in range(max(lo, a), min(hi, b) - L + 2):
            en = st + L - 1
            if en > b: continue
            f = cds[st-1:en]
            s = rc(f) if rev else f
            if not ok(s): continue
            t = tm(s)
            res.append((abs(t-60.0) + 0.05*abs(st-lo), st, en, s, t))
    res.sort()
    return res[0]
def mk(name, flo, fhi, fex, rlo, rhi, rex):
    F = best(flo, fhi, False, fex); R = best(rlo, rhi, True, rex)
    return name, F, R
pairs = [mk("A", 330, 375, 4, 535, 570, 6), mk("B", 175, 215, 3, 620, 690, 7)]
# long-read pair: forward in exon 2/3, reverse in exon 8
pairs.append(mk("L", 12, 60, 1, 1150, 1225, 9))
outs = ["pair\tprimer\tc_start\tc_end\texon\tseq_5to3\tlen\tTm_NN_C\tGC_pct"]
def exon_of(p):
    for e,(a,b) in EX.items():
        if a <= p <= b: return e
for name, F, R in pairs:
    outs.append(f"{name}\tF\t{F[1]}\t{F[2]}\t{exon_of(F[1])}\t{F[3]}\t{len(F[3])}\t{F[4]:.1f}\t{gc(F[3]):.0f}")
    outs.append(f"{name}\tR\t{R[1]}\t{R[2]}\t{exon_of(R[1])}\t{R[3]}\t{len(R[3])}\t{R[4]:.1f}\t{gc(R[3]):.0f}")
    # primers must lie wholly in one exon
    assert exon_of(F[1]) == exon_of(F[2]) and exon_of(R[1]) == exon_of(R[2])
    # exact occurrences in the CDS (both strands) -> uniqueness within this transcript
    assert cds.count(F[3]) == 1 and cds.count(rc(R[3])) == 1
outs.append("")
# amplicon sizes
def size(F, R, dele):
    lo, hi = F[1], R[2]                 # F 5' end (c.) ; R 5' end on the plus strand is its end coordinate R[2]
    span = hi - lo + 1
    gone = 0
    for (a, b) in dele:
        if a >= lo and b <= hi: gone += b - a + 1
        elif b < lo or a > hi: pass
        else: return None               # deletion overlaps a primer site
    return span - gone
classes = [("normal", []), ("skip exon 5 (c.410-516)", [(410,516)]),
           ("cryptic acceptor c.412 (c.410-411 deleted)", [(410,411)]),
           ("cryptic acceptor c.427 (c.410-426 deleted)", [(410,426)]),
           ("cryptic acceptor c.468 (c.410-467 deleted)", [(410,467)]),
           ("skip exon 4", [(231,409)]), ("skip exon 6", [(517,605)]),
           ("skip exons 4+5", [(231,516)]), ("skip exons 5+6", [(410,605)]), ("skip exons 4+5+6", [(231,605)]),
           ("skip exon 7 (contrast)", [(606,791)])]
outs.append("outcome\t" + "\t".join(f"pair_{n}" for n,_,_ in pairs))
for cname, d in classes:
    row = []
    for n, F, R in pairs:
        s = size(F, R, d); row.append("not amplified (primer site deleted)" if s is None else str(s))
    outs.append(cname + "\t" + "\t".join(row))
# nominal-layout check: the arithmetic of the predictions file, by the same size() function
nom = {"A": ((350, 372), (545, 567)), "B": ((190, 212), (640, 662))}
outs.append("nominal-layout check (predictions file layout; F occupies the first range, R the second):")
for n, (f, r) in nom.items():
    row = []
    for cname, d in classes:
        s_ = size((0, f[0], f[1]), (0, r[0], r[1]), d)
        row.append(f"{cname}={'n/a' if s_ is None else s_}")
    outs.append(f"  pair {n}: " + "; ".join(row))
# the PREDICTED nominal-layout values (predictions file) for the record
outs.append("")
outs.append("nominal predicted (predictions file): pair A normal 218, skip5 111, c.412 216; pair B normal 473, skip5 366, c.412 471, skip6 384, skip5+6 277, skip4 294, skip4+5 187")
open(os.path.join(od, "primers_amplicons.txt"), "w").write("\n".join(outs) + "\n")
print("\n".join(outs))
