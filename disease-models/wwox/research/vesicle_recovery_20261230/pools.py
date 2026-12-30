"""Public aggregate RNA comparisons. Run from output directory with path to files as argument."""
from pathlib import Path
import numpy as np,sys,gzip,csv,hashlib,re
from collections import defaultdict
root=Path(sys.argv[1])
geo=root/'geo'
hashes={}
def src(p):
    hashes[str(p.relative_to(root))]=hashlib.sha256(p.read_bytes()).hexdigest()
    return gzip.open(p,'rt')
def table(f,s):
    w=csv.writer(open(f+'.tsv','w'),delimiter='\t',lineterminator='\n').writerow
    w(s.split())
    return w
from readcheck import core,pump,control
genes=sorted(set(core+pump+control+['SH3GL1','SH3GL3','HSPA8','SNAP91','CLTA','CLTB','NMNAT1','GPHN','TBC1D24'])-{'RABCONNECTIN3A'})
ref='SYN1 SNAP25 SYT1'
sv='SYP SV2A VAMP2 SYN1'
q='DNM1 SYNJ1 SH3GL2 CLTC AP2M1'
h='ATP6V0A1 ATP6V1A ATP6V1B2 ATP6V0C'
coat='SH3GL1 SH3GL2 SYNJ1 DNAJC6 HSPA8'
pairs=[(a,b) for a in genes+[q,h,coat,sv,ref] for b in [sv,ref,'total'] if a!=b]+[(h,q),('GAD2','SLC32A1'),('SH3GL1 SH3GL2',sv),('DNM2','DNM1'),('SLC32A1','GAD1')]
def gm(a,axis=0):
    return np.exp(np.mean(np.log(a),axis=axis))
def comparison(vals,a,b):
    v=np.array([vals[k] for k in a.split()+b.split()])
    if np.min(v)<=0:return None
    n=len(a.split())
    return gm(v[:n])/gm(v[n:])
tx={}
with src(root/'reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz') as f:
 for s in f:
    if s.startswith('>') and 'transcript_biotype:protein_coding ' in s:
        m=re.search(r'gene_symbol:(\S+)',s)
        if m and m[1].upper() in genes:tx[s[1:].split('.')[0]]=(m[1].upper(),s[1:].split()[0])
out=table('bulk','model test reference fold leave_min leave_max KO_libraries WT_libraries')
raw=table('input_panel','model sample group '+' '.join(genes))
txw=table('mapping','region symbol count matched_with_version')
for acc,contexts in [('GSE156243',[('organoid','cwt','cko')]),('GSE158681',[('hip_S','S_Ctrl_','S_KO_'),('hip_global','WT_','KO_'),('hip_N','N_Ctrl_','N_KO_')]),('GSE158682',[('cortex_S','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
 h=acc=='GSE156243'
 with src(next((geo/acc).glob('*Salmon*gz' if h else '*TPM*gz'))) as f:
    r=csv.reader(f,delimiter='\t')
    j=1 if h else 3
    labels=next(r)[j:]
    vals=defaultdict(lambda:np.zeros(len(labels)))
    n=defaultdict(list)
    for row in r:
        if h:
            vals['total']+=np.array(row[j:],float)
            if row[0] in genes:vals[row[0]]=np.array(row[j:],float)
        elif row[0].split('.')[0] in tx:
            g,t=tx[row[0].split('.')[0]]
            n[g].append(row[0]==t)
            vals[g]+=np.array(row[j:],float)
    if not h:
        vals['total']=np.full(len(labels),1e6)
        for g in genes:txw([acc,g,len(n[g]),sum(n[g])])
    for key,c,k in contexts:
        co=[i for i,l in enumerate(labels) if l.startswith(c)]
        ko=[i for i,l in enumerate(labels) if l.startswith(k)]
        assert len(co)>=2 and len(ko)>=2
        for i in co+ko:raw([key,labels[i],'KO' if i in ko else 'WT',*[vals[g][i] for g in genes]])
        for a,b in pairs:
            z=comparison({g:v[co+ko] for g,v in vals.items()},a,b)
            zz=['NA']*3
            if z is not None:
                x,y=z[len(co):],z[:len(co)]
                loo=[gm(np.delete(x,i))/gm(y) for i in range(len(x))]+[gm(x)/gm(np.delete(y,i)) for i in range(len(y))]
                zz=[round(float(t),5) for t in (gm(x)/gm(y),min(loo),max(loo))]
            out([key,a,b,*zz,len(ko),len(co)])
def load(s):
    def f(t):return src(next((geo/'GSE158684').glob('*_'+s+'_filtered_'+t+'*gz')))
    with f('features') as r:ids=[l.split('\t')[1].upper() for l in r]
    with f('barcodes') as r:nb=sum(1 for _ in r)
    with f('matrix') as r:
        next(r);next(r)
        ng,n,m=map(int,next(r).split())
        assert len(ids)==ng and n==nb
        x=np.loadtxt(r,dtype=np.int32)
    assert x.shape==(m,3)
    umi=np.bincount(x[:,1]-1,x[:,2])
    sgenes=set(genes+'SNAP25 RBFOX3 SYT1 STMN2 SLC17A7 SLC17A6 DLX1 DLX2 DLX5 DLX6 ERBB4 LHX6 ARX SOX6 PVALB SST VIP RELN'.split())
    take=np.array([g in sgenes for g in ids])
    y=x[take[x[:,0]-1]]
    v={g:np.zeros(n) for g in sgenes}
    for i,j,z in y:v[ids[i-1]][j-1]+=z
    v['total']=umi
    return v
groups=[load(s) for s in ['ctrl','ko']]
def strata(v,mode):
    hits=lambda s:sum(v[g]>0 for g in s.split())
    neuron=hits('SNAP25 RBFOX3 SYT1 STMN2')>=2
    exc=hits('SLC17A7 SLC17A6')>0
    markers=hits('DLX1 DLX2 DLX5 DLX6 ERBB4 LHX6 ARX SOX6')
    if mode=='PV':take=neuron & ~exc & (markers>=2) & (v['PVALB']>0)
    elif mode=='Gad1':take=neuron & ~exc & (v['GAD1']>0)
    elif mode=='strict':take=neuron & ~exc & (markers>=2) & (v['GAD1']>0)
    else:take=neuron & ~exc & (markers>=2)
    d=defaultdict(list)
    for j in np.flatnonzero(take):
        st=tuple(int(v[g][j]>0) for g in ['PVALB','SST','VIP','RELN']) if mode=='state' else ()
        d[(int(np.log2(v['total'][j])*3),*st)].append(j)
    return d
nuc=table('nuclei','selection WT_all KO_all WT_common KO_common weight gene WT_UMI KO_UMI WT_detect KO_detect WT_std_CPM KO_std_CPM')
nr=table('nuclear_ratios','selection test reference fold aggregate_unmatched')
for mode in ['marker','state','Gad1','strict','PV']:
    a,b=[strata(v,mode) for v in groups]
    common=sorted(set(a)&set(b))
    weights=[min(len(a[t]),len(b[t])) for t in common]
    stats=[]
    for d,v in zip([a,b],groups):
        allidx=sum(d.values(),[])
        kept=sum([d[t] for t in common],[])
        std={g:np.average([v[g][d[t]].mean() for t in common],weights=weights) for g in v}
        stats.append((len(allidx),len(kept),{g:v[g][kept].sum() for g in v},{g:sum(v[g][kept]>0) for g in v},std,{g:v[g][allidx].sum() for g in v}))
    for g in genes:
        nuc([mode,*[x[i] for i in [0,1] for x in stats],sum(weights),g,*[int(x[i][g]) for i in [2,3] for x in stats],*[round(x[4][g]/x[4]['total']*1e6,4) for x in stats]])
    for g,r in pairs:
        row=[]
        for i in [4,5]:
            p,q=[comparison(x[i],g,r) for x in stats]
            row.append('NA' if None in [p,q] else round(q/p,5))
        nr([mode,g,r,*row])

assert hashes=={k:v for v,k in (l.split() for l in Path('geo.sha256').read_text().splitlines())}
