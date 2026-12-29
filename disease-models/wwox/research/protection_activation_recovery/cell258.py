"""Public LR_annotTranscripts_byCT, source f2e7efb285f6df0264ffcb3946553416e4f1986f.
Input folder has the three compressed files and all M21 annotation rows for ENSMUSG00000060961.
"""
import csv,gzip,hashlib,sys,re
from collections import defaultdict
from pathlib import Path
import numpy as np
from interaction249 import dump
files={'matrix.mtx.gz':'4049b8aa1c55fbce4cde785765d6b7c8bc00fabb6ad65aeb55f98c7b2261d98a',
'features.tsv.gz':'062ac773a38ad39cda7b952c9bbf54120416f8a70dd41e69f3c1db0523d46bae',
'barcodes.tsv.gz':'e9755c409e5a48aca2911850a7805707ce7e39eb70edbebed294bc1a7b8a59c8',
'gencode.vM21.Slc4a4.gtf':'11a3907524af87ea606c533cbcc8aa3dea6e9d58036f9a771b169a96b368be55'}
def topology(source,out):
    paths=defaultdict(list);cds=defaultdict(list);ids={}
    for line in (source/'gencode.vM21.Slc4a4.gtf').read_text().splitlines():
        p=line.split('\t')
        if p[2] not in ('exon','CDS'):continue
        name=p[8].split('transcript_name "')[1].split('"')[0]
        ids[name]=p[8].split('transcript_id "')[1].split('"')[0].split('.')[0]
        (cds if p[2]=='CDS' else paths)[name].append(tuple(map(int,p[3:5])))
    lists=defaultdict(list)
    for k,path in paths.items():
        for (_,l),(r,_) in zip(sorted(path),sorted(path)[1:]):
            lists[l,r].append(k)
    with Path(__file__).with_name('paths257.tsv').open()as f:
        for i in csv.DictReader(f,delimiter='\t'):
            assert ids[i['symbol']]==i['ensembl']
            assert i['CDS_GRCm38_92']==(','.join('%d-%d'%v for v in sorted(cds[i['symbol']])) or 'NA')
    assert lists[89228987,89234797]==['Slc4a4-208']
    assert set(lists[89234876,89235507])=={'Slc4a4-207','Slc4a4-208'}
    dump(out/'joins258.tsv','donor_end acceptor_start n models',[[l,r,len(k),','.join(sorted(k))] for (l,r),k in sorted(lists.items())])
def ratio(x,y):return x/y if y else np.nan
def matrix(src):
    with gzip.open(src/'features.tsv.gz','rt')as f:genes=[line.strip().split('\t')for line in f]
    with gzip.open(src/'barcodes.tsv.gz','rt')as f:cols=[line.strip().split('::')for line in f]
    target={i+1:int(name[-3:])-201 for i,(ident,name) in enumerate(genes)if ident.startswith('ENSMUSG00000060961.')}
    assert set(target.values())==set(range(8))-{4}
    totals=np.zeros(len(cols));z=np.zeros((len(cols),8))
    with gzip.open(src/'matrix.mtx.gz','rb')as f:
        assert b'MatrixMarket' in next(f)
        a,b,n=map(int,next(f).split());assert (a,b)==(len(genes),len(cols))
        for idx,line in enumerate(f):
            i,j,v=line.split();i=int(i);j=int(j)-1;v=float(v)
            totals[j]+=v
            if i in target:z[j,target[i]]+=v
        assert idx+1==n
    return cols,totals,z
def run(src,o):
    for k,h in files.items():
        with (src/k).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==h
    topology(src,o)
    cols,totals,z=matrix(src)
    keys=defaultdict(list)
    for j,(age,animal,reg,major,mid,sub) in enumerate(cols):
        if reg not in ['VisCortex','Hippocampus']:continue
        if sub=='Astrocytes':keep='Astro'
        elif mid=='ExciteNeuron':keep=sub if reg=='Hippocampus'else 'ExciteCx'
        elif mid=='InhibNeuron'and sub=='InhibNeuron':keep='Inhib'
        else:continue
        keys[age,animal,reg,keep].append(j)
    summary=[];contrasts=[];ratios={}
    for k,ix in sorted(keys.items()):
        r=z[ix].sum(0);b,c=r[6:];w=r.sum();n=totals[ix].sum()
        ratios[k]=[ratio(c,b+c),ratio(c,w),ratio(w*1e6,n)]
        summary.append([*k,len(ix),n,*r[:4],*r[5:],*ratios[k]])
    for (a,i,r,t),v in ratios.items():
        if t=='Astro':continue
        s=ratios[a,i,r,'Astro']
        contrasts.append([a,i,r,t,s[0]-v[0],s[1]-v[1],s[2],v[2],ratio(s[2],v[2])])
    dump(o/'lr258.tsv','age animal region class columns total t201 t202 t203 t204 t206 B207 C208 C_over_BC C_over_all gene_per_million',summary)
    dump(o/'paired258.tsv','age animal region comparison astro_minus_comparison_C_BC astro_minus_comparison_C_all astro_pm comparison_pm astro_over_comparison',contrasts)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
