"""Timing in the Allen VIS public data. Run from repository root with a SEPARATE empty cache.
Same cell selection and stable sweep screen as 266. Only public mouse aggregate outputs are reported."""
import visual266 as vis
from visual266 import Path,np,h5py,sys,io,detect
from scipy.signal import find_peaks
old=vis.sweep
def enhanced(raw,sess):
    rows=old(raw,sess)
    with h5py.File(io.BytesIO(raw),'r')as f:
        for p in f['stimulus/presentation'].values():
            i=int(p.attrs['sweep_number'])
            hits=[r for r in rows if r['sweep']==i and r['stable']and 300<=r['pA']<=800]
            if not hits:continue
            u,=hits
            y=f["acquisition"][f"data_{i:05d}_AD0"]
            a=p['data'][:]*float(p['data'].attrs['conversion']*1e12)
            b,e=map(int,(np.flatnonzero(abs(np.diff(a))>.2)+1)[-2:])
            hz=p['starting_time'].attrs['rate']
            v=y['data'][:]*float(y['data'].attrs['conversion']*1000)
            assert abs(float(v[b-int(.1*hz):b].mean())-u['v'])<1e-5
            def index(t):return round(t*hz/1000)
            t=np.array(detect(v,hz,b,e,-10,20),float)*1000/hz
            assert len(t)==u['base'][0]
            k,prom=find_peaks(v[b:e],distance=index(1),prominence=5,wlen=2*index(3)+1)
            k+=b
            h=max(index(.1),1)
            dv=(v[h:]-v[:-h])*hz/(1000*h)
            slope=np.array([max(dv[max(0,j-index(1.5)):j])for j in k])
            sp=[t,*[(k[(slope>=j)&(prom['prominences']>=j)]-b)*1000/hz for j in [20,40]]]
            u['f385']=[[float(x[0])if len(x)else 999,int(sum(x<100)),int(sum((x>=500)&(x<600))),int(sum((x>=900)&(x<1000)))]for x in sp]
            assert u['f385'][0][1:3]==u['base'][3:]
    return rows
if __name__=='__main__':
    vis.sweep=enhanced
    vis.collect(Path(sys.argv[1]),*map(int,sys.argv[2:5]))
