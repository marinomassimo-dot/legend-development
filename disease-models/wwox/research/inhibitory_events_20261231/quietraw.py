"""Public mouse voltages for command-free recovery opportunities. Ephemeral NPZ only."""
import os,sys,json
from pathlib import Path
from collections import defaultdict
import h5py,numpy as np
from neighbor import read
import obtain
from current import sweep,start,electrode,rate,unit,phys
from choices import rows,out
def selection():
    keep={int(r['pair']) for r in rows(out/'quiet_route.tsv')if r['cap']=='inf'}
    jobs=defaultdict(list)
    for r in rows(out/'rec_self.tsv'):
        pair=int(r['A'])
        if pair not in keep or r['mode']!='ic' or int(r['other']) or float(r['gap'])not in (125.,250.,1000.):continue
        d=read(int(r['target']))
        g,=[u for u in d['routes']if u[2]==pair]
        p=sorted([u for u in d['pulses']if u[0]==int(r['rec'])and u[3]==g[12]],key=lambda u:u[9])
        assert len(p)==12 and all(u[12]==1 and u[13]is not None for u in p[:9])
        jobs[g[0]].append(dict(A=pair,rec=int(r['rec']),pre=g[12],post=g[13],sweep=int(p[0][1]),on=[u[9]for u in p[:9]],ts=[u[13]for u in p[:9]]))
    assert len(keep)==15 and len(jobs)==14
    return jobs
def extract(folder,row,path):
    base=folder/row['ext_id']
    zz={};units=set();meta=[]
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
            s=r['sweep'];x=rec[s,r['pre']];y=rec[s,r['post']]
            u=st[s,r['pre']];v=st[s,r['post']]
            hz=rate(y)
            assert all(rate(t)==hz and abs(start(t)-start(y))<.0001 for t in (x,y,u,v))
            assert [unit(t)for t in (x,y,u,v)]==['V','V','A','A']
            a,b,c,d=map(phys,(x,y,u,v))
            dp=np.flatnonzero(np.diff(c)>.5*np.ptp(c))+1
            err=max(min(abs(dp-o*hz)) for o in r['on'])
            assert err<2.1,(err,len(dp))
            key=str(r['A'])+'_'+str(r['rec'])
            assert key not in zz
            block=[]
            for t in r['ts']:
                k=round(t*hz);lo=k-round(.110*hz);hi=k+round(.019*hz)
                assert lo>=0 and hi<=min(map(len,(a,b,c,d)))
                block.append(np.stack([z[lo:hi]for z in (a,b,c,d)]))
            zz[key]=np.stack(block)
            meta.append(dict(**r,rate=hz,maxerr=float(err)))
    np.savez_compressed(base.with_suffix(base.suffix+'.npz'),meta=json.dumps(meta),**zz)
    return {'records':len(meta),'pairs':len({v['A'] for v in meta})}
if __name__=='__main__':
    direct=Path(os.environ['A'])/'quiet';direct.mkdir(exist_ok=True)
    obtain.extract=extract
    for i,(k,lst)in enumerate(selection().items(),start=1):
        if len(sys.argv)>1 and k not in sys.argv[1:]: continue
        obtain.fetch(direct,dict(ext_id=k,jobs=lst),i)
