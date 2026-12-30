"""Public DANDI Scala recordings, CC BY 4.0, cycle 262 inputs. Local cache only.
python3 readsteps277.py CACHE. Keep the per-sweep products local.
"""
from positive265 import detect
from traces262 import inputs,digest,process,download,base
import numpy as np
from pathlib import Path
import h5py,json,sys,io

def extract(data):
    with h5py.File(io.BytesIO(data),'r')as f:
        g=f['acquisition'];h=f['stimulus/presentation'];sweeps=len(h)
        out=[];times=0
        for name in sorted(h):
            pulse=h[name];i=int(pulse.attrs['sweep_number']);trace=g[f'CurrentClampSeries{i:03}']
            assert trace.attrs['sweep_number']==i
            if np.isfinite(trace['starting_time'][()]):times+=1
            a=pulse['data'][:];rate=trace['starting_time'].attrs['rate']
            if rate!=pulse['starting_time'].attrs['rate'] or rate<10000:continue
            jumps=np.flatnonzero(np.diff(a)!=0)+1
            if len(jumps)!=2 or not np.allclose(jumps/rate,[.1,.7],atol=.0002):continue
            if a[0]!=0 or a[-1]!=0:continue
            s,e=map(int,jumps);amp=round(float(a[s]))
            if not np.isclose(amp,a[s],atol=.05):continue
            v=trace['data'][:]
            ms=lambda j:round(j*rate/1000)
            if not np.isfinite(v).all() or len(v)<e+ms(190):continue
            z={'i':i,'amp':amp,'v':float(np.median(v[:s])),'pre_max':float(max(v[:s])),
               'drift':float(np.median(v[s-ms(30):s])-np.median(v[:ms(30)])),
               'noise':float(np.std(v[:s])),'early':float(np.median(v[e+ms(10):e+ms(40)])),
               'middle':float(np.median(v[e+ms(60):e+ms(100)])),
               'late':float(np.median(v[e+ms(130):e+ms(180)])),
               'end':float(np.median(v[e+ms(165):e+ms(190)])),
               'post_max':float(np.max(v[e+ms(2):e+ms(190)])),
               'post':len(detect(v,rate,e,e+ms(190))),
               'edge':float(np.median(v[e-ms(5):e])),
               'peak':float(v[s:e].max()),
               'integral':float(v[s:e].mean())}
            for k,level,slope in [('base',-10,20),('low',-20,20),('high',0,0)]:
                t=np.array(detect(v,rate,s,e,level,slope))*1000/rate
                z[k]=[len(t),float(t[0]) if len(t)else None,float(600-t[-1])if len(t)else None,
                      int(sum(t<100)),int(sum(t>=500))]
            out.append(z)
    return dict(records=out,valid_start=times,sweeps=sweeps)

def run(q):
    folder=q/'post';folder.mkdir(exist_ok=True)
    neg=q/'derived';neg.mkdir(exist_ok=True)
    manifest=[];entered=0
    for j,asset in enumerate(inputs(q)):
        uid,size=asset[4:6];d=q/(uid+'.nwb')
        if not d.exists():d.write_bytes(download(base+'assets/'+uid+'/download/'))
        out=folder/(uid+'.json')
        b=d.read_bytes();assert len(b)==size
        sha=digest(b);manifest.append((uid,sha))
        if out.exists():
            assert json.loads(out.read_text())['digest']==sha
            continue
        result=extract(b);result['digest']=sha
        qq=neg/out.name
        try:
            minus=process(b)
        except (ValueError,AssertionError,KeyError)as e:
            minus={};print('negative QC',uid,type(e).__name__,flush=True)
        if not qq.exists():qq.write_text(json.dumps({'digest':sha,'trace':minus},allow_nan=False))
        else:assert json.loads(qq.read_text())['digest']==sha
        tmp=out.with_suffix('.tmp')
        tmp.write_text(json.dumps(result,allow_nan=False));tmp.replace(out)
        entered+=1
        if entered%50==0:print('parsed',entered,flush=True)
    assert len(manifest)==855
    print(len(manifest),digest(json.dumps(sorted(manifest)).encode()),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]))
