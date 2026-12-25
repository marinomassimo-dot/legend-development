"""Audit GSE343456 by accession and header. Write aggregate RNA sensitivities only."""
import argparse
import csv
import gzip
import hashlib
import math
from pathlib import Path
import re
import statistics
import urllib.request

BASE = 'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE343nnn/GSE343456/'
FILES = {
    'matrix/GSE343456_series_matrix.txt.gz': 'a17a54ebefeec27b05d0143d67390ad24a8eb7712c0c74acb832799cbdebb273',
    'suppl/GSE343456_gene_TPM_matrix_SH-SY5Y.csv.gz': '2e22ad42a340fd994468b85a6a2939890f8590be9611075e4a821b780aff658b',
    'suppl/GSE343456_gene_TPM_matrix_SH-SY5Y_MPP.csv.gz': '4684f9dd59688ecbea3cb0d70991a15a3e633742205dc8fcfb5531c9d68deb50'
}
# HGNC complete set, symbol to ensembl_gene_id. See decisions.md for provenance.
GENES = dict(line.split() for line in """
SLC25A51 ENSG00000122696
SLC25A52 ENSG00000141437
SLC25A53 ENSG00000269743
SARM1 ENSG00000004139
NMNAT2 ENSG00000157064
NADK2 ENSG00000152620
NADK ENSG00000008130
MECR ENSG00000116353
MPC1 ENSG00000060762
SLC16A7 ENSG00000118596
CKB ENSG00000166165
SLC6A8 ENSG00000130821
WWOX ENSG00000186153
SIRT3 ENSG00000142082
SLC25A20 ENSG00000178537
NDUFS1 ENSG00000023228
SDHA ENSG00000073578
MDH2 ENSG00000146701
VDAC1 ENSG00000213585
TOMM20 ENSG00000173726
NAMPT ENSG00000105835
NMNAT1 ENSG00000173614
NMNAT3 ENSG00000163864
DLAT ENSG00000150768
PDHA1 ENSG00000131828
PDHB ENSG00000168291
DLD ENSG00000091140
""".strip().splitlines())
MITO = 'NDUFS1 SDHA MDH2 VDAC1 TOMM20'.split()


def read(cache, key):
    path = cache / Path(key).name
    if not path.exists():
        with urllib.request.urlopen(BASE+key, timeout=60) as response:
            payload = response.read()
        if hashlib.sha256(payload).hexdigest() != FILES[key]:
            raise ValueError(f'Check release for {key}')
        path.write_bytes(payload)
    if hashlib.sha256(path.read_bytes()).hexdigest() != FILES[key]:
        raise ValueError('Source drift: '+key)
    return gzip.open(path, 'rt', encoding='utf-8-sig')


def crosswalk(handle):
    meta = [r for r in csv.reader(handle, delimiter='\t') if r]
    titles = next(r[1:] for r in meta if r[0] == '!Sample_title')
    codes = next(r[1:] for r in meta if r[0] == '!Sample_geo_accession')
    assert len(set(codes)) == len(titles) == 24
    for pattern in ['mm10', 'Assembly: GRCh38']:
        assert any(r[0] == '!Sample_data_processing' and len(r) == 25 and
                   all(pattern in s for s in r[1:]) for r in meta)
    result = {}
    for title, code in zip(titles, codes):
        _, treatment, *condition, rep = title.split(', ')
        assert condition in (['MPP+ treated'], [])
        name = treatment + ('_MPP' if condition else '') + '_' + rep[-1]
        assert name not in result
        result[name] = code
    return result


def compare(values, i, j):
    def ratio(omit):
        u, v = [[values[k] for k in group if k != omit] for group in (i, j)]
        return statistics.fmean(u) / statistics.fmean(v) if sum(v) > 0 else None
    effects = [ratio(k) for k in i+j]
    bounds = [min(effects), max(effects)] if None not in effects else [None, None]
    return [ratio(None), *bounds]


def audit(cache, out):
    csv.field_size_limit(5000000)
    meta, plain, stress = FILES
    with read(cache, meta) as stream:
        samples = crosswalk(stream)
    seen = set()
    with (out / 'perturb.tsv').open('w', newline='') as handle:
        writer = csv.writer(handle, delimiter='\t', lineterminator='\n')
        writer.writerow('condition arm target treated_TPM control_TPM ratio omit_min omit_max mito_ratio mito_min mito_max'.split())
        for key, state, expected, skipped in [(plain,'baseline',63241,25), (stress,'MPP',36741,42)]:
            data = {}
            n = 0
            with read(cache, key) as stream:
                rows = csv.reader(stream)
                header = next(rows)[1:]
                for gene, *values in rows:
                    if not re.fullmatch(r'ENSG\d{11}', gene):
                        assert not any(values)
                        n += 1
                        continue
                    assert gene not in data and len(values) == 12
                    data[gene] = list(map(float, values))
            assert (len(data), n) == (expected, skipped)
            assert all(abs(sum(col)-1e6) < 10 for col in zip(*data.values()))
            x = {name: data[code] for name, code in GENES.items()}
            ref = [statistics.geometric_mean(col) for col in zip(*(x[g] for g in MITO))]
            for tag, base in [('shMCART1','shScramble'), ('oeMCART1','oeNC')]:
                def indices(label):
                    names = [label+('_MPP' if state=='MPP' else '')+f'_{k}' for k in (1,2,3)]
                    seen.update(samples[s] for s in names)
                    return [header.index(s) for s in names]
                i, j = indices(tag), indices(base)
                for name, vals in x.items():
                    scaled = [a/b for a,b in zip(vals,ref)]
                    means = [statistics.fmean(vals[k] for k in group) for group in (i,j)]
                    fields = [*means, *compare(vals,i,j), *compare(scaled,i,j)]
                    assert all(v is None or math.isfinite(v) for v in fields)
                    writer.writerow([state,tag,name,*['NA' if v is None else f'{v:.5f}' for v in fields]])
    assert seen == set(samples.values())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache', type=Path)
    parser.add_argument('out', type=Path)
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    args.out.mkdir(parents=True, exist_ok=True)
    audit(args.cache,args.out)
