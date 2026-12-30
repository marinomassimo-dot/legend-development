"""Public NBCe1 source data reanalysis and a hypothetical reporter check.
Run python3 ph242.py EXCEL OUT, as detailed in replay242.md.
"""
import csv
import hashlib
import itertools
from pathlib import Path
import sys
import numpy as np
from cx241 import workbook

SHA = 'ad02c69f85e66235086aaec9b8988d9a480179f0f38382406a8c5e838e8ca3b8'


def save(path, columns, rows):
    with path.open('w') as f:
        t = csv.writer(f, delimiter='\t', lineterminator='\n')
        t.writerow(columns.split())
        for row in rows:
            t.writerow([round(x, 7) if isinstance(x, (float, np.floating)) else x for x in row])


def contrast(label, ctrl, tx):
    c, t = ctrl.mean(), tx.mean()
    omit = [np.delete(tx,i).mean()-c for i in range(len(tx))]
    omit += [t-np.delete(ctrl,i).mean() for i in range(len(ctrl))]
    return [label, len(ctrl), len(tx), c, t, t-c, min(omit), max(omit),
            np.median(tx)-np.median(ctrl), (tx[:,None]<ctrl).mean()]


def read(path, out):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == SHA
    tabs = dict(workbook(path))
    t = tabs['Fig 7g']
    assert t['B2'] == 'Oil Control' and 'Tamoxifen' in t['C2']
    c, k = [np.array([[t[col+str(i)] for i in range(3,3+n)] for col in cols])
            for cols,n in [('BDF',7), ('CEG',14)]]
    lo, hi = max(c[2].min(),k[2].min()), min(c[2].max(),k[2].max())
    rows = []
    for key, a,b in [('all',c,k),('power_overlap',c[:,(c[2]>=lo)&(c[2]<=hi)],
                                   k[:,(k[2]>=lo)&(k[2]<=hi)])]:
        for idx,name in enumerate(['peak','area','power']):
            rows.append(contrast(key+'_'+name, a[idx], b[idx]))
    # No fixed assumption about which column of 7f maps to a 7g row.
    f = tabs['Fig 7f']
    assert 'Tx' in f['B1'] and 'Oil' in f['P1']
    trace = np.array([[f[col+str(i)] for i in range(3,204)] for col in 'ABCDEFGHIJKLMNOPQRSTUV'])
    x, y = trace[0],trace[1:]
    assert np.array_equal(x, np.arange(201)*0.5)
    for base in [0,5,8,10]:
        yc = y-y[:, x<base].mean(1,keepdims=True) if base else y
        for start,end in [(10,30),(20,30),(30,50),(50,70),(70,90),(90,100)]:
            v = yc[:,(x>=start)&(x<end)].mean(1)
            rows.append(contrast(f'base{base}_{start}_{end}',v[14:],v[:14]))
    save(out/'ph242.tsv','window ctrl_n tx_n ctrl tx delta min_omit max_omit median_delta fraction_tx_below_ctrl',rows)


def illustration(out):
    def emiss(p, pka):
        return 1/(1+10**(pka-p))
    rows = []
    for base, change, pka, occ in itertools.product([7.2,7.4],[-0.05,-0.02,0,0.02,0.05],[7.0,6.5],[0,1]):
        if (pka == 6.5) != bool(occ):
            continue
        rel = emiss(base+change,pka)/emiss(base,pka)
        rows.append([base,change,occ,pka,100*(rel-1)])
    save(out/'reporter242.tsv','base delta bound pKa change_pct',rows)


if __name__ == '__main__':
    read(Path(sys.argv[1]), Path(sys.argv[2]))
    illustration(Path(sys.argv[2]))
