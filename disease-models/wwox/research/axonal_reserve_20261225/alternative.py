"""Transfer checks in external data. Read aggregate cell or animal contrasts, no clinical data."""
import argparse
import csv
import gzip
import hashlib
import statistics
import tarfile
from pathlib import Path
import urllib.request
from perturb import GENES, compare

FILES = {
    'GSE188592_series_matrix.txt.gz':'b4148aee5fea7a6877ea28e8944c42e21e808ccbe732df19193a0ea9831dddc3',
    'GSE188592_RAW.tar':'084f6d8a58e0549dff1eb47a2a0d5eb587e8dbacb785784a2e729ec68795a791',
    'GSE255209_series_matrix.txt.gz':'88436046b4eda95017c23a9374b0240409177375a597bb124549f28eb53bf5db',
    'GSE255209_gene_fpkm.xls.gz':'0aa0e88b5979bd73218b04f1c737a3d6264b4f7ba62b802b5ad15001ff3190dd'
}
NAMES = 'SLC25A51 CKB NADK2 NADK MECR SARM1 WWOX SLC6A8 SIRT3 NMNAT2'.split()


def inputs(root):
    root.mkdir(exist_ok=True,parents=True)
    for name,digest in FILES.items():
        path = root/name
        if not path.exists():
            section = 'matrix' if 'series_matrix' in name else 'suppl'
            url = f'https://ftp.ncbi.nlm.nih.gov/geo/series/{name[:6]}nnn/{name[:9]}/{section}/{name}'
            with urllib.request.urlopen(url,timeout=140) as response:
                raw = response.read()
            if hashlib.sha256(raw).hexdigest()!=digest:
                raise ValueError(f'Source drift for {name}')
            path.write_bytes(raw)
        if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
            raise ValueError(f'Check local copy of {name}')
        yield path


def rows(meta):
    with gzip.open(meta,'rt') as stream:
        return [r for r in csv.reader(stream, delimiter='\t') if r and r[0].startswith('!Sample')]


def report(model,group,ref,unit,values,i,j):
    for g,x in values.items():
        treated,control = [statistics.fmean(x[k] for k in arm) for arm in [i,j]]
        parts = [treated,control,*compare(x,i,j)]
        yield [model,group,ref,len(i),len(j),unit,g,*['NA' if v is None else f'{v:.5f}' for v in parts]]


def cells(meta, matrix):
    names = next(r[1:] for r in rows(meta) if r[0]=='!Sample_description')
    assert len(set(names))==13
    lookup = {GENES[k]:k for k in NAMES+['NMNAT3']}
    values = {}
    with gzip.open(matrix,'rt') as stream:
        table = csv.reader(stream,delimiter='\t')
        head = next(table)[1:]
        head = head[:head.index('gene_name')]
        for gene,*xs in table:
            if gene in lookup:
                assert lookup[gene] not in values
                values[lookup[gene]] = list(map(float,xs[:len(head)]))
    assert len(values)==len(lookup)
    for name in names:
        ref = 'wtHEK293' if name.startswith('HEK') else 'wtHeLaS3'
        if name.startswith('wt'):
            continue
        i,j = [[head.index(f'{arm}_{k}') for k in (1,2,3)] for arm in (name,ref)]
        yield from report('GSE255209',name,ref,'FPKM',values,i,j)


def animal(meta, archive):
    records = rows(meta)
    codes = next(r[1:] for r in records if r[0]=='!Sample_geo_accession')
    tags = [r[1:] for r in records if r[0]=='!Sample_characteristics_ch1']
    annot = {k:{p.split(': ')[0]:p.split(': ')[1] for p in v} for k,v in zip(codes,zip(*tags))}
    assert len(annot)==65
    names = NAMES+['CKMT1','PLA2G6']
    values = {g:[] for g in names}
    groups = {}
    with tarfile.open(archive,mode='r:') as src:
        taken = set()
        for member in src:
            code = member.name.split('_')[0]
            m = annot[code]
            if m['tissue']!='Brain':
                continue
            assert code not in taken and member.isfile()
            gene,kind = m['genotype'].split()
            group = (gene, int(m['age'].split()[-1]))
            groups.setdefault(group,[]).append((len(taken),kind,m['Sex']))
            taken.add(code)
            with gzip.open(src.extractfile(member),'rt') as stream:
                chart = csv.reader(stream,delimiter='\t')
                head = next(chart)
                ix,iy = head.index('GeneName'),head.index('TPM')
                found = {}
                for row in chart:
                    symbol = row[ix].upper()
                    if symbol in values:
                        assert symbol not in found
                        found[symbol] = float(row[iy])
                assert len(found)==len(names)
                for k,v in found.items():
                    values[k].append(v)
    assert len(taken)==sum(r['tissue']=='Brain' for r in annot.values())
    for (gene,age),arms in sorted(groups.items()):
        for sex in ['all','male','female']:
            i,j = [[k for k,g,s in arms if g==kind and sex in ('all',s)] for kind in ['-/-','+/+']]
            if min(len(i),len(j))<2:
                continue
            yield from report('GSE188592',f'{gene}-wk{age}-{sex}','matched-WT','TPM',values,i,j)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache',type=Path)
    parser.add_argument('out',type=Path)
    args = parser.parse_args()
    mouse,tar,cell,mat = inputs(args.cache)
    args.out.mkdir(exist_ok=True,parents=True)
    with (args.out/'alternative.tsv').open('w',newline='') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow('series arm control arm_columns control_columns unit gene arm_mean control_mean ratio omit_min omit_max'.split())
        w.writerows(cells(cell,mat))
        w.writerows(animal(mouse,tar))
