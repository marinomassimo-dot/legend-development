"""Public mouse accessibility and binding background. From root, access286.py PGC_CACHE ACCESS_CACHE OUT.
Reuses 285 coding loci and exact shared intervals. Input download locators in 286 note.
"""
import sys,csv,gzip,re,bisect,collections,hashlib
from pathlib import Path
import numpy as np
from geo285 import F,check,coding,tracks,clean,T
from interaction249 import dump
HERE=Path(__file__).parent
def read_bed(p):
    z=collections.defaultdict(list)
    for r in gzip.open(p,'rt'):
        c,a,b,*_=r.split()
        z[c].append((int(a),int(b)))
    return {c:clean(z[c])for c in z}
def gap(z,starts):
    best=10**10
    for p in starts:
        i=bisect.bisect_right(z,(p,10**13))
        if i>0:best=min(best,max(0,p-z[i-1][1]+1))
        if i<len(z):best=min(best,z[i][0]-p)
    return best
def subsets(cache):
    beds={}
    for h in csv.DictReader((HERE/'access286.tsv').open(),delimiter='\t'):
        p=cache/h['file']; check(p,h['sha256'])
        if h['assay']!='matrix':beds[h['assay']]=read_bed(p)
    return beds
def read_rna(cache):
    # one-to-one gene names, pooled-exon lengths from the count table
    genes={}
    for l in gzip.open(F,'rt'):
        if not l.startswith('>'):continue
        k=re.search(r'gene_symbol:(\S+)',l)
        if k:genes[re.search(r'gene:(ENSMUSG[0-9]+)',l)[1]]=k[1]
    matrix=[];gene=[];size=[]
    f=gzip.open(cache/'GSE157359_rna_fullCountMatrix.txt.gz','rt')
    head=next(f).strip().split('\t')
    order=[head.index(f'PV{v}_cortex_Sham_rep{b}')for v in ('pos','neg') for b in (1,2)]
    for l in f:
        r=l.strip().split('\t')
        matrix.append([float(r[i])for i in order]);gene.append(genes.get(r[0].split('.')[0],'-'));size.append(float(r[5]))
    f.close()
    assert min(size)>0
    z=np.array(matrix)/np.array(size)[:,None]
    tpm=1e6*z/z.sum(0)
    count=collections.Counter(gene)
    return {k:x for k,x in zip(gene,tpm)if count[k]==1}
def read_atac(cache):
    f=gzip.open(cache/'GSE157359_atac_fullCountMatrix.txt.gz','rt')
    head=next(f).strip().split('\t')
    order=[1+head.index(f'PV{v}_cortex_Sham_rep{b}')for v in ('pos','neg') for b in (1,2)]
    peaks=collections.defaultdict(list);counts=[];loc=[]
    for l in f:
        r=l.strip().split('\t');chr,a,b=r[0].rsplit('.',2)
        peaks[chr].append((int(a),int(b),len(counts)))
        counts.append([int(r[i])for i in order])
        loc.append((chr,int(a),int(b)))
    f.close()
    counts=np.array(counts)
    # Normalize by total across published peaks, distinct from all fragments.
    cpm=1e6*counts/counts.sum(0)
    for c in peaks:peaks[c].sort()
    return peaks,cpm
def main(pgc,cache,out):
    gs=coding()
    ref=cache/'ncbiRefSeqCurated.txt.gz';check(ref,'31b4c77f90b3cd0f9bc694996a97fc0c2eaa237d386263157c8a7f6fa2a9e291')
    alt=collections.defaultdict(set)
    for line in gzip.open(ref,'rt'):
        f=line.rstrip().split('\t')
        if f[1].startswith('NM_'):alt[f[12],f[2]].add(int(f[4]) if f[3]=='+'else int(f[5])-1)
    beds=subsets(cache);z=tracks(pgc)[4]
    rna=read_rna(cache);peaks,cpm=read_atac(cache)
    rows=[];controls=[];focal=[];active=[]
    for ann in ['Ensembl','Refseq']:
        vals=[];names=[]
        for gene,(c,a,b,st) in gs.items():
            if ann=='Refseq':st=sorted(alt[gene,c])
            if not st or gene not in rna:continue
            u=rna[gene];d=gap(z.get(c,[]),st)
            maps=[gap(m.get(c,[]),st)for m in beds.values()]
            # peak count matrix disjoint background. Sum unique peaks intersecting any +/-1 kb window.
            local=set()
            for s in st:
                ix=bisect.bisect_left(peaks[c],(s+1001,))
                for i in range(ix-1,-1,-1):
                    l,r,j=peaks[c][i]
                    if r<=s-1000:break
                    local.add(j)
            ac=cpm[sorted(local)].sum(0)
            if gene in T:
                rows.append([ann,gene,len(st),b-a,d,*u,len(local),*ac,*maps])
            if gene=='Wwox':
                for p in st:
                    for k,v in beds.items():
                        h=gap(v.get(c,[]),[p])
                        focal.append([ann,p,k,h,int(h==0),int(h<=1000)])
            vals.append([b-a,len(st),u[:2].mean(),ac[:2].mean(),d,*maps])
            names.append(gene)
        m=np.array(vals);i=names.index('Wwox');base=m[i]
        eligible=(m[:,:4]>0).all(1)&(np.arange(len(m))!=i)
        for label,col in [('size',[0,1]),('RNA',[0,1,2]),('both',[0,1,2,3]),('open',[2,3])]:
            with np.errstate(divide='ignore',invalid='ignore'):
                diff=np.log2(m[:,col]/base[col])
            for width in [1,2]:
                h=eligible&(np.max(np.abs(diff),axis=1)<=width)
                v=m[h,4]
                controls.append([ann,label,width,len(v),sum(v==0),sum(v<=3000),int(base[4]==0)])
            score=np.linalg.norm(diff,axis=1)
            for n in [30,100]:
                h=np.flatnonzero(eligible)
                h=h[np.argsort(score[h],kind='stable')[:n]]
                v=m[h,4]
                controls.append([ann,label,'nearest'+str(n),len(v),sum(v==0),sum(v<=3000),int(base[4]==0)])
    dump(out/'cellprom286.tsv','annotation gene starts size common_dist RNAp1 RNAp2 RNAn1 RNAn2 regions ATACp1 ATACp2 ATACn1 ATACn2 '+' '.join(beds),rows)
    dump(out/'bkg286.tsv','annotation criteria bandwidth other_genes exact near Wwox_exact',controls)
    dump(out/'local286.tsv','annotation start0 assay distance exact within1000',focal)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
