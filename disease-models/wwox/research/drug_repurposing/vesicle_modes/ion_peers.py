"""Empirical cross-guide ranks with support and stability. No p value inference or scalar ranking."""
from ion import *
watch={'Wwox':'GSH Gclc Gclm Gss Gsr Gpx1 Atp6v0d1 Hcn1 HCN PDE mAC'.split(),'Hcn2':['Pde4b','Pde4d'],'Atp6v0c':['Wwox'],'Slc9a9':['GSH']}
def run(d):
 z=init(d);n=z.n
 stats=[];trace=[];votes=[];bg=[]
 labels='Pde4b Pde4d Wwox GSH Hcn2 Atp6v0c Atp6v0d1'.split()
 for mode in ('guide','state','coarse','strict','quality','depth'):
    e=z.match('E',mode,False)
    for site in ('PV','I','nonPV'):
        x,m,u=z.match(site,mode,False); y,b,v=e
        key,i,j=np.intersect1d(x,y,return_indices=True)
        a=np.minimum(m[i],b[j]);t=key//z.m;lit=z.lit[key%z.m]
        def tot(x):return np.bincount(t,weights=x,minlength=n)
        lnp=np.bincount(t*20+lit,minlength=n*20).reshape(n,20)
        nr=(lnp>0).sum(axis=1);ms=tot(a);mc=tot(a>0)
        obs=list(dict.fromkeys(sum(watch.values(),[])+labels+['ves']))
        cut=[paired.measures.index(k)for k in obs]
        X=np.stack([u[i][:,:,cut],v[j][:,:,cut]],axis=1)
        for rule,h in [('mass',a),('mouse',np.ones_like(a)),('litter',1/lnp[t,lit])]:
            sums=np.zeros((n,2,3,len(cut)));np.add.at(sums,t,X*h[:,None,None,None])
            with np.errstate(divide='ignore',invalid='ignore'):
                F=sums[:,:,0]/sums[:,:,1:].mean(2);R=F[:,0]/F[:,1]
                adj=R/R[:,obs.index('ves'),None]
            for name,features in watch.items():
                g=list(z.names).index(name);ok=(np.abs(mc-mc[g])<=7)&(np.abs(nr-nr[g])<=1)&(ms>=.75*ms[g])&(ms<=1.25*ms[g])
                ok[g]=False
                for f in features:
                    k=obs.index(f)
                    for ag,raw in [('I',F[:,0]),('E',F[:,1]),('ratio',R),('adjusted',adj)]:
                        vals=raw[:,k];alt=vals[ok&np.isfinite(vals)]
                        if not np.isfinite(vals[g])or len(alt)==0:continue
                        stats.append([mode,site,rule,name,f,ag,ms[g],mc[g],nr[g],vals[g],len(alt),(alt<=vals[g]).sum(),(alt>=vals[g]).sum(),*np.quantile(alt,[.1,.5,.9])])
            if rule!='mass':continue
            for name in targets:
                g=list(z.names).index(name);hits=t==g
                for k0 in labels:
                    k=obs.index(k0)
                    trace.append([mode,site,name,k0,mc[g],ms[g],*map(valid,(F[g,0,k],F[g,1,k],R[g,k],adj[g,k]))])
            if mode!='guide':continue
            for k0 in labels:
                k=obs.index(k0)
                for g in np.flatnonzero(ms>0):
                    bg.append([site,z.names[g],k0,ms[g],mc[g],nr[g],*map(valid,(F[g,0,k],F[g,1,k],R[g,k]))])
            for name,features in watch.items():
                g=list(z.names).index(name);hits=t==g
                for f in features:
                    k=obs.index(f)
                    for fam in np.unique(lit[hits]):
                        for order,hits2 in [('only',hits&(lit==fam)),('leave',hits&(lit!=fam))]:
                            s=np.average(X[hits2,:,:,k],axis=0,weights=a[hits2])
                            with np.errstate(divide='ignore',invalid='ignore'):
                                r=s[:,0]/s[:,1:].mean(1)
                                votes.append([site,name,f,int(fam),order,hits2.sum(),a[hits2].sum(),*s.ravel(),*map(valid,(*r,r[0]/r[1]))])
        print(site,mode,flush=True)
 write('ion_peers','mode site rule guide term outcome support mice litters value alternatives left right q10 q50 q90',stats)
 write('ion_selected','mode site guide term mice mass I_fold E_fold ratio adjusted',trace)
 write('ion_litters','site guide term family subset mice mass I I_NT I_ST E E_NT E_ST I_fold E_fold ratio',votes)
 # Save the full reference distribution locally for the cross-guide audit.
 with contextlib.chdir(d/'ion'):write('all_guides','site guide term mass mice litters I_fold E_fold ratio',bg)
if __name__=='__main__':run(Path(sys.argv[1]))
