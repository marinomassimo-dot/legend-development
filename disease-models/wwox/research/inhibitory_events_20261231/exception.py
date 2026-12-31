"""One schedule exception. Compare actual NWB command onset and first-pulse current.
No pooling across routes sharing the same postsynaptic record.
"""
from current import hold,start,rate,phys,electrode,sweep,unit
from interval import *
from sequence import cleanflag
import numpy as np,h5py
def pulse(y,o,r,t1,t2):
    return y[o+round(t1*r/1000):o+round(t2*r/1000)].mean()
def run(path):
    d=read(3987)
    assert d['routes'][0][0]=='1495659736.172'
    assert path.stat().st_size==176655304
    sha=hashlib.sha256();parts=[]
    with path.open('rb') as f:
        while b:=f.read(2**23):
            sha.update(b);parts.append(hashlib.md5(b).digest())
    assert sha.hexdigest()=='5513c498437b75699de6c3848874ee7d8202662b8904d2d0ef407f55618d8f74'
    assert hashlib.md5(b''.join(parts)).hexdigest()+'-'+str(len(parts))=='df32b9561f5284b35498040457fd6456-22'
    with h5py.File(path,'r')as f:
        lookup=hold(f)
        rec={};st={}
        for q,w in [('acquisition/timeseries',rec),('stimulus/presentation',st)]:
            for k,v in f[q].items():
                if sweep(k) in range(85,90):w[sweep(k),electrode(v)]=v
        for s in range(85,90):
            y=rec[s,7];r=rate(y)
            assert unit(y)=='A'
            q=phys(y).astype('d')
            z=sorted([p for p in d['pulses'] if int(p[1])==s],key=lambda x:x[9])
            resp={e[2]:e for e in d['response']}
            drivers=sorted({p[3]for p in z})
            assert drivers==[2,3,4,6,7]
            for ch in drivers:
                stim=st[s,ch];x=phys(stim)
                assert unit(stim)=='V'and abs(start(stim)-start(y))<.0001 and rate(stim)==r
                p=np.flatnonzero(np.diff(x)>.5*np.ptp(x))+1
                u=[v for v in z if v[3]==ch]
                assert len(p)==len(u)==12
                err=max(abs(p-r*np.array([v[9]for v in u])))
                assert err<2.1,err
                if ch not in [3,4,6]:continue
                a=p[0]
                level=phys(st[s,7])
                assert np.ptp(level[a-round(.08*r):a+round(.01*r)])<.1
                b=resp[u[0][6]]
                assert b[5]=='vc' and abs(b[6]*1000+55)<1
                def mean(l,h):return pulse(q,a,r,l,h)
                def net(o=0):return mean(o+2,o+8)-mean(o-15,o-2)
                yield dict(sweep=s,driver=ch,rate=r,baseline_mV=round(1000*b[6],4),notebook=lookup.get((s,7),''),maxerror=round(float(err),4),prior_ms=round((u[0][9]-z[z.index(u[0])-1][9])*1000,3),
                           flags=sum(cleanflag(v)for v in u),qc=b[10],raw_pA=round(net(),4),early_pA=round(mean(2,5)-mean(-15,-2),4),
                           alternative_pA=round(mean(2,8)-mean(-6,-1),4),sham_pA=round(net(-40),4),sham2_pA=round(net(-60),4),
                           background_pA=round(mean(-15,-2),4),fit_pA=round(b[11]*1e12,4)if finite(b[11])else '',
                           reconv_pA=round(b[16]*1e12,4)if finite(b[16])else 'NA')
if __name__=='__main__':
    a=list(run(Path(os.environ['A'])/'exception.nwb'));assert len(a)==15
    dump(Path(sys.argv[1])/'exception.tsv',a)
    for k in ('raw_pA','early_pA','alternative_pA','sham_pA','sham2_pA','fit_pA','reconv_pA'):
        for c in (3,4,6):
            z=[r[k]for r in a if r['driver']==c]
            if z[0] not in ('','NA'):print(k,c,*(round(u,2)for u in [z[0],mean(z[1:]),z[0]-mean(z[1:]),min(z[1:]),max(z[1:])]))
