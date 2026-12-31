"""M1 CC BY 4.0, same inputs as follow384.py. CACHE SCRATCH DEST [workers]."""
from follow384 import *
from early383 import io,download,digest,h5py,base
def audit(r,q,b):
    f=r['asset']
    old=json.loads((q/'wavecache374'/(f+'.json')).read_text())
    out=b/(f+'.json')
    if out.exists():
        assert json.load(out.open())['digest']==old['digest']
        return True
    cache=q/'waves373'/(f+'.nwb')
    try:data=cache.read_bytes()if cache.exists()else download(base+'assets/'+f+'/download/')
    except OSError as err:
        print('uncached',str(err)[:55],flush=True);return False
    assert digest(data)==old['digest']
    records={}
    with h5py.File(io.BytesIO(data),'r')as wf:
        for amp in range(300,401,20):
            if amp not in r['pulses']:continue
            u=r['pulses'][amp]
            z=wf['acquisition'][f"CurrentClampSeries{u['i']:03}"]
            pts=relative(z['data'][:].astype(float),float(z['starting_time'].attrs['rate']),u,old['records'][str(amp)])
            records[str(amp)]=[[v[0]if len(v)else 999,int(sum(t<100 for t in v)),int(sum(t>=500 for t in v))]for v in pts]
    tmp=out.with_suffix('.partial')
    tmp.write_text(json.dumps(dict(digest=old['digest'],features=records),allow_nan=False))
    tmp.replace(out)
    return True
if __name__=='__main__':
    import early383
    early383.loadone=audit
    prepare(*map(Path,sys.argv[1:4]),int(sys.argv[4])if len(sys.argv)>4 else 2)
