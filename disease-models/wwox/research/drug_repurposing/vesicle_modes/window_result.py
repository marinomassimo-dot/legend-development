"""Fresh simulation draws, hold fixed the two endpoint weights selected in VM105–106."""
from tools_vt import *
import numpy as np
from itertools import product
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
    write('window_audit','file n digest',audit)
    out=[]
    for r in tsv('state_grid.tsv'):
        if (r['action'],r['window'],r['limit'],r['extremes'])!=('23','course','0','1'):continue
        pool,rate,gap,policy,c=map(float,[r[k]for k in ('pool','rate','gap','policy','clock')])
        y=np.array([[[[[[dat[i,pool,rate,gap,j,h,b,a]for h in range(34)]for i in range(4)]for a in [2,3]]for j in (policy,policy+1)]for b in (c,c+1)]])
        y=y[0]
        for rule in ('fixed','separate'):
            frac=np.array([float(r['maxE'])/100,float(r['minI'])/100])if rule=='fixed'else np.array([0.,1.])
            z=frac[:,None,None,None,None]*y[:,0]+(1-frac[:,None,None,None,None])*y[:,1]
            I=(z[1,...,2]-3*z[1,...,3]).min((0,1))
            E=(z[0,...,2]+3*z[0,...,3]).max((0,1))
            for last,index in [(8,32),(32,33)]:
                guard=min(z[...,:last,0].min(),z[...,index,0].min())>=.98 and min(z[...,:last,1].min(),z[...,index,1].min())>=.10
                for extra in [0,.001]:
                    # Upper contribution for a constant additive preloaded gain.
                    peak=(z[0,...,2]+extra*z[0,...,4]+3*(z[0,...,3]+extra/np.sqrt(32768))).max((0,1))
                    emax=peak[:last].max();ilow=min(I[last-2],I[last-1],I[index])
                    out.append([pool,rate,gap,policy,c,rule,last//2,extra,int(guard),ilow,emax,E[index],int(guard and ilow>=.02),int(guard and emax<=0),int(guard and ilow>=.02 and emax<=0),int(np.argmax(peak[:last])),int(guard and ilow>=.02 and emax<=.005)])
    write('window_cases','pool rate gap policy clock rule bouts bonus eligible lowI highE baseWholeE gain safe pass worstBin tolerant',out)
    rows=[]
    for r,t,b in product(['fixed','separate'],[4,16],[0,.001]):
        a=np.array([k[8:]for k in out if k[5:8]==[r,t,b]])
        rows.append([r,t,b,len(a),*a[:,[0,4,5,6,8]].sum(0),np.median(a[:,1]),np.median(a[:,2]),a[:,2].max()])
    write('window_summary','rule bouts bonus n eligible gain safe pass tolerant medianI medianE maxE',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
