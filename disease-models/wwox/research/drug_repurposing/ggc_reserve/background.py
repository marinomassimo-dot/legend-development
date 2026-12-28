"""Exploratory human bulk markers, redox modules, leave-one and gene-level empirical context."""
import numpy as np,csv,hashlib,gzip,sys,re
from pathlib import Path
from collections import defaultdict
F=Path(sys.argv[1])
out=Path(__file__).parent
sets={
 'carrier_panel':'SLC25A1 SLC25A3 SLC25A4 SLC25A5 SLC25A10 SLC25A11 SLC25A12 SLC25A13 SLC25A22 SLC25A32',
 'matrix_protein':'CS ACO2 MDH2 HSPD1 DLST',
 'FeS':'NFS1 ISCU LYRM4 FXN FDX2',
 'inner_membrane':'TIMM23 TIMM17A TIMM50 OPA1 PHB PHB2',
 'OMM':'TOMM20 TOMM40 VDAC1 VDAC2',
 'Sec_translation':'EEFSEC SECISBP2 SEPHS2 SEPSECS PSTK TRNAU1AP',
 'Sec_handling':'SELENOP LRP8 SCLY',
 'Sec_core':'GPX1 GPX3 GPX4',
 'Sec_other':'TXNRD1 TXNRD2 SELENOF SELENOH SELENOI SELENOK SELENOM SELENON SELENOO SELENOP SELENOS SELENOT SELENOW SEPHS2 MSRB1',
 'peroxiredoxins':'PRDX1 PRDX2 PRDX3 PRDX4 PRDX5 PRDX6',
 'GSS_short_route':'GSS GLDC SHMT1 SHMT2',
 'PPP':'G6PD PGD',
 'cytosol_alt':'IDH1 ME1',
 'TX':'TXN TXNRD1',
 'selenium_free_redox':'CAT SOD1 SOD2 GLRX GSR',
 'fetal':'SOX2 NES VIM HES1 PAX6',
 'early_neuronal':'DCX TUBB3 SOX11 STMN2',
 'neuronal':'SNAP25 SYT1 RBFOX3 MAP2 SYP',
 'excitatory':'SLC17A7 CAMK2A SATB2',
 'inhibitory':'GAD1 GAD2 SLC32A1',
 'astroglial':'ALDH1L1 SLC1A3 GLUL SOX9',
 'astroglial_late':'AQP4 GFAP SLC1A2',
 'plexus':'TTR AQP1 OTX2 KRT18',
 'mitochondria':'CS SDHA MDH2 UQCRC2',
 'oxidative':'HMOX1 NQO1 SRXN1 GCLM GCLC TXNRD1',
 'load':'RPLP0 GUSB PPIA TBP HPRT1',
 'astro_ref':'AQP4 ALDH1L1 SOX9 GJA1 ALDOC S100B ITPR2 GPC5',
 'glutamine_synthesis':'GLUL',
 'breakdown':'CHAC2',
 'delivery':'SLC1A1 SLC7A11',
 'derived_GSH':'GCLC GCLM GSS',
 'proliferation':'MKI67 PCNA TOP2A'
}
query=set(('AFG3L2 SPG7 YME1L1 LONP1 WWOX GPX1 GPX2 GPX3 GPX4 GPX7 GPX8 GPX1P1 GAMT GSS GCLM GCLC GSR SLC1A1 SLC7A11 GGT1 GGT5 GGT7 SLC15A2 ABCC1 PRKCE NFE2L2 GLRX2 PRDX6 GGCT GGT6 SLC25A39 SLC25A40 SLC25A11 SLC25A10 CHAC1 CHAC2 OPLAH SLC38A3 SLC38A5 SLC38A2 SLC38A1 SLC38A7 GLS GLS2 SLC1A3 SLC1A2 GSTA4 NNT NADK NADK2 RFK FLAD1 PRDX3 SHMT2 ' + ' '.join(sets.values())).split())
def store(f,h,rows):
    with open(out/(f+'.tsv'),'w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(h.split())
        for row in rows:w.writerow([round(x,6) if isinstance(x,float) else x for x in row])
hashes=[]
def source(p):
    with open(p,'rb') as f:hashes.append([p.name,hashlib.file_digest(f,'sha256').hexdigest()])
    return csv.reader(gzip.open(p,'rt'),delimiter='\t')
def parse():
    files=F/'geo'
    h=source(next((files/'GSE156243').glob('*count_table.txt.gz')))
    labs=next(h)[1:]
    total=np.zeros(len(labs))
    z=defaultdict(lambda:np.zeros(len(labs)))
    for r in h:
        y=np.array(r[1:],float);total+=y;z[r[0]]+=y
    yield 'human_W15',labs,{k:v/total*1e6 for k,v in z.items()},'cwt','cko'
    ann={}
    with gzip.open(F/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz','rt') as f:
        for l in f:
            if '\ttranscript\t' not in l:continue
            a=dict(re.findall(r'(\w+) "([^"]+)"',l))
            g=a.get('gene_name',a['gene_id'])
            ann[a['transcript_id']]=('G6PD' if g=='G6pdx' else g.upper())
    for reg,code,prefix in [('HIP','GSE158681',''),('CTX','GSE158682','CRTX_')]:
        h=source(next((files/code).glob('*TPM_Table.txt.gz')))
        labs=next(h)[3:]
        z=defaultdict(lambda:np.zeros(len(labs)))
        for r in h:
            g=ann.get(r[0].split('.')[0])
            if g:z[g]+=np.array(r[3:],float)
        yield 'Syn_'+reg,labs,z,prefix+'S_Ctrl',prefix+'S_KO'
        if reg=='HIP':
            yield 'global_'+reg,labs,z,'WT_','KO_'
            yield 'N_'+reg,labs,z,'N_Ctrl','N_KO'
    h=source(F/'deepening_downloads/gse215425/GSE215425_processed_data.csv.gz')
    labs=next(h)[2:]
    total=np.zeros(len(labs));zz=defaultdict(lambda:np.zeros(len(labs)))
    for r in h:
        v=np.array(r[2:],float);total+=v
        if r[1]:zz['G6PD' if r[1]=='G6pdx' else r[1].upper()]+=v
    for reg in ('HPC','PFC','CTX','CB'):
        yield 'adult_'+reg,labs,{g:v*1e6/total for g,v in zz.items()},reg+'_WT',reg+'_P47T'
car=[];rows=[];adj=[];peers=[];back=[]
for name,labs,z,c,k in parse():
    C=[i for i,l in enumerate(labs) if l.startswith(c)]
    K=[i for i,l in enumerate(labs) if l.startswith(k)]
    sel=C+K
    assert min(len(C),len(K))>=2
    sex=np.array([l.split('_')[-1][0] for l in labs])[sel] if name.startswith('adult') else np.repeat('x',len(sel))
    groups=np.array([0]*len(C)+[1]*len(K))
    def eff(y,omit=None):
        keep=np.arange(len(sel))!=omit
        return np.mean([np.mean(y[...,keep&(sex==s)&(groups==1)],axis=-1)-np.mean(y[...,keep&(sex==s)&(groups==0)],axis=-1) for s in np.unique(sex)],axis=0)
    def summary(y):
        loo=[2**eff(y,i) for i in range(len(sel)) if np.count_nonzero((sex==sex[i])&(groups==groups[i]))>1]
        return [2**eff(y),min(loo),max(loo)]
    Z={g:np.log2(v[sel]) for g,v in z.items() if min(v[sel])>0}
    modules={s:np.mean([Z[g] for g in gg.split()],0) for s,gg in sets.items() if all(g in Z for g in gg.split())}
    cset=sorted(g for g in Z if re.fullmatch(r'SLC25A[0-9]+',g) and g not in ['SLC25A39','SLC25A40'] and min(Z[g])>=0)
    if cset:
        modules['SLC25family']=np.median(np.stack([Z[g] for g in cset]),axis=0)
        for g in cset+['SLC25A39','SLC25A40']:
            if g in Z:car.append([name,g,*summary(Z[g]),*summary(Z[g]-modules['SLC25family'])])
    for s,gg in sets.items():
        back.append([name,s,gg,','.join(g for g in gg.split() if g not in Z),int(s in modules)])
    for g,v in list(modules.items())+[(g,Z[g]) for g in sorted(query) if g in Z]:
        rows.append([name,len(C),len(K),g,*summary(v)])
    for g in ('SLC25A39','SLC25A40','GSS','GPX1','GPX3','GPX4','GSR','GCLM','SLC7A11','PRDX6','Sec_core','CHAC1','CHAC2','GGCT','OPLAH','GLUL','SLC38A3','SLC38A5','SLC1A2','SLC1A3'):
        if g not in modules and g not in Z:continue
        v=Z.get(g,modules.get(g))
        for s,q in modules.items():
            if s==g or g in sets.get(s,"").split():continue
            adj.append([name,g,s,*summary(v-q)])
        if g in modules:continue
        for flavor in ['control','both']:
            def center(a):return np.mean(a[groups==0] if flavor=='control' else a)
            options=sorted((abs(center(a)-center(v)),q) for q,a in Z.items() if q not in query)[:200]
            fcs=[2**eff(Z[q]) for dist,q in options]
            peers.append([name,g,flavor,len(fcs),2**eff(v),int((np.array(fcs)<=2**eff(v)).sum()),np.median(fcs),max(options)[0]])
store('carriers','sample gene ratio omit_low omit_high relative_median leave_low leave_high',car)
store('background','sample nC nK item ratio omit_min omit_max',rows)
store('adjusted','sample gene module ratio omit_min omit_max',adj)
store('peers','sample gene match n ratio leq median max_log2_distance',peers)
store('modules','sample module panel missing_or_zero available',back)
store('source_bulk','file sha256',hashes)
