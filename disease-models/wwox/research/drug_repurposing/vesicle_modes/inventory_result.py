"""Reconcile endpoint accounting to the exercise. No conversion to energy units."""
from tools_vt import *
import numpy as np
from collections import defaultdict
def main(root,prior):
    key='pool requests_s gap policy clock change'.split()
    def k(r):return tuple(r[v] for v in key)
    checks=load('joint_benefit.tsv','pool rate gap policy clock action')
    rows=defaultdict(list);audit=[]
    for f in sorted(root.glob('*_32768.tsv')):
        comp={k(t):t for t in tsv(prior/f.name)if t['stage']=='3'}
        mx=np.zeros(4);n=0
        for r in tsv(f):
            v=k(r);t=comp[v]
            s=(*v[:4],str(int(v[4])-1),v[5])
            x=checks[s];flag=int(x['eligible']);won=int(x['gainI'])
            err=[abs(float(r[z])-float(t[b]))for z,b in zip(['baseline','gain','energy0','energy1'],['baseline','gain','base_time','new_time'])]
            mx=np.maximum(mx,err);n+=1
            if not flag:continue
            u=float(r['initial']);a=float(r['energy0']);b=float(r['energy1'])
            req=float(v[1])*80;out=float(r['baseline'])*req;out1=out+float(r['gain'])*req
            fresh=out-u;fresh1=out1-u
            new=fresh+float(r['final0']);new1=fresh1+float(r['final1'])
            assert min(a,b,new,new1)>0 and min(fresh,fresh1)>-1e-8
            for metric,i,j in [('all',out,out1),('reuse',fresh,fresh1),('net',new,new1)]:
                if i<=1e-8 or j<=1e-8:continue
                threshold=(b/a-j/i)/(j/i-1) if j/i>1+1e-8 else np.nan
                rows[(*s,won,metric)].append([i,j,a/i,b/j,(b/j)/(a/i)-1,j/i-1,threshold,u/out])
        assert n==1920 and np.all(mx<[1e-8,1e-8,1e-5,1e-5]),mx
        audit.append([f.name,n,*mx,sha(f)])
    write('inventory_audit','file n base gain time0 time1 sha256',audit)
    cases=[];agg=defaultdict(list)
    for k0,vals in sorted(rows.items()):
        x=np.array(vals);m=x.mean(0)
        if len(vals)!=4:continue
        hi=x[:,4].min()>0;lo=x[:,4].max()<0;better=x[:,5].min()>0
        c=x[:,6].max() if np.isfinite(x[:,6]).all() else None
        cases.append([*k0,*m[:6],m[7],int(hi),int(lo),int(better),c])
        for z in ['all',*(['lateGain']if k0[6]else [])]:
            agg[(k0[5],k0[7],z)].append([hi,lo,better,c,m[4],m[5],m[7]])
    write('inventory_cases','pool rate gap start clock action gainI metric baseline changed onPer0 onPer1 penalty change initialShare worse better gain overhead',cases)
    summary=[]
    for key,vals in sorted(agg.items()):
        x=np.array(vals,float)
        c=x[np.isfinite(x[:,3]),3];q=np.quantile(c,[.25,.5,.75]) if len(c)else [None]*3
        summary.append([*key,len(x),*x[:,:3].sum(0),*np.median(x[:,4:],axis=0),len(c),*q,*[sum(c<b)for b in (0,1,3,10)]])
    write('inventory_table','action metric subset n worse better gain medianPenalty medianChange initialShare defined q25 q50 q75 zero one three ten',summary)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
