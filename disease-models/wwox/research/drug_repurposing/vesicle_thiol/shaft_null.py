"""Finite conditional label diagnostics for matched pump contrasts, with real controls.
Use linearized log-ratio scores at the design-conditioned pooled means to
avoid undefined simulated ratios. Actual point estimates remain on their original scale.
"""
from relabel import distribution,Perturb,np,Path,sys,write
from shaft import genes
from itertools import combinations
def run(cache,n,seed):
    p=Perturb(cache)
    labels=[g.capitalize()for g in genes]
    idx=[p.genes.index(g) for g in labels]
    data=p.cpm[:,idx]
    tests=list(combinations(range(10),2))
    ans=[]
    for sk,site in enumerate(('PV','hip_E','cortex_I','cortex_E')):
        for ctrl in (1,2):
            # Weight the pooled expectation by shared mass, matching the test statistic.
            ref=0.;mass=0
            for key,w,x in p.pairs(site,5):
                ref=ref+w*data[np.r_[x[0],x[ctrl]]].mean(0);mass+=w
            ref/=mass
            assert np.all(ref>0)
            a,b=np.array(tests).T
            u=data/ref
            contrasts=np.column_stack((u,u[:,a]-u[:,b]))
            rng=np.random.default_rng(seed+10*sk+ctrl)
            avg,score,sim,ret,cells=distribution(p,site,ctrl,n,rng,contrasts,False)
            assert ret==mass
            names=labels+[labels[i]+'/'+labels[j] for i,j in tests]
            assert np.isfinite(sim).all()
            hi=np.max(np.abs(sim),axis=1)
            for k,g in enumerate(names):
                tail=sum(np.abs(sim[:,k])>=abs(score[k])-1e-10)
                adj=sum(hi>=abs(score[k])-1e-10)
                ans.append([site,ctrl,mass,cells,g,score[k],tail,adj,n,(tail+1)/(n+1),(adj+1)/(n+1)])
            print(site,ctrl,mass,cells,flush=True)
    write('shaft_random','site side mass matched feature z hits max_hits n nominal within_arm_max55',ans)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
