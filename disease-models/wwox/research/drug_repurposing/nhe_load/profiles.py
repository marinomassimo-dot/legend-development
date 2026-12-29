"""Public GSE158684. Reuse matching from astro_carbon with a held-out module."""
from pathlib import Path
import numpy as np,sys,csv,hashlib
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'astro_carbon'))
import feedback as f
F=Path(sys.argv[1])
for row in csv.DictReader(open(P.parent/'astro_carbon/inputs.tsv'),delimiter='\t'):
    if row['file'].startswith('GSE158684'):
        assert hashlib.sha256((F/'geo/GSE158684'/row['file']).read_bytes()).hexdigest()==row['sha256']
genes='Slc4a4 Car2 Car4 Car7 Car14 Car12 Car13 Slc4a2 Slc4a7 Slc4a8 Slc9a1 Atp1a2 Slc1a2 Slc1a3 Slc38a3 Kcnj10 Slc16a1 Slc16a3'.split()
assert not set(genes)&set(sum(f.st.stages(F).values(),[]))
f.st.test=sorted(set(genes+f.st.test))
arms=f.st.prepare(F)
from collections import defaultdict
def split(rows):
    ans=defaultdict(list)
    for i,r in enumerate(rows):ans[tuple(r)].append(i)
    return list(ans.values())
def div(x,y):return x/y if y else np.nan
def fold(w,x,d):
    a,b=w@x;c,e=w@d
    return div(b*c,a*e)
def main(cell,policy):
    sets=[f.gate(*a,cell,policy) for a in arms]
    n=[int(i.sum()) for i,_ in sets]
    y=np.repeat([0,1],n)
    def get(g):
        return np.concatenate([((d-m['Ttr']) if g=='depth' else m[g] if g in m and g not in ['earlyall','lateall'] else h[g])[i] for (d,m,h),(i,x) in zip(arms,sets)])
    depth=get('depth')
    a,p,e1,e2,b=[get(g) for g in ('Slc9a1','Atp1a2','Slc1a3','Slc1a2','Slc4a4')]
    hit=(a>0)
    for k in (0,1):
        m=y==k
        c.writerow([cell,policy,k,n[k],*[int(v[m].sum()) for v in [a,hit,hit&(p>0),hit&(p>0)&(e2>0),hit&(p>0)&(e1>0)&(e2>0),hit&(p>0)&(e1>0)&(e2>0)&(b>0)]],int(max(a[m]))])
    def report(method,wt):
        wt=wt/wt.sum(axis=1,keepdims=True)
        nz=wt>0
        # Sensitivity to one nucleus at fixed weights.
        loo=[]
        for i in np.flatnonzero(nz.any(axis=0)):
            w=wt.copy();w[:,i]=0
            loo.append(fold(w,a,depth))
        def peak(x):
            return np.divide((wt*x).max(axis=1),wt@x,out=np.full(2,np.nan),where=wt@x>0)
        out=[*np.sum(nz,axis=1),*(nz @ hit.astype(int)),*(1/(wt*wt).sum(axis=1)),*peak(a),fold(wt,a,depth),
             fold(wt,hit,np.ones(len(y))),fold(wt,a,p),fold(wt,p,depth),fold(wt,a,e2),fold(wt,a,e1),fold(wt,a,b),
             min(loo,default=np.nan),max(loo,default=np.nan)]
        r.writerow([cell,policy,method,*np.round(out,5)])
    report('all',np.stack([y==0,y==1]))
    v,_=f.overlap(np.concatenate([x[i] for i,x in sets]),y)
    report('overlap',v)
    if cell!='astro':return
    for mode in ('base','stage','mix','react','plext'):
        x=np.concatenate([f.make(*a,mode)[i] for a,(i,_) in zip(arms,sets)])
        report(mode,f.overlap(x,y)[0])
    # Common-support strata, never conditioned on a target.
    D=np.floor(np.log2(depth/500))
    L=np.minimum(get('line'),5)
    stage=(get('lateall')-get('earlyall'))
    cuts=np.unique(np.quantile(stage,[.33,.67]))
    Q=np.digitize(stage,cuts)
    stress=(get('stress')+(get('Gfap')>0))>0
    plex=get('Ttr')>0
    variants=[('phase_%s_%s_%s'%(bw,off,gate),[np.floor(bw*np.log2(depth/500)+off/8),L,Q,stress]+([plex] if gate=='plex' else []))
              for bw in (1,2,3,4) for off in range(8) for gate in ('plain','plex')]
    variants += [('reactive',[D,L,Q])]
    for method,keys in variants+[('depth',[D]),('identity',[D,L]),('state',[D,L,Q,stress]),('state_ttr',[D,L,Q,stress,plex]),
                         ('depth_half',[np.floor(2*np.log2(depth/500)),L,Q,stress]),('quiet',[D,L,Q]),('ttr',[D,plex])]:
        v=np.zeros((2,len(y)))
        for ids in split(zip(*keys)):
            parts=[np.array([i for i in ids if y[i]==k and (method!='quiet' or not stress[i]) and (method!='reactive' or stress[i])],int) for k in (0,1)]
            mass=min(map(len,parts))
            if not mass:continue
            for k,q in enumerate(parts):v[k,q]=mass/len(q)
        if v.sum():report(method,v)
with (P/'contacts.tsv').open('w') as co,(P/'support.tsv').open('w') as out:
    c=csv.writer(co,delimiter='\t',lineterminator='\n');r=csv.writer(out,delimiter='\t',lineterminator='\n')
    c.writerow('cell gate loss n NHE_umi NHE NHE_A2 NHE_A2_E2 NHE_A2_E1_E2 NHE_A2_E1_E2_NBC max_UMI'.split())
    r.writerow('cell gate method control loss hitC hitL essC essL max_shareC max_shareL NHE detect NHE_A2 A2 NHE_E2 NHE_E1 NHE_NBC omit_low omit_high'.split())
    for cell in ('astro','ex','inh'):
        for pol in ('full','clean','wide'):main(cell,pol)
