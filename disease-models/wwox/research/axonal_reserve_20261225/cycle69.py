"""GABA subclasses, public mosaic. Pass cache and output path. No inference of flux."""
import numpy as np
from pathlib import Path
import sys,json,gzip
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
cache,out=map(Path,sys.argv[1:])
manifest=Path(__file__).with_name('cycle69.sha256')
genes=[l.split()[1][:-4] for l in manifest.read_text().splitlines()]
fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
def meta(k):
    return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
def names(k):return [s for s,n in fields[k]['valCounts']]
tag=meta('gene_target')
target=names('gene_target')
assert target[2:4]==['Non_target','Safe_target']
keep=(meta('neuron_type')==names('neuron_type').index('GABA'))&(meta('region_level2')==names('region_level2').index('Isocortex'))&(tag>=2)
a=tag[keep]
keys={k:meta(k)[keep] for k in ['source','batch','predicted_group','predicted_subclass']}
subnames=names('predicted_subclass')
sc=np.array([int(n.split()[0]) if n.split()[0].isdigit() else -1 for n in subnames])[keys['predicted_subclass']]
assert 'Pvalb chandelier' in next(n for n in subnames if n.startswith('051 '))
d=meta('numRNAUMIs')[keep].astype(float)
labels,mat=feature_columns(cache,keep,d,genes,manifest.name)
assert labels==genes
info=animals(cache/'media-3.xlsx')
lit=np.array([info[name][0] for name in names('source')])[keys['source']]
x=mat
x=np.column_stack([x*1e6/d[:,None],x,x>0])
key=np.unique(np.column_stack(list(keys.values())),axis=0,return_inverse=True)[1].ravel()
ww=target.index('Wwox')
def evaluate(sel,n,other=False):
    # Refit pooled depth quantiles for each perturbation and matched comparison.
    ids=np.flatnonzero(sel)
    idx=ids[np.argsort(a[ids],kind='stable')]
    arms=np.split(idx,np.cumsum(np.bincount(a[idx],minlength=len(target)))[:-1])
    ctr=np.r_[arms[2],arms[3]]
    if not len(arms[ww]) or not len(arms[2]) or not len(arms[3]):return
    state={}
    for label in [ww]+([i for i in range(4,len(target)) if i!=ww] if other else []):
        z=arms[label]
        if len(z)==0:continue
        cuts=np.quantile(d[np.r_[z,ctr]],np.arange(1,n)/n)
        token=tuple(np.floor(cuts))
        def groups(ids):
            b=key[ids]*n+np.searchsorted(cuts,d[ids])
            u,k,f=np.unique(b,return_inverse=True,return_counts=True)
            k=k.ravel()
            y=np.zeros((len(f),x.shape[1]))
            np.add.at(y,k,x[ids])
            return u,k,f,y/f[:,None]
        if token not in state:
            if len(state)>8:state.clear()
            state[token]=[groups(arm) for arm in arms[2:4]]
        u,k,f,y=groups(z)
        w=f.copy()
        aligned=[y]
        for c,_,size,v in state[token]:
            p=np.minimum(np.searchsorted(c,u),len(c)-1)
            w=np.minimum(w,np.where(c[p]==u,size[p],0))
            aligned.append(v[p])
        if not w.sum():continue
        effective=z[w[k]>0]
        armsums=(np.array(aligned)*w[None,:,None]).sum(1)
        ratio=np.divide(armsums[0],armsums[1:].mean(0),out=np.full(x.shape[1],np.nan),where=armsums[1:].sum(0)>0)
        yield label,w.sum(),len(set(lit[effective])),len(set(keys['source'][effective])),ratio,armsums
from itertools import combinations
rows=[]
background=[]
reference=['Vdac1','Tomm20','Ndufs1','Sdha']
def calc(s):
    v={k:s[:,genes.index(k)] for k in genes}
    ref=np.prod([v[k] for k in reference],axis=0)**.25
    with np.errstate(divide='ignore',invalid='ignore'):
        v['Ckmt1/ref']=v['Ckmt1']/ref
        v['Ckmt1/Ckb']=v['Ckmt1']/v['Ckb']
        v['Mpc1/ref']=v['Mpc1']/ref
        v['ref']=ref
    return {k:[*b,b[0]/b[1:].mean()] for k,b in v.items() if np.isfinite(b).all() and min(b)>0}
for cl in (49,52,53):
    sel=sc==cl
    for nb in (3,5,10):
        group=list(evaluate(sel,nb,True))
        assert group[0][0]==ww
        sz=group[0][1]
        for j,scale in enumerate(['cpm','count','detected']):
            z=[(w,calc(np.split(s,3,axis=1)[j]/w)) for _,w,_,_,_,s in group]
            for f,(_,_,_,val) in z[0][1].items():
                if f not in ('Ckmt1','Ckmt1/ref','Ckmt1/Ckb','Mpc1','Mpc1/ref','Slc16a7','Slc6a8','Ckb'):continue
                dist=np.array([v[f][-1] for w,v in z[1:] if abs(w-sz)<=sz/4 and f in v])
                if len(dist):
                    background.append([cl,nb,scale,f,sz,val,len(dist),np.median(dist),int((dist<=val).sum()),int((dist>=val).sum())])
    sel=sel&np.isin(a,[ww,2,3])
    t=np.where(a[sel]==ww,0,a[sel]-1)
    def fit(cols,active):
        u=np.unique(np.column_stack(cols),axis=0,return_inverse=True)[1].ravel()
        freq=np.bincount(u[active]*3+t[active],minlength=(max(u)+1)*3).reshape(-1,3)
        return active*freq.min(1)[u]/np.maximum(freq[u,t],1)
    labels=['Lamp5','Reln','Ndnf','Cplx3'] if cl==49 else ['Lamp5','Reln']
    for nb in (3,5,10):
        base=[key[sel],np.searchsorted(np.quantile(d[sel],np.arange(1,nb)/nb),d[sel])]
        all_obs=np.ones(len(t),bool)
        w0=fit(base,all_obs)
        for k in range(len(labels)+1):
            for combo in combinations(labels,k):
                cols=base+[mat[sel,genes.index(g)]>0 for g in combo]
                w=fit(cols,all_obs)
                if w.sum()==0:continue
                assert np.all(w[w0==0]==0)
                for mode,weight in [('select',w0*(w>0)),('common',fit(base,w>0)),('balance',w)]:
                    scale=np.bincount(t,weights=weight)
                    b=np.stack([np.average(x[sel][t==j],axis=0,weights=weight[t==j]) for j in range(3)])
                    for part,name in zip(np.split(b,3,axis=1),['cpm','count','detected']):
                        for f,values in calc(part).items():
                            if f not in ('Ckmt1','Ckmt1/ref','Ckmt1/Ckb','Mpc1','Mpc1/ref','Slc16a7','Slc6a8','Ckb','ref'):continue
                            rows.append([cl,nb,'+'.join(combo) or 'base',mode,name,f,*scale,*values])
save(out/'cycle69_match.tsv','class bins markers step scale feature weight_guide weight_nt weight_safe guide nt safe fold',rows)
save(out/'cycle69_other.tsv','class bins scale feature weight fold other_n median lower_equal higher_equal',background)
