"""Bracket feasible starting-state probabilities without assuming symmetric sorting."""
from paired_summary import *
import numpy as np
def decode(stage,i):
    a=read(work/'runs'/f'{stage}_{trials}_{seed}_{i}.tsv')
    assert len(a)==448
    v=np.array([[float(r[j])for j in ('base','delta','base_se','se','fusions')] for r in a])
    return a,v
def fit(r,v,cls,bg,floor,eps):
    # q=probability of the state assigned to this class at separation 1.
    # q = 1-p for I (OFF), q=p for E (ON).
    rows=[]
    for j,k in enumerate(r):
        b=int(k['bin'])
        if b<8:
            rows.append((j,0,1,floor))
            if v[0,j,4]<.98:return [],'work','work'
        if cls==0 and b in (6,7,9,12,13):rows.append((j,1,1,.02))
        if cls==1:
            if b in (*range(8),9,12,13):rows.append((j,1,-1,-.005))
            if b==8 and bg>0:rows.append((j,1,-1,-.005*bg))
    a,b,c,d=np.array(rows).T;a=a.astype(int);b=b.astype(int)
    # y(0)=2*y(.5)-y(1). Piecewise envelope allowing estimation error in both inputs.
    def calc(q):return (2*q-1)*v[0,a,b]*c+2*(1-q)*v[1,a,b]*c+eps*(abs(2*q-1)*v[0,a,b+2]+2*(1-q)*v[1,a,b+2])-d
    def where(j):
        if j<0:return 'range'
        k=r[a[j]];return '-'.join([k['series'],k['action'],k['bin'],('base' if b[j]==0 else 'change')])
    intervals=[];low='';high=''
    for l,h in [(0,.5),(.5,1)]:
        u=calc(l);z=calc(h)
        if ((u<0)&(z<0)).any():continue
        pos=np.flatnonzero(u<0);neg=np.flatnonzero(z<0)
        left=l;right=h;lo=hi=-1
        if len(pos):
            ix=-u[pos]/(z[pos]-u[pos]);lo=pos[ix.argmax()];left+=.5*ix.max()
        if len(neg):
            ix=-z[neg]/(u[neg]-z[neg]);hi=neg[ix.argmax()];right-=.5*ix.max()
        if left<=right:
            assert calc((left+right)/2).min()>=-1e-10
            if cls==0:left,right,lo,hi=1-right,1-left,hi,lo
            intervals.append((left,right,where(lo),where(hi)))
    intervals.sort()
    if not intervals:return [],'none','none'
    return intervals,intervals[0][2],intervals[-1][3]
def run(stages):
    src=defaultdict(dict)
    for stage in stages:
        for i,k in enumerate(grid(stage)):src[k[:-1]][k[-1]]=stage,i
    out=[];errors=[]
    for key,files in src.items():
        assert sorted(files)==[0,.8,.95,1]
        q=[];meta=dict(zip('pool rate gap bg lag'.split(),key))
        for s in (1,0,.8,.95):
            r,v=decode(*files[s])
            index=[(t['series'],int(t['bin']),int(t['cls']),int(t['clock']),t['action'])for t in r]
            if q:assert index==old and np.array_equal(q[0][:,4],v[:,4])
            q.append(v);old=index
        for s,x in zip((.8,.95),q[2:]):
            err=np.abs(x[:,:2]-s*q[0][:,:2]-(1-s)*q[1][:,:2])
            scale=x[:,2:4]+s*q[0][:,2:4]+(1-s)*q[1][:,2:4]
            errors.append(dict(**meta,sep=s,maxBase=err[:,0].max(),maxChange=err[:,1].max(),maxBySumSE=(err/(scale+1e-10)).max(),over3=int((err>3*scale+1e-9).sum()),n=err.size))
        for clock,cut,eps in itertools.product((0,1),(.1,.05,0.),(0,3,-3)):
            info=dict(**meta,clock=clock,floor=cut,allowSE=eps)
            ranges=[]
            for c,label in enumerate('IE'):
                idx=[j for j,t in enumerate(index) if t[2:4]==(c,clock)]
                iv,a,b=fit([r[j]for j in idx],np.stack([v[idx]for v in q[:2]]),c,key[3],cut,eps)
                ranges.append(iv)
                info.update({label+'min':iv[0][0] if iv else None,label+'max':iv[-1][1] if iv else None,label+'lowBy':a,label+'highBy':b,label+'parts':len(iv)})
            gaps=[max(0,f-b,a-g)for a,b,_,_ in ranges[0]for f,g,_,_ in ranges[1]]
            info.update(possible=int(bool(gaps)),shared=int(bool(gaps)and min(gaps)==0),distance=min(gaps,default=None))
            out.append(info)
    tag=stages[-1]
    save('feasible_'+tag+'.tsv',out);save('linearity_'+tag+'.tsv',errors)
if __name__=='__main__':
    work=Path(sys.argv[1]);trials,seed=map(int,sys.argv[2:4])
    run(['original','mix'] if sys.argv[4]=='mix' else ['coat','both'])
