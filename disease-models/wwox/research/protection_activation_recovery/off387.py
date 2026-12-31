"""Public DANDI M1 mouse traces CC BY 4.0 as 384. CACHE SCRATCH DEST [workers]."""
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
        for amp in [100,500,520,600,620,800,820]:
            if amp not in r['pulses']:continue
            u=r['pulses'][amp]
            z=wf['acquisition'][f"CurrentClampSeries{u['i']:03}"]
            t=wf['stimulus/presentation'][f"CurrentClampStimulusSeries{u['i']:03}"]
            hz=float(z['starting_time'].attrs['rate'])
            def ms(a):return round(a*hz/1000)
            v=z['data'][:].astype(float)
            a=t['data'][:].astype(float)
            raw=[bool(np.isfinite(z['starting_time'][()])),u['i']]
            valid=(len(a)>=ms(880) and len(v)>=ms(880) and hz==t['starting_time'].attrs['rate'] and
                   np.allclose(a[ms(101):ms(699)],amp,atol=.1) and np.allclose(a[ms(701):ms(880)],0,atol=.1) and
                   np.allclose(a[:ms(99)],0,atol=.1))
            pre=np.median(v[:ms(100)])
            assert abs(pre-u['v'])<.01
            if not valid:
                records[str(amp)]=dict(valid=False)
                continue
            early=relative(v,hz,u,old['records'][str(amp)])
            post=detect(v,hz,ms(701),ms(880))
            curve=[np.median(v[ms(k):ms(k+10)])-pre for k in range(700,880,10)]
            vals=[[np.median(x),np.percentile(x,5),np.percentile(x,95),np.std(x)]for x in [v[ms(k):ms(k+100)]for k in range(100,700,100)]]
            records[str(amp)]=dict(valid=True,pre=pre,curve=curve,window=vals,post=len(post),meta=raw,series=early)
    tmp=out.with_suffix('.partial')
    tmp.write_text(json.dumps(dict(digest=old['digest'],features=records),allow_nan=False))
    tmp.replace(out)
    return True
if __name__=='__main__':
    import early383
    early383.loadone=audit
    prepare(*map(Path,sys.argv[1:4]),int(sys.argv[4])if len(sys.argv)>4 else 2)
