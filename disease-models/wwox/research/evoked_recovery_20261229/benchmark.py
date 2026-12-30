"""Empirical background, not independent samples or a randomization test.
Freeze depth cuts per region across the two reference groups, not per guide assignment.
"""
from mosaic_contrast import data,download,np,sys,Path,tab
from orthogonal import targets
def evaluate(groups,names,cats,lit,u,x,mask,region,bins):
    ix=np.flatnonzero(mask)
    g=groups[ix]
    q=np.searchsorted(np.quantile(u[ix[g<4]],np.arange(1,bins)/bins),u[ix])
    _,st=np.unique(np.column_stack([cats[ix],q]),axis=0,return_inverse=True)
    ref=np.zeros((st.max()+1,2),int)
    col=[targets.index(s) for s in ['Slc4a10','Slc4a8','Wwox','Adora1','Kcnq2','Hcn2','Slc16a7','Mpc1']]
    y=x[ix][:,col].astype(float)
    cpm=y*1e6/u[ix,None]
    avg=np.zeros(ref.shape+(len(col),))
    for j in [0,1]:
        k=g==j+2
        np.add.at(ref[:,j],st[k],1)
        np.add.at(avg[:,j],st[k],cpm[k])
    avg/=np.maximum(ref[:,:,None],1)
    eligible=(ref.min(1)[st]>0)&(g>=4)
    relevant=np.flatnonzero(eligible)
    ss=relevant[np.argsort(g[relevant])]
    for sl in np.split(ss,np.flatnonzero(np.diff(g[ss]))+1):
        if len(sl)==0:continue
        tag=g[sl[0]]
        _,inv,nt=np.unique(st[sl],return_inverse=True,return_counts=True)
        w=np.minimum(nt[inv],ref[st[sl]].min(1))/nt[inv]
        count=w.sum()
        mice=np.unique(cats[ix[sl],0]).size
        lits=np.unique(lit[ix[sl]]).size
        vals=np.column_stack([cpm[sl],avg[st[sl]].reshape(len(sl),-1)])
        c=(w@vals/count).reshape(3,-1)
        with np.errstate(divide='ignore',invalid='ignore'):
            v=c[:,0]/c[:,1]
            score=v[0]/v[1:].mean()
            balance=c[0]/c[1:].mean(0)
            contrast=(c[:,4]/c[:,5])
            fuel=(c[:,6]/c[:,7])
            yield [region,bins,names[tag],round(count,5),mice,lits,*y[sl,:2].sum(0).astype(int),
                   *balance[:4],score,*(v[0]/v[1:]),contrast[0]/contrast[1:].mean(),fuel[0]/fuel[1:].mean()]
def main(d,out):
    download(d)
    args=data(d)
    rows=[]; summary=[]
    for region in ['HIP_Glut','CTX_Glut','CTX_GABA','CTX_PV','HIP_GABA']:
        for bins in [3,5,10]:
            r=list(evaluate(*args[:-1],args[-1][region],region,bins))
            if bins==5:rows.extend(r)
            for lim in [30,60]:
                active=[z for z in r if z[3]>=lim and z[4]>=10 and min(z[6:8])>0 and np.isfinite(z[12:15]).all() and min(z[12:15])>0]
                matched=next((z for z in active if z[2]=='Wwox'),None)
                if matched is None:
                    summary.append([region,bins,lim,len(active)]+['NA']*10)
                    continue
                peers=[z for z in active if z[2]!='Wwox']
                same=[z for z in peers if abs(np.log2(z[3]/matched[3]))<=.5]
                stats=[]
                for selected in (peers,same):
                    v=np.array([z[12] for z in selected])
                    stats.extend([len(v),np.median(v) if len(v) else 'NA',int(((v>=matched[12]) if matched[12]>=1 else (v<=matched[12])).sum())])
                summary.append([region,bins,lim,len(active),matched[3],*matched[12:15],*stats])
    tab(out/'background.tsv','region bins assignment weight mice litters raw10 raw8 fold10 fold8 Wwox Adora1 ratio ratio_N ratio_S Kcnq2_Hcn2 Slc16a7_Mpc1',rows)
    tab(out/'comparison.tsv','region bins minimum eligible W_weight W_ratio W_N W_S peers median as_far similar_n similar_median similar_as_far',summary)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
