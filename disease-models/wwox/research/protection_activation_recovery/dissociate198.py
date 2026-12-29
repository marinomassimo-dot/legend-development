"""Deposited nerve-level comparisons in eLife.24241. No independence of panels.
python3 dissociate198.py CACHE OUTPUT. Execute after fetch198.py
"""
from reader198 import *
from itertools import combinations,permutations,product
from iso181 import write_table
import numpy as np
def save(out,k,header,rows):
    write_table(out/(k+'198.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def get(data,fig,col):
    return np.array([r[col]for i,r in sorted(data[fig].items())if i>=6 and col in r])
def extreme(a,b):
    v=np.r_[a,b]
    obs=abs(b.mean()-a.mean())
    mask=np.array(list(combinations(range(len(v)),len(a))))
    z=v[mask].sum(1)
    return int(np.sum(np.abs(z/len(a)-(sum(v)-z)/len(b))>=obs-1e-10)),len(z)
def interval(a,b):
    return np.array([np.delete(b,j).mean()-np.delete(a,i).mean()for i,j in product(range(len(a)),range(len(b)))])
def match(cap,atp,frac):
    assert len(cap)>=len(atp)==len(frac)
    z=[]
    for p in permutations(range(len(cap)),len(atp)):
        error=np.max(abs(atp/cap[list(p)]-frac))
        z.append((error,p))
    z.sort()
    return z[0][1],z[0][0],z[1][0]
def extract(d,out):
    data=dict(tables(d))
    sel={'glucose':('Fig4-C','Fig4-D','Fig4-F'),
         'replaced':('Fig5-A','Fig5-B','Fig5S1-B'),
         'inhibited':('Fig5-C','Fig5-D','Fig5-F')}
    record=[];obs={};means=[];comp=[];gaps=[]
    for scope,(cap,atp,q)in sel.items():
        for j,freq in enumerate((16,50,100)):
            for a,l in enumerate(['BCD','EFG','HIJ'][j]):
                key=data[cap][5][l]
                assert data[cap][4][['B','E','H'][j]]==str(freq)+' Hz'
                assert data[atp][5][l]==key
                x,y,r=[get(data,t,l)for t in (cap,atp,q)]
                assert np.all(x>0) and np.all(y>0)
                p,best,runner=match(x,y,r)
                tol=0.000502 if scope=='replaced' else 0.000002
                ok=(best<tol and runner>=tol)
                record.append([scope,freq,key,len(x),len(y),len(r),best,runner,int(ok),','.join(str(i+1)for i in p)if ok else 'NA'])
                sets=[x,y,r]
                if ok:
                    z=x[list(p)]
                    sets.extend([z,y-z])
                obs[scope,freq,a]=sets
                for unit,ww in zip(['CAP','ATP','ratio','linkedCAP','gap'],sets):
                    means.append([scope,freq,key,unit,len(ww),ww.mean(),np.std(ww,ddof=1)/np.sqrt(len(ww)),min(ww),max(ww)])
            for a in (1,2):
                k=data[cap][5][['BCD','EFG','HIJ'][j][a]]
                base=obs[scope,freq,0]
                alt=obs[scope,freq,a]
                for lab,x,y in zip(['CAP','ATP','ratio','linkedCAP','gap'],base,alt):
                    vals=interval(x,y)
                    comp.append([scope,freq,k,lab,y.mean()-x.mean(),min(vals),max(vals),*extreme(x,y)])
                spread=[]
                for x,y in product(combinations(base[0],len(base[1])),combinations(alt[0],len(alt[1]))):
                    spread.append((alt[1].mean()-np.mean(y))-(base[1].mean()-np.mean(x)))
                gaps.append([scope,freq,k,len(spread),min(spread),max(spread)])
    for a,b in [('glucose','replaced'),('glucose','inhibited')]:
        for f in (16,50,100):
            idx=int(b=='inhibited')
            for unit,(x,y) in enumerate(zip(obs[a,f,idx],obs[b,f,0])):
                assert np.allclose(x,y,atol=.000502 if unit==2 else .000002)
    save(out,'alignment','study freq level cap_n atp_n ratio_n best runner unique positions',record)
    save(out,'averages','study freq level measure n mean sem minimum maximum',means)
    save(out,'delta','study freq level measure change omit_pair_min omit_pair_max assignments_extreme permutations',comp)
    save(out,'missing','study freq level subsets min_change_gap max_change_gap',gaps)
if __name__=='__main__':extract(*map(Path,sys.argv[1:]))
