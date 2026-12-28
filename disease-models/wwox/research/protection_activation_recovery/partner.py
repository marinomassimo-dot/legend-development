"""Descriptive fractions of pairs of full-length receptor products in public P17 tissues."""
from pathlib import Path
import csv,gzip,sys,itertools,hashlib
import numpy as np
from preservation import REGIONS
cache,out=map(Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
pairs={'Gria1':('ENSMUST00000036315.15','ENSMUST00000094179.10'),'Gria2':('ENSMUST00000107745.7','ENSMUST00000075316.9')}
results=[]
for line in Path(__file__).with_name('preservation.sha256').read_text().splitlines():
    digest,name=line.split()
    study=name[:9]
    if study not in ('GSE158681','GSE158682'):continue
    assert hashlib.sha256((cache/name).read_bytes()).hexdigest()==digest
    with gzip.open(cache/name,'rt') as f:
        reader=csv.reader(f,delimiter='\t')
        libraries=next(reader)[3:]
        keep=set(sum(pairs.values(),()))
        found={r[0]:np.array(r[3:],float) for r in reader if r[0] in keep}
    for model,ctrl,mut in REGIONS[study]:
        ix=[i for i,n in enumerate(libraries) if n.startswith((ctrl,mut))]
        k=np.array([libraries[i].startswith(mut) for i in ix])
        for gene,(i,o) in pairs.items():
            ratio=100*found[i][ix]/(found[i][ix]+found[o][ix])
            assert np.isfinite(ratio).all()
            def contrast(b,m):return ratio[b&m].mean()-ratio[~b&m].mean()
            ind=np.arange(len(ix))
            value=contrast(k,ind>=0)
            loo=[contrast(k,ind!=n) for n in ind]
            null=[contrast(np.isin(ind,c),ind>=0) for c in itertools.combinations(ind,sum(k))]
            results.append([model,gene,i,o,sum(~k),sum(k),ratio[~k].mean(),ratio[k].mean(),value,min(loo),max(loo),sum(abs(y)>=abs(value)-1.e-10 for y in null),len(null)])
assert len(results)==8
with (out/'partner.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('model gene S_product N_product n_control n_mutant ctrl_S_pct mutant_S_pct diff_pp omit_min omit_max tail n'.split())
    for row in results:w.writerow([round(float(y),5) if isinstance(y,(float,np.floating)) else y for y in row])
