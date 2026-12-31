"""CC BY 4.0 Scala et al. public mouse M1. Summarize all positive eligible commands in 245 PV cells.
Replay with 373 inputs CACHE SCRATCH. No trace export. DANDI URLs and source hashes from 262,277."""
from pathlib import Path
import numpy as np
import h5py, io, json,sys
from scipy.signal import find_peaks
from traces262 import download,digest,base
from positive265 import detect
from work373 import rows
def audit(v,hz,u):
    def index(ms):return round(ms*hz/1000)
    s,e=index(100),index(700)
    assert abs(np.median(v[:s])-u['v'])<.01
    t=np.array(detect(v,hz,s,e))*1000/hz
    assert [len(t),int(sum(t<100)),int(sum(t>=500))]==[u['base'][k] for k in (0,3,4)]
    k,p=find_peaks(v[s:e],distance=index(1),prominence=5,wlen=2*index(3)+1)
    k+=s
    prom=p['prominences']
    h=max(index(.1),1)
    dv=(v[h:]-v[:-h])*hz/(1000*h)
    slope=np.array([max(dv[max(0,j-index(1.5)):j])for j in k])
    result={}
    for w in (0,500):
        take=(k>=index(w+100))&(k<index(w+200))
        x=v[index(w+100):index(w+200)]
        out=[int(u['base'][3+(w>0)]),int(sum(take&(prom>=20)&(slope>=20))),int(sum(take&(prom>=40)&(slope>=40))),int(sum(take&(prom>=10)&(slope>=0))),float(np.max(prom[take],initial=0)),float(np.max(dv[index(w+100):index(w+200)-h])),float(np.median(x)),float(np.max(x)),float(np.std(x))]
        result[str(w)]=out
    return result
def load(m,q,r):
    f=r['asset']
    origin=json.loads((m/'post'/(f+'.json')).read_text())['digest']
    cache=q/'waves373'/(f+'.nwb')
    data=cache.read_bytes()if cache.exists()else download(base+'assets/'+f+'/download/')
    assert digest(data)==origin
    records={}
    with h5py.File(io.BytesIO(data),'r')as wf:
        for amp,u in sorted(r['pulses'].items()):
            if amp<=0:continue
            z=wf['acquisition'][f"CurrentClampSeries{u['i']:03}"]
            records[str(amp)]=audit(z['data'][:].astype(float),float(z['starting_time'].attrs['rate']),u)
    return dict(digest=origin,records=records)
def collect(m,q):
    tmp=q/'wavecache374';tmp.mkdir(exist_ok=True)
    total=0;ok=0;bad=0;z=0
    for r in rows(m,q):
        if r['group']!='Pvalb':continue
        total+=1
        to=tmp/(r['asset']+'.json')
        if not to.exists():
            try:meas=load(m,q,r)
            except OSError as err:
                print('uncached',total,type(err).__name__,flush=True);bad+=1;continue
            t=to.with_suffix('.tmp')
            t.write_text(json.dumps(meas,allow_nan=False));t.replace(to)
        cached=json.loads(to.read_text())
        assert cached['digest']==json.loads((m/'post'/to.name).read_text())['digest']
        z+=len(cached['records']);ok+=1
        if not total%25:print(total,ok,bad,z,flush=True)
    print(total,ok,bad,z,flush=True)
    assert total==ok==245
if __name__=='__main__':collect(*map(Path,sys.argv[1:]))
