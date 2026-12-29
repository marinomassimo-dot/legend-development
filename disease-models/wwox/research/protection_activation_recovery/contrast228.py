"""Cross-region comparison using three-arm group matches fixed within regions.
python3 contrast228.py CACHE OUT (repository root). No inference to independent animals.
"""
from balance227 import *
from collections import Counter
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def comparable(groups,cat,scheme):
    key=lambda r:tuple(cat[r[0][0],:2])
    cnt=[]
    for blocks in groups:
        cc=Counter()
        for b in blocks:cc[key(b)]+=min(map(len,b))
        cnt.append(cc)
    bridge=cnt[0]&cnt[1]
    if scheme=='source':
        totals=Counter(s for s,b in bridge)
        bridge={k:1/totals[k[0]]for k in bridge}
    return [[(b,min(map(len,b))*bridge[key(b)]/cnt[i][key(b)])for b in v if key(b)in bridge]for i,v in enumerate(groups)]
def aggregate(g,q):
    return np.array([sum(w*q[b[i]].mean(0) for b,w in g)for i in range(3)])
def effects(t):
    # 2 regions x 3 conditions x features. Input nonnegative and without offsets
    with np.errstate(divide='ignore',invalid='ignore'):
        v=np.log2(t)
        d=v[:,[0,0,2]]-v[:,[1,2,1]]
        fin=d[0]-d[1]
        return 2**np.concatenate([d,fin[None]],axis=0)
def measure(g,q):
    t=np.array([aggregate(v,q)for v in g])
    with np.errstate(divide='ignore',invalid='ignore'):
        return effects(np.concatenate([t,(t[:,:,0]/t[:,:,1])[:,:,None]],-1))
def shuffle(g,q,rng,draws):
    # Each random row preserves all three arm sizes within one stratum.
    out=np.zeros((draws,3,2))
    for b,w in g:
        z=q[np.concatenate(b),:2]
        cuts=np.cumsum([0]+list(map(len,b)))
        idx=np.argsort(rng.random((draws,len(z))),axis=1)
        for k in range(3):
            out[:,k]+=w*z[idx[:,cuts[k]:cuts[k+1]]].mean(axis=1)
    return out
def run(cache,out):
    gs,a,d,x,litter,cat,masks=load(cache,out)
    f=json.loads((cache/'dataset.json').read_text())
    sub=np.array([k.split(' ',1)[1]for k,n in next(u for u in f['metaFields']if u['name']=='predicted_subclass')['valCounts']])[cat[:,3]]
    idx=['PDXK','PDXP']+[g for g in gs if g not in ['PDXK','PDXP']]
    x=x[:,[gs.index(g)for g in idx]]
    genes=idx+['PDXK/PDXP']
    y=x/d[:,None]
    records=[];contrib=[];sensitivity=[];sims=[]
    for bins in [5,1,10]:
        groups=[support(masks[k],cat,a,d,bins)for k in ['HIP_E','ctxE']]
        if bins==5:
            for j,subname in enumerate(sorted(set(sub[r[0][0]]for r in groups[0]))):
                t=np.concatenate([b[0]for b in groups[0]if sub[b[0][0]]==subname])
                contrib.append([subname.replace(' ','-'),len(t),len(set(cat[t,0])),*x[t,:2].sum(0),*(x[t,:2]>0).sum(0)])
        for style in ['overlap','source']:
            g=comparable(groups,cat,style)
            sources=set(cat[b[0][0],0]for b,w in g[0])
            lit=set(litter[b[0][0]]for b,w in g[0])
            h=[sum(len(b[0])for b,w in s)for s in g]
            for metric,data in [('CPM',y),('raw',x),('det',(x>0).astype(float)),('cap',np.minimum(x,1)/d[:,None])]:
                t=measure(g,data)
                for k,comp in enumerate(['0v1','0v2','2v1']):
                    for j,name in enumerate(genes):
                        records.append([style,bins,metric,comp,name,*h,len(sources),len(lit),*t[:,k,j]])
            if bins!=5:continue
            for by in ['omit_litter','omit_subclass','keep_subclass','omit_mouse','omit_cell']:
                vals=set(lit if by=='omit_litter'else sources if by=='omit_mouse'else np.concatenate([r[0]for r in groups[0]])if by=='omit_cell'else[sub[b[0][0]]for b in groups[0]])
                rows=[]
                for i,val in enumerate(sorted(vals)):
                    if by=='omit_litter':z=[[r for r in v if litter[r[0][0]]!=val]for v in groups]
                    elif by=='omit_mouse':z=[[r for r in v if cat[r[0][0],0]!=val]for v in groups]
                    elif by=='omit_cell':
                        keep=[[b[0][b[0]!=val],*b[1:]]for b in groups[0]]
                        z=[[b for b in keep if len(b[0])],groups[1]]
                    else:z=[[b for b in groups[0]if (sub[b[0][0]]==val)==(by=='keep_subclass')],groups[1]]
                    zr=comparable(z,cat,style)
                    if not zr[0]:continue
                    res=measure(zr,y)
                    for k,comp in enumerate(['0v1','0v2']):
                        rows.append([style,by,val.replace(' ','-')if 'subclass'in by else 'omit'+str(i),comp,sum(len(b[0])for b,w in zr[0]),*res[2,k,[0,1,-1]]])
                sensitivity+=rows
            rng=np.random.default_rng(202612290228)
            sim=[]
            for _ in range(12):
                u=np.stack([shuffle(r,y,rng,250) for r in g])
                v=np.log2(u[:,:,:,0]/u[:,:,:,1])
                z=v[0]-v[1]
                sim.extend(z[:,[0,0,2]]-z[:,[1,2,1]])
            sim=np.array(sim)
            for k,comp in enumerate(['0v1','0v2','2v1']):
                obs=np.log2(measure(g,y)[2,k,-1])
                sims.append([style,comp,obs,*np.quantile(sim[:,k],[.025,.5,.975]),sum(abs(sim[:,k])>=abs(obs)),len(sim)])
    rankings=[]
    from itertools import combinations
    for style in ['overlap','source']:
        for comp in ['0v1','0v2']:
            folds={r[4]:r[-1] for r in records if r[:4]==[style,5,'CPM',comp]and '/'not in r[4] and np.isfinite(r[-1])and r[-1]>0}
            ref=abs(np.log2(folds['PDXK']/folds['PDXP']))
            pairs=[abs(np.log2(folds[k]/folds[h])) for k,h in combinations(folds,2)]
            rankings.append([style,comp,len(folds),len(pairs),sum(z>=ref-1e-8 for z in pairs)])
    save(out,'ranking','style arms valid pairs extreme',rankings)
    save(out,'compare','style bins metric arms gene hip_n ctx_n sources litters hip ctx relative',records)
    save(out,'support','subclass n sources kUMI pUMI kPositive pPositive',contrib)
    save(out,'stress','style test label arms hip_n relative_K relative_P relative_K_over_P',sensitivity)
    save(out,'null','style arms log2obs low median high extreme draws',sims)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
