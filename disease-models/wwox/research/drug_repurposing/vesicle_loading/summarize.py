"""Condense paired scenario outputs. Benchmarks are descriptive, not an inferential test."""
from models import *
from collections import defaultdict
def summarise(out,n,w):
    sub=out/('response_%d_%d'%(n,w))
    selected=select(out)
    ref=np.array([10.3,57.3,20.828,31.768,47.054,68.79,93.678,10.3])
    ratio=np.array([8.4,27.5,12.42,16.481,21.975,32.245,50.637,8.4])/ref
    allrows=[]; anchors=[]
    for (i,sat),m in selected:
        p=sub/('%d_%d.tsv'%(i,sat))
        rows=defaultdict(list)
        for r in list(csv.reader(open(p),delimiter='\t'))[1:]:
            rows[tuple(r[1:4])].append([float(y) for y in r[4:]])
        a=np.array(rows.pop(('control','1.0','adaptive')))
        assert len(a)==n
        center=a.mean(0)
        base=score(center[:7])[0]
        anchors.append([i,sat,','.join(m),*settings[i],*center,base,digest(p)])
        for (r,f,d),samples in rows.items():
            b=np.array(samples)
            assert b.shape==a.shape
            if (a<=0).any():raise ValueError(p)
            good=b[:,0]>0
            # Empty sets inform visibility, never count as zero-amplitude events.
            if not np.any(good):
                allrows.append([i,sat,settings[i][1],r,float(f),d,base,0.,*([np.nan]*11),len(b)])
                continue
            rel=b[good].mean(0)/a[good].mean(0)
            rel[0]=b[:,0].mean()/center[0]
            nz=b[:,7]>0
            rel[7]=b[nz,7].mean()/a[nz,7].mean() if nz.any() else np.nan
            err=np.log(np.maximum(rel,.001)/ratio)
            q=np.sqrt(np.mean(err[[1,3,4,5]]**2))
            tail=np.sqrt(np.mean(err[[2,6]]**2))
            mn=b[good,1]/a[good,1]
            allrows.append([i,sat,settings[i][1],r,float(f),d,base,*rel,*np.quantile(mn,[.05,.95]),q,tail,np.sum(b[:,0]==0)])
    save('anchors.tsv','id sat selected rate sites spread height noise hetero Hz_ctl mean_ctl q10 q25 q50 q75 q90 interval_ctl control_error sha256_rows',anchors)
    save('stress.tsv','id sat sites route f detector control_error rate_ratio mean_ratio q10 q25 q50 q75 q90 reciprocal_ratio mean_p05 mean_p95 fit_error tails_error empty',allrows)
    summary=[]
    for sat,d,r in itertools.product((0,100),('adaptive','fixed'),('drop','sites','cargo','target')):
        rr=[v for v in allrows if v[1]==sat and v[5]==d and v[3]==r]
        if not rr:continue
        for tol in (1.,.2,.1):
            z=[v for v in rr if v[6]<=tol and v[-1]==0]
            if not z:continue
            u=min(z,key=lambda x:x[-3])
            # Count settings, not independent evidence. Criteria illustrative, all rows available.
            ok=[v for v in z if v[-3]<.1 and v[-2]<.15 and v[-1]==0]
            m=lambda j:len(set(v[0] for v in ok if abs(v[j]-ratio[0])<.15))
            summary.append([sat,d,r,tol,len(set(v[0] for v in z)),len(z),min(v[8] for v in z),max(v[8] for v in z),u[0],u[4],u[7],u[8],u[14],u[-3],u[-2],len(set(v[0] for v in ok)),m(7),m(14)])
    save('stress_summary.tsv','sat detector route control_tolerance settings comparisons min_mean max_mean closest_id f rate_ratio mean_ratio reciprocal_ratio rms_log tail_rms_log compatible rate_compatible interval_compatible',summary)
if __name__=='__main__':summarise(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
