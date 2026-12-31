"""Sensitivity to a recency bias. Same activity and paired command stream at all choices."""
from sync_timing import *
draws=(553709,810392)
grid=list(contexts())[:5]
def generate(root,intensity,squared=False):
    p.work=root/('recent'+str(intensity))
    p.work.mkdir(exist_ok=True)
    shutil.copytree(root/'inputs',p.work/'inputs',dirs_exist_ok=True)
    u.fresh.cache_clear()
    original=u.alternate
    u.alternate=original+"""
   if(mix(random^0x7f2669afa0dd741dULL)%4 < INTENSITY){
      for(int a=0;a<n;a++)if(last[a]+wait<=time+1e-8 && last[a]>last[k])k=a;
   }
   """.replace('INTENSITY',str(intensity))
    try:u.compute(grid,draws,squared)
    finally:u.alternate=original
    d={(k,s):u.fresh(k,s)for k in grid for s in draws}
    return lambda k,s:d[k,s]
def main(root):
    p.work=root
    old={(k,e):robust(matrix(k,e,892713,0,0,0,u.fresh)[0])[0]for k in grid for e in grid}
    src=[generate(root,i)for i in range(3)]
    rows=[];stats=[]
    for i,source in enumerate(src):
        for k,s in itertools.product(grid,draws):
            y,f=source(k,s)
            delivered=f[:,:8,0,:].sum(-1)
            assert np.max(delivered)<=1+1e-8
            used=f[:,:8,0,:7].sum(-1)
            assert np.min(used)>=0
            stats.append(dict(bias=i/4,size=k[0],seed=s,work=delivered.min(),first=used[:,0].mean(),fourth=used[:,2].mean(),last=used[:,7].mean()))
    save('recent_work.tsv',stats)
    for i,j in [(0,0),(1,0),(0,1),(1,1),(2,0),(0,2),(2,2)]:
        def make(k,e,s,split):
            a,x=matrix(k,k,s,0,0,split,src[i])
            b,y=matrix(e,e,s,0,0,split,src[j])
            a[:,8:16]=b[:,8:16]
            a[:,26:]=b[:,26:]
            return a,min(x,y)
        for k,e in itertools.product(grid,repeat=2):
            r=dict(I=i/4,E=j/4,nI=k[0],nE=e[0])
            for split,lab in enumerate(('common','split')):
                (a,x),(b,y)=[make(k,e,s,split)for s in draws]
                if i==j:assert np.array_equal(a,matrix(k,e,draws[0],0,0,split,src[i])[0])
                v,fit=robust(a);rep=evalrule(b,v)
                r.update({lab+'Fit':fit,lab+'Test':rep,lab+'OK':int(min(fit,rep)>=0 and min(x,y)>=.98)})
                if not split:
                    frozen=old[k,e]
                    r.update(work=min(x,y),frozen=min(evalrule(t,frozen)for t in (a,b)))
            rows.append(r)
    save('recent.tsv',rows)
if __name__=='__main__':p.trials=int(sys.argv[2]);main(Path(sys.argv[1]))
