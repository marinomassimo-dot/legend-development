"""Descriptive public WWOX reanalysis. Python 3 + NumPy. Argument = inputs/ folder."""
import sys,gzip,hashlib,csv,re
from pathlib import Path
import numpy as np
out=Path(__file__).resolve().parent
cache=Path(sys.argv[1])
def save(name,header,rows):
 with open(out/(name+'.tsv'),'w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(header.split()); w.writerows(rows)
paths=[]
def op(p):
 paths.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()])
 return gzip.open(p,'rt')
targets='Prkce Nfe2l2 Keap1 Mafg Nqo1 Hmox1 Srxn1 Txnrd1 Gclm Slc7a11 Mafk Maff Bach1 Sqstm1 Nfe2l1 Prkcd Prkca Prkcb Prkcg Prkci Prkcz Atf4 Gpx4 Gstm1 Gsta4 Abcc1 Slc1a1 Ggt1 Ggt5 Gss Gclc Gsr Gpx1 Rfk Flad1 Slc52a2 G6pdx Pgd Idh1 Me1 Nnt Idh2 Wwox'.split()
markers=['Slc17a7 Camk2a Satb2','Gad1 Gad2 Slc32a1','Aqp4 Aldh1l1 Slc1a2']
labels=['exc','inh','astro']; pools={}
for arm in ['ctrl','ko']:
 folder=cache/'geo/GSE158684'; pref='GSE158684_'+arm+'_filtered_'
 with op(folder/(pref+'features.tsv.gz')) as f:gn=[s.split('\t')[1] for s in f]
 with op(folder/(pref+'matrix.mtx.gz')) as f:
  n=int(next(l for l in f if not l.startswith('%')).split()[1])
  M=np.fromstring(f.read(),dtype=np.int64,sep=' ').reshape(-1,3)
 dep=np.bincount(M[:,1]-1,weights=M[:,2],minlength=n)
 want=set(targets+' '.join(markers).split()+'Dcx Sox11 Calb1 Prox1 Wfs1 Grik4 Olig2 Sox10'.split())
 sel=M[np.isin(M[:,0],[i+1 for i,g in enumerate(gn) if g in want])]
 gene={}
 for i,g in enumerate(gn,1):
  if g in want:
   a=sel[sel[:,0]==i];gene[g]=gene.get(g,0)+np.bincount(a[:,1]-1,weights=a[:,2],minlength=n)
 hits=np.stack([sum((gene[x]>0).astype(int) for x in group.split()) for group in markers])
 neg=(gene['Olig2']+gene['Sox10']==0)
 for j,label in enumerate(labels):
  for threshold in (1,2):
   good=(dep>=500)&(hits[j]>=threshold)&(hits.sum(axis=0)==hits[j])&neg
   pools[arm,label,threshold]=(dep[good],{g:v[good] for g,v in gene.items()})
rows=[]
for label in labels:
 for threshold in (1,2):
  p=[pools[a,label,threshold] for a in ('ctrl','ko')]
  bands=[np.floor(np.log2(dep/500)*2) for dep,g in p]
  common=set(bands[0])&set(bands[1])
  weights={b:min(sum(ar==b) for ar in bands) for b in common}
  for ar,((dep,g),band) in enumerate(zip(p,bands)):
   w=np.array([weights.get(b,0)/sum(band==b) for b in band])
   for x in targets:
    if x not in g:continue
    v=g[x]
    rows.append([label,threshold,['control','KO'][ar],len(dep),int(dep.sum()),x,int(v.sum()),int(sum(v>0)),1e6*v.sum()/dep.sum(),sum(weights.values()),1e6*(w @ v)/(w @ dep)])
save('nuclei','class min_markers group nuclei depth gene geneUMI detected CPM common_weight balanced_CPM',rows)

save('nucleus_inputs','filename SHA256',paths)
out_rows=[]
for label in labels:
 for threshold in (1,2):
  d={(r[2],r[5]):r for r in rows if r[0:2]==[label,threshold]}
  for j in (8,10):
   def fc(g):
    a,b=[d[t,g][j] for t in ('control','KO')]
    return b/a if a and b else np.nan
   def module(gs):return np.prod([fc(g) for g in gs])**(1/len(gs))
   vals=[fc(x) for x in ('Gsr','Gpx1','Gss')]+[module(['Slc52a2','Rfk','Flad1']),module(['G6pdx','Pgd'])]
   out_rows.append([label,threshold,'raw' if j==8 else 'matched',d['control','Gsr'][3],d['KO','Gsr'][3],d['KO','Gsr'][9],*np.round(vals+[vals[3]/vals[0],vals[4]/vals[0]],3)])
save('nucleus_ratios','class markers method nControl nKO weight Gsr Gpx1 Gss B2 PPP B2_over_Gsr PPP_over_Gsr',out_rows)

# Cell state and subtype matching is a sensitivity check on the excitatory gate.
checks=[]
for threshold in (1,2):
 arms=[pools[a,'exc',threshold] for a in ('ctrl','ko')]
 for how in ('depth','immaturity','subfields','both'):
  groups=[]
  for dep,g in arms:
   keys=[np.floor(np.log2(dep/500)*2).astype(int)]
   if how in ('immaturity','both'):keys.append((g['Dcx']+g['Sox11'])>0)
   if how in ('subfields','both'):keys.extend(g[m]>0 for m in ['Calb1','Prox1','Wfs1','Grik4'])
   d={}
   for i,key in enumerate(zip(*keys)):d.setdefault(key,[]).append(i)
   groups.append(d)
  common=sorted(set(groups[0])&set(groups[1]))
  w=np.array([min(len(a[k]) for a in groups) for k in common])
  if how=='both':
   t=[]
   for arm,d in zip(['ctrl','ko'],groups):
    keep=np.concatenate([np.array(d[k]) for k in common])
    dep,g=pools[arm,'exc',threshold]
    t.append([threshold,arm,len(keep),*[int(g[x][keep].sum()) for x in targets]])
   if threshold==1: raw=[]
   raw.extend(t)
  def estimate(gene,stat):
   def row(arm,d):
    dep,g=arm
    v=g[gene] if stat=='UMI' else (g[gene]>0)
    z=dep if stat=='UMI' else np.ones(len(dep))
    return np.array([[v[d[k]].mean(),z[d[k]].mean()] for k in common])
   a,b=[row(arm,d) for arm,d in zip(arms,groups)]
   def ratio(u):
    v=u @ np.stack([a,b])
    return (v[1,0]/v[1,1])/(v[0,0]/v[0,1]) if v[0,0]>0 else np.nan
   omits=[ratio(w*(np.arange(len(w))!=i)) for i in range(len(w))]
   checks.append([threshold,how,gene,stat,len(w),int(w.sum()),*np.round([ratio(w),min(omits),max(omits)],4)])
  for gene in targets:
   for stat in ['UMI','detected']:estimate(gene,stat)
save('state_check','min_markers match gene metric strata weight KO_over_control omit_stratum_min omit_stratum_max',checks)

save('common_counts','min_markers arm nuclei '+' '.join(targets),raw)
