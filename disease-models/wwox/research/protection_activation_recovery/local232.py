"""Cross-model checks. Run python3 local232.py MOSAIC OUT from repository root.
"""
from contrast228 import *
import mix179
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def cross(cache,out):
    gs,a,d,x,litter,cat,ms=load(cache,out)
    xx=['ABAT','ALDH5A1','SDHA','SDHB','WWOX','GAD1','GAD2','SLC32A1','GLUL','SLC6A11','SYT2','SST','PVAlB'.upper()]
    v=x[:,[gs.index(k)for k in xx]]
    bases=[ms[k]for k in ['ctxPV','ctxSST','ctxLamp5']]
    labels=['PV','SST','Lamp5','rest']
    ot=ms['ctxI']&~np.logical_or.reduce(bases)
    bases.append(ot)
    info=[];res=[];con=[]
    for f,sel in zip(labels,bases):
        for i in [0,1,2]:
            t=sel&(a==i)
            for k,name in enumerate(xx):
                info.append([f,i,name,int(t.sum()),v[t,k].sum(),(v[t,k]>0).sum(),len(set(cat[t,0]))])
    for omit in ['none','GLUL_positive','SLC6A11_positive']:
        take=np.ones(len(a),bool)if omit=='none'else x[:,gs.index(omit.split('_')[0])]==0
        for bins in ([1,5,10]if omit=='none'else[5]):
            for tag,sel in list(zip(labels,bases))[1:]:
                gs0=[support(mask&take,cat,a,d,bins)for mask in [bases[0],sel]]
                for wt in ['overlap','source']:
                    g=comparable(gs0,cat,wt)
                    src=set(cat[b[0][0],0]for b,w in g[0])
                    lit=set(litter[b[0][0]]for b,w in g[0])
                    if len(lit)<2:continue
                    number=[sum(len(b[0])for b,w in h)for h in g]
                    for stat,m in [('CPM',v/d[:,None]),('det',(v>0).astype(float))]:
                        est={}
                        for excl in [None]+list(lit):
                            h=[[(b,w)for b,w in r if excl is None or litter[b[0][0]]!=excl]for r in g]
                            t=np.stack([aggregate(r,m)for r in h])
                            with np.errstate(divide='ignore',invalid='ignore'):
                                y=np.concatenate([t,(t[:,:,0]/t[:,:,1])[:,:,None]],axis=-1)
                            est[excl]=effects(y)
                        z0=est.pop(None)
                        zz=np.stack(list(est.values()))
                        for k,n in enumerate(xx+['ABAT/ALDH5A1']):
                            for j,u in enumerate(['0v1','0v2','2v1']):
                                arr=zz[:,2,j,k];arr=arr[np.isfinite(arr)]
                                res.append([tag,omit,bins,wt,stat,u,n,*number,len(src),len(lit),*z0[:,j,k],len(arr),min(arr,default=np.nan),max(arr,default=np.nan)])
                    if omit=='none'and bins==5 and wt=='overlap':
                        z=aggregate(g[1],v/d[:,None])
                        for j in [0,1,2]:
                            for k in [0,1]:
                                parts=[sum(w*(v[b[j],k]/d[b[j]]).mean()for b,w in g[1]if cat[b[j][0],0]==s)for s in src]
                                con.append([tag,j,xx[k],len(src),sum(v0>0 for v0 in parts),max(parts)/z[j,k]if z[j,k]else np.nan])
    save(out,'mask','label arm gene n total positive sources',info)
    save(out,'weights','other omit bins scheme metric control gene pv_n other_n mice litters pv other_fold ratio loo_n lo hi',res)
    save(out,'influence','other arm gene sources contributing largest_share',con)
def early(out):
    mix179.PANEL=('ABAT ALDH5A1 PDXK PDXP AASS ALDH7A1 PCCA PCCB DHTKD1 FLAD1 RFK PLPBP PIPOX AADAT PNPO OGDH SLC25A21 SLC25A29 SLC25A15 GCDH ECHS1 WWOX SRR KCNc1 SYT2 PVALB SST SLC6A11 GLUL PROX1 C1QL2 DCX SOX11 CALB1 WFS1 GRIK4').upper().split()
    d,k,x,hits=mix179.read()
    names=mix179.PANEL
    ratios=['PDXK/PDXP','ABAT/ALDH5A1','AASS/ALDH7A1','PCCA/PCCB','AASS/DHTKD1','PNPO/PDXP']
    m=x/d[:,None]
    rr=[]
    for group in ['Exc','Inh','Astro']:
        core=np.all([v<2 for g,v in hits.items()if g!=group],0)
        det=lambda g:x[:,names.index(g)]>0
        for h in [2,3]:
            sel=core&(hits[group]>=h)
            for bins in [1,5,10]:
                for pattern in (['naive','state','extra']if group=='Exc'else['naive']):
                    col=[np.searchsorted(np.quantile(d[sel],np.arange(1,bins)/bins),d)]
                    if pattern!='naive':col.extend([det('PROX1')|det('C1QL2'),det('DCX')|det('SOX11'),det('CALB1')])
                    if pattern=='extra':col.extend([det('WFS1'),det('GRIK4')])
                    _,q=np.unique(np.stack(col,axis=1),axis=0,return_inverse=True)
                    q=q.ravel()
                    n=np.bincount(2*q[sel]+k[sel],minlength=2*(max(q)+1)).reshape(-1,2)
                    w=n.min(1);keep=sel&(w[q]>0)
                    if sum(w)==0:continue
                    y=[];raw=[];ns=[]
                    for arm in [0,1]:
                        sub=keep&(k==arm)
                        z=w[q[sub]]/n[q[sub],arm]
                        ns.append(sum(sub));raw.append(x[sub].sum(0))
                        y.append(np.stack([np.average(u[sub],axis=0,weights=z)for u in [m,x>0]]))
                    for metric,j in [('CPM',0),('det',1)]:
                        for name in names+ratios:
                            p,*r=name.split('/');a=names.index(p)
                            vals=[]
                            for i in [0,1]:
                                val=y[i][j,a]
                                if r:
                                    denom=y[i][j,names.index(r[0])]
                                    val=val/denom if denom else np.nan
                                vals.append(val)
                            rr.append([group,h,bins,pattern,metric,name,*ns,sum(w),raw[0][a],raw[1][a],vals[1]/vals[0]if vals[0]else np.nan])
    save(out,'early','gate h bins state metric gene ctrl_n ko_n weight ctrl_top_umi ko_top_umi fold',rr)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    cross(cache,out);early(out)
