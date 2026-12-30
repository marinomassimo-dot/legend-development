"""Reconcile earlier three-arm support with the frozen screen-wide depth bins."""
from match import *
s=Screen(sys.argv[1])
rows=[]
for site in ('PV','SST'):
    orig=s.sites[site].copy()
    s.sites[site]&=np.isin(s.tag,[2,3,s.names.index('Wwox')])
    s.strata(site,5)
    ix,w=s.matched('Wwox')
    prior=[r for r in csv.DictReader(open('../../protection_activation_recovery/vpack.tsv'),delimiter='\t') if r['group']=='CTX_'+site and r['match']=='standard']
    n=len(ix[0])
    for unit in [s.cat[:,0],s.lit]:
        for u in np.unique(unit[ix[0]]):
            total=w[0][unit[ix[0]]==u].sum()
            for j,q in zip(ix,w):q[unit[j]==u]/=total
    data=np.array([np.average(s.cols[j],axis=0,weights=q) for j,q in zip(ix,w)])
    for den,ref in [('','unit'),('/SV','sv'),('/Gad','gad')]:
        a=data[:,s.ks.index('Slc32a1')]/(data[:,s.ks.index(ref)] if ref!='unit' else 1)
        p=next(r for r in prior if r['metric']=='Slc32a1'+den)
        out=[site,ref,n,len(set(s.cat[ix[0],0])),len(set(s.lit[ix[0]])),*fold(a),float(p['non_target']),float(p['safe_target'])]
        assert np.allclose(out[-4:-2],out[-2:],atol=1e-6) and n==int(p['n']),out
        rows.append(out)
save('lineage.tsv','site ref n mice litters non safe ref_non ref_safe',rows)
