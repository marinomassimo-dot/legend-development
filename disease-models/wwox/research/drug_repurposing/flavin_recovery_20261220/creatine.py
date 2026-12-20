"""Recombine published response groups for Bian et al., eLife 89317, Fig. 7."""
from hashlib import sha256
from pathlib import Path
from statistics import mean, median
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile


def sheets(source):
    if sha256(source.read_bytes()).hexdigest() != '124a3ea1e9f076d44b0b12fdd86d70c72daeeebd125f5a119549239e97acae98':
        raise ValueError('Unexpected original Fig. 7 workbook version')
    with ZipFile(source) as book:
        strings = [''.join(t.itertext()) for t in ET.fromstring(book.read('xl/sharedStrings.xml'))]
        def tab(index):
            data = []
            for row in ET.fromstring(book.read(f'xl/worksheets/sheet{index}.xml')).findall('.//{*}row'):
                cells = {}
                for cell in row:
                    value = cell.findtext('{*}v')
                    if value is not None:
                        key = cell.get('r').rstrip('0123456789')
                        cells[key] = strings[int(value)] if cell.get('t')=='s' else float(value)
                if cells:
                    data.append(cells)
            return data
        return [tab(i) for i in [2,3,4,5]]


def sequences(rows, count):
    names = list(rows[1].values())
    columns = list(rows[1])
    assert len(names)==3*count
    for start in range(0,len(names),count):
        assert names[start:start+count]==names[:count]
    assert len(set(names[:count]))==count
    assert [r['A'] for r in rows[2:]] == list(range(0,501,25))
    result = []
    for i in range(count):
        result.append(tuple([r[columns[off+i]] for r in rows[2:]] for off in [0,count,count*2]))
    return result


def threshold(spikes):
    return next(i for i,v in enumerate(spikes) if v>0)


def summarize(name,label,series):
    base,cr,wash = map(mean,zip(*series))
    vs_flank = [b-(a+c)/2 for a,b,c in series]
    num = [sum(v<0 for v in vs_flank),sum(v==0 for v in vs_flank),sum(v>0 for v in vs_flank)]
    vals = [base,cr,wash,cr-base,cr-wash,mean(vs_flank),median(vs_flank)]
    print(name,len(series),label,*(f'{v:.5f}' for v in vals),*num,sep='\t')


def report(file):
    f,g,h,i = sheets(file)
    first,second = sequences(f,16),sequences(g,35)
    print('subset','n','readout','before','creatine','wash','vs_before','vs_wash','vs_midpoint',
          'median_vs_midpoint','lower','same','higher',sep='\t')
    for name,cells in [('all',first+second),('F',first),('G',second)]:
        def evaluate(fn):
            return [tuple(fn(sp,tri) for sp in tri) for tri in cells]
        summarize(name,'positive_drive_mean',evaluate(lambda sp,_:mean(sp[1:])))
        summarize(name,'upper_five_mean',evaluate(lambda sp,_:mean(sp[-5:])))
        summarize(name,'first_positive_pA',evaluate(lambda sp,_:25*threshold(sp)))
        summarize(name,'baseline_plus_50',evaluate(lambda sp,t:sp[threshold(t[0])+2]))
        summarize(name,'own_plus_50',evaluate(lambda sp,_:sp[threshold(sp)+2]))
        for point in range(1,21):
            summarize(name,'drive_'+str(25*point),evaluate(lambda sp,_:sp[point]))
    # Positional comparisons with unlabelled rows are sensitivities only.
    for tab,kind in [(h,'threshold'),(i,'baseline_plus_50')]:
        for phase,label in enumerate('ABC'):
            reported = [r[label] for r in tab[1:]]
            derived = [(25*threshold(t[phase]) if kind == 'threshold' else t[phase][threshold(t[0])+2])
                       for t in first]
            matches = sum(x==y for x,y in zip(reported,derived))
            expected = 16 if phase!=1 else (12 if kind=='threshold' else 15)
            assert matches == expected
    for tab,key in [(h,'rheobase_reported'),(i,'spikes_reported')]:
        summarize('F',key,[[r[col] for col in 'ABC'] for r in tab[1:]])


if __name__ == '__main__':
    report(Path(sys.argv[1]))
