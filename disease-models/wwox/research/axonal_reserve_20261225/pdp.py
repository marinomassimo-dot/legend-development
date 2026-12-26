"""Is the PDP1 signal specific to its phosphatase, the PDH complex or a single denominator?"""
import argparse, csv, gzip, hashlib, tempfile, importlib.util
from pathlib import Path
import numpy as np
from pv_transfer import save
from gclreserve import contrasts
from downstream import READER
import hiftransfer
import nrfwindow_check

PINS=Path(__file__).with_suffix('.sha256')
GENES=[s.split()[1][:-4] for s in PINS.read_text().splitlines()]
CORE='PDHA1 PDHB DLAT DLD PDHX'.split()
TARGETS='PDP1 PDP2 PDPR PDK1 PDK2 PDK3 PDK4 MCU MICU1 MICU2 LIAS MPC1 SLC25A12'.split()


def read(cache,out):
    old=hiftransfer.GENES,hiftransfer.PINS
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        try:
            hiftransfer.GENES,hiftransfer.PINS=GENES,PINS
            hiftransfer.run(cache,tmp)
        finally:
            hiftransfer.GENES,hiftransfer.PINS=old
        for key in ['context','mosaic']:
            (out/f'pdp_{key}.tsv').write_bytes((tmp/f'hiftransfer_{key}.tsv').read_bytes())


def analyse(out):
    data=hiftransfer.read(out/'pdp_context.tsv')
    rows=[]
    for group in sorted({(s['model'],s['reference']) for s in data}):
        f={s['gene']:float(s['fold']) for s in data if (s['model'],s['reference'])==group and s['fold']!='NA'}
        if not set(CORE)<=f.keys() or min(f[g] for g in CORE)<=0:continue
        ref=np.exp(np.mean([np.log(f[g]) for g in CORE]))
        rest=np.exp(np.mean([np.log(f[g]) for g in CORE[1:]]))
        for g in TARGETS:
            if g in f:
                rows.append([*group,g,f[g],f['PDHA1'],f[g]/f['PDHA1'],ref,f[g]/ref,f[g]/rest])
    save(out/'pdp_ratios.tsv','model reference gene fold PDHA1 relative_A1 geo5 relative_geo5 relative_without_A1',rows)


def organoids(out):
    with READER.with_name('inputs.tsv').open()as f:
        record,=[x for x in csv.DictReader(f,delimiter='\t') if 'Salmon' in x['input']]
    path=Path(record['input'])
    assert hashlib.sha256(path.read_bytes()).hexdigest()==record['sha256']
    with gzip.open(path,'rt')as f:
        rd=csv.reader(f,delimiter='\t')
        assert next(rd)[1:]==['cko1','cko2','cko3','cko4','cwt1','cwt2']
        x={s[0]:np.array(s[1:],float) for s in rd}
    x['CPM']=sum(x.values())/1e6
    x['geo5']=np.exp(np.mean([np.log(x[g]) for g in CORE],axis=0))
    x['no_A1']=np.exp(np.mean([np.log(x[g]) for g in CORE[1:]],axis=0))
    rows=[]
    for g in TARGETS+CORE:
        for h in ('CPM','PDHA1','geo5','no_A1','PDP1'):
            if g!=h:rows.append([g,h,*contrasts(x[g]/x[h],np.arange(6)>=4)])
    save(out/'pdp_organoid.tsv','target reference fold omit_min omit_max pairwise_lower',rows)


def age(cache,out):
    old=nrfwindow_check.PANEL
    try:
        nrfwindow_check.PANEL=TARGETS+CORE
        with tempfile.TemporaryDirectory() as tmp:
            nrfwindow_check.main(cache,Path(tmp))
            (out/'pdp_age.tsv').write_bytes((Path(tmp)/'nrfwindow_check.tsv').read_bytes())
    finally:nrfwindow_check.PANEL=old


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['cache','age','out']:p.add_argument(key,type=Path)
    a=p.parse_args()
    read(a.cache,a.out)
    analyse(a.out)
    organoids(a.out)
    age(a.age,a.out)
