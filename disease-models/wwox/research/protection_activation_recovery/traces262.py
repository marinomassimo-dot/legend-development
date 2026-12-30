"""Scala et al. mouse M1 public CC BY 4.0 DANDI data. Negative sweeps.
Temporary derived cache only. python3 traces262.py TEMP [workers] [start] [stop].
"""
from pathlib import Path
import numpy as np
import csv, json, io, urllib.request as web, sys, hashlib, concurrent.futures as cf
import h5py

versions={'8':'0.211014.0809','35':'0.211014.0808'}
rev='3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9'
base='https://api.dandiarchive.org/api/'
def digest(data):return hashlib.sha256(data).hexdigest()
def download(url):
    with web.urlopen(url,timeout=100) as r:
        return r.read()
def saved(p,url):
    if not p.exists():p.write_bytes(download(url))
    return p.read_bytes()
def inputs(q):
    for code,version in versions.items():
        name='m1_patchseq_'+('phys_temp_'if code=='35'else '')+'meta_data.csv'
        meta=saved(q/name,'https://raw.githubusercontent.com/berenslab/mini-atlas/'+rev+'/data/'+name)
        cells={r['Cell']:r for r in csv.DictReader(io.StringIO(meta.decode()),delimiter='\t')}
        url=base+'dandisets/'+code.zfill(6)+'/versions/'+version+'/assets/?page_size=1000'
        i=0;seen=set()
        while url:
            listed=json.loads(saved(q/('data'+code+(''if not i else 'b'if i==1 else str(i))+'.json'),url))
            if i==0:expected=listed['count']
            for a in listed['results']:
                cell=a['path'].split('cell-')[-1].split('_icephys')[0].replace('-','_')
                assert cell not in seen and cell in cells
                seen.add(cell)
                r=cells[cell];group=r['RNA family'];layer=r['Inferred layer']
                if group in ('IT','Pvalb','Sst') and layer in ('2/3','5'):
                    yield code,group,layer,r['Mouse'],a['asset_id'],a['size'],digest(meta)
            i+=1;url=listed['next']
        assert len(seen)==expected

def measure(v,rate):
    def seg(a,b):return v[round(a*rate/1000):round(b*rate/1000)]
    def avg(a,b):return float(seg(a,b).mean())
    def extreme(a,b,width=10,sign=1):
        t=np.r_[0,np.cumsum(seg(a,b)*sign,dtype=float)]
        n=round(width*rate/1000);moving=(t[n:]-t[:-n])/n
        k=moving.argmin()
        return [float(sign*moving[k]),float(a+(k+n/2)*1000/rate)]
    assert np.isfinite(v).all() and len(v)>=round(.89*rate)
    return dict(pre=avg(0,100),early=avg(0,50),late=avg(50,100),noise=float(seg(0,100).std()),
        onset=avg(102,110),ss=avg(600,700),ss500=avg(500,600),peak=extreme(110,400),
        peak5=extreme(110,400,5),fixed=avg(160,190),trough=extreme(110,600),
        premax=float(seg(0,100).max()),stepmax=float(seg(100,700).max()),
        postmax=float(seg(700,890).max()),post=extreme(705,890,10,-1),postlate=avg(830,890))

def process(data):
    with h5py.File(io.BytesIO(data),'r') as f:
        # Array values already represent mV and pA despite SI labels.
        g=f['acquisition'];h=f['stimulus/presentation'];points={}
        for i in range(10):
            trace=g[f'CurrentClampSeries{i:03}']
            pulse=h[f'CurrentClampStimulusSeries{i:03}']
            v=trace['data'][:];a=pulse['data'][:];rate=trace['starting_time'].attrs['rate']
            assert rate==pulse['starting_time'].attrs['rate'] and rate>=10000
            assert trace.attrs['sweep_number']==pulse.attrs['sweep_number']==i
            jump=np.where(np.diff(a)!=0)[0]+1
            assert len(jump)==2 and np.allclose(jump/rate,[.1,.7],atol=.0002),('time',i,jump)
            assert np.isclose(a[jump[0]],-200+20*i,atol=.05) and a[0]==a[-1]==0,('pulse',i)
            points[str(200-i*20)]=measure(v,rate)
        return points
def run(q,workers,start,stop):
    assets=list(inputs(q));work=q/'derived';work.mkdir(exist_ok=True)
    print('Eligible',len(assets),flush=True)
    def task(row):
        uid,size=row[4:6];out=work/(uid+'.json')
        if out.exists():return True
        try:
            raw=download(base+'assets/'+uid+'/download/')
            assert len(raw)==size,('length',len(raw),size)
            result={'digest':digest(raw),'trace':process(raw)}
            tmp=out.with_suffix('.tmp');tmp.write_text(json.dumps(result,allow_nan=False));tmp.replace(out)
            return True
        except Exception as e:
            print(uid,type(e).__name__,str(e)[:110],flush=True);return False
    n=0
    with cf.ThreadPoolExecutor(max_workers=workers) as pool:
        for i,ok in enumerate(pool.map(task,assets[start:stop]),1):
            n+=int(ok)
            if i%50==0:print('usable',n,'of',i,flush=True)
    print('complete',n,'of',len(assets[start:stop]),flush=True)
if __name__=='__main__':
    q=Path(sys.argv[1]);q.mkdir(exist_ok=True,parents=True)
    run(q,*[int(v)for v in (sys.argv[2:]+['2','0','99999'][len(sys.argv)-2:])])
