"""Evaluate sparsity and detection in the public thalamic screen."""
from supply import weights,expand,match,save,np,Path,sys,shuffle


def panel(cache):
    a,arms,depth,source,litter,cat,ctx,exc,inh,pv,sst,th,gu=weights(cache)
    a.update(expand(cache,'relay.sha256',depth))
    a.update(expand(cache,'assembly.sha256',depth))
    return a,arms,depth,cat,ctx,exc,inh,th


def main(cache,out):
    a,arms,depth,cat,ctx,exc,inh,th=panel(cache)
    strict=(a['Slc17a6']>0)&((a['Slc32a1']+a['Gad1']+a['Gad2'])==0)
    base=th&exc
    both=(a['Hcn2']>0)&(a['Hcn4']>0)
    neither=(a['Hcn2']+a['Hcn4'])==0
    rows=[]
    tests=[]
    keys=['Cacna1g','Cacna1h','Cacna1i','Hcn2']
    for label,sel in [('TH_exc',base),('strict',base&strict),('both',base&both),
                      ('neither',base&neither),('TH_inh',th&inh),('CTX_exc',ctx&exc)]:
        ix,w,st=match(sel,5,arms,depth,cat)
        if not len(ix):continue
        arm=arms[ix]
        v=np.column_stack([a[k][ix]*1e6/depth[ix] for k in keys])
        for i,k in enumerate(keys):
            y=v[:,i]
            r=np.stack([np.average(np.stack([y[q],y[q]>0]),axis=1,weights=w[q])
                      for j in range(3) for q in [arm==j]])
            (m,p),(b,t)=r[0],r[1:].mean(0)
            rows.append([label,k,*np.bincount(arm),sum(y[arm==0]>0),p,t,m,b,
                         p/t if t else 'NA',m/b if b else 'NA',m*t/(b*p) if b*p else 'NA'])
        if label!='TH_exc':continue
        data=np.column_stack([v,v[:,1]>0])
        z=shuffle(st,arm,w,data,np.random.default_rng(124),4999)
        means=np.stack([np.average(data[q],axis=0,weights=w[q])
                       for j in range(3) for q in [arm==j]])
        obs=means[0]/means[1:].mean(0)
        sim=z[:,0]/z[:,1]
        sim=np.column_stack([sim,sim[:,0]/sim[:,3]])
        for i,k in enumerate(keys+['CaV32_detection','CaV31_Hcn2']):
            x=list(obs)+[obs[0]/obs[3]]
            tail=((sim[:,i]<=min(x[i],1/x[i]))|(sim[:,i]>=max(x[i],1/x[i]))).sum()
            tests.append([k,x[i],*np.quantile(sim[:,i],[.025,.5,.975]),(1+tail)/5000])
    save(out/'sparse.tsv','stratum key W_n N_n S_n W_positive d_W d_C mean_W mean_C detect_fold mean_fold positive_fold',rows)
    save(out/'sparse_null.tsv','key ratio lo median hi add_one_two_tail',tests)


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
