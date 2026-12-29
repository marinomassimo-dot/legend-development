"""Within-panel changes in Harder et al. S1. Public samples are not independent pens."""
import sys,hashlib
from pathlib import Path
import numpy as np
from sheet import sheets
from fraction_tables import emit

raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='680a2eb37c1cd01aceb7a86a0a115eeceb7e8028cb82f21814333b2f0c5caeed'
d=next(sheets(raw))[1]
u=np.array([[float(d['A'+chr(c)+str(i)]) for c in range(ord('F'),ord('Z')+1)]for i in range(3,89)])
assert u.shape==(86,21)
assert all(d[c+'2']==d['A'+j+'2'] for c,j in zip('LMNOPQRST','FGHIJKLMN'))
assert np.array_equal(np.rint(u[:,:9]),[[float(d[j+str(i)])for j in 'LMNOPQRST'] for i in range(3,89)])
assert np.allclose(u[:,:9].mean(1),[float(d['BA'+str(i)])for i in range(3,89)])
assert np.allclose(u[:,9:].mean(1),[float(d['BB'+str(i)])for i in range(3,89)])
def omit(x):
    return (sum(x)-x)/(len(x)-1)
def rank(x):
    return np.array([np.sum(x<v)+(np.sum(x==v)+1)/2 for v in x])
def rho(x,y):
    return round(np.corrcoef(rank(x),rank(y))[0,1],4)
rows=[]
fold=u[:,9:].mean(1)/u[:,:9].mean(1)
print('Median fold and NAM rank',np.median(fold),np.sum(fold>=fold[59-3]))
for i,row in enumerate(u,3):
    feature=d['AE'+str(i)]
    if feature not in ['Nicotinamide','Glucose','Phosphocreatine','Glutamate','Glutathione reduced','Gamma-glutamylcysteine','Glutamine','AMP','Adenosine','Gamma-aminobutyrat','Coenzyme Q10','Gluconic acid','Hypoxanthine']: continue
    a,b=row[:9],row[9:]
    l,h=omit(a),omit(b)
    rows.append([i,feature,*np.round([a.mean(),b.mean(),b.mean()/a.mean(),h.min()/l.max(),h.max()/l.min()],6),
                 d['BH'+str(i)],rho(a,u[56,:9]),rho(b,u[56,9:]),rho(row,u[56])])
emit('pyruvate_retina','row metabolite D2 D2_PYR FC omit_min omit_max table_FDR NAM_rho_D2 NAM_rho_D2_PYR NAM_rho_pooled',rows)


# Shared samples are duplicated at lower precision across the three contrasts.
def cols(names):
    return np.array([[float(d[c+str(i)]) for c in names] for i in range(3,89)])
ctrl=cols(['B'+x for x in 'XYZ']+['C'+x for x in 'ABCDEFG'])
assert np.array_equal(np.where(ctrl==0,50,np.rint(ctrl)),cols(list("BCDEFGHIJK")))
assert np.argwhere(ctrl==0).tolist()==[[33,4],[69,7]]
assert np.allclose(u[:,9:],cols(['B'+x for x in 'LMNOPQRSTUVW']))
mat=np.column_stack([ctrl,u])
def rel(z):
    return np.array([z[:10].mean(),z[19:].mean()])/z[10:19].mean()
test=[]
for r in rows:
    i=r[0]-3
    others=[j for j in range(len(u)) if j not in {i,56,32}]
    denom=np.median(mat[others]/np.median(mat[others],1)[:,None],axis=0)
    test.append([r[0],r[1],*np.round([*rel(mat[i]),*rel(mat[i]/denom)],6)])
print('Below one relative to untreated D2',sum(fold<1),'of',len(fold))
emit('pyruvate_scale','row name control_over_D2 PYR_over_D2 median_control_over_D2 median_PYR_over_D2',test)
