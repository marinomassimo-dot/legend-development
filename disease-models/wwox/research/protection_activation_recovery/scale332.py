"""Public plotting arrays only. From repository root run scale332.py CACHE OUT."""
from drive331 import np,sys,Path,baseline,data,dump
from loop4_checks import coverage
def summary(d):
    rows=[];curves=[]
    for f,v in d.items():
        if 'rates' not in v:continue
        g=v['isInhibitory'];x=v['powers'];r=v['rates']
        assert np.allclose(x,np.arange(50)/10)and np.isfinite(r).all()
        for i,k in enumerate('EI'):
            u=r[g==i];s=v['initialSlope'][g==i]
            assert np.isfinite(s).all()
            if i==1 and f[:2]=='PV':
                n,neg={'PVChronos_data':(42,22),'PVReacher_data':(27,24)}[f]
                baseline('negative slope',sum(s<0),neg,axes=[('units',len(u))],reference_axes=[('units',n)],settings=f,reference_settings=f,atol=0)
            for rule,y in [('published_array',u),('zero_floor',np.maximum(u,0))]:
                z=y.mean(0)
                dec=y[:,10]<y[:,0];inc=y[:,26]>y[:,10]
                rows.append([f,k,rule,len(y),sum(s<0),sum(dec),sum(inc),sum(dec&inc),sum(dec!=(s<0)),(u<0).sum(),*z[[0,10,26,49]],x[z.argmin()],z.min()])
                for t in (2,5,8,10,12,16,20,26,30,40,49):
                    curves.append([f,k,rule,x[t],len(y),z[t],z[t]-z[0],z[t]/z[0],sum(y[:,t]<y[:,0]),sum(y[:,t]>y[:,0])])
    return rows,curves
def run(cache,out):
    d=data(cache);r,c=summary(d)
    need=[(f,k,a)for f in ['PVChronos_data','PVReacher_data','V1_data','V1_data_befor_anest','V1_data_after_anest','M1M2_data','S1_data']for k in 'EI'for a in ['published_array','zero_floor']]
    have=[tuple(row[:3])for row in r]
    assert coverage('conditions',need,have,required=need,available=have)['status']=='complete' and len(c)==len(need)*11
    dump(out/'scale332.tsv','series cell rule units slope_negative down0to1 up1to2p6 both sign_disagree negative_entries_in_source mean0 mean1 mean2p6 mean4p9 argmin_mean min_mean',r)
    dump(out/'powers332.tsv','series cell rule relative_power units mean change retained below_start above_start',c)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
