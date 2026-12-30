"""Litter-balanced cell-class comparison and selective c-subunit change."""
from calibrate import *
import itertools
def types(file):
 s=Screen(file)
 zz=np.load(file)
 inh=zz['inh']
 s.sites.update(ex=s.cx&~inh,all=s.cx&inh,hipEx=~s.cx&~inh)
 rows=[]
 for state in [0,1]:
    store={}
    for site in ('PV','SST','all','ex','hipEx'):
        s.strata(site,5,state)
        ix,w=s.matched('Wwox')
        a,n=s.by_litter(ix,w)
        sel=n[0]>0
        means=a[:,sel]/n[:,sel,None]
        store[site]=(means,sel)
        for g in ['Atp6v0c','Slc32a1','Wwox','Gad2','Gad1','v0','v1','gly','sv','ox','Atp6v0a1','Atp6v1a']:
            def col(g):return means[:,:,s.ks.index(g)]
            for den in ['unit','sv','v0rest']:
                if (g==den or (den=='v0rest' and g!='Atp6v0c')):continue
                x=col(g)
                d=np.ones_like(x) if den=='unit' else (col('v0')-x if den=='v0rest' else col('sv'))
                def val(t):
                    y=x[:,t].mean(1)/d[:,t].mean(1)
                    return y[0]/y[1:].mean() if y[1:].mean() else np.nan
                z=np.arange(sel.sum())
                loo=[val(z!=i) for i in z]
                rows.append([site,state,g,den,len(ix[0]),sum(w[0]),len(set(s.cat[ix[0],0])),sel.sum(),val(z),min(loo),max(loo)])
    for site in ('PV','SST','all'):
        a,b=[store[k][0] for k in (site,'ex')]
        assert a.shape==b.shape
        def single(v,g):
            i=v[:,:,s.ks.index(g)]
            return i[0]/i[1:].mean(0)
        for g in ['Atp6v0c','Wwox','v0','v1','sv','ox','gly']:
            a1=single(a,g);b1=single(b,g)
            x=a1/b1
            if min(x)<=0: continue
            y=np.log2(x);k=len(y)
            tail=sum(abs(np.mean(y*z))>=abs(np.mean(y))-1e-10 for z in itertools.product([-1,1],repeat=k))
            paired.append([site,state,g,k,np.sum(x>1),2**np.mean(y),min(x),max(x),tail,2**k])
 save('classes.tsv','site state gene ref profiles support mice litters equal_litter_fold low high',rows)
 save('paired.tsv','site_over_ex state gene litters higher geo_ratio min max as_extreme allocations',paired)
def background(folder):
 rows=[]
 for site in ('PV','SST','all'):
    a,w,keys,lab,ll,mice=get(folder,site)
    x=a.sum(1)
    k=lab.index('Wwox')
    n=w.sum(1)
    ok=(n>=n[k]/2)&(n<=n[k]*2)&((w>0).sum(1)>=6)&(np.arange(len(n))!=k)
    for den in ('unit','sv','v0rest'):
        with np.errstate(divide='ignore',invalid='ignore'):
            coef=1 if den=='unit' else (x[:,:,keys.index('sv')] if den=='sv' else (x[:,:,keys.index('v0')]-x[:,:,keys.index('Atp6v0c')]))[:,:,None]
            f=(x/coef)[:,0]/(x/coef)[:,1:].mean(1)
        cols=[keys.index(g) for g in genes if g in keys and g!='Wwox']
        vals=f[ok][:,cols]
        # Robust descriptive calibration against other perturbations. No exchangeability assumed.
        with np.errstate(divide='ignore',invalid='ignore'):
            v=np.log2(np.where(vals>0,vals,np.nan))
            med=np.nanmedian(v,0)
            width=np.nanmedian(abs(v-med),0)
            z=(np.log2(f[k,cols])-med)/width
            z0=(v-med)/width
        for g in ('Atp6v0c','Atp6v0a1','Slc32a1','Gad2'):
            j=cols.index(keys.index(g))
            rows.append([site,g,den,len(cols),f[k,keys.index(g)],*rank(vals[:,j],f[k,keys.index(g)]),z[j],np.nanmean(np.nanmax(abs(z0),1)>=abs(z[j]))])
 save('panel.tsv','site gene denominator genes fold other_guides fraction_le robust_units max_panel_ge',rows)
if __name__=='__main__':
 paired=[]
 types(Path(sys.argv[1])/'mosaic/classes.npz')
 background(sys.argv[1])
