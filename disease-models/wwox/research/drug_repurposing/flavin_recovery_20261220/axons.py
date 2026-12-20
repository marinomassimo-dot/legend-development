"""Reanalyse selected original datasets from Trevisiol et al., eLife 24241.

Reads the two unmodified source workbooks, no third-party packages required.
The same nerve contributes multiple frequencies. No pooled frequency tests.
"""
from hashlib import sha256
from pathlib import Path
from statistics import mean
import sys
from xml.etree import ElementTree
from zipfile import ZipFile


def sheets(root, number, digest):
    source = root / f'elife-24241-fig{number}-data1-v2.xlsx'
    if sha256(source.read_bytes()).hexdigest() != digest:
        raise ValueError(f'Unexpected file version: {source}')
    result = {}
    with ZipFile(source) as book:
        def xml(path):
            tree = ElementTree.fromstring(book.read(path))
            for el in tree.iter():
                el.tag = el.tag.split('}')[-1]
            return tree
        links = {e.get('Id'): e.get('Target') for e in xml('xl/_rels/workbook.xml.rels')}
        for sheet in xml('xl/workbook.xml').findall('.//sheet'):
            key = next(x for k,x in sheet.attrib.items() if k.endswith('}id'))
            path = links[key]
            tree = xml(path.lstrip('/') if path.startswith('/') else 'xl/'+path)
            result[sheet.get('name')] = {
                c.get('r'):float(c.findtext('v')) for c in tree.findall('.//c')
                if c.get('t', 'n') == 'n' and c.findtext('v') is not None
            }
    return result


def compare(x, y, paired=False):
    """Report marginal means and range after omitting one entry per arm."""
    def drop(seq,i):
        return mean(seq[:i]+seq[i+1:])
    deltas = [drop(y,j)-drop(x,i) for i in range(len(x)) for j in range(len(y))
              if not paired or i == j]
    return len(x),len(y),*(f'{v:.4f}' for v in
                            [mean(x),mean(y),mean(y)-mean(x),min(deltas),max(deltas)])


def match_ids(cap, atp, ratio, cols):
    # Recover compatible CAP rows from the reported ATP/CAP ratios across all frequencies.
    # This is an arithmetic check. It cannot certify biological identifiers.
    ids = []
    for k in range(6,12):
        if cols[0]+str(k) not in atp:
            continue
        compatible = [i for i in range(6,12) if all(
            c+str(i) in cap and abs(atp[c+str(k)]/cap[c+str(i)]-ratio[c+str(k)]) < 0.00051
            for c in cols)]
        assert len(compatible) == 1
        ids.append(compatible[0])
    assert len(set(ids)) == len(ids)
    return ids


def report(root):
    recovery = sheets(root,3,'9febad23ffd1d37447b821cd395a50b016f92aa673d22e96e2c7f197e39b82f1')['Fig3-F']
    high = sheets(root,5,'0f34504e84aaed2e34729d3ba05bcd2763ca9672fd2924578cb70afd8812554a')
    print('panel','contrast','Hz','measure','n_ref','n_test','ref','test','difference',
          'omit_min','omit_max',sep='\t')
    for label, cols, size in [('GD','BC',4),('MB','DE',3),('MB+GD','FG',4)]:
        cap,atp = [[recovery[c+str(k)] for k in range(6,6+size)] for c in cols]
        print('3F',label,'NA','ATP_vs_CAP_onset_min',*compare(cap,atp,True),sep='\t')
    for panel, keys, labels, expected in [
        ('5AB',('Fig5-A','Fig5-B','Fig5S1-B'),('lactate','pyruvate'),
         [[6,7,8,9,10],[6,7,8],[6,7,8]]),
        ('5CD',('Fig5-C','Fig5-D','Fig5-F'),('D-lactate','AR-C155858'),
         [[6,7,8,9,10],[6,7,9,10,11],[7,8,9,10,11]])]:
        cap, atp, ratio = (high[k] for k in keys)
        cols = ('BEH','CFI','DGJ')
        ids = [match_ids(cap,atp,ratio,triple) for triple in cols]
        assert ids == expected
        for freq, columns in zip((16,50,100),zip(*cols)):
            for idx, label in enumerate(labels,1):
                def values(i,measure):
                    col = columns[i]
                    if measure=='all_CAP':
                        return [100*cap[col+str(k)] for k in range(6,12) if col+str(k) in cap]
                    y = [100*atp[col+str(k)] for k in range(6,6+len(ids[i]))]
                    x = [100*cap[col+str(k)] for k in ids[i]]
                    return {'CAP':x,'ATP':y,'ATP_minus_CAP':[a-b for a,b in zip(y,x)]}[measure]
                for meas in ('all_CAP','CAP','ATP','ATP_minus_CAP'):
                    print(panel,label,freq,meas,*compare(values(0,meas),values(idx,meas)),sep='\t')


if __name__ == '__main__':
    report(Path(sys.argv[1]))
