"""Public mouse screen, conditional guide associations. No readout of loss per cell."""
import csv, json, gzip, hashlib, sys, zlib
from pathlib import Path
import numpy as np
from synphys import write
from expression import modules
P=Path(__file__).parent.resolve()
sys.path.insert(0,str(P.parents[1]/'axonal_reserve_20261225'))
from mosaic import animals
NAMES=['Wwox','Non_target','Safe_target']
def load(cache,allguides=False,extra=None):
    lines=(P/'mosaic.sha256').read_text().splitlines()
    if extra:lines+=(P/extra).read_text().splitlines()
    for line in lines:
        h,name=line.split()
        assert hashlib.sha256((cache/name).read_bytes()).hexdigest()==h
    info=json.loads((cache/'dataset.json').read_text())
    fields={m['name']:m for m in info['metaFields']}
    def meta(k):
        x=np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
        assert len(x)==info['sampleCount']
        return x
    def names(k):return [a for a,n in fields[k]['valCounts']]
    targets=names('gene_target')
    ids=[targets.index(n) for n in NAMES]
    assert targets[:4]==['Unassigned','Multiple','Non_target','Safe_target']
    tag=meta('gene_target')
    regions=meta('region_level2')
    cx=regions==names('region_level2').index('Isocortex')
    hip=regions==names('region_level2').index('HIP')
    keep=(cx|hip)&((tag>=2) if allguides else np.isin(tag,ids))
    tag=tag[keep]
    dep=meta('numRNAUMIs')[keep].astype(float)
    cols={}
    for line in lines:
        name=line.split()[1]
        if not name.endswith('.bin'):continue
        g=name[:-4]
        b=zlib.decompress((cache/name).read_bytes())
        pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==g
        raw=np.expm1(np.frombuffer(b,dtype='<f4',offset=pos)[keep].astype(float))*dep/10000
        assert np.min(raw)>=0 and np.abs(np.rint(raw)-raw).max()<.001
        cols[g]=np.rint(raw).astype('int32')
    for k,m in modules.items():
        genes=[g for g in m.split() if g in cols]
        if len(genes)!=len(m.split()):
            assert k in ('axon','active')
            k+='3'
        cols[k]=sum(cols[g] for g in genes)
    mice=animals(cache/'media-3.xlsx')
    cat=np.column_stack([meta(k)[keep] for k in ('source','batch','predicted_group','predicted_subclass')])
    litter=np.array([mice[s][0] for s in names('source')])[cat[:,0]]
    age=np.array([mice[s][2] for s in names('source')])[cat[:,0]]
    exc,inh=[meta('neuron_type')[keep]==names('neuron_type').index(g) for g in ('Glut','GABA')]
    pv=cat[:,3]==names('predicted_subclass').index('052 Pvalb Gaba')
    sels=dict(ctxPV=cx[keep]&inh&pv,ctxOtherInh=cx[keep]&inh&~pv,
              ctxEx=cx[keep]&exc,hipEx=hip[keep]&exc,hipPV=hip[keep]&inh&pv)
    return targets,ids,tag,cat,litter,age,dep,cols,sels

def compare(cache,extra=None,refs=None,joint=None):
    targets,ids,tag,cat,litter,age,dep,cols,sels=load(cache,extra=extra)
    rows=[]
    for site,mask in sels.items():
        ii=np.flatnonzero(mask)
        for bins in (1,3,5,10):
            q=np.searchsorted(np.quantile(dep[ii],np.arange(1,bins)/bins),dep[ii])
            z,gi=np.unique(np.column_stack([cat[ii],q]),axis=0,return_inverse=True)
            gi=gi.ravel()
            w=np.zeros(len(dep))
            ns=np.stack([np.bincount(gi[tag[ii]==i],minlength=len(z)) for i in ids])
            shared=np.min(ns,axis=0)
            for i,n in zip(ids,ns):
                ok=tag[ii]==i
                w[ii[ok]]=shared[gi[ok]]/n[gi[ok]]
            assert all(np.isclose(w[tag==i].sum(),shared.sum()) for i in ids)
            if shared.sum()==0:continue
            groups=[np.flatnonzero((w>0)&(tag==i)) for i in ids]
            subset=groups[0]
            levels=np.unique(litter[subset])
            if joint:joint(site,bins,groups,w,cols)
            def cluster(g):
                return np.stack([np.bincount(litter[j],weights=w[j]*cols[g][j]*1e6/dep[j],minlength=int(litter.max()+1))[levels] for j in groups])
            stats={k:cluster(k) for k in cols}
            for gene in list(cols):
                for den in refs or (['unit','presyn','active3'] if gene in ('Syt2','release','kv','sodium','axon3','target','Adora1','Slc12a5') else ['unit']):
                    x=stats[gene]
                    def est(idx):
                        a=x[:,idx].sum(axis=1)
                        if den!='unit':
                            b=stats[den][:,idx].sum(axis=1)
                            if b.min()<=0:return [np.nan,np.nan]
                            a=a/b
                        return [float(a[0]/v) if v else np.nan for v in a[1:]]
                    ix=np.arange(len(levels))
                    u=est(ix)
                    lo=np.array([est(np.delete(ix,j)) for j in ix])
                    finite=np.isfinite(lo).all()
                    rows.append([site,bins,gene,den,int(sum((tag[ii]==ids[0]))),int(shared.sum()),len(subset),len(np.unique(cat[subset,0])),len(levels),
                                 int(sum(age[subset]==37)),int(sum(age[subset]==42)),
                                 *[int(cols[gene][j].sum()) for j in groups],
                                 *[float(z/shared.sum()) for z in x.sum(axis=1)],*u,
                                 float(lo.min()) if finite else 'NA',float(lo.max()) if finite else 'NA'])
    write('mosaic','group bins gene ref assigned weight n_target mice litters age37 age42 count_t count_non count_safe cpm_t cpm_non cpm_safe vs_non vs_safe omit_min omit_max',rows)
if __name__=='__main__':compare(Path(sys.argv[1]))
