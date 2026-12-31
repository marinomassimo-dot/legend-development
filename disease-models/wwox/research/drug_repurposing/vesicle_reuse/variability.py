"""Extra 5 or 25 seconds per use. Draw the exclusion once at each successful fusion."""
from sync_timing import *
def main(root):
    draws=(892713,149835)
    grid=[(n,1,10,.03,d,1)for d in (0,15)for n in [18,24,32,48,64]]
    for mode in ('linear','square'):
        p.work=root/'spread'/mode
        p.work.mkdir(exist_ok=True,parents=True)
        shutil.copytree(root/'inputs',p.work/'inputs',dirs_exist_ok=True)
        u.fresh.cache_clear()
        u.compute(grid,draws,mode=='square',spread=True)
        if mode=='linear':first={(k,s):u.fresh(k,s)for k in grid for s in draws}
    second={(k,s):u.fresh(k,s)for k in grid for s in draws}
    for k,s in first:
        a,f=first[k,s];b,t=second[k,s]
        assert np.array_equal(f,t)
        assert np.all(b[:,:12]<=a[:,:12]+1e-8)
        assert np.array_equal(f,first[k[:4]+(0,1),s][1])
    u.fresh.cache_clear();p.work=root/'spread'/'linear'
    rows=[]
    for d in (0,15):
        cases=[k for k in grid if k[4]==d]
        out=evaluate(cases,draws,lambda k,s:second[k,s])
        rows.extend(dict(coupled=int(d>0),**r)for r in out)
    save('spread.tsv',rows)
if __name__=='__main__':p.trials=int(sys.argv[2]);main(Path(sys.argv[1]))
