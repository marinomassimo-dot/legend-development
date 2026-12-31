"""Look for exceptions in overlapping label pairs, no pseudoreplicated significance."""
from age import load,measure
from ordinals import get,save
from isoanchors import summary
import itertools as it
import sys,math
from pathlib import Path
genes='GABBR2 GABBR1 ADORA1 WWOX SLC12A5 SLC12A2 GRIN2A GRIN2B SYN1 SYT1 SYP SNAP25'.split()
A='GABBR2/GABBR1';B='GRIN2A/GRIN2B';C='SLC12A5/SLC12A2'
def run(d,iso,bulk):
    raw=load(d,iso);src=get(bulk)
    ctrl=[]
    for i in range(6):
        x={k:src[k][i]for k in genes}
        x['total']=sum(v[i]for v in src.values()if v is not None)
        ctrl.append(measure(x))
    v={k:summary([r[k]for r in ctrl])for k in ctrl[0]}
    save('age_context.tsv','target C K fold omin omax higher_of8',[[k,*w]for k,w in v.items()])
    match=[]
    for u,level in enumerate(('line','composite')):
        for w in ('all','bracket','near','step'):
            possible=[]
            for a,b in it.combinations(sorted(raw,key=lambda r:r[2]),2):
                if a[u]!=b[u] or b[2]<=a[2]or a[2]<50:continue
                if w=='bracket' and not a[2]<105<b[2]:continue
                if w=='near' and not 70<=a[2]<105<b[2]<=163:continue
                if w=='step' and not b[2]-a[2]<=90:continue
                possible.append((a,b))
            for direction in ('older','younger'):
                for dep in ['ADORA1','ADORA1/SYP','ADORA1/SNAP25']:
                    rr=[]
                    for x,y in possible:
                        a,b=(x,y)if direction=='older'else(y,x)
                        if not all(z[3][k]for k in (A,B,C,dep) for z in [a,b]):continue
                        i,j,k,h=[b[3][t]/a[3][t]for t in [A,B,C,dep]]
                        rr.append((x[u],x[0],i>1,i>=2,min(i,j,k)>1,h<1,h<=v[dep][2]))
                    hit=[z for z in rr if z[4]]
                    both=[z for z in hit if z[5]]
                    strict=[z for z in both if z[3] and z[6]]
                    match.append([level,w,direction,dep,len(possible),len(rr),len(set(z[0]for z in rr)),sum(z[2]for z in rr),sum(z[3]for z in rr),len(hit),len(both),len(set(z[0]for z in both)),len(set(z[1]for z in both)),sum(z[3]for z in both),len(strict),len(set(z[1]for z in strict))])
    save('age_exceptions.tsv','unit window direction ref possible valid groups B2up B2double all3 all3_down label_support line_support all3_down_double all3_scale line_scale',match)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
