"""Composition-aware comparisons. All results are contrasts of aggregate RNA, not activities."""
from inputs import genes,load,np,Path,pump,retrieve,sv,m
import sys,csv
def writer(name,header):
    w=csv.writer(open(name+'.tsv','w'),delimiter='\t',lineterminator='\n').writerow
    w(header.split());return w
def panel(arr,names):
    z=arr[...,[genes.index(g) for g in names]]
    with np.errstate(divide='ignore',invalid='ignore'):
        return np.exp(np.mean(np.log(z),axis=-1))
def metrics(arr):
    ans=dict(zip(genes,np.moveaxis(arr,-1,0)))
    for k,L in [('pump',pump),('retrieval',retrieve),('vesicle',sv),('synapse',['Syn1','Snap25','Syt1'])]:
        ans[k]=panel(arr,L)
    with np.errstate(divide='ignore',invalid='ignore'):
        for g in ['pump','retrieval','Slc32a1','Gad2','Nmnat2']:
            for h in ['vesicle','synapse']:ans[g+'/'+h]=ans[g]/ans[h]
        ans['Gad2/Slc32a1']=ans['Gad2']/ans['Slc32a1']
        ans['pump/retrieval']=ans['pump']/ans['retrieval']
    return ans
def score(v):
    with np.errstate(divide='ignore',invalid='ignore'):
        return v[...,0]/v[...,1:].mean(-1)
def run(d):
    args=load(d)
    from paired import source_means
    w=writer('guides','region bins weight mice litters support outcome umi_W umi_N umi_S W N S relative rel_N rel_S omit_low omit_high')
    for region in ['CTX_PV','CTX_GABA','CTX_Glut','HIP_GABA','HIP_Glut']:
        for nb in (5,3,10):
            mask=args[-1][region]
            y=source_means(args,mask,nb,genes)
            ct,_=source_means(args,mask,nb,genes,True)
            lit=np.array([v[0] for v in y.values()])
            wgt=np.array([v[1] for v in y.values()])
            mat=np.stack([v[2] for v in y.values()])
            for key,wt in [('litter',1/np.bincount(lit)[lit]),('mouse',np.ones_like(wgt)),('matched',wgt)]:
                stats=metrics(np.stack([np.average(mat,axis=0,weights=wt*(lit!=j)) for j in [-1,*np.unique(lit)]]))
                for g,z in stats.items():
                    om=score(z[1:])
                    with np.errstate(divide='ignore',invalid='ignore'):
                        row=[*z[0],score(z[0]),*(z[0,0]/z[0,1:]),om.min(),om.max()]
                    w([region,nb,key,len(y),len(np.unique(lit)),round(wgt.sum()),g,*(ct[:,genes.index(g)] if g in genes else ['-']*3),*np.round(row,6)])
def background(args,region,nb):
    group,names,cats,lit,u,x,regs=args
    ix=np.flatnonzero(regs[region])
    g=group[ix]
    q=np.searchsorted(np.quantile(u[ix[g<4]],np.arange(1,nb)/nb),u[ix])
    _,st=np.unique(np.column_stack([cats[ix],q]),axis=0,return_inverse=True)
    ref=np.zeros((st.max()+1,2))
    cpm=x[ix].astype(float)*1e6/u[ix,None]
    avg=np.zeros(ref.shape+(len(genes),))
    for j in [0,1]:
        k=g==j+2
        np.add.at(ref[:,j],st[k],1)
        np.add.at(avg[:,j],st[k],cpm[k])
    avg/=np.maximum(ref[:,:,None],1)
    relevant=np.flatnonzero((ref.min(1)[st]>0)&(g>=4))
    ss=relevant[np.argsort(g[relevant])]
    for sl in np.split(ss,np.flatnonzero(np.diff(g[ss]))+1):
        if not len(sl):continue
        tag=g[sl[0]]
        _,inv,nt=np.unique(st[sl],return_inverse=True,return_counts=True)
        w=np.minimum(nt[inv],ref[st[sl]].min(1))/nt[inv]
        count=w.sum()
        mice=np.unique(cats[ix[sl],0]).size
        lits=np.unique(lit[ix[sl]]).size
        vals=np.column_stack([cpm[sl],avg[st[sl]].reshape(len(sl),-1)])
        c=(w@vals/count).reshape(3,-1)
        mm=metrics(c)
        yield [region,nb,names[tag],round(count),mice,lits,*[score(mm[h]) for h in BGS]]
BGS='pump retrieval vesicle pump/retrieval pump/vesicle retrieval/vesicle Slc32a1/vesicle Gad2/Slc32a1'.split()
def screens(d):
    args=load(d)
    w=writer('screen','region bins endpoint Wwox_matching common_reference actual eligible others_as_low others_as_high median p05 p95')
    for region in ['CTX_PV','CTX_GABA','CTX_Glut']:
        for nb in [3,5,10]:
            rows=list(background(args,region,nb))
            actual=next(z for z in rows if z[2]=='Wwox')
            for i,h in enumerate(BGS,6):
                if region=='CTX_Glut' and ('Gad' in h or 'Slc' in h):continue
                for restrict in ['min30','near']:
                    other=[z for z in rows if z[2]!='Wwox' and z[3]>=30 and z[4]>=10 and z[5]>=4 and (restrict=='min30' or 0.75*actual[3]<=z[3]<=1.25*actual[3])]
                    a=np.array([z[i] for z in other if np.isfinite(z[i]) and z[i]>0])
                    b=actual[i]
                    if not len(a):continue
                    w([region,nb,h,actual[3],restrict,round(b,6),len(a),int(sum(a<=b)),int(sum(a>=b)),*np.quantile(a,[.5,.05,.95]).round(6)])
if __name__=='__main__':
    d=Path(sys.argv[1])
    run(d)
    screens(d)
