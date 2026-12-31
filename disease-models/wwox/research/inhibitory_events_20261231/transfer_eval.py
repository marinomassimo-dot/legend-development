"""Pairwise training-set checks. Average over sessions only within one visit order."""
from describe import *
def run(out):
    data=[]
    for n in (8,16):
        t=read(out/f'thin{n}.tsv')
        for f in ('1','0'):
            for b in blocks:
                for g in areas:
                    for m in (-170,30):
                        base=[r for r in t if r['first']==f and r['block']==b and r['area']==g and int(r['ms'])==m]
                        assert len({r['mouse'] for r in base})==len(base)
                        rng=np.random.default_rng(20261231+n)
                        l=len(base);w=rng.multinomial(l,[1/l]*l,size=10000)/l
                        head=dict(units=n,first=f,area=g,block=b,ms=m,**{k:sum(int(r[k])for r in base)for k in ('G','N','kept','pairs','both')})
                        for key in ('same','swap','Nfit','Gfit'):
                            x,y,s=[np.array([float(r[key+k])for r in base])for k in ('','_eq','_se')]
                            for k,v in [('all',x),('eq',y),('loss',x-y)]:
                                lo,hi=np.quantile(w@v,[.025,.975])
                                data.append(dict(**head,quantity=key,version=k,**summary(v),low=round(lo,7),high=round(hi,7),MC_se=round(np.linalg.norm(s)/l,7)if k!='all'else 0))
    dump(out/'thinning.tsv',data)
if __name__=='__main__':run(Path(sys.argv[1]))
