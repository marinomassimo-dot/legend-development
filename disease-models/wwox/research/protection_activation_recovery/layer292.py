"""Public mouse matched guides and sham reference. Run layer292.py UCSC_CACHE OUT with sodium291.sha256."""
from pathlib import Path
import numpy as np
from mature284 import load,band,weighted,dump,sys
def evaluate(cache,out):
    def select(ct,pv,sst,raw,match):
        return ct&(match('neuron_type','Glut')|pv|sst)&(match('gene_target','Wwox')|match('gene_target','Non_target')|match('gene_target','Safe_target'))
    x,d,mice,lit,tg,gg,pv,col=load(cache,'sodium291.sha256',select=select)
    import json
    fields={s['name']:s for s in json.loads((cache/'dataset.json').read_text())['metaFields']}
    groups={v:col('predicted_subclass')==i for i,(v,n)in enumerate(fields['predicted_subclass']['valCounts'])}
    masks={'PV':pv,'SST':groups['053 Sst Gaba']}
    for k in ['007 L2/3 IT CTX Glut','006 L4/5 IT CTX Glut','005 L5 IT CTX Glut','030 L6 CT CTX Glut']:masks[k.split()[0]]=groups[k]
    masks['all_Glut']=~(pv|masks['SST'])
    x['HCN']=x['Hcn1']+x['Hcn2'];x['Nav']=x['Scn1a']+x['Scn2a']
    raw=np.column_stack(list(x.values()));genes=list(x)
    cpm=raw*1e6/d[:,None]
    ctrl=[gg.index(k)for k in ['Non_target','Safe_target']]
    outrows=[];rat=[]
    for group,mask in masks.items():
        def quant(z,n):
            v=np.zeros(len(d),int);v[mask]=band(z[mask],n);return v
        common=[mice,col('batch'),quant(d,5),col('predicted_subclass')]
        for tag,extra in [('base',[]),('burden',[quant(col('guideUMIs'),3)])]:
            idx=np.unique(np.column_stack(common+extra),axis=0,return_inverse=True)[1]
            i,w,v=weighted(cpm,mask,tg,ctrl,idx.ravel())
            assert (tg[i]==gg.index('Wwox')).all()
            litters=np.unique(lit[i])
            h=np.array([(w[:,None,None]*(lit[i]==l)[:,None,None]*v).sum(0)for l in litters])
            a=h.sum(0);left=a-h
            for num,den in [('Wwox',None),('Scn8a',None),('Fgf14',None),('Sv2a',None),('Vps35',None),('Scn8a','HCN'),('Scn8a','Nav'),('Scn8a','Fgf14')]:
                k=genes.index(num)
                def val(z):
                    y=z[...,k]
                    return y if den is None else y/z[...,genes.index(den)]
                with np.errstate(divide='ignore',invalid='ignore'):
                    allv=val(a);loo=val(left)
                    for j,q,label in [(0,1,'W_N'),(0,2,'W_S'),(2,1,'S_N')]:
                        ratio=allv[j]/allv[q]
                        if not np.isfinite(ratio):continue
                        drops=loo[:,j]/loo[:,q];drops=drops[np.isfinite(drops)]
                        outrows.append([group,tag,num,den or 'CPM',label,len(i),w.sum(),len(litters),int(raw[i,k].sum()),ratio,len(drops),min(drops,default=np.nan),max(drops,default=np.nan)])
    dump(out/'layer292.tsv','group match gene denominator contrast W_profiles support litters W_raw ratio finite low high',outrows)
if __name__=='__main__':evaluate(*map(Path,sys.argv[1:]))
