import csv,itertools,math
from collections import defaultdict
import sys
P=sys.argv[1]
d=defaultdict(dict)
for r in csv.DictReader(open(P),delimiter='\t'):
    if r['adjust']=='joint': d[(r['group'],r['gsm'])][r['gene']]=float(r['CPM'])
print({k:v for k,v in list(d.items())[:1]})
g=defaultdict(list)
for (grp,gsm),v in d.items(): g[grp].append(v['w']/v['bg'])
print({k:len(v) for k,v in g.items()})
m=lambda a:sum(a)/len(a)
obs=m(g['G3'])/m(g['G2']); print('G3/G2',round(obs,4))
s=g['G3']+g['G2']; n=0;tot=0
for t in itertools.combinations(range(6),3):
    a=[s[i] for i in t]; b=[s[i] for i in range(6) if i not in t]
    tot+=1; n+= abs(math.log2(m(a)/m(b)))>=abs(math.log2(obs))-1e-12
print('perm',n,tot,n/tot)
