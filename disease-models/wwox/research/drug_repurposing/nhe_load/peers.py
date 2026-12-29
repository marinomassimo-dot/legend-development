"""Descriptive specificity within the post hoc marker split. Restrict to finite, paired reference genes."""
from pathlib import Path
import numpy as np,sys,csv
from collections import defaultdict
P=Path(__file__).parent
sys.path.insert(0,str(P.parent/'astro_carbon'))
import feedback as f
with (P.parent/'nbc_buffer'/'peers.tsv').open() as stream:
    peers=[r['peer'] for r in csv.DictReader(stream,delimiter='\t') if r['gene']=='Slc9a1']
assert len(set(peers))==150 and 'Slc9a1' not in peers
genes=['Slc9a1']+peers
f.st.test=sorted(set(f.st.test+genes))
arms=f.st.prepare(Path(sys.argv[1]))
with (P/'specificity.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('gate width count contrast value comparators less equal percentile'.split())
 for gate in ('full','wide'):
    I=[f.gate(*a,'astro',gate)[0] for a in arms]
    def get(g):
        return np.concatenate([((d-m['Ttr']) if g=='depth' else h[g] if g in ('line','lateall','earlyall','stress') else m[g])[i] for (d,m,h),i in zip(arms,I)])
    y=np.repeat([0,1],[i.sum() for i in I])
    d=get('depth')
    Q=get('lateall')-get('earlyall')
    Q=np.digitize(Q,np.unique(np.quantile(Q,[.33,.67])))
    flag=(get('stress')+(get('Gfap')>0))>0
    z=np.column_stack([get(g) for g in genes])
    for width in (1,2):
        groups=defaultdict(list)
        for i,k in enumerate(zip(np.floor(width*np.log2(d/500)),np.minimum(get('line'),5),Q,flag)):groups[k].append(i)
        wt=np.zeros((2,len(y)))
        for k,ids in groups.items():
            parts=[np.array([i for i in ids if y[i]==j],int) for j in (0,1)]
            mass=min(map(len,parts))
            if mass:
                for j,q in enumerate(parts):wt[j,q]=mass/len(q)
        for count in ('molecules','detection'):
            x,den=(z,d) if count=='molecules' else (z>0,np.ones(len(y)))
            def fold(select):
                a=wt*select
                v=(a@x)/(a@den)[:,None]
                return np.divide(v[1],v[0],out=np.full(len(genes),np.nan),where=v[0]>0)
            a,b,c=fold(flag),fold(~flag),fold(True)
            delta=np.divide(a,b,out=np.full(len(genes),np.nan),where=b>0)
            for tag,v in [('all',c),('positive',a),('negative',b),('interaction',delta)]:
                ref=v[1:][np.isfinite(v[1:])]
                low=sum(ref<v[0]);eq=sum(ref==v[0])
                assert np.isfinite(v[0])
                w.writerow([gate,width,count,tag,round(v[0],5),len(ref),low,eq,round((low+.5*eq)/len(ref),5)])
