"""Post-selection descriptive extension: stable directions across overlapping subsets. SCRATCH OUT."""
from split368 import SPLITS,sys,np,dump,Path,itertools
def run(z,out):
    d=[np.load(z/f'focus368_{i:02d}.npz')for i in range(len(SPLITS))]
    w=np.stack([a['counts']for a in d]);v=np.stack([a['values']for a in d])
    wt=int(d[0]['focal'])
    g=d[0]['genes']
    rows=[]
    for tag,index in [('avg',[1,2]),('N',[1]),('S',[2])]:
        with np.errstate(divide='ignore',invalid='ignore'):
            log=np.log2(v[:,:,0,:]/v[:,:,index,:].mean(2))
        ref=w.mean(0)
        pairs=np.array(list(itertools.permutations(range(7),2)))
        high=log.min(0);low=-log.max(0)
        for factor in [1.5,2]:
            ok=(np.arange(len(ref))!=wt)&(ref>=ref[wt]/factor)&(ref<=ref[wt]*factor)
            use=ok&np.isfinite(log).all((0,2))
            u=np.minimum(high[:,pairs[:,0]],low[:,pairs[:,1]])
            assert list(pairs[0])==[0,1] and np.isfinite(u[wt]).all()
            j=np.argmax(u[wt]);q=u[wt,0]
            m=u[use].max(1)
            rows.append([tag,factor,sum(ok),sum(use),q,g[pairs[j,0]],g[pairs[j,1]],u[wt,j],
                         sum(u[use,0]>0),sum(m>0),sum(u[use,0]>=q),sum(m>=q),sum(m>=u[wt,j])])
    dump(out/'balance368.tsv','control factor peers complete fixed_worst best_up best_down selected_worst fixed_signed any_signed fixed_as_good any_vs_fixed any_vs_best',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
