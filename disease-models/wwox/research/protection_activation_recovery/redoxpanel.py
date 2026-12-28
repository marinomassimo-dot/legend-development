"""Descriptive comparison of reserve markers in a matched three-arm public screen."""
from position import load_arms,expand,match,np,save,sys,Path,guide_meta
from gverify import verify

RATIOS=['Gsr/Pgd','Gsr/G6pdx','Gsr/Gss','Gclm/Gclc','Gss/Slc1a1','Mpc1/Mpc2','Nampt/Nmnat2','Slc6a8/Ckmt1']

def run(cache,aux,out):
    gs,_,arm,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=load_arms(cache)
    a=dict(expand(cache,'redoxpanel.sha256',d))
    a['Wwox']=x[:,gs.index('Wwox')]
    indicators=dict(expand(cache,'position.sha256',d))
    labels,gu,_=guide_meta(cache)
    meta=np.c_[cat,(indicators['Dcx']+indicators['Sox11'])>0,indicators['Calb1']>0]
    ids,_,_,_=verify(cache,aux,arm,d,src,gu,arm==0)
    y=np.stack([a[g]*1e6/d for g in a],axis=1)
    rows=[]
    for group,mask in [('hip',hip&exc),('ctx',ctx&exc),('pv',ctx&inh&pv),('th',th&exc)]:
        for mode,category in [('state',meta),('base',cat)]:
            data=[]
            for j in range(5):
                choose=mask if j==0 else mask&(ids!=j)
                ix,w,_=match(choose,5,arm,d,category)
                u=arm[ix]
                means=dict(zip(a,np.stack([np.average(y[ix[u==k]],axis=0,weights=w[u==k]) for k in range(3)]).T))
                for label in RATIOS:
                    n,q=label.split('/')
                    if min(means[q])>0:means[label]=means[n]/means[q]
                if j==0:
                    prefix=[group,mode,int(sum(u==0)),round(w.sum()/3)]
                    original=means
                    raw={g:a[g][ix[u==0]].sum() for g in a}
                data.append({g:v[0]/v[1:].mean() for g,v in means.items() if v[1:].mean()>0})
            for g in original:
                if not all(g in z for z in data):continue
                oms=[z[g] for z in data[1:]]
                tag=g.split('/')[0]
                rows.append(prefix+[g,raw[tag],*original[g],data[0][g],min(oms),max(oms)])
    save(out/'redoxpanel.tsv','group mode n weight metric guide_umi guide non safe fold min_omit max_omit',rows)

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
