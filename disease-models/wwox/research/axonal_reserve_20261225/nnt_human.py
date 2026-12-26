"""Re-estimate NNT versus NADK2 in human bulk organoids, including all control pair reassignments."""
import csv, gzip, hashlib, itertools, argparse
from pathlib import Path
import numpy as np
from downstream import READER
from pv_transfer import save
from gclreserve import contrasts


def human(out):
    with READER.with_name('inputs.tsv').open() as f:
        record, = [x for x in csv.DictReader(f, delimiter='\t') if 'Salmon' in x['input']]
    path = Path(record['input'])
    assert hashlib.sha256(path.read_bytes()).hexdigest() == record['sha256']
    with gzip.open(path,'rt')as f:
        rd=csv.reader(f,delimiter='\t')
        assert next(rd)[1:]==['cko1','cko2','cko3','cko4','cwt1','cwt2']
        x={s[0]:np.array(s[1:],float) for s in rd}
    x['CPM']=sum(x.values())/1e6
    refs=['CPM','NADK2','IDH2','ACO2','IDH3A','NADK','SLC25A51','PGD']
    ctrl=np.arange(6)>=4
    rows=[]
    for g in ['NNT','NADK2']:
        for k in refs:
            if k==g:continue
            u=x[g]/x[k]
            assert u.min()>0 and np.isfinite(u).all()
            r=contrasts(u,ctrl)
            allpairs=[contrasts(u,np.isin(np.arange(6),i))[0] for i in itertools.combinations(range(6),2)]
            rows.append([g,k,*r,sum(abs(np.log(t))>=abs(np.log(r[0]))-1e-12 for t in allpairs)])
    save(out/'nnt_human.tsv','gene reference fold omit_min omit_max pairwise_lower absolute_at_least_of_15',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    human(p.parse_args().out)
