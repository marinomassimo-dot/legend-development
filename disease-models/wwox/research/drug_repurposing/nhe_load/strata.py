"""Exploratory state contrast within the main gate. Diagnostic of reactivity and exact matching."""
from pathlib import Path
import numpy as np,sys,csv
from collections import defaultdict
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'astro_carbon'))
import feedback as f
f.st.test=sorted(set(f.st.test+['Slc9a1','Slc4a4','Atp1a2','Slc1a2','Slc1a3']))
arms=f.st.prepare(Path(sys.argv[1]))
def ratio(x,y):return x/y if y else np.nan
def sweep(pol):
    I=[f.gate(*a,'astro',pol)[0] for a in arms]
    def get(g):
        return np.concatenate([((d-m['Ttr']) if g=='depth' else h[g] if g in ('line','lateall','earlyall','stress') else m[g])[i] for (d,m,h),i in zip(arms,I)])
    y=np.repeat([0,1],[i.sum() for i in I])
    a=get('Slc9a1');p=get('Atp1a2');d=get('depth')
    Q=get('lateall')-get('earlyall')
    Q=np.digitize(Q,np.unique(np.quantile(Q,[.33,.67])))
    L=np.minimum(get('line'),5)
    for name,state in [('union',(get('stress')+(get('Gfap')>0))>0),('GFAP',get('Gfap')>0),('other',get('stress')>0)]:
        for mode in ('plain','plex'):
            for bw,off in [(x,i/8) for x in (1,2,3,4) for i in range(8)]:
                groups=defaultdict(list)
                for i,key in enumerate(zip(np.floor(bw*np.log2(d/500)+off),L,Q,state,get('Ttr')>0 if mode=='plex' else y*0)):
                    groups[key].append(i)
                for level in [0,1]:
                    wt=np.zeros((2,len(y)))
                    for key,ids in groups.items():
                        if key[3]!=level:continue
                        parts=[np.array([i for i in ids if y[i]==k],int) for k in (0,1)]
                        mass=min(map(len,parts))
                        if mass:
                            for k,q in enumerate(parts):wt[k,q]=mass/len(q)
                    def fold(x):
                        u,v=wt@x
                        return ratio(v,u)
                    yield [pol,name,mode,bw,off,level,*np.sum(wt>0,axis=1),*((wt>0)@(a>0).astype(int)),
                           ratio(fold(a),fold(d)),ratio(fold(p),fold(d)),ratio(fold(a),fold(p)),fold(a>0)]
summary=defaultdict(list)
with (P/'states.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('gate state mode bins offset positive nC nL hitC hitL NHE A2 NHE_A2 detect'.split())
    for pol in ('full','wide','clean'):
        for row in sweep(pol):
            w.writerow(row[:10]+list(np.round(row[10:],5)))
            summary[tuple(row[:3]+[row[5]])].append(row[6:])
with (P/'state_summary.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('gate state mode positive nC nL hitC hitL defined lower higher minimum median maximum'.split())
    for key,values in summary.items():
        v=np.asarray(values);z=v[:,4];z=z[np.isfinite(z)]
        w.writerow([*key,*np.median(v[:,:4],axis=0),len(z),sum(z<1),sum(z>1),*(np.round(np.quantile(z,[0,.5,1]),5) if len(z) else ['NA']*3)])
