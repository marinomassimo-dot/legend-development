"""Public counts aggregated by annotation for the stated panel. No mapping inferred from expression."""
from tian_link import *
from tian import terms
from itertools import chain
modules=dict(V1='ATP6V1H ATP6V1A ATP6V1D ATP6V1F',V0='ATP6V0A1 ATP6V0C',RAVE='DMXL2 ROGDI WDR7',ves='SYP SV2A VAMP2 SYN1',energy='CKB CKMT1A CKMT1B ALDOA PKM PGK1 HK1',GSH='GSS GCLC GCLM GSR GPX1',HCN='HCN1 HCN2 HCN3 HCN4',PDE='PDE4B PDE4D',mAC='ADCY1 ADCY5',NHE='SLC9A6 SLC9A7 SLC9A9',lineage='GAD1 GAD2 SLC32A1',glu='SLC17A7 SLC17A6',post='GRIA1 GRIA2 GRIA3 GRIA4',axon='ANK3 CNTNAP1 NFASC',calcium='SYT1 SYT2 CACNA1A',struct='MAP2 TUBB3 RBFOX3',GCL='GCLC GCLM',release='SNAP25 STXBP1 SYT1',precursor='SOX2 NES VIM',early='DCX SOX11',activity='ARC EGR1 FOS NPTX2')
initial='WWOX V1 V0 RAVE ves energy ATP6V0D1 ATP6V1B2 GSH'.split()
extra='ATP6V0B DMXL1 SLC17A8 CLTC DNAJC6 HSPA8 VMA21 CCDC115 TMEM199 TBC1D24 NCOA7 OXR1 MEAK7 ADCY10 PRKACA PRKAR1A SLC6A1 SLC12A5 SLC12A2 ATP1A3 KCNC1 KCNC2 PVALB LHX6 GABRA1 GABRA3 GLUL GLS LDHA LDHB NMNAT2 SARM1 G6PD PGD TALDO1 TKT PGLS WWOX-AS1'.split()
def prepare(d):
    t=d/'tian'
    with h5py.File(t/'tian_2021_crispri.h5ad','r')as h:
        names=h['var/_index'][:].astype(str)
        ens=h['var/ensembl_id'][:].astype(str)
        lane=readv(h['obs/batch']).astype(int)
        target=readv(h['obs/perturbation'])
        guide=readv(h['obs/guide_id'])
        n=h['obs/ncounts'][:];k=h['obs/ngenes'][:];mt=h['obs/percent_mito'][:]
        x=mat(h['X'],tuple(h['X'].attrs['shape'][::-1]))
        assert len(set(names))==len(names)
        allow=sorted(set(terms+extra+' '.join(modules.values()).split()+list(set(target))))
        ids=[];data={};ok=[]
        for g in allow:
            j=np.flatnonzero(names==g)
            if j.size:
                ids.append([g,ens[j[0]]]);data[g]=x[j[0]].toarray()[0]
            else:ids.append([g,None])
        for a,b in modules.items():
            has=[v for v in b.split()if v in data]
            ok.append([a,len(b.split()),len(has),','.join(has)])
            assert has
            data[a]=sum(data[q]for q in has)
        # Sparse scratch cache omits cell labels. No cell-level observations are distributed.
        np.savez_compressed(t/'aggregate.npz',lane=lane,group=target,guide=guide,UMI=n,genes=k,mt=mt,**data)
    write('tian_ids','symbol ensembl',ids)
    write('tian_sets','module specified found included',ok)
def loadsum(d):
    with np.load(d/'tian'/'aggregate.npz')as f:return dict(f)
def summary(d):
    a=loadsum(d);lane=a['lane'];u=a['UMI'];g=a['guide'];y=a['group']
    qc=(a['genes']>2000)&(a['mt']<15)
    obs=initial+list(sorted(set(list(modules)+extra+terms+' '.join(modules.values()).split())-set(initial)))
    obs=[f for f in obs if f in a]
    X=np.column_stack([a[o]for o in obs]);det=X>0
    out=[];by=[];check=[];tg=[]
    for rule,sel in [('all',u>0),('qc15',qc)]:
        keys=['WWOX_i3','WWOX_i4','both','control',*sorted(set(g[y=='control']))]
        for label in keys:
            take=sel&(y=='WWOX'if label=='both'else y=='control'if label=='control'else g==label)
            for batch in range(5):
                keep=take&((lane==batch)if batch else True)
                h=X[keep];z=u[keep]
                m=(h/z[:,None]).mean(0)*1e6
                for j,q in enumerate(obs):
                    by.append([rule,label,batch,q,len(z),z.sum(),det[keep,j].sum(),h[:,j].sum(),m[j],1e6*h[:,j].sum()/z.sum()])
            A=take;B=sel&(y=='control')&(~take)
            if label=='control':continue
            for typ in ('equal_cells','pseudobulk','equal_lane'):
                def value(i):
                    if typ=='equal_cells':return (X[i]/u[i,None]).mean(0)*1e6
                    if typ=='pseudobulk':return X[i].sum(0)*1e6/u[i].sum()
                    return np.mean([X[i&(lane==j)].sum(0)*1e6/u[i&(lane==j)].sum()for j in np.unique(lane[i])],0)
                c=value(A);r=value(B)
                with np.errstate(divide='ignore',invalid='ignore'):
                    fc=c/r
                    omit=np.stack([value(A&(lane!=i))/value(B&(lane!=i))for i in range(1,5)])
                for j,q in enumerate(obs):
                    clean=lambda x:float(x)if np.isfinite(x)else None
                    out.append([rule,label,typ,q,A.sum(),B.sum(),c[j],r[j],clean(fc[j]),clean(omit[:,j].min()),clean(omit[:,j].max())])
        for gene in sorted(set(y)-{'control'}):
            if gene not in a:continue
            k=a[gene];B=sel&(y=='control')
            for label in sorted(set(g[y==gene])):
                A=sel&(g==label)
                if A.sum()==0:continue
                q=k[A].sum()*1e6/u[A].sum();r=k[B].sum()*1e6/u[B].sum()
                tg.append([rule,gene,label,A.sum(),B.sum(),k[A].sum(),k[B].sum(),q,r,q/r if r>0 else None])
    write('tian_effects','rule guide method feature assigned_n ctrl_n assigned control fold omit_lo omit_hi',out)
    write('tian_raw','rule guide lane feature profiles UMI detected hits equal_cells bulk',by)
    write('tian_engage','rule gene guide assigned_n ctrl_n hits assigned_ctrl_hits CPM ctrl_CPM ratio',tg)
if __name__=='__main__':
    d=Path(sys.argv[1]);prepare(d);summary(d)
