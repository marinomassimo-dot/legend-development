"""No external scaling. B2/A1 = B2/B1 x B1/A1. The three are algebraically dependent."""
from pathlib import Path
from age import load
from ordinals import get,save
from isoanchors import values,ratios,summary,group
from choices import rows
import math,sys,statistics as st,itertools
def run(d,iso,bulk):
    raw=load(d,iso)
    names=['GABBR2','GABBR1','ADORA1']
    h=get(bulk)
    base=[];j=[];tab=[];bounds=[]
    for rule in ('counts','exact','Q20'):
        if rule=='counts':x=h
        else:
            x=values(rule)
            x['ADORA1']=group(x,['ADORA1:common'+str(i)for i in [1,2,3]])
        for i,k in ((0,2),(0,1),(1,2)):
            y,z=names[i],names[k]
            s=summary(ratios(x[y],x[z]))
            base.append([rule,y,z,*s])
            if rule=='counts':j.append(s[2])
    assert abs(j[0]-j[1]*j[2])<1e-8
    for level in ('line','composite'):
        ix=int(level=='composite')
        for mode in ('all','bracket','near','step'):
            v=[]
            for a,b in itertools.combinations(sorted(raw,key=lambda v:v[2]),2):
                if a[ix]!=b[ix]or a[2]<50 or b[2]<=a[2]:continue
                if mode=='bracket' and not a[2]<105<b[2]:continue
                if mode=='near' and not 70<=a[2]<105<b[2]<=163:continue
                if mode=='step' and not b[2]-a[2]<=90:continue
                def scale(n):return b[3][n]/a[3][n]
                p,q,r=[scale(g)for g in names];total=p/r;first=p/q;second=q/r
                clocks=min(scale(k)for k in ('SLC12A5/SLC12A2','GRIN2A/GRIN2B'))>1
                v.append([a[ix],a[0],total,first,second,clocks])
            for category in ('all','both_clocks','both_clocks_B2'):
                w=[r for r in v if category=='all' or (r[5]and(category=='both_clocks'or r[3]>1))]
                high=[r for r in w if r[2]>=j[0]]
                both=[r for r in w if r[3]>=j[1]and r[4]>=j[2]]
                tab.append([level,mode,category,len(w),len({r[0]for r in w}),sum(r[2]>1 for r in w),len(high),len({r[1]for r in high}),len(both),len({r[1]for r in both}),max((r[2]for r in w),default='NA')])
        ids=sorted({v[ix]for v in raw})
        for i,k in ((0,2),(0,1),(1,2)):
            a,b=names[i],names[k]
            diff=[]
            for u in ids:
                def binmed(lo,hi):
                    w=[v[3][a]/v[3][b]for v in raw if v[ix]==u and lo<=v[2]<=hi and v[3][a] and v[3][b]]
                    return st.median(w)if w else None
                early=binmed(50,100);nxt=binmed(140,300)
                if early and nxt:diff.append(nxt/early)
            bounds.append([level,a,b,len(diff),st.geometric_mean(diff),min(diff),max(diff),sum(r>1 for r in diff)])
    save('age_balance.tsv','unit numerator denominator n GM min max higher',bounds)
    save('age_split.tsv','rule numerator denominator C K fold omin omax higher_of8',base)
    save('age_max.tsv','unit period gate n labels higher ge_total total_lines ge_both both_lines maximum',tab)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
