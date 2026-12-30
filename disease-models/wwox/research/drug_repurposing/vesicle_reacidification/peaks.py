"""Signal checks. Use deposited calibration labels, without assuming the Sample Name column aligns."""
from traces import *
def rank(x):
    v=np.unique(x,return_inverse=True,return_counts=True)
    return (np.cumsum(v[2])-(v[2]+1)/2)[v[1]]
def cor(x,y):
    if len(x)<3 or np.ptp(x)==0 or np.ptp(y)==0:return np.nan
    return np.corrcoef(rank(x),rank(y))[0,1]
def read_cache(c,pol,names):
    data={}
    for k in names:
        with np.load(c/(pol+'_'+k+'.npz')) as s:
            data[k]=(s['times'],s['q'],s['mz'],float(s['tic']))
    return data
def integrate(dat,i,t,ix=1,width=10):
    rt,x,m,tic=dat
    win=(rt>t-width)&(rt<t+width)
    v=x[ix,i];p=np.where(win,v,0).argmax()
    a=np.r_[t-width,rt[win],t+width];a=np.trapezoid(np.interp(a,rt,v),a)
    return a,np.sum(v[win]>0),rt[p] if v[p] else np.nan,m[i,p] if v[p] and ix==1 else np.nan
def cv(x):return np.std(x,ddof=1)/np.mean(x) if x.sum()>0 else np.inf
def maxima(grid,y):
    p=np.where((y[1:-1]>=y[2:])&(y[1:-1]>y[:-2])&(y[1:-1]>=.1*y.max())&(y[1:-1]>0))[0]+1
    out=[]
    for i in p[np.argsort(-y[p])]:
        if all(abs(grid[i]-t)>=20 for t in out):out.append(grid[i])
        if len(out)==3:break
    return out
def main(d,cache):
    out=[];qc=[];areas=[]
    ref=table(next(d.glob('m_MTBLS*.tsv')))
    for pol in ['neg','pos']:
        files=mapping(d,pol)
        keys=list(files)
        ds=read_cache(cache,pol,files)
        b=np.array([k.startswith('Matrix_') for k in keys]);study=np.array(['Exp' in k for k in keys])
        p1,p2=(np.array([k.startswith(v) for k in keys]) for v in ['Pool1','Pool2'])
        pools=p1|p2
        assert (b.sum(),study.sum(),p1.sum(),p2.sum())==(6,40,6,6)
        grid=np.arange(60,min(x[0][-1] for x in ds.values()),.25)
        for i,(tag,mz,t) in enumerate(target(d,pol)):
            if tag.endswith('i'):continue
            y=np.median([np.interp(grid,ds[k][0],ds[k][1][1,i]) for k in np.array(keys)[pools]],axis=0)
            if t:
                w=(abs(grid-t)<12)
                t0=grid[w][y[w].argmax()]
                a=np.array([integrate(ds[k],i,t0)[0] for k in keys])
                doc=ref[int(tag[3:])]
                for method in ('assay','sample'):
                    nm=keys if method=='assay' else [files[k][1] for k in keys]
                    z=np.array([float(doc[k]) if doc.get(k) else np.nan for k in nm])
                    sel=np.isfinite(z)
                    s=sel&study
                    out.append([pol,tag,doc['metabolite_identification'],method,t,t0,sum(sel),cor(a[sel],z[sel]),sum(s),cor(a[s],z[s])])
                continue
            cent=maxima(grid,y)
            if not cent:
                qc.append([pol,tag,0,mz,*([np.nan]*10),0]);continue
            for j,t0 in enumerate(cent):
                a,scans,peak,obs=np.array([integrate(ds[k],i,t0) for k in keys]).T
                iso=np.array([integrate(ds[k],i+1,t0)[0] for k in keys])
                median=np.median(a[study])
                bg=max(a[b])/median if median>0 else np.inf
                coverage=np.mean(scans[study]>=3)
                ok=bool(cv(a[p1])<=.3 and cv(a[p2])<=.3 and bg<.2 and coverage>=.9)
                rel=np.median(iso[pools]/np.maximum(a[pools],1.e-10))
                qc.append([pol,tag,j+1,mz,t0,median,cv(a[p1]),cv(a[p2]),bg,coverage,np.nanmedian(peak[pools]),1.e6*(np.nanmedian(obs[pools])/mz-1),rel,cor(iso[study],a[study]),int(ok)])
                if ok:
                    for k,v in zip(keys,a):
                        vals=[integrate(ds[k],i,t0,ix,h)[0] for ix,h in [(0,10),(2,10),(1,6),(1,15)]]
                        areas.append([pol,tag,j+1,k,t0,v,*vals,ds[k][3]])
    save('cal_ions.tsv','mode label substance assignment published_rt peak_rt n_all spearman_all n_samples spearman_samples',out)
    save('peak_qc.tsv','mode ion peak target_mz rt median_area cv1 cv2 blank_max_fraction coverage qc_rt ppm isotope_fraction isotope_rho pass',qc)
    save('peak_areas.tsv','mode ion peak assay rt area mass2 mass10 width6 width15 TIC',areas)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
