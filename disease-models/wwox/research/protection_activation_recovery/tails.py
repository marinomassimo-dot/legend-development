"""Audit existing annotated mouse GIRK2 transcripts against published reference proteins."""
from pathlib import Path
import sys
import gzip
import hashlib
from itertools import product
import numpy as np
from split import read,save
import pairtime

REF={'NP_001020755':'GIRK2a','NP_034736':'GIRK2c'}
GENES='Kcnj3 Kcnj6 Kcnj9 Hcn1 Hcn2 Hcn3 Hcn4 Kctd12 Kctd16 Gabbr1 Gabbr2 Adora1 Kcnq2 Kcnq3'.split()
CODE=dict(zip(map(''.join,product('TCAG',repeat=3)),
              'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'))

def assignment(path,folder,out):
    proteins={}
    for accession,tag in REF.items():
        lines=(folder/(accession+'.fa')).read_text().splitlines()
        assert lines[0].startswith('>'+accession+'.')
        proteins[tag]=(lines[0].split()[0][1:],''.join(lines[1:]))
    tx={}
    with gzip.open(next((path/'files/reference_ensembl_r92').glob('*cdna*fa.gz')),'rt') as f:
        keep=False
        for line in f:
            if line.startswith('>'):
                keep='gene_symbol:Kcnj6 ' in line
                if keep:
                    name=line[1:].split()[0]
                    tx[name]=''
            elif keep:tx[name]+=line.strip().upper()
    rows=[]
    hits={}
    for name,seq in sorted(tx.items()):
        found=[]
        for frame in range(3):
            aa=''.join(CODE.get(seq[i:i+3],'X') for i in range(frame,len(seq)-2,3))
            for tag,(accession,p) in proteins.items():
                j=aa.find(p+'*')
                if j>=0:found.append((tag,accession,len(p),3*j+frame+1,hashlib.sha256(p.encode()).hexdigest()))
        assert len(found)<=1
        if found:hits[found[0][0]]=name.split('.')[0]
        rows.append([name,len(seq),*(found[0] if found else ['other','NA','NA','NA','NA'])])
    save(out/'tails_mapping.tsv','transcript bases label refseq aa start_1based protein_sha256',rows)
    assert len(hits)==2,hits
    return hits

def profiles(path,out,hits):
    rows=[]
    for ac,ko,x in read(path,GENES):
        def gene(key,pc=False):
            return sum(y for g,k,y in x.values() if g==key and (not pc or k=='protein_coding'))
        a,c=[x[hits[k]][2] for k in ('GIRK2a','GIRK2c')]
        def contrast(v,i=-1):
            assert min(v)>0
            use=np.arange(len(v))!=i
            return np.exp(np.mean(np.log(v[ko&use]))-np.mean(np.log(v[(~ko)&use])))
        for name,v in {'a':a,'c':c,'c/a':c/a,'c_share':c/(a+c),'total':gene('Kcnj6'),
                       'a+c':a+c,'Hcn2':gene('Hcn2'),'all_ratio':gene('Kcnj6')/gene('Hcn2'),
                       'complete_ratio':gene('Kcnj6',True)/gene('Hcn2',True),
                       'GIRK1/GIRK2':gene('Kcnj3')/gene('Kcnj6')}.items():
            drop=[contrast(v,i) for i in range(len(v))]
            rows.append([ac,name,len(v)-sum(ko),sum(ko),np.mean(v[~ko]),np.mean(v[ko]),contrast(v),min(drop),max(drop)])
    save(out/'tails.tsv','gse metric ctrl ko ctrl_mean ko_mean fold low high',rows)

def relative(y,k):
    log=np.log2(y[y.min(1)>0])
    offset=np.log2(np.median(2**(log-log.mean(1,keepdims=True)),axis=0))
    raw={g:np.log2(y[k[g]])-offset for g in GENES if g in k and min(y[k[g]])>0}
    for a,b in [('Kcnj6','Hcn2'),('Kcnj3','Hcn2'),('Kcnj6','Hcn1'),('Kcnj3','Kcnj6'),('Kctd12','Kctd16')]:
        if a in raw and b in raw:raw[a+'/'+b]=raw[a]-raw[b]
    return raw

if __name__=='__main__':
    refs,cache,out=map(Path,sys.argv[1:])
    hits=assignment(Path('.'),refs,out)
    profiles(Path('.'),out,hits)
    pairtime.contrasts=relative
    pairtime.GENES=GENES
    import tempfile
    with tempfile.TemporaryDirectory(dir=out) as folder:
        pairtime.calc(cache,Path(folder))
        (Path(folder)/'pairtime.tsv').replace(out/'tails_transfer.tsv')
