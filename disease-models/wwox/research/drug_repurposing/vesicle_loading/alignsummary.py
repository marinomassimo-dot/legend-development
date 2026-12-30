"""Projected traces compared with published and figure-derived ratios. No statistical tests."""
from models import *
from collections import defaultdict
def results(path,n):
    anchors={(int(r['id']),int(r['sat'])):float(r['control_error']) for r in csv.DictReader(open('anchors.tsv'),delimiter='\t')}
    obs=np.array([8.4/10.3,27.5/57.3,12.42/20.828,16.481/31.768,21.975/47.054,32.245/68.79,50.637/93.678])
    peak=19.902913/39.306735;area=115.949712/235.398286
    out=[];audit=[];by=defaultdict(list)
    for (i,sat),m in select(path):
        dst=path/('alignment_%d'%n)/f'{i}_{sat}.tsv'
        groups=defaultdict(list)
        for r in list(csv.reader(open(dst),delimiter='\t'))[1:]:
            groups[tuple(r[1:5])].append([int(r[0]),*map(float,r[5:])])
        assert len(groups)==3*(1+15+6*(sat>0)-6*(settings[i][1]==1)+35)
        for values in groups.values():
            assert [v[0] for v in values]==list(range(n))
        audit.append([i,sat,digest(dst),len(groups),n])
        for (mode,f,s,w),vals in groups.items():
            a=np.array(groups['control','1','0',w])[:,1:]
            b=np.array(vals)[:,1:]
            assert (b[:,1]>0).all() and (a[:,1]>0).all()
            r=b.mean(0)/a.mean(0)
            if mode=='control':continue
            logerr=np.log(r[1:8]/obs)
            center=np.mean(logerr[[1,3,4,5]]**2)**.5
            tails=np.mean(logerr[[2,6]]**2)**.5
            rate=abs(r[1]-obs[0])
            fit=center<.1 and tails<.15 and rate<.15
            def check(p,a):
                if p<=0 or a<=0:return False
                return np.mean(np.log([p/peak,a/area])**2)**.5<.15 and abs(np.log(a/p*peak/area))<.10
            ev=check(r[2],r[8]);cells=check(r[9],r[10])
            out.append([i,sat,settings[i][1],mode,f,s,w,anchors[i,sat],*r,r[8]/r[2],r[10]/r[9],center,tails,rate,int(fit),int(ev),int(cells)])
            for tol in (1.,.1):
                if anchors[i,sat]<=tol:by[tol,sat,mode,w].append((i,*[fit,ev,cells,fit and ev,fit and cells],r[2],r[8],r[0]))
    save('alignment.tsv','id sat sites mode retained max_delay_ms window_ms control_error physical rate peak q10 q25 q50 q75 q90 area cell_peak cell_area ncells area_per_peak cell_area_per_peak center_log_rms tails_log_rms count_dist amplitude_count event_shape cell_shape',out)
    save('alignment_audit.tsv','id sat sha256 blocks seeds',audit)
    rows=[]
    for info,z in by.items():
        rows.append([*info,len(set(v[0] for v in z)),*[len(set(v[0] for v in z if v[j])) for j in range(1,6)],*[fn([v[j] for v in z]) for j in (6,7,8) for fn in (min,max)]])
    save('alignment_summary.tsv','tolerance sat mode window settings center_tail_count waveform_event waveform_cell full_event full_cell peak_min peak_max area_min area_max physical_min physical_max',rows)
if __name__=='__main__':results(Path(sys.argv[1]),int(sys.argv[2]))
