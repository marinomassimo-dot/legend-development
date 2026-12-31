"""Event-level receiver sensitivity. Keep VM91 eligibility fixed, including low cargo exclusions."""
from tools_vt import *
import numpy as np
from itertools import product
def run(root):
    labs=sorted(root.glob('*_16384.tsv'));assert len(labs)==4
    dat={};audit=[];curves=['linear','unit','tenth','hundredth','any']
    for i,f in enumerate(labs):
        n=0
        for r in tsv(f):
            v=tuple(float(r[k])for k in 'pool requests_s gap policy stage clock'.split())
            assert (i,*v) not in dat
            dat[(i,*v)]=np.array([ [float(r['gain']),float(r['SE'])] ]+[[float(r[k]),float(r[k+'SE'])]for k in curves[1:]])
            n+=1
        assert n==2880
        audit.append([f.name,n,sha(f)])
    write('receiver_audit','file n digest',audit)
    cases=[r for r in tsv('joint_benefit.tsv') if r['action']=='1' and r['eligible']=='1']
    assert len(cases)==347
    full=[];summary=[]
    for r in cases:
        key=tuple(float(r[k])for k in 'pool rate gap policy clock'.split())
        x=np.array([[[dat[i,*key[:4],h,key[4]+k] for h in range(3)] for i in range(4)]for k in (0,1)])
        assert x.shape==(2,4,3,5,2)
        low=(x[1,:,2,:,0]-3*x[1,:,2,:,1]).min(axis=0)
        high=(x[0,...,0]+3*x[0,...,1]).max(axis=(0,1))
        nominal=x[0,...,0].max(axis=(0,1))
        full.append([*key,*low,*high,*nominal])
    write('receiver_bounds','pool rate gap policy clock '+' '.join(k+'_'+t for k in ['lowI','upperE','peakE']for t in curves),full)
    lo,hi,nom=np.split(np.array(full)[:,5:],3,axis=1)
    for i,e in product(range(5),repeat=2):
        inc=lo[:,i]>=.02
        strict=(hi[:,e]<=0)&inc
        tol=(hi[:,e]<=.005)&inc
        summary.append([curves[i],curves[e],len(full),inc.sum(),strict.sum(),tol.sum(),sum((nom[:,e]<=0)&inc),sum(tol&(hi[:,0]>.005)),sum(tol&(hi[:,0]>0)),np.min(hi[inc,e])if any(inc)else None])
    write('receiver_summary','I E n inc strict tolerant nominalStrict hiddenOverLimit hiddenPositive minUpperE',summary)
if __name__=='__main__':run(Path(sys.argv[1]))
