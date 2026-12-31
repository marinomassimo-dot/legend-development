"""Follow-up to VR31/32. Freeze both earlier policies before computing matched timing differences."""
from preserve import *
from paired_summary import read
def main(root):
    cases=[k for k in list(contexts())[:5]if k[0]in (18,48,64)]
    rules=read('fixed.tsv')
    draws=tuple(int(r['seed'])for r in rules if r['i']=='48')
    assert len(set(draws))==6
    def source(name,pure,squared):
        p.work=root/name;p.work.mkdir(exist_ok=True)
        if name!='fixed':
            shutil.copytree(root/'inputs',p.work/'inputs',dirs_exist_ok=True)
        u.fresh.cache_clear()
        u.compute(cases,draws,squared=squared,preserve=pure)
        data={(k,s):u.fresh(k,s)for k in cases for s in draws}
        return lambda k,s:data[k,s]
    linear=source('fixed',True,False)
    square=source('fixed2',True,True)
    base=source('jointFixed',False,False)
    base2=source('jointFixed2',False,True)
    rows=[]
    for k in cases[1:]:
        for seed in draws:
            v,=[np.array(list(map(float,r['rule'].split(','))))for r in rules if int(r['i'])==k[0] and int(r['seed'])==seed]
            a,b,c,d=[matrix(k,cases[0],seed,0,0,0,src)[0]for src in (linear,square,base,base2)]
            assert np.array_equal(a[:,:16],c[:,:16]) and np.array_equal(b[:,:16],d[:,:16])
            for w in [0,.5,1.]:
                for on,idx,A,B in [(1,1,a,b),(.7,0,c,d),(.6,1,c,d)]:
                    f=A+w*(B-A)
                    v0,i0,e0=score(f,v)
                    m=f[:,:,-1]-f[:,:,:-2]@v
                    x=m[:,16+idx:26:2].min()
                    y=.005-m[:,26+idx::2].min()
                    rows.append(dict(i=k[0],seed=seed,weight=w,on=on,floor=v0,I=x,E=y,ok=int(v0>=.10 and x>=.02 and y<=.005),joint=int(v0>=.10 and i0>=.02 and e0<=.005)))
    save('matched.tsv',rows)
if __name__=='__main__':p.trials=int(sys.argv[2]);main(Path(sys.argv[1]))
