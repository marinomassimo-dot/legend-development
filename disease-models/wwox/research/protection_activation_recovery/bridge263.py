"""Descriptive support checks for 262. Run after traces262.py on the frozen cache.
python3 PATH/bridge263.py TEMP OUT
"""
import sys
import numpy as np
from pathlib import Path
from collections import defaultdict, Counter
from match262 import labelled,qc,item,cross,resistance,summary,dump

def split(d,target):
    # Predict a current using one set of steps. Estimate response from strictly other sweeps.
    first=np.stack([item(d,i,'peak')for i in [80,120,160,200]])
    x=first[:,0]
    k=np.flatnonzero((x[:-1]<=target)&(x[1:]>target))
    if len(k)!=1 or np.any((x[:-1]>target)&(x[1:]<=target)):return None
    i=k[0];current=first[i,3]+40*(target-x[i])/(x[i+1]-x[i])
    if not 100<=current<=180:return None
    test=np.stack([item(d,i,'peak')for i in [100,140,180]])
    return np.array([np.interp(current,test[:,3],p)for p in test.T])

def observed(q):
    groups=defaultdict(list)
    for key,m,uid,n,md,rec in labelled(q):
        d=rec.get('trace')
        if qc(d)=='accepted':groups[key].append((m,d))
    return groups
def analyse(q,out):
    groups=observed(q)
    rng=np.random.default_rng(20261229263)
    totals=[];support=[];coverage=[];small=[]
    for key,cells in sorted(groups.items()):
        rcut=np.median([resistance(d)for m,d in cells])
        def med(k):return np.median([item(d,140,k)[0]for m,d in cells])
        ex,ab=med('peak'),med('absolute')
        sets=defaultdict(list)
        for m,d in cells:
            high=int(resistance(d)>rcut)
            p=item(d,140,'peak')
            a=cross(d,ex,'peak');b=cross(d,ab,'absolute');c=split(d,ex)
            if a is not None and b is not None:
                sets['both'].append((m,high,[p[1],a[1],b[1],p[1]-a[1],p[1]-b[1],b[1]-a[1],
                    a[2],b[2],a[3],b[3],a[2]-a[0],b[2]+b[0]]))
            if a is not None and c is not None:
                sets['disjoint'].append((m,high,[p[1],a[1],c[1],p[1]-a[1],p[1]-c[1],c[1]-a[1],
                    a[2],c[2],a[3],c[3],c[0]-ex,c[2]-c[0]]))
            for which,val in [('excursion',a),('absolute',b)]:
                if val is not None:
                    sets[which].append((m,high,[p[1],val[1],p[1]-val[1]]))
            base=np.array([v['pre']for v in d.values()])
            strong=item(d,200,'peak');weak=item(d,40,'peak')
            sets['all'].append((m,high,[p[1],p[2],p[0],strong[1],strong[2],
                item(d,20,'peak')[2]-strong[2],np.ptp(base)]))
            sets['within'].append((m,0,[weak[1],weak[2],weak[0],item(d,40,'fixed')[1]]))
            sets['within'].append((m,1,[p[1],p[2],p[0],item(d,140,'fixed')[1]]))
        for mode,rows in sorted(sets.items()):
            names={'all':'sag140 start140 excursion140 sag200 start200 drift20minus200 start_span',
                   'both':'current excursion alternate reduction alternate_reduction alternate_minus_excursion pre_exc pre_alt pA_exc pA_alt peak_exc excursion_alt',
                   'disjoint':'current excursion alternate reduction alternate_reduction alternate_minus_excursion pre_exc pre_alt pA_exc pA_alt axis_error peak_alt',
                   'within':'sag start excursion fixed',
                   'excursion':'current excursion reduction','absolute':'current absolute reduction'}[mode].split()
            arm=Counter(k for _,k,_ in rows)
            support.append([*key,mode,len(cells),rcut,ex,ab,arm[0],arm[1]])
            ans=summary(rows,rng)
            if not ans:continue
            n,res=ans
            for name,row in zip(names,res):
                t=small if mode=='within' else totals
                t.append([*key,mode,name,*n,*row])
        # These are proxies from 261, not measured joint genotype data.
        for group,v0,vmin in [('WT',-79.25,-99.826),('HT',-75.51,-104.162),('KO',-73.62,-102.226)]:
            for width in [2,4]:
                hit=[];mice=set()
                for m,d in cells:
                    p=item(d,200,'peak')
                    if abs(p[2]-v0)<=width and abs(p[2]-p[0]-vmin)<=width:
                        hit.append(p[1]);mice.add(m)
                coverage.append([*key,group,width,len(cells),len(hit),len(mice),
                    np.median(hit) if len(mice)>=5 else np.nan])
    dump(out/'same263.tsv','temp family layer comparison variable cells mice mouseLo mouseHi shared low high diff lo hi pair_only',totals)
    dump(out/'weak263.tsv','temp family layer comparison variable repeated_rows mice mouseLo mouseHi shared at40 at140 diff lo hi pair_only',small)
    dump(out/'reach263.tsv','temp family layer neighborhood halfwidth cells supported mice descriptive_median_sag',coverage)
    dump(out/'cross263.tsv','temp family layer comparison eligible cut_Mohm excursion_mV negative_trough_mV low high',support)
if __name__=='__main__':analyse(*map(Path,sys.argv[1:]))
