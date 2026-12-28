"""Descriptive three-arm thalamic contrast. See relay_plan.md."""
from supply import weights,expand,match,save,np,Path,sys


def run(cache,out):
    a,arms,depth,source,litter,cat,ctx,exc,inh,pv,sst,th,gu=weights(cache)
    genes=dict(expand(cache,'relay.sha256',depth))
    genes['Wwox']=a['Wwox']
    rows=[]
    for mode,bins in [('primary',5),('depth',3),('depth',10),('guide',5)]:
        adj=cat if mode!='guide' else np.column_stack([cat,gu>10])
        ix,w,_=match(th&exc,bins,arms,depth,adj)
        arm=arms[ix]
        def stat(valid):
            data={}
            for g,r in genes.items():
                x=r[ix]*1e6/depth[ix]
                y=np.array([np.average(x[q],weights=w[q])
                            for j in range(3) for q in [valid&(arm==j)]])
                data[g]=np.append(y,y[1:].mean())
            for den in ('Hcn2','Hcn4','Cacna1h','Cacna1i'):
                if min(data[den])>0:data['Cacna1g/'+den]=data['Cacna1g']/data[den]
            return data
        vals=stat(arm>=0)
        om=[stat(litter[ix]!=g) for g in np.unique(litter[ix])]
        for k,r in vals.items():
            ratio=[r[0]/v if v>0 else 'NA' for v in r[1:]]
            keep=[d[k][0]/d[k][-1] for d in om if k in d and d[k][-1]>0]
            rows.append([mode,bins,k,*np.bincount(arm),len(set(litter[ix])),
                         sum(genes[k.split('/')[0]][ix[arm==0]]>0),*r,*ratio,
                         len(keep),min(keep,default='NA'),max(keep,default='NA')])
    save(out/'relay.tsv','mode bins key W_n N_n S_n litters W_detect W N S combined vs_N vs_S fold omissions omit_low omit_high',rows)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
