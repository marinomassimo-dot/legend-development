"""Exploratory post hoc checks. No independent units within pools."""
from pathlib import Path
import numpy as np,sys,gzip,csv,hashlib
from collections import defaultdict
out=Path(__file__).parent
gs='Prkce Nfe2l2 Keap1 Mafg Gss Gclc Gclm Gsr Txnrd1'.split()
panels={'exc':'Slc17a7 Camk2a Satb2','inh':'Gad1 Gad2 Slc32a1','astro':'Aqp4 Aldh1l1 Slc1a2','alt':'Gja1 Slc1a3 Glul Sox9','other':'Olig2 Sox10','state':'Dcx Sox11 Calb1 Prox1 Wfs1 Grik4'}
arms=[]
for arm in ['ctrl','ko']:
 root=Path(sys.argv[1])/'geo/GSE158684'
 def f(n):return gzip.open(root/('GSE158684_'+arm+'_filtered_'+n+'.gz'),'rt')
 with f('features.tsv') as h:gn=[s.split('\t')[1] for s in h]
 with f('matrix.mtx') as h:
  n=int(next(l for l in h if not l.startswith('%')).split()[1])
  M=np.fromstring(h.read(),dtype=np.int64,sep=' ').reshape(-1,3)
 dep=np.bincount(M[:,1]-1,weights=M[:,2],minlength=n)
 want=set(gs+' '.join(panels.values()).split())
 assert all(gn.count(g)==1 for g in want)
 sel=M[np.isin(M[:,0],[gn.index(g)+1 for g in want])]
 m={}
 for g in want:
  a=sel[sel[:,0]==gn.index(g)+1]
  m[g]=np.bincount(a[:,1]-1,weights=a[:,2],minlength=n)
 hit={k:sum((m[g]>0).astype(int) for g in v.split()) for k,v in panels.items()}
 arms.append((dep,m,hit))
rows=[]
def compare(gate,cut,mode):
 pair=[]
 for dep,m,h in arms:
  ok=(dep>=500)&(h[gate]>=cut)&(h['inh']+h['other']==0)
  if gate=='exc':ok&=h['astro']==0
  else:ok&=h['exc']==0
  if mode=='clean':ok&=h['alt']==0
  bins=defaultdict(list)
  for i in np.flatnonzero(ok):
   key=[int(2*np.log2(dep[i]/500))]
   if gate=='exc':
    key+=[(m['Dcx'][i]+m['Sox11'][i])>0]+[m[g][i]>0 for g in panels['state'].split()[2:]]
    if mode=='PKCbin':key+=[int(np.digitize(m['Prkce'][i],[1,4,10,20]))]
    if mode in ('PKCexact','PKCsupport'):key+=[int(m['Prkce'][i])]
    if mode=='KEAP':key+=[m['Keap1'][i]>0]
   bins[tuple(key)].append(i)
  pair.append(bins)
 both=sorted(set(pair[0])&set(pair[1]));wt=np.array([min(len(a[k]) for a in pair) for k in both])
 if not len(both):return
 if mode=='PKCsupport':
  # Same nuclei as exact matching, reweight by original state only.
  merged=[]
  for group in pair:
   new=defaultdict(list)
   for k in both:new[k[:-1]].extend(group[k])
   merged.append(new)
  pair=merged
  both=sorted(set(pair[0])&set(pair[1]))
  wt=np.array([min(len(a[k]) for a in pair) for k in both])
 for g in gs:
  values=[];cts=[];ns=[];detect=[]
  for group,(d,m,h) in zip(pair,arms):
   ids=np.concatenate([group[k] for k in both])
   w=np.concatenate([np.repeat(z/len(group[k]),len(group[k])) for z,k in zip(wt,both)])
   ns.append(len(ids));cts.append(int(m[g][ids].sum()))
   values.append((m[g][ids]@w)/(d[ids]@w)*1e6)
   detect.append(((m[g][ids]>0)@w)/w.sum())
  def ratio(v):return round(v[1]/v[0],4) if min(v)>0 else None
  rows.append([gate,cut,mode,g,*ns,len(wt),int(wt.sum()),*cts,*np.round(values,4),ratio(values),ratio(detect),min(cts)<10])
for cut in [1,2]:
 for mode in ['state','PKCbin','PKCexact','PKCsupport','KEAP','clean']:compare('exc',cut,mode)
 for gate in ['astro','alt']:compare(gate,cut,'depth')
with open(out/'conditional.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('gate markers match gene ctrl_n ko_n strata weight ctrl_UMI ko_UMI ctrl_CPM ko_CPM ratio detect_ratio sparse'.split());w.writerows(rows)
