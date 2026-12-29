"""Re-call astrocyte profiles after thinning. Paired numerators and denominators per technical redraw."""
from pathlib import Path
import numpy as np,sys,csv
P=Path(__file__).parent
sys.path.insert(0,str(P.parent/'astro_carbon'))
import background as bg
bg.probes='Ckb Ckmt1 Slc6a8 Glul Slc38a3 Slc38a5 Atp1a2'.split()
data=bg.setup(Path(sys.argv[1]))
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
            def ratio(a,b):return a/b if b>0 else np.nan
            for key in list(z)+['sum/Glul','Slc38a3/Glul','Ckb/Glul','Slc6a8/Ckb']:
                a,_,b=key.partition('/')
                value=ratio(z[a][1],z[a][0])
                if b:value=ratio(value,ratio(z[b][1],z[b][0]))
                measures.setdefault((adjust,key),[]).append(value)
    for (mode,key),values in measures.items():
        a=np.array(values);a=a[np.isfinite(a)]
        w.writerow([depth,mode,key,len(values),len(a),sum(a<1),sum(a>1),*(np.round(np.quantile(a,[.05,.5,.95]),4) if len(a) else ['NA']*3)])
        stream.flush()
