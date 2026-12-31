"""Reproduce the 15/15 control via a separate availability parameter."""
from sync_timing import *
from paired_summary import read
draws=(892713,149835)
pairs=[(15,15),(0,15),(15,0),(0,0),(5,5),(10,10),(5,15),(10,15)]
def main(work):
    out=[]
    base=read('sync_timing.tsv')
    for lag,delay in pairs:
        cases=[(n,1,10,.03,lag,delay)for n in [18,24,32,48,64]]
        for mode in ('squared','linear'):
            p.work=work/'extra'/mode
            p.work.mkdir(exist_ok=True,parents=True)
            shutil.copytree(work/'inputs',p.work/'inputs',dirs_exist_ok=True)
            u.fresh.cache_clear()
            u.compute(cases,draws,mode=='squared',True)
            if mode=='squared':
                second={(k,s):u.fresh(k,s)for k in cases for s in draws}
        def sq(k,s):
            v,f=u.fresh(k,s)
            y,g=second[k,s]
            assert np.array_equal(f,g) and np.all(y[:,:12]<=v[:,:12]+1e-8)
            return y,g
        rows=evaluate(cases,draws,sq)
        if lag==delay==15:
            assert len(base)==len(rows)
            for x,y in zip(base,rows):
                assert set(x)==set(y) and all(x[t]==y[t] if t=='rule' else abs(float(x[t])-y[t])<1e-9 for t in x)
        print('DONE',lag,delay,len(rows),flush=True)
        out.extend(dict(lag=lag,exclusion=delay,**r)for r in rows)
    save('separable.tsv',out)
if __name__=='__main__':p.trials=int(sys.argv[2]);main(Path(sys.argv[1]))
