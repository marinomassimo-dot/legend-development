"""Public waveform audit on detector-discordant region. Reuse 373 inputs. CC BY 4.0, Scala et al.
CACHE SCRATCH OUT. No individual traces or cell identifiers exported."""
import sys,io,h5py,time,json
import numpy as np
from pathlib import Path
from scipy.signal import find_peaks
from scipy.spatial.distance import cdist
from scipy.optimize import linear_sum_assignment
from traces262 import download,digest,base
from work373 import rows,dump
from positive265 import detect
def compare(a):
    rows0=[r for r in a if r['group']=='Pvalb'and r['prep']=='room'and 600 in r['pulses'] and 640 in r['pulses'] and r['pulses'][600]['base'][4]>0]
    def features(r):
        z=r['pulses'][600]
        return [r['age']/30,np.log2(r['r']),z['base'][4]/3,z['base'][3]/3,z['edge']/5,10*(r['layer']=='5')]
    s=[r for r in rows0 if not r['pulses'][640]['base'][4]]
    t=[r for r in rows0 if r['pulses'][640]['base'][4]]
    assert len(s)==30 and len(t)==86
    i,j=linear_sum_assignment(cdist(list(map(features,s)),list(map(features,t)),metric='cityblock'))
    return [('loss',s[k]) for k in i]+[('retained',t[k])for k in j]
def check(m,r,q):
    f=r['asset']
    origin=json.loads((m/'post'/(f+'.json')).read_text())['digest']
    cache=q/'waves373'
    cache.mkdir(exist_ok=True)
    file=cache/(f+'.nwb')
    if not file.exists():
        data=download(base+'assets/'+f+'/download/')
        assert digest(data)==origin
        file.write_bytes(data)
    assert digest(file.read_bytes())==origin
    results=[]
    with h5py.File(file)as wf:
        for amp in (600,640):
            u=r['pulses'][amp]
            z=wf['acquisition'][f"CurrentClampSeries{u['i']:03}"]
            v=z['data'][:].astype(float)
            hz=float(z['starting_time'].attrs['rate'])
            def index(ms):return round(ms*hz/1000)
            s,e=index(100),index(700)
            assert abs(np.median(v[:s])-u['v'])<.01
            t=np.array(detect(v,hz,s,e))*1000/hz
            assert len(t)==u['base'][0] and sum(t>=500)==u['base'][4],(amp,len(t),u['base'])
            # Search the entire pulse to avoid discarding peaks near the window boundary.
            k,p=find_peaks(v[s:e],distance=index(1),prominence=5,wlen=2*index(3)+1)
            k+=s
            prom=p['prominences']
            h=max(index(.1),1)
            dv=(v[h:]-v[:-h])*hz/(1000*h)
            slope=np.array([max(dv[max(0,j-index(1.5)):j])for j in k])
            for w in (0,500):
                take=(k>=index(w+100))&(k<index(w+200))
                raw=v[index(w+100):index(w+200)]
                out=[amp,w,u['base'][3+(w>0)],u['high'][3+(w>0)],u['low'][3+(w>0)],np.max(raw),np.min(raw),np.median(raw),np.max(prom[take],initial=0),np.max(dv[index(w+100):index(w+200)-h])]
                for limit in (0,20,40):
                    for height in (10,20,30,40):
                        j=take&(prom>=height)&(slope>=limit)
                        results.append(out+[limit,height,sum(j)])
    return results
def run(m,q,o):
    z=[];missing=0
    cases=compare(rows(m,q))
    for j,(g,r)in enumerate(cases):
        try:a=check(m,r,q)
        except OSError as err:
            print('not cached',j,type(err).__name__,flush=True);missing+=1;continue
        z.extend([[g,*v]for v in a])
        if j%10==0:print(j,time.monotonic(),flush=True)
    assert not missing,missing
    result=[]
    for group in ('loss','retained'):
        for amp in (600,640):
            for win in (0,500):
                for lim in (0,20,40):
                    for height in (10,20,30,40):
                        e=np.array([r[3:]for r in z if r[:3]==[group,amp,win] and r[-3:-1]==[lim,height]])
                        assert len(e)==30
                        result.append([group,amp,win,lim,height,len(e),*np.sum(e[:,:3]>0,axis=0),sum(e[:,-1]>0),sum(e[:,-1]>=3),sum((e[:,-1]>0)&(e[:,0]==0)),sum((e[:,-1]==0)&(e[:,0]>0)),*np.median(e[:,:8],axis=0),np.median(e[:,-1]),np.mean(e[:,-1])])
    dump(o/'waves373.tsv','group pA ms slope prominence n base high low positive three_or_more recovered dropped base_med high_med low_med max_med min_med voltage_med prominence_med slope_med peaks_med peaks_mean',result)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
