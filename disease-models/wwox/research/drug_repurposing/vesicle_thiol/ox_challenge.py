"""Public expanded screen. Keep original tests, test new genes in the same multiplicity family."""
from tools_vt import *
import numpy as np
from perturb import Perturb
from relabel import distribution
from expanded import extra
def main(cache,n):
    p=Perturb(cache)
    z=np.load(cache/'extra_ox/three.npz')
    genes=p.genes+extra
    assert len(genes)==len(set(genes))
    cpm=np.column_stack([p.cpm]+[z[k]*1e6/p.dep for k in extra])
    primary='G6pdx Pgls Pgd Gsr Pfkfb3 Idh1 Me1 Mthfd1'.split()
    out=[]
    for i,site in enumerate(['PV','SST','cortex_I','cortex_E']):
        for j in (1,2):
            for base in ([False,True] if i==0 else [False]):
                u,y,s,mass,num=distribution(p,site,j,n,np.random.default_rng(20261230+100*i+2*j+int(base)),cpm,base)
                ok=np.isfinite(y)
                high=np.max(np.abs(s[:,ok]),axis=1)
                for g in primary:
                    a=genes.index(g)
                    if not ok[a]:continue
                    k1=np.count_nonzero(np.abs(s[:,a])>=abs(y[a])-1e-10)
                    k2=np.count_nonzero(high>=abs(y[a])-1e-10)
                    out.append([site,j,int(base),g,num,mass,ok.sum(),y[a],k1,k2,n,(k1+1)/(n+1),(k2+1)/(n+1)])
                print(site,j,base,flush=True)
    write('diversion_label','subset reference base gene profiles weight eligible_features z nominal max_abs total nominal_tail max_tail',out)
if __name__=='__main__':main(Path(sys.argv[1]),int(sys.argv[2]))
