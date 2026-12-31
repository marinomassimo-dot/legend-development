"""Public PXD006279 processed group check, no raw spectra or replacement FDR.
Pass directory holding two ZIP archives and community SDRF, targets.tsv, output dir.
"""
import csv
import hashlib
import io
import math
from pathlib import Path
from statistics import mean
import sys
import zipfile

src, labels, out = map(Path, sys.argv[1:])
out.mkdir(exist_ok=True,parents=True)
targets = list(csv.DictReader(labels.open(),delimiter='\t'))
files = [('JACB139','MCF7','6dd15f41bd6e9701e0bb819cf685ed96fb1fb4b1'),
         ('JACB143','MDA-MB-231','200a964cdfdf833c0c22bd73941aaf606d337fdf')]
mapping = src/'PXD006279_community_annotated.sdrf.tsv'
assert hashlib.sha256(mapping.read_bytes()).hexdigest() == 'ad6834c91ed558b848916bae67f5afbe1d7706a0d3a7f6b1ae0e77e3fc1b4c1a'
data = list(csv.reader(mapping.open(), delimiter='\t'))[1:]


def finite(r):
    return [x for x in r if math.isfinite(x) and x>0]


def score(a,b):
    if not finite(a) or not finite(b):
        return None
    return math.log2(mean(finite(a))/mean(finite(b)))


def save(name, fields, records):
    with (out / (name+'.tsv')).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(fields.split())
        for row in records:
            assert len(row)==len(fields.split())
            w.writerow(['NA' if x is None or (isinstance(x,float) and not math.isfinite(x))
                        else round(x,6) if isinstance(x,float) else x for x in row])


coverage, estimates = [], []
for key, line, check in files:
    path=src/(key+'.zip')
    assert hashlib.sha1(path.read_bytes()).hexdigest()==check
    with zipfile.ZipFile(path) as z, z.open(key+'/proteinGroups.txt') as table:
        rows=list(csv.DictReader(io.TextIOWrapper(table,encoding='utf-8-sig'), delimiter='\t'))
    with zipfile.ZipFile(path) as z:
        details=z.read(key+'/summary.txt').decode().splitlines()[1:17]
    lookup={r.split('\t')[0]:int(r.split('\t')[1]) for r in details}
    paired=key=='JACB143'
    blocks=[('combined',0)] if paired else [('cyto',0),('nuclear',8)]
    eligible=[r for r in rows if not any(r[k] for k in ('Only identified by site','Reverse','Potential contaminant'))]
    for i in range(1,17):
        assert lookup[f'{key}_{i}'] == ((i-1)%8+1 if paired else i)
        meta=[r for r in data if r[24]==f'{key}_{i}.raw']
        assert len(meta)==2 and all(r[9].split()[0].replace('MCF-7','MCF7')==line for r in meta)
        dose = [0,5,25,100][(i-1)%8//2]
        assert any(r[19]==f'{dose} uM' for r in meta), (i,meta[0][19],meta[1][19])
    for target in [t for t in targets if t['line']==line]:
        gene=target['symbol']
        subset=[r for r in rows if gene in r['Gene names'].split(';')]
        match=[r for r in subset if r in eligible]
        if gene=='CKB':
            assert all(r in subset for r in rows if 'P12277' in r['Protein IDs'])
        for fraction,delta in blocks:
            if not match:
                coverage.append([line,gene,fraction,len(rows),len(eligible),len(subset),0,None,None,None,None])
            for row in match:
                a=[int(row[f'Razor + unique peptides {i+delta}']) for i in range(1,9)]
                b=[float(row[f'Ratio H/L {i+delta}'] or 'nan') for i in range(1,9)]
                coverage.append([line,gene,fraction,len(rows),len(eligible),len(subset),len(match),
                                 row['id'],min(a),len(finite(b)),int(min(a)>=2 and len(finite(b))==8)])
                for j,dose in enumerate([0,5,25,100]):
                    indices=slice(2*j,2*j+2)
                    q=score(b[indices],b[:2])
                    pub=target.get('log2QS_'+str(dose),'NA')
                    printed=float(pub) if pub not in ['NA','NaN'] else None
                    valid=len(finite(b[indices]))==len(finite(b[:2]))==2 and min(a[indices]+a[:2])>=2
                    estimates.append([line,gene,fraction,row['id'],dose,*a[indices],*b[indices],int(valid),
                                      q,printed,q-printed if None not in [q,printed] else None])
save('coverage','line symbol fraction groups filtered matched eligible group_id min_peptides finite_HL all8',coverage)
save('scores','line symbol fraction group_id uM peptides_1 peptides_2 HL_1 HL_2 supported available_log2 printed_log2 diff',estimates)
