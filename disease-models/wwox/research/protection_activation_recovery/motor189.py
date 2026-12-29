"""Reconcile released mouse M1 counts and features. Only aggregate outputs."""
from pathlib import Path
import numpy as np
from iso181 import digest,write_table
import csv,gzip,sys
from collections import Counter

wanted='Cacna1g Kcnc2 Ckb Ckmt1 Kcnc1 Slc6a8 Kcnj11 Hcn2 Kcnj6 Kcnq2'.split()
labels={'SFA':'Spike frequency adaptation','ISI':'ISI adaptation index',
        'ISIm':'ISI average adaptation index','Max':'Max number of APs',
        'Width':'AP width (ms)','Burst':'Burstiness','Rheo':'Rheobase (pA)',
        'Sag':'Sag ratio','AP':'AP amplitude adaptation index','Wild':'Wildness'}

def read(cache,mode='room',genes=wanted,check=True):
    ext='' if mode=='room' else '_phys_temp'
    paths={k:cache/(k+ext+s) for k,s in [('ephys_features','.csv'),('meta_data','.csv'),
           ('exon_counts','.csv.gz'),('intron_counts','.csv.gz')]}
    sig=Path(__file__).with_name('motor189.sha256')
    if check and not ext:
        for l in sig.read_text().splitlines():
            h,k=l.split()
            assert digest(cache/k)==h,k
    def indexed(k,column,delimiter):
        with paths[k].open() as f:
            a=list(csv.DictReader(f,delimiter=delimiter))
        data={r[column]:r for r in a}
        assert len(a)==len(data)
        return data
    m=indexed('meta_data','Cell','\t')
    e=indexed('ephys_features','cell id',',')
    ids=[i for i in m if i in e and m[i]['RNA family'] in ('Sst','Pvalb') and not m[i]['Exclusion reasons']]
    factors={k:np.array([m[i][k]for i in ids]) for k in ['Mouse','RNA type','RNA family','Mouse age','RNA type confidence','Number of genes detected','Sequencing batch','Inferred layer']}
    Y={k:np.array([float(e[i][column] or 'nan') for i in ids]) for k,column in labels.items()}
    blocks=[]
    for src in ('exon_counts','intron_counts'):
        with gzip.open(paths[src],'rt') as f:
            cells=next(f).rstrip().split(',')[1:]
            assert len(cells)==len(set(cells))
            loc=[cells.index(i) for i in ids]
            obs={}
            lib=np.zeros(len(loc))
            for line in f:
                k,text=line.split(',',1)
                a=np.fromstring(text,sep=',',dtype=np.int64)
                assert a.size==len(cells)
                lib+=a[loc]
                if genes is None or k in genes:
                    assert k not in obs,k
                    obs[k]=a[loc]
            if genes:assert set(genes)<=obs.keys(),set(genes)-obs.keys()
            blocks.append((obs,lib))
    return ids,factors,Y,blocks

def expression(blocks,source):
    (ex,a),(it,b)=blocks
    if source=='exon':return ex,a
    if source=='intron':return it,b
    return {k:ex.get(k,0)+it.get(k,0) for k in ex.keys()|it.keys()},a+b

def codes(f):
    return np.eye(len(set(f)))[np.unique(f,return_inverse=True)[1]]

def design(fa,l,ids,model):
    b=[np.ones((len(l),1))]
    if model!='group':
        b.append(codes(fa['RNA type']))
    if 'mouse' in model:
        b.append(codes(fa['Mouse']))
    if 'qc' in model:
        for q in (np.log(l),np.log(fa['Number of genes detected'].astype(float)),fa['RNA type confidence'].astype(float)):
            b.append(q[:,None])
    return np.hstack(b)[ids]

def project(A):
    U,s,V=np.linalg.svd(A,full_matrices=False)
    return U[:,s>s[0]*1.e-10]

def analyze(cache,out):
    ids,fa,y,blocks=read(cache)
    rows=[]
    for family in ['Sst','Pvalb']:
        for source in ['exon','total','intron']:
            counts,lib=expression(blocks,source)
            x={k:np.log2(1+1e6*counts[k]/lib) for k in wanted}
            ck=counts['Ckb']*counts['Ckmt1']>0
            x['ratio']=np.full(len(ids),np.nan)
            x['ratio'][ck]=np.log2(counts['Ckb'][ck]/counts['Ckmt1'][ck])
            for name in y:
                for subset in ['all','positive_pair']:
                    cols=(wanted if subset=='all' else ['ratio'])
                    mask=(fa['RNA family']==family)&np.isfinite(y[name])
                    if subset!='all':mask&=ck
                    nums=[mask.sum(),len(set(fa['Mouse'][mask])),len(set(fa['RNA type'][mask]))]
                    mat=np.array([y[name][mask]]+[x[k][mask]for k in cols]).T
                    for mode in ('group','type','type_qc','type_mouse','type_mouse_qc'):
                        u=project(design(fa,lib,mask,mode))
                        z=mat-u@(u.T@mat)
                        for j,k in enumerate(cols,1):
                            v,t=z[:,0],z[:,j]
                            if np.linalg.norm(t)*np.linalg.norm(v)<1.e-9:continue
                            corr=np.corrcoef(t,v)[0,1]
                            beta=(t@v)/(t@t)
                            err=v-beta*t
                            cl=np.bincount(np.unique(fa['Mouse'][mask],return_inverse=True)[1],weights=t*err)
                            se=np.linalg.norm(cl)/(t@t)
                            rows.append([family,source,k,name,mode,*nums,nums[0]-u.shape[1]-1,
                                         (x[k][mask]!=0).sum() if k!='ratio' else mask.sum(),
                                         *[round(a,6)for a in (corr,beta,se)]])
    write_table(out/'motor189.tsv','family source gene target control cells mice types df detected partial_r slope mouse_CR0',rows)
if __name__=='__main__':analyze(*map(Path,sys.argv[1:]))
