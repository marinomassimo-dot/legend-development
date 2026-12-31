"""Public K562 chemical-genetic interaction data. Read symbol only where unique."""
from tools_vt import *
import numpy as np
from collections import Counter
def run(path):
    with open(path/'c381.sd01.csv')as f: raw=list(csv.DictReader(f))
    assert len(raw)==18879 and len(set(t['#GeneID'] for t in raw))==len(raw)
    p=np.array([float(t['casTLE p-value'])for t in raw])
    o=np.argsort(p)
    q=np.zeros_like(p)
    q[o]=np.minimum.accumulate((p[o]*len(p)/np.arange(1,len(p)+1))[::-1])[::-1].clip(0,1)
    f=np.array([int(t['10% FDR (1=yes, 0=no)'])for t in raw])
    a,b,c=np.array([[float(t[m])for t in raw]for m in ('casTLE Effect 1','casTLE Effect 2','Combo casTLE Effect')])
    s=np.array([t['Symbol']for t in raw]);freq=Counter(s)
    groups={'target':'WWOX','V0':' '.join(t for t in s if t.startswith('ATP6V0')),'V1':' '.join(t for t in s if t.startswith('ATP6V1')),'accessory':'ATP6AP1 ATP6AP2 ATP6AP1L','RAVE':'DMXL1 DMXL2 ROGDI WDR7','TLDc':'TBC1D24 OXR1 NCOA7 TLDC1 TLDC2 KIAA1609 MEAK7','membrane':'CLCN3 CLCN4 CLCN7 SLC9A6 SLC9A9 SLC17A7 SLC32A1 TMEM175 MCOLN1','SV':'SYP SV2A SV2B SV2C VAMP2 SYN1 SYNJ1 DNAJC6 HSPA8','transport':'VPS35 VPS29 VPS26A VPS26B VPS35L GGA1 RAB7A SNX27'}
    missing=[];rows=[];summary=[]
    for group,names in groups.items():
        ix=np.flatnonzero(np.isin(s,names.split()))
        for y in names.split():
            if not freq[y]:missing.append([group,y])
        for i in ix:
            assert freq[s[i]]==1
            r=raw[i]
            rows.append([group,s[i],r['#GeneID'],r['# elements 1'],r['# elements 2'],a[i],b[i],c[i],r['Combo casTLE Score'],p[i],q[i],r['Minimum Effect Estimate'],r['Maximum Effect Estimate'],f[i]])
        summary.append([group,len(ix),sum(a[ix]*b[ix]>0),sum((a[ix]>0)&(b[ix]>0)),sum((a[ix]<0)&(b[ix]<0)),sum(f[ix]*(c[ix]>0)),sum(f[ix]*(c[ix]<0))])
    i=list(s).index('WWOX')
    n=len(p)
    write('c381_inputs','file sha256 rows original_hits BH10 mismatch nominal_all strong_as_WWOX min_as_WWOX',[('c381.sd01.csv',sha(path/'c381.sd01.csv'),n,sum(f),sum(q<=.1),sum(f!=(q<=.1)),sum(p<.05),sum(p<=p[i]),sum(c<=c[i]))])
    write('c381_screen','module symbol id elements1 elements2 rep1 rep2 combined score nominal_p BH_recomputed minimum maximum published_hit',rows)
    write('c381_modules','module tested both_signed_same both_positive both_negative resistance_hits sensitivity_hits',summary)
    write('c381_unmatched','module symbol',missing)
if __name__=='__main__':run(Path(sys.argv[1]))
