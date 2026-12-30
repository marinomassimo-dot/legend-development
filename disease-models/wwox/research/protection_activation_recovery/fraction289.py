"""Context for Myo6 RNA allocation. Run fraction289.py OUT using public mouse inputs to 276."""
from pathlib import Path
from collections import defaultdict
import numpy as np
from branch276 import pinned,gzip,csv,sys,re
from interaction249 import dump
def read(paths):
    labels={}
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')),'rt')as f:
        for line in f:
            if not line.startswith('>'):continue
            g=re.search(r'gene_symbol:(\S+)',line)
            if g:
                tid=line[1:].split('.')[0]
                b=re.search(r'transcript_biotype:(\S+)',line)[1]
                labels[tid]=(g[1],b)
    for study,prefix in [('GSE158682','CRTX_'),('GSE158681','')]:
        with gzip.open(next(p for p in paths if p.name.startswith(study)),'rt')as f:
            rr=csv.reader(f,delimiter='\t');head=next(rr)
            take=[i for i,h in enumerate(head)if h.startswith((prefix+'S_Ctrl_',prefix+'S_KO_'))]
            ctrl=np.array([head[i].startswith(prefix+'S_Ctrl_')for i in take])
            assert len(take)==(7 if prefix else 5)
            rec=defaultdict(list)
            for tid,ln,eff,*v in rr:
                if tid.split('.')[0]not in labels:continue
                g,b=labels[tid.split('.')[0]]
                rec[g].append((b,float(eff),[float(v[i-3])for i in take]))
        yield study,ctrl,rec
def rows(c,rec,mode):
    for g,rs in sorted(rec.items()):
        kinds,L,v=zip(*rs)
        pc=np.array(kinds)=='protein_coding'
        ri=np.array(kinds)=='retained_intron'
        if not (pc.any()and ri.any()):continue
        L=np.array(L);tpm=np.array(v)
        if tpm.sum(0)[c].mean()<1:continue
        v=tpm if mode=='tpm'else L[:,None]*tpm/1000
        use=ri&(tpm.sum(1)>0)
        if not use.any()or np.min(v[pc].sum(0))<=0:continue
        m=v.sum(0);share=v[pc].sum(0)/m
        length=np.average(L[pc],weights=v[pc].sum(1))
        z=[np.log2(m.mean()),share.mean(),np.log2(length),np.log2(L[use].max())]
        if np.isfinite(z).all():yield g,z,np.log2(share)
def main(out):
    stats=[];detail=[]
    for study,c,rec in read(pinned()[1]):
        for w in ('tpm','fragment'):
            names,x,s=zip(*rows(c,rec,w));x=np.array(x);s=np.array(s)
            j=names.index('Myo6')
            gap=(x-x[j])/(np.percentile(x,75,axis=0)-np.percentile(x,25,axis=0))
            dist=np.linalg.norm(gap,axis=1)
            use=np.argsort(dist,kind='stable')
            use=use[use!=j]
            delta=s[:,~c].mean(1)-s[:,c].mean(1)
            loo=np.stack([s[:,~c&mask].mean(1)-s[:,c&mask].mean(1)for mask in ~np.eye(len(c),dtype=bool)])
            rank=1+np.sum(delta[use]<=delta[j])
            for i in [j,*use[:100]]:
                detail.append([study,w,names[i],dist[i],*x[i],2**delta[i]])
            for k in (25,50,100,len(use)):
                nb=use[:k]
                counts=np.sum(loo[:,nb]<=loo[:,[j]],axis=1)
                stats.append([study,w,len(use),rank,k,dist[nb].max(),2**delta[j],2**np.median(delta[nb]),sum(delta[nb]<=delta[j]),min(counts),max(counts)])
    dump(out/'neighbor289.tsv','study scale gene distance log_mean pooled_share log_coding_length log_ri_length ratio',detail)
    dump(out/'context289.tsv','study scale others whole_rank k radius ratio median_other as_low loo_min loo_max',stats)
if __name__=='__main__':main(Path(sys.argv[1]))
