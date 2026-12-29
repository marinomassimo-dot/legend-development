"""Audit public mouse intracellular NWB recordings from DANDI 000008 and 000035.
Usage: python3 trace190.py M1_CACHE WAVE_CACHE pilot
Only aggregated data are released. Inputs are read-only CC-BY 4.0, Scala et al.
"""
from pathlib import Path
import numpy as np
import csv,gzip,h5py,hashlib,io,json,sys,requests,time
from collections import defaultdict
from iso181 import digest
versions={'room':('000008','0.211014.0809'),'phys':('000035','0.211014.0808')}

def listing(cache,mode):
    k,ver=versions[mode]
    f=cache/(k+'.json')
    if not f.exists():
        url=f'https://api.dandiarchive.org/api/dandisets/{k}/versions/{ver}/assets/?page_size=1000'
        rows=[]
        while url:
            r=requests.get(url,timeout=60)
            r.raise_for_status()
            rows.extend(r.json()['results'])
            url=r.json().get('next')
        f.write_text(json.dumps({'version':ver,'rows':rows}))
    obj=json.loads(f.read_text())
    assert obj['version']==ver
    meta={r['path'].split('_ses-')[-1].split('_')[0].replace('-','_'):r for r in obj['rows']}
    assert len(meta)==len(obj['rows'])
    return meta

def hashed(k):
    return hashlib.sha256(k.encode()).hexdigest()

def select(src,cache,mode):
    ext='' if mode=='room' else '_phys_temp'
    for l in Path(__file__).with_name('motor189.sha256' if not ext else 'phys190.sha256').read_text().splitlines():
        h,k=l.split()
        assert digest(src/k)==h,k
    with (src/f'meta_data{ext}.csv').open() as f:
        m={a['Cell']:a for a in csv.DictReader(f,delimiter='\t')}
    with (src/f'ephys_features{ext}.csv').open() as f:
        e={a['cell id']:a for a in csv.DictReader(f)}
    asset=listing(cache,mode)
    sel=defaultdict(list)
    for k in m:
        if k not in e or m[k]['Exclusion reasons']:continue
        fam=m[k]['RNA family']
        if fam not in ('Pvalb','Sst'):continue
        assert k in asset
        sel[fam].append(k)
    cells=sorted([(j,key,k) for key in sel for j,k in enumerate(sorted(sel[key],key=hashed))])
    return cells,m,e,asset

def triggers(a,level,hz):
    raw=np.where((a[:-1]<level)&(a[1:]>=level))[0]+1
    # Ignore tiny crossings and duplicate within 0.9 ms.
    t=[];prev=-10000
    for i in raw:
        if i-prev<.0009*hz:continue
        if a[i:i+int(.0015*hz)].max()<-5:continue
        t.append(int(i));prev=i
    return t

def events(v,rate,a,b):
    # For each event, independent 0 crossing and -20 crossing detections.
    main=triggers(v,-20.,rate)
    strict=triggers(v,0.,rate)
    spikes=[]
    for i in main:
        if not a<=i<b:continue
        # First of final contiguous >15 mV/ms slope samples on rising limb.
        peak=i+np.argmax(v[i:min(len(v),i+int(.001*rate))])
        j=i
        while j>i-int(.001*rate) and (v[j]-v[j-1])*rate>=15000:j-=1
        floor=float(v[j]);top=float(v[peak])
        half=(top+floor)/2
        l=peak;r=peak
        while l>j and v[l]>=half:l-=1
        while r<len(v)-1 and r-peak<.002*rate and v[r]>=half:r+=1
        ok=r-peak<.002*rate and top-floor>15 and l<peak<r
        width=None
        if ok and v[l+1]>v[l] and v[r-1]>v[r]:
            left=l+(half-v[l])/(v[l+1]-v[l])
            right=r-1+(v[r-1]-half)/(v[r-1]-v[r])
            width=round(float((right-left)*1000/rate),5)
        spikes.append([int(i-a),int(j-a),round(floor,4),round(top,4),width])
    return spikes,[i-a for i in strict if a<=i<b],sum(i<a or i>=b for i in main)

def extract(content):
    result=[]
    with h5py.File(io.BytesIO(content),'r') as f:
        curr={int(h.attrs['sweep_number']):h for h in f['stimulus/presentation'].values()}
        volts={int(h.attrs['sweep_number']):h for h in f['acquisition'].values()}
        assert len(volts)==len(curr)+1 and set(curr)<=set(volts)
        for key in sorted(curr):
            h=curr[key]
            amp=h['data'][:]*h['data'].attrs['conversion']
            rate=float(h['starting_time'].attrs['rate'])
            gid=volts[key]
            assert rate==float(gid['starting_time'].attrs['rate'])
            nd=np.where(amp!=0)[0]
            assert nd.size>0
            a,b=int(nd[0]),int(nd[-1])+1
            q=float(amp[(a+b)//2])
            assert np.allclose(amp[a:b],q) and abs((b-a)/rate-.6)<.0002,(key,q,(b-a)/rate)
            v=gid['data'][:]*gid['data'].attrs['conversion']
            # Raw magnitudes consistent with mV and pA despite the NWB label.
            rest=np.median(v[:a])
            assert abs(q)>1. and -140<rest<20 and len(v)>=b
            spikes,strict,outside=events(v,rate,a,b)
            result.append(dict(s=key,q=round(q,3),rate=rate,n=b-a,base=round(float(rest),4),
               tail=round(float(np.median(v[b-int(.025*rate):b])),4),
               rebound=round(float(np.max(v[b:min(len(v),b+int(.05*rate))])),4),
               events=spikes,zero=strict,outside=outside))
    return result

def rawpath(cache,mode,k):
    return cache/mode/(hashed(k)+'.json.gz')

def get(src,cache,which):
    assert which=='pilot'
    mode='room'
    cells,m,e,asset=select(src,cache,mode)
    dest=cache/mode
    dest.mkdir(exist_ok=True)
    enabled=[k for j,f,k in cells if j<20]
    assert len(enabled)==40
    failures=0
    with requests.Session() as session:
        for index,k in enumerate(enabled):
            path=rawpath(cache,mode,k)
            if path.exists():continue
            r=asset[k]
            try:
                url='https://api.dandiarchive.org/api/assets/'+r['asset_id']+'/download/'
                resp=session.get(url,timeout=(15,75))
                if resp.status_code in (401,403,429):raise SystemExit(f'Stop {resp.status_code}')
                resp.raise_for_status()
                content=resp.content
                assert len(content)==r['size'] and content.startswith(b'\x89HDF')
                sig=hashlib.sha256(content).hexdigest()
                out=extract(content)
                tmp=path.with_suffix('.tmp')
                with gzip.open(tmp,'wt') as f:
                    json.dump(dict(asset=r['asset_id'],sha256=sig,sweeps=out),f,separators=(',',':'),allow_nan=False)
                tmp.rename(path)
                failures=0
                if index%10==0 or index==len(enabled)-1:print(index+1,len(enabled),len(out),flush=True)
            except Exception as ex:
                failures+=1
                print('Unavailable',index+1,type(ex).__name__,str(ex)[:75] if type(ex)==AssertionError else '',flush=True)
                if failures>=3:raise SystemExit('Stop consecutive failures')
if __name__=='__main__':get(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3])
