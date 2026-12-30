"""Cross-sector sensitivity with identical observed features across references."""
from common import *
from match import Screen
from panels import panels
import sys
a=[k for k in panels['v0'].split() if k!='Atp6v0c'];b=panels['v1'].split()
cells={}
for row in csv.DictReader(open('sector_features.tsv'),delimiter='\t'):
    site=row['gate']
    if row['cutoff']!='2000' or row['match']!=('depth' if site in ('astro','oligo') else 'state'):continue
    k=('pool',site,'control',int(row['ctrl']),int(row['loss']),int(row['support']))
    cells.setdefault(k,{})[row['gene']]=np.array([float(row['ctlCPM']),float(row['lossCPM'])])
s=Screen(Path(sys.argv[1])/'mosaic/routes.npz')
inh=np.load(Path(sys.argv[1])/'mosaic/routes.npz')['inh']
s.sites.update(ex=s.cx&~inh,all=s.cx&inh,hip=~s.cx&inh)
s.cols=np.column_stack([s.c[g] for g in a+b])*1e6/s.dep[:,None]
for site in s.sites:
    s.strata(site,5,site=='PV')
    ids,w=s.matched('Wwox')
    means,n=s.by_litter(ids,w)
    ok=n[0]>0
    q=(means[:,ok]/n[:,ok,None]).mean(1)
    for j,key in enumerate(['non','safe'],1):
        cells['guide',site,key,len(ids[j]),len(ids[0]),sum(w[0])]={g.upper():q[[j,0],i] for i,g in enumerate(a+b)}
rows=[];summary=[]
for info,d in cells.items():
    samples=[]
    for x,y in [('none','none')]+[(i,j) for i in a for j in b]+[('only_a1','only_g2')]:
        u,v=([g for g in group if (g!=h if not h.startswith('only') else g.lower().endswith(h[5:]))] for group,h in [(a,x),(b,y)])
        if x=='only_a1':assert u==['Atp6v0a1'] and v==['Atp6v1g2']
        def ratio(z):return z[1]/z[0] if z[0] else np.nan
        p,t=[ratio(sum(d[g.upper()] for g in group)) for group in (u,v)]
        r=p/t if t>0 else np.nan
        rows.append([*info,x,y,p,t,r])
        samples.append(r)
    k=np.array(samples[1:-1]);q=k[np.isfinite(k)]
    summary.append([*info,samples[0],len(q),(q<1).sum(),q.min(),q.max(),samples[-1]])
head='data site ref n_ref n_loss support '
save('joint.tsv',head+'omit_v0 omit_v1 v0 v1 balance',rows)
save('joint_summary.tsv',head+'base finite below minimum maximum a1_g2',summary)
