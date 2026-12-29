"""Reference trajectories and overlap with directions in P17 Wwox cortex.
python3 profiles193.py OUT. Depends on raw193.tsv from dpanel193.py.
"""
from dpanel193 import *
from itertools import combinations
def scores(v,feature):
    L,R,S=v.T
    n=np.vstack([L,R,(L+R)/2])
    d=S if feature=='Kcnc1' else n+S
    return np.divide(n,d,out=np.full_like(n,np.nan),where=d>0)
def count(x):return np.array([int(x[e]) for e in 'LRS'])
def main(out):
    data=read('raw193.tsv')
    features={'Kcnc1':-1,'Gabrg2':-1,'Nptn':-1,'N1':1,'C1':-1}
    rows=[];cases=[];hits=[]
    for group in ['cortex',*order]:
        age=group=='cortex'
        levels=ages if age else list(clock)
        val=defaultdict(dict)
        for f in features:
            for a in levels:
                raw=np.stack([count(r)for r in data if r['event']==f and
                  ((age and r['series']=='age' and r['class_or_age']==a) or
                   (not age and r['class_or_age']==group and r['condition_or_rep']==a))])
                assert len(raw)==(2 if age else 3)
                full=scores(raw,f);pooled=scores(raw.sum(0,keepdims=True),f).ravel()
                val[f][a]=full,pooled
                for j,u in enumerate(full):
                    rows.append([group,a,f,'LRM'[j],len(u),*raw.sum(0),u.mean(),u.min(),u.max(),pooled[j]])
        for i,j in combinations(range(len(levels)),2):
            # For development, earlier minus later represents a delay.
            # For activity, test the change relative to darkness at 0 h.
            if not age and i:continue
            ref,alt=(levels[j],levels[i]) if age else (levels[i],levels[j])
            status=[[]for k in range(3)]
            for f,sign in features.items():
                b,bu=val[f][ref];a,au=val[f][alt]
                for edge,(k,q) in enumerate(zip(b,a)):
                    y=np.r_[k,q];m=len(k);dv=q.mean()-k.mean()
                    diff=(q[:,None]-k[None,:]).ravel()
                    loo=[np.delete(q,x).mean()-k.mean() for x in range(m)]+[q.mean()-np.delete(k,x).mean() for x in range(m)]
                    options=[]
                    for z in combinations(range(2*m),m):
                        d=y[list(z)].mean()-np.delete(y,z).mean()
                        options.append(d)
                    ok=np.isfinite(y).all()
                    yes=lambda x:int(x) if ok else -1
                    status[edge].append([yes(dv*sign>0),yes(np.all(diff*sign>0)),yes((au[edge]-bu[edge])*sign>0)])
                    cases.append([group,ref,alt,f,'LRM'[edge],dv,au[edge]-bu[edge],np.min(loo),np.max(loo),diff.min(),diff.max(),
                                  yes(sum(abs(v)>=abs(dv)-1e-10 for v in options)),len(options),*status[edge][-1]])
            for mode,w in zip('LRM',status):
                t=np.array(w);yes=t>0
                hits.append([group,ref,alt,mode,sum(t[:,0]>=0),*yes.sum(0),*yes[:3].sum(0)])
    def tab(n,cols,records):
        write_table(out/(n+'193.tsv'),cols,[[round(z,7) if isinstance(z,float) and np.isfinite(z) else
                   'NA' if isinstance(z,float) else z for z in r]for r in records])
    tab('profile','class stage event edge n sumL sumR sumS avg min max pooled',rows)
    tab('shift','class ref alternative event edge delta pooled omit_min omit_max pair_min pair_max as_extreme allocations same all_pairs same_pooled',cases)
    tab('match','class ref alternative edge valid count all_pairs pooled first3 first3_all_pairs first3_pooled',hits)
if __name__=='__main__':main(Path(sys.argv[1]))
