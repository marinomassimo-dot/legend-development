from pathlib import Path
import numpy as np,csv,gzip,itertools
out=Path(__file__).parent
rows=csv.reader(gzip.open('files/deepening_downloads/gse215425/GSE215425_processed_data.csv.gz','rt'),delimiter='\t')
L=next(rows)[2:]; vals={};total=0
for r in rows:
 v=np.array(r[2:],float);total+=v
 if r[1]: vals[r[1]]=vals.get(r[1],0)+v
M=np.array(list(vals.values()))/total*1e6
res=[]
for region in ['HPC','CTX','PFC']:
 use=[i for i,l in enumerate(L) if l.startswith(region+'_')]
 x=M[:,use];labs=[L[i] for i in use];ctr=np.array(['WT' in l for l in labs])
 female=np.array([l.split('_')[2][0]=='F' for l in labs])
 z=np.log2(x+1);w=z[x.min(1)>=1];center=np.median(w-w.mean(1,keepdims=True),axis=0)
 def diff(a):
  def sex(s):return a[:,s&~ctr].mean(1)-a[:,s&ctr].mean(1)
  return .5*(sex(female)+sex(~female))
 for g in 'Slc1a1 Gss Gclc Gclm Gsr Abcc1 Ggt1 Ggt5 Ggt7 Anpep Dpep1 Slc7a11 Slc1a2 Slc1a3 Slc15a2 Arl6ip5 Rab11a Rab11b Rtn2 Nfe2l2 Snap25 Syp Rbfox3 Map2 Tubb3 Cldn5 Flt1 Kdr Pecam1 Esam Rgs5 Pdgfrb Abcc9 Kcnj8 Acta2 Gja1 Aldh1l1 Aqp4 Slc1a4'.split():
  if g not in vals: continue
  j=list(vals).index(g)
  c=x[:,ctr].mean(1)
  matched=(c>=.8*c[j])&(c<=1.2*c[j])&(np.arange(len(c))!=j)
  shifts=diff(z); peers=shifts[matched]
  ref=np.median(z[matched],axis=0)
  adj=diff(z-ref)
  res.append([region,g,np.sum(ctr),np.sum(~ctr),shifts[j],diff(z-center)[j],len(peers),sum(peers<=shifts[j]),adj[j]])
with open(out/'adult_checks.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('region gene nWT nP47T raw centered peers lower_equal matched_delta'.split());w.writerows(res)
