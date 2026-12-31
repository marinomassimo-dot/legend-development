"""Diagnostic random thinning of observed spikes, not a perturbation or a fitted energy model."""
from contexts import *
def rarefy(x,rng,reps):
    t=x.sum(axis=-1);u=t.min(axis=0)
    # Conditional on observed totals, sample without replacement per pair
    out=np.tile(x,(reps,1,1,1))
    for j,k in zip(*np.where(t>u)):
        if u[k]==0:out[:,j,k]=0
        else:out[:,j,k]=rng.multivariate_hypergeometric(x[j,k].astype(int),u[k],size=reps)
    assert np.all(out.sum(axis=-1)==u) and (out<=x).all()
    return out,u
def compare(z,y,splits):
    z=np.sqrt(z.astype('d'))
    q,ch,p,n=z.shape
    obs=np.eye(8)[y];weights=obs/obs.sum(axis=0)
    out=np.zeros((q,2,2))
    for ev,tr in splits:
        mask=obs[tr];mask/=mask.sum(axis=0)
        refs=np.einsum('ic,qhin->qhcn',mask,z[:,:,tr],optimize=True)
        s=z[:,:,tr].std(axis=2).clip(min=.1)**-2
        for a in range(2):
            mu=refs[:,a];ys=mu*s[:,a,None,:];b=(mu*ys).sum(axis=-1)
            dist=2*np.einsum('qcn,qhin->qhic',ys,z[:,:,ev])-b[:,None,None,:]
            wins=dist>=dist.max(axis=-1,keepdims=True)-1e-10
            out[:,a]=out[:,a]+np.einsum('qhic,ic->qh',wins/wins.sum(axis=-1,keepdims=True),weights[ev])/8
    return out
def execute(n,reps):
    dest=root/('thin'+str(n));dest.mkdir(exist_ok=True)
    for row in roster():
        path=dest/(row['file']+'.json')
        if path.exists() and json.loads(path.read_text())[0]['reps']==reps:continue
        for z,nu in datasets(row,'reserve' if n==16 else ''):
            k,idx,y,fold,_=events(z);s=split(y,idx,fold);lab=y[idx[0]]
            records=[]
            for g,reg in enumerate(areas):
                t=counts(z,reg,n,idx,k,[-170,30])
                for b,block in enumerate(blocks):
                    for j,ms in enumerate([-170,30]):
                        rng=np.random.default_rng([n,int(row['file']),g,b,j])
                        x=t[b,:,:,j];d,u=rarefy(x,rng,reps)
                        pattern=compare(np.concatenate([x[None],d]),lab,s)
                        a=scores(pattern.transpose(1,2,0))
                        r=dict(file=row['file'],mouse=row['mouse'],first=row['first'],units=n,area=reg,block=block,ms=ms,reps=reps,pairs=len(lab),both=int((u>0).sum()),G=int(x[0].sum()),N=int(x[1].sum()),kept=int(u.sum()))
                        for m in ['same','swap','GG','NN','Nfit','Gfit']:
                            w=a[m]
                            r[m]=round(float(w[0]),8)
                            r[m+'_eq']=round(float(w[1:].mean()),8)
                            r[m+'_se']=round(float(np.std(w[1:],ddof=1)/np.sqrt(reps)),8)
                        records.append(r)
            temp=path.with_suffix('.tmp')
            temp.write_text(json.dumps(records)+'\n');temp.replace(path)
            print(stamp(),n,row['file'],flush=True)
def aggregate(out,n,reps):
    tab=[];stats=defaultdict(list)
    old={(r['file'],r['area'],r['block'],r['ms']):r for r in read(out/f'crossfit{n}.tsv') if r['style']=='pattern'}
    for r in roster():
        path=root/('thin'+str(n))/(r['file']+'.json')
        if not path.exists():continue
        for row in json.loads(path.read_text()):
            ref=old[row['file'],row['area'],row['block'],str(row['ms'])]
            assert row['reps']==reps
            for key in ['same','swap','GG','NN','Nfit','Gfit']:
                assert abs(float(ref[key])-row[key])<1e-6
                for m,val in ((key,row[key]),(key+'_eq',row[key+'_eq']),(key+'_se',row[key+'_se']),(key+'_lost',row[key]-row[key+'_eq'])):
                    stats[row['first'],row['area'],row['block'],row['ms'],m].append(val)
            tab.append(row)
    assert len(tab)==(98 if n==8 else 86)*8
    dump(out/f'thin{n}.tsv',tab)
    dump(out/f'thin_summary{n}.tsv',[dict(first=f,area=g,block=b,ms=v,key=k,**summary(x))for (f,g,b,v,k),x in stats.items()])
if __name__=='__main__':
    n=int(sys.argv[2]);reps=int(sys.argv[3])
    if 'collect' in sys.argv:execute(n,reps)
    if 'build' in sys.argv:aggregate(Path(sys.argv[1]),n,reps)
