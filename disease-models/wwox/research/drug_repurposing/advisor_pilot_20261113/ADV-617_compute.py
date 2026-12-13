#!/usr/bin/env python3
"""ADV-617 recompute script. Usage: python3 -I ADV-617_compute.py <genbank NM_016373.4> <dir with e{n}_acc.fa / e{n}_don_long.fa>
Reads only public reference sequence (NM_016373.4, GRCh38 chr16 windows). No patient data."""
import sys, re, itertools
gb, gdir = sys.argv[1], sys.argv[2]
txt = open(gb).read()
seq = "".join(re.findall(r"[acgt]+", txt.split("ORIGIN")[1])).upper()
CDS0 = 125  # 0-based index of c.1 (CDS 126..1370)
exons_m = [(1,232),(233,297),(298,355),(356,534),(535,641),(642,730),(731,916),(917,1181),(1182,2241)]
ex = {i+1:(a-1,b) for i,(a,b) in enumerate(exons_m)}  # 0-based half-open on mRNA
cds = seq[CDS0:CDS0+1245]
CODON = {}
bases="TCAG"; aas="FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
for i,(a,b,c) in enumerate(itertools.product(bases,repeat=3)): CODON["".join((a,b,c))]=aas[i]
def tr(s):
    out=[]
    for i in range(0,len(s)-2,3):
        a=CODON[s[i:i+3]]
        if a=="*": out.append("*"); break
        out.append(a)
    return "".join(out)
prot = tr(cds); assert len(prot)==415 and prot[-1]=="*" and prot[0]=="M", len(prot)
# exon lengths in CDS terms
cd = {}
for n,(a,b) in ex.items():
    s=max(a,CDS0); e=min(b,CDS0+1245)
    cd[n]=(s-CDS0, e-CDS0)  # 0-based CDS coords
print("# exon CDS spans (c. 1-based) and coding nt, mod3, aa span")
for n in range(1,10):
    s,e=cd[n]; L=e-s
    print(f"exon {n}: c.{s+1}-{e} len {L} mod3 {L%3} aa {s//3+1}-{(e-1)//3+1}")
last_junction_cds = cd[9][0]  # exon8|9 junction, CDS coords
def skip(sets):
    keep=[n for n in range(1,10) if n not in sets]
    s="".join(cds[cd[n][0]:cd[n][1]] for n in keep)
    # junction positions in new transcript
    pos=0; junc=[]
    for n in keep:
        pos+=cd[n][1]-cd[n][0]; junc.append((n,pos))
    return s, dict(junc)
def product(sets):
    s,j=skip(sets); p=tr(s)
    deleted=sum(cd[n][1]-cd[n][0] for n in sets)
    ptc = None
    if p.endswith("*") and len(p)*3 != len(s) - 0 and False: pass
    stop_idx = p.find("*")
    ptc_nt = (stop_idx*3) if stop_idx>=0 else None  # nt index of stop codon start
    return s,p,deleted,ptc_nt,j
DOM = {"WW1":(16,49),"WW2":(57,90),"NAD-bind":(131,137),"res260":(260,260),"triad":(281,297),"GSK3b":(388,407)}
def aa_deleted(sets):
    aa=set()
    for n in sets:
        s,e=cd[n]
        # codons fully or partly inside deleted region
        aa.update(range(s//3+1,(e-1)//3+2))
    return aa
def gate(sets):
    aa=aa_deleted(sets); hits=[k for k,(a,b) in DOM.items() if any(a<=x<=b for x in aa)]
    pub = bool(sets & {6,7})   # in-frame loss of exon 6 or 7 is carried by published pathogenic alleles (F06,F14,F15,F16,F36)
    return hits,pub
print("\n# single-exon skips (frame, product length, first stop, NMD rule)")
for n in range(2,9):
    s,p,d,ptc,j=product({n})
    inframe = d%3==0
    if ptc is not None:
        # last junction in skipped transcript is exon8|9 (or 7|9 if 8 skipped)
        lj = [v for k,v in j.items() if k<9][-1]
        nmd = (lj - ptc) >= 55
        ptc_txt=f"stop codon at new-CDS nt {ptc+1}, {lj-ptc} nt upstream of last junction -> NMD {'predicted' if nmd else 'escape'}"
    else: ptc_txt="no stop found"
    print(f"skip exon {n}: deleted {d} nt, {'IN-FRAME' if inframe else 'FRAMESHIFT'}; protein {len(p)-(1 if p.endswith('*') else 0)} aa; {ptc_txt}")
print("\n# contiguous multi-exon skips among exons 2-8 that keep the frame (>=2 exons)")
for i in range(2,9):
    for j in range(i+1,9):
        sets=set(range(i,j+1)); d=sum(cd[n][1]-cd[n][0] for n in sets)
        if d%3==0:
            hits,pub=gate(sets)
            print(f"skip {i}-{j}: {d} nt ({d//3} aa) in-frame; domain hits {hits or 'none'}; published pathogenic in-frame exon 6/7 loss: {pub}; PASSES gate: {not hits and not pub}")
print("\n# single exons that are in-frame:", [n for n in range(2,9) if (cd[n][1]-cd[n][0])%3==0])
for n in [7]:
    hits,pub=gate({n}); print("exon 7 alone gate:",hits,pub)
# ---- genomic windows
def rd(f):
    L=open(f).read().split("\n"); return "".join(L[1:]).upper()
print("\n# canonical dinucleotide check on genomic windows (GRCh38)")
for n in range(1,10):
    try:
        if n>1:
            a=rd(f"{gdir}/e{n}_acc.fa"); print(f"exon {n} acceptor: intron -2/-1 = {a[58:60]}  first exon bases = {a[60:66]}")
        if n<9:
            d=rd(f"{gdir}/e{n}_don_long.fa"); print(f"exon {n} donor: last exon bases = {d[115:121]}  intron +1/+2 = {d[121:123]}")
    except Exception as e: print(n,e)
# ---- cryptic site candidate scan (sequence only, NO strength score)
print("\n# cryptic candidates (dinucleotide only; strength NOT scored)")
def scan_acc(n, win=60):
    a=rd(f"{gdir}/e{n}_acc.fa")  # index 60 = first exon base
    res=[]
    for i in range(0,len(a)-1):
        if a[i:i+2]=="AG":
            # exonic start would be i+2 ; exon 'first base' offset from original = (i+2)-60
            off=(i+2)-60
            if i==58: continue  # the canonical site itself
            if -win<=off<=win and abs(off)>0: res.append(off)
    return res
def scan_don(n, win=60):
    d=rd(f"{gdir}/e{n}_don_long.fa")  # index 120 = last exon base, 121 first intron base
    res=[]
    for i in range(0,len(d)-1):
        if d[i:i+2]=="GT":
            off=i-121  # GT starts at off relative to canonical donor G (0)
            if off==0: continue
            if -win<=off<=win: res.append(off)
    return res
for n in [2,3,4,5,6,7,9]:
    r=scan_acc(n); inf=[o for o in r if o%3==0]; print(f"acc exon {n}: {len(r)} AG within +-60; offsets with frame preserved (mod3==0): {len(inf)}; nearest downstream(exonic) {sorted([o for o in r if o>0])[:3]}; nearest upstream(intronic) {sorted([o for o in r if o<0],reverse=True)[:3]}")
for n in [1,2,3,4,5]:
    r=scan_don(n); inf=[o for o in r if o%3==0]; print(f"don exon {n}: {len(r)} GT within +-60; mod3==0: {len(inf)}; nearest exonic(upstream) {sorted([o for o in r if o<0],reverse=True)[:3]}; nearest intronic {sorted([o for o in r if o>0])[:3]}")
# ---- intron retention stop scan after donors: translate from the exon's last codon phase
print("\n# first in-frame stop inside retained intron, reading on from the exon's phase (donor side)")
for n in [1,2,3,4,5,6,7,8]:
    d=rd(f"{gdir}/e{n}_don_long.fa"); s,e=cd[n]
    phase=(e)%3   # CDS nt consumed so far mod 3 ; next codon starts after (3-phase)%3 bases
    intr=d[121:]
    # bases in intron needed to complete the codon
    need=(3-phase)%3
    # codon spanning boundary
    exon_tail=d[120-phase+1:121] if phase else ""
    idx=0; found=None
    first = exon_tail+intr[:need]
    if phase and CODON[first]=="*": found=0
    else:
        k=need
        while k+3<=len(intr):
            if CODON[intr[k:k+3]]=="*": found=k+3; break
            k+=3
    print(f"exon {n} donor retention: exon phase {phase}; first stop {'at intron nt %d'%found if found is not None else 'not within 400 nt'}")

# ---- in-frame cryptic candidates: build the product (dinucleotide only, NO strength score)
print("\n# in-frame cryptic candidates per allele: product, deleted/inserted residues, gate (domains), stop in insertion")
def build_acc(n,o):
    a=rd(f"{gdir}/e{n}_acc.fa"); s,e=cd[n]
    pre="".join(cds[cd[k][0]:cd[k][1]] for k in range(1,n))
    post="".join(cds[cd[k][0]:cd[k][1]] for k in range(n+1,10))
    ex_=cds[s:e]
    if o>0: new=ex_[o:]
    else: new=a[60+o:60]+ex_      # prepend intronic bases
    return pre+new+post, s, o
def build_don(n,o):
    d=rd(f"{gdir}/e{n}_don_long.fa"); s,e=cd[n]
    pre="".join(cds[cd[k][0]:cd[k][1]] for k in range(1,n))
    post="".join(cds[cd[k][0]:cd[k][1]] for k in range(n+1,10))
    ex_=cds[s:e]
    new = ex_[:len(ex_)+o] if o<0 else ex_+d[121:121+o]
    return pre+new+post, s, o
def describe(cdsx,s,o,label):
    p=tr(cdsx); full=p.endswith("*") and len(p)*3==len(cdsx)
    L=len(cdsx)-1245
    first_diff=next((i for i,(x,y) in enumerate(zip(prot,p)) if x!=y),None)
    # residues of reference lost: positions in aa that differ at ends -> approximate by exon-local residues lost
    return f"{label}: net {L:+d} nt; product {len(p)-(1 if p.endswith('*') else 0)} aa; {'reaches native-length stop' if full or len(p)>=300 and p.endswith('*') and L%3==0 else 'premature stop'}"
alleles=[("c.606-1G>A","acc",7),("c.173-1G>T","acc",3),("c.517-2A>G","acc",6),("c.1057-2A>G (reference genotype, exon 9; not in the 42)","acc",9),
         ("c.409+1G>T","don",4),("c.229_230+2del","don",3),("c.172+1G>C","don",2),("c.516+1G>A","don",5),("c.107+2_107+5del","don",1)]
for name,side,n in alleles:
    cands=(scan_acc(n) if side=="acc" else scan_don(n))
    cands=[o for o in cands if o%3==0]
    for o in sorted(cands):
        if side=="acc": cx,s,_=build_acc(n,o)
        else: cx,s,_=build_don(n,o)
        p=tr(cx); ok = p.endswith("*") and len(p)*3==len(cx) and (len(cx)-1245)%3==0 and "*" not in p[:-1]
        # exonic residues lost (exonic candidates) / inserted (intronic)
        if (side=="acc" and o>0) or (side=="don" and o<0):
            k=abs(o)//3
            lost_start = (s//3+1) if side=="acc" else ((cd[n][1]-abs(o))//3+1)
            lost=f"loses {abs(o)} exonic nt (~{k} aa, aa ~{lost_start}-{lost_start+k})"
        else: lost=f"adds {abs(o)} intronic nt"
        print(f"{name}: candidate offset {o:+d}: {lost}; full-length ORF kept: {ok}; protein {len(p)-(1 if p.endswith('*') else 0)} aa")
