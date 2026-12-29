"""Evaluate left-out marker profiles. Run from project root:
python3 predict224.py OUTPUT
"""
from itertools import product
from expand223 import profiles,bisect,endpoints,read,Path,sys,write_table,np
from repeated216 import test,counts,labels,readtissue
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def predicted(w,x):
    val=w@x
    v=val[...,[0,2,4,6,7]]/val[...,[1,3,5,5,3]]
    return v[...,0,:]/v[...,1,:]

def conditions(x,t,ids,tol):
    # Each inequality is w_loss^T dot A dot w_control >= 0.
    # Since mixtures and matrix entries are nonnegative the denominators are positive.
    out=[]
    def add(i,j,r,h):
        a,b=np.outer(x[:,i],x[:,j]),np.outer(x[:,j],x[:,i])*r
        for c in (a*2**h-b,b*2**h-a):
            out.append(c/np.max(np.abs(c)))
    for k in ids:add([0,2,4,6,7][k],[1,3,5,5,3][k],t[k],tol)
    if 2 in ids and 3 in ids:add(4,6,t[2]/t[3],2*tol)
    return np.asarray(out)

def evaluate(x,target,ids,tol,lo,maxdepth=44,cap=300000):
    cond=conditions(x,target,ids,tol)
    dim=len(x);assert np.all(x>=0) and np.all(x[:,:7]>0) and dim*lo<1
    tri=(1-dim*lo)*np.eye(dim)+lo
    stack=[(np.stack([tri,tri])[None],0)]
    visited=0;deep=0
    null=[np.nan]*13
    limited=False
    while stack and visited<cap:
        pairs,depth=stack.pop()
        visited+=len(pairs);deep=max(deep,depth)
        k=pairs[:,0];c=pairs[:,1]
        z=(k[:,None]@cond[None])@c[:,None].transpose(0,1,3,2)
        keep=np.all(z.max((2,3))>=-1e-10,axis=1)
        if not np.any(keep):continue
        vals=z[keep].min(1)
        a,b,d=np.unravel_index(np.argmax(vals),vals.shape)
        pairs=pairs[keep]
        center=pairs.mean(2)
        v=np.stack([pairs[a,0,b],pairs[a,1,d]])
        mix=np.concatenate([v[None],center])
        pred=predicted(mix,x)
        with np.errstate(divide="ignore"):delta=np.max(abs(np.log2(pred[:,list(ids)]/target[list(ids)])),axis=1)
        j=np.argmin(delta)
        if delta[j]<=tol-1e-10:
            assert np.min(mix[j])>=lo-1e-10 and np.allclose(mix[j].sum(1),1)
            w=np.zeros((2,4));w[:,:dim]=mix[j]
            return ['witness',visited,deep,*w.ravel(),*pred[j]]
        if depth==maxdepth:
            limited=True;continue
        pairs=pairs[np.argsort(delta[1:])[::-1]]
        left,right=bisect(pairs[:,0]),bisect(pairs[:,1])
        new=np.concatenate([np.stack([u,v],axis=1) for u,v in product(left,right)])
        if len(new)>384:
            z=np.max(abs(np.log2(predicted(new.mean(2),x)[:,list(ids)]/target[list(ids)])),axis=1)
            new=new[np.argsort(z)[::-1]]
        for k in range(0,len(new),384):stack.append((new[k:k+384],depth+1))
    return ['open' if limited or stack else 'excluded',visited,deep,*null]

def analyze(out):
    t=endpoints()
    selected={g:[r['gene']for r in read('top224.tsv')if r['target']==g and int(r['rank'])<=5]for g in ['Other','Lamp5']}
    allg={g.upper()for z in selected.values()for g in z}|{'SLC32A1'}
    labs,table=counts()
    use=np.array([i for i,n in enumerate(labs)if n.startswith('CTX_')])
    sample=[labs[i]for i in use];mut=labels(sample)[0]
    assert set(table)>=allg
    sets=[('P47T',{g:table[g][use]for g in allg},~mut)]
    for name,m,x,c,_ in readtissue(allg):
        if name=='GSE158682' and m=='all':sets.append(('P17',x,c))
    ref={(r['area'],r['subclass']):float(r['Slc32a1'])for r in read('profiles223.tsv')if r['mode']=='reads'}
    group=['Pvalb','Sst','Vip','Other']
    lev={(r['area'],r['target'],r['gene'],r['cell']):float(r['cpm']) for r in read('marker224.tsv')}
    levels=[];fit=[]
    for panel,gs in selected.items():
        for label,gg in [(g,[g])for g in gs]+[('total',gs)]:
            for model,x,c in sets:
                a=np.stack([x[g.upper()]for g in gg]);b=x['SLC32A1']
                complete=(a.max(1)>0).all()
                z=a.sum(0);pos=z.min()>0
                miss=','.join(g for g,y in zip(gg,a) if y.max()==0)or '-'
                vals=[np.nan]*8
                if complete and pos:
                    v=np.log2(z/b)
                    if model=='P47T':vals=test(v,[l.split('_',1)[1]for l in sample])
                    else:
                        m=lambda h:2**(v[h&~c].mean()-v[h&c].mean())
                        oo=[m(np.arange(len(c))!=j)for j in range(len(c))]
                        vals[:3]=[m(c|~c),min(oo),max(oo)]
                levels.append([panel,label,model,miss,z.min(),z.max(),(z==0).sum(),*vals])
                if model!='P47T' or not complete or not pos:continue
                for area in ['VISp','ALM']:
                    fourth=np.array([sum(lev[area,panel,g,cell]for g in gg)/ref[area,cell]for cell in group])
                    p=profiles()[area,'reads'];mat=np.column_stack([np.stack([p[g]for g in group]),fourth])
                    # The prior witness is descriptive. Search for any compatible solution anew.
                    for lo in [.05,0]:
                        prev=next(r for r in read('expanded223.tsv')if r['area']==area and r['mode']=='reads'and r['model']==model and r['dim']=='4' and r['constraints']=='1234'and float(r['floor'])==lo)
                        w=np.array([[float(prev[k+'_'+g])for g in ('pv','sst','vip','other')]for k in ('ko','wt')])
                        pred=predicted(w,mat)[4]
                        for omit in (range(-1,len(c))if label=='total'and lo==.05 else [-1]):
                            active=np.arange(len(c))!=omit
                            obs=2**(v[active&~c].mean()-v[active&c].mean())
                            y=np.r_[t[model,omit],obs]
                            score=evaluate(mat,y,list(range(5)),.1,lo)
                            if score[0]=='witness':
                                assert np.all(abs(np.log2(np.array(score[-5:])/y))<=.1)
                            fit.append([panel,label,area,lo,omit,pred,obs,*score])
    save(out,'test','panel gene model absent_or_allzero min max zeros fold low high male female sexfold extreme assignments',levels)
    save(out,'predict','panel gene area floor omit earlier_example observed outcome checks depth ko_pv ko_sst ko_vip ko_other wt_pv wt_sst wt_vip wt_other gad gat pv kv new',fit)
if __name__=='__main__':analyze(Path(sys.argv[1]))
