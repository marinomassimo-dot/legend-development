"""Source-paired redox, shuttle and precursor contrasts, exploratory analysis of postnatal mosaic nuclei."""
from identity150 import profiles,bysource,sys,Path,save,np
from statecell import load_arms
from public_features import expand

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    panel=dict(expand(cache,'shuttle165.sha256',d))
    a.update(panel)
    genes=['Wwox']+list(panel)
    hip=load_arms(cache)[9]
    pop={'ctx':ctx&exc,'hip':hip&exc,'pv':ctx&inh&pv,'other':ctx&inh&~pv,
         'marker':groups['two'],'strict':groups['confident']}
    data=np.column_stack([a[g]*1.e6/d for g in genes])
    pairs=[('Ldha','Ldhb'),('Slc25a12','Slc25a11'),('Mdh1','Mdh2'),('Got1','Got2'),
           ('Gpd1','Gpd2'),('Gclm','Gclc'),('Gss','Gclc'),('Gpx1','Gsr')]
    rows=[]
    for mode in ('state','base'):
        cells={}
        for group,mask in pop.items():
            meta=state if mode=='state' else cat
            if group=='marker':meta=meta[:,[0,1,4,5]] if mode=='state' else meta[:,:2]
            ix,t=bysource(mask,u,d,meta,src,data)
            cells[group]=ix,t
        for group,ref in [('hip','ctx'),('pv','ctx'),('pv','other'),('marker','ctx'),('strict','ctx'),('hip','pv')]:
            ix,t=cells[group]
            jx,q=cells[ref]
            ss=sorted(t.keys()&q.keys())
            if not ss:continue
            ll=np.array([lit[ix[src[ix]==s][0]] for s in ss])
            if len(set(ll))<2:continue
            def totals(ix):
                return ix[(u[ix]==0)&np.isin(src[ix],ss)]
            first,second=totals(ix),totals(jx)
            with np.errstate(divide='ignore',invalid='ignore'):
                def stat(sel,source):
                    arms=np.stack([source[s] for s,b in zip(ss,sel) if b]).mean(axis=0)
                    r=dict(zip(genes,arms.T))
                    for x,y in pairs:r[x+'/'+y]=r[x]/r[y]
                    return {k:x[0]/x[1:].mean() for k,x in r.items()}
                h=stat(ll==ll,t)
                m=stat(ll==ll,q)
                leave=[]
                for l in np.unique(ll):
                    e,f=stat(ll!=l,t),stat(ll!=l,q)
                    leave.append({k:e[k]/f[k] for k in e})
                for k,v in h.items():
                    z=[r[k] for r in leave]
                    nums=[v,m[k],v/m[k],np.min(z),np.max(z)]
                    rows.append([group,ref,mode,len(ss),len(set(ll)),len(first),len(second),k,
                         *[int(a[k][i].sum()) if k in genes else '-' for i in [first,second]],
                         *[x if np.isfinite(x) else 'NA' for x in nums]])
    save(out/'shuttle165.tsv','group reference mask shared_mice families units_a units_b feature umi_a umi_b fold_a fold_b quotient omit_low omit_high',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
