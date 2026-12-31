"""Profile cosine with split control labels. RNA only. No cells are biological replicate cultures."""
from tian_benchmark import *
from itertools import combinations
def run(d,drop=(),prefix=''):
    t=d/'tian';a=loadsum(d)
    genes=sorted(g for g in set(a['group'])-{'control'}if len(set(a['guide'][a['group']==g]))==2)
    assert len(genes)==182
    genes=[g for g in genes if all(len(set(a["lane"][a["guide"]==j]))==4 for j in set(a["guide"][a["group"]==g]))]
    assert len(genes)==181 and "SH3RF1" not in genes
    ref=sorted(set(a['guide'][a['group']=='control']))
    labs=[j for g in genes for j in sorted(set(a['guide'][a['group']==g]))]
    splits=list(combinations(ref,3));assert len(splits)==20
    chosen=[[q] for q in labs]+[ref]+[list(v)for v in splits]
    mask=np.array([np.isin(a['guide'],s) for s in chosen]);lane=a['lane']
    mass=np.zeros(mask.shape,dtype=float)
    for i in np.unique(lane):
        take=lane==i
        n=mask[:,take].sum(1)
        assert np.min(n)>0
        mass[:,take]=mask[:,take]/(4*n[:,None])
    assert np.allclose(mass.sum(1),1)
    ctrl=a['group']=='control'
    with h5py.File(t/'tian_2021_crispri.h5ad','r')as h:
        names=h['var/_index'][:].astype(str)
        x=mat(h['X'],tuple(h['X'].attrs['shape'][::-1]))
    sub=x[:,ctrl]
    det=sub.getnnz(1)
    able=(det>=12)&~np.isin(names,list(set(a['group'])|set(drop)))
    selected=names[able]
    pooled=sub[able].toarray()*1e6/a['UMI'][ctrl][None,:]
    scale=np.std(pooled,1,ddof=1)
    assert np.min(scale)>0
    values=(x[able]@(mass*1e6/a['UMI'][None,:]).T).T/scale
    ww=genes.index('WWOX')
    eye=np.arange(len(genes))!=ww
    targets=values[:len(labs)].reshape(len(genes),2,-1)
    controls=values[len(labs):]
    rows=[];stats=[];features=[]
    def cos(b,c):
        return np.sum(b*c,1)/(np.linalg.norm(b,axis=1)*np.linalg.norm(c,axis=1))
    for setname,gate in [('all',np.ones(len(scale),bool)),('panel',np.isin(selected,measures(a)))]:
        for lim in [40,12]:
            ok=gate&(det[able]>=lim)
            vals=targets[:,:,ok];s=controls[:,ok]
            features.append([setname,lim,ok.sum(),','.join(selected[ok])if setname=='panel'else None])
            shared=cos(vals.mean(1)-s[0],vals.mean(1)[ww,None]-s[0])
            self0=cos(vals[:,0]-s[0],vals[:,1]-s[0])
            pair=[];own=[]
            for j,case in enumerate(splits):
                k=splits.index(tuple(c for c in ref if c not in case))
                pair.append(cos(vals.mean(1)-s[j+1],vals.mean(1)[ww,None]-s[k+1]))
                own.append(cos(vals[:,0]-s[j+1],vals[:,1]-s[k+1]))
            pair=np.array(pair);own=np.array(own)
            c=np.median(pair,0);b=np.median(own,0)
            for i,g in enumerate(genes):
                rows.append([setname,lim,g,ok.sum(),self0[i],b[i],(own[:,i]>0).sum(),*([shared[i],c[i],pair[:,i].min(),pair[:,i].max(),(pair[:,i]>0).sum(),(shared[eye]>=shared[i]).sum(),(c[eye]>=c[i]).sum()]if i!=ww else [None]*7)])
            stats.append([setname,lim,ok.sum(),eye.sum(),np.median(shared[eye]),np.median(c[eye]),(c[eye]>0).sum(),np.median(self0),np.median(b),b[ww],(b>=b[ww]).sum(),(own[:,ww]>0).sum()])
    write(prefix+'split_ref','set threshold target n_features self_shared self_split self_positive shared split minimum maximum positive rank_shared rank_split',rows)
    write(prefix+'split_overview','set threshold n_features peers shared_median split_median positive self_shared_med self_split_med WWOX_self self_rank WWOX_positive',stats)
    write(prefix+'split_features','set threshold n panel',features)
if __name__=='__main__':
    run(Path(sys.argv[1]),[r['current']for r in tsv('alias_lookup.tsv')],'corrected_')if len(sys.argv)>2 else run(Path(sys.argv[1]))
