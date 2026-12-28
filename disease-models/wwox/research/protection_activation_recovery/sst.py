"""Within-panel sensitivity and descriptive label shuffle on common support."""
from pathlib import Path
import gzip,sys,json,hashlib
import numpy as np
from statecell import load_arms,save,get,HERE
from within import match
from public_features import expand


def guide_meta(cache):
    for line in (HERE/'guidemeta.sha256').read_text().splitlines():
        h,name=line.split()
        p=cache/name
        if not p.exists():get(cache,name,'metaFields/'+name[:-3]+'.bin.gz')
        assert hashlib.sha256(p.read_bytes()).hexdigest()==h
    fields={f['name']:f for f in json.loads((cache/'dataset.json').read_text())['metaFields']}
    read=lambda f:np.frombuffer(gzip.decompress((cache/(f+'.gz')).read_bytes()),fields[f]['arrType'].lower())
    tag=[i for i,(l,n) in enumerate(fields['gene_target']['valCounts']) if l in ('Wwox','Non_target','Safe_target')]
    keep=np.isin(read('gene_target'),tag)
    assert np.all(read('num_guides')[keep]==1)
    return fields,read('guideUMIs')[keep],read('num_genes')[keep]


def contrast(means):
    # Each row has Gria1, 2, 3, 4 then a Wwox negative/engagement check.
    combined=means[1:].mean(0)
    y=np.vstack([means,combined])
    ratios=np.column_stack([y[:,3]/y[:,:3].sum(1),y[:,3,None]/y[:,:3],y[:,3],y[:,:3].sum(1),y[:,4]])
    return ratios,ratios[0]/ratios[1:]


def run(cache,out):
    out.mkdir(exist_ok=True,parents=True)
    genes,_,arms,depth,x,source,litter,cat,ctx,hip,exc,inh,pv,th,nn=load_arms(cache)
    a=dict(zip(genes,x.T))
    a.update(expand(cache,'assembly.sha256',depth))
    labels,gu,div=guide_meta(cache)
    assert len(gu)==len(depth)
    sub=lambda code: np.isin(cat[:,3],[i for i,(l,_) in enumerate(labels['predicted_subclass']['valCounts']) if l.startswith(code+' ')])
    rows=[]
    sim=[]
    for group,sel in [('SST',ctx&inh&sub('053')),('PV',ctx&inh&pv),('SST_plus',ctx&inh&(sub('053')|sub('056')))]:
        for mode,bins in [('base',5),('depth',3),('depth',10),('guide',5),('complexity',5),('upper_guide',5),('lower_guide',5)]:
            use=sel.copy()
            categories=cat
            if mode=='guide':categories=np.column_stack([cat,gu>10])
            if mode=='complexity':categories=np.column_stack([cat,div>np.median(div[use])])
            if mode=='upper_guide':use&=gu>10
            if mode=='lower_guide':use&=gu<=10
            ix,w,st=match(use,bins,arms,depth,categories)
            arm=arms[ix]
            data=np.column_stack([a[g][ix]*1e6/depth[ix] for g in ['Gria1','Gria2','Gria3','Gria4','Wwox']])
            def avg(use):
                return np.stack([np.average(data[q],axis=0,weights=w[q])
                                 for j in range(3) for q in [use&(arm==j)]])
            y,z=contrast(avg(arm>=0))
            lo=np.stack([contrast(avg(litter[ix]!=l))[1][-1] for l in np.unique(litter[ix])])
            single=[]
            for stratum in np.unique(st[arm==0]):
                if (arm[st==stratum]==0).sum()==1:
                    single.append(contrast(avg(st!=stratum))[1][-1])
                else:
                    for idx in np.flatnonzero((arm==0)&(st==stratum)):
                        valid=np.arange(len(ix))!=idx
                        single.append(contrast(avg(valid))[1][-1])
            single=np.array(single)
            for k,metric in enumerate(['4_to_123','4_to_1','4_to_2','4_to_3','4','123','Wwox']):
                rows.append([group,mode,bins,metric,*np.bincount(arm),len(set(source[ix])),len(set(litter[ix])),
                             w[arm==0].sum(),*y[:,k],*z[:,k],lo[:,k].min(),lo[:,k].max(),
                             single[:,k].min(),single[:,k].max()])
            if mode=='base' and group!='SST_plus':
                rng=np.random.default_rng(116)
                # Permute CPM profiles within each original stratum. All weights and arm sizes stay fixed.
                ndraw=10000
                sums=np.zeros((ndraw,3,4))
                for stratum in np.unique(st):
                    i=np.where(st==stratum)[0]
                    take=rng.random((ndraw,len(i))).argsort(axis=1)
                    for j in range(3):
                        positions=np.flatnonzero(arm[i]==j)
                        sums[:,j]+=data[i,:4][take[:,positions]].sum(axis=1)*w[i[positions[0]]]
                ctrl=sums[:,1:].mean(1)
                vals=(sums[:,0,3]/sums[:,0,:3].sum(1))/(ctrl[:,3]/ctrl[:,:3].sum(1))
                sim.append([group,ndraw,z[-1,0],*np.quantile(vals,[.025,.5,.975]),
                            (np.abs(np.log(vals))>=abs(np.log(z[-1,0]))).sum()])
    save(out/'sst.tsv','group mode bins metric W_n N_n S_n mice litters weight W N S combined vs_N vs_S fold litter_min litter_max deletion_min deletion_max',rows)
    save(out/'sst_shuffle.tsv','group draws observed q025 median q975 absolute_as_extreme',sim)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))

