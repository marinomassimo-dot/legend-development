"""Technical sensitivity under random depth equalization. Never biological replication."""
import nuclei as core
import background as bg
from pathlib import Path
import numpy as np,sys,csv
from collections import defaultdict
P=Path(__file__).parent
probes='Atp1a2 Atp1a1 Atp1b1 Atp1b2 Fxyd1 Ckb Slc6a8 Slc1a2 Slc1a3'.split()
bg.probes=probes
orig=bg.reference
def protect(genes,pool,arrays,exclude):
    return orig(genes,pool,arrays,exclude|set(core.genes))
bg.reference=protect
def simulate(data,depth,seed):
    arrays,y,ttr,panels,ix,peers,_=data
    keep=np.fromiter((len(a)>=depth for a in arrays),bool)
    usable=np.flatnonzero(keep)
    rng=np.random.default_rng(seed)
    mat=np.empty((len(usable),len(ix)),np.int16)
    for i,k in enumerate(usable):
        a=arrays[k]
        mat[i]=np.bincount(a[rng.choice(len(a),depth,replace=False)],minlength=len(ix)+1)[:-1]
    hit={k:(mat[:,I]>0).sum(axis=1) for k,I in panels.items()}
    flags=sum(hit[tag] for tag in ('ex','inh','ol','vas','im'))
    stress=(hit['stress']+(mat[:,ix['Gfap']]>0))>0
    stage=hit['lateall']-hit['earlyall']
    for strength in [3,4]:
        ok=(hit['line']>=strength)&(flags<=1)&(hit['p']<=1)
        z=mat[ok];labels=y[keep][ok]
        if min(np.bincount(labels,minlength=2))<4:continue
        L=np.minimum(hit['line'][ok],5)
        Q=np.digitize(stage[ok],np.unique(np.quantile(stage[ok],[.33,.67])))
        for t in (0,1):
            # Match after reassigning identities. No outcome enters this matching.
            block=(L*3+Q)*2+stress[ok]
            if t:block=block*2+(ttr[keep][ok]>0)
            sizes=np.array([np.bincount(block[labels==k],minlength=80) for k in (0,1)])
            common=sizes.min(axis=0)
            if not common.sum():continue
            w=common[block]/sizes[labels,block]
            w=np.stack([w*(labels==k) for k in (0,1)])/common.sum()
            a,b,c,u=[z[:,ix[g]] for g in ('Atp1a2','Atp1b2','Ckb','Slc6a8')]
            rates=w@z
            with np.errstate(divide='ignore',invalid='ignore'):
                ratios=rates[1]/rates[0]
            vals={g:ratios[ix[g]] for g in probes}
            vals['mass']=common.sum()
            for g in ['Fxyd1','Atp1a2','Atp1b2','Ckb']:
                comp=ratios[peers[g]]
                comp=comp[np.isfinite(comp)]
                vals['peer_below_'+g]=np.mean(comp<vals[g]) if np.isfinite(vals[g]) else np.nan
            def rr(v,den=None):
                m=w@v
                if den is not None:
                    d=w@den
                    if min(d)<=0:return np.nan
                    m=m/d
                return core.divide(m[1],m[0])
            group=((b>0)&(c>0))
            vals.update(A2_B2=rr(a,b),A2_E2=rr(a,z[:,ix['Slc1a2']]),A2_pos=rr(a>0),
                        A2_given_pos=rr(a,a>0),A2_bc=rr(a*group,group),A2_other=rr(a*~group,~group))
            for g in ['AB','ABC','ABU']:
                terms=[a>0,b>0]+([c>0] if g=='ABC' else [u>0] if g=='ABU' else [])
                joint=np.logical_and.reduce(terms)
                measured=w@joint
                prob=np.ones((2,len(common)))
                for mask in terms:
                    count=np.stack([np.bincount(block[labels==k],weights=mask[labels==k],minlength=len(common)) for k in (0,1)])
                    prob*=count/np.maximum(sizes,1)
                # Exact conditional expectation from shuffling labels of detections independently within blocks.
                predicted=prob@common/common.sum()
                vals[g+'_delta']=100*np.diff(measured).item()
                vals[g+'_excess']=100*np.diff(measured-predicted).item()
            yield strength,t,vals
def go():
    data=bg.setup(core.F)
    with (P/'peers.tsv').open('w') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow('gene pooled share rank peer peer_pooled peer_share log2_distance'.split())
        writer.writerows(data[-1])
    draws=int(sys.argv[2]) if len(sys.argv)>2 else 2048
    with (P/'challenge.tsv').open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow('depth identity ttr target draws finite above_threshold median q05 q95'.split())
        for depth in (1000,1500,2000,2500,3000):
            results=defaultdict(list)
            for i in range(draws):
                for gate,t,vals in simulate(data,depth,[29122026,depth,i]):
                    for k,v in vals.items():results[gate,t,k].append(v)
            for (gate,t,k),vs in results.items():
                a=np.array(vs);a=a[np.isfinite(a)]
                cut=0 if k.endswith(('_delta','_excess')) else .5 if k.startswith('peer_') else 1
                w.writerow([depth,gate,t,k,draws,len(a),sum(a>cut),*(np.round(np.quantile(a,[.5,.05,.95]),5) if len(a) else ['NA']*3)])
            stream.flush()
            print(depth,draws,flush=True)
if __name__=='__main__':go()
