"""Common-support challenge across drivers. See mosaic.py for the input checks."""
from mosaic import *
endpoints=['Wwox','Gss','Gclc','Gclm','Gsr','Gpx1','Slc25a39','Slc25a40']
features=np.stack([np.ones(len(idx)),x['numRNAUMIs']]+[x[g] for g in endpoints],axis=1)
res=[]
for reg in ['HIP','Isocortex']:
 take=[i for i in np.flatnonzero((x['region_level2']==reg)&(x['cell_type']=='Neuron')) if x['predicted_class'][i].split()[-1]=='Glut']
 for subclass in [True,False]:
  group=defaultdict(lambda:np.zeros((len(arms),features.shape[1])))
  for i in take:
   k=tuple(x[a][i] for a in ('source','bin','predicted_class')+(('predicted_subclass',) if subclass else ()))
   group[k][arms.index(x['arm'][i])]+=features[i]
  for other in ['Gclm','Gclc','Slc1a1']:
   h=defaultdict(lambda:np.zeros((4,features.shape[1])))
   c=0
   for k,v in group.items():
    a=v[[0,arms.index(other),-2,-1]]
    if np.min(a[:,0])<=0:continue
    h[k[0]]+=a*(np.min(a[:2,0])/a[:,[0]])
    c+=1
   if not h:continue
   p=np.stack(list(h.values()));lit=np.array([units[u] for u in h])
   ls=np.unique(lit)
   for label,V in [('mouse',p[:,:,2:]/p[:,:,1,None]),('pooled',p[:,:,2:])]:
    def estimate(mask):
     a=V[mask].sum(axis=0)
     if label=='pooled':a=a/p[mask,:,1].sum(0)[:,None]
     with np.errstate(divide='ignore',invalid='ignore'):
      return np.array([a[0]/a[2],a[1]/a[2],a[0]/a[3],a[1]/a[3],a[0]/a[1]])
    main=estimate(lit!='__no__')
    omit=np.stack([estimate(lit!=l) for l in ls])[:,-1,:] if len(ls)>1 else np.full((1,len(endpoints)),np.nan)
    for j,g in enumerate(endpoints):
     r=[reg,'subclass' if subclass else 'class',other,label,g,c,int(p[:,0,0].sum()),len(h),len(ls),*main[:,j],np.min(omit[:,j]),np.max(omit[:,j])]
     res.append([round(z,5) if isinstance(z,float) and np.isfinite(z) else None if isinstance(z,float) else z for z in r])
save('common_drivers','region match rival scale gene strata weight mice litters W_NT alt_NT W_safe alt_safe W_alt omit_min omit_max',res)
