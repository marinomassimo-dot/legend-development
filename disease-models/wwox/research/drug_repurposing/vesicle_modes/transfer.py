"""Cross-system signs only. Do not combine transcript amounts across organisms or infer functional rescue."""
from drug import *
import carrier
def expression(files,cache):
    fs,labels,gn,x,gs,ff,skips=inp(cache)
    assert len(set(g.upper() for g in gn))==len(gn)
    genes=[g.upper()for g in gn]
    for name,labs,z,tr,wt,loss in carrier.data(files):
        if name not in ('Syn_H','Syn_C','human_W15','adult_HPC'):continue
        if name.startswith('Syn'):
            key='ENSMUST00000024931.4'
            assert tr[key][0]=='TBC1D24'
            z['TBC1D24']=z['TBC1D24']-tr[key][1]
        a=[i for i,k in enumerate(labs) if k.startswith(wt)]
        b=[i for i,k in enumerate(labs) if k.startswith(loss)]
        in_use=sorted(i for i,t in enumerate(labels) if t in gs)
        cols=[i for i,g in enumerate(genes)if g in z and min(z[g][a+b])>0 and (x[i,in_use]>0).all() and np.isfinite(x[i,in_use]).all()]
        gp=[genes[i]for i in cols]
        src=np.log2(np.array([z[g][a+b]for g in gp]))
        # Median size sensitivity, one model at a time
        src-=np.median(src-src.mean(1,keepdims=True),axis=0)
        ref=src[:,:len(a)];ko=src[:,len(a):]
        if name.startswith('adult'):
            w=np.array([.5/sum(labs[j].split('_')[-1][0]==labs[i].split('_')[-1][0]for j in group)for group in [a,b]for i in group])
            shift=ko@w[len(a):]-ref@w[:len(a)]
        else:shift=ko.mean(1)-ref.mean(1)
        with np.errstate(divide='ignore',invalid='ignore'):
            log=np.log2(x[cols])
        yield name,labels,gs,gp,ref,ko,shift,log
def run(files,cache):
    carrier.keep.add('TBC1D24')
    genes={g.upper() for s in sets.values()for g in s.split()}
    modules=dict(pump='V1 V0 RAVE coat',traffic='TLDc endolys lysosome retromer',inhibitory='GABA GABA_AR PV',excitatory='GLU AMPA',stress='HSP astro IEG')
    chosen={k:(' '.join(sets[h]for h in v.split())).upper().split()for k,v in modules.items()}
    for k in ['OXR1','TBC1D24','NCOA7','ATP6V1A','GRIA1','SLC32A1','SLC17A7','GAD2','VPS35','MEAK7']:chosen[k]=[k]
    records=[];unit=[];qc=[]
    for name,labels,gs,gp,ref,ko,d,x in expression(files,cache):
        nt={g:i for i,g in enumerate(gp)}
        vehicle=[i for i,t in enumerate(labels)if 'veh.'in t and t in gs]
        bg=np.array([g not in genes for g in gp])
        eligible=np.flatnonzero(bg)
        for k,query in chosen.items():
            items=[nt[g]for g in query if g in nt]
            qc.append([name,len(nt),k,len(query),len(items),','.join(g for g in query if g not in nt)])
            if not items:continue
            si=np.array(items);sg=-np.sign(d[si])
            if not all(sg):continue
            for key,mat in calc(labels,gs,x):
                tr,r,spec,side,n,m=key
                if spec!='matched':continue
                idx=np.arange(n+m)
                y=mat[:,:n].mean(1)-mat[:,n:].mean(1)
                def effect(t):return np.mean(mat[t,:]*sg[:,None],axis=0)
                val=effect(si)
                v=val[:n].mean()-val[n:].mean()
                z=np.array([val[j].mean()-val[~j].mean()for j in (np.isin(idx,i)for i in combinations(idx,n))])
                loo=np.array([val[(idx<n)&(idx!=i)].mean()-val[(idx>=n)&(idx!=i)].mean() for i in idx])
                unit.append([name,k,tr,r,side,n,m,len(si),v,min(loo),max(loo),sum(abs(z)>=abs(v)-1.e-10),len(z),sum(sg*y[si]>0)])
                for scenario in ['source','paired','pooled']:
                    target=x[:,vehicle].mean(1) if scenario!='pooled'else mat.mean(1)
                    x0=ref.mean(1) if scenario!='pooled'else np.column_stack([ref,ko]).mean(1)
                    # paired includes magnitude and sign of the initial departure. Common genes are not independent.
                    peers=[];radii=[]
                    for i in si:
                        dist=(x0-x0[i])**2+(target-target[i])**2
                        if scenario!='source':
                            dist+=16*(d-d[i])**2
                            dist[np.sign(d)!=np.sign(d[i])]=np.inf
                        order=eligible[np.argsort(dist[eligible],kind='stable')[:100]]
                        assert np.isfinite(dist[order]).all()
                        peers.append(order);radii.append(np.sqrt(dist[order[-1]]))
                    for top in (25,100):
                        jj=np.stack(peers)[:,:top]
                        controls=np.mean(y[jj]*sg[:,None],axis=1)
                        if len(si)==1:hits=int(sum(sg[0]*y[jj[0]]>=v-1.e-10))
                        else:hits=None
                        records.append([name,k,tr,r,side,scenario,top,len(set(jj.flatten())),np.mean(np.abs(d[si])),v,np.mean(controls),v-np.mean(controls),hits,np.mean(np.abs(d[jj])),max(radii)])
    write('transfer_support','model common group design measured missing',qc)
    write('transfer','model group treatment ref contrast n m features sign_alignment omit_min omit_max abs_ge allocations opposed',unit)
    write('transfer_control','model group treatment ref contrast geometry k unique abs_source alignment expected excess at_least_for_single abs_neighbor radius100',records)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
