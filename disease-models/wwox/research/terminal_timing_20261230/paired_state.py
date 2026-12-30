"""Public UCSC mosaic. Same biological family as earlier IR2. Read-only data, no cell identifiers saved.
Usage python3 -B paired_state.py CACHE OUTPUT. See reproduction.md.
"""
import numpy as np
from pathlib import Path
import math,sys,hashlib,json,gzip,zlib
from links import save
here=Path(__file__).parent.resolve()
sys.path.insert(0,str(here.parent/'axonal_reserve_20261225'))
from mosaic import animals
def load(d):
    genes=[]
    for l in (here/'mosaic.sha256').read_text().splitlines():
        h,n=l.split()
        assert hashlib.sha256((d/n).read_bytes()).hexdigest()==h,n
        if n.endswith('.bin'):genes.append(n[:-4])
    fields={v['name']:v for v in json.loads((d/'dataset.json').read_text())['metaFields']}
    def names(k):return [z for z,n in fields[k]['valCounts']]
    def raw(k):return np.frombuffer(gzip.decompress((d/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
    def match(k,val):return raw(k)==names(k).index(val)
    gg=names('gene_target')
    keep=match('region_level2','Isocortex')&~np.isin(raw('gene_target'),[gg.index(z)for z in ('Unassigned','Multiple')])
    pv=match('predicted_subclass','052 Pvalb Gaba')
    keep&=pv|match('predicted_subclass','053 Sst Gaba')
    info=animals(d/'media-3.xlsx')
    def col(k):return raw(k)[keep]
    dep=col('numRNAUMIs').astype(float)
    assert dep.min()>0
    mouse=col('source')
    lit=np.array([info[name][0]for name in names('source')])[mouse]
    x={}
    for g in genes:
        b=zlib.decompress((d/(g+'.bin')).read_bytes())
        pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==g
        v=np.expm1(np.frombuffer(b,'<f4',offset=pos)[keep].astype(float))*dep/10000
        assert np.min(v)>=0 and np.abs(v-np.rint(v)).max()<.001
        x[g]=np.rint(v)
    return gg,pv[keep],dep,mouse,lit,col('gene_target'),col('batch'),col('guideUMIs'),x
def main(d,o):
 gg,pv,dep,m,lit,t,b,g,x=load(d)
 groups=[gg.index(k)for k in ('Wwox','Non_target','Safe_target')]
 pairs=[('Atp2b2','Atp6v0a1'),('Atp2b3','Atp6v0a2'),('Syt2','Syt1'),('Nptn','Gabrg2')]
 stats=[];support=[];peers=[];loc=[];even=[]
 for name,k in [('PV',pv),('SST',~pv)]:
    sel=np.flatnonzero(k);a=t[k];mice=m[k];lits=lit[k];depth=dep[k]
    y={key:v[k]/depth*1e6 for key,v in x.items()}
    def band(arr,n):return np.searchsorted(np.quantile(arr,np.arange(1,n)/n),arr)
    for rule,nb,ng in [('main',5,3),('depth',5,1),('fine',10,3)]:
        h=band(depth,nb)
        st=np.unique(np.column_stack([mice,b[k],h,band(g[k],ng)]),axis=0,return_inverse=True)[1].ravel()
        ctrl=[a==j for j in groups[1:]]
        count=np.array([np.bincount(st[z],minlength=st.max()+1)for z in ctrl])
        i=np.flatnonzero((count[:,st]>0).all(0)&~(ctrl[0]|ctrl[1]))
        gr,inv,n=np.unique(np.column_stack([a[i],st[i]]),axis=0,return_counts=True,return_inverse=True)
        w=(np.minimum(n,count[:,gr[:,1]].min(axis=0))/n)[inv.ravel()]
        ww=a[i]==groups[0]
        u=i[ww]; L=np.unique(lits[u])
        kept=np.unique(st[u])
        support.append([name,rule,sum(a==groups[0]),len(u),w[ww].sum(),len(np.unique(mice[u])),len(L),len(kept),*[int(count[j,kept].sum())for j in (0,1)]])
        def matched(v):
            z=np.column_stack([v[i]]+[np.bincount(st[r],weights=v[r],minlength=st.max()+1)[st[i]]/count[j,st[i]]for j,r in enumerate(ctrl)])
            assert np.isfinite(z).all()
            return z
        def total(r):return np.bincount(a[i],weights=w*r,minlength=len(gg))
        wt=total(np.ones(len(i)))
        def mean(v,mask):return np.average(v[mask],weights=w[mask],axis=0)
        def record(key,v,ratio=False):
            full=mean(v,ww)
            h=np.array([mean(v,ww&(mice[i]==mm))for mm in np.unique(mice[u])])
            l0=np.array([lits[u][mice[u]==mm][0]for mm in np.unique(mice[u])])
            assert set(l0)==set(L) and len(l0)==len(h)
            for agg,V in [('mouse',h),('litter',np.array([np.mean(h[l0==ll],axis=0)for ll in L]))]:
                z=V.mean(axis=0)
                rng=np.array([V[l0!=ll].mean(axis=0) if agg=='mouse'else V[L!=ll].mean(axis=0) for ll in L])
                for j,label in enumerate(['non','safe']):
                    cut=rng[:,0]/rng[:,j+1] if ratio else rng[:,0]-rng[:,j+1]
                    even.append([name,rule,key,agg,label,'fold' if ratio else 'diff',z[0],z[j+1],z[0]/z[j+1] if ratio else z[0]-z[j+1],min(cut),max(cut)])
            obs=[]
            for l in L:
                z=mean(v,ww&(lits[i]!=l))
                obs.append(z[0]/z[1:]if ratio else z[0]-z[1:])
            for j,label in enumerate(['non','safe']):
                bas=full[j+1]
                value=full[0]/bas if ratio else full[0]-bas
                rng=[z[j]for z in obs]
                stats.append([name,rule,key,label,'fold' if ratio else 'diff',full[0],bas,value,min(rng),max(rng)])
        for gene,y0 in y.items():
            record(gene,matched(y0),True)
            record(gene+'_detect',matched((y0>0)*1.0))
        for left,right in pairs:
            for tail in (.25,.5):
                tag=f'{left}_{right}_{tail}'
                def low(gene):
                    result=np.zeros(len(a))
                    for level in np.unique(h):
                        jj=h==level;ref=jj&(ctrl[0]|ctrl[1])
                        cut=np.quantile(y[gene][ref],tail)
                        result[jj]=y[gene][jj]<=cut
                    return result
                aa,bb=low(left),low(right)
                za,zb,zz=map(matched,(aa,bb,aa*bb))
                record(tag+'_A',za);record(tag+'_B',zb);record(tag+'_both',zz)
                # Cross-product around the pooled-control stratum means, same centering for all arms.
                pa=za[:,1:].mean(axis=1)[:,None];pb=zb[:,1:].mean(axis=1)[:,None]
                residual=zz-pa*zb-pb*za+pa*pb
                record(tag+'_centered',residual)
                if rule=='main'and tail==.25:
                    for ll in L:
                        sub=ww&(lits[i]==ll)
                        loc.append([name,tag,int(ll),sub.sum(),len(np.unique(mice[i[sub]])),w[sub].sum(),int(sum(zz[sub,0])),*mean(zz,sub)])
                    both=total(zz[:,0]);dn=[]
                    for v in (1,2):
                        dn.append((both-total(zz[:,v]))/np.maximum(wt,1))
                    eligible=(wt>=.8*wt[groups[0]])&(wt<=1.25*wt[groups[0]])
                    eligible[groups[0]]=False
                    high=[r>=r[groups[0]]-1e-10 for r in dn]
                    peers.append([name,tag,eligible.sum(),sum(high[0]&high[1]&eligible)])
 save(o/'paired_even.tsv','class rule measure unit reference metric target control value min_omit_litter max_omit_litter',even)
 save(o/'paired_state.tsv','class rule measure reference metric target control value min_omit_litter max_omit_litter',stats)
 save(o/'paired_support.tsv','class rule assigned counted mass mice litters strata available_non available_safe',support)
 save(o/'paired_litter.tsv','class pair litter n mice mass n_joint target non safe',loc)
 save(o/'paired_peers.tsv','class pair comparators both_as_high',peers)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
