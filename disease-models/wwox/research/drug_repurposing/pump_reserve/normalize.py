"""Denominators held outside the pump subunits, fixed lineage rule without outcome genes."""
import sys
from cross import P,prepare,gates,line,lookup,csv,np,reduce
from collections import defaultdict
folder=P
rows=list(csv.DictReader(open(P/'models.tsv'),delimiter='\t'))
sums=defaultdict(list)
excluded='Atp1a2 Atp1a1 Atp1a3 Atp1b1 Atp1b2 Atp1b3 Fxyd1 Fxyd6'.split()
targets=excluded+'Ckb Slc6a8 Slc1a2 Slc1a3'.split()
refs={'identity':line, 'off_gate':'Glul Slc4a4 Kcnj10 Gjb6 Slc38a3'.split(),
      'carbohydrate':'Pygb Gys1 Pgm1 Hk1 Pgk1 Pkm Pfkp Gapdh'.split(),
      'mitochondria':'Ndufs1 Vdac1 Tomm20 Cs Uqcrc2'.split()}
assert not set(targets)&set(sum(refs.values(),[]))
genes=targets+sum(refs.values(),[])
for r in rows:
    a=np.load(sys.argv[1]+'/'+r['geo']+'_'+r['sample']+'.npz')
    x,d,ttr=prepare(a)
    symbols=a['genes'].tolist()
    seen=set(symbols)
    needed=set(genes)-seen
    assert not needed,needed
    m=a['z'][:,[symbols.index(k) for k in genes]]
    for lab,sel in gates(x).items():
        total=m[sel].sum(axis=0)
        ref=d[sel].sum()-total[:len(excluded)].sum()
        sums[r['condition'],lab].append((r,dict(zip(genes,total)),ref))
with (P/'normalization.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('series arm gate target reference fold lowest_omission highest_omission'.split())
    for (arm,lab),unit in sums.items():
        records,c,d=zip(*unit)
        for t in targets:
            for ref,v in dict(nonpump=[],**refs).items():
                level=[]
                for p in ([v]+[v[:i]+v[i+1:] for i in range(len(v))]):
                    den=np.array([sum(sample[k] for k in p) for sample in c] if p else d,float)
                    val=np.divide([sample[t] for sample in c],den,where=den>0,out=np.full_like(den,np.nan))
                    level.append(val)
                folds,_=reduce(records,np.stack(level,axis=1))
                w.writerow([records[0]['geo'],arm,lab,t,ref,*np.round([folds[0],min(folds),max(folds)],5)])
