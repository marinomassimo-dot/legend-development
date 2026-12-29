"""Reanalyse selected fields of PLOS Biology S1 Data, CC BY, PMID 37040348.
https://doi.org/10.1371/journal.pbio.3002075.s001
python3 cx241.py path_to_s001.xlsx OUT. Requires NumPy and the standard library.
"""
from pathlib import Path
import hashlib
import sys
import csv
import numpy as np
from xml.etree import ElementTree as ET
import zipfile
def workbook(filename):
    ns='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
    with zipfile.ZipFile(filename) as z:
        def root(file):
            return ET.fromstring(z.read('xl/'+file+'.xml'))
        ss=[''.join(t.text or '' for t in s.iter(ns+'t')) for s in root('sharedStrings')]
        for i,s in enumerate(root('workbook').find(ns+'sheets'),1):
            values={}
            for c in root('worksheets/sheet%d'%i).iter(ns+'c'):
                v=c.findtext(ns+'v')
                if v is not None:
                    values[c.get('r')] = ss[int(v)] if c.get('t')=='s' else float(v)
            yield s.get('name'),values


def run(path, out):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == '84d4dafd434faf5d066b37f47cae25322911fdd46dcd10abdd2571dc839ef9ed'
    data = dict(workbook(path))
    def matrix(sheet, columns, rows):
        return np.array([[data['Fig'+str(sheet)].get(c+str(i), np.nan) for c in columns] for i in rows])
    def compact(m):
        return [v[np.isfinite(v)] for v in m.T]

    rows = []
    def report(key, vectors, signs):
        means = [v.mean() for v in vectors]
        delta = np.dot(signs, means)
        # One workbook unit removed from any one arm at a time, never an animal-level interval.
        loo = [delta + s*(np.delete(v, j).mean()-v.mean())
               for s, v in zip(signs, vectors) for j in range(len(v))]
        rows.append([key, '/'.join(str(len(v)) for v in vectors),
                     '/'.join(f'{v:.6f}' for v in means), delta, min(loo), max(loo)])
    report('2D_cells', compact(matrix(2, 'CD', range(54, 65))), [-1, 1])
    first = matrix(3, 'DEFGHIJ', range(8, 13))
    gain = matrix(3, 'LMNOPQRS', range(8, 13))
    again = matrix(6, 'DEFGHIJK', range(21, 26))
    with_xe = matrix(6, 'MNOPQRSTUV', range(21, 26))
    assert np.array_equal(matrix(3, 'C', range(8, 13)), matrix(6, 'C', range(21, 26)))
    diff = np.abs(again - gain)
    print('Compared Cx30 baselines, equal at 1e-6:', (diff < 1e-6).sum(), 'of', diff.size, 'max', diff.max())
    for i, step in enumerate(['0.15', '0.20', '0.25', '0.30', '0.35', 'mean']):
        series = [x.mean(0) if step == 'mean' else x[i] for x in [first, gain, again, with_xe]]
        report('3A_'+step, series[:2], [-1, 1])
        report('6B_'+step, series[2:], [-1, 1])
    report('6B_span', [m[-1] - m[0] for m in (again, with_xe)], [-1, 1])
    assert np.array_equal(gain, again)
    # Vector order GFP, GFP+XE, Cx30, Cx30+XE.
    for key, columns, start, end in [('AHP_ms','CDEF',7,16), ('mini_Hz',['AS','AT','AU','AV'],8,14)]:
        report('6A_'+key, compact(matrix(6, columns, range(start, end))), [1, -1, -1, 1])
    for step in (50, 100, 150, 200):
        i = 7 + step//50
        assert data['Fig6']['H'+str(i)] == step
        columns = ['I J K L M N O P Q', 'AI AJ AK AL AM AN AO AP', 'S T U V W X', 'Z AA AB AC AD AE AF AG']
        arrays = [matrix(6, cs.split(), [i])[0] for cs in columns]
        report('6A_AP_'+str(step), [a[np.isfinite(a)] for a in arrays], [1, -1, -1, 1])
    with (out/'cx241.tsv').open('w') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(['panel','n','means','contrast','min_omit_one','max_omit_one'])
        writer.writerows(rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]), Path(sys.argv[2]))
