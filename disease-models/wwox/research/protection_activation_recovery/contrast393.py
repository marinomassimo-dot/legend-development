"""Public mouse matched clock trains as in balance392.py. CACHE OUT."""
import balance392 as prior
from balance392 import *
from itertools import combinations
def exact(u):
    v=np.array(list(product([-1,1],repeat=len(u))))@u
    return sum(abs(v)>=abs(u.sum())-1e-10),len(v)
def run(q,out):
    gs=rows(q);ans=[];old=prior.rows
    def clean(z):return z['qc_pass']and not(z['has_electrical'] or z['has_polysynapse'])
    for tag in ['PV','E']:
        if tag=='E':
            def make(q):
                configs={}
                for src,z in gs.items():
                    r=[row for row in z if row[1]=='E'and clean(row[0])]
                    for j,(a,b)in enumerate(combinations(r,2)):configs[src,j]=[a,(b[0],'PV',b[2])]
                return configs
            prior.rows=make
        else:prior.rows=lambda q:gs
        groups=list(prior.collect(q))
        prior.rows=old
        for rule in ['raw','time','wide','tight']:
            for scale in ['mV','pooled_first','floor']:
                sub=defaultdict(lambda:defaultdict(list));pairs=0;counts=np.zeros(2,int);excluded=0
                for sl,src,((x,tx),(y,ty))in groups:
                    if tag=='E':src=src[0]
                    if rule!='raw':
                        i,j=prior.match(x,y,tx,ty,rule)
                        if not len(i):continue
                        x=x[i];y=y[j]
                    v=np.stack([x.mean(0),y.mean(0)])
                    if scale!='mV':
                        base=v[:,:,0].mean(0)
                        if scale=='floor':base=np.maximum(base,.25)
                        if min(base)<=0:excluded+=1;continue
                        v=v/base[None,:,None]
                    pairs+=1;counts+=[len(x),len(y)]
                    sub[sl][src].append(v)
                if not sub:continue
                a=np.stack([np.mean([np.mean(p,0)for p in g.values()],0)for g in sub.values()])
                for key,val in [('ninth_minus_followers',a[...,2]-a[...,3]),('first_minus_late',a[...,0]-a[...,1]),('sham',a[...,12]-a[...,13]),('adjusted',a[...,2]-a[...,3]-a[...,12]+a[...,13])]:
                    diff=val[:,1]-val[:,0];u=diff[:,1]-diff[:,0]
                    omit=(u.sum()-u)/(len(u)-1)if len(u)>1 else[np.nan]
                    ans.append([tag,rule,scale,key,len(sub),pairs,excluded,*counts,*diff.mean(0),u.mean(),np.median(u),sum(u>0),min(omit),max(omit),*exact(u)])
    dump(out/'contrast393.tsv','target rule scale outcome slices pairs excluded n250 n4000 E second difference median positive omit_lo omit_hi extreme assignments',ans)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
