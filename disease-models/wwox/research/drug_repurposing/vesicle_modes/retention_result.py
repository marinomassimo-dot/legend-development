"""Recheck the five hypotheses under partial preservation of the clock after retrieval."""
from tools_vt import *
import numpy as np
def run(root):
    labs=sorted(root.glob('*_32768.tsv'))
    assert len(labs)==4
    dat={};audit=[]
    for i,f in enumerate(labs):
        n=0
        for r in tsv(f):
            v=tuple(float(r[k])for k in 'pool requests_s gap policy stage clock change'.split())
            dat[(i,*v)]=[float(r[k])for k in 'fusions baseline gain SE fresh'.split()];n+=1
        audit.append([f.name,n,sha(f)])
    write('retention_audit','file n digest',audit)
    cases=[r for r in tsv('window_cases.tsv') if r['rule']=='separate' and r['bouts']=='16' and r['pass']=='1' and float(r['bonus'])==0]
    assert len(cases)==5
    out=[];summary=[]
    for j,fraction in enumerate((0,.01,.05,.1,.25,.5,1.)):
        for r in cases:
            pool,rate,gap,c=map(float,[r[k]for k in ('pool','rate','gap','clock')])
            assert r['policy']=='0'
            z=np.array([[[[dat[i,pool,rate,gap,2*j+(1-k),h,c+k,a]for h in range(34)]for i in range(4)]for a in [2,3]]for k in range(2)])
            I=(z[1,...,2]-3*z[1,...,3]).min((0,1))
            E=(z[0,...,2]+3*z[0,...,3]).max((0,1))
            for last,index in [(8,32),(32,33)]:
                guard=min(z[...,:last,0].min(),z[...,index,0].min())>=.98 and min(z[...,:last,1].min(),z[...,index,1].min())>=.10
                emax=E[:last].max();ilow=min(I[last-2],I[last-1],I[index])
                out.append([fraction,pool,rate,gap,c,last//2,int(guard),ilow,emax,E[index],int(guard and ilow>=.02),int(guard and emax<=0),int(guard and ilow>=.02 and emax<=0),int(np.argmax(E[:last])),int(guard and ilow>=.02 and emax<=.005)])
        for last in [4,16]:
            x=np.array([v[6:] for v in out if v[0]==fraction and v[5]==last])
            assert len(x)==5
            summary.append([fraction,last,len(x),*x[:,[0,4,5,6,8]].sum(0),x[:,1].min(),x[:,2].max(),x[:,3].max()])
    write('retention_cases','preserve pool rate gap clock bouts eligible lowI highE wholeE gain safe pass worstBin tolerant',out)
    write('retention_summary','preserve bouts n eligible gain safe pass tolerant minI maxE maxWholeE',summary)
if __name__=='__main__':run(Path(sys.argv[1]))
