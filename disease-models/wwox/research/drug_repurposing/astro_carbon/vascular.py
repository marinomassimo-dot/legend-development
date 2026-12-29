"""Where does Slc38a3 occur? Disjoint assignments and an RNA-accounting identity."""
import numpy as np
from pathlib import Path
import math,sys
import stage as st
e=st.e
P=Path(__file__).parent
sets={'endothelial':'Cldn5 Pecam1 Kdr Flt1 Slco1a4 Esam Emcn Mfsd2a Abcb1a Vwf',
      'mural':'Rgs5 Pdgfrb Abcc9 Kcnj8 Acta2', 'astrocyte':' '.join(st.markers),
      'neural':'Gad1 Gad2 Slc32a1 Slc17a7 Camk2a Satb2','oligo':'Sox10 Olig2 Pdgfra Cspg4',
      'plexus':'Aqp1 Foxj1 Kl Ttr', 'immune':'C1qa Cx3cr1 Tyrobp'}
genes='Slc38a3 Slc38a5 Slc13a3 Slc13a5 Slc1a4 Slc1a5 Atp1a2 Mmaa Mut Gpt2 Mpc1 Mpc2 Glul Slc16a1 Slc16a7'.split()
e.genes=sorted(set(genes+' '.join(sets.values()).split()))
D=[e.read(Path(sys.argv[1]),arm,[]) for arm in ('ctrl','ko')]
rows=[];part=[]
def assign(m,d,end,astro,exclude):
    mask={}
    for k,p in sets.items():
        minimum={'endothelial':end,'mural':2,'astrocyte':astro}.get(k,2)
        mask[k]=sum((m[g]>0).astype(int) for g in p.split())>=minimum
    count=sum(v.astype(int) for v in mask.values())
    ok=(d-m['Ttr']>=500) if exclude else d>=500
    Z={k:v&ok&(count==1) for k,v in mask.items()}
    Z.update(mixed=ok&(count>1),unassigned=ok&(count==0),shallow=~ok)
    assert np.all(sum(v.astype(int) for v in Z.values())==1)
    return Z
for end in [2,3,4]:
    for ast in [3,4]:
        for rem in [0,1]:
            args=(end,ast,rem)
            splits=[]
            for arm,(d,m,h) in zip(['ctrl','ko'],D):
                z=assign(m,d,*args)
                size=d-rem*m['Ttr']
                out={}
                for k,I in z.items():
                    w=size[I].sum()/size.sum()
                    for g in genes:
                        n=m[g][I].sum()
                        rate=n/size[I].sum()*1e6 if w else np.nan
                        rows.append([*args,arm,k,g,int(I.sum()),int(size[I].sum()),int(n),
                                int(sum(m[g][I]>0)),round(w,6),round(rate,5) if w else 'NA'])
                        out[k,g]=w,rate
                splits.append(out)
            # Exact symmetric decomposition of aggregate CPM variation for measured groups.
            # An empty bin has no support for a within-group direction.
            for k,g in splits[0]:
                a,x=splits[0][k,g]
                b,y=splits[1][k,g]
                change=b*y-a*x if a and b else b*y if b else -a*x if a else 0
                abundance=(a+b)*(y-x)/2 if a and b else None
                share=(b-a)*(x+y)/2 if a and b else None
                if a and b:assert abs(change-share-abundance)<1e-8
                part.append([*args,k,g,*[round(x,6) if x is not None else 'NA' for x in
                                      (change,abundance,share,y/x if a and b and x else None)]])
e.save('vascular','endo_gate astro_gate remove_ttr arm group gene n umi molecules positive fraction_rna cpm',rows)
e.save('shares','endo_gate astro_gate remove_ttr group gene delta_cpm within_component share_component within_ratio',part)
