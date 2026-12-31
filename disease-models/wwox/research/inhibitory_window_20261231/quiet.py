"""Use the same nominal time relative to pulse eight. At longer gaps, no ninth pulse at 125 ms."""
from contrast import np,sys,Path,defaultdict,save,stats,match
from voltage import read


def rows(folder,delta):
    records=[]
    for v,x,y in read(folder,1,100):
        if v['gap'] not in (125,250,500):continue
        assert abs(v['gap_ms']-v['gap'])<4
        if v['gap']==125:
            local,absolute=v['relative'],v['absolute']
        else:
            assert v['gap_ms']>142
            def m(a,b):
                i=np.arange((365+a)*5,(365+b)*5)+5*delta
                return np.mean(np.interp(i,np.arange(len(x)),x))
            local=m(-15,-2)-m(4,16)
            absolute=v['ref']-m(4,16)
        assert np.isfinite(local)
        v.update(increment=local,landmark=absolute)
        records.append(v)
    return records

def measure(a):
    assert len(a)>=4
    ties=len(np.unique(a[:,0]))!=len(a)
    k=len(a)//2
    idx=np.argsort(a[:,0],kind='stable')
    return np.r_[a[:,1:].mean(0),a[idx[-k:]].mean(0)-a[idx[:k]].mean(0)],ties

def run(folder,out):
    results=[];nlog=[]
    for delta in [0,1.5,3]:
      r=rows(folder,delta)
      for rule in ['main','stable']:
        by=defaultdict(list)
        for i,s,a,b in match(r,rule,'relative'):
            w=lambda v:np.array([v[z]for z in ('late','increment','landmark')])
            v=w(a);u=np.mean([w(z)for z in b],axis=0)
            for k,x in [('difference',v-u),('connected',v),('other',u)]:
                by[i,a['gap'],k].append(x)
        for other in (250,500):
            for phase,l,h in [('all',1,100),('earlier',1,32),('later',33,100)]:
                for kind in ['difference','connected','other']:
                    both=[];nr=no=tied=0
                    for i in range(l,h+1):
                        a,b=by[i,125,kind],by[i,other,kind]
                        if min(len(a),len(b))<4:continue
                        x,p=measure(np.array(a));y,q=measure(np.array(b))
                        tied+=int(p or q)
                        nr+=len(a);no+=len(b)
                        both.append([x,y,x-y])
                    k=[rule,phase,kind,other,len(both)]
                    nlog.append([*k,nr,no,tied,delta])
                    if not both:continue
                    for j,what in enumerate(['local','absolute','sorted_late','sorted_local','sorted_absolute']):
                        for z,arm in enumerate(['real','empty','net']):
                            arr=np.array(both)[:,z,j]
                            results.append([*k,what,arm,*stats(arr),delta])
    hdr='rule block source longer_gap experiments '
    save(out/'quiet.tsv',hdr+'endpoint arm positive q25 median q75 mean omit_low omit_high extra_ms',results)
    save(out/'quiet_flow.tsv',hdr+'short_sweeps long_sweeps ties extra_ms',nlog)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
