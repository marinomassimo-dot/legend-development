"""Cross-litter reproducibility before target analogies, exact half splits; no classifier training."""
from references import *
from itertools import combinations
def matrix(d,mode,c):
    with np.load(d/'ref'/(mode+c+'.npz')) as z:
        k=z['key'];w=z['weight'];r=z['r']
        names=z['names'];l=z['lit'];t=k//len(l);m=k%len(l)
        assert list(z['features'])==list(readouts)
    a,inv=np.unique(l,return_inverse=True)
    assert len(a)==8
    groups=np.ravel_multi_index((t,inv.ravel()[m]),(len(names),8))
    # Aggregate overlap masses and per-arm sums within litters.
    mass=np.bincount(groups,weights=w,minlength=8*len(names)).reshape(-1,8)
    block=np.zeros((len(names)*8,3,r.shape[2]))
    np.add.at(block,groups,w[:,None,None]*r)
    return names,mass,block.reshape(len(names),8,3,-1)
def splits():
    a=np.zeros((70,8))
    for j,key in enumerate(combinations(range(8),4)):a[j,list(key)]=1
    assert np.all(a==1-a[::-1])
    return a
def transform(x,h):
    return (x[...,0,:]-x[...,h,:])/np.maximum(x[...,0,:]+x[...,h,:],1e-18)
def norm(a):
    s=a-a.mean(-1,keepdims=True)
    return s/np.maximum(np.linalg.norm(s,axis=-1,keepdims=True),1e-12)
def work(d):
    match=[];ident=[];cloud=[];qs=[]
    for mode,c in product(('guide','state','coarse','strict'),('I','PV','E')):
        n,w,blocks=matrix(d,mode,c)
        mat=splits()
        b=np.einsum('ml,flhr->fmhr',mat,blocks)
        avail=w@mat.T
        idx=[list(n).index(g) for g in refs]
        assert np.all(avail[idx]>0)
        z=[norm(transform(b,h)) for h in (1,2)]
        for label,p,q in [('NT',0,0),('ST',1,1),('NT_ST',0,1),('ST_NT',1,0)]:
            # One cross-litter profile per perturbation and split, unit norm, centered across genes.
            scores=np.einsum('imr,jmr->mij',z[p][idx],z[q][idx,::-1,:])
            for i,g in enumerate(refs):
                self=scores[:,i,i];other=np.delete(scores[:,i,:],i,axis=-1)
                ident.append([mode,c,label,g,int(w[idx[i]].sum()),int(min(avail[idx[i]])),int(np.sum((b[idx[i]]==0).any((1,2)))),np.median(self),np.sum(self>0),np.median(1+(other>=self[:,None]).sum(1)),sum(np.argmax(scores[:,i],1)==i)])
            for j,g in enumerate(refs):
                v=scores[:,0,j]
                match.append([mode,c,label,g,np.median(v),np.mean(v),sum(v>0),sum(np.argmax(scores[:,0,1:],1)+1==j)])
            if mode!='guide':continue
            # External to the chosen set, but from this experiment. Distinct perturbation assignment on held-out litters.
            y=z[p][idx[0]]
            sim=np.einsum('mr,fmr->fm',y,z[q][:,::-1])
            med=np.median(sim,axis=1)
            for i,g in enumerate(refs):
                count=w.sum(1)
                mask=(avail.min(1)>=max(5,avail[idx[i]].min()*.5))&(count>=.75*count[idx[i]])&(count<=1.25*count[idx[i]])
                mask[idx]=False
                val=med[idx[i]]
                bg=med[mask]
                cloud.append([c,label,g,count[idx[i]],val,len(bg),np.sum(bg>=val),np.median(bg),np.quantile(bg,.95)])
            a=sim[idx]
            assert np.max(np.abs(a-scores[:,0,:].T))<1e-10
        qs.append([mode,c,len(idx),len(readouts),len(mat),min(avail[idx].ravel()),sum((b[idx]==0).any((2,3)).ravel())])
    write('recognition','mode site refs guide mass min_half half_zero med_self self_pos median_rank first_of_70',ident)
    write('recognition_links','mode site refs guide median mean positive first_rival_of_70',match)
    write('recognition_panel','site refs guide mass median BG upper_count BG_median BG_q95',cloud)
    write('recognition_qc','mode site perturbations modules splits min_mass any_zero_halves',qs)
if __name__=='__main__':work(Path(sys.argv[1]))
