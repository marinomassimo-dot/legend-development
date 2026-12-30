"""Public cortical background check. Use GSE110256 inputs from cortical344.py."""
import csv
from pathlib import Path
import sys
import numpy as np
from cortical344 import data, normal, panels


def summarise(cache,out):
    genes,raw,rpkm,names,gsm,code=data(cache)
    idx,=np.where(names=='Acetylcysteine')[0]
    ctl=np.where(np.char.startswith(names,'Vehicle-'))[0]
    drug=np.setdiff1d(np.arange(len(names)),ctl)
    cpm,mr=normal(raw)
    read=np.median(cpm[:,ctl],1)>=1
    group=panels()
    group['recipient']='Nptx1 Nptxr Gria4 Nptn'.split()
    omit=set(sum(group.values(),[]))
    keep=read&np.array([g not in omit and not g.startswith('Kcn') for g in genes])
    hits=[(a,g,genes.index(g)) for a,h in group.items() for g in h if genes.count(g)==1 and read[genes.index(g)]]
    x=np.log2(cpm+1)
    norm=x[keep]-x[keep].mean(1,keepdims=True)
    cov=norm.T@norm/len(norm)
    v=np.diag(cov)
    rms=np.sqrt(np.clip(v[:,None]+v[None,:]-2*cov,0,None))
    modes={'rms':rms[:,ctl],
           'l1':np.column_stack([np.mean(abs(norm-norm[:,[j]]),axis=0) for j in ctl]),
           'corr':1-np.corrcoef(x[keep].T)[:,ctl]}
    neighbors={t:ctl[df.argsort(1)] for t,df in modes.items()}
    with (out/'neighbors345.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('method n_background_genes vehicle gsm distance rank_as_neighbor drugs_nearest n_drugs'.split())
        for t,df in modes.items():
            for j,u in enumerate(ctl):
                write([t,int(keep.sum()),names[u],gsm[u],round(float(df[idx,j]),6),
                       1+int(sum(df[idx]<df[idx,j])),int(sum(neighbors[t][drug,0]==u)),len(drug)])
    with (out/'adjust345.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('panel gene ratio_to_median ratio_to_first_rms ratio_to_first_l1 ratio_to_first_corr ratio_to_three_rms pc0_log pc1_log pc2_log pc4_log pc8_log raw_lower_drugs pc4_lower_drugs'.split())
        pcs=np.linalg.eigh(cov)[1][:,::-1]
        for a,g,i in hits:
            ref=[np.median(cpm[i,ctl])]+[cpm[i,neighbors[t][idx,0]] for t in modes]+[np.median(cpm[i,neighbors['rms'][idx,:3]])]
            vals=[cpm[i,idx]/z if z else np.nan for z in ref]
            for k in (0,1,2,4,8):
                sub=pcs[:,:k]
                r=x[i]-sub@(sub.T@x[i])
                vals.append(r[idx]-np.median(r[ctl]))
                if k==4:
                    below=sum(r[drug]<r[idx])
            write([a,g,*[round(float(z),6) if np.isfinite(z) else 'NA' for z in vals],
                   sum(cpm[i,drug]<cpm[i,idx]),below])
    with (out/'extremes345.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('panel n genes_below genes_above lower_total equal_total higher_total n_drugs'.split())
        for a in list(group)+['all_original']:
            u=[i for b,g,i in hits if (b==a or a=='all_original' and b!='recipient')]
            z=cpm[u]
            lo=(z<z[:,ctl].min(1)[:,None]).sum(0)
            hi=(z>z[:,ctl].max(1)[:,None]).sum(0)
            tot=lo+hi
            write([a,len(u),lo[idx],hi[idx],sum(tot[drug]<tot[idx]),sum(tot[drug]==tot[idx]),
                   sum(tot[drug]>tot[idx]),len(drug)])


if __name__=='__main__':
    summarise(*map(Path,sys.argv[1:]))
