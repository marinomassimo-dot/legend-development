"""Only the selection order can differ between terminals. Test specificity through reserve exhaustion."""
from tools_vt import *
import numpy as np
from itertools import product
from observed import cols
def run(path):
    m={}
    for s in cols:
        for mode in ('ordinary','rotate','rotate16','ordinary16'):
            src=path/'rotate'/f'{mode}_{s}_8192.tsv' if mode!='ordinary' else path/'rates'/f'{s}_32768.tsv'
            for r in tsv(src):
                idx=[int(r[k])for k in 'pool gap policy stage clock change'.split()]
                m[(mode,s,float(r['requests_s']),*idx)]=np.array([float(r[k])for k in ['gain','SE','baseline','fusions','fresh']])
    out=[]
    for route1,route2 in product(['ordinary','rotate'],repeat=2):
        for r,k,g,p,t,q in product((.1,.3,1.,3.,10.),(8,24,64),(2,10,30,120),range(4),range(2),range(2)):
            labels=[route1,route2,r,k,g,p,t,q];facts=[]
            for n in ('','16'):
                def v(mode,c):
                    return np.array([[m[mode+n,s,r,k,g,p,h,2*t+c,q] for h in range(3)] for s in cols]).transpose(2,0,1)
                a,b,i,fi,ni=v(route1,1)
                c,d,e,fe,ne=v(route2,0)
                A=a-b*3; C=c+d*3
                include=A[:,2].min()>=.02 and min(fi.min(),fe.min())>.98 and e.min()>.10
                facts.extend([int(include),int(include and C.max()<=.005),int(include and C.max()<=0),A[:,2].min(),C.max(),e.min(),ne[:,2].mean(),ni[:,2].mean()])
            out.append([*labels,*facts])
    agg=[];wins=[]
    for x,y in product(['ordinary','rotate'],repeat=2):
        v=[u for u in out if u[:2]==[x,y]]
        a=np.array([u[8:] for u in v])
        agg.append([x,y,len(v),*(a[:,:3].sum(0).astype(int)),*(a[:,8:11].sum(0).astype(int)),int((a[:,1]*a[:,9]).sum()),int((a[:,2]*a[:,10]).sum())])
        wins.extend([u for u in v if u[9]or u[17]])
    write('reserve_rotation','I E n base4 pass4 strict4 base16 pass16 strict16 passBoth strictBoth',agg)
    write('reserve_escape','I E rate slots gap policy clock action base4 pass4 strict4 I4 E4 minE4 freshE4 freshI4 base16 pass16 strict16 I16 E16 minE16 freshE16 freshI16',wins)
if __name__=='__main__':run(Path(sys.argv[1]))
