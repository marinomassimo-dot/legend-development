"""Public mouse positive-step summaries stored in local cache, no traces distributed.
python3 positive265.py CACHE N_WORKERS [Pvalb|IT|Sst] [start] [stop]. DANDI versions in traces262.py.
"""
from traces262 import *
def detect(v,rate,a,b,floor=-10,slopelimit=20):
    y=v[a:b]
    x=np.flatnonzero((y[1:]>=floor)&(y[:-1]<floor))+1
    if not len(x):return []
    # Voltage crosses after a fast rise during the preceding 1.5 ms.
    step=max(1,round(.0001*rate))
    z=x.copy()
    valid=[]
    for i in z:
        if valid and i-valid[-1]<.001*rate:continue
        s=y[max(0,i-round(.0015*rate)):i+1].astype(float)
        if slopelimit and (len(s)<=step or np.max(s[step:]-s[:-step])*rate/(step*1000)<slopelimit):continue
        valid.append(int(i))
    return valid

def positive(data):
    with h5py.File(io.BytesIO(data),'r') as f:
        g=f['acquisition'];h=f['stimulus/presentation'];points={}
        for name in sorted(h):
            pulse=h[name];i=int(pulse.attrs['sweep_number'])
            trace=g[f'CurrentClampSeries{i:03}']
            assert trace.attrs['sweep_number']==i
            a=pulse['data'][:];rate=trace['starting_time'].attrs['rate']
            if a.max()<1:continue
            if rate!=pulse['starting_time'].attrs['rate'] or rate<10000:continue
            jump=np.where(np.diff(a)!=0)[0]+1
            if len(jump)!=2 or not np.allclose(jump/rate,[.1,.7],atol=.0002):continue
            if not (a[0]==a[-1]==0):continue
            s,e=map(int,jump)
            amp=round(float(a[s]))
            if amp<=0 or not np.isclose(amp,a[s],atol=.05):continue
            v=trace['data'][:]
            if not np.isfinite(v).all() or len(v)<e:continue
            # Preserve the first sweep if there are repeats. Flag for alternative QC.
            if str(amp) in points:
                points[str(amp)]['duplicate']=1;continue
            row={'pre':float(np.mean(v[:s])),'premax':float(max(v[:s])),'prechange':float(np.mean(v[:s//3])-np.mean(v[2*s//3:s])),
                 'max':float(np.max(v[s:e])),'seq':i,'duplicate':0}
            for key,level,slope in [('base',-10,20),('low',-20,20),('high',0,0)]:
                times=np.array(detect(v,rate,s,e,level,slope),float)*1000/rate
                row[key]=[len(times),round(float(times[0]),5) if len(times) else None,int(sum(times<100)),int(sum(times>=500))]
            points[str(amp)]=row
    assert points
    return points

def run_positive(q,workers,fam,start,stop):
    assets=[s for s in inputs(q) if s[1]==fam];work=q/'positive';work.mkdir(exist_ok=True)
    print(fam,len(assets),flush=True)
    def task(row):
        uid,size=row[4:6];out=work/(uid+'.json')
        if out.exists():return True
        try:
            raw=download(base+'assets/'+uid+'/download/')
            assert len(raw)==size,('length',len(raw),size)
            prev=q/'derived'/(uid+'.json')
            if prev.exists():assert json.loads(prev.read_text())['digest']==digest(raw)
            result={'digest':digest(raw),'trace':positive(raw)}
            tmp=out.with_suffix('.tmp');tmp.write_text(json.dumps(result,allow_nan=False));tmp.replace(out)
            return True
        except Exception as e:
            print(uid,type(e).__name__,str(e)[:110],flush=True);return False
    n=0
    with cf.ThreadPoolExecutor(max_workers=workers) as pool:
        for i,ok in enumerate(pool.map(task,assets[start:stop]),1):
            n+=int(ok)
            if i%20==0:print('usable',n,'of',i,flush=True)
    print('complete',n,'of',len(assets[start:stop]),flush=True)
if __name__=='__main__':
    run_positive(Path(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]) if len(sys.argv)>4 else 0,int(sys.argv[5]) if len(sys.argv)>5 else 99999)
