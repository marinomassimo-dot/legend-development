"""Independent annotation join and exact overlap in public data. VASCULAR_CACHE UCSC_CACHE OUT. See location369.md."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as Tree
import re
def sheet(src,idx):
    with ZipFile(src) as z:
        strings = [''.join(t.itertext()) for t in Tree.fromstring(z.read('xl/sharedStrings.xml'))]
        root=Tree.fromstring(z.read('xl/worksheets/sheet%d.xml'%idx))
    for row in root.findall('.//{*}row'):
        by={}
        for c in row.findall('{*}c'):
            v=c.findtext('{*}v')
            if v is not None:
                by[re.sub('[0-9]+','',c.get('r'))]=strings[int(v)] if c.get('t')=='s' else v
        if by:yield by

import sys,gzip,hashlib,csv,math
from functools import lru_cache
import numpy as np
from arms359 import load

PAIRS=[('Kcnj8','Abcc9'),('Kcnj11','Abcc8'),('Kcnj8','Abcc8'),('Kcnj11','Abcc9')]
OTHER='Mpst Cth Sqor Kcnq5 Kcnma1'.split()
TARGET='Kcnj8 Abcc9 Kcnj11 Abcc8'.split()+OTHER
MARKER='Pdgfrb Rgs5 Myh11 Acta2 Cldn5 Pecam1 Aif1 C1qa'.split()

def read(cache,allgenes=False):
    for line in Path(__file__).with_suffix('.sha256').read_text().splitlines():
        h,n=line.split()
        assert hashlib.sha256((cache/n).read_bytes()).hexdigest()==h,n
    items=list(sheet(cache/'annotation.xlsx',1))[1:]
    ad={d['A']:d for d in items}
    assert len(items)==len(ad)==4940
    fields={}
    with gzip.open(cache/'GSE98816_series_matrix.txt.gz','rt') as f:
        for r in csv.reader(f,delimiter='\t'):
            if r and r[0] in ('!Sample_description','!Sample_geo_accession','!Sample_title'):
                assert r[0] not in fields
                fields[r[0]]=r[1:]
    cols={}
    for d,g,t in zip(*(fields['!Sample_'+k] for k in ('description','geo_accession','title')),strict=True):
        assert ad[g]['B']==t and ad[g]['H']=='Brain' and d.startswith('processed data column: ')
        cols[d.split(': ')[1]]=g
    with gzip.open(cache/'GSE98816_Brain_samples_raw_read_counts_matrix.txt.gz','rt') as f:
        names=next(csv.reader([f.readline()],delimiter='\t'))[1:]
        n=len(names)
        assert len(set(names))==n==len(cols)==len(set(cols.values()))==3186
        groups=np.array([ad[cols[t]]['I'] for t in names])
        mice=np.array([ad[cols[t]]['D'] for t in names])
        plates=np.array([t.split('_')[0] for t in names])
        assert all(len(set(mice[plates==p]))==1 for p in set(plates))
        depth=np.zeros(n,dtype=np.int64)
        breadth=np.zeros(n,dtype=np.int64)
        data={}
        for line in f:
            name,r=line.split('\t',1)
            v=np.fromstring(r,sep='\t',dtype=np.int32)
            assert v.size==n and v.min()>=0
            name=name.strip('"')
            if name=='Sqrdl':name='Sqor'  # Mus musculus legacy symbol
            depth+=v
            breadth+=v>0
            if allgenes or name in TARGET+MARKER:
                assert name not in data,name
                data[name]=v
    assert min(depth)>0 and min(breadth)>0
    return data,groups,mice,plates,depth,breadth

@lru_cache(maxsize=40000)
def pmf(n,a,b):
    # conditional distribution on counts at fixed margins, including deterministic strata
    den=math.comb(n,b)
    return np.array([math.comb(a,k)*math.comb(n-a,b-k)/den for k in range(min(a,b)+1)])

def joint(x,y,st):
    size=np.bincount(st)
    a=np.bincount(st[x],minlength=len(size))
    b=np.bincount(st[y],minlength=len(size))
    positive=(a>0)&(b>0)
    dist=np.ones(1)
    for n,u,v in zip(size[positive],a[positive],b[positive]):
        dist=np.convolve(dist,pmf(int(n),int(u),int(v)))
    count=np.count_nonzero(x&y)
    expected=(a*b/size).sum()
    assert abs(dist.sum()-1)<1e-8 and abs(np.arange(len(dist))@dist-expected)<1e-7
    return [int(sum(x)),int(sum(y)),count,len(size),int(sum(positive&(a<size)&(b<size))),
            round(expected,5),float('%.6g'%min(1,dist[count:].sum())),float('%.6g'%min(1,dist[:count+1].sum()))]

def save(dst,names,rows):
    with dst.open('w')as f:
        put=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        put(names.split())
        for row in rows:
            assert len(names.split())==len(row)
            put(row)

def strat(cats,depth,q):
    b=np.searchsorted(np.quantile(depth,np.arange(1,q)/q),depth)
    return np.unique(np.column_stack([*cats,b]),axis=0,return_inverse=True)[1].ravel()

def assess(label,d,ix,cats,mouse,depth,breadth,tables):
    n=len(ix)
    if n==0:return
    q0=[*label,n,len(set(mouse[ix]))]
    for k in d:
        v=d[k][ix]
        tables[1].append([*q0,k,sum(v>0),int(sum(v)),float('%.6g'%(1e6*sum(v)/sum(depth[ix])))])
    settings=[('depth5',depth,1,5),('depth10',depth,1,10)]
    if breadth is not None:settings.extend([('breadth5',breadth,1,5),('floor10',depth,10,5)])
    for name,y,floor,q in settings:
        st=strat([j[ix] for j in cats],y[ix],q)
        pos={k:v[ix]>=floor for k,v in d.items()}
        for i,j in PAIRS:
            both=pos[i]&pos[j]
            vals=joint(pos[i],pos[j],st)
            tables[0].append([*q0,name,i,j,*vals,*[int(sum(both&pos[k])) for k in OTHER]])

def main(cache,uc,out):
    d,h,m,p,z,b=read(cache)
    tables=[[],[]]
    for t in sorted(set(h)):
        for j,k in enumerate(['all',*sorted(set(m[h==t]))]):
            ix=np.flatnonzero((h==t)&((m==k)|(j==0)))
            assess(['GSE98816',t,'all' if j==0 else 'source'+str(j)],d,ix,[p],m,z,b,tables)
    genes,labels,arm,z,x,m,_,cat,ctx,_,ex,inh,pv,_,_=load(uc)
    d={k:x[:,genes.index(k)] for k in TARGET}
    for t,flag in [('PV',pv&inh),('otherI',~pv&inh),('E',ex)]:
        for a,label in enumerate(labels):
            ix=np.flatnonzero(ctx&flag&(arm==a))
            assess(['cortical',t,label],d,ix,[cat[:,k] for k in [0,1,3]],m,z,None,tables)
    names='study population source cells sources '
    save(out/'location369.tsv',names+'match left right first second joint strata informative expected upper lower '+' '.join(OTHER),tables[0])
    save(out/'genes369.tsv',names+'gene detected counts cpm',tables[1])

if __name__=='__main__':main(*map(Path,sys.argv[1:]))
