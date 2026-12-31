"""One threshold, in prespecified groups VR13. Test aggregate and separate trains."""
from joint import *
from paired_summary import read
def run():
    out=[];counts=[];q=list(settings())
    # Freeze activations based on elapsed interval up to and including 40 s.
    for i,k in enumerate(q):
        if k[4:]!=(15,1):continue
        for seed in seeds:
            _,fu=load(k,seed)
            for w in [0,1,6,7,8,9]:
                u=fu[:,w,0,:].mean(0)
                counts.append(dict(id=i,seed=seed,bin=w,total=sum(u),previousShort=sum(u[:5]),previousLong=u[5],unknown=u[6],fresh=u[7]))
    for i,k in enumerate(q):
        for j,e in enumerate(q):
            if k[3:]!=e[3:]:continue
            for z in [0,1]:
                a,w=matrix(k,e,seeds[0],0,z,0);b,t=matrix(k,e,seeds[1],0,z,0)
                for unknown in [0.,.5,1.]:
                    v=np.array([1.,1.,1.,1.,1.,0.,unknown])
                    f=score(a,v);g=score(b,v)
                    out.append(dict(i=i,e=j,clock=z,unknown=unknown,lag=k[4],block=k[5],bg=k[3],base=f[0],gain=f[1],cost=f[2],base2=g[0],gain2=g[1],cost2=g[2],passBoth=int(min(w,t)>=.98 and min(evalrule(a,v),evalrule(b,v))>=0)))
    save('simple.tsv',out);save('times.tsv',counts)
if __name__=='__main__':p.work=Path(sys.argv[1]);p.trials=int(sys.argv[2]);run()
