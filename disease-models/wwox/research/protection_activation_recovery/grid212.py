"""Check the nominal timing grid and evaluate discrete conditional area.
The grid for exact coincidences matters. Nominal 30 kHz is a sensitivity
and is not assumed to be the actual export resolution.
"""
from tally212 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def sim():
    rng=np.random.default_rng(20261231);ans=[]
    for name,p,q in [('same',[0,0],[0,0]),('neighbor',[0,0],[1,1]),('mixed',[0,1],[0,1])]:
        p,q=map(np.array,(p,q))
        x=(rng.random((200000,2))+p)*50000;y=(rng.random((200000,2))+q)*50000
        nn=[np.bincount(j,minlength=2).astype(float)for j in (p,q)]
        for t,z in zip(spans[1:],expected(*nn,50000)[1:]):
            n=(abs(x[:,:,None]-y[:,None,:])<=t).sum((1,2))
            assert abs(n.mean()-z)<6*n.std()/np.sqrt(len(n))
            ans.append([name,t,z,n.mean(),n.std()/np.sqrt(len(n))])
    return ans
def run(folder,out):
    rec=[];events=[]
    for i,k,T,x in load(folder):
        if T<600:continue
        v=part(x,0,600)
        S=sorted(eligibility(v,60))
        phase=np.concatenate([q for q in v])*30000
        a=np.abs(phase-np.rint(phase))
        obs=list(matrices(v,600,S,[50],[0]))[0]
        u=obs[2];rec.append([i,k,len(phase),sum(a<=.016)/len(a),np.median(a),u[:,0].sum(),u[:,0].max(),u[:,1].sum()])
        s=[np.bincount(np.rint(q*1e6).astype(int)//50000,minlength=12000).astype(float) for q in v]
        B=1500;ps=list(combinations(S,2))
        m=np.array([s[a]@s[b]for a,b in ps])
        n=np.array([s[a][1:]@s[b][:-1]+s[a][:-1]@s[b][1:]for a,b in ps])
        def pred(h):
            return m*(B*(2*h+1)-h*(h+1))/B**2+n*h*(h+1)/(2*B**2)
        for t in (0,100,1000,10000):
            j=spans.tolist().index(t)
            for ex in ([0,1] if t>100 else [0]):
                e=pred(t*3//100)-ex*pred(3)
                actual=u[:,j]-ex*u[:,1]
                events.append([i,t,ex,sum(actual),sum(e),np.median((actual-e)/obs[4])])
    save(out,'grid','record source events near30k median_phase_error exact maxpair within100us',rec)
    save(out,'check','scenario us expected simulated montecarlo_se',sim())
    save(out,'discrete','record us exc100 obs predicted median_excess',events)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
