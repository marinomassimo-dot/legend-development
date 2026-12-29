"""Aggregate audit of public rat data from PMC8103000, mmc2.csv, mmc3.csv, mmc4.xlsx.
No individual records exported. The two sides are grouped by their common animal code.
Requires numpy and the local sheet/fraction_tables helpers.
"""
from pathlib import Path
import math,itertools,sys,csv,hashlib,io
import numpy as np
from sheet import sheets
from fraction_tables import emit

base=Path(sys.argv[1])
def source(name,sha):
    b=(base/name).read_bytes()
    assert hashlib.sha256(b).hexdigest()==sha
    return b
area=list(csv.reader(io.StringIO(source('mmc2.csv','653be775f2cd5b4a462838b79cf0ad7278f3f806a027ea1dc82781f4a94ba509').decode())))
data=list(csv.reader(io.StringIO(source('mmc3.csv','903826b52546f7e0a7fee5ec6eb108c8a38dbb877c20bb32a098edde920c3c3f').decode())))
book=next(sheets(source('mmc4.xlsx','d6899d631fbe2874ee782fa0f5737a91c290712b444e069d14330c02cdd8b8a9')))[1]
head=data.pop(0)
features=[]
for name in head[3:]:
    name=name.replace('_pos','').replace('_neg','-')
    features.append(name+('-' if name in features else ''))
assert len(set(features))==len(features)==73
y=np.array([r[3:]for r in data],float)
assert y.shape==(96,73) and y.min()>0
tissues={'RET':6,'ON':89,'SC':172}
index={}
for i,(key,treat,tissue,*values) in enumerate(data):
    _,animal,side,org,*g=key.split('_')
    assert tissue==org and treat=='_'.join(g)
    assert area[0][i+1]==f'[Area] {org}_POS_{animal}_{side}'
    index.setdefault((tissue,treat),{}).setdefault(animal,{})[side]=i
    assert area[1][0].startswith('IS_POS_') and area[52][0]=='Tissue_Weight'
units={}
for k,bycode in index.items():
    assert len(bycode)==4 and all(set(pair)=={'L','R'}for pair in bycode.values())
    assert bycode.keys()==index['RET',k[1]].keys()
    units[k]=np.array([[bycode[animal][s] for s in ('L','R')]for animal in sorted(bycode)])
assert len(set().union(*(set(x) for x in index.values())))==16
raw_names={row[0]for row in area[1:]}
print('Absent from area table',set(x.rstrip('-')for x in features)-raw_names)
raw=np.array([r[1:]for r in area[1:53]],float)
valid=raw[-1]>0
assert np.array_equal(np.where(~valid)[0],units['RET','OHT_NAM'][2])
positive=raw[1:-1,valid]/raw[0,valid]/raw[-1,valid]
assert [r[0]for r in area[2:52]]==features[:50]
print('Positive-mode areas recovered at 1e-6 decimal places',np.isclose(positive.T,y[valid,:50],atol=1e-6,rtol=0).sum(),'/',positive.size)
def col(n):
    return (col((n-1)//26) if n>26 else '')+chr(65+(n-1)%26)
pairs=[('NT_CTRL','NT_NAM'),('NT_CTRL','OHT_CTRL'),('NT_NAM','OHT_NAM'),('OHT_CTRL','OHT_NAM'),('NT_CTRL','OHT_NAM')]
target=['NAD','NADH','ATP','ADP','Nicotinamide','GSH','GSSG','Pyruvic acid','Lactic acid','Creatine']
audit=[];selected=[]
for tissue,first in tissues.items():
    for k,(g,h) in enumerate(pairs):
        c=1+k*11
        x1=y[units[tissue,g].ravel()]
        x2=y[units[tissue,h].ravel()]
        m1,m2=x1.mean(0),x2.mean(0)
        t=(m1-m2)/np.sqrt((x1.var(0,ddof=1)+x2.var(0,ddof=1))/8)
        checked=[]
        for row in range(first,first+73):
            loc=col(c)+str(row)
            lab=book[loc]
            j=features.index(lab)
            tr,q,a,b,fc=[float(book[col(c+o)+str(row)])for o in [1,4,5,6,7]]
            hits=np.flatnonzero(np.isclose(m1,a,rtol=1e-5,atol=2e-8)&np.isclose(m2,b,rtol=1e-5,atol=2e-8))
            near=features[hits[0]] if len(hits)==1 else '?'
            if tissue=='SC' and k in [3,4]:
                assert near==features[row-first]
            match=bool(np.isclose(t[j],tr,atol=1e-4,rtol=1e-4))
            signed=bool((fc>0)==(m2[j]>=m1[j]))
            checked.append([match,near==lab,near!='?',signed])
            if lab in target and k in [0,3]:
                selected.append([tissue,h,loc,lab,round(m1[j],8),round(m2[j],8),round(m2[j]/m1[j],5),
                    round(t[j],5),tr,q,round(fc,5),near,int(signed)])
        audit.append([tissue,g,h,col(c),len(checked),*np.sum(checked,axis=0)])
emit('optic_crosswalk','tissue first second column features t_match means_match means_mappable FC_sign_agrees',audit)
emit('optic_review','tissue contrast cell feature ctrl NAM NAM_over_ctrl t_recalc t_report FDR_report FC_report means_map_to FC_sign_agrees',selected)
# Keep matched left/right and matched tissues in the same unit for each permutation.
# Relative response avoids equating the LC-MS response factors of different compounds.
def vector(x):
    return [*x,x[J['NAD']]/x[J['NADH']],x[J['ATP']]/x[J['ADP']],x[J['GSH']]/x[J['GSSG']]]
J={k:j for j,k in enumerate(features)}
cols=features+['NAD_over_NADH','ATP_over_ADP','GSH_over_GSSG']
def adjust(p):
    order=np.argsort(p)
    out=np.ones_like(p)
    out[order]=np.minimum.accumulate((p[order]*len(order)/np.arange(1,len(order)+1))[::-1])[::-1].clip(max=1)
    return out
def compare(name,state,ctrl,nam,raw):
    om=lambda g:(g.sum(0)-g)/(len(g)-1)
    fold=nam.mean(0)/ctrl.mean(0)
    lo=om(nam).min(0)/om(ctrl).max(0)
    hi=om(nam).max(0)/om(ctrl).min(0)
    allunit=np.vstack((ctrl,nam))
    observed=np.abs(nam.mean(0)-ctrl.mean(0))
    permutations=np.array([np.abs(2*allunit[list(ix)].mean(0)-allunit.sum(0)/4)
                           for ix in itertools.combinations(range(8),4)])
    p=(permutations>=observed-1e-12).mean(0)
    q=adjust(p[:73])
    panel=np.median(fold[:73])
    for n in target+cols[73:]:
        j=cols.index(n)
        row=[name,state,n,format(ctrl[:,j].mean(),'.7g'),format(nam[:,j].mean(),'.7g'),round(fold[j],5),
             round(lo[j],5),round(hi[j],5),round(p[j],5),round(q[j],5) if j<73 else 'NA',round(panel,5),round(fold[j]/panel,5)]
        raw.append(row)
    return fold,lo,hi
side_pairs=[(0,1),(0,),(1,)]
def series(t,s,k,ss):
    ids=units[t,s+'_'+k]
    return np.array([vector(x) for x in y[ids[:,list(ss)]].mean(1)])
analysis=[]
sides=[]
interact={}
for ss in side_pairs:
    for s in ('NT','OHT'):
        for name in ['RET','ON','SC','SC/ON','SC/RET']:
            def get(k):
                z=name.split('/')
                u=series(z[0],s,k,ss)
                return u if len(z)==1 else u/series(z[1],s,k,ss)
            a,b=get('CTRL'),get('NAM')
            if len(ss)==2:
                interact[name,s]=compare(name,s,a,b,analysis)
            else:
                for n in target:
                    j=cols.index(n)
                    sides.append([name,s,n,'LR'[ss[0]],round(b[:,j].mean()/a[:,j].mean(),6)])
emit('optic_cluster','contrast pressure feature ctrl NAM FC LOO_min LOO_max perm_two_sided BH73 panel_median relative_to_median',analysis)
emit('optic_sides','contrast pressure feature side FC',sides)
interaction=[]
for name in tissues:
    u,low,high=interact[name,'NT']
    v,l,h=interact[name,'OHT']
    for n in target+cols[73:]:
        j=cols.index(n)
        interaction.append([name,n,*np.round([v[j]/u[j],l[j]/high[j],h[j]/low[j]],5)])
emit('optic_interaction','tissue feature ratio_of_FCs_OHT_over_NT omit_low omit_high',interaction)
# Model-dependent sensitivity. Under independence, homoskedasticity and normality of
# log unit means, each arm contributes 4 codes. 2.178813 is t(.975,12).
logs=[]
for name in tissues:
    for feat in ['NAD','NADH','ATP','ATP_over_ADP','GSH_over_GSSG']:
        j=cols.index(feat)
        a,b,c,d=[series(name,s,k,(0,1))[:,j] for s in ('NT','OHT') for k in ('CTRL','NAM')]
        m=np.log([a,b,c,d])
        delta=m[3].mean()-m[2].mean()-m[1].mean()+m[0].mean()
        se=np.sqrt(m.var(axis=1,ddof=1).mean())
        logs.append([name,feat,*np.round([d.mean()/b.mean(),*np.exp([delta,delta-2.178813*se,delta+2.178813*se])],5)])
emit('optic_model','tissue feature OHT_vs_NT_on_NAM interaction_geometric model_low model_high',logs)

