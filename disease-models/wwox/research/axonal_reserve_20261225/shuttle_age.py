"""Sensitivity to age in separate H9 organoids and to individual libraries in WiBR3."""
import argparse
import csv
import gzip
import hashlib
import tempfile
from pathlib import Path
import numpy as np
from pv_transfer import save
import h9
import stage
from downstream import READER

PAIRS=[('LDHB','LDHA'),('MPC1','MPC2'),('MPC1','SLC25A12'),('SLC16A7','SLC16A1')]


def main(inputs,out):
    original=h9.GENES
    try:
        stage.GENES=h9.GENES=sorted(set(original+[x for pair in PAIRS for x in pair]))
        with tempfile.TemporaryDirectory() as work:
            folder=Path(work)
            stage.contrast(inputs,folder,h9.read,'age.tsv')
            with (folder/'age.tsv').open() as f:
                r={(w['gate'],w['method'],w['gene'],int(w['library'])):w for w in csv.DictReader(f,delimiter='\t')}
    finally:
        stage.GENES=h9.GENES=original
    rows=[]
    for group in ('GAD','VGLUT'):
        for method in ('raw','depth','identity','extended'):
            def values(g):
                return np.array([float(r[group,method,g,i]['per_10000']) for i in range(1,5)])
            for a,b in PAIRS:
                x,y=values(a),values(b)
                w=[r[group,method,a,i]['support'] for i in range(1,5)]
                z=[v/u if u else 'NA' for v,u in zip(x,y)]
                rel=np.mean(z[:2])/np.mean(z[2:]) if 'NA' not in z and sum(z[2:]) else 'NA'
                rows.append([group,method,a+'/'+b,*w,*z,rel])
    save(out/'shuttle_age.tsv','gate method contrast n1 n2 n3 n4 month1_a month1_b month5_a month5_b early_over_late',rows)
    with READER.with_name('inputs.tsv').open() as f:
        record,=[x for x in csv.DictReader(f,delimiter='\t') if 'Salmon' in x['input']]
    path=Path(record['input'])
    assert hashlib.sha256(path.read_bytes()).hexdigest()==record['sha256']
    with gzip.open(path,'rt')as f:
        source=csv.reader(f,delimiter='\t')
        assert next(source)[1:]==['cko1','cko2','cko3','cko4','cwt1','cwt2']
        data={row[0]:np.array(row[1:],float) for row in source}
    values=[]
    for a,b in PAIRS:
        assert data[a].min()>0 and data[b].min()>0
        z=np.log(data[a]/data[b])
        folds=[np.exp(z[:4][np.arange(4)!=i].mean()-z[4:][np.arange(4,6)!=i].mean()) for i in range(-1,6)]
        values.append([a+'/'+b,*np.exp(z),folds[0],min(folds[1:]),max(folds[1:])])
    save(out/'shuttle_line.tsv','pair KO1 KO2 KO3 KO4 WT1 WT2 geometric_ratio omit_low omit_high',values)


if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('inputs',type=Path)
    args.add_argument('out',type=Path)
    a=args.parse_args()
    main(a.inputs,a.out)
