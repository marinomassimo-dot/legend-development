"""One vote per physical site and per gene, sensitivity to matching and label reallocation."""
from short_compare import H,csv,sys,np,itertools,writer,metric
def check(prefix):
    T=collections.defaultdict(dict)
    for row in csv.DictReader(open(prefix+'_counts.tsv'),delimiter='\t'):
        a=np.array([list(map(float,row[c].split(','))) for c in ('include','skip')])
        ids=row['arm'].split()
        T[row['source']][row['event']]=a
        test[row['source']]=np.array(['KO' in t for t in ids])
    for s,A in T.items():
        k=test[s]
        X=next(e for e in A if e.startswith('ATP6V0A1:') and ':N' not in e)
        z=A[X]
        t=z.sum(0)
        obs=metric(z,k)
        pool=[]
        for i in itertools.combinations(range(len(k)),int((~k).sum())):
            j=~np.isin(range(len(k)),i)
            pool.append(metric(z,j))
        perm([s,min(t),round(obs*100,4),len(pool),sum(v<=obs+1e-10 for v in pool),round(min(pool)*100,4),round(max(pool)*100,4)])
        for floor in ([1,.25,5] if prefix.startswith('mm') else [30,15,50]):
            if min(t)<floor:continue
            u0=z[0]/t
            D=np.exp(np.log(t).mean())
            # one per gene, maximizing minimum coverage before estimating its direction
            events=[e for e in A if not e.startswith('ATP6V0A1:') and A[e].sum(0).min()>=floor]
            B=sorted(events,key=lambda e:(-A[e].sum(0).min(),e))
            for tag in ['any','external','near','pooled','loose']:
                singles={}
                for e in B:
                    u=A[e].sum(0)
                    d=np.exp(np.log(u).mean())
                    U=A[e][0]/u
                    if tag=='external' and H[e]['s2_from_mm9']=='-':continue
                    if tag=='near' and (not .5<=d/D<=2 or abs(U[~k].mean()-u0[~k].mean())>.15):continue
                    if tag=='pooled' and (not .5<=d/D<=2 or abs(U.mean()-u0.mean())>.15):continue
                    if tag=='loose' and (not 1/3<=d/D<=3 or abs(U[~k].mean()-u0[~k].mean())>.25):continue
                    singles.setdefault(e.split(':')[0],metric(A[e],k))
                v=np.array(list(singles.values()))
                out([s,floor,tag,len(v),round(obs*100,3),round(np.median(v)*100,3) if len(v) else 'NA',sum(v<0),sum(v<=obs),','.join(singles) if len(singles)<22 else '-'])
import collections
test={}
for p in sys.argv[1:]:
    perm=writer(p+'_order','source minimum_support diff_pp allocations as_low min_diff_pp max_diff_pp')
    out=writer(p+'_calipers','source floor reference unique_genes diff_pp median_pp lower as_low genes')
    check(p)
