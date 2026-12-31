"""Conservative first-use upper margin under the five remaining idealized exceptions."""
from tools_vt import *
import numpy as np
def main(root):
    d={}
    for f in root.glob('*_32768.tsv'):
        for r in tsv(f):
            v=tuple(float(r[k])for k in 'pool requests_s gap policy stage clock change'.split())
            d[(r['series'],*v)]=[float(r[k])for k in ['gain','SE','fresh','n']]
    rows=[];obs=[]
    for r in tsv('switch_profiles.tsv'):
        if r['start']=='steady'and r['history']=='pre':obs.append([r['series'],1-float(r['stationary'])])
    assert len(obs)==4
    for r in tsv('window_cases.tsv'):
        if (r['rule'],r['bouts'],r['bonus'],r['pass'])!=('separate','16','0','1'):continue
        pool,rate,gap,policy,c=map(float,[r[k]for k in ['pool','rate','gap','policy','clock']])
        limits=[]
        for lab,off in obs:
            for a in [2,3]:
                for h in range(32):
                    m,se,k,n=d[lab,pool,rate,gap,policy+1,h,c,a]
                    assert m+3*se<=0
                    limits.append((-(m+3*se)/(k+3/np.sqrt(n)),lab,a,h,k,m,3*se))
        rows.append([pool,rate,gap,policy,c,*min(limits)])
    write('residual_limits','pool rate gap policy clock maxExtra series action bin fresh delta margin',rows)
    write('residual_scale','series inactive',obs)
if __name__=='__main__':main(Path(sys.argv[1]))
