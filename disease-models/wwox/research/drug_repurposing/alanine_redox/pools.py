"""Public GSE158684. Reuse matching from astro_carbon with a held-out module."""
from pathlib import Path
import numpy as np,sys,csv,hashlib
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'astro_carbon'))
import feedback as f
F=Path(sys.argv[1])
for row in csv.DictReader(open(P.parent/'astro_carbon/inputs.tsv'),delimiter='\t'):
    if row['file'].startswith('GSE158684'):
        assert hashlib.sha256((F/'geo/GSE158684'/row['file']).read_bytes()).hexdigest()==row['sha256']
ci='Ndufs1 Ndufs2 Ndufs3 Ndufs7 Ndufs8 Ndufv1 Ndufv2'.split()
ref='Cs Mdh2 Aco2 Pdha1 Idh3a'.split()
genes=ci+ref+' Glud1 Gpt2 Mpc1 Mpc2 Ogdh Glul Slc25a51 Nadk2 Idh2 Got2'.split()
assert not set(genes)&set(sum(f.st.stages(F).values(),[]))
f.st.test=sorted(set(genes+f.st.test))
arms=f.st.prepare(F)
with (P/'pools.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('gate group control loss effective_C effective_L umi_C umi_L rate_C rate_L ratio matrix_ratio unweighted'.split())
 for policy in ['full','clean','wide','basic','noTtr']:
    sets=[f.gate(*a,'astro',policy) for a in arms]
    n=[int(i.sum()) for i,_ in sets]
    y=np.repeat([0,1],n)
    wt,imb=f.overlap(np.concatenate([x[i] for i,x in sets]),y)
    ess=1/(wt**2).sum(axis=1)
    def get(g):
        return np.concatenate([((d-m['Ttr']) if g=='depth' else m[g])[i] for (d,m,h),(i,x) in zip(arms,sets)])
    depth=get('depth')
    mat=sum(get(g) for g in ref)
    def ratio(uv):return uv[1]/uv[0] if uv[0] else np.nan
    def totals(z):return np.array([z[y==i].sum() for i in [0,1]])
    for tag in genes+['CI']+['CI-minus-'+g for g in ci]:
        z=get(tag) if tag in genes else sum(get(g) for g in ci if tag!='CI-minus-'+g)
        rate=1e6*(wt@z)/(wt@depth)
        w.writerow([policy,tag,*n,*np.round(ess,2),*totals(z),*np.round(rate,4),*np.round([ratio(rate),ratio((wt@z)/(wt@mat)),ratio(totals(z)/totals(depth))],5)])
