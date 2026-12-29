"""Audit integer compatibility and partition type vs mouse effects for M1."""
import numpy as np
from pathlib import Path
from motor189 import read,expression,project,design,write_table,sys,codes,wanted

def calc(cache,out):
    _,fa,y,blocks=read(cache)
    table=[];stats=[]
    cn,lib=expression(blocks,'total')
    S=y['SFA'];N=y['Max']-y['Wild']
    for family in ['Sst','Pvalb']:
        a=fa['RNA family']==family
        good=a&np.isfinite(S)
        ok=[]
        for d in [0,1]:
            k=(N-d)/(1+S)
            ok.append(np.abs(k-np.rint(k))<1e-6)
        for group,mask in [('reads',good),('no_backstep',good&(y['Wild']==0)),('backstep',good&(y['Wild']!=0))]:
            table.append([family,group,mask.sum(),*[np.sum(mask&t) for t in (ok[0],ok[1],ok[0]&ok[1],~(ok[0]|ok[1]))]])
        for gene,p in [('Cacna1g','SFA'),('Cacna1g','ISI'),('Kcnc2','Burst'),('Kcnc2','SFA'),('Ckb','Width'),('ratio','SFA')]:
            if gene=='ratio':
                val=np.full(len(lib),np.nan)
                keep=(cn['Ckb']>0)&(cn['Ckmt1']>0)
                val[keep]=np.log2(cn['Ckb'][keep]/cn['Ckmt1'][keep])
            else:val=np.log2(1+cn[gene]*1e6/lib)
            forms=[('raw',a),('high_confidence',a&(fa['RNA type confidence'].astype(float)>=0.8)),
                   ('no_backstep',a&(y['Wild']==0)),('nonzero',a&(val!=0))]
            if p=='ISI':forms.append(('log_ISI',a))
            if p=='Burst':forms.append(('binary',a))
            for key,sel in forms:
                mask=sel&np.isfinite(y[p])&np.isfinite(val)
                yy=y[p][mask]
                if key=='log_ISI':yy=np.log2(yy)
                if key=='binary':yy=(yy>0).astype(float)
                joint=np.char.add(np.char.add(fa['RNA type'][mask],'|'),fa['Mouse'][mask])
                for model in ['type_mouse_qc','exact']:
                    if model=='exact':
                        G=codes(joint)
                        keep2=(G @ G.sum(0))>=2
                        G=G[keep2]
                    else:
                        keep2=np.ones(mask.sum(),bool)
                        G=design(fa,lib,mask,'type_mouse_qc')
                    x=val[mask][keep2];v=yy[keep2]
                    z=project(G)
                    x=x-z@(z.T@x);v=v-z@(z.T@v)
                    ids=fa['Mouse'][mask][keep2]
                    if np.linalg.norm(x)*np.linalg.norm(v)<1e-10:continue
                    def score(i):
                        norm=np.linalg.norm(x[i])*np.linalg.norm(v[i])
                        return x[i]@v[i]/norm if norm>1e-10 else np.nan
                    part=score(slice(None))
                    # Omit each animal's contribution to the cross products. Fixed projections.
                    jack=[score(ids!=u)for u in set(ids)]
                    stats.append([family,gene,p,key,model,len(x),len(set(ids)),len(x)-z.shape[1]-1,len(jack)-np.isfinite(jack).sum(),
                                  *(round(w,6)for w in (part,np.nanmin(jack),np.nanmax(jack)))])
    write_table(out/'audit189.tsv','family group Nfits exact minus_one both neither',table)
    write_table(out/'sensitivity189.tsv','family gene endpoint variant model cells mice df omission_undefined partial_r omit_min omit_max',stats)
if __name__=='__main__':calc(*map(Path,sys.argv[1:]))
