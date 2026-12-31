"""Public Allen r2.1 synchronous events, PATH_AS_IN_390 OUT.
Equal contrast within driver then driver within slice. Covariance is descriptive."""
from shared390 import *
def compare(q,out):
    gs=rows(q);ans=[];aux=[]
    def clean(z):return z['qc_pass']and not(z['has_electrical'] or z['has_polysynapse'])
    for target in ['PV','E']:
        for gap in [500,1000,4000]:
            sub=defaultdict(lambda:defaultdict(list));ns=0
            for src,targets in gs.items():
                ee,pp=[[z for z in targets if z[1]==tag and clean(z[0])]for tag in ['E',target]]
                for i,(aa,_,first)in enumerate(ee):
                    for j,(bb,_,second)in enumerate(pp):
                        if target=='E'and j<=i:continue
                        assert aa['slice_id']==bb['slice_id']
                        vectors=[]
                        for delay in [250,gap]:
                            a=trains(first,50,delay);b=trains(second,50,delay)
                            keys=sorted(set(a)&set(b))
                            if len(keys)<2:break
                            hit=[[k[h]for h in keys]for k in (a,b)]
                            assert np.allclose(first['time'][hit[0],:12],second['time'][hit[1],:12])
                            def extract(k,t):
                                return np.stack([z[k][ix,:12]for z,ix in zip((first,second),hit)])*t
                            data=[]
                            for v in [extract('mv',1),extract('noise',-1e3),extract('v',1e3)]:
                                for ix in [[0],[5,6,7],[8],[9,10,11]]:
                                    u=v[:,:,ix].mean(2)
                                    data.append([*u.mean(1),np.cov(u)[0,1],np.cov(u)[0,0],np.cov(u)[1,1]])
                            vectors.append((len(keys),np.array(data)))
                        if len(vectors)<2:continue
                        ns+=1
                        sub[aa['slice_id']][src].append(vectors)
            if not sub:continue
            cnt=np.array([v[0]for g in sub.values()for p in g.values()for z in p for v in z]).reshape(-1,2).sum(0)
            x=np.stack([np.mean([np.mean([[v[1]for v in z]for z in p],0)for p in g.values()],0)for g in sub.values()])
            for h in range(x.shape[2]):
                m=x[:,:,h].mean(0)
                cov=m[:,2]/np.sqrt(m[:,3]*m[:,4])
                d=np.diff(x[:,:,h,1]-x[:,:,h,0],axis=1).ravel()
                lo,hi=(np.min(np.sum(d)-d)/(len(d)-1),np.max(np.sum(d)-d)/(len(d)-1))if len(d)>1 else(np.nan,np.nan)
                ans.append([target,gap,['mV','sham','holding'][h//4],['first','late','restart','followers'][h%4],len(sub),sum(map(len,sub.values())),ns,*cnt,*m[:,:2].ravel(),d.mean(),sum(d>0),lo,hi,*cov])
    dump(out/'branch391.tsv','second_target longer_ms measure window slices drivers contrasts n250 nlong first250 second250 firstlong secondlong interaction positive_slices omit_lo omit_hi pooled_r250 pooled_rlong',ans)
if __name__=='__main__':compare(*map(Path,sys.argv[1:]))
