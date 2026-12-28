"""Empirical rank stress test in hippocampus plus pseudo-targets from each control.
Draws generate diagnostics of support under sparse measurement, not independent samples."""
from others import compare
compare('HIP','hip_specificity',{'Gss','Gpx1'})
from mosaic import x, np, defaultdict, save
res=[]
rng=np.random.default_rng(69279)
for reg in ['HIP','Isocortex']:
 groups=defaultdict(lambda:[[],[],[]])
 for i in np.flatnonzero((x['region_level2']==reg)&(x['cell_type']=='Neuron')):
    if x['predicted_class'][i].split()[-1]!='Glut' or x['arm'][i] not in ['Wwox','Non_target','Safe_target']:continue
    k=tuple(x[j][i] for j in ('source','bin','predicted_class','predicted_subclass'))
    groups[k][['Wwox','Non_target','Safe_target'].index(x['arm'][i])].append(i)
 support=[(k,z) for k,z in groups.items() if all(z)]
 genes=['Gpx1','Gss','Wwox','Chac2','Gsr']
 V=np.stack([x[g] for g in genes]+[x['numRNAUMIs']],1).astype(float)
 def stats(A,M):
    summed=A.sum(-2)
    per=A[...,:-1]/A[...,[-1]]
    return np.stack([per.mean(-2),summed[...,:-1]/summed[...,[-1]]],-2)
 for ctrl in [1,2]:
    for strict in [False,True]:
        use=[(k,z) for k,z in support if not strict or min(len(z[1]),len(z[2]))>=2*len(z[0])]
        mice=sorted(set(k[0] for k,z in use))
        M=len(mice)
        v=np.zeros((M,len(genes)+1))
        obs=v.copy()
        pse=np.zeros((2000,*v.shape))
        cnts=np.zeros(M,int)
        for k,z in use:
            j=mice.index(k[0]); n=len(z[0]); ref=V[z[ctrl]]
            cnts[j]+=n
            obs[j]+=V[z[0]].sum(0)
            v[j]+=ref.mean(0)*n
            # Draw within the matched control bank. Its observed mean is the fixed denominator.
            pse[:,j]+=ref[rng.integers(len(ref),size=(len(pse),n))].sum(1)
        theta=stats(obs,M)/stats(v,M)
        samples=stats(pse,M)/stats(v,M)
        omit=np.stack([stats(np.delete(obs,i,0),M-1)/stats(np.delete(v,i,0),M-1) for i in range(M)])
        for j,g in enumerate(genes):
            for i,typ in enumerate(['mouse','pooled']):
                e=theta[i,j]; sim=samples[:,i,j]
                res.append([reg,'min2x' if strict else 'all', ['','Non_target','Safe_target'][ctrl],g,typ,
                            len(use),M,sum(cnts),int(obs[:,j].sum()),int((obs[:,j]>0).sum()),int((cnts==1).sum()),
                            *np.round([e,omit[:,i,j].min(),omit[:,i,j].max(),*np.quantile(sim,[.025,.5,.975])],6),
                            int((sim>=e).sum()),len(pse)])
save('pseudo','region support reference gene scale strata mice nuclei UMI mice_positive single_nucleus_mice observed omit_low omit_high pseudo025 pseudo50 pseudo975 ge draws',res)
