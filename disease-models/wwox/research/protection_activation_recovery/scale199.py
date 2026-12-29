"""What recovery order does normalization alone permit? Run after plp198.py.
python3 scale199.py CACHE OUTPUT. No cross-panel absolute ATP calibration.
"""
from plp198 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def io(data,out):
    curves=[];ramp=[];groups=[]
    for n in ('1E','1F'):
        curves0=[]
        r=data['Fig_'+n]
        levels=np.array([v['A'] for i,v in sorted(r.items())if i>=6])
        assert len(levels)==11
        for grp,cols in [('control','FGHIJKLMNO'),('loss','PQRSTUVW')]:
            z=np.array([[r[i][k]for i in range(6,17)]for k in cols])
            curves0.append(z)
            assert np.allclose(z.mean(0),[r[i]['B'if grp=='control'else'D']for i in range(6,17)])
        groups.append(curves0)
        for k,stim in enumerate(levels):
            a,b=[y[:,k]for y in curves0]
            di=interval(a,b)
            curves.append([n,stim,a.mean(),b.mean(),b.mean()-a.mean(),min(di),max(di),*extreme(a,b)])
    for raw,scaled in zip(*groups):
        assert np.allclose(raw/raw[:,[-1]],scaled,atol=.00001)
    for i,x in enumerate(levels):
        if i not in (7,8,10):continue
        for scope in ('absolute','relative'):
            ctrl,mut=[w[:,i]for w in groups[int(scope=='relative')]]
            ramp.append([scope,x,ctrl.mean(),mut.mean(),mut.mean()/ctrl.mean()])
    for n in ('2A','2D','2E','2G'):
        x,y=[getp(data,n,k)for k in 'BC']
        ramp.append([n,'NA',x.mean(),y.mean(),y.mean()/x.mean()])
    save(out,'dose','panel input_mA mean_control mean_null difference min_omit max_omit as_extreme labels',curves)
    save(out,'ratio','panel current_mA control loss ratio',ramp)
def window(t,y):
    # At each recorded point retain the lowest signal until at least 60 seconds later.
    k=t>=30;s=t[k]-30;v=y[k];rec=[]
    for i,time in enumerate(s):
        j=np.searchsorted(s,time+1)
        if j==len(s):break
        rec.append([time,v[i:j+1].min()])
    pts=np.array(rec)
    return pts[:,0],np.maximum.accumulate(pts[:,1])
def first(t,v,x):
    return next((a for a,b in zip(t,v)if b>=x),np.nan)
def run(d,out):
    data=dict(tables(d,'plp198.sha256'))
    io(data,out)
    sig={};sc=[];critical=[];check=[]
    for n in ('4A','4E'):
        for g,t,y,err,count in curves(data,n):
            sig[n,g]=[window(t,a)for a in [y.mean(0)]+[np.delete(y,j,axis=0).mean(0)for j in range(len(y))]]
    z,y=[getp(data,'2A',k).mean()for k in 'BC']
    for floor in [0,.5,1,1.25,1.5,1.75,2]:
        check.append([floor,z,y,(y-floor)/(z-floor)])
    save(out,'floor','shared_hypothetical_floor mean_intensity_control mean_intensity_null dynamic_ratio',check)
    for f in (.30,.40,.50,.60,.70):
        for r in (1.,.90,.80,.70,.60):
            cap=sig['4E','null'];atp=sig['4A','null']
            def threshold(x,y):
                a,m=x;t,v=y
                s=first(a,m,f/r)
                if not np.isfinite(s)or not np.any(t<s):return np.nan
                return f/np.max(v[t<s])
            cuts=np.array([threshold(x,y)for x,y in product(cap[1:],atp[1:])])
            vals=cuts[np.isfinite(cuts)]
            critical.append([f,r,first(*cap[0],f/r),threshold(cap[0],atp[0]),len(vals),len(cuts),min(vals)if len(vals)else np.nan,max(vals)if len(vals)else np.nan])
            for q in (1.,.85,.80,.75,.70,.65,.60,.50):
                a=first(*atp[0],f/q)
                b=first(*cap[0],f/r)
                sc.append([f,r,q,a,b,a-b])
    save(out,'breaks','target cap_scale t_cap min_atp_scale_for_lead observed omissions min_scale max_scale',critical)
    save(out,'stress','target cap_scale atp_scale t_atp t_cap lag',sc)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
