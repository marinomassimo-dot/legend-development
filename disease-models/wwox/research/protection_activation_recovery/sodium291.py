"""Public UCSC mosaic. Run sodium291.py UCSC_CACHE OUT. Fixed weights when omitting a litter."""
from pathlib import Path
import numpy as np
from mature284 import load,band,weighted,dump,sys
def evaluate(cache,out):
    x,d,mice,lit,tg,gg,pv,col=load(cache,'sodium291.sha256')
    x.update(HCN=x['Hcn1']+x['Hcn2'],Nav=x['Scn1a']+x['Scn2a'],Syn=x['Snap25']+x['Syt1']+x['Syp'])
    x['CPM']=d/1e6
    raw=np.column_stack(list(x.values()));genes=list(x)
    cpm=raw*1e6/d[:,None]
    ctrl=[gg.index(k)for k in ['Non_target','Safe_target']]
    u=gg.index('Wwox');K=len(gg)
    table=[];diagnose=[]
    for adj in ['base','state','burden']:
        group=[];wt=[];rawsum=[];ll=np.unique(lit)
        for mask in [pv,~pv]:
            def quant(z,n):
                v=np.zeros(len(d),int);v[mask]=band(z[mask],n);return v
            keys=[mice,col('batch'),quant(d,5)]
            if adj=='state':keys.extend([quant(x['Lhx6']/d,2),quant(x['Gad1']/d,2)])
            if adj=='burden':keys.append(quant(col('guideUMIs'),3))
            _,idx=np.unique(np.column_stack(keys),axis=0,return_inverse=True)
            i,w,v=weighted(cpm,mask,tg,ctrl,idx.ravel())
            a=np.zeros((K,len(ll),3,len(genes)))
            np.add.at(a,(tg[i],np.searchsorted(ll,lit[i])),w[:,None,None]*v)
            group.append(a)
            wt.append(np.bincount(tg[i],w,minlength=K))
            rawsum.append(raw[i[tg[i]==u]].sum(0))
        g=np.stack(group);depth=np.stack(wt);allval=g.sum(2)
        loo=allval[:,u,None,:,:]-g[:,u]
        which=[('Scn8a',k)for k in ['HCN','CPM','Nav','Scn1a','Scn2a','Ank3','Fgf14']]
        which+=[(k,'CPM')for k in genes if k not in ['CPM','Scn8a']]
        which+=[(k,'Syn')for k in ['Sv2a','Vps35','Vps26a','Syt2','Wwox']]
        for num,den in which:
            q,r=[genes.index(k)for k in [num,den]]
            for j,label in [(1,'N'),(2,'S')]:
                def ratio(arr):
                    return arr[...,0,q]*arr[...,j,r]/(arr[...,0,r]*arr[...,j,q])
                with np.errstate(divide='ignore',invalid='ignore'):
                    z=ratio(allval);omit=ratio(loo)
                    delta=z[0]/z[1]
                    drop=omit[0]/omit[1]
                finite=drop[np.isfinite(drop)]
                if not np.isfinite(delta[u]) or not len(finite):continue
                table.append([adj,num,den,label,*depth[:,u],*[int(a[q])for a in rawsum],*z[:,u],delta[u],len(finite),finite.min(),finite.max()])
                for lo in [.5,.8,.9]:
                    pool=np.all((depth>=depth[:,u,None]*lo)&(depth<=depth[:,u,None]/lo),axis=0)&(np.arange(K)!=u)&np.isfinite(delta)
                    val=delta[pool]
                    if len(val):diagnose.append([adj,num,den,label,lo,delta[u],len(val),int((val>=delta[u]).sum()),int((val<=delta[u]).sum()),*np.quantile(val,[.025,.5,.975])])
    dump(out/'sodium291.tsv','match numerator denominator reference PV_weight SST_weight PV_raw SST_raw PV_ratio SST_ratio interaction available_omissions low high',table)
    dump(out/'background291.tsv','match numerator denominator reference low_support interaction other_groups at_or_above at_or_below q025 median q975',diagnose)
if __name__=='__main__':evaluate(*map(Path,sys.argv[1:]))
