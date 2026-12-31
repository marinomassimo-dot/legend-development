"""CC BY 4.0 Scala et al. DANDI M1 archives. No trace export.
Extract timing features for 382 support. Usage CACHE SCRATCH DEST [workers]."""
from excursion374 import *
from current363 import subset
import concurrent.futures as cf
def profile(v,hz,u,ref):
    def index(ms):return round(ms*hz/1000)
    s,e=index(100),index(700)
    assert np.isclose(np.median(v[:s]),u['v'],atol=.01)
    main=np.asarray(detect(v,hz,s,e))*1000/hz
    k,p=find_peaks(v[s:e],distance=index(1),prominence=5,wlen=2*index(3)+1)
    k+=s
    prom=p['prominences']
    h=max(index(.1),1)
    dv=(v[h:]-v[:-h])*hz/(1000*h)
    slope=np.array([max(dv[max(0,j-index(1.5)):j])for j in k])
    result=[]
    for d,points in enumerate([main,*[(k[(slope>=j)&(prom>=j)]-s)*1000/hz for j in [20,40]]]):
        early=points[points<100]
        assert len(early)==ref['0'][d] and sum(points>=500)==ref['500'][d]
        result.append([len(early),float(early[0])if len(early) else 0,float(early[-1])if len(early)else 0,int(sum(early<50)),float(np.median(v[index(180):index(200)])),int(sum(points>=500))])
    return result
def loadone(r,q,b):
    f=r['asset']
    old=json.loads((q/'wavecache374'/(f+'.json')).read_text())
    out=b/(f+'.json')
    if out.exists():
        assert json.load(out.open())['digest']==old['digest']
        return True
    cache=q/'waves373'/(f+'.nwb')
    try:
        data=cache.read_bytes()if cache.exists()else download(base+'assets/'+f+'/download/')
    except OSError as err:
        print('uncached',str(err)[:55],flush=True);return False
    assert digest(data)==old['digest']
    records={}
    with h5py.File(io.BytesIO(data),'r')as wf:
        for amp in (100,500,600,800):
            u=r['pulses'][amp]
            z=wf['acquisition'][f"CurrentClampSeries{u['i']:03}"]
            records[str(amp)]=profile(z['data'][:].astype(float),float(z['starting_time'].attrs['rate']),u,old['records'][str(amp)])
    tmp=out.with_suffix('.partial')
    tmp.write_text(json.dumps(dict(digest=old['digest'],features=records),allow_nan=False))
    tmp.replace(out)
    return True
def prepare(m,q,b,workers):
    b.mkdir(exist_ok=True)
    ids={r['asset'] for r in subset(q,'exon',100,joint=True)}
    want=[r for r in rows(m,q) if r['asset']in ids and all(p in r['pulses']for p in (500,600,800))]
    print('wanted',len(want),flush=True)
    assert len(want)==227
    with cf.ThreadPoolExecutor(workers) as pool:
        ok=0
        for n,val in enumerate(pool.map(lambda r:loadone(r,q,b),want),1):
            ok+=int(val)
            if n%20==0:print(n,ok,flush=True)
    print('verified',ok,flush=True)
    assert ok==len(want)
if __name__=='__main__':prepare(*map(Path,sys.argv[1:4]),int(sys.argv[4])if len(sys.argv)>4 else 2)
