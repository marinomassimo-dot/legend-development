"""Re-call astrocyte profiles after thinning. Paired numerators and denominators per technical redraw."""
from pathlib import Path
import numpy as np,sys,csv
P=Path(__file__).parent
sys.path.insert(0,str(P.parent/'astro_carbon'))
import background as bg
bg.probes='Atp1a2 Atp1a1 Atp1b1 Atp1b2 Slc1a2 Slc1a3 Kcnj10 Kcnj16 Slc38a3 Slc38a5 Glul Slc4a4 Slc4a7 Slc4a8 Slc9a1 Slc12a2 Car2 Slc16a1 Slc16a3 Ckb'.split()
reference=bg.reference
def filtered(genes,pool,arrays,exclude):
    return reference(genes,pool,arrays,exclude | set(bg.probes))
bg.reference=filtered
data=bg.setup(Path(sys.argv[1]))
with (P/'peers.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('gene pooled share rank peer peer_pooled peer_share log2_distance'.split())
 w.writerows(data[-1])
with (P/'redraw.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('depth correction test draws defined lower higher p05 median p95'.split())
 for depth in [1500,3000]:
    rng=np.random.default_rng(20261229+depth)
    measures={}
    for _ in range(512):
        draws=dict(bg.draw(data,depth,rng,('basic','plex')))
        for adjust in ('basic','plex'):
            z={g:np.array(draws[(adjust,50,g)][:2]) for g in bg.probes}
            z['sum']=z['Slc38a3']+z['Slc38a5']
            for k in (50,150):
                for g in bg.probes:
                    measures.setdefault((adjust,'rank'+str(k)+'_'+g),[]).append(draws[(adjust,k,g)][3])
            def ratio(a,b):return a/b if b>0 else np.nan
            for key in list(z)+'Atp1a2/Atp1a1 Atp1a2/Slc1a2 Atp1a2/Slc1a3 Atp1a2/Glul Atp1a2/Kcnj10 Atp1a2/Slc4a4 Atp1a2/Atp1b2 Atp1a2/Slc38a3 Atp1a1/Slc1a2 Slc4a4/Slc9a1'.split():
                a,_,b=key.partition('/')
                value=ratio(z[a][1],z[a][0])
                if b:value=ratio(value,ratio(z[b][1],z[b][0]))
                measures.setdefault((adjust,key),[]).append(value)
    for (mode,key),values in measures.items():
        a=np.array(values);a=a[np.isfinite(a)]
        w.writerow([depth,mode,key,len(values),len(a),sum(a<1) if not key.startswith('rank') else '',sum(a>1) if not key.startswith('rank') else '',*(np.round(np.quantile(a,[.05,.5,.95]),4) if len(a) else ['NA']*3)])
        stream.flush()
