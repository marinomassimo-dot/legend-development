"""Illustrations only. From root run repeat335.py OUT. No external data or packages."""
import csv,math,sys
from itertools import product
from pathlib import Path
def recovery(d,tau,gaps):
    r=[1.]
    for delta in gaps:r.append(1.-(1.-(1.-d)*r[-1])*math.exp(-delta/tau))
    return r
def run(out):
    a,b=2.17,4.89
    gap=math.log(b/a)/(1/a-1/b)
    lines=[];n=opposite=equal=0
    for ds,df in product([.1,.2,.3,.4,.5,.6,.7,.8,.9],repeat=2):
        x,y=recovery(df,a,[gap,gap]),recovery(ds,b,[gap,gap])
        if ds==df:equal+=1;assert x[1]>y[1]
        if x[1]<y[1]:opposite+=1
        n+=1
    print(n,equal,opposite)
    for ds in (.1,.2,.3,.4):
        df=ds*math.exp(gap*(1/a-1/b))
        assert df<1
        for g in (.25,1,gap,5,10,20):
            x,y=recovery(df,a,[gap,g]),recovery(ds,b,[gap,g])
            assert abs(x[1]-y[1])<1e-12
            for z,tau,d in [(x,a,df),(y,b,ds)]:
                assert abs((1-z[2])-(d+(1-d)*d*math.exp(-gap/tau))*math.exp(-g/tau))<1e-12
            lines.append([ds,df,gap,g,x[1],y[1],x[2],y[2],x[2]-y[2]])
    def output(name,cols,rows):
        with open(out/name,'w')as f:
            w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(cols.split())
            for row in rows:w.writerow([format(v,'.9g') for v in row])
    output('repeat335.tsv','slow_loss fast_loss first_gap next_gap fast_second slow_second fast_third slow_third difference',lines)
    lines=[]
    for d1,t1,d2,t2 in product([.25,.5,.75],[a,b],[.25,.5,.75],[1.3,13.3]):
        for t in (1,3,6,12):
            u,v=recovery(d1,t1,[t]*4),recovery(d2,t2,[t]*4)
            assert all(x*y==y*x for x,y in zip(u,v))
            lines.append([d1,t1,d2,t2,t,*[x*y for x,y in zip(u,v)]])
    output('product335.tsv','loss_A tau_A loss_B tau_B interval p1 p2 p3 p4 p5',lines)
if __name__=='__main__':run(Path(sys.argv[1]))
