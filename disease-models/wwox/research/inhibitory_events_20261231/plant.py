"""Simulate additive late waveforms in separate experiments. No raw file written."""
from other import *
from clean import dt, clean
from describe import read
from acquire import stamp
def batch(x,level):
    # Score clips have 10 ms margin each side and a 60 ms scoring interior.
    c=clean(x,np.full(len(x),level))
    return np.stack([np.sum(v[:,50:-50],axis=1) for v in [calls(x)>level,calls(-x)>level,c>0,c<0]],axis=-1)
def plant(group):
    d=[r for s in group for r in s]
    y=score(np.array([r[1] for r in d],float))
    sd=noise(y)
    inds=np.cumsum([0]+[len(s) for s in group[:-1]])
    samples=np.r_[inds,inds+1]
    y=y[samples]
    widths=np.array([len(row)-1 for row in group])
    mass=np.stack([np.ones(len(inds)),1./widths])
    for rise,decay in [(.55,10),(.25,5),(1.5,20)]:
        # For sample 0 the distance to a late event is up to −60 ms.
        t=np.arange(-330,490)*dt
        model=score(pulse(t,rise,decay))
        w=330-50-5*np.arange(10,51)
        u=model[w[:,None]+np.arange(400)]
        assert np.isfinite(u).all()
        assert np.allclose(u[np.arange(41),np.arange(10,51)*5+50],model[330])
        for a,b,tag in [(400,480,'gap'),(480,560,'far')]:
            cut=y[:,seg(a,b)];h=batch(cut,4*sd)
            assert cut.shape==(len(inds)*2,400)
            for mag in (1,2,3,5,8,12,20):
                for sign in [1,-1]:
                    add=cut[:,None,:]+u[None,:,:]*(sign*mag)
                    after=batch(add.reshape(-1,400),4*sd).reshape(len(h),41,4)
                    inc=(after-h[:,None,:]).mean(axis=1).reshape(2,len(inds),4)
                    total=(inc*mass[:,:,None]).mean(axis=1)
                    for i,(mode,pol) in enumerate([('raw','pos'),('raw','neg'),('sub','pos'),('sub','neg')]):
                        yield dict(window=tag,rise=rise,decay=decay,amp=sign*mag,mode=mode,readout=pol,connected=round(total[0,i],8),first_control=round(total[1,i],8),control_unweighted=round(inc[1,:,i].mean(),8))
def execute():
    dest=root/'planted';dest.mkdir(exist_ok=True)
    for i,r,omit,obs in arrays():
        p=dest/(str(i)+'.json')
        if omit or p.exists():continue
        arms=both(obs,'all')
        if min(len(arms[-55]),len(arms[-70]))<3:continue
        d=[dict(draw=i,pair=r['pair_id'],n=len(arms[-55]),**s)for s in plant(arms[-55])]
        temp=p.with_suffix('.tmp');temp.write_text(json.dumps(d)+'\n');temp.replace(p)
        print(stamp(),i,flush=True)
def aggregate(out):
    x=read(out/'other.tsv')
    old={(r['draw'],r['mode'],r['sign'],r['window']):float(r['diff'])for r in x if r['rule']=='all' and r['hold']=='-55'}
    tab=[];grp=defaultdict(list)
    for draw in sorted(set(k[0]for k in old),key=int):
        for j in json.loads((root/'planted'/(draw+'.json')).read_text()):
            q=old[draw,j['mode'],j['readout'],j['window']+'_adj']
            tab.append(dict(**j,initial=q))
            grp[j['window'],j['rise'],j['amp'],j['mode'],j['readout']].append((q,j['connected'],j['first_control'],j['control_unweighted']))
    assert len(tab)==36*2*3*14*4
    dump(out/'planted.tsv',tab)
    report=[]
    for (w,r,a,m,h),t in grp.items():
        p,c,b,y=np.array(t).T
        assert len(t)==36
        rng=np.random.default_rng(202612)
        weight=rng.multinomial(len(t),np.full(len(t),1/len(t)),size=10000)/len(t)
        for frac in [0,.1,.25,.5,1.]:
            z=p+frac*c
            lo,hi=np.quantile(weight@z,[.025,.975])
            report.append(dict(window=w,rise=r,amp=a,mode=m,readout=h,occupancy=frac,gain_if_all=round(c.mean(),7),control_if_all=round(y.mean(),7),if_first_control=round(np.mean(p-frac*b),7),mean=round(z.mean(),7),low=round(lo,7),high=round(hi,7)))
    dump(out/'plant_summary.tsv',report)
if __name__=='__main__':
    if 'collect' in sys.argv:execute()
    if 'build' in sys.argv:aggregate(Path(sys.argv[1]))
