"""Public mouse reconvolution fits. Run after events280 with identical cache.
Use python3 trains281.py DB_CACHE OUTPUT from the repository root.
"""
from measurement280 import *
from synapse279 import SOURCE,FIELDS
from itertools import product
LABELS=TYPES[1:]
def trains(q):
    db=connect(q,'medium',None)
    info={r['pair_id']:dict(r) for r in db.execute('select d.pair_id,a.target_layer prelayer,b.target_layer postlayer,e.acsf,e.target_temperature temp,e.target_region reg,s.age,date(s.acq_timestamp,\'unixepoch\') day,p.pre_cell_id preid,p.post_cell_id postid '+SOURCE)}
    for a,z in pairs(q):
        if not a['qc_pass']or group(a)not in LABELS or not len(z):continue
        t=matrix(view(a,z))
        if t['onset'].shape[1]!=13:continue
        y={**dict(a),**info[a['pair_id']],'label':group(a)}
        y['main']=bool(y['acsf']=='1.3mM Ca & 1mM Mg' and y['temp']==32 and y['reg']=='VisP')
        yield y,t
def keep(t,hz,gap=250,tol=2,last=9):
    f=t['freq'][:,0]==hz
    time=t['time'][:,:12]*1000;onset=t['onset'][:,:12]*1000
    f&=(abs(t['gap'][:,0]*1000-gap)<=5.00001)&(abs(onset[:,8]-onset[:,7]-gap)<=5.00001)
    f&=((t['one'][:,:last]==1)&(t['fit'][:,:last]==1)).all(1)
    for v in (time,onset):
        delta=np.diff(v[:,:min(last,8)],axis=1)
        f&=(abs(delta-1000./hz)<=tol+1e-5).all(1)
        if last>=9:f&=abs(v[:,8]-v[:,7]-gap)<=5.00001
    return f
def measure(a,t,hit):
    if not hit.any():return None
    m=t['mv'][hit,:9]
    x,b,r=m[:,0],m[:,1],m[:,8]
    l=np.median(m[:,5:8],axis=1) if np.isfinite(m[:,5:8]).all() else x*np.nan
    amp1,amp2,late,ret=map(med,(x,b,l,r))
    pr=med(b[x!=0]/x[x!=0])
    diff=med(b-x)
    noise=t['noise'][hit,:2]*(-1000 if a['sign']=='in' else 1000)
    k=np.isfinite(noise).all(1)
    se=a['noise_std']
    return dict(n=int(hit.sum()),first=amp1,second=amp2,late=late,ret=ret,
           sd=se*1000 if se else np.nan,ratio=pr,ratio2=amp2/amp1 if amp1 else np.nan,
           near=int(np.sum(abs(x)<1000*se))if se else 0,neg=int(np.sum(x<0)),
           reversal=bool(np.isfinite(pr)and (pr-1)*diff<0),
           reversal2=bool((amp2-amp1)*diff<0),
           gain=diff,loss=med(l-x),resid=med(r-x),reb=med(r-l),
           bas=med((noise[:,1]-noise[:,0])[k]),bn=int(k.sum()),
           layer=a['postlayer'] if a['sign']=='in'else a['prelayer'],
           otherlayer=a['prelayer'] if a['sign']=='in'else a['postlayer'],
           slice=a['slice_id'],driver=a['preid'],target=a['postid'],label=a['label'],day=a['day'],
           main=a['main'],pair=a['pair_id'],age=a['age'])
def collect(q,targets=[250],tols=[1,2],ends=[2,9]):
    data=defaultdict(list)
    for a,t in trains(q):
        for hz,gap,tol,last in product((20,50),targets,tols,ends):
            v=measure(a,t,keep(t,hz,gap,tol,last))
            if v:
                if last==2:
                    v.update(late=np.nan,ret=np.nan,loss=np.nan,resid=np.nan,reb=np.nan)
                data[hz,gap,tol,last].append(v)
    return data
def write(data,out):
    summary=[];check=[]
    descriptors='first second late ret ratio ratio2 gain loss resid reb bas'.split()
    for (hz,gap,tol,last),rows in sorted(data.items()):
        for main,nmin,lab in product((1,0),(1,3,5),LABELS):
            r=[v for v in rows if v['label']==lab and (v['main'] or not main) and v['n']>=nmin]
            if not r:continue
            for high in (0,1):
                u=[v for v in r if not high or v['first']>=2*v['sd']]
                if not u:continue
                head=[hz,gap,tol,last,main,nmin,lab,high]
                tail=[len(u),*[len({v[key]for v in u})for key in ('slice','day','driver','target')],
                  *[sum(v[k]for v in u)for k in ('n','neg','near','bn','reversal','reversal2')],
                  sum(v['first']<=0 for v in u),sum(v['ratio']>1 for v in u),sum(v['gain']>0 for v in u),
                  sum(v['loss']>0 for v in u),sum(v['resid']>0 for v in u)]
                if last==2:tail[-2:]=[np.nan,np.nan]
                summary.append(head+tail+[med([v[key]for v in u if np.isfinite(v[key])])for key in descriptors])
                if nmin!=3 or main!=1 or tol!=2:continue
                for key in ('gain','loss','resid','reb'):
                    if last==2 and key!='gain':continue
                    for block in ('slice','day'):
                        ids={v[block] for v in u}
                        if len(ids)<2:continue
                        omitted=[med([v[key]for v in u if v[block]!=i])for i in ids]
                        check.append(head+[key,block,len(ids),med([v[key]for v in u]),min(omitted),max(omitted)])
    pref='hz gap_ms tol_ms through primary min_trains projection high_signal '
    dump(out/'trains281.tsv',pref+'pairs slices days drivers targets trains negative_first near_noise baseline_pairs reversed_ratio reversed_difference nonpositive ratio_up difference_up late_up return_up '+' '.join(descriptors),summary)
    dump(out/'omit281.tsv',pref+'measure block groups median min_omit max_omit',check)
if __name__=='__main__':write(collect(Path(sys.argv[1])),Path(sys.argv[2]))
