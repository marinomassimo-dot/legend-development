"""Synchronize command times while varying pool capacity. Fresh paths, same state bins."""
import uniform as u,policy as p
from joint import *
from paired_summary import save
from pathlib import Path
import sys
def contexts():
    for gap in (10,30):
        for size in (18,24,32,48,64):yield size,1,gap,.03,15,1
def run():
    q=list(contexts())
    draws=(892713,149835)
    u.compute(q,draws)
    result=[]
    for k,e in itertools.product(q,q):
        if k[2]!=e[2]:continue
        for split in (0,1):
            (a,w),(b,t)=[matrix(k,e,seed,0,0,split,u.fresh)for seed in draws]
            v,m=robust(a);b0,g0,h0=score(b,v)
            r=dict(i=k[0],e=e[0],gap=k[2],split=split,work=min(w,t),fit=m,replay=evalrule(b,v),floor=b0,gain=g0,cost=h0,ok=int(min(w,t)>=.98 and min(m,evalrule(b,v))>=0))
            simple=np.tile([1,1,1,1,1,0,.5],1+split)
            r.update(simpleFit=evalrule(a,simple),simpleTest=evalrule(b,simple),simpleOK=int(min(w,t)>=.98 and min(evalrule(j,simple)for j in (a,b))>=0))
            result.append(r)
    save('synchronous.tsv',result)
if __name__=='__main__':p.work=Path(sys.argv[1]);p.trials=int(sys.argv[2]);run()
