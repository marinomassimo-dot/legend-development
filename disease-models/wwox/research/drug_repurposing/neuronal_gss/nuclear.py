from pathlib import Path
import numpy as np, csv, gzip, hashlib, sys
from collections import defaultdict, Counter
out=Path(__file__).parent
root=Path(sys.argv[1])/'geo/GSE158684'
panels={'exc':'Slc17a7 Camk2a Satb2','inh':'Gad1 Gad2 Slc32a1','astro':'Aqp4 Aldh1l1 Slc1a2','alt':'Gja1 Slc1a3 Glul Sox9','extra':'Aldoc S100b Itpr2 Gpc5','ol':'Olig2 Sox10','state':'Dcx Sox11 Calb1 Prox1 Wfs1 Grik4','vessel':'Cldn5 Flt1 Kdr Pecam1 Esam Slco1a4','mural':'Rgs5 Pdgfrb Abcc9 Kcnj8 Acta2','immune':'C1qa Cx3cr1 Tyrobp','plex':'Ttr Aqp1 Foxj1 Kl'}
genes='Slc1a1 Gss Gclc Gclm Gsr Abcc1 Ggt1 Ggt5 Ggt7 Anpep Dpep1 Slc7a11 Slc1a2 Slc1a3 Slc15a2 Arl6ip5 Rab11a Rab11b Rtn2 Nfe2l2'.split()
ref='Snap25 Syp Rbfox3 Map2 Tubb3'.split()
targets=genes+ref
def save(k,n,r):
 with (out/(k+'.tsv')).open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(n.split());w.writerows(r)
pools=[];groups=[];probes=[];hashes=[]
modes=['exc','clean','precise','inh']
for arm in ['ctrl','ko']:
 def op(x):
  p=root/('GSE158684_'+arm+'_filtered_'+x+'.gz');hashes.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()]);return gzip.open(p,'rt')
 with op('features.tsv') as f:names=[r.split('\t')[1] for r in f]
 if pools:assert names==previous
 previous=names;cnt=Counter(names);index={g:j for j,g in enumerate(names) if cnt[g]==1}
 with op('matrix.mtx') as f:
  n=int(next(r for r in f if not r.startswith('%')).split()[1]);M=np.fromstring(f.read(),dtype=np.int32,sep=' ').reshape(-1,3)
 ge,cell,u=M.T;ge-=1;cell-=1
 depth=np.bincount(cell,weights=u,minlength=n)
 want=set(targets+' '.join(panels.values()).split())
 sel=M[np.isin(ge,[index[g] for g in want])]
 m={g:np.bincount(sel[:,1],weights=(sel[:,0]==index[g])*sel[:,2],minlength=n) for g in want}
 hit={k:sum((m[g]>0).astype(int) for g in v.split()) for k,v in panels.items()}
 h=hit;glia=h['astro']+h['alt']+h['extra']
 base=(depth>=500)
 strict=base&(h['vessel']+h['mural']+h['immune']==0)&(h['plex']<2)
 exc=base&(h['exc']>=2)&(h['inh']+h['ol']+h['astro']==0)
 inh=base&(h['inh']>=2)&(h['exc']+h['ol']+h['astro']==0)
 gates=dict(all=base,exc=exc,inh=inh,astro=strict&(glia>=3)&(h['exc']+h['inh']+h['ol']==0),mural=base&(h['mural']>=2),endo=base&(h['vessel']>=2),immune=base&(h['immune']>=2),plex=base&(h['plex']>=2),vasc=base&((h['mural']>=2)|(h['vessel']>=2)))
 for label,ok in gates.items():
  for g in genes:
   v=m[g][ok];groups.append([arm,label,g,int(ok.sum()),int(depth[ok].sum()),int(v.sum()),int((v>0).sum()),round(1e6*v.sum()/depth[ok].sum(),3) if ok.any() else None])
 temp={}
 for mode in modes:
  gate='inh' if mode=='inh' else 'exc'
  ok=gates[gate].copy()
  if mode in ['clean','precise']:ok &= strict&(h['alt']==0)
  bins=defaultdict(list)
  for i in np.flatnonzero(ok):
   key=[int(2*np.log2(depth[i]/500)),(m['Dcx'][i]+m['Sox11'][i])>0]+[m[g][i]>0 for g in panels['state'].split()[2:]]
   if mode=='precise':key.extend([m[g][i]>0 for g in panels['exc'].split()])
   bins[tuple(key)].append(i)
  temp[mode]=bins
 pools.append((depth,M,temp))
rows=[];comp=[];balance=[]
for mode in modes:
 z=[p[2][mode] for p in pools]
 ids=sorted(set(z[0])&set(z[1]));mass=[min(len(v[t]) for v in z) for t in ids]
 arrays=[];ns=[]
 for (dep,mat,_),bins in zip(pools,z):
  w=np.zeros(len(dep))
  for t,k in zip(ids,mass):w[bins[t]]=k/len(bins[t])
  gs,cs,us=mat.T
  ns.append(sum(w>0))
  def agg(q):return np.bincount(gs,weights=q,minlength=len(names))
  arrays.append((agg(w[cs]*us)*1e6/(dep@w),agg(w[cs])/sum(w),agg(us*(w[cs]>0))))
 (c,p,nc),(k,q,nk)=arrays
 fold=np.divide(k,c,out=np.full_like(k,np.nan),where=c>0)
 for g in targets:
  i=index[g]
  rows.append([mode,g,*ns,len(ids),sum(mass),int(nc[i]),int(nk[i]),*np.round([c[i],k[i],fold[i],p[i],q[i],q[i]/p[i] if p[i] else np.nan,fold[i]*p[i]/q[i] if q[i] else np.nan],5)])
 for g in ['Slc1a1','Gss','Gclc','Arl6ip5','Rab11a','Rtn2']:
  i=index[g];cr=[fold[index[t]] for t in ref]
  balance.append([mode,g,*np.round([fold[i],*cr,fold[i]/np.exp(np.mean(np.log(cr))),fold[i]/np.exp(np.mean(np.log(cr[:4]))),fold[i]/fold[index['Slc1a1']]],5)])
  for method,ab,det in [('ctrl',c,p),('both',(c+k)/2,(p+q)/2)]:
   for subset,size in [('all',100),('Slc',20)]:
    can=np.array([j for nm,j in index.items() if nm not in want and nc[j]>=10 and (subset=='all' or nm.startswith('Slc'))])
    distance=np.hypot(np.log2(ab[can]/ab[i]),np.log2(det[can]/det[i]))
    ix=np.argsort(distance,kind='stable')[:size];sel=can[ix];vec=fold[sel]
    comp.append([mode,g,method,subset,len(ix),round(fold[i],5),round(np.median(vec),5),sum(vec<=fold[i]),round(max(distance[ix]),3),','.join(names[j] for j in sel)])
save('nucleus_files','file sha256',hashes)
save('location','pool gate gene nuclei totalUMI rawUMI positive CPM',groups)
save('matched','gate gene nC nK strata weight umiC umiK cCPM kCPM fold detected_C detected_K detection_fold conditional_reads_per_positive_depth_adjusted',rows)
save('peers','gate gene match background size fold median lower_equal max_distance genes',comp)
save('balance','gate gene ratio '+' '.join(ref)+' vs_neuronal vs_first_four vs_Slc1a1',balance)
