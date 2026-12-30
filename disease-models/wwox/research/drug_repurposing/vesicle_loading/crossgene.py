"""Descriptive cross-species screen and post-selection sensitivity. No independent validation."""
import gzip,sys,re
from collections import Counter,defaultdict
from itertools import combinations
from common import *
from panels import *
root=Path(sys.argv[1])
ok={};cds=Counter(); ann={};span={}
with gzip.open(root/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz','rt') as f:
 for line in f:
    if ('\ttranscript\t' not in line and '\tCDS\t' not in line) or 'gene_name "' not in line:continue
    r=line.split('\t');a=dict(re.findall(r'(\w+) "([^"]+)"',r[-1]))
    t=a['transcript_id']+'.'+a['transcript_version']
    if r[2]=='CDS':cds[t]+=int(r[4])-int(r[3])+1
    else:
        g=a['gene_name'].upper()
        ann[t]=(g,a['transcript_biotype'])
        if a['transcript_biotype']=='protein_coding' and not any(k in line for k in ('cds_start_NF','cds_end_NF')):ok[t]=g
length=Counter()
for t,g in ok.items():length[g]=max(length[g],cds[t])
vals={};tforms=[]
for acc,off,arms in [('GSE158681',3,[('Syn_H','S_Ctrl_','S_KO_'),('Nestin_H','N_Ctrl_','N_KO_'),('global_H','WT_','KO_')]),
                    ('GSE158682',3,[('Syn_C','CRTX_S_Ctrl_','CRTX_S_KO_')]),('GSE156243',1,[('Org','cwt','cko')])]:
    path=next((root/'geo'/acc).glob('*TPM_Table.txt.gz' if off==3 else '*Salmon_gene_count_table.txt.gz'))
    with gzip.open(path,'rt') as f:
        it=csv.reader(f,delimiter='\t');names=next(it)[off:]
        d=defaultdict(lambda:np.zeros(len(names)));b={}; totals=np.zeros(len(names))
        for row in it:
            t=row[0]
            y=np.array(row[off:],float)
            if off==3:
                if ann.get(t,(None,))[0]=='ATP6V0B':b[t]=y
                if t in ok and cds[t]>0:d[ok[t]]+=y
            else:
                totals+=y
                d[t.upper()]+=y
        for label,con,ko in arms:
            ix=lambda s:[j for j,n in enumerate(names) if n.startswith(s)]
            i,k=ix(con),ix(ko)
            if off==3:
                for t,Y in list(b.items())+[('aggregate',sum(b.values()))]:
                    a,c=Y[i].mean(),Y[k].mean()
                    tforms.append([label,t,ann[t][1] if t in ann else 'all',cds[t] if t in ann else '-',int(t in ok),a,c,c/a if a else np.nan])
            vals[label]=({g:y[i+k] if off==3 else y[i+k]*1e6/totals[i+k] for g,y in d.items()},len(i))
save('b_forms.tsv','region transcript type CDS selected ctrl loss fold',tforms)
L=sorted(set.intersection(set(length),*(set(d) for d,m in vals.values())))
def matrix(gate):
    d,m=vals[gate]
    return np.array([d[g] for g in L]),m
X,N=matrix('Org')
A,a=matrix('Syn_H');B,b=matrix('Syn_C')
def log(x):
    with np.errstate(divide='ignore'):return np.log2(x)
def effect(arr,m):
    return log(arr[:,m:]).mean(1)-log(arr[:,:m]).mean(1)
use=(X.min(1)>0)&(A.min(1)>0)&(B.min(1)>0)&np.array([length[g]>0 for g in L])
X,A,B=X[use],A[use],B[use];L=list(np.array(L)[use])
D=np.array([log(length[g]) for g in L]);H=effect(A,a);C=effect(B,b)
panel=[i for i,g in enumerate(L) if g.startswith('ATP6V')]
perm=list(combinations(range(X.shape[1]),N));out=[];near=[]
for chosen in ['control','combined']:
 for mod in (0,1,2):
    fits=[]
    for h,idx in enumerate(perm):
        q=np.isin(np.arange(X.shape[1]),idx)
        exp=lambda Y,m:log(Y[:,m]).mean(1) if chosen=='control' else log(Y).mean(1)
        v=np.column_stack([exp(A,slice(0,a)),exp(B,slice(0,b)),exp(X,q),D]+([H*mod,C*mod] if mod else []))
        f=log(X[:,~q]).mean(1)-log(X[:,q]).mean(1)
        iteration=[]
        for i in panel:
            dist=np.sum((v-v[i])**2,axis=1)
            dist[panel]=np.inf
            sel=np.argsort(dist,kind='stable')[:50]
            med=np.median(f[sel]);dev=f[i]-med
            iteration.append([i,H[i],C[i],f[i],med,dev,(f[sel]<=f[i]).sum(),np.sqrt(dist[sel[-1]]),np.median(H[sel]),np.median(C[sel])])
            if not h and L[i]=='ATP6V0B':
                for j in sel:near.append([chosen,mod,L[j],np.sqrt(dist[j]),2**H[j],2**C[j],2**f[j]])
        fits.append(np.array(iteration))
    fits=np.array(fits)
    for t,(i,h,c,f,r,v,order,radius,h0,c0) in enumerate(fits[0]):
        i=int(i)
        out.append([chosen,mod,L[i],len(L),len(panel),2**h,2**c,2**f,2**r,2**v,int(order),radius,2**h0,2**c0,np.sum(fits[:,t,5]<=v+1e-10),np.sum(np.min(fits[:,:,5],axis=1)<=v+1e-10),len(perm)])
save('crossgene.tsv','reference penalty gene background panel hippocampus cortex organoid median residual lower_equal radius hippocampus_neigh cortex_neigh as_low any_as_low allocations',out)
save('b_matched.tsv','reference penalty comparator distance hippocampus cortex organoid',near)
