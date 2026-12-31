"""Aggregate public neuronal screen results and check row definitions against author calls."""
from slice_check import read
from tools_vt import *
import numpy as np
from collections import Counter
terms='WWOX ATP6V0C ATP6V0A1 ATP6V0D1 ATP6V1A ATP6V1B2 ATP6V1G1 ATP6V1G2 ATP6V1D ATP6V1F ATP6AP1 ATP6AP2 DMXL1 DMXL2 ROGDI WDR7 TBC1D24 OXR1 NCOA7 HCN1 HCN2 PDE4B PDE4D SLC9A9 SLC17A7 SLC32A1 GCLC GCLM GSS GSR GPX1 SYP PSAP'.split()
def run(d):
    url='https://static-content.springer.com/esm/art%3A10.1038%2Fs41593-021-00862-0/MediaObjects/41593_2021_862_MOESM'
    write('tian_sources','file bytes sha256 url',[(name,(d/name).stat().st_size,sha(d/name),url+str(ix)+'_ESM.xlsx') for name,ix in [('neural.xlsx',3),('number.xlsx',5),('crop.xlsx',6)]])
    out=[];qc=[];labels={};by={}
    for i,(s,t)in enumerate(read(d/'neural.xlsx',range(1,11))):
        cols='ABCDEF' if i<8 else 'BCDEFG'
        rows=sorted(int(k[1:]) for k in t if k.startswith(cols[0]) and k[1:]!='1')
        genes=np.array([str(t[cols[0]+str(k)])for k in rows]);labels[s]=set(genes)
        y=np.array([[float(t[c+str(k)])for c in cols[2:]]for k in rows])
        v,p,sc,hits=y.T
        ok=p>0
        diff=np.abs(sc[ok]+v[ok]*np.log10(p[ok]))
        qc.append([i+1,s,len(genes),len(set(genes)),(hits==-1).sum(),(hits==1).sum(),(~ok).sum(),diff.max(),(diff>.0001).sum()])
        by[s]={g:(a,b)for g,a,b in zip(genes,sc,hits)if g}
        for g in terms:
            take=np.flatnonzero(genes==g)
            if not len(take):out.append([s,g,*[None]*8])
            for j in take:
                out.append([s,g,rows[j],t[cols[1]+str(rows[j])],*y[j],(abs(sc)>=abs(sc[j])).sum(),len(rows)])
    write('tian_screens','screen gene row TSS standardised p score class abs_ge row_n',out)
    write('tian_counts','index screen TSS_rows genes negative positive zero_p max_formula_error_gt0 n_abs_gt_0.0001',qc)
    a,b,c=list(by)[0],list(by)[8],list(by)[9]
    seen=set(by[a])&set(by[b])&set(by[c])
    # Restrict to unambiguous rows in each screen.
    ns=[]
    for s,t in read(d/'neural.xlsx',[1,9,10]):
        k='A'if s==a else 'B';ct=Counter(v for i,v in t.items()if i[0]==k and i[1:]!='1')
        seen&={g for g in ct if ct[g]==1}
    for lo,hi in [(0,1e9),(0,5),(5,6),(6,10),(10,1e9)]:
        keys=sorted(g for g in seen if by[a][g][1]==-1 and lo<=abs(by[a][g][0])<hi)
        vals=np.array([[by[s][g][1]for s in (b,c)]for g in keys]).reshape(-1,2)
        ns.append([lo,hi,len(keys),*(vals==-1).sum(0),(vals==-1).all(1).sum(),(vals==0).all(1).sum(),(vals==1).any(1).sum()])
    write('tian_selected','lo hi primary_negative_unique wt_repeat ncrm_repeat both_negative both_unresolved opposite_either',ns)
    # Only public group labels and counts. No sequence fields are used.
    ids=[]
    for s,t in read(d/'crop.xlsx',[1,2,3,4]):
        rows=[int(k[1:])for k,v in t.items()if k[0]=='B'and v=='WWOX']
        ids.append([s,len(rows),','.join(map(str,rows))or None])
    write('tian_inclusion','group WWOX_rows indices',ids)
if __name__=='__main__':run(Path(sys.argv[1]))
