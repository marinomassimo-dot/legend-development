"""Within-assignment, then between-assignment common-animal control of the contrast."""
from mosaic_contrast import data,download,np,sys,Path,tab
from orthogonal import targets
import itertools
def means(a,mask,bins):
    group,lookup,cat,lit,u,tx,regs=a
    ix=np.flatnonzero(mask)
    g=group[ix]
    q=np.searchsorted(np.quantile(u[ix[g<4]],np.arange(1,bins)/bins),u[ix])
    _,st=np.unique(np.column_stack([cat[ix],q]),axis=0,return_inverse=True)
    ref=np.zeros((st.max()+1,2),int)
    col=[targets.index(s) for s in ['Slc4a10','Slc4a8','Wwox']]
    cpm=tx[ix][:,col].astype(float)*1e6/u[ix,None]
    avg=np.zeros(ref.shape+(len(col),))
    for j in [0,1]:
        k=g==j+2
        np.add.at(ref[:,j],st[k],1)
        np.add.at(avg[:,j],st[k],cpm[k])
    avg/=np.maximum(ref[:,:,None],1)
    ss=np.flatnonzero((ref.min(1)[st]>0)&(g>=4))
    ss=ss[np.argsort(g[ss])]
    val=np.zeros((len(lookup),cat[:,0].max()+1,3,3))
    count=np.zeros(val.shape[:2])
    for sl in np.split(ss,np.flatnonzero(np.diff(g[ss]))+1):
        if not len(sl):continue
        tag=g[sl[0]]
        _,inv,nt=np.unique(st[sl],return_inverse=True,return_counts=True)
        w=np.minimum(nt[inv],ref[st[sl]].min(1))/nt[inv]
        vals=np.column_stack([cpm[sl],avg[st[sl]].reshape(len(sl),-1)])
        src=cat[ix[sl],0]
        np.add.at(count[tag],src,w)
        np.add.at(val[tag],src,(w[:,None]*vals).reshape(-1,3,3))
    val/=np.maximum(1,count[:,:,None,None])
    return val,count
def effects(a):
    # ... x class x arm x gene
    with np.errstate(divide='ignore',invalid='ignore'):
        v=a[...,0]/a[...,1]
        f=v[...,0]/v[...,1:].mean(-1)
        cc=v[...,0,None]/v[...,1:]
        per=a[...,0,:]/a[...,1:,:].mean(-2)
        return np.concatenate([f, (f[...,0]/f[...,1])[...,None],
                               cc[...,0,:]/cc[...,1,:],per[...,0,:],per[...,1,:]],axis=-1)
def analyze(args,dest):
    group,names,cat,lit,u,tx,regs=args
    src=cat[:,0]
    ll=np.zeros(src.max()+1,int)
    ll[src]=lit
    assert np.array_equal(ll[src],lit)
    k=names.index('Wwox')
    summary=[];check=[]
    for b in (3,5,10):
        a,c=zip(*(means(args,regs[reg],b) for reg in ['CTX_Glut','CTX_PV']))
        y=np.stack(a,axis=2)
        support=np.min(c,axis=0)
        for restrict in [False,True]:
            include=support>0
            if restrict:include=include&include[k]
            pos=include[k]
            for mode in ('mouse','litter','minimum'):
                def wt(mask,s):
                    if mode=='minimum':return mask*s
                    if mode=='mouse':return mask.astype(float)
                    z=np.zeros((len(mask),ll.max()+1))
                    for i in np.unique(ll):z[:,i]=mask[:,ll==i].sum(1)
                    return mask/np.maximum(1,z[:,ll])
                def weighted(v,t):
                    return effects(np.einsum('gi,gihjk->ghjk',t,v)/np.maximum(1,t.sum(1))[:,None,None,None])
                w=wt(include,support)
                z=weighted(y,w)
                base=weighted(np.broadcast_to(y[k],y.shape),wt(include,support[k])) if restrict else np.broadcast_to(z[k],z.shape)
                total=(support*include).sum(1)
                other=(include*support[k]).sum(1) if restrict else np.repeat(total[k],len(names))
                elig=(total>=29.99999)&(other>=29.99999)&(include.sum(1)>=10)&(np.arange(len(names))!=k)
                for f in [z,base]:
                    elig&=np.all((f[:,:5]>0)&np.isfinite(f[:,:5]),axis=1)
                for scope in ['all','close']:
                    ix=elig.copy()
                    if scope=='close':ix[elig]&=np.abs(np.log2(total[elig]/other[elig]))<=.5
                    for j,label in enumerate(['avg','NT','ST'],2):
                        summary.append([b,mode,'intersection' if restrict else 'within',scope,label,
                            ix.sum(),int((z[ix,j]>=base[ix,j]).sum()),np.median(z[ix,j]),np.median(base[ix,j]),
                            (base[ix,j]<=1).sum(),np.min(base[ix,j]),np.max(base[ix,j])])
                if restrict:continue
                litters=np.unique(ll[pos])
                for n in (1,2):
                    sets=list(itertools.combinations(litters,n))
                    sub=np.array([pos&~np.isin(ll,x) for x in sets])
                    vals=weighted(np.broadcast_to(y[k],(len(sub),*y[k].shape)),wt(sub,support[k]))
                    for j,label in enumerate('glut pv relative NT ST glut10 glut8 glutW pv10 pv8 pvW'.split()):
                        check.append([b,mode,pos.sum(),len(litters),total[k],label,z[k,j],n,len(sets),min(vals[:,j]),max(vals[:,j]),(vals[:,j]>1).sum()])
    tab(dest/'background_common.tsv','bins mode animals scope control n as_far median_other median_W W_not_above_one min_W max_W',summary)
    tab(dest/'parts.tsv','bins mode animals litters weight effect estimate omitted total low high above_one',check)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    download(cache)
    analyze(data(cache),out)
