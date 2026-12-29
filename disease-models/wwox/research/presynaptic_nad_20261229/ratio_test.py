"""Paired grid comparisons. First execute the parsing script with the same input directory."""
import runpy
from pathlib import Path
from statistics import median
data=runpy.run_path(str(Path(__file__).with_name('pc6.py')))
M,emit=data['M'],data['emit']
out=[];raw=[]
for lo,hi in [(15,360),(43,360),(8,612)]:
    steps=[x for x in sorted(M) if lo<=x<=hi]
    for dn,dm in [(1,-1),(1,0),(2,1),(3,1),(3,2)]:
        pairs=[]
        for i,m in enumerate(steps):
            if not 0<=i+dm<len(steps):continue
            u=steps[i+dm]
            for j,n in enumerate(steps[:-dn]):
                v=steps[j+dn]
                assert u/v<m/n
                a,b=M[m][n],M[u][v]
                r=b/a
                a0,b0=a-M[m][0],b-M[u][0]
                pairs.append((r,b0-a0,b0-1.10*a0))
                if (lo,hi)==(15,360):raw.append((dn,dm,m,n,u,v,m/n,u/v,a,b,r,a0,b0,max(0,1-1/r)))
        higher=[1-1/r for r,_,_ in pairs if r>1]
        out.append((lo,hi,dn,dm,len(pairs),len(higher),sum(x>0 for _,x,_ in pairs),
                    sum(r>1.10 and y>0 for r,_,y in pairs),median(higher)if higher else 'NA'))
emit('ratio_test','min max NAD_steps NMN_steps lower_ratio raw_rises adjusted_rises both_rise_gt10pct min_brake_median_risers',out)
emit('ratio_pairs','NAD_steps NMN_steps NMN1 NAD1 NMN2 NAD2 ratio1 ratio2 raw1 raw2 fold net1 net2 min_brake',raw)
