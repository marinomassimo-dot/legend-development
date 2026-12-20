"""Aggregate checks on public comparison tables. Standard library only."""
import csv
from hashlib import sha256
import gzip
from math import log2
from pathlib import Path
import re
from statistics import mean
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile


def sheets(source, digest, index, keep=None):
    if sha256(source.read_bytes()).hexdigest()!=digest:
        raise ValueError(f'Unexpected file version: {source}')
    with ZipFile(source) as book:
        strings = [''.join(t.itertext()) for t in ET.fromstring(book.read('xl/sharedStrings.xml'))]
        with book.open(f'xl/worksheets/sheet{index}.xml') as stream:
            for _,r in ET.iterparse(stream,events=['end']):
                if not r.tag.endswith('}row'):
                    continue
                row = {}
                for c in r.findall('{*}c'):
                    col = c.get('r').rstrip('0123456789')
                    if keep is not None and col not in keep:
                        continue
                    v = c.findtext('{*}v')
                    if c.get('t')=='inlineStr':
                        v = ''.join(c.itertext())
                    if v is not None:
                        row[col] = strings[int(v)] if c.get('t')=='s' else v
                yield int(r.get('r')),row
                r.clear()


def workbooks(inputs):
    neurospheres = dict(sheets(inputs/'NIHMS1555635-supplement-Supplementary_Table_2.xlsx',
                              '452dbc85302b319a9f6e81870a2705df926463fec458152520992f72b86de390',1))
    row = neurospheres[232]
    assert row['B']=='Alpl' and row['A']=='ENSMUSG00000028766.10' and row['D']=='Down in KO'
    assert neurospheres[2]['E']=='Log2 FC' and neurospheres[2]['H']=='FDR'
    print('Hussain','Alpl',row['A'],row['E'],row['H'],sep='\t')
    file = inputs/'41598_2025_31224_MOESM3_ESM.xlsx'
    digest = 'e7c748ed02233cc210ba18caff551774bd88ba47f4cc95c12fca58b33d4ad10a'
    stage = {r['A']:r['C'] for i,r in sheets(file,digest,1,['A','C']) if 2<=i<=35}
    genes = {'IR':'ALPL','EHL':'NT5E','EUM':'PIGT','EYQ':'PNPO','ERC':'PDXK'}
    tab = dict(sheets(file,digest,2,{'A',*genes}))
    obs = [tab[i] for i in range(2,36)]
    assert len(stage)==len({r['A'] for r in obs})==34 and set(stage)=={r['A'] for r in obs}
    for col,name in genes.items():
        assert tab[1][col]==name
        for group in ['Development','Adult','Elderly']:
            vals = [float(r[col]) for r in obs if stage[r['A']]==group]
            print('Zhou',name,group,f'{sum(v>0 for v in vals)}/{len(vals)}',tab[36][col],sep='\t')


def transcripts(root):
    hashes = Path(__file__).parent.parent/'continuous_compounds/creatine/inputs.tsv'
    with hashes.open() as stream:
        expected = {r['filename']:r['sha256'] for r in csv.DictReader(stream,delimiter='\t')}
    def checked(f):
        assert sha256(f.read_bytes()).hexdigest()==expected[f.name]
        return gzip.open(f,'rt')
    genes = {}
    with checked(root/'reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz') as f:
        for h in f:
            if h.startswith('>') and ' gene_symbol:Alpl ' in h:
                genes[h[1:].split()[0]]=re.search(r'transcript_biotype:(\S+)',h)[1]
    main = 'ENSMUST00000030551.10'
    assert len(genes)==8 and genes[main]=='protein_coding'
    for geo in ['GSE158681','GSE158682']:
        path, = (root/'geo'/geo).glob('*TPM_Table.txt.gz')
        with checked(path) as f:
            rd = csv.reader(f,delimiter='\t')
            names = next(rd)[3:]
            obs = {r[0]:list(map(float,r[3:])) for r in rd if r[0] in genes}
        assert set(obs) == set(genes)
        tests = [('Syn-HPC','S_Ctrl_','S_KO_'),('Nestin-HPC','N_Ctrl_','N_KO_'),('null-HPC','WT_','KO_')]
        if geo == 'GSE158682':
            tests = [('Syn-CTX','CRTX_S_Ctrl_','CRTX_S_KO_')]
        for model,c,k in tests:
            a = [i for i,n in enumerate(names) if n.startswith(c)]
            b = [i for i,n in enumerate(names) if n.startswith(k)]
            for subset,ids in [('total',list(genes)),('coding',[g for g in genes if genes[g]=='protein_coding']),
                               ('major_record',[main])]:
                estimate = [log2(1+sum(obs[g][i] for g in ids)) for i in range(len(names))]
                def effect(drop=None):
                    return mean(estimate[i] for i in b if i!=drop)-mean(estimate[i] for i in a if i!=drop)
                omit = [effect(i) for i in a+b]
                print(model,subset,*(f'{x:.5f}' for x in (effect(),min(omit),max(omit))),sep='\t')


if __name__ == '__main__':
    workbooks(Path(sys.argv[1]))
    transcripts(Path(sys.argv[2]))
