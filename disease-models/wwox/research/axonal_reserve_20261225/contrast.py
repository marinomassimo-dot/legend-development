"""Descriptive stress test of reciprocal CKB and NADK2 expression, no causal or clinical score."""
import argparse
import csv
from pathlib import Path
import re
import statistics
from perturb import FILES, GENES, read

TARGETS = ['SLC25A51','NADK2','CKB','NADK','MECR','SARM1','NMNAT2','SLC6A8']
ORIENTATION = {'NADK2':1,'CKB':-1}


def background(cache):
    csv.field_size_limit(5000000)
    metrics = {}
    for path in list(FILES)[1:]:
        with read(cache,path) as stream:
            rows = csv.reader(stream)
            labels = next(rows)[1:]
            groups = [[i for i,s in enumerate(labels) if s.startswith(t+'_')]
                      for t in ('shMCART1','shScramble','oeMCART1','oeNC')]
            assert all(len(indices)==3 for indices in groups)
            for code,*values in rows:
                if not re.fullmatch(r'ENSG\d{11}',code):
                    continue
                x = list(map(float,values))
                if min(x) <= 0:
                    continue
                a,b,c,d = [[x[k] for k in group] for group in groups]
                avg = statistics.mean
                metrics.setdefault(code,[]).extend([(avg(b),avg(a)/avg(b),max(a)<min(b),min(a)>max(b)),
                                                       (avg(d),avg(d)/avg(c),max(d)<min(c),min(d)>max(c))])
    common = {code:y for code,y in metrics.items() if len(y)==4}
    for target, direction in ORIENTATION.items():
        ref = common[GENES[target]]
        for factor in [2,3]:
            matched = [v for k,v in common.items() if k != GENES[target] and
                       all(1/factor<=m[0]/n[0]<=factor for m,n in zip(v,ref))]
            def sign(v):
                return all((item[1]-1)*direction < 0 for item in v)
            def magnitude(v):
                return all((m[1]-n[1])*direction <= 0 for m,n in zip(v,ref))
            def separation(v):
                return all(item[2 if direction==1 else 3] for item in v)
            yield [target, factor, len(common),len(matched),sum(map(sign,matched)),
                   sum(map(magnitude,matched)),sum(map(separation,matched)),int(separation(ref))]


def comparison(folder):
    data = {}
    for fname in ['transfer','resolution','perturb']:
        with (folder/(fname+'.tsv')).open() as stream:
            for t in csv.DictReader(stream,delimiter='\t'):
                if fname=='transfer':
                    label,g,value = t['source'],t['gene'],t['fold']
                elif fname=='resolution':
                    if t['match']!='subclass':
                        continue
                    label,g,value = t['group']+'-subclass',t['gene'].upper(),t['guide_nt']
                else:
                    label,g,value = t['condition']+'-'+t['arm'],t['target'],t['ratio']
                if g in TARGETS and value!='NA':
                    assert g not in data.setdefault(label,{})
                    data[label][g] = float(value)
    for label, item in sorted(data.items()):
        def divide(g):
            if item.get(g) and 'CKB' in item:
                return item['CKB']/item[g]
        yield [label,*[f'{x:.4f}' if x is not None else 'NA' for x in
                       [*(item.get(g) for g in TARGETS),divide('NADK2'),divide('NADK')]]]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache',type=Path)
    parser.add_argument('out',type=Path)
    args = parser.parse_args()
    for filename,columns,series in [
        ('background','gene factor shared_positive matched same_sign as_extreme complete_separation target_separation'.split(),background(args.cache)),
        ('contrast',['context',*TARGETS,'CKB_over_NADK2','CKB_over_NADK'],comparison(args.out))]:
        with (args.out/(filename+'.tsv')).open('w',newline='') as stream:
            writer = csv.writer(stream,delimiter='\t',lineterminator='\n')
            writer.writerow(columns)
            writer.writerows(series)
