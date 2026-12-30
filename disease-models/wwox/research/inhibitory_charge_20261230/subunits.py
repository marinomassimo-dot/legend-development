"""Public beta subunit control. python3 -B subunits.py ROOT OUT.
ROOT contains geo/ and reference_ensembl_r92/ exactly as for vesicle_recovery_20261230.
"""
from pathlib import Path
import numpy as np
from statistics import geometric_mean as gm
import sys,hashlib,csv,re,gzip
from collections import defaultdict
from isoforms import read,emit,ids
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'presynaptic_nad_20261229'))
import nuclei as nu

receptor='GABRA1 GABRA2 GABRA3 GABRA4 GABRA5 GABRA6 GABRB1 GABRB2 GABRB3 GABRG1 GABRG2 GABRG3 GABRD'.split()
syn=['SYN1','SNAP25','SYT1','MAP2']
focus='NPTN BSG GPHN ARHGEF9 LHFPL4 NLGN2 ATP2B1 ATP2B2 ATP2B3 ATP2B4 SLC12A5 SLC12A2 ATP1A3 WNK1 SLC17A7 CAMK2A SATB2 GAD1 GAD2 SLC32A1'.split()
genes=receptor+focus+syn
pairs=['GABRB2 GABRB3','GABRB3 GABRG2','GABRA3 GABRB2','GABRB2 GABRG2','GABRA1 GABRA3','GABRA1 GABRA2','GABRB2 GABRB1','GABRB3 GABRB1','GABRG2 GABRA3','ATP2B2 NPTN','GPHN NPTN','SLC12A5 SLC12A2','SLC12A5 GABRG2']
contrasts=[(x,y) for x in genes for y in ('depth','syn')]+[tuple(x.split()) for x in pairs]
def add_ref(M):
    M['syn']=np.array([gm(k) if min(k)>0 else 0 for k in zip(*[M[x] for x in syn])])
def divide(x,y):return float(x/y) if y>0 else None
def fit(x,n):
    if min(x)<=0:return [None]*5
    L=list(map(float,x))
    a,b=L[:n],L[n:]
    diff=lambda s,t:gm(t)/gm(s)
    r=[diff(a[:i]+a[i+1:],b) for i in range(len(a))]+[diff(a,b[:i]+b[i+1:]) for i in range(len(b))]
    return [gm(a),gm(b),diff(a,b),min(r),max(r)]
def bulk(root,out):
    log=[];raw=[];tx={};mapping=[]
    codes=[('GSE156243',[('organoid','cwt','cko')]),('GSE158681',[('hip_S','S_Ctrl_','S_KO_'),('hip_N','N_Ctrl_','N_KO_'),('hip_global','WT_','KO_')]),('GSE158682',[('cortex_S','CRTX_S_Ctrl_','CRTX_S_KO_')])]
    cdna=root/'reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz'
    with gzip.open(cdna,'rt') as f:
        for l in f:
            if l.startswith('>') and 'transcript_biotype:protein_coding ' in l:
                m=re.search(r'gene_symbol:(\S+)',l)
                if m and m[1].upper() in genes:tx[l[1:].split('.')[0]]=(m[1].upper(),l[1:].split()[0])
    def score(key,M,labels,n):
        add_ref(M)
        for k,name in enumerate(labels):
            raw.append([key,name,'control' if k<n else 'loss',M['depth'][k],*[M[x][k] for x in genes]])
        for g,den in contrasts:
            val=fit(M[g]/M[den],n) if min(M[den])>0 else [None]*5
            log.append([key,g,den,n,len(labels)-n,*val])
    for acc,contexts in codes:
        h=acc=='GSE156243'
        path=next((root/'geo'/acc).glob('*Salmon*gz' if h else '*TPM*gz'))
        with gzip.open(path,'rt') as f:
            rr=csv.reader(f,delimiter='\t')
            k=1 if h else 3
            labels=next(rr)[k:]
            V={g:np.zeros(len(labels)) for g in genes+['depth']}
            maps=defaultdict(list)
            for row in rr:
                if h:
                    V['depth']+=np.array(row[k:],float)/1e6
                    if row[0] in genes:
                        assert not maps[row[0]]
                        maps[row[0]].append(True)
                        V[row[0]]+=np.array(row[k:],float)
                elif row[0].split('.')[0] in tx:
                    g,t=tx[row[0].split('.')[0]]
                    maps[g].append(row[0]==t)
                    V[g]+=np.array(row[k:],float)
            if not h:V['depth'][:]=1.
            for g in genes:mapping.append([acc,g,len(maps[g]),sum(maps[g])])
            for key,co,ko in contexts:
                x,y=([j for j,z in enumerate(labels) if z.startswith(p)] for p in (co,ko))
                assert min(len(x),len(y))>=2
                score(key,{g:v[x+y] for g,v in V.items()},[labels[j] for j in x+y],len(x))
    for stat in ['total','q20']:
        vals={(r['key'],r['library']):int(r[stat]) for r in read(here/'counts.tsv') if ':' not in r['key']}
        M={g:np.array([vals.get((g,i),0) for i in ids]) for g in genes}
        M['depth']=np.array([int(l['reads'])/1e6 for l in read(here/'libraries.tsv')])
        score('junction_'+stat,M,ids,2)
    emit(out/'subunit_values.tsv','context label arm depth '+' '.join(genes),raw)
    emit(out/'subunit_bulk.tsv','context numerator denominator n_control n_loss control loss ratio omit_low omit_high',log)
    emit(out/'subunit_map.tsv','matrix gene matched exact',mapping)
def pools(root,out):
    _,idx,a,ko,copies=nu.read(root/'geo/GSE158684')
    assert all(copies[g]==1 for g in genes)
    rows=[];ratios=[]
    X=a[[idx[g] for g in genes]].astype(float)
    for name,pick,code,wt,u in nu.selections(a,idx,ko):
        if not (name.startswith(('I_','E_')) or name=='total'):continue
        W=np.stack([wt*(~ko),wt*ko])
        if min(W.sum(1))<=0:continue
        f=W/W.sum(1)[:,None]
        common=W>0
        base=[name,*common.sum(1),*W.sum(1)]
        V=dict(zip(genes,X@(f/u).T*1e6))
        V['depth']=np.ones(2)
        D=dict(zip(genes,(X>0)@f.T))
        add_ref(V)
        for j,g in enumerate(genes):
            r=divide(V[g][1],V[g][0]);t=divide(D[g][1],D[g][0])
            rows.append([*base,g,*map(int,common@X[j]),*V[g],r,*D[g],t,divide(r,t) if r and t else None])
        for g,ref in contrasts:
            x,y=[divide(i,j) for i,j in zip(V[g],V[ref])]
            rr=divide(y,x) if x and y is not None else None
            det=None
            if ref in genes and min(*D[g],*D[ref])>0:det=(D[g][1]/D[g][0])/(D[ref][1]/D[ref][0])
            ratios.append([*base,g,ref,x,y,rr,det,divide(rr,det) if det and rr is not None else None])
    head='group nuclei_control nuclei_KO wt_control wt_KO '
    emit(out/'subunit_cells.tsv',head+'gene UMI_control UMI_KO CPM_control CPM_KO ratio detect_control detect_KO detect_ratio positive_ratio',rows)
    emit(out/'subunit_pooled.tsv',head+'numerator denominator control KO ratio detect_ratio positive_ratio',ratios)
if __name__=='__main__':
    root,out=map(Path,sys.argv[1:])
    for s in (here.parent/'vesicle_recovery_20261230/geo.sha256').read_text().splitlines():
        h,p=s.split()
        assert hashlib.sha256((root/p).read_bytes()).hexdigest()==h,p
    bulk(root,out)
    pools(root,out)
