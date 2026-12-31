"""Cross only the initial states. Hold schedules, release and clearance matched."""
from tools_vt import *
import numpy as np
from itertools import product
def run(root):
    labs=sorted(root.glob('*_32768.tsv'))
    assert len(labs)==4
    dat={}
    for i,f in enumerate(labs):
        for r in tsv(f):
            v=tuple(float(r[k])for k in 'pool requests_s gap policy stage clock change'.split())
            dat[(i,*v)]=[float(r[k])for k in 'fusions baseline gain SE'.split()]
    assert len(dat)==61440
    out=[];summary=[];x=np.linspace(0,1,101)[:,None,None]
    for pool,rate,gap,policy,c in product([8,24,64],[.1,.3,1.,3.,10.],[2,10,30,120],[0,2],[0,2]):
        allv=[]
        eligible=[]
        for a in range(1,5):
            block=np.array([[[[[dat[i,pool,rate,gap,r,h,b,a]for h in range(4)]for i in range(4)]for r in (policy,policy+1)]for b in (c,c+1)]])
            y=block[0];eligible.append(y[...,0].min()>=.98 and y[...,1].min()>=.1)
            g=y[...,2]+np.array([3,-3])[:,None,None,None]*y[...,3]
            # With unknown covariance, mixing the margins uses the triangle inequality.
            vals=np.stack([x*w[0]+(1-x)*w[1]for w in g])
            allv.append(vals)
        assert len(set(eligible))==1
        ok=all(eligible)
        for action,take in [('1',[0]),('2',[1]),('3',[2]),('4',[3]),('23',[1,2]),('1234',[0,1,2,3])]:
            u=np.array([allv[j]for j in take])
            for window in ('late','earlylate','course'):
                bins={'late':[2],'earlylate':[1,2],'course':[1,2,3]}[window]
                E=u[:,0,:,:,:].max((0,2,3))
                I=u[:,1,:,:,:][:,:,:,bins].min((0,2,3))
                iok=np.flatnonzero(I>=.02)
                for limit in (.005,0):
                    eok=np.flatnonzero(E<=limit)
                    passable=ok and len(iok)>0 and len(eok)>0
                    lo=min(iok)if len(iok)else None;hi=max(eok)if len(eok)else None
                    sep=max(0,lo-hi) if passable else None
                    if passable and sep==0:assert len(np.intersect1d(iok,eok))
                    out.append([pool,rate,gap,policy,c,action,window,limit,int(ok),int(passable),int(ok and I[100]>=.02 and E[0]<=limit),lo,hi,sep,I[100],E[0],I[80],E[20],int(ok and I[80]>=.02 and E[20]<=limit)])
    write('state_grid','pool rate gap policy clock action window limit eligible feasible extremes minI maxE sep Ioff Eon I80 E20 moderate',out)
    for act,mode,cap in product(['1','2','3','4','23','1234'],['late','earlylate','course'],[.005,0]):
        s=[k for k in out if k[5:8]==[act,mode,cap]]
        assert len(s)==240
        p=[r for r in s if r[9]]
        q=np.percentile([r[13]for r in p],[0,50,100])if p else [None]*3
        summary.append([act,mode,cap,len(s),sum(r[8]for r in s),len(p),sum(r[10]for r in s),sum(r[-1]for r in s),sum(r[13]==0 for r in p),*q])
    write('state_results','action window limit n eligible feasible extremes moderate shared minSep medianSep maxSep',summary)
if __name__=='__main__':run(Path(sys.argv[1]))
