"""Public mouse three-cell cross-check. Source files transient, derivatives only for local computation."""
import os,sys,json
from pathlib import Path
from collections import defaultdict
import h5py,numpy as np
from neighbor import read
import obtain
from current import sweep,start,electrode,rate,unit,phys
from choices import rows,out
def selection():
    jobs=defaultdict(list)
    for x in rows(out/'latepath.tsv'):
        m,e=[read(int(x[t]))for t in ('middle','end')]
        r,=[v for v in m['routes']if v[2]==int(x['in_pair'])]
        s,=[v for v in e['routes']if v[2]==int(x['out_pair'])]
        assert r[13]==s[12] and r[0]==s[0]
        u={ (p[3],p[7]):p for p in m['pulses'] if p[0]==int(x['sync']) }
        y=u[1,int(x['next_number'])-1]
        if y[13] is None:
            assert x["sync"]=="212167"
            continue
        z=[u[0,j]for j in range(9)]+[y]
        assert all(p[12]==1 and p[13]is not None for p in z)
        jobs[r[0]].append(dict(sync=x['sync'],sweep=int(y[1]),channels=[0,1,s[13]],on=[p[9]for p in z],ts=[p[13]for p in z]))
    return jobs
def extract(folder,row,path):
    base=folder/(row['ext_id']+'.npz');zz={};meta=[]
    with h5py.File(path,'r')as f:
        wanted={int(r['sweep'])for r in row['jobs']}
        rec={};st={}
        for q,w in [('acquisition/timeseries',rec),('stimulus/presentation',st)]:
            for k,v in f[q].items():
                if sweep(k) in wanted:
                    h=sweep(k),electrode(v)
                    assert h not in w
                    w[h]=v
        for r in row['jobs']:
            s=r['sweep'];v=[w[s,i]for w in (rec,st)for i in r['channels']]
            hz=rate(v[0])
            assert all(rate(t)==hz and abs(start(t)-start(v[0]))<.0001 for t in v)
            assert [unit(t)for t in v]==['V']*3+['A']*3
            data=[phys(t)for t in v]
            dp=[np.flatnonzero(np.diff(c)>.5*np.ptp(c))+1 for c in data[3:5]]
            err=max(min(abs(dp[int(i==9)]-o*hz)) for i,o in enumerate(r['on']))
            assert err<2.1,(err,len(dp))
            key=r['sync']
            assert key not in zz
            block=[]
            for t in r['ts']:
                k=round(t*hz);lo=k-round(.110*hz);hi=k+round(.019*hz)
                assert lo>=0 and hi<=min(map(len,data))
                block.append(np.stack([z[lo:hi]for z in data]))
            zz[key]=np.stack(block)
            meta.append(dict(**r,rate=hz,maxerr=float(err)))
    np.savez_compressed(base,meta=json.dumps(meta),**zz)
    return {'records':len(meta)}
if __name__=='__main__':
    direct=Path(os.environ['A'])/'relay';direct.mkdir(exist_ok=True)
    obtain.extract=extract
    for i,(k,lst)in enumerate(selection().items(),start=1):obtain.fetch(direct,dict(ext_id=k,jobs=lst),i)
