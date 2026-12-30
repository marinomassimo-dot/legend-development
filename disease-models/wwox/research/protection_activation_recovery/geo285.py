"""Public mouse assays GSE256441 and GSE256442. From root, python3 geo285.py CACHE OUT.
Retrieve only the two GEO processed *_RAW.tar files, ENCODE ENCFF547MET.bed.gz and GRCm38 release-92 cDNA.
NumPy and SciPy. No extracted members or per-cell exports.
"""
import gzip,io,sys,hashlib,tarfile,re,collections,bisect
from pathlib import Path
import numpy as np
from interaction249 import dump
F=Path('files/reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz')
def check(p,h):assert hashlib.sha256(p.read_bytes()).hexdigest()==h
T=['Wwox','Syt2','Cplx1','Pvalb','Ppargc1a','Mef2c','Esrrg','Nefh','Klf5','Kcnc1','Bcan','Gad1','Slc6a1','Sst','Erbb4','Syt1','Snap25','Pclo','Slc32a1','Gad2','Lhx6']
def coding():
    check(F,'7d2fcb0cbe069c08eff61a77a056f76baadad5f112dcc4e9dd7888832084e3e7')
    g=collections.defaultdict(list)
    with gzip.open(F,'rt')as f:
        for l in f:
            if not l.startswith('>') or 'transcript_biotype:protein_coding ' not in l:continue
            n=re.search('gene_symbol:(\\S+)',l)
            v=re.search('chromosome:GRCm38:([0-9XY]+):(\\d+):(\\d+):(-?1) ',l)
            if n and v:
                a,b=int(v[2])-1,int(v[3]);g[n[1]].append(('chr'+v[1],a,b,a if v[4]=='1' else b-1))
    return {k:(z[0][0],min(p[1] for p in z),max(p[2]for p in z),sorted(set(p[3]for p in z))) for k,z in g.items()if len(set(p[0]for p in z))==1}
def overlap(x,y):
    # Both input interval series must be disjoint.
    i=j=0;r=[]
    while i<len(x) and j<len(y):
        a,b=x[i];c,d=y[j]
        if a<d and b>c:r.append((max(a,c),min(b,d)))
        if b<=d:i+=1
        else:j+=1
    return r
def clean(x):
    z=[]
    for a,b in sorted(x):
        if z and a<z[-1][1]:z[-1]=(z[-1][0],max(z[-1][1],b))
        else:z.append((a,b))
    return z
def tracks(cache):
    p=cache/'GSE256442_RAW.tar';check(p,'1170ef287af0b649b0e8f48dcdd2c1cf324f77bfa2132955266577471fef8af5')
    black=cache/'ENCFF547MET.bed.gz'
    check(black,'8cc8a1b3bea1741030e9144785d63dd58acb39f72d71ac47298c0b78328acac9')
    excluded=collections.defaultdict(list)
    for row in gzip.open(black,'rt'):
        c,a,b,*_=row.split()
        excluded[c].append((int(a),int(b)))
    for c in excluded:excluded[c]=clean(excluded[c])
    z=[]
    with tarfile.open(p)as t:
        for name in sorted(t.getnames()):
            hits=collections.defaultdict(list)
            for row in gzip.decompress(t.extractfile(name).read()).decode().splitlines():
                chrom,a,b,*_=row.split()
                a,b=int(a),int(b)
                ban=excluded[chrom]
                j=bisect.bisect_left(ban,(b,0))
                if j==0 or ban[j-1][1]<=a:hits[chrom].append((a,b))
            z.append({c:clean(v)for c,v in hits.items()})
    assert len(z)==3
    for i,j in [(0,1),(3,2)]:z.append({c:overlap(v,z[j].get(c,[]))for c,v in z[i].items()})
    return z
def positions(cache,out):
    gs=coding()
    mat=[];controls=[];local=[];items=list(gs);idx=items.index('Wwox')
    length=np.array([b-a for c,a,b,starts in gs.values()]);ntss=np.array([len(st)for c,a,b,st in gs.values()])
    for label,track in zip(['PGC1','PGC2','ERRg','PGC_shared','common'],tracks(cache)):
        X=[]
        for gene,(c,a,b,st) in gs.items():
            z=track.get(c,[])
            i=bisect.bisect_left(z,(a,0));j=bisect.bisect_left(z,(b,0))
            count=j-i+int(i>0 and z[i-1][1]>a)
            near=[]
            for p in st:
                u=bisect.bisect_right(z,(p,10**13))
                if u>0:near.append(max(0,p-z[u-1][1]+1))
                if u<len(z):near.append(z[u][0]-p)
            near=min(near,default=np.inf)
            hits=sum(max(0,min(b,y)-max(a,x)) for x,y in z[max(0,i-1):j])
            X.append([count,near,hits/(b-a)])
            if gene=='Wwox':
                for p in st:
                    f=min(z,key=lambda q:max(0,q[0]-p,p-q[1]+1))
                    genes=[k for k,(chrom,_,_,starts) in gs.items() if chrom==c and any(f[0]-3000<=s<f[1]+3000 for s in starts)]
                    local.append([label,c,p,*f,max(0,f[0]-p,p-f[1]+1),','.join(sorted(genes))or '-'])
            if gene in T:mat.append([gene,label,c,b-a,len(st),count,hits,near,*[int(near<=t)for t in (1000,3000,10000)]])
        X=np.array(X)
        for lo,hi in [(.5,2),(.25,4)]:
            use=(length>=lo*length[idx])&(length<=hi*length[idx])&(ntss>=ntss[idx]/2)&(ntss<=ntss[idx]*2)&(np.arange(len(gs))!=idx)
            v=X[use]
            controls.append([label,lo,hi,len(v),int(sum(v[:,0]>=X[idx,0])),int(sum(v[:,2]>=X[idx,2])),int(sum(v[:,1]<=X[idx,1])),int(sum(v[:,1]<=3000))])
    dump(out/'peaks285.tsv','gene track chrom length starts body_intervals body_bp nearest_start_bp within_1k within_3k within_10k',mat)
    dump(out/'local285.tsv','track chrom start0 peak_start0 peak_end_exclusive gap coding_nearby',local)
    dump(out/'span285.tsv','track lo hi n count_ge_Wwox frac_ge_Wwox distance_le_Wwox within_3k',controls)

def arrays(cache):
    from scipy.io import mmread
    p=cache/'GSE256441_RAW.tar';check(p,'051ff7d271fd49daaaf73bbf35e65b28e32c728dd446ba0c3663256679a51886')
    with tarfile.open(p)as t:
        for name in sorted(f for f in t.getnames()if 'matrix.mtx' in f):
            batch=int(name.split('batch')[1][0])
            group='control' if '_control_' in name else 'mutant'
            genes=[r.split('\t')[1]for r in gzip.decompress(t.extractfile(name.replace('matrix.mtx','features.tsv')).read()).decode().splitlines()]
            from scipy.sparse import csr_matrix
            mat=csr_matrix(mmread(io.BytesIO(gzip.decompress(t.extractfile(name).read())),spmatrix=False))
            assert len(genes)==mat.shape[0]
            yield group,batch,genes,mat
def analyses(cache,out):
    records=[];rows=collections.defaultdict(list);masks=collections.defaultdict(list)
    for group,batch,g,M in arrays(cache):
        def get(k):
            assert g.count(k)==1
            return M[g.index(k)].toarray().ravel()
        d=M.sum(0).A1
        x=M.getnnz(0)
        mt=M[[i for i,k in enumerate(g)if k.startswith('mt-')]].sum(0).A1/d
        G=get('Gad1')+get('Gad2')
        s=get('Sst')
        h=(d>=500)&(x>=300)&(mt<.15)&(G>0)
        alt=h&(x>=1000)&(mt<.10)&(get('Slc32a1')>0)
        pane=np.array([get(k)for k in T])
        for name,use in [('all',d>0),('GAD',h),('Sst0',h&(s==0)),('Sst1',h&(s>0)),('tight',alt),('tight0',alt&(s==0)),('Pvalb',h&(get('Pvalb')>0))]:
            assert use.sum()>0
            den=lambda a: a[use].sum()
            data=[group,batch,name,use.sum(),den(d)]
            masks[name].append((d[use],mt[use],pane[:,use].T))
            ww=pane[0,use]
            records.append([*data,ww.sum(),(ww>0).sum(),np.median(d[use]),np.mean(mt[use]),*[int(den(a))for a in pane[1:]]])
            for k,raw in zip(T,pane):
                vals=raw[use]
                rows[name,k].append([vals.sum()/den(d)*1e6,(vals/d[use]).mean()*1e6,(vals>0).mean(),vals.sum()/den(G)*1000])
    dump(out/'library285.tsv','arm batch subset cells depth Wwox detected median_depth mean_mt '+' '.join(T[1:]),records)
    matched=[]
    for name,groups in masks.items():
        for q in [5,10,20]:
            for b in range(3):
                z=[groups[b],groups[b+3]]
                cuts=np.quantile(np.concatenate([t[0]for t in z]),np.arange(1,q)/q)
                grid=[np.searchsorted(cuts,d) for d,m,p in z]
                supp=0
                table=np.zeros((2,len(T)))
                for a in range(q):
                    v=[g==a for g in grid]
                    w=min(x.sum()for x in v)
                    if not w:continue
                    supp+=w
                    for j,(d,m,p) in enumerate(z):table[j]+=w*(p[v[j]]*1e6/d[v[j],None]).mean(0)
                for k,g in enumerate(T):
                    if supp and table[0,k]>0:
                        matched.append([name,q,b+1,g,len(grid[0]),len(grid[1]),supp,*list(table[:,k]/supp),table[1,k]/table[0,k]])
    dump(out/'depth285.tsv','subset bins batch gene ctrl mutant matched cpm_ctrl cpm_mut ratio',matched)
    contrasts=[]
    for (sub,k),v in rows.items():
        assert len(v)==6
        for method,a in zip(['pooled','mean','detection','Gad'],np.array(v).T):
            if (a<=0).any():continue
            paired=a[3:]/a[:3]
            v=np.log2(paired);cut=2**((v.sum()-v)/2)
            contrasts.append([sub,k,method,*paired,2**v.mean(),min(cut),max(cut)])
    dump(out/'lineage285.tsv','subset gene method batch1 batch2 batch3 geomean omit_min omit_max',contrasts)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    positions(cache,out);analyses(cache,out)
