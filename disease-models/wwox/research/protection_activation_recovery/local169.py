"""Source-paired redox, shuttle and precursor contrasts, exploratory analysis of postnatal mosaic nuclei."""
from identity150 import profiles,bysource,sys,Path,save,np
from statecell import load_arms
from public_features import expand

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    panel=dict(expand(cache,'local169.sha256',d))
    a.update(panel)
    genes=['Wwox']+list(panel)
    hip=load_arms(cache)[9]
    pop={'ctx':ctx&exc,'hip':hip&exc,'pv':ctx&inh&pv}
    data=np.column_stack([a[g]*1.e6/d for g in genes])
    pairs=[('Gpt','Gpt2'),('Got1','Got2'),('Slc1a2','Slc1a3'),('Slc1a1','Slc2a3'),('Grin2b','Grin1'),('Gria1','Gria2'),('Atp1a3','Atp1a2')]
    rows=[]
    for mode in ('state','base'):
        cells={}
        for group,mask in pop.items():
            meta=state if mode=='state' else cat
            ix,t=bysource(mask,u,d,meta,src,data)
            cells[group]=ix,t
        common=sorted(set.intersection(*(set(t) for i,t in cells.values())))
        for group,(ix,t) in cells.items():
            for case,ss in [('all',sorted(t)),('common',common),('excluded',sorted(set(t)-set(common)))]:
                if not ss:continue
                ii=ix[(u[ix]==0)&np.isin(src[ix],ss)]
                ll=np.array([lit[ix[src[ix]==s][0]] for s in ss])
                if len(ss)<2:continue
                means=np.stack([t[s] for s in ss])
                for weight in ('animal','arm0','root'):
                    nums=np.array([sum(src[ii]==s) for s in ss])
                    w={'animal':nums**0,'arm0':nums,'root':np.sqrt(nums)}[weight]
                    with np.errstate(divide='ignore',invalid='ignore'):
                        def stat(sel):
                            x=np.average(means[sel],axis=0,weights=w[sel])
                            v=dict(zip(genes,x.T))
                            for k,h in pairs:v[k+'/'+h]=v[k]/v[h]
                            return v
                        pt=stat(ll==ll)
                        drop=[stat(np.arange(len(ss))!=i) for i in range(len(ss))]
                        for k,p in pt.items():
                            r=lambda p:p[0]/p[1:].mean()
                            z=[r(b[k]) for b in drop]
                            v=[*p,r(p),p[0]/p[1],p[0]/p[2],np.min(z),np.max(z)]
                            counts=[int(a[k][ii].sum()),int((a[k][ii]>0).sum())] if k in a else ['-','-']
                            rows.append([group,mode,case,weight,len(ss),len(set(ll)),len(ii),k,*counts,
                                    *[x if np.isfinite(x) else 'NA' for x in v]])
    save(out/'local169.tsv','group mode support weight mice litters targeted feature umi positive Wwox_arm non_target safe fold versus_non_target versus_safe leave_low leave_high',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
