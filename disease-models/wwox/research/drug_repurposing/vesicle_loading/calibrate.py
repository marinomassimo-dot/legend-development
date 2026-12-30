"""Empirical rank among perturbation labels. Adjacent litters may not be exchangeable."""
from match import *
from itertools import combinations
def get(path,site):
    z=np.load(Path(path)/(site+'.npz'))
    return z['a'],z['w'],list(z['keys']),list(z['labels']),z['lit'],z['mice']
def rank(v,v0):
    v=v[np.isfinite(v)]
    return [len(v),np.mean(v<=v0) if len(v)>0 and np.isfinite(v0) else np.nan]
def effects(path):
 rows=[];coh=[]
 for site in ('all','PV','SST'):
    a,w,keys,lab,ll,mice=get(path,site)
    assert list(ll)==list(range(2,10))
    n=w.sum(1);cnt=(w>0).sum(1)
    def ratio(a):
        return a[...,0,:]/np.mean(a[...,1:,:],axis=-2)
    with np.errstate(divide='ignore',invalid='ignore'):
        v=a.sum(1)
        pair=v[:,0:1]/v[:,1:]
        est=ratio(v)
        lo=np.array([ratio(v-a[:,j]) for j in range(len(ll))])
        for g in targets:
            k=lab.index(g)
            for gene in dict.fromkeys([g,'Slc32a1','Gad1','Gad2','v0','v1','sv','gly','ox','release']):
                if gene not in keys:continue
                h=keys.index(gene)
                val=est[:,h]
                ix=(n>=n[k]/2)&(n<=n[k]*2)&(cnt>=6)&(np.arange(len(n))!=k)
                rows.append([site,g,gene,int(n[k]),int(mice[k]),cnt[k],*pair[k,:,h],val[k],lo[:,k,h].min(),lo[:,k,h].max(),*rank(val[ix],val[k])])
        for gene in ['Slc32a1','Gad1','Gad2','Wwox','v0','v1','sv']:
            h=keys.index(gene);k=lab.index('Wwox')
            eq=a[:,:,:,h]/w[:,:,None]
            def c(ix):
                x=eq[:,ix,:].mean(1)
                return x[:,0]/x[:,1:].mean(1)
            y=np.arange(8)<3
            f=c(y);b=c(~y);d=np.log2(f/b)
            ix=(n>=n[k]/2)&(n<=n[k]*2)&(cnt==8)&(np.arange(len(n))!=k)
            v=eq[k]
            perm=[]
            for j in combinations(range(8),3):
                t=np.isin(np.arange(8),j)
                fn=lambda t:np.mean(v[t,0])/np.mean(v[t,1:])
                perm.append(np.log2(fn(t)/fn(~t)))
            eqtail=np.sum(np.abs(perm)>=abs(perm[0])-1e-10)
            coh.append([site,gene,n[k],cnt[k],f[k],b[k],d[k],eqtail,len(perm),*rank(d[ix],d[k])])
 save('control.tsv','site guide readout support mice litters non safe pooled loo_low loo_high other_labels fraction_le',rows)
 save('cohorts.tsv','site gene support litters P37 P42 log2_37_over_42 as_extreme allocations other_labels fraction_le',coh)
if __name__=='__main__':effects(sys.argv[1])
