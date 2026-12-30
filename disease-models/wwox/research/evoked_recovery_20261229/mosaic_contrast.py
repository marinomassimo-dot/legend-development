"""Read selected processed public UCSC features. No cell-level export or guide efficacy assumption."""
from orthogonal import targets,download,animals,Path,np,sys,json,zlib,gzip
from region import tab
def data(d):
    fields={v['name']:v for v in json.loads((d/'dataset.json').read_text())['metaFields']}
    def array(k):
        a=np.frombuffer(gzip.decompress((d/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
        assert len(a)==6348631
        if 'valCounts' in fields[k]:assert np.array_equal(np.bincount(a),[n for _,n in fields[k]['valCounts']])
        return a
    def names(k):return [g for g,_ in fields[k]['valCounts']]
    def is_a(k,x):return array(k)==names(k).index(x)
    hip=is_a('region_level2','HIP')
    ctx=is_a('region_level2','Isocortex')
    ex=is_a('neuron_type','Glut')
    inh=is_a('neuron_type','GABA')
    pv=is_a('predicted_subclass','052 Pvalb Gaba')
    guide=array('gene_target')
    lookup=names('gene_target')
    assert lookup[:4]==['Unassigned','Multiple','Non_target','Safe_target']
    ix=(guide>=2)&(hip|ctx)&(ex|inh)
    group=guide[ix].astype(int)
    source=array('source')[ix]
    info=animals(d/'media-3.xlsx')
    lit=np.array([info[s][0] for s in names('source')])[source]
    cat=np.column_stack([source,array('batch')[ix],array('predicted_group')[ix],array('predicted_subclass')[ix]])
    depth=array('numRNAUMIs')[ix].astype(float)
    assert np.min(depth)>0
    tx=np.empty((len(group),len(targets)),np.float32)
    for j,g in enumerate(targets):
        b=zlib.decompress((d/(g+'.bin')).read_bytes())
        pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==g
        raw=np.expm1(np.frombuffer(b,dtype='<f4',offset=pos)[ix].astype(float))*depth/10000
        assert np.min(raw)>=0 and np.abs(raw-raw.round()).max()<0.001
        tx[:,j]=raw.round()
    regs={'HIP_Glut':hip&ex,'HIP_GABA':hip&inh,'CTX_GABA':ctx&inh,'CTX_PV':ctx&inh&pv,'CTX_Glut':ctx&ex}
    for sub in ['016 CA1-ProS Glut','017 CA3 Glut','037 DG Glut']:
        regs[sub.split()[1]]=hip&ex&is_a('predicted_subclass',sub)
    return group,lookup,cat,lit,depth,tx,{key:value[ix] for key,value in regs.items()}
def divide(x,y):
    return np.divide(x,y,out=np.full(np.broadcast(x,y).shape,np.nan),where=y>1e-8)
def bands(x,n):return np.searchsorted(np.quantile(x,np.arange(1,n)/n),x)
def one(cat,lit,u,tx,a,n):
    _,code=np.unique(np.column_stack((cat,bands(u,n))),axis=0,return_inverse=True)
    b=a.copy()
    b[a==2]=1
    b[a==3]=2
    b[a>3]=0
    sizes=np.bincount(3*code+b,minlength=3*(code.max()+1)).reshape(-1,3)
    w=sizes.min(1)[code]/sizes[code,b]
    use=w>0
    if not use.any():return
    l,lc=np.unique(lit[use],return_inverse=True)
    j=lc*3+b[use]
    by=np.zeros((len(l)*3,tx.shape[1]))
    np.add.at(by,j,tx[use].astype(float)*(1e6*w[use]/u[use])[:,None])
    by=by.reshape(len(l),3,-1)
    tot=by.sum(0)
    left=tot[None,:,:]-by
    raw=np.array([tx[use&(b==i)].sum(0) for i in range(3)])
    support=[(b==0).sum(),*np.bincount(b[use]),w.sum()/3,len(np.unique(cat[use,0])),len(l)]
    assert np.allclose(np.bincount(b,weights=w),w.sum()/3)
    for g,i,h in [(g,i,None) for i,g in enumerate(targets)]+[(s+'/'+t,targets.index(s),targets.index(t)) for s,t in
                   [('Slc4a10','Slc4a8'),('Kcnq2','Hcn2'),('Slc6a8','Slc16a7'),('Mpc1','Slc16a7')]]:
        mean=tot[:,i]/support[4] if h is None else divide(tot[:,i],tot[:,h])
        om=left[:,:,i] if h is None else divide(left[:,:,i],left[:,:,h])
        foe=divide(om[:,0],om[:,1:].mean(1))
        folds=divide(mean[0],np.r_[mean[1:].mean(),mean[1:]])
        yield [g,*support,*raw[:,i].astype(int),*mean,*folds,foe.min(),foe.max()]
def main(d,out):
    download(d)
    guide,lookup,cat,lit,u,tx,regs=data(d)
    rows=[]
    for r,sel in regs.items():
        for name in ['Wwox','Kcnq2','Hcn2','Slc4a7','Mpc1','Adk','Slc12a5']:
            ids=sel&((guide<4)|(guide==lookup.index(name)))
            for n in [3,5,10]:
                for item in one(cat[ids],lit[ids],u[ids],tx[ids],guide[ids],n):
                    rows.append([r,name,n,*item])
    tab(out/'guide.tsv','region assignment bins outcome assigned supported_G supported_N supported_S weight mice litters umi_G umi_N umi_S G N S fold vs_N vs_S omit_min omit_max',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
