"""Exploratory genome-wide background sensitivity in the two nuclear pools.

Use equal-depth molecule resampling, reassignment, overlap adjustment and
matched reference genes. No p values. The control panel is fixed before
resampling, matched on pooled abundance and relative enrichment in candidates
without using the sign of any loss-control difference.
"""
from pathlib import Path
import numpy as np
import sys, gzip, csv, time, collections
import balance as bal
import stage as st
P=Path(__file__).parent
probes='Slc13a5 Slc13a3 Slc38a3 Mpc1 Mpc2 Mmaa Mut Mcee Pcca Pccb Pcx Gpt2 Slc1a4 Slc1a5 Acsf2 Slc7a6 Atp1a2 Glul Slc25a11'.split()
def load(root,arm):
    def source(ext):
        p=root/'geo/GSE158684'/('GSE158684_'+arm+'_filtered_'+ext+'.gz')
        return gzip.open(p,'rt')
    with source('features.tsv') as f:genes=[r.split('\t')[1] for r in f]
    with source('matrix.mtx') as f:
        nf,n,k=map(int,next(l for l in f if not l.startswith('%')).split())
        a=np.fromstring(f.read(),dtype=np.int32,sep=' ').reshape(-1,3)
    assert nf==len(genes) and len(a)==k
    g,j,v=a.T
    assert np.all(j[1:]>=j[:-1])
    ix={s:i for i,s in enumerate(genes)}
    pooled=np.bincount(g-1,weights=v,minlength=nf)
    pos=np.array([ix[s]+1 for s in st.markers])
    hit=np.bincount(j[np.isin(g,pos)]-1,minlength=n)
    ok=(g!=ix['Ttr']+1)&(hit[j-1]>=3)
    cut=np.r_[0,np.bincount(j[ok]-1,weights=v[ok],minlength=n).cumsum()].astype(int)
    eligible=np.flatnonzero(np.diff(cut)>=750)
    assert len(genes)<65536
    molecules=np.repeat((g[ok]-1).astype('uint16'),v[ok])
    arrays=[molecules[cut[i]:cut[i+1]] for i in eligible]
    ttr=np.bincount(j[g==ix['Ttr']+1]-1,weights=v[g==ix['Ttr']+1],minlength=n)[eligible]
    return genes,arrays,ttr,pooled
def reference(genes,pool,arrays,exclude):
    freq=np.bincount(np.concatenate(arrays),minlength=len(genes))
    same=np.divide(freq,pool,out=np.zeros_like(pool),where=pool>0)
    count=collections.Counter(genes)
    valid=np.array([g not in exclude and count[g]==1 and not g.startswith(('mt-','Gm','Rpl','Rps','Hba','Hbb')) for g in genes])
    peers={}
    rows=[]
    for g in probes:
        i=genes.index(g)
        assert freq[i]>0 and same[i]>0
        # Absolute log deviations penalize under- and over-matching symmetrically.
        dist=np.full(len(genes),np.inf)
        hit=(freq>0)&valid
        dist[hit]=np.hypot(np.log2(freq[hit]/freq[i]),np.log2(same[hit]/same[i]))
        I=np.argsort(dist,kind='stable')[:150]
        peers[g]=I
        for num,k in enumerate(I,1):
            rows.append([g,int(freq[i]),round(same[i],5),num,genes[k],int(freq[k]),round(same[k],5),round(dist[k],5)])
    return peers,rows
def setup(root):
    a,b=[load(root,k) for k in ('ctrl','ko')]
    genes,aa,at,ac=a
    assert b[0]==genes
    arrays=aa+b[1]
    y=np.repeat([0,1],[len(aa),len(b[1])])
    ttr=np.concatenate([at,b[2]])
    sig=st.stages(root)
    panels={**{k:v.split() for k,v in st.e.tags.items()},'line':st.markers,'stress':st.react,
            'contam':st.neg,'p':['Aqp1','Foxj1','Kl'],'earlyall':sig['early'],'lateall':sig['late']}
    markers=set(g for lst in panels.values() for g in lst)
    with (P/'matched.tsv').open() as f:exclude=markers|{r['gene'] for r in csv.DictReader(f,delimiter='\t')}
    peers,rows=reference(genes,ac+b[3],arrays,exclude)
    idx={s:i for i,s in enumerate(genes)}
    wanted=sorted(set([idx[g] for g in markers|set(probes)] + list(np.concatenate(list(peers.values())))))
    remap=np.full(len(genes),len(wanted),dtype=np.int32)
    remap[wanted]=np.arange(len(wanted))
    ix={genes[k]:i for i,k in enumerate(wanted)}
    arrays=[remap[a] for a in arrays]
    panels={k:[ix[g] for g in v] for k,v in panels.items()}
    return arrays,y,ttr,panels,ix,{k:remap[v] for k,v in peers.items()},rows
def draw(data,n,rng,settings=('basic','state','plex')):
    arrays,y,ttr,panels,ix,peers,_=data
    keep=np.fromiter((len(a)>=n for a in arrays),bool)
    usable=np.flatnonzero(keep)
    mat=np.empty((len(usable),len(ix)),np.int16)
    for i,k in enumerate(usable):
        a=arrays[k]
        mat[i]=np.bincount(a[rng.choice(len(a),n,replace=False)],minlength=len(ix)+1)[:-1]
    hit={k:(mat[:,I]>0).sum(axis=1) for k,I in panels.items()}
    hit['flags']=sum(hit[tag] for tag in ('ex','inh','ol','vas','im'))
    ok=(hit['line']>=3)&(hit['flags']<=1)&(hit['p']<=1)
    z=mat[ok];labels=y[keep][ok]
    h={g:v[ok] for g,v in hit.items()}
    # Ttr is a nuisance marker measured in the original library. All resampled molecules exclude it.
    m={'Ttr':ttr[keep][ok],'Gfap':z[:,ix['Gfap']]}
    for setting in settings:
        if setting=='basic':
            w=np.stack([labels==k for k in (0,1)]).astype(float)
            w/=w.sum(axis=1,keepdims=True)
        else:
            x=bal.make(n+m['Ttr'],m,h,{'state':'react','plex':'full'}[setting])
            w,_=bal.overlap(x[:,2:],labels)
        eff=1/(w**2).sum(axis=1)
        ctrl,ko=w@z
        delta=np.divide(ko-ctrl,ko+ctrl,out=np.full_like(ctrl,np.nan),where=(ko+ctrl)>0)
        for g in probes:
            i=ix[g]
            for k in (50,150):
                values=delta[peers[g][:k]]
                values=values[np.isfinite(values)]
                # Midrank is conditional on at least one observation for probe and comparator.
                q=np.nan if not np.isfinite(delta[i]) or not len(values) else np.mean((values<delta[i])+.5*(values==delta[i]))
                yield (setting,k,g),[ctrl[i],ko[i],delta[i],q,len(values),*eff]
def main(root,reps=2048,depths=(750,1500,3000)):
    start=time.monotonic()
    data=setup(root)
    if reps==2048:st.e.save('peer_reference','gene pooled share rank peer peer_pooled peer_share log2_distance',data[-1])
    for n in depths:
        values=collections.defaultdict(list)
        rng=np.random.default_rng(746568+n)
        for j in range(reps):
            for k,v in draw(data,n,rng):values[k].append(v)
            if (j+1)%256==0:print(n,j+1,round(time.monotonic()-start,1),flush=True)
        rows=[]
        for (setting,k,g),v in values.items():
            a,b,d,q,count,nc,nk=np.array(v).T
            valid=q[np.isfinite(q)]
            cuts=np.quantile(valid,[.05,.5,.95]) if len(valid) else np.full(3,np.nan)
            rows.append([n,setting,k,g,len(d),*np.round([np.median(nc),np.median(nk)],2),
                         int((a==0).sum()),int((b==0).sum()),int((d<0).sum()),int((d>0).sum()),len(valid),
                         float(np.median(count)),*np.round(cuts,5),int((valid<.1).sum()),int((valid>.9).sum())])
        if reps==2048:
            st.e.save('peers_'+str(n),'depth mode neighbors gene draws median_ess_ref median_ess_loss zero_ref zero_loss down up usable median_refs p05 median p95 below10 above90',rows)
        print(n,reps,round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 2048)
