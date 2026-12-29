"""Public normalized/processed data. Cross-model sensitivity only, no cell equivalence."""
from pathlib import Path
from collections import defaultdict
import sys,re,gzip,csv,hashlib
import numpy as np
from fraction_tables import emit
from nuclei import panel,fmt,ratio
def gz(path):
    print(path.name,hashlib.sha256(path.read_bytes()).hexdigest())
    return gzip.open(path,'rt')
def build(root,p47):
    symbols={}
    with gz(root.parent/'reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz') as f:
        for line in f:
            if not line.startswith('>'):continue
            m=re.search(r'gene_symbol:(\S+)',line)
            if m:symbols[line[1:].split()[0]]=m[1].upper()
    for acc,match,key,skip,unit in [('158681','TPM_Table',0,3,'TPM'),('158682','TPM_Table',0,3,'TPM'),('156243','Salmon',0,1,'CPM'),('126075','all_genes',0,1,'CAGE_TPM'),('215425','processed_data',1,2,'CPM')]:
        src=next((root/('GSE'+acc) if acc!='215425' else p47).glob('*'+match+'*gz'))
        d=defaultdict(lambda:np.zeros(len(names)))
        with gz(src) as f:
            cr=csv.reader(f,delimiter='\t')
            names=next(cr)[skip:]
            total=np.zeros(len(names))
            for r in cr:
                g=symbols.get(r[0],'') if skip==3 else r[key].upper()
                x=np.array(r[skip:],float)
                total+=x
                if g:d[g]+=x
        if unit=='CPM':
            for g in d:d[g]=1e6*d[g]/total
        if acc=='215425':
            with gz(p47/'GSE215425_series_matrix.txt.gz') as f:
                title=next(t[1:] for t in csv.reader(f,delimiter='\t') if t and t[0]=='!Sample_title')
                assert sorted(names)==sorted(title) and len(names)==len(set(names))
        groups={'158681':[('S_hippo','S_Ctrl_','S_KO_'),('N_hippo','N_Ctrl_','N_KO_'),('global_hippo','WT_','KO_')],
                '158682':[('S_cortex','CRTX_S_Ctrl_','CRTX_S_KO_')],
                '156243':[('organoid','cwt','cko')],
                '126075':[('progenitors','hNSC$','hNSC_WWOX_del'),('neurons','Neurons$','Neurons_WWOX_del')],
                '215425':[(tag,tag+'_WT/',tag+'_P47T/') for tag in ['HPC','CTX','PFC','CB']]}[acc]
        for group,ctrl,loss in groups:
            c,k=[[i for i,n in enumerate(names) if re.match(exp,n)]for exp in (ctrl,loss)]
            assert c and k and not set(c)&set(k)
            yield acc,group,unit,d,c,k
def run(root,p47):
    rows=[];bygene=[]
    for acc,group,unit,d,c,k in build(root,p47):
        keys=list(d)
        X=np.array([d[g] for g in keys])
        co=X[:,c].mean(1)
        lo=X[:,k].mean(1)
        avg=(co+lo)/2
        keep=(avg>0)&np.array([g not in panel for g in keys])
        effect=np.divide(lo-co,avg,where=avg>0,out=np.zeros(len(avg)))
        for g in panel:
            if g not in d:continue
            t=keys.index(g)
            x=d[g]
            def fc(u,v):return ratio(x[v].mean(),x[u].mean())
            f=fc(c,k)
            omit=[]
            if min(len(c),len(k))>1:
                omit=[fc([j for j in c if i!=j],[j for j in k if i!=j]) for i in c+k]
                omit=[x for x in omit if x!='']
            matches=keep&(avg>=avg[t]/1.25)&(avg<=avg[t]*1.25)
            rows.append([acc,group,g,unit,len(c),len(k),fmt(co[t]),fmt(lo[t]),f,min(omit,default=''),max(omit,default=''),sum(matches),sum(matches&(effect<=effect[t]+1e-12))])
        for g,h in [('NADSYN1','NMNAT2'),('NAMPT','NMNAT2'),('SARM1','NMNAT2'),('NADSYN1','NAMPT'),('NADSYN1','SARM1'),('NADSYN1','SYN1')]:
            if g not in d or h not in d or min(d[g][c+k])<=0 or min(d[h][c+k])<=0:continue
            r=np.log2(d[g]/np.maximum(d[h],1e-90),where=d[g]>0,out=np.zeros(len(d[g])))
            def fold(x,y):return fmt(2**(r[y].mean()-r[x].mean()))
            shifts=[fold([j for j in c if i!=j],[j for j in k if i!=j]) for i in c+k] if min(len(c),len(k))>1 else []
            bygene.append([acc,group,g,h,fold(c,k),min(shifts,default=''),max(shifts,default='')])
    emit('transfer','GSE group gene unit nCtrl nLoss ctrl loss FC omitMin omitMax nearMean lessOrEqual',rows)
    emit('transfer_pairs','GSE group top bottom FCgeometric omitMin omitMax',bygene)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
