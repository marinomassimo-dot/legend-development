"""Blocked, mouse-level robustness in GSE306031. Profile calls differ from Seurat labels."""
from cross import *
from itertools import combinations,product
import gzip
temp,E=map(Path,sys.argv[1:3])
with gzip.open(E/'GSE306031_cell_metadata.csv.gz','rt') as f:meta=list(csv.DictReader(f))
qc=np.array([float(i['percent.mt'])<=5 and int(i['nCount_RNA'])>=500 and int(i['nFeature_RNA'])>=200 for i in meta])
print('available/published cutoff replay',len(meta),qc.sum())
# Direct sample-level leave-batch and permutation sensitivity for two families of readouts.
# Never randomize nuclei or claim randomization of seizure exposure.
rows=list(csv.DictReader(open(P/'models.tsv'),delimiter='\t'))
raw={(r['sample'],r['gate']):r for r in csv.DictReader(open(P/'original.tsv'),delimiter='\t')}
probes=['Atp1a2/Atp1b2','Atp1a2/Slc1a2','Ckb/Atp1a2','Fxyd1/Atp1a2']
tests=probes+['Atp1a2','Atp1b2','Slc1a2','Ckb','Fxyd1']
results=[]
for condition in ('3_weeks','6_weeks'):
    group=[r for r in rows if r['condition']==condition]
    bs=sorted({r['block'] for r in group})
    actual=np.array([int(r['loss']) for r in group])
    indices=[np.array([j for j,r in enumerate(group) if r['block']==b]) for b in bs]
    options=[list(combinations(I,int(actual[I].sum()))) for I in indices]
    # Enumerate assignments at the observed block and arm sizes.
    labelsall=np.zeros((np.prod(list(map(len,options))),len(group)))
    for i,grp in enumerate(product(*options)):labelsall[i,list(sum(grp,()))]=1
    assert (labelsall==actual).all(axis=1).sum()==1
    wt=labelsall.astype(float)
    for I in indices:wt[:,I]=wt[:,I]/actual[I].sum()-(1-wt[:,I])/(1-actual[I]).sum()
    wt/=len(indices)
    for gate in ('base','strict','hiDepth','quiet','react'):
        rws=[raw[r['sample'],gate] for r in group]
        for target in tests:
            g,_,ref=target.partition('/')
            num=np.array([int(r[g]) for r in rws])
            den=np.array([int(r[ref or 'depth']) for r in rws])
            if min(num.min(),den.min())<=0:
                results.append([condition,gate,target,len(group),len(bs),int((num==0).sum()),int((den==0).sum()),*(['NA']*6)])
                continue
            v=np.log2(num/den)
            f=wt@v
            idx=np.flatnonzero((labelsall==actual).all(axis=1))[0]
            dif=f[idx]
            delta=[v[I][actual[I]==1].mean()-v[I][actual[I]==0].mean() for I in indices]
            assert abs(np.mean(delta)-dif)<1e-8
            results.append([condition,gate,target,len(group),len(bs),0,0,len(f),sum(abs(f)>=abs(dif)-1e-10),int(sum(x<0 for x in delta)),*np.round(2**np.array([dif,min(delta),max(delta)]),5)])
with (P/'blocks.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('arm gate target samples blocks zero_num zero_den assignments extreme_two_sided blocks_lower geometric_fold block_min block_max'.split())
    w.writerows(results)
