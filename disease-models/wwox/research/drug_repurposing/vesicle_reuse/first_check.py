"""One row per selected setting. Preserve counts and sensitivity to background referencing."""
import csv,statistics as st
from collections import Counter
from pathlib import Path
def read(p):
    with open(p) as f:return list(csv.DictReader(f,delimiter='\t'))
held=[r for r in read(Path(__file__).resolve().parent.parent/'vesicle_modes/reserve_leak.tsv') if r['n']=='4']
data=read('first.tsv')
assert len(data)==324 and len(held)==81
out=[]
for j,h in enumerate(held,1):
    part=[r for r in data if int(r['id'])==j]
    assert len({r['series'] for r in part})==4
    lo=min(float(r['delta'])-3*float(r['se']) for r in part)
    hi=max(float(r['delta'])+3*float(r['se']) for r in part)
    gain=st.mean(float(r['delta']) for r in part)
    added=st.mean(float(r['added_active']) for r in part)
    decline=st.mean(float(r['loss_fraction']) for r in part)
    out.append(dict(id=j,**h,age=part[0]['age'],low=lo,high=hi,mean=gain,added=added,decline=decline))
with open('first_check.tsv','w') as f:
    w=csv.DictWriter(f,fieldnames=out[0],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(out)
for key in ('all','5','11','13'):
    a=[r for r in out if key=='all' or r['reuse_bout']==key]
    print(key,len(a),sum(r['low']>.005 for r in a),sum(r['high']<=.005 for r in a),[(k,*(round(fn(float(r[k])for r in a),4)for fn in [min,st.median,max])) for k in ('age','mean','added','decline')])
print(len(set((x['age'],int(x['policy'])%2,x['clock'],x['action'])for x in out)))
