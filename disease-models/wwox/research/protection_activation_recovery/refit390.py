"""Public M1 repeated mouse splits, new features on the cycle 381 population. SCRATCH BLOCKS LO HI, then SCRATCH BLOCKS OUT."""
from specific381 import *
from batch390 import score
cand=['Vgf','Scg2','Vgf Scg2','Kcnc1','Mpc2','Gad2','Kcnc1 Mpc2 Gad2','Kcnc1 Mpc2 Gad2 Vgf Scg2']
def specifications(b):
    data=np.load(b/'all365.npz')
    ix=list(data['genes'])
    for p,d,adj,v,base,n,g,y,weights,b0 in design(b,data):
        if adj!='initial'or d!=1:continue
        for mode in [0,1]:
            mats=[(base,n)]
            for combo in cand:
                ids=[ix.index(k)for k in combo.split()]
                mats.append((np.column_stack([base[:,:n],v[mode,ids,:].T,base[:,n:]]),n+len(ids)))
            yield p,mode,mats,g,y
def run(b,z,lo,hi):
    specs=list(specifications(b))
    path=z/f'm390_{lo}_{hi}.tsv';tmp=path.with_suffix('.partial')
    start=time.monotonic()
    with tmp.open('w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        for i in range(lo,hi):
            for p,m,mats,g,y in specs:
                n=g.max()+1
                w=np.bincount(np.random.default_rng(390000+i).integers(n,size=n),minlength=n)if i else np.ones(n,int)
                val=score(mats,g,y,w)
                assert np.isfinite(val).all()
                wr([i,p,m,*np.round(np.r_[val,val[-1]-val[-2]],10)])
            if (i-lo)%10==0:f.flush();print(i,round(time.monotonic()-start,1),flush=True)
    tmp.replace(path)
def combine(b,z,out):
    d={}
    for p in sorted(z.glob('m390_*.tsv')):
        for k,pa,mode,*v in csv.reader(p.open(),delimiter='\t'):
            t=int(k),int(pa),int(mode)
            assert t not in d
            d[t]=list(map(float,v))
    assert len(d)==6*2001
    rows=[]
    for p,m,mats,g,y in specifications(b):
        v=np.array([d[i,p,m]for i in range(2001)])
        for label,a in zip(['loss',*cand,'peptides_after_three'],v.T):
            rows.append([p,'exonic'if m==0 else'total',label.replace(' ','+'),len(g),g.max()+1,sum(y),a[0],*np.quantile(a[1:],[.025,.5,.975]),sum(a[1:]>0)])
    dump(out/'refit390.tsv','pA rna term cells mice positive_outcome brier_gain_or_base lower median upper positive_replicates',rows)
if __name__=='__main__':
    b,z=map(Path,sys.argv[1:3])
    if len(sys.argv)==5:run(b,z,*map(int,sys.argv[3:]))
    else:combine(b,z,Path(sys.argv[3]))
