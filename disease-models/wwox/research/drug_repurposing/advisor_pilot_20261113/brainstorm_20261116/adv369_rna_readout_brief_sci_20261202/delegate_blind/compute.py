import sys
CDS_FILE = "/home/desktop/.claude/jobs/fe47eddf/tmp/cds_input.txt"
seq = open(CDS_FILE).read().strip().upper()
EX = {1:(1,107),2:(108,172),3:(173,230),4:(231,409),5:(410,516),6:(517,605),7:(606,791),8:(792,1056),9:(1057,1245)}
PR = {"A_F":"CACCACTGCCATGGAAATTCTCCA","A_R":"AGAGCGAGGTCCAGGGTCATTG",
      "B_F":"TTGCCATACGGATGGGAACAAGAA","B_R":"AAAGTTGCTGCGTTGCACACAA",
      "L_F":"ACAGTGAGGACGAGCTGCCT","L_R":"TCGCTCTGAGCTTCTGGTGAGG"}
def rc(s): return s[::-1].translate(str.maketrans("ACGT","TGCA"))
CODON = {}
b="TCAG"; aa="FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
i=0
for x in b:
  for y in b:
    for z in b:
      CODON[x+y+z]=aa[i]; i+=1
def exon_of(p):
    for k,(a,c) in EX.items():
        if a<=p<=c: return k
def find_all(s,p):
    r=[];i=s.find(p)
    while i!=-1: r.append(i+1); i=s.find(p,i+1)
    return r
print("len",len(seq),"start",seq[:3],"last codon",seq[-3:])
cod=[seq[i:i+3] for i in range(0,len(seq),3)]
print("codons",len(cod),"internal stops",[ (i+1,c) for i,c in enumerate(cod[:-1]) if CODON[c]=="*"], "final",CODON[cod[-1]])
print("--- Task1")
pos={}
for n,p in PR.items():
    q = rc(p) if n.endswith("R") else p
    occ_plus=find_all(seq,q)
    occ_other=find_all(seq,rc(q))
    pos[n]=(occ_plus[0],occ_plus[0]+len(p)-1) if occ_plus else None
    if occ_plus:
        s,e=pos[n]
        print(n,len(p),"nt c.%d-c.%d"%(s,e),"exon",exon_of(s),exon_of(e),"occ",len(occ_plus),"opposite-strand occ",len(occ_other),"straddle",exon_of(s)!=exon_of(e))
    else: print(n,"NOT FOUND", len(occ_other))
def delete(ivs):
    keep=[True]*len(seq)
    for a,c in ivs:
        for p in range(a,c+1): keep[p-1]=False
    return "".join(ch for ch,k in zip(seq,keep) if k)
T={"a":[],"b":[EX[5]],"c":[(410,411)],"d":[(410,426)],"e":[(410,467)],"f":[EX[4]],"g":[EX[6]],
   "h":[EX[4],EX[5]],"i":[EX[5],EX[6]],"j":[EX[4],EX[5],EX[6]],"k":[EX[7]]}
def deleted_len(ivs): return sum(c-a+1 for a,c in ivs)
print("--- Task2")
pairs={"A":("A_F","A_R"),"B":("B_F","B_R"),"L":("L_F","L_R")}
for t,iv in T.items():
    ed=delete(iv); row=[]
    for pn,(f,r) in pairs.items():
        fs,fe=pos[f]; rs,re_=pos[r]
        fdel=[ (a,c) for a,c in iv if not (c<fs or a>fe)]
        rdel=[ (a,c) for a,c in iv if not (c<rs or a>re_)]
        if fdel or rdel:
            # check whether primer still matches exactly in edited seq
            fm=find_all(ed,PR[f]); rm=find_all(ed,rc(PR[r]))
            note="no product (site overlaps deletion; fwd exact in edited:%s, rev exact in edited:%s)"%(len(fm),len(rm))
            if fm and rm: note+=" -> edited-seq match amp %d"%(rm[0]+len(PR[r])-fm[0])
            row.append("%s %s"%(pn,note))
        else:
            ln=(re_-fs+1)-sum(c-a+1 for a,c in iv if a>fe and c<rs)
            fm=find_all(ed,PR[f]); rm=find_all(ed,rc(PR[r]))
            chk=rm[0]+len(PR[r])-fm[0]
            row.append("%s %d (check from edited seq %d)"%(pn,ln,chk))
    print("(%s) del %s edited len %d :: %s"%(t,iv,len(ed)," | ".join(row)))
print("--- Task3/4")
for t,iv in T.items():
    ed=delete(iv)
    cods=[ed[i:i+3] for i in range(0,len(ed)-len(ed)%3,3)]
    stop=None
    for i,c in enumerate(cods):
        if CODON[c]=="*": stop=i+1;break
    dl=deleted_len(iv)
    if stop is None: print("(%s) no stop; len %d"%(t,len(ed))); continue
    end=3*stop
    prot="".join(CODON[c] for c in cods[:stop-1])
    extra=""
    if t=="b": extra=" codon137=%s(%s) c409+next2=%s"%(CODON[cods[136]],cods[136],ed[408:411])
    final = end==len(ed)
    jn=1056-sum(c-a+1 for a,c in iv if c<=1056)  # last base of exon 8 in edited
    if final: d=""
    else: d="junction after edited c.%d, dist stop_end->junction = %d (positive = stop upstream) >=50:%s"%(jn,jn-end,(jn-end)>=50)
    print("(%s) frame-shift of deletion %d mod3=%d; stop codon# %d, protein %d aa, triplet %s, last base c.%d, edited len %d %s%s"%(t,dl,dl%3,stop,stop-1,cods[stop-1],end,len(ed),"FINAL STOP" if final else "PREMATURE",extra))
    if d: print("     ",d)
