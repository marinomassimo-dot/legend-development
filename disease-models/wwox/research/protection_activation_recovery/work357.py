"""Public M1. Derive compact features for grouped scoring. CACHE SCRATCH. No cell rows exported to the repo."""
import sys
import csv
import json
import hashlib
from pathlib import Path
import numpy as np
from function348 import samples
import join265 as src
from access277 import get, nwb

EXTRA = ('Cbs Cth Mpst Sqor Ethe1 Tst Got1 Got2 Suox Slc1a1 Slc1a2 Slc1a3 Slc7a11 '
         'Txnrd1 Nfe2l2 Keap1 Hmox1 Txn2 Gpx4 Abcc9 Kcnma1 Trpa1 '
         'Kcnq1 Kcnq4 Gabra1 Gabrb2 Slc12a5 Nptx2 Has3 Hmcn1 Bcan Hapln1 Tnr '
         'Pvalb Slc6a1 Cacna1a Cacna1h Slc2a3 Pdha1 Mpc1 Mpc2 Sirt3 Ldha Ldhb').split()
def collect(q,where):
    inp = nwb(q)
    sha = Path(__file__).with_name('timing277.tsv').read_text().splitlines()[1].split()[-1]
    assert all(t[-1]==sha for t in inp)
    orig = src.glist[:]
    src.glist[:0] = EXTRA
    meta = {}
    batch = {}
    for warm in ('','phys_temp_'):
        for row in csv.DictReader((q/('m1_patchseq_'+warm+'meta_data.csv')).open(),delimiter='\t'):
            meta[row['Cell']]=row['Sequencing batch']
    for path in sorted(q.glob('data*.json')):
        for u in json.load(open(path))['results']:
            code = u['path'].split('cell-')[-1].split('_icephys')[0].replace('-','_')
            if code in meta:
                batch[u['asset_id']]=meta[code]
    for mode in ('exon','sum'):
        people = samples(q,mode)
        assert len({r['asset'] for r in people})==len(people)
        print(mode,len(people),flush=True)
        for level in ('base','low','high'):
            t=[]
            for row in people:
                for v in get(row,q,level):
                    raw = {k:row[k] for k in src.glist}
                    raw.update({k:row[k] for k in 'asset mouse prep layer kind reads genes age quality isi r sag v maximum late panel'.split()})
                    raw.update({k:v[k] for k in 'first gap n lat last n1 n6 clean stable quiet post post_max pre_max dlate'.split()})
                    raw.update(sweep_v=v['v'],batch=batch.get(row['asset'],''))
                    t.append(raw)
            (where/(mode+'_'+level+'.json')).write_text(json.dumps(t))
    src.glist[:]=orig


if __name__=='__main__':
    collect(*map(Path,sys.argv[1:]))
