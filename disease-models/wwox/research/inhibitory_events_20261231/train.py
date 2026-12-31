"""Use every conditioning pulse on the original raw support. Post hoc sensitivity."""
from pathlib import Path
import numpy as np
from collections import defaultdict
import sys,os
from choices import rows
from ordinals import save
def run(out):
    table=list(rows(out/'voltage.tsv'));u={};head='voltage baseline peak command slope'.split()
    for e in sorted(set(x['exp']for x in table)):
        with np.load(Path(os.environ['A'])/'quiet'/(e+'.npz'))as q:
            for x in table:
                if x['exp']!=e:continue
                k=x['A'],x['rec'];v=q['_'.join(k)].astype(float);f=int(float(x['hz'])/1000)
                def win(i,a,b):return v[:,i,(110+a)*f:(110+b)*f]
                y=1000*win(1,-10,-2).mean(1)
                z=y-1000*win(1,3,10).mean(1)
                assert abs(z[8]-float(x['probe_response_0']))<.002
                assert not np.ptp(win(3,-10,16),axis=1).max()
                u[k]=np.stack([z,y,win(0,-1,2).max(1),np.ptp(win(2,-3,3),axis=1),np.diff(win(0,-1,2),axis=1).max(1)*f])
    obs=[]
    for x in rows(out/'voltage_pairs.tsv'):
        if x['cap']!='60':continue
        obs.append(('paired',x,u[x['pair'],x['long']]-u[x['pair'],x['short']]))
    for x in rows(out/'clock_details.tsv'):
        a,b=[float(x[k])for k in ('earlier_s','later_s')]
        if max(a,b)>60 or x['gap']!='250':continue
        v,l,r=[u[x['pair'],x[k]] for k in ('middle','left','right')]
        diff=(v-(b*l+a*r)/(a+b))*(1 if x['center']=='1000' else -1)
        assert abs(diff[0,8]-float(x['probe_response_0']))<.003
        obs.append(('center'+x['center'],x,diff))
    stats=[];sl=[];detail=[]
    for tag in ['paired','center1000','center250']:
        for c in ('in','ex'):
            for test in ('all','same_command','peak2'):
                g=defaultdict(list)
                for name,x,diff in obs:
                    if tag!=name or c!=x['cls']:continue
                    if test=='same_command'and max(abs(diff[3]))>.1:continue
                    if test=='peak2'and max(abs(diff[2]))>2:continue
                    g[x['slice'],x['target'],x['pair']].append(diff)
                cell=defaultdict(list);s=defaultdict(list)
                for key,w in g.items():cell[key[:2]].append(np.mean(w,0))
                for key,w in cell.items():s[key[0]].append(np.mean(w,0))
                if not s:continue
                mat=np.array([np.mean(w,0)for w in s.values()])
                for j,label in enumerate(head):
                    if j and test!='all':continue
                    a=mat[:,j];p=a[:,8];train=a[:,:8];base=train.mean(1)
                    if j==0:
                        for k,d in zip(s,a):sl.append([tag,c,test,k,*d,d[8]-d[:8].mean(),d[8]-max(d[:8])])
                    md=np.median(a,axis=0)
                    for k,v in enumerate(md):detail.append([tag,c,test,label,k+1,v,np.sum(a[:,k]>0)])
                    stats.append([tag,c,test,label,sum(len(w)for w in g.values()),len(p),np.median(p),np.median(base),np.median(p-base),sum(p>base),min(md[:8]),max(md[:8]),sum(p>train.max(1)),min(np.median(p[:,None]-train,axis=0)),min(np.sum(p[:,None]>train,axis=0))])
    save(out/'train.tsv','design cls sub measure pairs slices probe prior adjusted positive low high above_all min_adjusted min_positive',stats)
    save(out/'train_slices.tsv','design cls sub slice p1 p2 p3 p4 p5 p6 p7 p8 p9 adjusted envelope',sl)
    save(out/'train_profile.tsv','design cls sub measure pulse median positive',detail)
if __name__=='__main__':run(Path(sys.argv[1]))
