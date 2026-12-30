"""Separate matching selection, weights and leverage in GSE158684. No replicate inference."""
import sys
from common import *
from nuclear_balance import gate,groups,DLX
sys.path.insert(0,str(Path(sys.argv[2])/'framework/scripts'))
from loop4_checks import selection,baseline
mat=np.load(Path(sys.argv[1])/'nuclear.npz')
z,d,names,arm=(mat[g] for g in ('z','d','names','arm'));names=names.tolist()
def counts(markers):
    keys=markers.upper().split()
    assert all(names.count(g)==1 for g in keys)
    return z[[names.index(g) for g in keys]].sum(0,dtype=float)
def called(s):
    return sum((counts(g)>0).astype(int) for g in s.split())>=2
targets='SLC38A1 SLC38A2 GLS SLC16A7 MPC1 MPC2 CKB CKMT1 SLC6A8 GAD1 GAD2 SLC32A1 SV2A'.split()
pair='SLC38A1/SLC16A7 GLS/MPC1 GLS/SLC38A1 MPC1/SLC16A7 GAD2/GLS SLC32A1/GAD2 SV2A/SLC32A1'.split()
records=[];cal=[];hits=[]
old=list(csv.DictReader(open('pooled.tsv'),delimiter='\t'))
for info,w in gate(z,d,names,arm):
    name,depth,method,nc,nk,support=info
    cls='inh' if name in ('GAD','DLX') else name
    start=called(dict(groups,GAD='GAD1 GAD2',DLX=DLX)[name])&(d>=depth)
    start&=~np.any([called(s) for k,s in groups.items() if k!=cls],axis=0)
    sel=(w.sum(1)>0)
    assert np.all(~sel|start) and np.all(w[np.arange(len(arm)),1-arm]==0)
    def equal(mask):
        v=np.column_stack([mask&(arm==i) for i in [0,1]])
        return v/v.sum(0)
    p0=equal(start);p1=equal(sel)
    for endpoint in targets+pair:
        a,_,b=endpoint.partition('/')
        x=counts(a);y=counts(b) if b else d.astype(float)/1e6
        X=x[sel]/d[sel];Y=y[sel]/d[sel]
        def test(u):
            return ((x/d)@u)/((y/d)@u)
        with np.errstate(divide='ignore',invalid='ignore'):
            v=test(w);oldv=test(p0);restricted=test(p1)
            raw=(x@p1)/(y@p1)
            fold=lambda t:t[1]/t[0]
            vals=[fold(g) for g in [oldv,restricted,v,raw]]
            if all(np.isfinite(vals[:3])):
                r=selection(np.flatnonzero(start),np.flatnonzero(sel),np.flatnonzero(w.sum(1)),before=vals[0],restricted=vals[1],after=vals[2])
                adj=[r['attrition'],r['adjustment']]
            else:adj=[np.nan,np.nan]
            U=w[sel]
            drop=(X@U-X[:,None]*U)/(Y@U-Y[:,None]*U)
            loo=drop[:,1]/drop[:,0]
            good=loo[np.isfinite(loo)]
            bounds=[len(good),np.min(good),np.max(good)] if len(good) else [0,np.nan,np.nan]
            rows=[np.sum(start&(arm==i)) for i in range(2)]
            records.append([*info,endpoint,*rows,*v,*vals,*adj,*bounds])
        if not b:
            for i in (0,1):
                q=w[:,i]>0
                t=x[q]*w[q,i]/d[q]
                hits.append([*info,a,i,np.sum(x[q]),np.sum(x[q]>0),t.max()/t.sum() if t.sum() else np.nan])
        if depth==500 and cls=='inh' and endpoint in targets and endpoint not in ('GAD1','GAD2'):
            prev=[r for r in old if r['gate']==name and r['method']==method and r['gene']==endpoint]
            assert len(prev)==1,endpoint
            ref=prev[0]
            axes=['n_control','n_loss','support']
            baseline(endpoint,vals[2],float(ref['ratio']),axes=list(zip(axes,[nc,nk,support])),reference_axes=[(i,int(ref[i])) for i in axes],settings=method,reference_settings=ref['method'],atol=1.1e-6)
            cal.append([name,method,endpoint,vals[2],ref['ratio']])
header='gate depth method control loss support endpoint'
save('entry.tsv',header+' start_c start_k mean_c mean_k original selected weighted pooled selection_delta weighting_delta finite_omit low high',records)
save('entry_calibration.tsv','gate method endpoint fresh previous',cal)
save('entry_support.tsv',header+' arm umi detected max_fraction',hits)
