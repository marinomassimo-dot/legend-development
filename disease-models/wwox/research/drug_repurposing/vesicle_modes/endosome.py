"""Public Wwox fly heads. RNA for the competing routing hypothesis."""
import fly_rna as fr
from tools_vt import *
import numpy as np
from itertools import combinations
def run(d):
    fr.genes=sorted(set(fr.genes+'sky dor Rab7 Vps39 Rab35 Vha14-1 Vha14-2 Vha36-1 Vha36-2 Vha36-3'.split()))
    def save(p,k,v):
        if p=='fly_inputs.tsv':
            assert list(tsv(Path(__file__).resolve().parents[1]/'vesicle_reacidification'/p))==[dict(zip(k.split(),t))for t in v]
        else:write('endo_units',k,v)
    fr.save=save
    a=fr.matrix(d)
    out=[]
    for ab in ('FG','HI','JK','LM'):
        u,v=([k for k in a if k.startswith(j)] for j in ab)
        n,m=len(u),len(v)
        assert [n,m]==[4,3 if ab=='LM' else 4]
        for k in fr.genes+list(fr.panels):
            for ref in ('size','sv','elav'):
                x=np.array([a[t][k]/a[t][ref] for t in u+v])
                pre=[ab,k,ref,n,m,min(a[t][k]for t in u+v)]
                if x.min()<=0:out.append(pre+[None]*6);continue
                l=np.log2(x)
                e=l[:n].mean()-l[n:].mean()
                z=[l[list(c)].mean()-np.delete(l,c).mean() for c in combinations(range(n+m),n)]
                oo=[np.delete(l[:n],i).mean()-l[n:].mean() for i in range(n)]+[l[:n].mean()-np.delete(l[n:],i).mean() for i in range(m)]
                out.append(pre+[2**e,2**min(oo),2**max(oo),sum(r<=e+1.e-10 for r in z),sum(r>=e-1.e-10 for r in z),len(z)])
    write('endo','contrast gene denom k c min_count fold omit_min omit_max left right allocations',out)
if __name__=='__main__':run(Path(sys.argv[1]))
