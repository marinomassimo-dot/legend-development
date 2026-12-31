"""Reassign labels without replacing cells within each draw. Calibration diagnostic, not an intervention trial."""
from ion import *
import random_check as rc
def run(d,n):
    z=init(d)
    rc.names[:]=observe
    rc.ratios[:]=[('V1','V0'),('HCN','PDE'),('Atp6v0d1','V0'),('Atp6v1b2','V1'),('RAVE','V1')]+[(a,'ves')for a in observe if a!='ves']
    keys=rc.names+[a+'/'+b for a,b in rc.ratios]
    source=load('ion_anchor.tsv','site guide feature')
    overlaps=load('ion_target.tsv','mode site guide')
    store=d/'ion'/'null'
    store.mkdir(exist_ok=True)
    stats=[]
    for ig,g in enumerate(targets):
        z.g=list(z.names).index(g)
        for j,(site,ref,ct)in enumerate(product(['PV','I','nonPV'],['NT','ST'],[False,True])):
            f=store/f'{g}_{site}_{ref}_{int(ct)}_{n}.npz'
            seed=813112+100*ig+j
            if not f.exists():
                w,m,counts,avg,e,s=rc.labeldiff(z,site,'guide',1 if ref=='NT'else 2,ct,n,np.random.default_rng(seed))
                if not ct:
                    assert w==int(overlaps['guide',site,g]['mass'])
                    for ix,q in enumerate(observe):
                        a=source[site,g,q]
                        r=[float(a[k])for k in ('I','I_'+ref,'E','E_'+ref)]
                        assert np.allclose(avg[:,:,ix].ravel(),r), (site,g,q,r,avg[:,:,ix])
                sd=s.std(0)
                valid=sd>0
                hi=np.max(abs(s[:,valid]/sd[valid]),axis=1)
                result=[]
                for k,r,p,q in zip(keys,e,s.T,sd):
                    if not q:result.append([r,None,None,None]);continue
                    high=(hi>=abs(r/q)-1e-10).sum()
                    count=(np.abs(p)>=abs(r)-1e-10).sum()
                    result.append([r,r/q,int(count),int(high)])
                temp=f.with_suffix('.partial.npz')
                np.savez(temp,seed=seed,features=keys,mass=w,mice=m,raw=counts,stats=np.asarray(result,dtype=float))
                temp.replace(f)
            with np.load(f)as tmp:
                assert tmp['seed']==seed and list(tmp['features'])==keys
                for k,(a,b,c,h)in zip(keys,tmp['stats']):
                    stats.append([g,site,ref,int(ct),seed,int(tmp['mass']),int(tmp['mice']),*tmp['raw'],k,*map(valid_scalar,[a,b,c,h]),n,valid_scalar((1+c)/(1+n)),valid_scalar((1+h)/(1+n))])
            if j%4==3:print(g,site,seed,flush=True)
    write('ion_null','guide site ref ref_only seed mass mice I_n E_n feature linear z ge max_ge trials nominal family',stats)
def valid_scalar(v):return float(v)if np.isfinite(v)else None
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]))
