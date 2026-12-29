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
genes='Atp1a2 Atp1a1 Atp1b1 Atp1b2 Slc1a2 Slc1a3 Kcnj10 Kcnj16 Slc38a3 Slc38a5 Glul Slc4a4 Slc4a7 Slc4a8 Slc9a1 Slc12a2 Car2 Slc16a1 Slc16a3 Ckb'.split()
assert not set(genes)&set(sum(f.st.stages(F).values(),[]))
f.st.test=sorted(set(genes+f.st.test))
arms=f.st.prepare(F)
with (P/'pools.tsv').open('w') as stream,(P/'presence.tsv').open('w') as co:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 u=csv.writer(co,delimiter='\t',lineterminator='\n')
 w.writerow('gate group control loss effective_C effective_L umi_C umi_L rate_C rate_L ratio unweighted omit_min omit_max'.split())
 u.writerow('gate condition n A2 E2 SN3 NBC A2_E2 A2_E2_SN3 A2_E2_NBC all_four'.split())
 for policy in ['full','clean','wide','basic','noTtr','ex','vascular','oligo']:
    if policy in ('vascular','oligo'):
        def select(d,m,h):
            n=d-m['Ttr']
            s=(n>=500)&(h['vas' if policy=='vascular' else 'ol']>=2)&(h['line']<=1)&(h['p']==0)
            return s,np.log2(np.maximum(1,n))[:,None]
        sets=[select(*a) for a in arms]
    else:sets=[f.gate(*a,'ex' if policy=='ex' else 'astro','full' if policy=='ex' else policy) for a in arms]
    n=[int(i.sum()) for i,_ in sets]
    if min(n)<3:continue
    y=np.repeat([0,1],n)
    wt,imb=f.overlap(np.concatenate([x[i] for i,x in sets]),y)
    ess=1/(wt**2).sum(axis=1)
    def get(g):
        return np.concatenate([((d-m['Ttr']) if g=='depth' else m[g])[i] for (d,m,h),(i,x) in zip(arms,sets)])
    depth=get('depth')
    def ratio(uv):return uv[1]/uv[0] if uv[0] else np.nan
    def totals(z):return np.array([z[y==i].sum() for i in [0,1]])
    g,b,t,o=[get(k)>0 for k in ('Atp1a2','Slc1a2','Slc38a3','Slc4a4')]
    for j in (0,1):u.writerow([policy,['control','loss'][j],n[j],*[int(totals(z)[j]) for z in [g,b,t,o,g&b,g&b&t,g&b&o,g&b&o&t]]])
    for tag in genes+'Atp1a2/Atp1a1 Atp1a2/Slc1a2 Atp1a2/Slc1a3 Atp1a2/Glul Atp1a2/Kcnj10 Atp1a2/Slc4a4 Atp1a2/Atp1b2 Atp1a2/Slc38a3 Atp1a1/Slc1a2 Slc4a4/Slc9a1'.split():
        z=get(tag.split('/')[0])
        den=depth if '/' not in tag else get(tag.split('/')[1])
        numer=wt@z;div=wt@den
        if not min(div)>0:continue
        rate=numer/div
        alt=[]
        for j in (0,1):
            ix=(y==j)&(div[j]-wt[j]*den>1e-10)
            r=(numer[j]-wt[j,ix]*z[ix])/(div[j]-wt[j,ix]*den[ix])
            if j:alt.extend(r/rate[0] if rate[0] else [])
            else:alt.extend(rate[1]/r[r>1e-10])
        w.writerow([policy,tag,*n,*np.round(ess,2),*totals(z),*np.round(rate*(1e6 if '/' not in tag else 1),4),*np.round([ratio(rate),ratio(totals(z)/totals(den)),min(alt,default=np.nan),max(alt,default=np.nan)],5)])
