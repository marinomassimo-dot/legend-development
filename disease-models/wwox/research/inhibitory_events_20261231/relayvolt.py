"""No template and no conditioning on success of the final response."""
from pathlib import Path
import numpy as np
from ordinals import save
from choices import rows
from itertools import groupby
import json,sys,os
from scipy.stats import spearmanr
def run(out):
    folder=Path(os.environ['A'])/'relay'
    data={x['sync']:x for x in rows(out/'latepath.tsv')}
    seq=[];log=[];agg=[]
    for f in sorted(folder.glob('*.json')):
        audit=json.load(f.open());assert audit['multipart8']
        with np.load(f.with_suffix('.npz'))as q:
            meta=json.loads(str(q['meta']))
            log.append([audit[k] for k in ('ext_id','size','etag','sha256')]+[len(meta),max(z['maxerr']for z in meta)])
            for z in meta:
                k=z['sync'];x=data[k];v=q[k].astype(float);fac=int(z['rate']/1000)
                assert v.shape==(10,6,129*fac)
                def window(a,b):return v[:,:,(110+a)*fac:(110+b)*fac]
                peak=window(-1,2).max(2)
                sp=min(peak[:9,0].min(),peak[9,1])
                ncmd=max(np.ptp(window(-90,16)[:,5],axis=1).max(),np.ptp(window(-90,16)[8,4]),np.ptp(window(-90,16)[9,3]))
                vals=[]
                for h in [0,-40,-80]:
                    c=1000*window(h-10,h-2).mean(2)-1000*window(h+3,h+10).mean(2)
                    vals.extend([c[8,1],c[8,2],c[9,2]])
                seq.append([x['slice'],k,int(x['gap']),int(x['next_number']),round(float(x['pA'])),sp,ncmd,*vals])
    assert len(seq)==49 and set(data)-{v[1]for v in seq}=={"212167"}
    save(out/'relay_source.tsv','id bytes etag sha256 n error',log)
    save(out/'relayvolt.tsv','slice sync gap next_number command minpeak cmdchange middle direct late middle40 direct40 late40 middle80 direct80 late80',seq)
    for s in sorted({v[0]for v in seq}):
        d=[v for v in seq if v[0]==s]
        for gap in (125,250,500,1000,4000,'first','stable','ninth'):
            u=[v for v in d if gap==v[2]or gap=='first' and v[3]==1 or gap=='ninth' and v[3]==9 or gap=='stable' and v[3]==1 and v[4]==max(w[4]for w in d)]
            x=np.array([v[7:]for v in u])
            cmp=[spearmanr(x[:,i],x[:,i+2]).statistic for i in (0,3,6)]
            agg.append([s,gap,len(u),*np.median(x,axis=0),*cmp])
    save(out/'relayvolt_summary.tsv','slice gap n middle direct late middle40 direct40 late40 middle80 direct80 late80 rho rho40 rho80',agg)
if __name__=='__main__':run(Path(sys.argv[1]))
