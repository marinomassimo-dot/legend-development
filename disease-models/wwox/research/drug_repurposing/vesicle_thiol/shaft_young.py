"""One pool each. Direct molecule support, independent of calibration or effective length."""
from tools_vt import *
import numpy as np
from nuclear_balance import gate

def run(prev):
    a=np.load(prev/'nuclear.npz')
    z,d,names,arm=(a[g]for g in ('z','d','names','arm'));names=list(names)
    f,v,s=[z[names.index(g)] for g in ('ATP6V1F','ATP6V1D','SYP')]
    out=[]
    total=(arm[:,None]==np.arange(2)).astype(float)
    full=[(['pool',0,'raw',*total.sum(0).astype(int),int(total.sum(0).min())],total/total.sum(0))]
    for info,w in [*full,*gate(z,d,names,arm)]:
        for num,den,label in ((f,v,'F_D'),(f,s,'F_Syp'),(v,s,'D_Syp')):
            events=np.array([num,den],float)
            sup=events@(w>0)
            for tag,pair in [('raw',sup),('mean_cpm',(1e6*events/d)@w),('aggregate',events@w),('detection',(events>0).astype(float)@w)]:
                vs=pair[0]/pair[1] if (pair[1]>0).all() else [None,None]
                q=vs[1]/vs[0] if all(vs) else None
                out.append([*info,label,tag,*sup.ravel().astype(int),*vs,q])
    write('shaft_young','class floor gate n_ctrl n_loss weight feature method C_num K_num C_den K_den C_ratio K_ratio change',out)
if __name__=='__main__':run(Path(sys.argv[1]))
