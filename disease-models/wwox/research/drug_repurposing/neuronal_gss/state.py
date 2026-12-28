"""Sensitivity to maturation balance and energy-related RNA. Import recomputes pools and original matched analysis."""
from nuclear import np, pools, index, save, defaultdict
panel={
 'early':'Dcx Sox11 Neurod1 Sox4 Stmn2 Tubb2b',
 'late':'Grin2a Camk2b Syt1 Slc12a5 Dlg4 Gria2',
 'gly':'Slc2a3 Hk1 Pfkp Gapdh Pgk1 Eno2 Pkm',
 'ox':'Ndufs1 Ndufv1 Sdha Uqcrc2 Cox4i1 Atp5a1 Atp5b',
 'buffer':'Ckb Ckmt1 Slc6a8',
 'use':'Atp1a3 Atp2b2 Atp2b3 Atp2a2'
}
# Mouse ATP synthase naming differs across releases.
for old,new in [('Atp5a1','Atp5f1a'),('Atp5b','Atp5f1b')]:
 if old not in index:panel['ox']=panel['ox'].replace(old,new)
genes=set(' '.join(panel.values()).split()+['Gss'])
assert not genes-index.keys(),genes-index.keys()
arms=[]
for depth,mat,groups in pools:
 sub=mat[np.isin(mat[:,0],[index[g] for g in genes])]
 x={g:np.bincount(sub[:,1],weights=sub[:,2]*(sub[:,0]==index[g]),minlength=len(depth)) for g in genes}
 n={k:sum((x[g]>0)*1 for g in s.split()) for k,s in panel.items()}
 expr={k:sum(x[g] for g in s.split()) for k,s in panel.items()}
 bins=groups['exc']
 keys={i:key for key,l in bins.items() for i in l}
 arms.append((depth,x,n,expr,keys))
rows=[];markers=[]
for test in ['depth','original','no_early','early_present','extended','maturity_only','gly','ox','buffer','use','extended_gly','extended_ox']:
 strata=[]
 for depth,x,n,expr,keys in arms:
  by=defaultdict(list)
  for i,key in keys.items():
   if (test=='no_early' and key[1]) or (test=='early_present' and not key[1]):continue
   if test in ['depth','maturity_only']:key=key[:1]
   if test.startswith('extended') or test=='maturity_only':
    key+=(min(2,n['early'][i]),n['late'][i]//2)
   m=test.split('_')[-1]
   if m in ['gly','ox','buffer','use']:key+=(n[m][i],)
   by[key].append(i)
  strata.append(by)
 common=sorted(set(strata[0])&set(strata[1]))
 ans=[]
 for arm,((depth,x,n,expr,_),by) in enumerate(zip(arms,strata)):
  w=np.zeros(len(depth))
  for key in common:w[by[key]]=min(len(a[key]) for a in strata)/len(by[key])
  s=x['Gss']
  ans.append([(w>0).sum(),s[w>0].sum(),1e6*(w@s)/(w@depth),w@(s>0)/sum(w)])
  for k,v in expr.items():
   markers.append([test,arm,k,w@n[k]/sum(w),1e6*(w@v)/(w@depth)])
  for k,v in sorted(x.items()):
   markers.append([test,arm,k,w@(v>0)/sum(w),1e6*(w@v)/(w@depth)])
 a,b=ans
 rows.append([test,len(common),round(w.sum()),*a,*b,b[2]/a[2] if a[2] else None,b[3]/a[3] if a[3] else None])
save('maturity','match strata mass nC rawC cpmC detC nK rawK cpmK detK fold detection_fold',rows)
save('panel','match arm_loss item mean_detected_genes total_cpm',markers)

# Post hoc. Randomly relabel *within* genotype and original depth/state strata.
# Equivalently shuffle the new weights. This leaves the number of retained
# nuclei and weight distribution per stratum unchanged. No biological p-values.
rng=np.random.default_rng(20261228)
res=[]
for name in ['extended','gly','ox','buffer','use']:
 def split(a,i):
  n=a[2]
  return (min(2,n['early'][i]),n['late'][i]//2) if name=='extended' else (n[name][i],)
 refined=[]
 for a in arms:
  by=defaultdict(list)
  for i,key in a[-1].items():by[key+split(a,i)].append(i)
  refined.append(by)
 common=set(refined[0])&set(refined[1])
 groups=[]
 for d in range(2):
  weights=defaultdict(float)
  for k in common:
   for i in refined[d][k]:weights[i]=min(len(s[k]) for s in refined)/len(refined[d][k])
  keys=arms[d][-1];bins=defaultdict(list)
  for i,key in keys.items():bins[key].append(i)
  groups.append((bins,weights))
 vals=[]
 for d,(bins,weights) in enumerate(groups):
  dep,genes=arms[d][:2]
  perm=np.zeros((2001,2));base=np.zeros(2)
  for k in sorted(bins):
   if k not in groups[1-d][0]:continue
   ids=bins[k];w=np.array([weights[i] for i in ids])
   read=np.array([genes['Gss'][ids],dep[ids]]).T
   if w.sum():
    kept=read[w>0];other=sum(groups[1-d][1][i]>0 for i in groups[1-d][0][k])
    base+=kept.mean(0)*min(len(kept),other)
   mat=np.tile(w,(2001,1))
   rng.permuted(mat[1:],axis=1,out=mat[1:])
   perm+=mat@read
  vals.append(np.r_[base[0]/base[1],perm[:,0]/perm[:,1]])
 v=vals[1]/vals[0];q=v[2:];q=q[np.isfinite(q)]
 res.append([name,*v[:2],len(q),*np.quantile(q,[.025,.5,.975]),sum(q>=v[1])])
save('shuffle','panel original_balance_restricted refined usable low median high at_least_observed',res)
