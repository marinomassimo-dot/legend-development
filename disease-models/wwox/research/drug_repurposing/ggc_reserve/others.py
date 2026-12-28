"""Empirical specificity diagnostic. Perturbations are not an exchangeable null."""
from mosaic_io import *
def compare(region, output, detection):
    t,l=field('gene_target')
    target_names=list(l)
    def sel(name,fn):
        f,u=field(name)
        return np.isin(f,[i for i,v in enumerate(u) if fn(v)])
    ok=(t>=2)&(field('num_guides')[0]==1)&sel('region_level2',lambda v:v==region)&sel('cell_type',lambda v:v=='Neuron')&sel('predicted_class',lambda v:v.endswith(' Glut'))
    idx=np.flatnonzero(ok)
    t=t[idx].astype(np.int32)
    print(len(idx),'selected',flush=True)
    d=field('numRNAUMIs')[0][idx].astype(float)
    mouse=field('source')[0][idx].astype(np.int64)
    pclass=field('predicted_class')[0][idx].astype(np.int64)
    psub=field('predicted_subclass')[0][idx].astype(np.int64)
    binning=np.floor(np.log2(d)).astype(np.int64)
    assert l[2:4]==('Non_target','Safe_target')
    drivers=['Wwox'] if region=='HIP' else ['Wwox','Gclm','Gclc','Nfe2l2','Slc1a1','Gpx4']
    genes=['Gss','Gpx1','Gsr','Wwox','Gclm','Gclc','Slc1a1','Prdx6','Txnrd1','Pgd','G6pdx']
    rank=[];tab=[];counter=[]
    for mode in ('subclass','class'):
        # Integer indices preserve exact metadata strata.
        code=((mouse*(pclass.max()+1)+pclass)*(binning.max()+1)+binning)
        if mode=='subclass':code=code*(psub.max()+1)+psub
        _,b=np.unique(code,return_inverse=True)
        b=b.ravel()
        total=b.max()+1
        def condsum(y,j):return np.bincount(b[t==j],weights=y[t==j],minlength=total)
        cs=np.stack([condsum(np.ones(len(t)),j) for j in (2,3)])
        ii=np.flatnonzero((t>=4)&((cs>0).all(0))[b])
        ids,m=np.unique(t[ii]*(mouse.max()+1)+mouse[ii],return_inverse=True)
        m=m.ravel()
        driver=ids//(mouse.max()+1)
        def collapse(y):
            return np.stack([np.bincount(m,weights=u) for u in [y[ii]]+[
                condsum(y,j)[b[ii]]/cs[j-2,b[ii]] for j in (2,3)]])
        def bytarget(u):return np.stack([np.bincount(driver,weights=y,minlength=len(l)) for y in u])
        depth=collapse(d)
        denom=bytarget(depth)
        n=np.bincount(t[ii],minlength=len(l))
        mice=np.bincount(driver,minlength=len(l))
        for g in genes:
            v=zlib.decompress(read('gene_'+g+'.z')); k=struct.unpack('<H',v[:2])[0]
            assert v[2:2+k].decode()==g
            y=np.expm1(np.frombuffer(v[2+k:],dtype='<f4')[idx].astype(float))*d/1e4
            assert np.max(abs(y-np.rint(y)))<.005
            for quant,vv in [('umi',np.rint(y)),('detection',(np.rint(y)>0).astype(float))]:
                if quant=='detection' and g not in detection:continue
                cnt=collapse(vv)
                den=depth if quant=='umi' else collapse(np.ones(len(t)))
                with np.errstate(divide='ignore',invalid='ignore'):
                    for weighting,z in [('mouse',bytarget(cnt/den)),('pooled',bytarget(cnt)/bytarget(den))]:
                        for i,control in enumerate(l[2:4],1):
                            val=z[0]/z[i]
                            for name in drivers:
                                k=l.index(name)
                                r=val[k]
                                if quant=='umi' and np.isfinite(r):
                                    tab.append([mode,name,control,g,weighting,n[k],mice[k],r])
                                for group,mask in [('min100',(n>=100)&(mice>=25)),('similar',(n>=n[k]*.8)&(n<=n[k]*1.2)&(mice>=25))]:
                                    subset=val[(np.arange(len(l))!=k)&mask&np.isfinite(val)]
                                    rank.append([mode,name,control,g,quant,weighting,group,n[k],mice[k],round(r,5),len(subset),int((subset<=r).sum()),*np.round(np.quantile(subset,[.05,.5,.95]),5)])
        print(mode,flush=True)
    save(output,'match driver reference endpoint measure weights background nuclei mice ratio comparator_n leq p05 median p95',rank)
    audit={(r['matching'],r['targeted'],r['reference'],r['endpoint']):r for r in csv.DictReader(open('mosaic.tsv'),delimiter='\t') if r['population']==region+'_Glut'}
    for mode,name,c,g,w,n,m,r in tab:
        x=audit[mode,name,c,g]
        assert int(x['mice'])==m and int(x['targeted_nuclei'])==n
        assert abs(float(x['equal_mouse' if w=='mouse' else 'pooled'])-r)<.00001
    print('Vectorized check of estimates passed:',len(tab))

if __name__ == '__main__':
    compare('Isocortex','specificity_drivers',{'Gss'})
