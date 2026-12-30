"""Constrained matching within the eligible connections, then refit after deletions.
Match first response, not return. No imputed responses, confidence bounds or drug effects.
Run python3 support281.py CACHE OUTPUT. Source restrictions as in trains281.py.
"""
from trains281 import *
from scipy.optimize import linear_sum_assignment
MEAS='first second late ret loss resid reb'.split()
def match(rows,post,mode,width=.25):
    a,b=LABELS[post*2:post*2+2]
    u,v=[[x for x in rows if x['label']==z and x['first']>0]for z in [a,b]]
    if not u or not v:return []
    dist=abs(np.log([x['first'] for x in u])[:,None]-np.log([y['first']for y in v]))
    eligible=dist<=np.log(1+width)
    for k in ('layer','otherlayer','slice'):
        if (k=='layer'and mode in ('layer','both')) or (k=='otherlayer'and mode=='both') or (k=='slice'and mode=='slice'):
            eligible&=np.array([[x[k]==y[k]and bool(x[k])for y in v]for x in u])
    # Maximize cardinality then minimize summed absolute log distance.
    i,j=linear_sum_assignment(np.where(eligible,dist,10000.))
    return [(u[h],v[k])for h,k in zip(i,j)if eligible[h,k]]
def diff(m):
    if not m:return np.full(len(MEAS),np.nan)
    return np.median([[u[k]-v[k]for k in MEAS]for u,v in m],0)
def run(q,out):
    d=collect(q,tols=[2],ends=[9]);stats=[];refit=[];gaps=[]
    for (hz,gap,tol,last),rows in sorted(d.items()):
        g=[r for r in rows if r['main']and r['n']>=3]
        for post,mode,width,signal in product((0,1),('free','layer','both','slice'),(.1,.25,.5),(0,1)):
            u=[v for v in g if v['label'] in LABELS[post*2:post*2+2]and (not signal or v['first']>=2*v['sd'])]
            m=match(u,post,mode,width)
            if not m:continue
            base=[hz,'input'if post else 'output',mode,width,signal,len(m),
                  *[len(set(i[k]for pair in m for i in pair))for k in ('slice','day')]]
            stats.append(base+list(diff(m)))
            if width!=.25 or mode not in ('free','layer')or len(m)<3:continue
            for key in ('slice','day'):
                splits=set(i[key]for i in u)
                reps=[match([x for x in u if x[key]!=s],post,mode,width)for s in splits]
                vals=np.array([diff(x)for x in reps])
                for i,k in enumerate(MEAS):
                    refit.append(base+[key,k,len(reps),min(map(len,reps)),min(vals[:,i]),max(vals[:,i])])
    pref='hz side mode max_factor_minus_one high_signal matches slices days '
    dump(out/'support281.tsv',pref+' '.join(MEAS),stats)
    dump(out/'rematch281.tsv',pref+'block measure omissions min_matches min_omit max_omit',refit)
    long=collect(q,targets=[125,250,500,1000,2000,4000],tols=[2],ends=[9])
    for hz,lab,minimum in product((20,50),LABELS,[1,3,5]):
        def gather(ms):
            return {r['pair']:r for r in long[hz,ms,2,9]if r['label']==lab and r['main']and r['n']>=minimum}
        ref=gather(250)
        for ms in (125,500,1000,2000,4000):
            alt=gather(ms)
            shared=sorted(set(ref)&set(alt))
            m=[(alt[i],ref[i])for i in shared]
            gaps.append([hz,lab,minimum,ms,len(ref),len(alt),len(shared),len(set(ref[i]['slice'] for i in shared)),len(set(ref[i]['day']for i in shared)),*diff(m)])
    dump(out/'long281.tsv','hz projection min_trains other_gap_ms n250 n_other overlap slices days '+' '.join(MEAS),gaps)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
