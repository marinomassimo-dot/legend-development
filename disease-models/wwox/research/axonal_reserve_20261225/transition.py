"""Public contrast audit. Compare directions, not raw scales across studies."""
import argparse
import csv
import gzip
import json
import hashlib
from pathlib import Path
import re
import urllib.request
from itertools import combinations
import numpy as np
from pv_transfer import save

D=Path(__file__).parent
FILES=['GSE215425_processed_data.csv.gz','GSE241219_exprMatrix.tsv.gz','GSE319769_raw_counts_All_Samples.txt.gz']
PANEL=('Npy Pvalb Npy1r Npy2r Npy5r Gad1 Gad2 Slc32a1 Sst Kcnc1 Kcnc2 Gabra1 Gphn Acan '
       'Fos Arc Egr1 Npas4 Nptx2 Sarm1 Slc25a51 Nmnat2 Ckb Nadk2 Nadk Slc6a8 Ckmt1 '
       'Nampt Nmrk1 Slc16a7 Mpc1 Mpc2 Sirt3 Slc7a11 Slc1a2 Slc1a3 Atp1a2 Slc12a5 '
       'Slc12a2 Slc17a7 Camk2a Syn1 Syt1 Snap25 Map2 Rbfox3 Dcx Sox11 Prox1 Gfap Aif1 '
       'Aldh1l1 Aqp4 Olig2 Mbp').split()


def inputs(path):
    path.mkdir(exist_ok=True,parents=True)
    for fname in FILES:
        g=fname.split('_')[0]
        for kind,name in [('matrix',g+'_series_matrix.txt.gz'),('suppl',fname)]:
            p=path/name
            if not p.exists():
                url=f'https://ftp.ncbi.nlm.nih.gov/geo/series/{g[:-3]}nnn/{g}/{kind}/{name}'
                with urllib.request.urlopen(url,timeout=120) as u:
                    blob=u.read()
                if blob[:2]!=b'\x1f\x8b':raise ValueError(name)
                p.write_bytes(blob)
            yield hashlib.sha256(p.read_bytes()).hexdigest()+' '+name


def read(path,series,idmap):
    def rows(name):
        with gzip.open(path/name,'rt') as f:
            yield from csv.reader(f,delimiter='\t')
    meta={r[0]:r[1:] for r in rows(series+'_series_matrix.txt.gz') if r and r[0] in ('!Sample_title','!Sample_description')}
    data=rows(next(g for g in FILES if g.startswith(series)))
    titles=meta['!Sample_title']
    header=next(data)
    if series=='GSE215425':
        names=header[2:]
        table=list(data)
        genes=[row[1] for row in table]
        for row in table:
            if row[1] in PANEL:
                assert genes.count(row[1])==1
                idmap[row[0].split('.')[0]]=row[1]
        contrast={region:([i for i,n in enumerate(names) if n.startswith(region+'_')],4 if region=='CB' else 5)
                  for region in ['PFC','HPC','CTX','CB']}
        values=np.array([row[2:] for row in table],float)
    else:
        table=list(data)
        values=np.array([row[1:] for row in table],float)
        if series=='GSE241219':
            indices=meta['!Sample_description']
            assert len(set(indices))==len(indices)==len(header)-1
            names=[titles[indices.index(v)] for v in header[1:]]
            genes=[idmap.get(row[0].split('.')[0],'') for row in table]
            contrast={hour:([i for condition in ['untreated','treated'] for i,t in enumerate(names)
                              if f', {condition}, {hour},' in t],3) for hour in ['12h','36h','72h']}
        else:
            names=header
            genes=[row[0] for row in table]
            contrast={str(day)+'d':([i for label in ('iasl','iaka') for i,t in enumerate(names)
                                    if t.startswith(label+str(day)+'_')],6) for day in [3,7,14]}
    assert sorted(names)==sorted(titles)
    assert np.min(values)>=0 and values.shape==(len(genes),len(names))
    lookup={g:genes.index(g) for g in PANEL if genes.count(g)==1}
    for model,(ix,m) in contrast.items():
        assert len(ix)==(2*m if model!='CB' else 7)
        sex=None
        if series=='GSE215425':
            assert all(('WT/WT' if j<m else 'P47T/P47T') in names[i] for j,i in enumerate(ix))
            sex=np.array([names[i].split('_')[-1][0] for i in ix])
        yield model,values[:,ix],np.arange(len(ix))>=m,lookup,sex


def summarize(series,model,mat,loss,lookup,sex):
    pos=mat.min(1)>0
    z=np.log2(mat[pos])
    size=np.log2(np.median(2**(z-z.mean(1,keepdims=True)),axis=0))
    log={g:np.log2(mat[j])-size for g,j in lookup.items() if pos[j]}
    tests={g:v for g,v in log.items()}
    for top,bottom in [('Npy','Pvalb'),('Npy','Gad1 Gad2 Slc32a1'),('Pvalb','Gad1 Gad2 Slc32a1'),
                       ('Npy2r','Npy1r'),('Ckb','Nadk2'),('Slc7a11','Slc1a2'),('Ckb','Nadk'),
                       ('Nmnat2','Sarm1'),('Nmnat2','Syn1 Syt1 Snap25 Map2')]:
        if all(g in log for g in [top]+bottom.split()):
            tests[top+'/'+bottom.replace(' ','_')]=log[top]-np.mean([log[g]for g in bottom.split()],axis=0)
    # Contrasts under fixed size factors. Equal weight for each sex in the sensitivity statistic.
    def effect(v,ko,keep):
        if sex is None:
            return v[ko&keep].mean()-v[~ko&keep].mean()
        return np.mean([v[ko&keep&(sex==s)].mean()-v[~ko&keep&(sex==s)].mean() for s in ['M','F']])
    allin=np.ones(len(loss),bool)
    perms=[]
    for ix in combinations(range(len(loss)),int(loss.sum())):
        p=np.zeros(len(loss),bool)
        p[list(ix)]=True
        if sex is None or sum(p&(sex=='M'))==sum(loss&(sex=='M')):
            perms.append(p)
    coeff=[]
    for p in perms:
        factors=[allin] if sex is None else [sex=='M',sex=='F']
        coeff.append(np.mean([(p&s)/(p&s).sum()-(~p&s)/(~p&s).sum() for s in factors],axis=0))
    coeff=np.array(coeff)
    for g,v in tests.items():
        x=v[loss].mean()-v[~loss].mean()
        observed=effect(v,loss,allin)
        tail=int((np.abs(coeff@v)>=abs(observed)-1e-10).sum())
        loo=[]
        for j in range(len(loss)):
            ok=np.arange(len(loss))!=j
            loo.append(v[loss&ok].mean()-v[~loss&ok].mean())
        raw=2**((v+size)[loss].mean()-(v+size)[~loss].mean()) if g in log else 'NA'
        minct=int(mat[lookup[g]].min()) if g in log else 'NA'
        yield [series,model,int((~loss).sum()),int(loss.sum()),g,minct,raw,2**x,2**min(loo),2**max(loo),
               2**observed,tail,len(perms),int(pos.sum())]


def main(path,out):
    inputs_now=list(inputs(path))
    if not out:
        print('\n'.join(inputs_now))
        return
    if inputs_now!=(D/'transition.sha256').read_text().splitlines():
        raise ValueError('Check GEO release or input integrity')
    rows=[]
    idmap={}
    for file in FILES:
        series=file.split('_')[0]
        for block in read(path,series,idmap):
            rows.extend(summarize(series,*block))
    save(out/'transition.tsv','study region_or_time ctrl loss measure min_count raw_fold fold omit_min omit_max stratified_fold tail allocations size_genes',rows)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs',type=Path)
    parser.add_argument('output',type=Path,nargs='?')
    args=parser.parse_args()
    main(args.inputs,args.output)
