"""Standardize the skip definition while keeping the observed inclusion numerator fixed and vice versa."""
import csv
from compare_guides import writer,np
w=writer('swap','screen inclusion skip wt_n ko_n wt_s ko_s diff_pp')
for r in csv.DictReader(open('hs_counts.tsv'),delimiter='\t'):
    if not r['event'].startswith('ATP6V0A1:17:425'):continue
    a,b=[np.array(list(map(int,r[k].split(',')))) for k in ('include','skip')]
    group='organoid_'+r['source']
    v={'center':a}
    for l in ['Cleft','Cright']:
        data=[i for i in csv.DictReader(open('a1_inputs.tsv'),delimiter='\t') if i['source']==group and i['contrast']==l]
        assert [x['library'] for x in data]==r['arm'].split()
        v[l]=np.array([int(x['first']) for x in data])
        skip=np.array([int(x['second']) for x in data])
        if l=='Cleft':both=skip
        else:assert np.array_equal(both,skip)
    for name,p in v.items():
        for label,s in [('center',b),('wide',both)]:
            f=p/(p+s)
            w([r['source'],name,label,sum(p[:2]),sum(p[2:]),sum(s[:2]),sum(s[2:]),round((f[2:].mean()-f[:2].mean())*100,4)])
