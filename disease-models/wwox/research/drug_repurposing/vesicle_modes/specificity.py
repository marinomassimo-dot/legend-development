"""Empirical specificity among other labelled assignments and within-litter sensitivity."""
from paired import *
def main(pool,settings):
    out=[];stability=[];factors=[];cases=[]
    for site,mode in settings:
        t,m,a,b,v=join(pool,(site,'E'),mode,False)
        w=np.minimum(a,b);lit=pool.lit[m];g=pool.g;n=pool.n
        def total(x):return np.bincount(t,weights=x,minlength=n)
        cells=total(w);mice=total(w>0);nl=(np.bincount(t*20+lit,minlength=n*20).reshape(n,20)>0).sum(axis=1)
        support=(cells>=.75*cells[g])&(cells<=1.25*cells[g])&(abs(mice-mice[g])<=7)&(abs(nl-nl[g])<=1)
        support[g]=False
        all_tags=(t!=g)
        mass=total(w)
        count=np.bincount(t*20+lit,minlength=n*20)[t*20+lit]
        for label,h in [('mass',w),('mouse',np.ones_like(w)),('litter',1/count)]:
            s=np.zeros((n,2,3,len(measures)))
            np.add.at(s,t,v*h[:,None,None,None])
            with np.errstate(divide='ignore',invalid='ignore'):
                x=s[:,:,0,:]/s[:,:,1:,:].mean(2)
                vref=measures.index('ves')
                r=x[:,0]/x[:,1]
                adj=r/r[:,vref,None]
                re=x[:,0]/x[:,0,vref,None]
                H=measures.index('Clcn3');J=measures.index('Clcn4')
                u=x[:,0,H]/x[:,0,J];z=r[:,H]/r[:,J]
            prefix=[site,mode,label,int(mass[g]),int(mice[g]),int(nl[g])]
            for kind,values in [('I',x[:,0]),('E',x[:,1]),('diff',r),('diff_per_ves',adj),('I_per_ves',re)]:
                for i,k in enumerate(measures):
                    if k in ['Slc17a6','Slc17a7','Slc32a1','Pvalb','Syt2','Kcnc1','Kcnc2','Gad1','Gad2','Slc6a1']:continue
                    record(out,prefix+[kind,k],values[:,i],g,support)
            record(out,prefix+['diff','Clcn3_over_4'],z,g,support)
            record(out,prefix+['I','Clcn3_over_4'],u,g,support)
            keys=['Clcn3','Clcn4','Atp6v1h','V1','V0','RAVE','loader','Wwox','guide']
            if label=='mass' and mode=='guide':
                for i in np.flatnonzero(support|(np.arange(n)==g)):
                    cases.append([site,pool.names[i],int(mass[i]),int(mice[i]),int(nl[i]),*[float(r[i,measures.index(k)])if np.isfinite(r[i,measures.index(k)])else None for k in keys]])
            print(*prefix,'references',int(support.sum()),flush=True)
    suffix=settings[0][0]
    write('background_'+suffix,'subset spec weight pair_mass mice litters outcome readout Wwox n left right p10 p50 p90',out)
    write('peers_'+suffix,'subset label pair_mass mice litters '+' '.join(keys),cases)
def record(out,prefix,y,g,ok):
    if not np.isfinite(y[g]):return
    ref=y[ok&np.isfinite(y)]
    if not len(ref):return
    out.append([*prefix,y[g],len(ref),int(np.sum(ref<=y[g])),int(np.sum(ref>=y[g])),*np.quantile(ref,[.1,.5,.9])])
if __name__=='__main__':
    pool=Collection(Path(sys.argv[1])/'mix.npz')
    for s in sys.argv[2:]: main(pool,[(s,m)for m in ['guide','depth','state','coarse','strict','quality']])
