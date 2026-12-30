"""Public P17 hippocampal nuclei. From root, release286.py OUT with the inputs from cycle 276."""
from nucleus276 import load,Path,np,sys
from interaction249 import dump
def main(out):
    genes='SYT2 CPLX1 NEFH PVALB PPARGC1A ESRRG MEF2C KCNC1 WWOX KLF5 SYT1 SNAP25 PCLO GAD1 GAD2 SLC32A1'.split()
    want,z,d,ko,markers,unique,state=load(genes);x=z[:,[want.index(g)for g in genes]]
    assigned=[];matched=[]
    for threshold in (2,3):
        live=d>=500
        masks={k:live&unique&(m.sum(1)>=threshold) for k,m in markers.items()}
        masks['unresolved']=live&~np.any(list(masks.values()),axis=0)
        weights=[];levels=[];counts=[];names=[]
        for group,mask in masks.items():
            idx=[mask&k for k in (~ko,ko)]
            if not all(i.any() for i in idx):
                masks['unresolved']|=mask
                continue
            names.append(group)
            counts.append([x[i].sum(0) for i in idx])
            weights.append([d[i].sum()/d[live&k].sum() for i,k in zip(idx,(~ko,ko))])
            levels.append([1e6*x[i].sum(0)/d[i].sum() for i in idx])
            if group not in ('exc','inh'):continue
            for form in ('depth','exact','subtype'):
                if group=='inh' and form=='subtype':continue
                for n in (3,5,10):
                    h=np.searchsorted(np.quantile(d[mask],np.arange(1,n)/n),d,side='right')
                    if form!="depth":h=h*(2**markers[group].shape[1])+markers[group]@(2**np.arange(markers[group].shape[1]))
                    if form=='subtype':h=h*32+state@(2**np.arange(5))
                    freq=[np.bincount(h[i],minlength=h.max()+1) for i in idx]
                    common=np.minimum(*freq);total=common.sum()
                    if not total:continue
                    y=[];raw=[]
                    for i,f in zip(idx,freq):
                        t=np.flatnonzero(i&(common[h]>0))
                        w=common[h[t]]/f[h[t]]/total
                        assert np.isclose(sum(w),1)
                        raw.append(x[t].sum(0))
                        y.append((w/d[t])@x[t]*1e6)
                    for k,g in enumerate(genes):
                        a,b=[e[k]for e in y]
                        matched.append([threshold,group,form,n,total,g,*[int(e[k])for e in raw],a,b,b/a if a>0 else np.nan])
        w=np.array(weights);m=np.array(levels)
        assert np.allclose(w.sum(0),1)
        within=w.mean(1)[:,None]*(m[:,1]-m[:,0])
        between=(w[:,1]-w[:,0])[:,None]*m.mean(1)
        for k,g in enumerate(genes):
            for i,name in enumerate(names):
                assigned.append([threshold,g,name,*w[i],*[int(y[k])for y in counts[i]],*m[i,:,k],within[i,k],between[i,k]])
            case=[1e6*x[live&i,k].sum()/d[live&i].sum() for i in (~ko,ko)]
            assert np.isclose((within+between)[:,k].sum(),case[1]-case[0])
            assigned.append([threshold,g,'all',1,1,*[int(x[live&i,k].sum())for i in (~ko,ko)],*case,within[:,k].sum(),between[:,k].sum()])
    dump(out/'assign286.tsv','threshold gene class share_ctrl share_ko counts_ctrl counts_ko cpm_ctrl cpm_ko within_class between_class',assigned)
    dump(out/'subset286.tsv','threshold class form depth_bands support gene counts_ctrl counts_ko cpm_ctrl cpm_ko ratio',matched)
if __name__=='__main__':main(Path(sys.argv[1]))
