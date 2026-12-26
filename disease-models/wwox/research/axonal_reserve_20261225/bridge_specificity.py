"""Exploratory PV guide specificity. Counts of unusual profiles are descriptive, not p-values."""
import gzip
import json
import sys
import hashlib
from pathlib import Path
import numpy as np
from mosaic import animals
from pv_transfer import save
from resolution import feature_columns


def run(cache,out):
    for line in Path(__file__).with_name('receiver.sha256').read_text().splitlines():
        digest,name=line.split()
        assert hashlib.sha256((cache/name).read_bytes()).hexdigest()==digest
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    def get(f):
        return np.frombuffer(gzip.decompress((cache/(f+'.gz')).read_bytes()),fields[f]['arrType'].lower())
    def names(f):
        return [s for s,n in fields[f]['valCounts']]
    targets=names('gene_target')
    keep=(get('region_level2')==names('region_level2').index('Isocortex')) & (get('predicted_subclass')==names('predicted_subclass').index('052 Pvalb Gaba')) & (get('neuron_type')==names('neuron_type').index('GABA'))
    keep &= ~np.isin(get('gene_target'),[targets.index(x) for x in ('Unassigned','Multiple')])
    d=get('numRNAUMIs')[keep].astype(float)
    genes,y=feature_columns(cache,keep,d,['Gclc','Gclm','Ckmt1','Nnt','Ckb','Slc12a5'],'reserve.sha256')
    extra,z=feature_columns(cache,keep,d,['Gpx1','Slc25a39','Slc1a1','Sod2','Prdx3','Txnrd2','Keap1'],'bridge.sha256')
    y=np.c_[y,z,y[:,:2].sum(1)]
    genes+=extra+['GCLsum']
    a=get('gene_target')[keep].astype(int)
    mouse=get('source')[keep]
    families=animals(cache/'media-3.xlsx')
    lit=np.array([families[x][0] for x in names('source')])[mouse]
    group=get('predicted_group')[keep]
    batch=get('batch')[keep]
    ctrl=[targets.index(x) for x in ('Non_target','Safe_target')]
    w=targets.index('Wwox')
    indices=np.argsort(a)
    split=np.split(indices,np.cumsum(np.bincount(a,minlength=len(targets)))[:-1])
    controls=np.concatenate([split[k] for k in ctrl])
    rows=[]
    stress=[]
    for b,fine in [(3,False),(5,False),(10,False),(5,True)]:
        def score(t,omit=0):
            ix=np.r_[split[t],controls]
            if omit:
                ix=ix[lit[ix]!=omit-1]
            tag=np.select([a[ix]==j for j in ctrl],[1,2],0)
            dep=d[ix]
            k=np.c_[mouse[ix],batch[ix],np.searchsorted(np.quantile(dep,np.arange(1,b)/b),dep)]
            if fine:
                k=np.c_[k,group[ix]]
            k=np.unique(k,axis=0,return_inverse=True)[1].ravel()
            n=np.bincount(3*k+tag,minlength=3*(k.max()+1)).reshape(-1,3)
            wt=n.min(1)[k]/n[k,tag]
            use=wt>0
            shared=int(n.min(1).sum())
            l=len(np.unique(lit[ix][use]))
            def sums(data):
                return np.stack([(data[tag==j]*wt[tag==j,None]).sum(0) for j in range(3)])
            raw=y[ix]
            with np.errstate(divide='ignore',invalid='ignore'):
                x=[sums(raw*1e6/dep[:,None]),sums(raw)/sums(dep[:,None]),sums(raw>0)]
                folds=np.stack([m[0]/m[1:] for m in x])
            return shared,l,folds
        wt,l,obs=score(w)
        # Refit stratum boundaries after excluding each litter.
        removed=np.stack([score(w,int(i)+1)[2] for i in np.unique(lit)])
        # Compare equally processed guides on similar target support. Controls recur.
        others=[]
        for t in range(len(targets)):
            if t==w or t in ctrl or len(split[t])<.75*wt:
                continue
            n,j,rat=score(t)
            if j>=7 and .75*wt<=n<=1.25*wt:
                others.append(rat)
        alt=np.array(others)
        for k,metric in enumerate(['cpm','pooled','detection']):
            for idx,g in enumerate(genes):
                pair=obs[k,:,idx]
                ok=np.all(np.isfinite(alt[:,k,:,idx]),axis=1)
                both=(alt[:,k,:,idx]<=pair).all(1)&ok
                rows.append([b,int(fine),wt,l,metric,g,*pair,*removed[:,k,:,idx].min(0),*removed[:,k,:,idx].max(0),ok.sum(),both.sum()])
            for gs in [('GCLsum','Ckmt1'),('GCLsum','Ckmt1','Nnt'),('GCLsum','Gpx1'),('Gpx1','Ckmt1'),('GCLsum','Gpx1','Ckmt1'),('Ckb','Slc12a5')]:
                idx=[genes.index(g) for g in gs]
                u=alt[:,k][:,:,idx]
                ok=np.isfinite(u).all((1,2))
                pts=np.concatenate([obs[k][None,:,:][:,:,idx],u[ok]],axis=0).reshape(ok.sum()+1,-1)
                # Compare each target against the same set. A nondominated point may be unexceptional.
                dom=np.ones((len(pts),len(pts)),dtype=bool)
                for col in pts.T:
                    dom &= col[:,None] <= col[None,:]
                counts=dom.sum(0)-1
                stress.append([b,int(fine),wt,l,metric,'+'.join(gs),ok.sum(),counts[0],
                               sum(counts[1:]<=counts[0]),sum(counts[1:]==0)])
    save(out/'bridge_specificity.tsv','bins subgroup weight litters metric gene nt safe min_nt min_safe max_nt max_safe eligible lower_both',rows)
    save(out/'bridge_joint.tsv','bins subgroup weight litters metric endpoints eligible lower_all as_isolated no_lower',stress)


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
