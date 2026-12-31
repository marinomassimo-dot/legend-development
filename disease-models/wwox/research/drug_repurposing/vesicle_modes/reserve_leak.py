"""Partial contamination of E rotation by ordinary terminals, independent of I. Leave timing untouched."""
from tools_vt import *
import numpy as np
from collections import defaultdict
from observed import cols
def run(path):
    out=[]
    base={}
    for n in (4,16):
        for s in cols:
            f=path/'rates'/f'{s}_32768.tsv' if n==4 else path/'rotate'/f'ordinary16_{s}_8192.tsv'
            for v in tsv(f):
                if int(v['clock'])%2:continue
                k=(n,s,v['requests_s'],v['pool'],v['gap'],v['policy'],str(int(v['clock'])//2),v['change'])
                base[k]=max(base.get(k,0.),float(v['gain'])+3*float(v['SE']))
    for v in tsv('reserve_escape.tsv'):
        for n in (4,16):
            if v['pass'+str(n)]!='1':continue
            i=[v[g]for g in ['rate','slots','gap','policy','clock','action']]
            f=max(base[n,s,*i]for s in cols)
            assert f>0 and float(v['E'+str(n)])==0
            reserve=int(float(i[1])//int(20*float(i[0])))
            assert reserve>=n
            out.append([n,*i,reserve+1,f,min(1,.005/f),v['I'+str(n)],v['E'+str(20-n)]])
    write('reserve_leak','n rate slots gap policy clock action reuse_bout normalE ceiling I otherE',out)
    for n in (4,16):
        y=np.array([v[7:] for v in out if v[0]==n],float)
        print(n,len(y),np.quantile(y[:,2],[0,.5,1]),(y[:,2]>=.10).sum(),np.unique(y[:,0],return_counts=True),np.quantile(y[:,4],[0,.5,1]))
if __name__=='__main__':run(Path(sys.argv[1]))
