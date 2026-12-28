"""Exploratory post hoc checks. No independent units within pools."""
from pathlib import Path
import numpy as np,sys,gzip,csv,hashlib
from collections import defaultdict
out=Path(__file__).parent
gs='Slc15a2 Slc1a4 Slc1a5 Slc7a11 Slc1a1 Abcc1 Gclc Gss Ggt1 Ggt5 Anpep Gsr Nfe2l2'.split()
panels={'exc':'Slc17a7 Camk2a Satb2','inh':'Gad1 Gad2 Slc32a1','astro':'Aqp4 Aldh1l1 Slc1a2','alt':'Gja1 Slc1a3 Glul Sox9','other':'Olig2 Sox10','state':'Dcx Sox11 Calb1 Prox1 Wfs1 Grik4'}
panels.update(vascular='Cldn5 Flt1 Kdr Pecam1 Esam Slco1a4 Rgs5 Pdgfrb',immune='C1qa Cx3cr1 Tyrobp',extra='Aldoc S100b Itpr2 Gpc5',reactive='Gfap Vim Serpina3n C3 Lcn2',plexus='Ttr Aqp1 Foxj1 Kl')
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
 assert all(gn.count(g)==1 for g in want),[g for g in want if gn.count(g)!=1]
 sel=M[np.isin(M[:,0],[gn.index(g)+1 for g in want])]
 m={}
 for g in want:
  a=sel[sel[:,0]==gn.index(g)+1]
  m[g]=np.bincount(a[:,1]-1,weights=a[:,2],minlength=n)
 hit={k:sum((m[g]>0).astype(int) for g in v.split()) for k,v in panels.items()}
 arms.append((dep,m,hit))
def ratio(a,b):
 return round(b/a,5) if a>0 else None

def save(name,heads,rows):
 with open(out/(name+'.tsv'),'w') as f:
  c=csv.writer(f,delimiter='\t',lineterminator='\n')
  c.writerow(heads.split())
  c.writerows(rows)

def groups(mode,d,m,h):
 count=h['alt']+h['astro']+h['extra']
 clean=(h['vascular']+h['immune']==0)&(h['plexus']<2)
 if mode=='zero':clean&=h['plexus']==0
 eligible=(d>=500)&(h['inh']+h['other']+h['exc']==0)
 if mode in ('astro','alt'):
  eligible&=h[mode]>=2
 else:
  eligible&=clean&(count>=3)
  if mode=='rest':eligible&=h['reactive']==0
  if mode=='both':eligible&=(h['astro']>=1)&(h['alt']>=1)
 bins=defaultdict(list)
 for i in np.flatnonzero(eligible):
  k=[int(2*np.log2(d[i]/500))]
  if mode in ['state','rest','both','full','ttr','ttrDepth']:
   k.extend([int(h['reactive'][i]>0),int(count[i]>=5)])
  if mode=='full':k.extend([int(m[g][i]>0) for g in ['Aqp4','Slc1a2','Glul']])
  if mode in ('ttr','ttrDepth'):k.append(int(m['Ttr'][i]>0))
  if mode=='ttrDepth':k=k[:1]+k[-1:]
  bins[tuple(k)].append(i)
 return bins

purity=[]
for arm,(d,m,h) in enumerate(arms):
 base=(d>=500)&(h['vascular']+h['immune']+h['inh']+h['other']+h['exc']==0)&(h['astro']+h['alt']+h['extra']>=3)
 for name,ok in [('astro3',base),('exc2',(d>=500)&(h['exc']>=2)),('all',d>=500)]:
  for g in panels['plexus'].split()+['Slc15a2']:
   purity.append([('control','KO')[arm],name,g,int(ok.sum()),int((ok&(m[g]>0)).sum()),int(m[g][ok].sum()),int((ok&(h['plexus']>=2)).sum())])
save('purity','pool selection gene n detected umi plexus_multi',purity)
rows=[];joint=[]
for mode in ['astro','alt','zero','clean','state','rest','both','full','ttr','ttrDepth']:
 pair=[groups(mode,*a) for a in arms]
 common=sorted(set(pair[0])&set(pair[1]))
 sizes=[min(len(z[k]) for z in pair) for k in common]
 weights=np.array(sizes)/sum(sizes)
 stats=[]
 for arm,(bins,(d,m,h)) in enumerate(zip(pair,arms)):
  sel=np.concatenate([bins[k] for k in common])
  w=np.concatenate([np.repeat(z/len(bins[k]),len(bins[k])) for z,k in zip(weights,common)])
  metrics={}
  for g in gs:
   v=m[g][sel]
   metrics[g]=(int(v.sum()),1e6*(w@v)/(w@d[sel]),w@(v>0),int((v>0).sum()))
  stats.append((len(sel),metrics))
  for g in ['Slc7a11','Gclc','Gss','Abcc1','Slc1a4']:
   obs=[];expect=[];raw=0
   for k in common:
    idx=bins[k]
    x=m['Slc15a2'][idx]>0;y=m[g][idx]>0
    obs.append((x&y).mean());expect.append(x.mean()*y.mean());raw+=int((x&y).sum())
   joint.append([mode,('control','KO')[arm],g,len(sel),raw,*np.round(100*np.array([weights@obs,weights@expect,weights@(np.array(obs)-expect)]),4)])
 (n,c),(q,k)=stats
 for g in gs:
  a,b=c[g],k[g]
  rows.append([mode,g,n,q,len(common),sum(sizes),a[0],b[0],a[3],b[3],round(a[1],3),round(b[1],3),ratio(a[1],b[1]),ratio(a[2],b[2]),min(a[0],b[0])<10])
save('matched','gate gene nC nK strata weight umiC umiK positiveC positiveK cpmC cpmK ratio detection_ratio sparse',rows)
save('joint','gate pool partner nuclei raw_joint observed_pct product_within_strata_pct excess_pp',joint)
