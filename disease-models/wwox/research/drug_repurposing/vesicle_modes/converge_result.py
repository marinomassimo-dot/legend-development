"""Use identical windows and common simulated histories, retaining within-volley dependence."""
from tools_vt import *
import numpy as np
from itertools import product
def run(root,ref):
    labs=sorted(root.glob('*_16384.tsv'));assert len(labs)==4
    dat={};audit=[];curves=['linear','unit','tenth','hundredth']
    for i,f in enumerate(labs):
        n=0;mx=0;delta=0
        key='pool requests_s gap policy stage clock'
        source=load(ref/f.name,key)
        for r in tsv(f):
            v=tuple(float(r[k])for k in key.split());g=int(r['width'])
            assert int(r['n'])*g==16384 and (i,*v,g)not in dat
            d=dat[i,*v,g]=np.array([[float(r['gain']),float(r['SE'])]]+[[float(r[k]),float(r[k+'SE'])]for k in curves[1:]])
            t=source[tuple(r[k]for k in key.split())]
            delta=max(delta,abs(float(t['gain'])-d[0,0]))
            if g==1:mx=max(mx,max(abs(float(t[k])-x)for k,x in zip('gain SE unit unitSE tenth tenthSE hundredth hundredthSE'.split(),d.ravel())))
            n+=1
        assert n==8640 and mx<1e-8 and delta<1e-8,(n,mx,delta)
        audit.append([f.name,n,mx,delta,sha(f)])
    write('converge_audit','file n maxVsSingle linearDifference digest',audit)
    cases=[r for r in tsv('joint_benefit.tsv') if r['action']=='1' and r['eligible']=='1']
    assert len(cases)==347
    full=[];summary=[]
    for g,blend in [(1,0),(4,0),(4,.1),(4,.25),(8,0),(8,.1),(8,.25)]:
        out=[]
        for r in cases:
            key=tuple(float(r[k])for k in 'pool rate gap policy clock'.split())
            x=np.array([[[dat[i,*key[:4],h,key[4]+k,g]*(1-blend)+blend*dat[i,*key[:4],h,key[4]+k,1] for h in range(3)] for i in range(4)]for k in (0,1)])
            assert x.shape==(2,4,3,4,2)
            low=(x[1,:,2,:,0]-3*x[1,:,2,:,1]).min(axis=0)
            high=(x[0,...,0]+3*x[0,...,1]).max(axis=(0,1))
            nom=x[0,...,0].max(axis=(0,1))
            out.append([*low,*high,*nom]);full.append([g,blend,*key,*out[-1]])
        lo,hi,nom=np.split(np.array(out),3,axis=1)
        for i,e in product(range(4),repeat=2):
            inc=lo[:,i]>=.02
            strict=(hi[:,e]<=0)&inc
            tol=(hi[:,e]<=.005)&inc
            summary.append([g,blend,curves[i],curves[e],len(out),inc.sum(),strict.sum(),tol.sum(),sum((nom[:,e]<=0)&inc),sum(tol&(hi[:,0]>.005)),sum(tol&(nom[:,0]>.005)),np.min(hi[inc,e])if any(inc)else None])
    write('converge_bounds','width separate pool rate gap policy clock '+' '.join(k+'_'+t for k in ['lowI','upperE','peakE']for t in curves),full)
    write('converge_summary','width separate I E n inc strict tolerant nominalStrict hiddenUpper hiddenPoint minUpperE',summary)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
