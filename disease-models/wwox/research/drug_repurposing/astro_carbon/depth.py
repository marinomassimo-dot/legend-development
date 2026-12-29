"""Sensitivity to capture and marker dropout, not sampling inference.

Resample observed UMIs without replacement with equal depth per eligible nucleus.
Use conditional hypergeometric draws. Recreate assignment from those UMIs or
keep the original calls fixed. No nucleus is an independent animal.
"""
from pathlib import Path
import numpy as np
import sys
P=Path(__file__).parent
sys.path.insert(0,str(P.parent/'gsh_entry'))
import entry as e
e.P=P
test="""Slc13a3 Slc13a5 Slc25a11 Slc25a10 Slc25a1 Mdh2 Pcx Mpc1 Mpc2 Gpt2 Gpt
Acsf2 Etfa Etfb Etfdh Acadsb Slc7a6 Slc7a5 Slc7a10 Slc3a2 Srr Phgdh Psat1 Slc1a4 Slc1a5 Slc38a2 Slc38a3 Slc38a5 Slc38a1 Atp1a2 Mut Mcee Pcca Pccb Mmaa Mmab Glud1
Oxct1 Acadm Glul Slc1a2 Slc1a3 Gfap Aqp4 Aldh1l1""".split()
e.genes=test
markers='Aqp4 Aldh1l1 Sox9 Gja1 Aldoc S100b Itpr2 Gpc5'.split()
react='Vim Serpina3n C3 Lcn2'.split()
other=' '.join(e.tags[g] for g in ('ex','inh','ol','vas','im')).split()
plex='Aqp1 Foxj1 Kl'.split()
names=list(dict.fromkeys(markers+react+other+plex+test))
m,r,o,p,t=[[names.index(g) for g in panel] for panel in [markers,react,other,plex,test]]
# Independent of the transport, synthesis and Gfap readouts.
def calls(x):
    count=(x[m]>0).sum(axis=0)
    flags=(x[o]>0).sum(axis=0)
    ok=(count>=3)&(flags<=1)&((x[p]>0).sum(axis=0)<=1)
    state=2*(count>=5)+(x[r]>0).any(axis=0)
    return np.where(ok,state,-1)
def draw(x,total,n,rng):
    # Sequential conditional multivariate hypergeometric in the declared gene order.
    left=total.copy()
    k=np.full_like(left,n)
    out=np.zeros_like(x)
    for i,xi in enumerate(x):
        j=xi>0
        out[i,j]=rng.hypergeometric(xi[j],left[j]-xi[j],k[j])
        k[j]-=out[i,j]
        left[j]-=xi[j]
    assert np.all((k>=0)&(k<=left))
    return out
def prepare(data,n):
    d,matrix,h=data
    d=(d-matrix['Ttr']).astype(int)
    x=np.array([matrix[g] for g in names],int)
    # Fewer than three original markers cannot be rescued by downsampling.
    ok=(d>=n)&((x[m]>0).sum(axis=0)>=3)
    return x[:,ok],d[ok],calls(x[:,ok])
def aggregate(x,label):
    out=np.zeros((4,len(t)+1))
    for j in range(4):
        cells=label==j
        out[j,0]=cells.sum()
        out[j,1:]=x[t][:,cells].sum(axis=1)
    return out
def contrast(a,b):
    w=np.minimum(a[:,0],b[:,0])
    def weight(v):
        return (w/np.maximum(v[:,0],1))@v[:,1:]
    return np.r_[w.sum(),weight(a),weight(b)]
def summarize(n,rule,data):
    vals=np.array(data)
    for i,g in enumerate(test):
        a,b=vals[:,1+i],vals[:,1+len(t)+i]
        finite=a>0
        x=b[finite]/a[finite]
        qs=[round(float(q),6) for q in np.quantile(x,[.05,.5,.95])] if len(x) else ['NA']*3
        yield [n,rule,g,len(vals),int(np.median(vals[:,0])),round(float(np.median(a)),3),round(float(np.median(b)),3),
               int((~finite).sum()),int(((a==0)&(b==0)).sum()),int((b>a).sum()),int((b<a).sum()),*qs]
def main(root,reps=2048):
    arms=[e.read(root,k,[]) for k in ('ctrl','ko')]
    results=[]
    for n in (750,1500,3000):
        rng=np.random.default_rng(20261228+n)
        keep=[prepare(arm,n) for arm in arms]
        rows={'frozen':[],'recalled':[]}
        for j in range(reps):
            pair=[draw(x,depth,n,rng) for x,depth,c in keep]
            for rule in rows:
                a,b=[aggregate(x,c if rule=='frozen' else calls(x)) for x,(_,_,c) in zip(pair,keep)]
                rows[rule].append(contrast(a,b))
        for rule,data in rows.items():
            results.extend(summarize(n,rule,data))
        print('depth',n,'complete',flush=True)
    e.save('depth','depth calls gene draws median_weight median_ref median_loss ref_zero both_zero up down finite_p05 finite_median finite_p95',results)
if __name__=='__main__':main(Path(sys.argv[1]))
