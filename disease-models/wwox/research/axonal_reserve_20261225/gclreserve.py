"""Reassess the two GCL subunits across symmetric tissue, cell and perturbation comparisons."""
from pathlib import Path
import numpy as np
import csv,gzip,re,argparse
from collections import defaultdict
from downstream import READER
from pv_transfer import save
import importlib.util
D=Path(__file__).parent
GENES=['GCLC','GCLM','GSS','GSR','NFE2L2','SLC7A11','PGD','SLC1A2','ATP1A2','GRM3','GRM5']


def contrasts(x,ctrl):
    if np.min(x)<=0:return ['NA']*4
    def fc(mask):
        return 2**(np.mean(np.log2(x[mask&~ctrl]))-np.mean(np.log2(x[mask&ctrl])))
    leave=[fc(np.arange(len(x))!=i) for i in range(len(x))]
    return [fc(ctrl|~ctrl),min(leave),max(leave),int(sum(x[i]<x[j] for i in np.where(~ctrl)[0] for j in np.where(ctrl)[0]))]


def tissue(out):
    spec=importlib.util.spec_from_file_location('public_reader',READER)
    r=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)
    paths=r.check_inputs()
    labels={}
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')),'rt')as f:
        for line in f:
            if not line.startswith('>'):continue
            g=re.search(r'gene_symbol:(\S+)',line)
            if g and g[1].upper() in GENES:
                labels[line[1:].split('.')[0]]=(g[1].upper(),re.search(r'transcript_biotype:(\S+)',line)[1])
    rows=[]
    parts=[]
    for study,s,c,w in [('GSE158681','S_Ctrl_','S_KO_',5),('GSE158681-nestin','N_Ctrl_','N_KO_',4),
                        ('GSE158681-null','WT_','KO_',5),('GSE158682','CRTX_S_Ctrl_','CRTX_S_KO_',7),
                        ('GSE156243','cwt','cko',6)]:
        human=study=='GSE156243'
        first=1 if human else 3
        with gzip.open(next(p for p in paths if p.name.startswith(study.split('-')[0])),'rt')as f:
            reader=csv.reader(f,delimiter='\t')
            head=next(reader)
            use=[i for i in range(first,len(head)) if head[i].startswith((s,c))]
            ctrl=np.array([head[i].startswith(s) for i in use])
            assert len(use)==w
            data=defaultdict(lambda:np.zeros(w))
            for line in reader:
                gene,kind=(line[0],'gene') if human else labels.get(line[0].split('.')[0],('',''))
                if gene not in GENES:continue
                data[gene,kind]+=np.array([float(line[i]) for i in use])
        if not human:
            for (g,k),values in sorted(data.items()):
                if g in ('GCLM','GCLC'):
                    parts.append([study,g,k,np.mean(values[ctrl]),np.mean(values[~ctrl])])
        for method in (['gene'] if human else ['all','coding']):
            t={g:sum(v for (name,k),v in data.items() if name==g and (method!='coding' or k=='protein_coding')) for g in GENES}
            for a,b in [('GCLM','GCLC'),('GSS','GCLC'),('GSR','GCLC'),('SLC7A11','GCLC'),('PGD','GCLC'),
                        ('SLC7A11','SLC1A2'),('ATP1A2','SLC1A2'),('GRM3','GRM5')]:
                if np.min(t[b])<=0:continue
                z=t[a]/t[b]
                rows.append([study,method,a,b,ctrl.sum(),w-ctrl.sum(),*contrasts(z,ctrl)])
    save(out/'gclreserve_tissue.tsv','series scope numerator denominator n_ctrl n_loss ratio omit_min omit_max pairwise_lower',rows)
    save(out/'gclreserve_parts.tsv','series gene biotype ctrl_mean_tpm loss_mean_tpm',parts)


def reuse(directory,out):
    def read(stem):
        with (directory/(stem+'.tsv')).open()as f:
            return list(csv.DictReader(f,delimiter='\t'))
    rows=[]
    def pair(src,arm,genes,field):
        a,b=[float(genes[g][field]) for g in ['GCLM','GCLC']]
        rows.append([src,arm,a,b,a/b])
    data=read('nrfwindow_transfer')
    for cell,mode in sorted({(x['class'],x['method']) for x in data if x['source']=='GSE158684'}):
        pair('P17',cell+'_'+mode,{x['gene']:x for x in data if x['class']==cell and x['method']==mode},'fold')
    for group in ['Wwox','Nfe2l2']:
        for field in ['fold_NT','fold_safe']:
            pair('postnatal',group+'_'+field,{r['gene'].upper():r for r in read('pgd_guides') if r['target']==group},field)
    for group in ['NT','inflamm']:
        for win in ['0','500','2000']:
            data={r['gene'].upper():r for r in read('sfn_rna_folds') if r['state']==group and r['window']==win}
            pair('SFN',group+'_'+win,data,'geometric')
            for g in ['GCLC','GCLM']:
                assert all(float(data[g][col])>0 for col in ('DMSO1','DMSO2','SLF1','SLF2'))
            a,b=[[float(data[g][col]) for col in ('DMSO1','DMSO2','SLF1','SLF2')] for g in ['GCLM','GCLC']]
            ratios=np.array(a)/np.array(b)
            r=ratios[2:,None]/ratios[None,:2]
            assert abs(np.exp(np.log(r).mean())-rows[-1][-1])<.0001
            rows[-1]+=[r.min(),r.max()]
    for row in rows:
        if len(row)==5:row+=['NA','NA']
    save(out/'gclreserve_cells.tsv','model comparison GCLM GCLC relative cross_min cross_max',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    p.add_argument('--tables',type=Path,default=D)
    args=p.parse_args()
    tissue(args.out)
    reuse(args.tables,args.out)
