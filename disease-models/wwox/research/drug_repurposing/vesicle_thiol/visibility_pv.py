"""VT55. Conditional control resampling with hypothetical molecule thinning in one gene."""
from perturb import Perturb,np,sys,Path,write

def simulate(cache,n=50000,seed=301255):
    p=Perturb(cache)
    f,d=[p.genes.index(g) for g in ['Atp6v1f','Atp6v1d']]
    pairs=list(p.pairs('PV',5))
    li=sorted(set(p.lit[ix[0][0]] for _,w,ix in pairs))
    assert len(li)==8 and sum(w for _,w,ix in pairs)==98
    out=[]
    for arm in [1,2]:
        ctl=3-arm
        rng=np.random.default_rng(seed+arm)
        # Compare the mock guide to the opposite control on the same support for all settings.
        st=np.zeros((len(li),n,6));obs=np.zeros((len(li),5))
        nested=np.zeros_like(st);observed_nested=np.zeros_like(obs)
        mice=[p.mouse[t[0][0]]for _,_,t in pairs]
        total={m:sum(w for r,(_,w,_) in zip(mice,pairs)if r==m)for m in set(mice)}
        for mouse,(_,w,ix) in zip(mice,pairs):
            h=np.zeros((n,6))
            original,donor,ref=ix[0],ix[arm],ix[ctl]
            assert len(donor)>=w==len(original)
            l=li.index(p.lit[original[0]])
            assert (p.lit[donor]==li[l]).all() and (p.lit[ref]==li[l]).all()
            val=np.r_[p.cpm[original][:,[f,d]].sum(0),w*p.cpm[ref][:,[f,d]].mean(0),w]
            obs[l]+=val
            observed_nested[l]+=val/total[mouse]
            if w==1:
                pick=rng.choice(donor,size=(n,1))
            else:
                pick=donor[np.argpartition(rng.random((n,len(donor))),w-1,axis=1)[:,:w]]
            counts=p.raw[pick,f]
            coef=1e6/p.dep[pick]
            h[:,0]+=p.cpm[pick,d].sum(1)
            h[:,1]+=(coef*counts).sum(1)
            for k,ret in enumerate((.594,.8),2):
                h[:,k]+=(coef*rng.binomial(counts,ret)).sum(1)
            # Cell-restricted loss, with half the profiles affected on average.
            retain=np.where(rng.random(counts.shape)<.5,.594,1.)
            h[:,4]+=(coef*rng.binomial(counts,retain)).sum(1)
            st[l]+=h
            nested[l]+=h/total[mouse]
        # Separate stress test: four entire litters affected (pre-allocated by random draw).
        # Reuse the previously simulated all-cell condition in selected litters.
        take=np.argpartition(rng.random((n,len(li))),3,axis=1)[:,:4]
        active=np.zeros((8,n),dtype=bool)
        active[take.T,np.arange(n)]=True
        st[:,:,5]=np.where(active,st[:,:,2],st[:,:,1])
        nested[:,:,5]=np.where(active,nested[:,:,2],nested[:,:,1])
        for method in ('mass','profiles_in_litter','litter'):
            if method=='litter':st,obs=nested,observed_nested
            wt=np.ones(8)if method=='mass' else 1/obs[:,4]
            F,D,Rf,Rd,_=wt@obs
            y=(F/D)/(Rf/Rd)
            values=(wt @ st.reshape(8,-1)).reshape(n,6)
            assert values[:,0].min()>0
            samples=values[:,1:]/values[:,0,None]/(Rf/Rd)
            # Alternative conditional mean scaling of D, without synthetic new observations.
            samples=np.column_stack([samples,samples[:,2]/1.347])
            limit=np.quantile(samples[:,0],.025)
            for k,m in enumerate(['unchanged','all_594','all_800','half_cells_594','half_litters_594','F800_D1347']):
                test=samples[:,k]
                out.append([arm,ctl,method,m,n,y,*np.quantile(test,[.025,.5,.975]),np.mean(test>=y),limit,np.mean(test<limit)])
        print(arm,flush=True)
    write('visibility_pv','donor comparator weighting scenario draws observed lower median upper at_least_observed unchanged025 below_unchanged025',out)
if __name__=='__main__':simulate(Path(sys.argv[1]))
