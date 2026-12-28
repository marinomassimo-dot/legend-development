# Post hoc stress test. Reuse identical weights, do not interpret a positive nuclear tag as enzyme expression.
from nuclear import pools, index, np, save
rows=[]
for mode in ('exc','clean','precise'):
 z=[p[2][mode] for p in pools]
 ids=sorted(set(z[0])&set(z[1]))
 def calc(skip=None):
  ans=[]
  for (dep,mat,_),bins in zip(pools,z):
   w=np.zeros(len(dep))
   for t in ids:
    if skip!=t:w[bins[t]]=min(len(b[t]) for b in z)/len(bins[t])
   def vec(g):
    v=mat[mat[:,0]==index[g]]
    return np.bincount(v[:,1],weights=v[:,2],minlength=len(w))
   v=vec('Gss');s=vec('Slc1a1')
   joint=(v>0)&(s>0)
   ans.append([(joint&(w>0)).sum(),w@joint/w.sum(),w@joint/(w@(s>0)),w@v/(w@s),w@v/(w@dep),w@s/(w@dep)])
  return np.array(ans)
 # Cache gene read vectors for the omission check
 vals=calc()
 def perstratum(dep,mat,bins):
  def vec(g):
   v=mat[mat[:,0]==index[g]]
   return np.bincount(v[:,1],weights=v[:,2],minlength=len(dep))
  a,b=vec('Gss'),vec('Slc1a1')
  return np.array([[min(len(c[t]) for c in z)*d[bins[t]].mean() for d in (a,b,dep)] for t in ids])
 u,v=[perstratum(d,m,b) for (d,m,_),b in zip(pools,z)]
 def contrasts(ar):
  a,b,d=(ar.sum(0)-ar).T
  return np.array([a/b,a/d,b/d])
 loo=contrasts(v)/contrasts(u)
 for i,label in enumerate(['raw_double','double_rate','Gss_given_Slc1a1','Gss_to_Slc1a1','Gss_depth','Slc1a1_depth']):
  a,b=vals[:,i]
  rows.append([mode,label,a,b,b/a if i and a else None,*([loo[i-3].min(),loo[i-3].max()] if i>=3 else ['NA','NA'])])
save('conditional','gate readout ctrl KO fold omit_one_stratum_min omit_one_stratum_max',rows)
# Conditional independence under random pairing within each existing state/depth stratum.
rows=[]
for mode in ('exc','clean','precise'):
 z=[p[2][mode] for p in pools]
 ids=sorted(set(z[0])&set(z[1]))
 for arm,(_,mat,_),bins in zip(('C','K'),pools,z):
  a,b=[set(mat[mat[:,0]==index[g],1]) for g in ('Gss','Slc1a1')]
  obs=exp=mass=0
  for t in ids:
   w=min(len(c[t]) for c in z);s=set(bins[t])
   obs+=w*len(s&a&b)/len(s)
   exp+=w*len(s&a)*len(s&b)/(len(s)**2)
   mass+=w
  rows.append([mode,arm,mass,100*obs/mass,100*exp/mass,100*(obs-exp)/mass])
save('joint','gate arm mass observed_percent stratum_product_percent excess_pp',rows)
