"""Exploratory post hoc checks. No independent units within pools."""
from pathlib import Path
import numpy as np,sys,gzip,csv,hashlib
from collections import defaultdict
out=Path(__file__).parent
gs='Slc15a2 Slc1a4 Slc1a5 Slc7a11 Slc1a1 Abcc1 Gclc Gss Ggt1 Ggt5 Anpep Gsr Nfe2l2'.split()
gs+='Gclm Slc25a39 Slc25a40 Afg3l2 Slc25a3 Slc25a11 Cs Mdh2 Hspd1 Vdac1 Tomm40 Gpx1 Gpx4 Prdx1 Prdx2 Prdx3 Prdx6 Txnrd1 Txnrd2 Txn Txn2 Glrx G6pdx Pgd Idh1 Me1 Nqo1 Srxn1 Hmox1 Ggt7 Dpep1 Ggct Chac1 Chac2 Oplah Slc1a2 Slc1a3 Slc6a9 Slc7a5 Prkce Ggt6 Ggtlc1 Ggtlc2 Ggtlc3 Slc3a2 Gsto1 Gstm1 Gstm2 Gstm3 Gstm5 Gsta4 Gsta1 Glul Gls Gls2 Slc38a3 Mgst1 Selenop Eefsec Secisbp2 Sephs2 Scly Slc38a5 Slc38a1 Slc38a2 Slc38a7 Slc38a8 Slc38a10 Slc1a6 Slc1a7 Slc17a7 Slc17a6 Gad1 Gad2 Slc32a1'.split()
hashes=[]
panels={'exc':'Slc17a7 Camk2a Satb2','inh':'Gad1 Gad2 Slc32a1','astro':'Aqp4 Aldh1l1 Slc1a2','alt':'Gja1 Slc1a3 Glul Sox9','other':'Olig2 Sox10','state':'Dcx Sox11 Calb1 Prox1 Wfs1 Grik4'}
panels.update(vascular='Cldn5 Flt1 Kdr Pecam1 Esam Slco1a4 Rgs5 Pdgfrb',mural='Abcc9 Kcnj8 Acta2',immune='C1qa Cx3cr1 Tyrobp',extra='Aldoc S100b Itpr2 Gpc5',reactive='Gfap Vim Serpina3n C3 Lcn2',plexus='Ttr Aqp1 Foxj1 Kl')
arms=[]
for arm in ['ctrl','ko']:
 root=Path(sys.argv[1])/'geo/GSE158684'
 def f(n):
  path=root/('GSE158684_'+arm+'_filtered_'+n+'.gz')
  hashes.append([path.name,hashlib.sha256(path.read_bytes()).hexdigest()])
  return gzip.open(path,'rt')
 with f('features.tsv') as h:gn=[s.split('\t')[1] for s in h]
 with f('matrix.mtx') as h:
  n=int(next(l for l in h if not l.startswith('%')).split()[1])
  M=np.fromstring(h.read(),dtype=np.int64,sep=' ').reshape(-1,3)
 dep=np.bincount(M[:,1]-1,weights=M[:,2],minlength=n)
 print(arm,"unavailable",[(g,gn.count(g)) for g in gs if gn.count(g)!=1],flush=True)
 gs=[g for g in gs if gn.count(g)==1]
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


def include_mural():
    for _,_,h in arms:
        h['vascular']=h['vascular']+h['mural']
