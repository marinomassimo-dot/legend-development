"""Normal age references. No time extrapolation from forebrain to a WWOX cell."""
from pathlib import Path
import numpy as np,sys,gzip,hashlib,csv,openpyxl,re
from collections import defaultdict
T=Path(sys.argv[1]); F=Path(sys.argv[2])
files=[T/'GSE161398_FPKM_MasterTable_Development.xlsx',T/'GSE272573_all_TPM.csv.gz',F/'geo/E-MTAB-6798_mouse_timecourse/Mouse.RPKM.txt',T/'mouse92.fa.gz']
def store(label,head,rows):
 with open(label+'.tsv','w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head.split());w.writerows(rows)
store('div_age_sources','file sha256',[(p.name,hashlib.file_digest(p.open('rb'),'sha256').hexdigest()) for p in files])
markers='Aqp4 Aldh1l1 Sox9 Gja1 Aldoc S100b Itpr2 Gpc5'.upper().split()
extra='Oplah Slc1a2 Slc1a3 Slc38a3 Slc38a5 Glul Gss Gclc Gclm Gsr Gpx1 Gpx4 Slc7a11 Ggct Chac1 Chac2 Slc25a39 Slc25a40 Wwox'.upper().split()
targets=markers+extra
pairs='OPLAH/GGCT OPLAH/astro GGCT/astro SLC38A3/GLUL SLC38A5/GLUL SLC38A3/astro GLUL/astro CHAC2/astro GPX1/astro GSS/CHAC2 GSS/GGCT GCLM/CHAC2'.split()
def read():
 data=defaultdict(list)
 x=openpyxl.load_workbook(files[0],read_only=True,data_only=True)['Development'].values
 labels=next(x)[3:]
 for row in x:
  g=str(row[0]).upper()
  if g in targets:data[g].append(row[3:])
 yield 'ribotag',labels,data
 with gzip.open(files[1],'rt') as f:
  x=csv.reader(f)
  data=defaultdict(list)
  labels=next(x)[2:-1]
  for row in x:
   if row[-1].upper() in targets:data[row[-1].upper()].append(row[2:-1])
 yield 'magnetic',labels,data
 ids={}
 with gzip.open(files[3],'rt')as f:
  for r in f:
   if not r.startswith('>') or ':CHR_' in r:continue
   t=re.search(r'gene_symbol:(\S+)',r)
   if t and t[1].upper() in targets:ids[re.search(r' gene:(ENSMUSG\d+)',r)[1]]=t[1].upper()
 data=defaultdict(list)
 with files[2].open() as f:
  labs=[s.strip('"') for s in f.readline().split()]
  inds=[i for i,l in enumerate(labs) if l.startswith('Brain.P')]
  labels=[labs[i].split('.')[1]+'_'+labs[i].split('.')[2] for i in inds]
  for r in f:
   k=r.split(' ',1)[0].strip('"')
   if k in ids:
    v=r.split()[1:]
    assert len(v)==len(labs)
    data[ids[k]].append([v[i] for i in inds])
 yield 'forebrain',labels,data
out=[];provenance=[];ages={}
for ds,labs,vs in read():
 for g in targets:provenance.append([ds,g,len(vs[g])])
 for a,b in [('P14','P28'),('P7','P14'),('P14','P21'),('P3','P14')]:
  A,B=[[i for i,l in enumerate(labs) if re.match(age+r'_\d+',l)] for age in [a,b]]
  if min(len(A),len(B))<2:continue
  sel=A+B; n=len(A)
  v={g:np.array(q[0],float)[sel] for g,q in vs.items() if len(q)==1}
  z={g:np.log2(t) for g,t in v.items() if np.min(t)>0}
  if all(e in z for e in markers):z['astro']=np.mean([z[e] for e in markers],0)
  for g in pairs:
   m,j=g.split('/')
   if m in z and j in z:z[g]=z[m]-z[j]
  for g,t in z.items():
   diff=t[:n].mean()-t[n:].mean()
   r=[np.delete(t[:n],k).mean()-t[n:].mean() for k in range(n)]+[t[:n].mean()-np.delete(t[n:],k).mean() for k in range(len(B))]
   out.append([ds,a,b,g,len(A),len(B),*np.round([2**t[:n].mean(),2**t[n:].mean(),2**diff,2**min(r),2**max(r)],6)])
   if (a,b)==('P14','P28'):ages[ds,g]=diff
store('div_age_presence','series gene rows',provenance)
store('div_age','series earlier later gene n_earlier n_later geom_earlier geom_later ratio low high',out)
obs={(x['sample'],x['item']):float(x['ratio']) for x in csv.DictReader(open('background.tsv'),delimiter='\t')}
check=[]
for name in ['Syn_HIP','Syn_CTX','N_HIP','global_HIP']:
 for ds in ['ribotag','magnetic','forebrain']:
  for panel in [markers,markers+['SLC1A2','SLC1A3']]:
   sel=[g for g in panel if (ds,g) in ages and (name,g) in obs]
   if len(sel)<6:continue
   x=np.array([ages[ds,g] for g in sel]); y=np.log2([obs[name,g] for g in sel])
   def coeff(x,y):return np.clip(np.cov(x,y)[0,1]/np.var(x,ddof=1),0,1)
   t=coeff(x,y)
   slope=[coeff(np.delete(x,j),np.delete(y,j)) for j in range(len(x))]
   if (ds,'OPLAH/GGCT') not in ages:continue
   held=ages[ds,'OPLAH/GGCT']
   true=obs[name,'OPLAH']/obs[name,'GGCT']
   check.append([name,ds,','.join(sel),*np.round([np.corrcoef(x,y)[0,1],t,min(slope),max(slope),true,2**(held*t),true/2**(held*t)],6)])
store('div_age_projection','region reference markers r delay_fraction min_delay max_delay observed predicted residual',check)
