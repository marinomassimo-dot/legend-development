"""Read published gene tables via LEGEND's frozen bulk and nuclear readers.
Run at repository root with the inputs in the adjacent lipid study manifest.
"""
import csv,importlib.util
from pathlib import Path
import argparse
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output_dir', type=Path, help='Directory for aggregate TSV files')
args = parser.parse_args()
args.output_dir.mkdir(exist_ok=True, parents=True)

import numpy as np
here=Path(__file__).resolve().parent
reader=here.parent/'drug_repurposing/redox_lipid_recovery_20261225/replay.py'
spec=importlib.util.spec_from_file_location('public_reader',reader)
r=importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
panel="""WWOX ATM ATR TOPBP1 ETAA1 CHEK1 TP53BP1 TRP53BP1 H2AFX
MUS81 GEN1 POLQ BRCA1 RAD51 XRCC4 LIG4 PRKDC
PARP1 PARP2 PARG ADPRHL2 XRCC1 POLB LIG3 PNKP TDP1 APTX
NAMPT NMRK1 NMNAT1 NMNAT2 NMNAT3 SARM1 CD38 SLC25A51 SIRT1 SIRT3 IDH2 SOD2 MPC1
PCNA MCM2 MCM3 MCM4 MCM5 MCM6 MCM7 MKI67
CS MDH2 SDHA TOMM20 VDAC1 SYN1 SNAP25 SYT1 MAP2 AIFM2""".split()
r.GENES=panel
out=args.output_dir
inputs=r.check_inputs()
write=r.write
r.HERE=out
def selected(name,columns,rows):
    if name in ('bulk.tsv','biotypes.tsv','deletion.tsv'):
        rows=[t for t in rows if t[1]!=('TRP53BP1' if t[0]=='GSE156243' else 'TP53BP1')]
    if name in ('bulk.tsv','deletion.tsv','nuclei.tsv','biotypes.tsv'):
        write(name,columns,rows)
r.write=selected
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    r.bulk(inputs)
# Mouse uses Trp53bp1. Empty aliases are unobserved, not zero-fold.
r.GENES=[x for x in panel if x!='TP53BP1']
r.nuclei(inputs)
# Refit all human size factors on each deletion and compare with alternative marker denominators.
import gzip
with gzip.open(next(p for p in inputs if 'Salmon' in p.name),'rt')as f:
    data=csv.reader(f,delimiter='\t')
    assert next(data)==['gene','cko1','cko2','cko3','cko4','cwt1','cwt2']
    values={t[0]:np.array(t[1:],float) for t in data}
m=np.array(list(values.values()))
refs={'cycling':'PCNA MCM2 MCM3 MCM4 MCM5 MCM6 MCM7 MKI67','neuronal':'SYN1 SNAP25 SYT1 MAP2','mito':'CS MDH2 SDHA TOMM20 VDAC1','ATR':'ATR','XRCC1':'XRCC1','NADsalvage':'NAMPT NMNAT1','PARG':'PARG'}
def gm(y):return np.exp(np.log(y).mean(0))
def folds(i):
    idx=np.arange(6)!=i
    ko=np.arange(6)[idx]<4
    x=m[:,idx];x=x[x.min(1)>0]
    den={'median':np.median(x/gm(x.T)[:,None],axis=0)}
    den.update({k:gm(np.stack([values[g][idx]for g in group.split()])) for k,group in refs.items()})
    return {(gene,name):gm(y[idx][ko]/d[ko])/gm(y[idx][~ko]/d[~ko])for gene,y in values.items() if gene in panel and y.min()>0 for name,d in den.items()}
base=folds(-1);loo=[folds(i)for i in range(6)]
write('organoid.tsv','gene reference fold lower_omission upper_omission',[[*k,base[k],min(v[k]for v in loo),max(v[k]for v in loo)]for k in sorted(base)])
