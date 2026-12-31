"""Public GSE104323 and GSE95315. Developmental cell selection and source checks, not genotypes."""
import gzip,sys,csv,hashlib
import numpy as np
from pathlib import Path
from collections import Counter

TARGET='Kcnj8 Abcc9 Atp13a5 Cspg4 Kcnj11 Abcc8 Kcnq5 Gpx1 Mpst Cth Sqor Pdgfrb Rgs5 Anpep Vtn Mcam Myh11 Tagln Cldn5 Pecam1 Esam Olig1 Olig2 Sox10 Pdgfra Gad1 Gad2 Slc17a7 Slc32a1 Syt1 Cck Acan Nptx2 Panx1 Adora2a Adora1 Wwox'.split()

def read(cache,study):
    f,=cache.glob(study+'_10X*gz')
    with gzip.open(f,'rt')as s:
        cols=s.readline().strip().split('\t')[1:]
        n=len(cols)
        assert len(set(cols))==n
        if study=='GSE104323':
            with gzip.open(next(cache.glob(study+'_metadata*gz')),'rt')as m:
                rows=[r for r in list(csv.reader(m,delimiter='\t'))[1:]if r and r[0].strip()]
            ann={r[0]:(r[3],r[4],r[6]) for r in rows}
            assert n==len(ann)==len(rows)==24185 and set(cols)==set(ann)
            strain,age,label=map(np.array,zip(*(ann[k]for k in cols)))
        else:
            assert n==5454,n
            age=np.array(['P'+x.rstrip('*') for x in s.readline().strip().split('\t')[1:]])
            label=np.array(s.readline().strip().split('\t')[1:])
            strain=np.array(['unsplit']*n)
        assert len(age)==len(label)==n
        x={}
        z=np.zeros(n,dtype='int64')
        for line in s:
            if not line.strip():continue
            g,v=line.split('\t',1)
            if g=='Sqrdl':g='Sqor'
            a=np.fromstring(v,dtype='int32',sep='\t')
            assert len(a)==n and a.min()>=0,g
            z+=a
            if g in TARGET:
                assert g not in x
                x[g]=a
        assert min(z)>0
    return x,z,strain,age,label,np.array(['_'.join(k.split('_')[:2]) for k in cols])

def save(dst,names,rows):
    with dst.open('w')as f:
        put=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        put(names.split())
        for row in rows:
            assert len(names.split())==len(row)
            put(row)

def run(cache,out):
    for line in Path(__file__).with_suffix('.sha256').read_text().splitlines():
        h,f=line.split()
        assert hashlib.sha256((cache/f).read_bytes()).hexdigest()==h
    rows=[];origin=[];source=[]
    for study in ('GSE104323','GSE95315'):
        x,z,strain,age,label,batch=read(cache,study)
        print(study,'missing',sorted(set(TARGET)-set(x)),flush=True)
        assert not set(TARGET[:4])-set(x)
        def detect(s):return sum(x[k]>0 for k in s.split())
        mural=detect('Pdgfrb Rgs5 Anpep Vtn Mcam')
        ec=detect('Cldn5 Pecam1 Esam')
        ol=detect('Olig1 Olig2 Sox10 Pdgfra')
        ne=detect('Gad1 Gad2 Slc17a7 Slc32a1 Syt1')
        picks={'inclusive':mural>=2,'primary':(mural>=2)&(ec<2)&(ol<2)&(ne<2),
               'strict':(mural>=3)&(ec==0)&(ol==0)&(ne==0)}
        if study=='GSE95315':picks['label']=label=='Pericytes'
        for pop in ['all',*sorted(set(label))]:
            flag=label==pop if pop!='all'else z>0
            origin.append([study,pop,flag.sum(),sum(flag&picks['primary']),*[int(x[k][flag].sum())for k in TARGET[:4]],*[sum(x[k][flag]>0)for k in TARGET[:4]]])
        for mark,flag in picks.items():
            for aa in sorted(set(age)):
                use=flag&(age==aa)
                n=use.sum()
                pre=[study,mark,strain[age==aa][0],aa,n,len(set(batch[use])),int(z[use].sum())]
                if not n:
                    rows.append([*pre,0,0,0,0,0,0,0,0,0,'NA']);continue
                k,a,t,c=[x[g][use] for g in TARGET[:4]]
                rows.append([*pre,*[int(j.sum())for j in (k,a,t,c)],*[sum(j>0)for j in (k,a,t,c)],sum((k>0)&(a>0)),round(k.sum()/a.sum(),6) if a.sum() else 'NA'])
                for g in TARGET:
                    if g in x:
                        source.append([*pre,g,sum(x[g][use]>0),int(x[g][use].sum()),round(1e6*int(x[g][use].sum())/int(z[use].sum()),4)])
    first='study selection strain age n barcode_prefixes total '
    save(out/'ages372.tsv',first+'Kcnj8 Abcc9 Atp13a5 Cspg4 nK nA nT nC both K_to_A',rows)
    save(out/'origin372.tsv','study original cells primary Kcnj8 Abcc9 Atp13a5 Cspg4 nK nA nT nC',origin)
    save(out/'genes372.tsv',first+'gene detected counts cpm',source)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
