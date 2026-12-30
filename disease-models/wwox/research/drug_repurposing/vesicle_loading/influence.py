from common import *
from panels import *
import collections
data=collections.defaultdict(dict)
for r in csv.DictReader(open('measurements.tsv'),delimiter='\t'):
    data[r['region'],r['library']][r['gene']]=float(r['value'])
rows=[]
for reg in ('Syn_C','Syn_H','Org','global_H','Nestin_H'):
    v=[(n,e) for (group,n),e in data.items() if group==reg]
    loss=np.array(['ko' in n.lower() for n,e in v])
    def fold(x):return float(np.exp(np.log(x[loss]).mean()-np.log(x[~loss]).mean()))
    for num,den in [('v1','v0'),('v1','sv'),('v0','sv'),('gly','sv'),('ox','sv'),('Slc32a1','sv')]:
        u=panels.get(num,num).split()
        d=panels[den].split()
        def stack(keys):return np.array([[e[k] for n,e in v] for k in keys])
        for drop in ['none','balanced']+(u if len(u)>1 else [])+d:
            a=stack([g for g in u if g!=drop]);b=stack([g for g in d if g!=drop])
            if min(a.min(),b.min())<=0 and drop=='balanced':continue
            def avg(x):return np.exp(np.mean(np.log(x),axis=0)) if drop=='balanced' else x.sum(0)
            rows.append([reg,num,den,drop,fold(avg(a)/avg(b))])
save('influence.tsv','site numerator denominator omit_or_mode fold',rows)
