import gzip,csv,re,math,statistics as st
from collections import defaultdict
from math import comb
import sys
D=sys.argv[1].rstrip('/')+'/'
M=defaultdict(list)
for r in csv.reader(gzip.open(D+'GSE163256_series_matrix.txt.gz','rt'),delimiter='\t'):
    if r: M[r[0]].append(r[1:])
title=dict(zip(M['!Sample_description'][0],M['!Sample_title'][0]))
print('example title',list(title.values())[0][:100])
with gzip.open(D+'GSE163256_monos_counts.csv.gz','rt',encoding='utf-8-sig') as f:
    rd=csv.reader(f); names=next(rd)[1:]; tot=[0.0]*len(names); w=None
    for row in rd:
        c=[float(x) for x in row[1:]]
        tot=[a+b for a,b in zip(tot,c)]
        if row[0]=='WWOX': w=c
print('cols',len(names),'unique desc',len(set(names)&set(title)))
x=defaultdict(lambda:[0.0,0.0])
for n,y,t in zip(names,w,tot):
    ti=title[n]
    m=re.search(r'from (blood|hematoma) of ICH patient number (\d+) on day (\d+)',ti)
    if not m: continue
    z=x[(m.group(2),int(m.group(3)),m.group(1))]; z[0]+=y; z[1]+=t
print('samples',len(x),'persons',len({k[0] for k in x}))
def cpm(k): return x[k][0]/x[k][1]*1e6+0.5
ds=[];loc=[];bl=[];same=[]
for p in sorted({k[0] for k in x}):
    days=[d for d in range(1,8) if (p,d,'hematoma') in x and (p,d,'blood') in x]
    if len(days)>1:
        a,b=days[0],days[-1]
        L=math.log2(cpm((p,b,'hematoma'))/cpm((p,a,'hematoma'))); B=math.log2(cpm((p,b,'blood'))/cpm((p,a,'blood')))
        ds.append(L-B); loc.append(L); bl.append(B)
def sign(v):
    n=len(v);k=sum(t>0 for t in v);kk=min(k,n-k)
    return k,n,min(1,2*sum(comb(n,i) for i in range(kk+1))/2**n)
print('local-blood',sign(ds),'median',round(st.median(ds),4))
print('local',sign(loc),'factor',round(2**st.median(loc),2),'blood',sign(bl),'factor',round(2**st.median(bl),2))
