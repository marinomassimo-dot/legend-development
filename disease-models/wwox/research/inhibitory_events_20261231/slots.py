"""One-to-one matching of a scheduled omission to a repeat on a different run of the same image.
No spike information used. Eligibility defined on the active sequence and applied to replay.
"""
from acquire import *
from collections import defaultdict
def pairs(z,history=2,dist=None):
 a=z['active']; k=int(a.sum());n=z['names'];om=z['omitted'];t=z['start_time'];f=z['flashes_since_change'];c=z['is_change']
 assert 2*k==len(a) and a[:k].all() and not a[k:].any()
 assert all(np.array_equal(x[:k],x[k:]) for x in (n,om,c,f))
 assert np.array_equal(n=='omitted',om==1)
 assert np.all(np.diff(t)>0)
 pools=defaultdict(list);cases=[]
 for i in range(history,k-1):
    if any(n[j]!=n[i-1] for j in [*range(i-history,i),i+1]) or n[i-1]=='omitted':continue
    if n[i] not in ('omitted',n[i-1]):continue
    if any(not .69 <= h <=.81 for j in [i,i+k]for h in np.diff(t[j-history:j+2])):continue
    key=(n[i-1],int(f[i-1]))
    if om[i]==1:cases.append((i,key))
    else:pools[key].append(i)
 matched=[]
 for i,key in cases:
    p=pools[key]
    if not p:continue
    j=min(p,key=lambda j:(abs(j-i),j))
    if dist and abs(j-i)>dist:continue
    assert j!=i and abs(j-i)>1
    p.remove(j)
    matched.append((i,j))
 assert len(set(q for pair in matched for q in pair))==2*len(matched)
 return k,np.array(matched,dtype=int).reshape(-1,2),len(cases)
def stats(row,z):
 k,p,m=pairs(z);t=z['start_time'];x=p[:,0];y=p[:,1];o=z['omitted'][:k].sum()
 return dict(file=row['file'],mouse=row['mouse'],first=row['first'],slots=k,omitted=int(o),eligible=m,matched=len(p),median_sec=round(float(np.median(np.abs(t[x]-t[y]))),2),within60=int((np.abs(t[x]-t[y])<60).sum()),closer_history=len(pairs(z,history=3)[1]),bytes=int(z['size']))
def dump(path,rows):
 with open(path,'w')as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
if __name__=='__main__':
 a=[]
 for r in roster():
    f=root/(r['file']+'.npz')
    if f.exists():
        try:
            with np.load(f) as z:a.append(stats(r,z))
        except Exception as e:print(r['file'],type(e).__name__);raise
 dump(sys.argv[1],a);print(a[0],len(a))
