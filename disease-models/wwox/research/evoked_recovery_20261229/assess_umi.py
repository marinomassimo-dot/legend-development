"""Public P17 inhibitory-enriched matrix sensitivity. Genes are backgrounds, never replicates."""
from region import np,sys,nu,Path,tab
def cache(geo,z):
    if z.exists():raise FileExistsError(z)
    genes,idx,a,ko,copies=nu.read(geo)
    np.savez_compressed(z,genes=genes,counts=a,ko=ko)
def assess(z,out):
    d=np.load(z)
    a,ko=d['counts'],d['ko']
    assert a.shape==(31017,6102) and ko.sum()==2920
    labels=d['genes'].tolist()
    idx={s:j for j,s in enumerate(labels)}
    depth=a.sum(0)
    hits=lambda names:(a[[idx[x] for x in names]]>0).astype(int)
    i=hits(nu.I)
    e=hits(nu.E).sum(0)
    mask=i.sum(0)>=2
    exact=np.array([1,2,4,8])@i
    age=2*(hits(['DCX','SOX11']).sum(0)>0)+4*hits(['CALB1'])[0]
    q=np.floor(2*np.log2(depth)).astype(int)
    rows=[]
    for group in ('base','exact','only','more','each','drop'):
        patterns=np.unique(exact[mask]) if group in ('each','drop') else [-1]
        for tag in patterns:
            use=mask&(e<(1 if group in ('only','more') else 2))
            if group=='more':use&=i.sum(0)>=3
            if group=='drop':use&=exact!=tag
            if group=='each':use&=exact==tag
            code=(8*q+age)*16+(0 if group=='base' else exact)
            size=np.bincount(2*code[use]+ko[use],minlength=2*(1+max(code))).reshape(-1,2)
            v=size.min(1)[code]/np.maximum(size[code,ko.astype(int)],1)*use
            ids=v>0
            if not ids.any():continue
            w=np.stack([v*ko,v*(~ko)])[:,ids]
            n=w.sum(1)
            assert np.isclose(*n)
            w/=n[:,None]
            x=a[:,ids].astype(float)
            means=(w*1e6/depth[ids])@x.T
            p=w@(x>0).T
            for key in ['SLC38A1','SLC38A2']:
                j=idx[key]
                c=means[:,j];t=p[:,j]
                raw=(w>0)@x[j]
                def ratio(y):return y[0]/y[1] if y[1]>0 else np.nan
                det=ratio(t)
                fc=ratio(c)
                row=[group,tag,int(n[0].round()),*(w>0).sum(1),key,*raw,*c,*t,fc,det,fc/det if det>0 else np.nan]
                for h in [1,None,0]:
                    b,f=[r[h] if h is not None else r.mean(0) for r in (means,p)]
                    sel=(b>0)&(f>0)
                    for val in [b,f]:
                        sel&=(val>=val[j]/2**.5)&(val<=val[j]*2**.5)
                    sel[j]=False
                    row.extend([sel.sum(),(means[0,sel]<=means[1,sel]*fc).sum() if np.isfinite(fc) else np.nan])
                rows.append(row)
    tab(out/'p17_sensitivity.tsv','gate mask weight ko ctrl gene ko_UMI ctrl_UMI ko_mean ctrl_mean ko_det ctrl_det fold detection positive ctrl_peers ctrl_low pooled_peers pooled_low ko_peers ko_low',rows)
if __name__=='__main__':
    if sys.argv[1]=='cache':cache(*map(Path,sys.argv[2:]))
    else:assess(*map(Path,sys.argv[1:]))
