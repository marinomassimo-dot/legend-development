"""Public non-WWOX human two-month organoids. Use presence, not cross-platform TPM.
From repo root python3 human279.py REF_CACHE OUT. Verify against the pinned feature set.
"""
from pathlib import Path
import numpy as np
from interaction249 import dump
import sys
from itertools import combinations
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'axonal_reserve_20261225'))
import cortical
def load_ref(path):
    check=Path(__file__).with_suffix('.sha256').read_text().splitlines()
    cortical.GENES=[s.split()[1][:-4]for s in check if s.endswith('.bin')]
    assert cortical.inputs(path)==check
    d,v=cortical.load(path)
    y={k:x>0 for k,x in v.items()}
    y['GRIN1_2D']=y['GRIN1']&y['GRIN2D']
    y['GABA_any']=y['GAD1']|y['GAD2']|y['SLC32A1']
    y['GRIN1_2D_GABA']=y['GRIN1_2D']&y['GABA_any']
    return d,y
def profiles(path,out):
    dct,y=load_ref(path)
    a=dct['celltype_reannot']
    group,unit=np.unique(dct['organoid'],return_inverse=True)
    label,line=np.unique(dct['line'],return_inverse=True)
    line=line.ravel();unit=unit.ravel()
    depth=dct['nUMI']
    U=len(group)
    typed=[]
    for o in range(U):
        z=np.unique(line[unit==o])
        assert len(z)==1
        typed.append(z[0])
    raw=[];balanced=[]
    A=np.stack(list(y.values()),axis=1).astype(float)
    hist=np.zeros((U,A.shape[1]))
    for o in range(U):hist[o]=A[o==unit].mean(0)
    for t in np.unique(a):
        s=a==t
        for g,v in y.items():
            raw.append([t.replace(' ','_'),s.sum(),len(set(unit[s])),len(set(line[s])),g,int(v[s].sum()),v[s].mean(),int((v&s).sum())/v.sum() if v.sum() else np.nan])
    dump(out/'human279.tsv','label n organoids lines marker positive fraction share_all_positives',raw)
    for b in (10,3,1):
        for u in ('MGE/CGE inhibitory neurons','LGE inhibitory neurons'):
            for v in ('Cortical excitatory neurons','Cortical NPCs','GE NPCs'):
                i=a==u;j=a==v
                h=unit*b+np.searchsorted(np.quantile(depth[i|j],np.arange(1,b)/b),depth)
                sizes=np.array([np.bincount(h[q],minlength=U*b) for q in (i,j)])
                share=sizes.min(0);w=share.sum()
                if not w:continue
                arms=[]
                for q,freq in zip((i,j),sizes):
                    counts=np.zeros((U,A.shape[1]))
                    np.add.at(counts,unit[q],A[q]*(share[h[q]]/freq[h[q]])[:,None])
                    arms.append(counts)
                tx=np.array(typed)
                sums=share.reshape(U,b).sum(1)
                by_line=np.unique(tx[sums>0])
                incl=[tx!=t for t in by_line if (tx[sums>0]!=t).any()]
                for g,k in zip(y,range(len(y))):
                    z1,z2=arms[0][:,k],arms[1][:,k]
                    ds=[(z1[p]-z2[p]).sum()/sums[p].sum()for p in incl]
                    balanced.append([u.split()[0],v.replace(' ','_'),b,g,w,len(by_line),(sums>0).sum(),z1.sum()/w,z2.sum()/w,(z1-z2).sum()/w,len(ds),min(ds,default=np.nan),max(ds,default=np.nan)])
    dump(out/'balance279.tsv','source reference bins marker weight lines organoids fraction1 fraction2 diff omissions min_drop_line max_drop_line',balanced)
    return list(y),hist,np.array(typed)
def enumerate_groups(names,hist,lines,out):
    # All unordered disjoint 2:4 comparisons. No assumption of independence across contrasts.
    ix=lambda s:[names.index(g) for g in s.split()]
    sets={'GABA':'GAD1 GAD2 SLC32A1','GRIN2D':'GRIN2D','SYN':'SYN1 SNAP25 SYT1 MAP2','NPY':'NPY','SST':'SST','POU3F4':'POU3F4','GAD1':'GAD1'}
    with np.errstate(divide='ignore'):
        v=np.stack([np.log2(hist[:,ix(s)]).mean(1)for s in sets.values()],1)
    pairs=[('GRIN2D','GABA'),('GRIN2D','SYN'),('GABA','SYN'),('NPY','GABA'),('SST','GABA')]
    count=[];pattern=[]
    a=np.arange(len(hist))
    lead=[]
    for ids in combinations(a,2):
        second=np.array(list(combinations(np.setdiff1d(a,ids),4)))
        lead.append(np.c_[np.broadcast_to(ids,(len(second),2)),second])
    allix=np.concatenate(lead)
    l=lines[allix]
    masks={'any':np.ones(len(l),dtype=bool),'same_line':(l==l[:,0,None]).all(1)}
    # Match the fraction from each line. Two controls can represent at most two lines.
    masks['same_line_mix']=np.all(np.sort(l[:,:2].repeat(2,axis=1),axis=1)==np.sort(l[:,2:],axis=1),axis=1)
    masks['distinct']=(np.diff(np.sort(l,axis=1),axis=1)>0).all(1)
    with np.errstate(invalid='ignore'):
        z=v[allix[:,2:]].mean(1)-v[allix[:,:2]].mean(1)
        ratios=np.stack([z[:,list(sets).index(a)]-z[:,list(sets).index(b)]for a,b in pairs],1)
    for k,mask in masks.items():
        for j,(num,den)in enumerate(pairs):
            val=ratios[mask,j];x=val[np.isfinite(val)]
            summary=[*2**np.quantile(x,[0,.05,.5,.95,1]),(x<0).mean()]if len(x)else [np.nan]*6
            count.append([k,num,den,mask.sum(),len(x),*summary])
        p=ratios[mask];ok=np.all(np.isfinite(p),axis=1);p=p[ok]
        pattern.append([k,mask.sum(),len(p),sum((p[:,0]<0)&(p[:,1]>0)),sum((p[:,0]<0)&(p[:,1]>0)&(p[:,3]<0)),sum((p[:,0]<0)&(p[:,1]>0)&(p[:,3]<0)&(p[:,4]>0))])
    dump(out/'unrelated279.tsv','line_rule top bottom sets valid min q05 median q95 max fraction_below_one',count)
    dump(out/'pattern279.tsv','line_rule sets valid opposite add_npy_down add_sst_up',pattern)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    enumerate_groups(*profiles(cache,out),out)
