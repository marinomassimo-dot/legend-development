from pathlib import Path
import sys
import numpy as np,csv,gzip,itertools
p=Path(__file__).parent
with gzip.open(next((Path(sys.argv[1])/'geo/GSE156243').glob('*count_table.txt.gz')),'rt') as f:
 rd=csv.reader(f,delimiter='\t');names=next(rd)[1:];rows=list(rd)
x=np.array([r[1:] for r in rows],float);x*=1e6/x.sum(0)
genes=[r[0] for r in rows];ctrl=[i for i,n in enumerate(names) if n.startswith('cwt')]
assert len(ctrl)==2 and len(names)==6
sets={'B2':['SLC52A2','RFK','FLAD1'],'PPP':['G6PD','PGD'],'GPX1':['GPX1'],'GSR':['GSR'],'GSS':['GSS']}
avoid={genes.index(g) for gg in sets.values() for g in gg}
rng=np.random.default_rng(42)
def contrast(c):
 k=[j for j in range(6) if j not in c]
 with np.errstate(divide='ignore',invalid='ignore'):
  return np.log2(x[:,k]).mean(1)-np.log2(x[:,c]).mean(1)
d=contrast(ctrl);baseline=x[:,ctrl].mean(1)
alt=np.stack([contrast(c) for c in itertools.combinations(range(6),2)])
with open(p/'matched.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow('module denominator observed matched_median fraction_matched_le observed_rank_ascending_of_15_labelings peer_counts'.split())
 for label,gg in sets.items():
  for relative in ([False,True] if label in ['PPP','B2'] else [False]):
   parts=gg+(['GSR'] if relative else [])
   ix=[genes.index(g) for g in parts];ns=[]
   weight=np.array([1/len(gg)]*len(gg)+([-1] if relative else []))
   draw=np.zeros(20000)
   for i,z in zip(ix,weight):
    matches=np.flatnonzero((abs(baseline/baseline[i]-1)<=.20)&(x.min(1)>0)&(~np.isin(np.arange(len(x)),list(avoid))))
    ns.append(len(matches));draw+=z*d[rng.choice(matches,len(draw))]
   target=d[ix] @ weight
   w.writerow([label,'GSR' if relative else 'none',round(2**target,4),round(2**np.median(draw),4),np.mean(draw<=target),int(np.sum((alt[:,ix] @ weight)<target-1e-8))+1,','.join(map(str,ns))])
