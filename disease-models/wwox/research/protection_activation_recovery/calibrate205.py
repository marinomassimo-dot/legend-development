"""Descriptive control against other genes facing the same contrast.
python3 path/to/calibrate205.py IG1_CACHE OUTPUT from the repository root.
"""
from mix205 import *
def controls(ig,out):
    gs,x=reference()
    tests=[];examples=[]
    markers={r['gene']for r in read('signatures205.tsv')}
    for code,sp,info,_,ids,obs in load_ex(ig):
        key='S_HIP'if code==1 else'S_CTX'
        _,a,b=models[key]
        s=a+b;m=len(a)
        for scope in ('complete','coding','all'):
            raw=defaultdict(lambda:np.zeros(len(s)))
            for t,(_,_,v)in obs.items():
                g,k,h=info[t]
                if not sp.get(g)or(scope=='complete'and not h)or(scope=='coding'and k!='protein_coding'):continue
                raw[g]+=v[s]
            names=Counter(k.upper()for k in raw)
            y={k.upper():v for k,v in raw.items()if names[k.upper()]==1 and min(v)>0}
            choices=[i for i,g in enumerate(gs) if g in y and np.min(x[i].mean(1))>0 and x[i].mean(1).sum()>=1]
            g=[gs[i]for i in choices]
            mat=np.stack([y[k]for k in g])
            fc=mat[:,m:].mean(1)/mat[:,:m].mean(1)
            level=np.log2(mat).mean(1)
            ref=x[choices].mean(2)
            norm=np.sqrt(ref/ref.sum(1,keepdims=True))
            avail=np.array([k not in markers|exclude for k in g])
            for n,d in pairs:
                sample,=[l for l in read('witnesses205.tsv')if l['model']==key and l['scope']==scope and l['panel']=='0'and l['method']=='aggregate'and l['left']==n and l['omission']=='0']
                r=np.array([[float(sample[c])for c in CELL]])
                i,j=g.index(n.upper()),g.index(d.upper())
                for k,mode in enumerate(('profile','expression','profile_level')):
                    def similar(t):
                        lev=np.abs(level-level[t])
                        dist=np.linalg.norm(norm-norm[t],axis=1)/np.sqrt(2)
                        sel=avail&(lev<=1 if mode=='profile_level'else True)
                        return np.argsort(np.where(sel,lev if mode=='expression'else dist,np.inf),kind='stable')[:50]
                    l=similar(i);u=similar(j)
                    aa=np.repeat(l,50);bb=np.tile(u,50)
                    take=aa!=bb
                    a1=np.r_[i,aa[take]];b1=np.r_[j,bb[take]]
                    low,high,_,_=envelope(ref[a1]/ref[b1],r)
                    fold=fc[a1]/fc[b1]
                    assert abs(fold[0]-float(sample['fold']))<1e-5
                    assert abs(low[0,0]-float(sample['min']))<1e-5
                    z=np.log2(fold/np.clip(fold,low[:,0],high[:,0]))
                    ct=z[1:]
                    tests.append([key,scope,n,d,mode,len(ct),fold[0],z[0],np.mean(ct<0),np.mean(ct>0),np.mean(np.abs(ct)>=abs(z[0])-1e-9),np.mean(ct<=z[0]+1e-9)])
                    if mode=='profile_level':
                        for role,h,near in [(n,i,l),(d,j,u)]:
                            for q in near:
                                examples.append([key,scope,role,g[q],level[q]-level[h],np.linalg.norm(norm[q]-norm[h])/np.sqrt(2),fc[q]])
    save(out,'calibration','model scope left right mode pairs observed signed_log2_overflow below above abs_tail low_tail',tests)
    save(out,'calibrationpeers','model scope role gene log2_level_difference hellinger fold',examples)
if __name__=='__main__':controls(Path(sys.argv[1]),Path(sys.argv[2]))
